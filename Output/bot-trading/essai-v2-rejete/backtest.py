"""python3 backtest.py (demande numpy). Réglage sur 2017-2021, jugement sur 2022-2026."""
import csv, gzip, itertools, json, os, sys, datetime as dt
from multiprocessing import Pool
import numpy as np
from moteur import Engine, Config
HERE = os.path.dirname(os.path.abspath(__file__)); U = "BTC ETH XRP LTC ADA XLM EOS".split()
def read(p): return {int(r[0]): tuple(map(float, r[1:])) for r in csv.reader(gzip.open(p, "rt"))}
ts = lambda y: int(dt.datetime(y, 1, 1, tzinfo=dt.timezone.utc).timestamp())
CUT, END = ts(2022), 9 * 10**9; X = {}
def data(names, folder=HERE + "/../data", iv="4h"):
    for n in names:
        if (n, iv) not in X: X[n, iv] = read(f"{folder}/{n}_{iv}.csv.gz")
    return {n: X[n, iv] for n in names}
def run(c, a, b, names=U, **k):
    d = data(names, **k); e = Engine(names, c); T = sorted(set().union(*d.values())); eq = []; tt = []; inv = []
    i0 = next((i for i, t in enumerate(T) if t >= a)); last = {n: max(d[n]) for n in names}
    for t in T[max(0, i0 - 700):]:
        if t >= b: break
        B = {n: d[n][t] for n in names if t in d[n]}
        if t >= a:
            e.execute(t, {n: B[n][0] for n in B})
            for n in B: e.tick(t, n, B[n][0], low=B[n][2])
        e.close(t, B, trade=t >= a)
        for n in B:                                     # crypto retirée de la cote : vendue au dernier prix
            if t == last[n] and t < T[-1] and e.a[n].qty: e._trade(t, n, -e.a[n].qty, B[n][3], "retirée de la cote"); e.orders.pop(n, None)
        if t >= a: q = e.equity(); eq.append(q); tt.append(t); inv.append(1 - e.cash / q)
    return e, np.array(eq), np.array(tt), np.array(inv)
def stats(eq, ny=6 * 365.25):
    f = np.concatenate([[1000.], eq]); r = f[1:] / f[:-1] - 1
    return dict(final=f[-1], cagr=(f[-1] / 1000) ** (ny / len(eq)) - 1, dd=1 - (f / np.maximum.accumulate(f)).min(), sharpe=r.mean() / (r.std() or 1) * ny ** .5)
def line(n, s, x=""): print(f"{n:<38}{s['final']:>8.0f} €{s['cagr']:>8.1%}/an  pire chute {s['dd']:>6.1%}  Sharpe {s['sharpe']:>5.2f}  {x}", flush=True)
def job(j):
    kw, a, b, o = j; e, eq, t, i = run(Config(**kw), a, b, **o); return stats(eq, Config(**kw).bars_year), len(e.log), e.fees, e.halted, i.mean()
def hold(names, a, b):
    d = data(names); T = [t for t in sorted(d["BTC"]) if a <= t < b]; tot = np.zeros(len(T))
    for n in names:
        p = None; v = []
        for t in T: p = d[n][t][3] if t in d[n] else p; v.append(p)
        f = next(x for x in v if x); tot += np.array([(x or f) / f for x in v]) * 1000 / len(names) / 1.0045
    return tot
if __name__ == "__main__":
    p = Pool(4)
    G = [dict(exit_frac=f, stop_atr=s, regime=r) for f, s, r in itertools.product((.33, .5, 1.), (3., 5., 8.), (False, True))]
    tr = p.map(job, [(g, 0, CUT, {}) for g in G], chunksize=1)
    i = max(range(len(G)), key=lambda i: tr[i][0]["cagr"] / tr[i][0]["dd"]); best = G[i]
    print("Réglage choisi sur 2017-2021 seulement :", best); out = dict(config=best)
    te = p.map(job, [(g, CUT, END, {}) for g in G], chunksize=1)
    for nm, a, b in (("REGLAGE 2017-2021", 0, CUT), ("JUGEMENT 2022-2026", CUT, END)):
        e, eq, t, inv = run(Config(**best), a, b); s = stats(eq); print("\n==", nm)
        line("Bot v2, 7 cryptos", s, f"{len(e.log)} ordres, frais {e.fees:.0f} €, investi {inv.mean():.0%}" + (" COUPE-CIRCUIT" if e.halted else ""))
        hb, hu = hold(["BTC"], a, b), hold(U, a, b); line("Acheter et garder BTC", stats(hb)); line("Acheter et garder les 7", stats(hu))
        out[nm] = dict(bot=s, btc=stats(hb), panier=stats(hu), ordres=len(e.log)); Y = np.array([dt.datetime.fromtimestamp(int(x), dt.timezone.utc).year for x in t]); q = h = 1000.
        for y in sorted(set(Y)): k = np.where(Y == y)[0][-1]; print(f"   {y}: bot {eq[k]/q-1:+7.1%} | BTC {hb[k]/h-1:+7.1%}"); q, h = eq[k], hb[k]
    f = [x[0]["final"] for x in te]; print(f"\nLes {len(G)} réglages sur 2022-2026 : de {min(f):.0f} à {max(f):.0f} €, médiane {np.median(f):.0f} €, {sum(x > 1000 for x in f)} gagnants")
    F = (0., .001, .0025, .004); r = p.map(job, [({**best, "fee": x}, CUT, END, {}) for x in F])
    for x, y in zip(F, r): line(f"Jugement, commission {x:.2%}", y[0])
    r = p.map(job, [(best, CUT, END, dict(names=[n])) if n == "BTC" else ({**best, "regime": False}, CUT, END, dict(names=[n])) for n in U])
    print(); [line(f"{n} seul", y[0]) for n, y in zip(U, r)]
    if len(sys.argv) > 1:
        print("\nTrader plus souvent ? (BTC seul, 2022-2026, mêmes règles sur des bougies plus courtes)"); J = []
        for iv, m in (("4h", 1), ("1h", 4), ("15m", 16)):
            for fee in (.004, 0.): J.append(({**best, "fee": fee, "bars_year": 6 * 365.25 * m, "target_vol": .5, "max_dd": .99}, CUT, END, dict(names=["BTC"], iv=iv, folder=HERE + "/../data" if iv == "4h" else sys.argv[1])))
        for j, y in zip(J, p.map(job, J, chunksize=1)): line(f"bougies {j[3]['iv']}, commission {j[0]['fee']:.1%}", y[0], f"{y[1]} ordres")
    json.dump(out, open(HERE + "/resultats.json", "w"), indent=1, default=float)
