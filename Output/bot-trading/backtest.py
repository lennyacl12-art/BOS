"""python3 backtest.py (demande numpy). Réglage sur 2017-2021, jugement sur 2022-2026."""
import csv, gzip, itertools, json, os, datetime as dt
import numpy as np
from moteur import Engine, Config
HERE = os.path.dirname(os.path.abspath(__file__)); NY = 6 * 365.25
D = [(int(r[0]), *map(float, r[1:])) for r in csv.reader(gzip.open(HERE + "/data/BTC_4h.csv.gz", "rt"))]
CUT = int(dt.datetime(2022, 1, 1, tzinfo=dt.timezone.utc).timestamp()); PER = {"REGLAGE 2017-2021": (0, CUT), "JUGEMENT 2022-2026": (CUT, 9e9)}
def run(c, a, b):
    e = Engine(c); i0 = next(i for i, x in enumerate(D) if x[0] >= a); eq = []; w = []
    for x in D[max(0, i0 - 400):i0]: e.bar(x, trade=False)
    S = [x for x in D[i0:] if x[0] < b]
    for x in S: e.bar(x); eq.append(e.equity()); w.append(e.qty * x[4] / eq[-1])
    return e, np.array(eq), np.array(w), np.array([x[4] for x in S]), S
def stats(eq):
    f = np.concatenate([[1000.], eq]); r = f[1:] / f[:-1] - 1
    return dict(final=f[-1], cagr=(f[-1] / 1000) ** (NY / len(eq)) - 1, dd=1 - (f / np.maximum.accumulate(f)).min(), sharpe=r.mean() / (r.std() or 1) * NY ** .5)
def line(n, s, x=""): print(f"{n:<32}{s['final']:>8.0f} €{s['cagr']:>8.1%}/an  pire chute {s['dd']:>6.1%}  Sharpe {s['sharpe']:.2f}  {x}")
G = [(n, max(10, int(n * f)), s) for n, f, s in itertools.product((30, 60, 120, 180), (1/3, 1/2), (2., 3., 4.))]
R = {p: [stats(run(Config(*g), *ab)[1]) for g in G] for p, ab in PER.items()}
b = max(range(len(G)), key=lambda i: R["REGLAGE 2017-2021"][i]["cagr"] / R["REGLAGE 2017-2021"][i]["dd"]); print("Réglage choisi sur 2017-2021 :", G[b]); assert Config(*G[b]) == Config(); out = {}
for p, ab in PER.items():
    e, eq, w, px, S = run(Config(), *ab); T = [o["resultat"] for o in e.log if o["sens"] == "VENTE"]; h = 1000 * px / S[0][1] / 1.0045
    print("\n==", p); line("Bot", stats(eq), f"{len(T)} opérations, {np.mean(np.array(T) > 0):.0%} gagnantes, investi {w.mean():.0%}"); line("Acheter et garder", stats(h)); out[p] = dict(bot=stats(eq), garder=stats(h), operations=len(T))
f = [x["final"] for x in R["JUGEMENT 2022-2026"]]; print(f"\nLes 24 réglages, 2022-2026 : {min(f):.0f} à {max(f):.0f} €, médiane {np.median(f):.0f} €, {sum(x > 1000 for x in f)} gagnants")
T = sorted([o["resultat"] for o in e.log if o["sens"] == "VENTE"]); print(f"Sans ses 3 meilleures opérations (sur {len(T)}), 2022-2026 : {1000 + sum(T[:-3]):.0f} €")
r = np.diff(px) / px[:-1]; q = w[:-1]; k = np.random.default_rng(0).integers(200, len(q) - 200, 5000); out["hasard"] = float(np.mean([(np.roll(q, i) * r).sum() >= (q * r).sum() for i in k])); print(f"Bots « au hasard » qui font aussi bien (avant frais) : {out['hasard']:.1%}")
for x in (.001, .0025, .004): line(f"2022-2026, commission {x:.2%}", stats(run(Config(fee=x), CUT, 9e9)[1]))
json.dump(out, open(HERE + "/resultats.json", "w"), indent=1, default=float)
