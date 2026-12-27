"""Stratégie ICT / SMC, écrite en règles exactes (bougies de 15 min ou 1 h).

1. Biais      : cassure de structure (BOS) en 4 h. On n'achète que si le 4 h est haussier.
2. Liquidité  : la mèche passe sous un plus bas évident (veille, session asiatique, swing) puis clôture au-dessus.
3. MSS        : clôture au-dessus du dernier swing haut, pendant une killzone (Londres 2-5 h, New York 7-11 h, heure de NY).
4. Entrée     : ordre limite au milieu du Fair Value Gap laissé par l'impulsion.
5. Sortie     : stop sous la mèche de la prise de liquidité, objectif à `rr` fois le risque.
Les ventes à découvert sont le miroir exact (test historique seulement)."""
import datetime as dt
from collections import deque
from dataclasses import dataclass


@dataclass
class ConfigSMC:
    tf: int = 900
    rr: float = 3.0
    bias: bool = True
    kz: bool = True
    short: bool = False
    wait: int = 24           # bougies maximum entre prise de liquidité et MSS, puis pour toucher le FVG
    risk: float = 0.01
    maker: float = 0.0025    # ordres limites (entrée, objectif)
    fee: float = 0.004       # ordre au marché (stop)
    slip: float = 0.0005
    max_dd: float = 0.25


def ny(t):
    """Heure de New York (heure d'été américaine calculée à la main : aucun module à installer)."""
    u = dt.datetime.fromtimestamp(t, dt.timezone.utc)
    s = lambda m, n: dt.datetime(u.year, m, 1 + (6 - dt.date(u.year, m, 1).weekday()) % 7 + 7 * (n - 1), tzinfo=dt.timezone.utc)
    return u - dt.timedelta(hours=4 if s(3, 2) + dt.timedelta(hours=7) <= u < s(11, 1) + dt.timedelta(hours=6) else 5)


class Side:
    """Détecteur pour un sens. Les ventes utilisent les prix changés de signe : même code, miroir exact."""

    def __init__(self, c):
        self.c = c
        self.b = deque(maxlen=60)
        self.pools = {}                    # nom -> niveau de liquidité sous le prix
        self.ref = None                    # dernier swing haut interne
        self.sweep = None                  # (plus bas de la mèche, structure à casser, âge, FVG, nom)

    def feed(self, o, h, l, x, killzone, bias):
        B, c = self.b, self.c
        B.append((o, h, l, x))
        hit = [k for k, p in self.pools.items() if l < p < x]
        if self.sweep:
            low, ref, age, gap, nm = self.sweep
            self.sweep = None if x < low or age >= c.wait else [min(low, l), ref, age + 1, gap, nm]
        if hit and self.ref and self.ref > x:
            self.sweep = [l, self.ref, 0, None, hit[0]]
        for k in [k for k, p in self.pools.items() if l < p]:      # niveau consommé
            del self.pools[k]
        sig = None
        if self.sweep and len(B) > 2:
            if self.sweep[2] >= 1 and l > B[-3][1]:
                self.sweep[3] = (l + B[-3][1]) / 2                 # FVG : trou entre la 1re et la 3e bougie
            low, ref, age, gap, nm = self.sweep
            if x > ref and gap and gap < x:
                if killzone and bias:
                    sig = (gap, low - abs(low) * .0005, nm)
                self.sweep = None
        if len(B) >= 5 and B[-3][1] == max(b[1] for b in list(B)[-5:]):
            self.ref = B[-3][1]
        if len(B) >= 11 and B[-6][2] == min(b[2] for b in list(B)[-11:]):
            self.pools["swing"] = B[-6][2]
        return sig


class EngineSMC:
    nom = "ICT / SMC"

    def __init__(self, cfg=None, cash=1000.0):
        # variante la moins mauvaise sur 2017-2021 (voir backtest_smc.py)
        self.c = cfg or ConfigSMC(tf=3600, rr=2.0, bias=False)
        self.tf = self.c.tf
        self.cash = self.peak = self.start = float(cash)
        self.qty = self.stop = self.tp = self.cost = self.px = self.r0 = 0.0
        self.order = None                  # [sens, entrée, stop, raison, âge]
        self.halted, self.last_t, self.opened, self.log = False, 0, 0, []
        self.sides = {1: Side(self.c), -1: Side(self.c)}
        self.bias, self.h4, self.sw = 0, deque(maxlen=30), {1: None, -1: None}
        self.cur4 = self.day = self.asia = None
        self.why, self.hist = "", deque(maxlen=5)
        self.R = []

    def equity(self):
        return self.cash + self.qty * self.px

    def seuils(self):
        if self.qty:
            return [["Objectif", self.tp, "#12a66a"], ["Stop", self.stop, "#ef4b4b"]]
        if self.order:
            return [["Achat limite", self.order[1], "#12a66a"], ["Stop prévu", self.order[2], "#ef4b4b"]]
        p = self.sides[1].pools
        return [["Liquidité", max(p.values()), "#ff7a3d"]] if p else []

    def comment(self):
        if self.halted:
            return "Coupe-circuit actif : je ne trade plus."
        if self.qty:
            return f"Position ouverte : objectif {self.tp:,.0f} €, stop {self.stop:,.0f} €."
        if self.order:
            return f"Setup complet, ordre limite à {self.order[1]:,.0f} € dans le Fair Value Gap."
        s = self.sides[1].sweep
        b = {1: "haussier", -1: "baissier", 0: "indéfini"}[self.bias]
        return f"Liquidité prise ({s[4]}), j'attends la cassure de {s[1]:,.0f} €." if s else f"Biais 4 h {b}. J'attends une prise de liquidité."

    def _open(self, t, px):
        d, e, s, why, _ = self.order
        c, self.order = self.c, None
        loss = abs(e - s) + e * c.maker + s * (c.fee + c.slip)
        eq = self.cash
        q = min(eq * c.risk / loss, eq / (e * (1 + c.maker)))
        self.cash -= d * q * e + q * e * c.maker
        self.cost, self.r0 = q * e * c.maker, q * abs(e - s)
        self.qty, self.stop, self.tp, self.opened, self.px = d * q, s, e + d * c.rr * abs(e - s), t, px
        self.entry_px = e
        self.log.append(dict(t=t, sens="ACHAT" if d > 0 else "VENTE", qty=q, prix=e, frais=self.cost, resultat="", raison=why))

    def _exit(self, t, px, why, taker):
        c, d = self.c, 1 if self.qty > 0 else -1
        p = px * (1 - d * c.slip) if taker else px
        q = abs(self.qty)
        f = q * p * (c.fee if taker else c.maker)
        self.cash += d * q * p - f
        gross = d * q * (p - self.entry_px)
        self.R.append((gross / self.r0, (gross - f - self.cost) / self.r0, t))
        self.log.append(dict(t=t, sens="VENTE" if d > 0 else "RACHAT", qty=q, prix=p, frais=f, resultat=gross - f - self.cost, raison=why))
        self.qty = 0.0

    def tick(self, t, px):
        self.px = px
        if self.order and not self.qty and self.order[0] * (px - self.order[1]) <= 0:
            self._open(t, px)
        if self.qty:
            d = 1 if self.qty > 0 else -1
            if d * (px - self.stop) <= 0:
                self._exit(t, px, "stop", True)
            elif d * (px - self.tp) >= 0:
                self._exit(t, self.tp, "objectif atteint", False)

    def _fills(self, bar):
        """Ce qui s'est passé pendant la bougie. En cas de doute entre stop et objectif : on compte le stop."""
        t, o, h, l, c = bar
        if self.order and not self.qty:
            d, e, s, *_ = self.order
            if (l < e) if d > 0 else (h > e):
                self._open(t, e)
            elif (h >= e + self.c.rr * (e - s)) if d > 0 else (l <= e + self.c.rr * (e - s)):
                self.order = None          # objectif atteint sans nous
        if self.qty:
            d = 1 if self.qty > 0 else -1
            if (l <= self.stop) if d > 0 else (h >= self.stop):
                self._exit(t, min(o, self.stop) if d > 0 and self.opened < t else max(o, self.stop) if d < 0 and self.opened < t else self.stop, "stop", True)
            elif self.opened < t and ((h >= self.tp) if d > 0 else (l <= self.tp)):
                self._exit(t, self.tp, "objectif atteint", False)

    def _context(self, bar):
        t, o, h, l, c = bar
        k = t // 14400                     # structure 4 h
        if self.cur4 and self.cur4[0] != k:
            H = self.h4
            H.append(self.cur4[1:])
            x = self.cur4[3]
            if self.sw[1] and x > self.sw[1]: self.bias = 1
            if self.sw[-1] and x < self.sw[-1]: self.bias = -1
            if len(H) >= 5:
                w = list(H)[-5:]
                if w[2][0] == max(b[0] for b in w): self.sw[1] = w[2][0]
                if w[2][1] == min(b[1] for b in w): self.sw[-1] = w[2][1]
            self.cur4 = None
        self.cur4 = [k, max(h, self.cur4[1]), min(l, self.cur4[2]), c] if self.cur4 else [k, h, l, c]
        n = ny(t)
        P = {d: self.sides[d].pools for d in (1, -1)}
        k = t // 86400                     # plus haut / plus bas de la veille
        if self.day and self.day[0] != k:
            P[1]["plus bas de la veille"], P[-1]["plus haut de la veille"] = self.day[2], -self.day[1]
            self.day = None
        self.day = [k, max(h, self.day[1]), min(l, self.day[2])] if self.day else [k, h, l]
        if n.hour >= 20:                   # session asiatique (20 h - minuit, New York)
            self.asia = [max(h, self.asia[0]), min(l, self.asia[1])] if self.asia else [h, l]
        elif self.asia:
            P[1]["plus bas asiatique"], P[-1]["plus haut asiatique"] = self.asia[1], -self.asia[0]
            self.asia = None
        return n.hour in (2, 3, 4, 7, 8, 9, 10)

    def close(self, bar, trade=True):
        t, o, h, l, x = bar
        self._fills(bar)
        self.px = x
        eq = self.equity()
        self.peak = max(self.peak, eq)
        self.halted = self.halted or eq < self.peak * (1 - self.c.max_dd)
        if self.order:
            self.order[4] += 1
            if self.order[4] > self.c.wait or self.halted:
                self.order = None
        kz = self._context(bar) or not self.c.kz
        for d, v in ((1, (o, h, l, x)), (-1, (-o, -l, -h, -x))):
            s = self.sides[d].feed(*v, kz, self.bias == d or not self.c.bias)
            if s and trade and not self.qty and not self.halted and (d > 0 or self.c.short):
                e, st = d * s[0], d * s[1]
                if abs(e - st) / e > .002:
                    self.order = [d, e, st, f"FVG après prise de liquidité ({s[2]})", 0]
        self.hist.append(bar)
        self.last_t = t

    bar = close
