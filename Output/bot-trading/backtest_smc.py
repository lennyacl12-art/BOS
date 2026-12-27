"""python3 backtest_smc.py : ICT/SMC sur Bitcoin. Réglage 2017-2021, jugement 2022-2026."""
import csv, gzip, itertools, json, os, datetime as dt
from multiprocessing import Pool
import numpy as np
from smc import EngineSMC, ConfigSMC
HERE = os.path.dirname(os.path.abspath(__file__)); CUT = int(dt.datetime(2022, 1, 1, tzinfo=dt.timezone.utc).timestamp())
D15 = [(int(r[0]), *map(float, r[1:])) for r in csv.reader(gzip.open(HERE + "/data/BTC_15m.csv.gz", "rt"))]
def agg(k):
    o = []
    for t, a, h, l, c in D15:
        if o and o[-1][0] == t // k * k: q = o[-1]; q[2] = max(q[2], h); q[3] = min(q[3], l); q[4] = c
        else: o.append([t // k * k, a, h, l, c])
    return [tuple(x) for x in o]
DD = {900: D15, 3600: agg(3600)}
def job(j):
    kw, a, b = j; e = EngineSMC(ConfigSMC(**{"max_dd": 1.0, **kw})); eq = []; warm = a - 30 * 86400
    for x in DD[kw["tf"]]:
        if x[0] >= b: break
        if x[0] >= warm: e.close(x, trade=x[0] >= a)
        if x[0] >= a and x[0] % 14400 == 0: eq.append(e.equity())
    f = np.array([1000.] + eq); g = np.array([r[0] for r in e.R] or [0.]); n = np.array([r[1] for r in e.R] or [0.])
    return dict(n=len(e.R), gross=g.mean(), t=g.mean() / (g.std() / len(g) ** .5 or 1), net=n.mean(), win=(g > 0).mean(), final=f[-1], dd=1 - (f / np.maximum.accumulate(f)).min())
def line(n, r): print(f"{n:<46}{r['n']:>5} op. {r['win']:>4.0%} gagn. | par op. avant frais {r['gross']:+.2f} R (t={r['t']:+.1f}), après {r['net']:+.2f} R | 1000 -> {r['final']:>5.0f} €, chute {r['dd']:.0%}", flush=True)
nm = lambda g: f"{g['tf']//60} min, objectif {g['rr']:g}R" + (", biais 4h" if g["bias"] else "") + (", killzones" if g["kz"] else "") + (", +ventes" if g["short"] else "")
if __name__ == "__main__":
    G = [dict(tf=t, rr=r, bias=b, kz=k, short=s) for t, r, b, k, s in itertools.product((900, 3600), (2., 3.), (True, False), (True, False), (False, True))]
    with Pool(4) as p:
        R = p.map(job, [(g, 0, CUT) for g in G] + [(g, CUT, 9e9) for g in G], chunksize=1); tr, te = R[:len(G)], R[len(G):]
        print("== REGLAGE 2017-2021 (32 variantes)"); [line(nm(g), r) for g, r in zip(G, tr)]
        ok = [i for i in range(len(G)) if tr[i]["n"] >= 30]; i = max(ok, key=lambda i: tr[i]["final"]); print("\nChoisie :", nm(G[i])); print("== JUGEMENT 2022-2026"); line(nm(G[i]), te[i])
        c = dict(tf=900, rr=3., bias=True, kz=True, short=True); k = G.index(c); line("ICT « du manuel » : " + nm(c), te[k])
        print(f"Toutes : {sum(x['final'] > 1000 for x in te)}/32 gagnantes après frais, {sum(x['gross'] > 0 for x in te)}/32 avant frais, moyenne avant frais {np.mean([x['gross'] for x in te]):+.2f} R")
        for m, f in ((0, 0), (.0002, .0005), (.001, .001)): line(f"Choisie, frais {m:.2%}/{f:.2%}", p.map(job, [({**G[i], 'maker': m, 'fee': f}, CUT, 9e9)])[0])
    json.dump(dict(choisie=G[i], reglage=tr[i], jugement=te[i], manuel=te[k]), open(HERE + "/resultats_smc.json", "w"), indent=1, default=float)
