"""Cerveau du bot : le même code sert au test historique et au direct (argent fictif).

Achat  : le prix clôture au-dessus de son plus haut de 20 jours (120 bougies de 4 h).
Vente  : il clôture sous son plus bas de 40 bougies (~7 jours), ou touche la protection (stop).
Taille : calculée pour perdre environ 1 % du compte si la protection est touchée. Jamais de levier."""
from collections import deque
from dataclasses import dataclass


@dataclass
class Config:
    entry: int = 120
    exit: int = 40
    atr_mult: float = 2.0
    atr_n: int = 20
    risk: float = 0.01
    fee: float = 0.004       # commission par ordre : hypothèse prudente, à comparer à ta plateforme
    slip: float = 0.0005     # écart entre prix affiché et prix obtenu
    max_dd: float = 0.25     # coupe-circuit : arrêt si le compte perd 25 % depuis son sommet


class Engine:
    nom, tf = "Tendance", 14400

    def __init__(self, cfg=None, cash=1000.0):
        self.c = cfg or Config()
        self.cash = self.peak = self.start = float(cash)
        self.qty = self.stop = self.cost = self.dist = self.px = 0.0
        self.pending, self.why, self.halted = None, "", False
        self.last_t = self.opened = 0
        self.hist = deque(maxlen=max(self.c.entry, self.c.exit, self.c.atr_n + 1))
        self.log = []

    def equity(self):
        return self.cash + self.qty * self.px

    def levels(self):
        """Seuils d'achat et de vente pour la prochaine clôture."""
        H = list(self.hist)
        return (max(b[2] for b in H[-self.c.entry:]), min(b[3] for b in H[-self.c.exit:])) if H else (None, None)

    def seuils(self):
        hi, lo = self.levels()
        return [["Vente sous", lo, "#ff7a3d"], ["Protection", self.stop, "#ef4b4b"]] if self.qty else [["Achat au-dessus de", hi, "#12a66a"]]

    def comment(self):
        hi, lo = self.levels()
        return ({"buy": "Signal d'achat.", "sell": f"Signal de vente : {self.why}."}.get(self.pending)
                or ("Coupe-circuit actif : je ne trade plus." if self.halted else
                    f"Analyse : je garde. Vente si clôture sous {lo:,.0f} €." if self.qty else
                    f"Analyse : j'attends. Achat si clôture au-dessus de {hi:,.0f} €."))

    def _buy(self, t, px):
        c = self.c
        p = px * (1 + c.slip)
        loss = self.dist + p * c.fee + (p - self.dist) * (c.fee + c.slip)
        q = min(self.equity() * c.risk / loss, self.cash / (p * (1 + c.fee)))
        self.cost = q * p * (1 + c.fee)
        self.cash -= self.cost
        self.qty, self.stop, self.opened, self.px = q, p - self.dist, t, px
        self.log.append(dict(t=t, sens="ACHAT", qty=q, prix=p, frais=q * p * c.fee, resultat="", raison=self.why))

    def _sell(self, t, px, why):
        p = px * (1 - self.c.slip)
        got = self.qty * p * (1 - self.c.fee)
        self.cash += got
        self.log.append(dict(t=t, sens="VENTE", qty=self.qty, prix=p, frais=self.qty * p * self.c.fee,
                             resultat=got - self.cost, raison=why))
        self.qty = self.cost = 0.0

    def tick(self, t, px):
        """Appelé à chaque prix reçu : exécute l'ordre en attente et surveille la protection."""
        self.px = px
        if self.pending == "buy" and not self.qty:
            self._buy(t, px)
        elif self.pending == "sell" and self.qty:
            self._sell(t, px, self.why)
        self.pending = None
        if self.qty and px <= self.stop:
            self._sell(t, px, "protection touchée")

    def close(self, bar, trade=True):
        """Analyse d'une bougie terminée : (début, ouverture, haut, bas, clôture)."""
        t, o, h, l, c = bar
        # filet de sécurité : le stop a été touché sans qu'on ait vu le prix passer
        if self.qty and self.opened <= t + 300 and l <= self.stop:
            self._sell(t, min(o, self.stop), "protection touchée")
        self.px = c
        eq = self.equity()
        self.peak = max(self.peak, eq)
        H = list(self.hist)
        if trade and len(H) == self.hist.maxlen and not self.halted:
            hi, lo = self.levels()
            if eq < self.peak * (1 - self.c.max_dd):
                self.halted = True
                self.pending, self.why = ("sell" if self.qty else None), "coupe-circuit"
            elif self.qty and c < lo:
                self.pending, self.why = "sell", "tendance terminée"
            elif not self.qty and c > hi:
                w = H[-self.c.atr_n:] + [bar]
                self.dist = self.c.atr_mult * sum(max(b[2] - b[3], abs(b[2] - a[4]), abs(b[3] - a[4]))
                                                  for a, b in zip(w, w[1:])) / self.c.atr_n
                self.pending, self.why = "buy", "nouveau plus haut de 20 jours"
        self.hist.append(bar)
        self.last_t = t

    def bar(self, b, trade=True):
        """Bougie complète d'un coup (test historique ou rattrapage après une coupure)."""
        if self.pending:
            self.tick(b[0], b[1])
        self.close(b, trade)
