import sys; sys.path.insert(0,'/tmp/claude-0/s/801992184202/scratchpad/voix/moi')
from st import *; import soundfile as sf
from scipy.signal import resample_poly,lfilter
T="Coucou Lenny, c'est Alia, je suis ravie de te retrouver. J'ai regardé ta boîte mail, quarante-cinq agences ont bien reçu ton message. De ton côté, tu n'as qu'une seule petite chose à faire, on s'y met ensemble ?"
def shelf(w,f,g,haut):
    A=10**(g/40);o=2*np.pi*f/SR;a=np.sin(o)/2*np.sqrt(2);c=np.cos(o);s=-1 if haut else 1;q=2*np.sqrt(A)*a
    b=[A*((A+1)-s*(A-1)*c+q),s*2*A*((A-1)-s*(A+1)*c),A*((A+1)-s*(A-1)*c-q)];d=[(A+1)+s*(A-1)*c+q,-s*2*((A-1)+s*(A+1)*c),(A+1)+s*(A-1)*c-q]
    return lfilter(np.array(b)/d[0],np.array(d)/d[0],w)
def court(w,mx=.20):
    # raccourcit les silences de plus de mx s
    k=int(.01*SR); e=np.sqrt(np.convolve(w**2,np.ones(k)/k,'same')); s=e<.004; out=[];i=0
    while i<len(w):
        j=i
        while j<len(w) and s[j]==s[i]: j+=1
        out.append(w[i:j] if not s[i] or j-i<=mx*SR else np.concatenate([w[i:i+int(mx/2*SR)],w[j-int(mx/2*SR):j]])); i=j
    return np.concatenate(out)
R={'6':(TTL[3],DP[3],1.09,1.02),'7':(TTL[0]*.5+TTL[3]*.5,DP[0]*.5+DP[3]*.5,1.12,1.0),'8':(TTL[1],DP[1],1.08,1.0),'9':(TTL[4]*.5+TTL[3]*.5,DP[4]*.5+DP[3]*.5,1.15,1.0)}
for n,(t,d,r,v) in R.items():
    w=dis(T,t,d,12,v*1.1/r,3); w=resample_poly(w,1000,int(1000*r)); w=court(w); w=shelf(shelf(w,300,4,False),3200,3,True); w*=.08/np.sqrt((w[abs(w)>.01]**2).mean()); w=np.concatenate([np.clip(w,-.98,.98),np.zeros(int(.5*SR))]).astype(np.float32)
    k=int(.05*SR); print(n,'%.1f s'%(len(w)/SR),'crête %.2f'%abs(w).max(),'fin %.5f'%max(np.sqrt((w[i:i+k]**2).mean()) for i in range(len(w)-8*k,len(w)-k,k)),flush=True); sf.write(f'/tmp/claude-0/s/801992184202/scratchpad/voix/f2/{n}.wav',w,SR)
