"""Cerveau du bot. Le même code sert au test historique et au mode fictif en direct.

Pour chaque crypto, 5 analyses de tendance (de 5 à 60 jours) votent « haussier » ou « neutre ».
Plus il y a de votes, plus la position est grosse ; plus la crypto est agitée, plus elle est petite.
Une protection suit le prix en permanence. Jamais de levier, jamais de vente à découvert."""
import math
from collections import deque
from dataclasses import dataclass


@dataclass
class Config:
    lookbacks: tuple = (30, 60, 120, 240, 360)   # en bougies de 4 h
    exit_frac: float = 0.5     # sortie sous le plus bas de N x exit_frac bougies
    stop_atr: float = 5.0      # protection : distance sous le sommet atteint, en ATR
    regime: bool = True        # n'achète que si le Bitcoin est au-dessus de sa moyenne 100 jours
    target_vol: float = 0.5    # volatilité visée par ligne, avant partage entre cryptos
    cap: float = 0.35          # part maximale du compte dans une crypto
    band: float = 0.03         # ne corrige pas une position pour moins de 3 % du compte (économise les frais)
    fee: float = 0.004         # commission par ordre (hypothèse prudente)
    slip: float = 0.0005
    max_dd: float = 0.30       # coupe-circuit définitif
    bars_year: float = 6 * 365.25


class Asset:
    def __init__(self, c):
        n = max(c.lookbacks)
        self.h, self.l = deque(maxlen=n), deque(maxlen=n)
        self.votes = [0] * len(c.lookbacks)
        self.px = self.atr = self.var = 0.0
        self.qty = self.stop = self.top = self.cost = 0.0
        self.n = 0


class Engine:
    def __init__(self, names, c=None, cash=1000.0):
        self.c = c or Config()
        self.a = {n: Asset(self.c) for n in names}
        self.cash = self.peak = float(cash)
        self.closes = deque(maxlen=600)              # Bitcoin, moyenne 100 jours
        self.halted = False
        self.orders = {}                             # crypto -> part visée du compte
        self.why = {}
        self.log = []                                # ordres exécutés
        self.t = 0
        self.fees = 0.0

    def equity(self):
        return self.cash + sum(a.qty * a.px for a in self.a.values())

    def bull(self):
        return not self.c.regime or (len(self.closes) >= 300 and self.closes[-1] > sum(self.closes) / len(self.closes))

    # --- exécution -----------------------------------------------------------------
    def _trade(self, t, n, qty, px, why):
        """qty > 0 : achat, qty < 0 : vente"""
        a, c = self.a[n], self.c
        if qty > 0:
            p = px * (1 + c.slip)
            qty = min(qty, self.cash / (p * (1 + c.fee)))
            if qty * p < 1e-9 or qty * p < self.equity() * 0.005:
                return
            fee = qty * p * c.fee
            if not a.qty:
                a.top, a.stop = p, p - c.stop_atr * a.atr
            self.cash -= qty * p + fee
            a.cost += qty * p + fee
            pnl = 0.0
        else:
            p = px * (1 - c.slip)
            q = min(-qty, a.qty)
            fee = q * p * c.fee
            part = a.cost * q / a.qty
            pnl = q * p - fee - part
            self.cash += q * p - fee
            a.cost -= part
            qty = -q
        a.qty += qty
        if a.qty < 1e-12:
            a.qty = a.cost = 0.0
        self.fees += fee
        self.log.append(dict(t=t, crypto=n, sens="ACHAT" if qty > 0 else "VENTE", qty=abs(qty), prix=p,
                             montant=abs(qty) * p, frais=fee, resultat=pnl, raison=why))

    def execute(self, t, prices):
        """Passe les ordres décidés à la dernière clôture (ventes d'abord)."""
        for n, p in prices.items():
            if n in self.orders:
                self.a[n].px = p
        eq = self.equity()
        jobs = [(w * eq / prices[n] - self.a[n].qty, n) for n, w in self.orders.items() if n in prices]
        for d, n in sorted(jobs, key=lambda j: j[0] * prices[j[1]]):
            if d:
                self._trade(t, n, -self.a[n].qty if self.orders[n] == 0 else d, prices[n], self.why.get(n, ""))
        for _, n in jobs:
            del self.orders[n]

    def tick(self, t, n, px, low=None):
        """Protection, vérifiée à chaque prix reçu (ou sur le plus bas de la bougie dans le test)."""
        a = self.a[n]
        if a.qty and (px if low is None else low) <= a.stop:
            self._trade(t, n, -a.qty, px if low is None else min(px, a.stop), "protection touchée")
            a.votes = [0] * len(a.votes)             # il faudra un nouveau signal pour racheter
            self.orders.pop(n, None)
        if low is None:
            a.px = px

    # --- analyse à chaque clôture ----------------------------------------------------
    def close(self, t, bars, trade=True):
        c = self.c
        for n, (o, h, l, x) in bars.items():
            a = self.a[n]
            if a.n:
                r = math.log(x / a.px0)
                k = 1 / min(a.n, 120)
                a.var += k * (r * r - a.var)
                a.atr += (1 / min(a.n, 20)) * (max(h, a.px0) - min(l, a.px0) - a.atr)
            H, L = list(a.h), list(a.l)
            for i, k in enumerate(c.lookbacks):
                if len(H) >= k:
                    if x > max(H[-k:]):
                        a.votes[i] = 1
                    elif x < min(L[-max(5, int(k * c.exit_frac)):]):
                        a.votes[i] = 0
            a.h.append(h); a.l.append(l)
            a.px = a.px0 = x
            a.n += 1
            if a.qty:
                a.top = max(a.top, h)
                a.stop = max(a.stop, a.top - c.stop_atr * a.atr)
            if n == "BTC":
                self.closes.append(x)
        self.t = t
        eq = self.equity()
        self.peak = max(self.peak, eq)
        if not trade:
            return
        if eq < self.peak * (1 - c.max_dd):
            self.halted = True
        ok = self.bull() and not self.halted
        want = {}
        for n in bars:
            a = self.a[n]
            s = sum(a.votes) / len(a.votes)
            vol = math.sqrt(a.var * c.bars_year)
            want[n] = min(c.cap, s * c.target_vol / vol / len(self.a)) if ok and vol and a.n > max(c.lookbacks) else 0.0
        tot = sum(want.values())
        for n, w in want.items():
            a = self.a[n]
            w /= max(1.0, tot / 0.98)
            cur = a.qty * a.px / eq
            if (w == 0 and cur > 0) or abs(w - cur) > c.band:
                self.orders[n] = w
                self.why[n] = ("coupe-circuit" if self.halted else "Bitcoin sous sa moyenne 100 jours" if not ok
                               else f"{sum(a.votes)}/{len(a.votes)} analyses haussières")
