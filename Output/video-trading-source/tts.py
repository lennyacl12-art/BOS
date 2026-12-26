import re,json,sys,numpy as np,sherpa_onnx,soundfile as sf
from multiprocessing import Pool
from script import S
R='../tts/'
def mk(v):
    d=f'{R}vits-piper-fr_FR-{v}-medium/'
    return sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=f'{d}fr_FR-{v}-medium.onnx',lexicon='',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',length_scale=1.0),num_threads=1)))
def init():
    global T; T={'M':mk('siwis'),'L':mk('tom')}
def go(j):
    k,l=j; w=l[0]; sp=re.sub(r'\{([^|]*)\|([^}]*)\}',r'\2',l[2:]); dp=re.sub(r'\{([^|]*)\|([^}]*)\}',r'\1',l[2:])
    a=T[w].generate(sp,sid=0,speed=.93 if w=='M' else 1.0); x=np.array(a.samples); sr=a.sample_rate
    nz=np.where(abs(x)>.012)[0]; x=x[max(0,nz[0]-600):nz[-1]+1800]; x=x/abs(x).max()*.85
    if sr!=44100: x=np.interp(np.arange(int(len(x)*44100/sr))*sr/44100,np.arange(len(x)),x)
    sf.write(f'w/{k}.wav',x,44100); return dict(k=k,who=w,text=dp,spoken=sp,dur=len(x)/44100)
if __name__=='__main__':
    import os; os.makedirs('w',exist_ok=True)
    J=[(f'{s[0]}_{i}',l) for s in S for i,l in enumerate(s[2])]
    with Pool(4,init) as p: r={d['k']:d for d in p.map(go,J,chunksize=2)}
    t=0; out=[]
    for id,title,ls in S:
        st=t; c=1.7 if title else .7; L=[]
        for i,_ in enumerate(ls):
            d=r[f'{id}_{i}']; L.append({**d,'t':c}); c+=d['dur']+.38
        c+=.9 if id!='recap' else 6.5
        out.append(dict(id=id,title=title,start=st,dur=c,lines=L)); t+=c
    json.dump(dict(total=t,scenes=out),open('tl.json','w'),ensure_ascii=False,indent=1); print('total',t)
