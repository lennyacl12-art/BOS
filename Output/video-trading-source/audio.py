import json,numpy as np,soundfile as sf
SR=44100; tl=json.load(open('tl.json')); N=int(tl['total']*SR)+SR
v=np.zeros(N); FPS=30; env={'M':[0.]*int(tl['total']*FPS+40),'L':[0.]*int(tl['total']*FPS+40)}
fx=np.zeros(N); rng=np.random.default_rng(3)
def add(b,x,t):
    i=int(t*SR); x=x[:max(0,len(b)-i)]; b[i:i+len(x)]+=x
def pop(f=620):
    t=np.arange(int(.13*SR))/SR; return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*34)*.16
def whoosh():
    n=int(.7*SR); x=rng.standard_normal(n); y=np.zeros(n); s=0
    a=.02+.12*np.sin(np.linspace(0,np.pi,n))
    for i in range(n): s+=a[i]*(x[i]-s); y[i]=s
    return y*np.sin(np.linspace(0,np.pi,n))**2*.5
W=whoosh()
for s in tl['scenes']:
    if s['title']: add(fx,W,max(0,s['start']-.1))
    for l in s['lines']:
        x,_=sf.read(f"w/{l['k']}.wav"); T=s['start']+l['t']; add(v,x,T); add(fx,pop(560 if l['who']=='M' else 430),max(0,T-.1))
        h=SR//FPS
        for k in range(len(x)//h):
            env[l['who']][int(T*FPS)+k]=round(float(min(1,np.sqrt(np.mean(x[k*h:(k+1)*h]**2))*5.5)),2)
json.dump(env,open('env.json','w'))
# musique : accords doux + notes pincées
bpm=92; b=60/bpm; mus=np.zeros(N); ch=[[57,60,64,67],[53,57,60,64],[48,55,60,64],[55,59,62,67]]
fq=lambda m:440*2**((m-69)/12)
def pad(c,d):
    t=np.arange(int(d*SR))/SR; e=np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8); return sum(np.sin(2*np.pi*fq(m)*t)+.3*np.sin(4*np.pi*fq(m)*t+.3) for m in c)*e*.05
def pl(m):
    t=np.arange(int(.9*SR))/SR; f=fq(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(8*np.pi*f*t)*np.exp(-t*18))*np.exp(-t*5.5)*np.minimum(1,t*300)*.13
pads=[pad(c,4*b+.8) for c in ch]; P={m:pl(m) for c in ch for m in [x+12 for x in c]}
k=0; t=0
while t<tl['total']:
    c=ch[k%4]; add(mus,pads[k%4],t)
    for j,q in enumerate([0,2,1,3,2,1,3,2]):
        if (k//4)%2==0 or j%2==0: add(mus,P[c[q]+12],t+j*b/2)
    t+=4*b; k+=1
g=np.convolve(np.abs(v)[::441],np.ones(40)/40,'same'); g=np.interp(np.arange(N),np.arange(len(g))*441,g)
mus*=(.42-.24*np.minimum(1,g*14)); T=np.arange(N)/SR; mus*=np.clip((tl['total']-T)/3,0,1)
m=v*.9+mus+fx*.8; m=np.tanh(m*1.05); sf.write('mix.wav',(m/abs(m).max()*.93).astype('float32'),SR)
