#!/usr/bin/env python3
"""Bot de tendance Bitcoin, en ARGENT FICTIF. Aucun code d'ordre réel dans ce programme.

  python3 bot.py              démarre (tableau de bord : http://localhost:8765)
  python3 bot.py --strategie ict   la version ICT/SMC (perdante au test historique : pour observer)
  python3 bot.py --capital 500   capital fictif de départ (au premier lancement)
Ctrl+C pour arrêter : il reprend où il en était. Python 3.9+, rien à installer.
"""
import argparse, csv, json, os, pickle, re, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from moteur import Engine
from smc import EngineSMC

HERE = os.path.dirname(os.path.abspath(__file__))
PAIR, PORT = "XBTEUR", 8765
STRAT = {"tendance": Engine, "ict": EngineSMC}


class Kraken:
    """Prix publics : ni compte, ni clé."""
    def _get(self, path):
        with urllib.request.urlopen("https://api.kraken.com/0/public/" + path, timeout=15) as r:
            d = json.load(r)
        if d["error"]:
            raise RuntimeError(d["error"])
        return d["result"]

    def bars(self, tf):
        rows = next(v for k, v in self._get(f"OHLC?pair={PAIR}&interval={tf // 60}").items() if k != "last")
        return [(int(x[0]), *map(float, x[1:5])) for x in rows]

    def price(self):
        return float(next(iter(self._get("Ticker?pair=" + PAIR).values()))["c"][0])


class Bot:
    def __init__(self, src, folder=HERE, capital=1000.0, clock=time.time, strategie="tendance"):
        self.src, self.clock = src, clock
        self.state, self.journal = os.path.join(folder, f"etat_{strategie}.pkl"), os.path.join(folder, f"journal_{strategie}.csv")
        self.curve, self.orders, self.msgs, self.chart = [], [], [], []
        self.err, self.seen, self.next_bars = "", 0, 0
        self.e = STRAT[strategie](cash=capital)
        if os.path.exists(self.state):
            with open(self.state, "rb") as f:      # fichier écrit par ce programme uniquement
                self.e, self.curve, self.orders, self.msgs = pickle.load(f)

    def say(self, m):
        m = re.sub(r"(?<=\d),(?=\d{3})", " ", m)
        self.msgs = [[int(self.clock()), m]] + self.msgs[:59]
        print(time.strftime("%d/%m %H:%M", time.localtime(self.clock())), m, flush=True)

    def save(self):
        with open(self.state + ".tmp", "wb") as f:
            pickle.dump((self.e, self.curve, self.orders, self.msgs), f)
        os.replace(self.state + ".tmp", self.state)

    def flush(self):
        for o in self.e.log:
            new = not os.path.exists(self.journal)
            with open(self.journal, "a", newline="") as f:
                w = csv.DictWriter(f, o)
                if new:
                    w.writeheader()
                w.writerow(o)
            self.orders = [o] + self.orders[:199]
            r = f", résultat {o['resultat']:+.2f} €" if o["resultat"] != "" else f", protection à {self.e.stop:,.0f} €"
            self.say(f"{o['sens']} fictif à {o['prix']:,.0f} € ({o['raison']}){r}")
        self.e.log = []

    def step(self):
        """Un passage : nouvelles bougies s'il y en a, puis prix du moment."""
        e, now, BAR = self.e, self.clock(), self.e.tf
        if now >= self.next_bars:
            B = self.src.bars(BAR)
            done = [b for b in B if b[0] + BAR <= now]
            self.chart = [(b[0], b[4]) for b in B[-240:]]
            if not e.last_t:
                for b in done:
                    e.close(b, trade=False)
                self.say("Démarrage : historique lu, j'attends un signal.")
            new = [b for b in done if b[0] > e.last_t]
            if new and new[0][0] > e.last_t + BAR:
                self.say("Attention : arrêt trop long, des bougies manquent. Je repars de l'historique disponible.")
            for b in new:
                e.bar(b)
                self.curve = (self.curve + [(b[0] + BAR, round(e.equity(), 2))])[-3000:]
            if new:
                m = e.comment()
                if not self.msgs or self.msgs[0][1] != re.sub(r"(?<=\d),(?=\d{3})", " ", m):
                    self.say(m)
            # prochaine lecture 5 s après la clôture ; si la bougie n'est pas encore publiée, on redemande au passage suivant
            self.next_bars = e.last_t + 2 * BAR + 5
        e.tick(int(now), self.src.price())
        self.seen, self.err = int(now), ""
        self.flush()
        self.save()

    def view(self):
        e = self.e
        return dict(nom=e.nom, minutes=e.tf // 60, prix=e.px, compte=e.equity(), depart=e.start, qty=e.qty, stop=e.stop, seuils=e.seuils(), arret=e.halted,
                    investi=e.qty * e.px / e.equity(), latent=e.qty * e.px - e.cost if e.qty else 0, chute=1 - e.equity() / max(e.peak, e.equity()),
                    vu=self.seen, erreur=self.err, courbe=self.curve[-1000:], cours=self.chart, ordres=self.orders[:30], messages=self.msgs[:12])

    def loop(self, every=20):
        while True:
            try:
                self.step()
            except Exception as x:           # coupure réseau, réponse inattendue : on garde l'état et on réessaie
                self.err = f"{type(x).__name__} : {x}"
                print("Nouvel essai dans", every, "s :", self.err, flush=True)
            time.sleep(every)


def serve(bot, port=PORT):
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/etat":
                body, kind = json.dumps(bot.view()).encode(), "application/json"
            elif self.path == "/":
                with open(os.path.join(HERE, "tableau.html"), "rb") as f:
                    body, kind = f.read(), "text/html; charset=utf-8"
            else:
                return self.send_error(404)
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *a):
            pass
    s = ThreadingHTTPServer(("127.0.0.1", port), H)      # visible seulement depuis cet ordinateur
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--capital", type=float, default=1000)
    p.add_argument("--strategie", choices=STRAT, default="tendance")
    a = p.parse_args()
    b = Bot(Kraken(), capital=a.capital, strategie=a.strategie)
    serve(b)
    print(f"ARGENT FICTIF. Tableau de bord : http://localhost:{PORT}  (Ctrl+C pour arrêter)")
    try:
        b.loop()
    except KeyboardInterrupt:
        print("\nArrêté, état sauvegardé.")
