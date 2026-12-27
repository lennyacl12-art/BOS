import re
s=open('/tmp/claude-0/s/801992184202/scratchpad/voix/moi/fluide.py').read(); s=s[:s.index("R={")]; exec(s)
import librosa,subprocess
D='/tmp/claude-0/s/801992184202/scratchpad/voix/'
def fini(w,n):
    w=w*.08/np.sqrt((w[abs(w)>.01]**2).mean()); w=np.concatenate([np.clip(w,-.98,.98),np.zeros(int(.5*SR))]).astype(np.float32); k=int(.05*SR)
    fin=[float(np.sqrt((w[i:i+k]**2).mean())) for i in range(len(w)-int(1.0*SR),len(w)-k,k)]; print(n,'%.1f s'%(len(w)/SR),'crête %.2f'%abs(w).max(),'dernière seconde',' '.join('%.3f'%x for x in fin),flush=True); sf.write(f'{D}f2/{n}.wav',w,SR)
for n,(t,d,r,v) in {'6':(TTL[0]*.5+TTL[3]*.5,DP[0]*.5+DP[3]*.5,1.12,.94),'7':(TTL[1],DP[1],1.06,.95)}.items():
    w=dis(T,t,d,12,v*1.1/r,3); fini(shelf(shelf(court(resample_poly(w,1000,int(1000*r))),300,4,False),3200,3,True),n)
for n,f,r,v in [('8','Leda',1.10,1.12),('9','Aoede',1.14,1.0)]:
    a=librosa.load(f'{D}gem/{f}.wav',sr=SR)[0]; iv=librosa.effects.split(a,top_db=35); a=a[max(0,iv[0][0]-800):iv[-1][1]+int(.06*SR)]; g=int(.08*SR); a[-g:]*=np.linspace(1,0,g)
    a=court(a,.24); sf.write(D+'f2/t.wav',a,SR); subprocess.run(['ffmpeg','-v','error','-y','-i',D+'f2/t.wav','-af',f'asetrate={int(SR*r)},aresample={SR},atempo={v}',D+'f2/t2.wav'],check=True); fini(sf.read(D+'f2/t2.wav')[0],n)
