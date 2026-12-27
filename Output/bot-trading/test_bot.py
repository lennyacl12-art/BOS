"""python3 test_bot.py : contrôles, avec une fausse plateforme (aucun accès internet)."""
import contextlib, io, json, random, tempfile, urllib.request, bot
from moteur import Engine
from smc import EngineSMC, ConfigSMC, ny
BAR = 14400
def walk(n, seed=1):
    r = random.Random(seed); p = 50000.; B = []
    for i in range(n):
        o = p; c = o * (1 + r.gauss(.0004, .012)); B.append(((i + 1) * BAR, o, max(o, c) * 1.003, min(o, c) * .997, c)); p = c
    return B
B = walk(4000)
def play(b, **k):
    e = Engine(**k)
    for x in b: e.bar(x)
    return e
f = play(B); S = [o for o in f.log if o["sens"] == "VENTE"]; assert len(S) > 15
c = play(B[:2000]); assert c.log == f.log[:len(c.log)]                                     # 1 aucun regard vers le futur
assert abs(1000 + sum(o["resultat"] for o in S) - f.cash - f.cost) < 1e-6 and f.cash >= 0  # 2 argent conservé, pas de levier
e = Engine(); e.dist = 5000; e._buy(0, 50000); e.close((0, 50000, 50001, 44000, 44500)); assert -10.5 < e.log[-1]["resultat"] < -9.5   # 3 stop = ~1 %
e = Engine(); e.dist = 5000; e._buy(0, 50000); e.close((0, 30000, 31000, 29000, 30500)); assert e.log[-1]["prix"] < 30000               # 4 krach : vendu au vrai prix
e = play(B[:300]); e.qty = e.cost = 0; e.pending = None; e.cash = 700; e.peak = 1000; e.close(B[300]); assert e.halted and not e.pending  # 5 coupe-circuit
class Fake:
    now = 0; down = False
    def bars(s, tf):
        if s.down: raise OSError("coupure")
        i = int(s.now // BAR); t = B[:i]; return t[-720:]
    def price(s):
        if s.down: raise OSError("coupure")
        i = int(s.now // BAR) - 1; u = s.now % BAR / BAR; _, o, h, l, c = B[i]
        a, b, v = ((o, l, u * 3) if u < 1/3 else (l, h, u * 3 - 1) if u < 2/3 else (h, c, u * 3 - 2)); return a + (b - a) * v
def live(folder, restart=False, cut=False):
    s = Fake(); x = bot.Bot(s, folder, clock=lambda: s.now)
    for i in range(300, 2000):
        for k in range(8):
            s.now = B[i][0] + 6 + k * 1800; s.down = cut and i % 97 in (5, 6)
            if restart and k == 3 and i % 50 == 0: x = bot.Bot(s, folder, clock=lambda: s.now)
            try: x.step()
            except OSError: pass
    return x
# 9 ICT : scénario construit à la main -> prise de liquidité, cassure, FVG, entrée, objectif
C = [(100, 101, 99, 100)] * 6 + [(100, 100.5, 95, 99)] + [(99, 101 + i % 2, 98, 100) for i in range(8)]
C += [(100, 104, 99, 101), (101, 102, 98, 99), (99, 100, 96, 97), (97, 97.5, 94, 96.5), (96.5, 100, 96.4, 99.8), (99.8, 106, 99.5, 105.5)]
g = EngineSMC(ConfigSMC(tf=3600, rr=2., bias=False, kz=False))
for i, x in enumerate(C): g.close((i * 3600, *x))
assert g.order and abs(g.order[1] - 98.5) < 1e-9 and 93.9 < g.order[2] < 94, g.order      # milieu du trou 97.5-99.5, stop sous la mèche
g.close((i * 3600 + 3600, 105, 106, 98, 101)); assert g.qty > 0
g.close((i * 3600 + 7200, 101, 108.5, 100, 108)); assert g.qty == 0 and g.log[-1]["raison"] == "objectif atteint" and 15 < g.log[-1]["resultat"] < 20
W = [(3600 * i, *b[1:]) for i, b in enumerate(B)]; k = ConfigSMC(tf=3600, rr=2., bias=False, kz=False, short=True, max_dd=1.); u, v = EngineSMC(k), EngineSMC(k)
for x in W: u.close(x)
for x in W[:2000]: v.close(x)
assert len(u.log) > 20 and v.log == u.log[:len(v.log)]                                     # 10 ICT : aucun regard vers le futur
assert ny(1783944000).hour == 8 and ny(1768478400).hour == 7                               # 11 heure de New York, été / hiver
with contextlib.redirect_stdout(io.StringIO()):
    with tempfile.TemporaryDirectory() as d: a = live(d); lignes = len(open(a.journal).readlines()) - 1
    with tempfile.TemporaryDirectory() as d: b = live(d, restart=True)
    with tempfile.TemporaryDirectory() as d: z = live(d, cut=True)
assert a.view()["compte"] == b.view()["compte"] and a.orders == b.orders and lignes >= len(a.orders) > 10   # 6 redémarrages sans effet
r = Engine()
for x in B[:300]: r.bar(x, trade=False)
for x in B[300:2000]: r.bar(x)
assert abs(a.e.equity() / r.equity() - 1) < .02 and abs(z.e.equity() / r.equity() - 1) < .05                # 7 direct ~ test historique, même avec coupures
with tempfile.TemporaryDirectory() as d:
    w = bot.serve(a, 8799); g = lambda p: urllib.request.build_opener(urllib.request.ProxyHandler({})).open("http://127.0.0.1:8799" + p).read()
    assert json.loads(g("/etat"))["compte"] > 0 and b"FICTIF" in g("/"); w.shutdown()                       # 8 tableau de bord
print("11 contrôles OK | direct simulé", round(a.e.equity(), 2), "| historique", round(r.equity(), 2), "| avec coupures", round(z.e.equity(), 2), "|", len(a.orders), "ordres")
