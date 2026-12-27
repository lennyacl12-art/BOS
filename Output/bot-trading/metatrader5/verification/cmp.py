import sys; sys.path.insert(0,'/home/user/BOS/Output/bot-trading')
from moteur import Engine,Config
D=[(int(r[0]),*map(float,r[1:])) for r in (l.split(',') for l in open('d.csv'))]
e=Engine(Config(fee=0,slip=0),10000)
for i,b in enumerate(D): e.bar(b,trade=i>=125)
P=[(a['t'],b['t'],a['prix'],b['prix']) for a,b in zip(e.log[::2],e.log[1::2])]
for m in ('normal','refus','coupures'):
    Q=[l.split() for l in open(m+'.txt')]; Q=[(int(x[0]),int(x[1]),float(x[2]),float(x[3])) for x in Q]
    same=sum(any(p[:2]==q[:2] and abs(p[3]/q[3]-1)<1e-4 for q in Q) for p in P); print(m,': Python',len(P),'opérations, MT5',len(Q),', identiques',same)
print('Python final',round(e.equity(),2))
a=Engine(); n=0
