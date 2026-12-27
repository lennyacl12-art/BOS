import json,struct,re,numpy as np,onnxruntime as ort,time
from unicodedata import normalize
M='/tmp/claude-0/s/801992184202/scratchpad/voix/modele/'
so=ort.SessionOptions(); so.intra_op_num_threads=4
S={n:ort.InferenceSession(M+n+'.onnx',so,providers=['CPUExecutionProvider']) for n in['duration_predictor','text_encoder','vector_estimator','vocoder']}
b=open(M+'voice.bin','rb').read(); n,a1,a2,_,b1,b2=struct.unpack('<6q',b[:48]); f=np.frombuffer(b[48:],'<f4')
TTL=f[:n*a1*a2].reshape(n,a1,a2); DP=f[n*a1*a2:].reshape(n,b1,b2)
IDX=np.frombuffer(open(M+'unicode_indexer.bin','rb').read(),'<i4'); C=json.load(open(M+'tts.json')); SR=C['ae']['sample_rate']; CH=C['ae']['base_chunk_size']*C['ttl']['chunk_compress_factor']; LD=C['ttl']['latent_dim']*C['ttl']['chunk_compress_factor']
def dis(t,ttl,dp,pas=10,vit=1.0,graine=0,lang='fr'):
    t=normalize('NFKD',t.replace('’',"'").replace(' :',':').replace(' ?','?').replace(' !','!')); t=f'<{lang}>{t}</{lang}>'
    ids=IDX[[ord(c) for c in t]].astype(np.int64)[None]; assert (ids>=0).all(),[c for c in t if IDX[ord(c)]<0]
    m=np.ones((1,1,ids.shape[1]),np.float32); ttl=ttl[None].astype(np.float32); dp=dp[None].astype(np.float32)
    d=S['duration_predictor'].run(None,{'text_ids':ids,'style_dp':dp,'text_mask':m})[0]/vit
    e=S['text_encoder'].run(None,{'text_ids':ids,'style_ttl':ttl,'text_mask':m})[0]
    L=int(np.ceil(d[0]*SR/CH)); x=np.random.default_rng(graine).standard_normal((1,LD,L)).astype(np.float32); lm=np.ones((1,1,L),np.float32)
    for k in range(pas): x=S['vector_estimator'].run(None,{'noisy_latent':x,'text_emb':e,'style_ttl':ttl,'text_mask':m,'latent_mask':lm,'current_step':np.array([k],np.float32),'total_step':np.array([pas],np.float32)})[0]
    w=S['vocoder'].run(None,{'latent':x})[0].reshape(-1); return w[:int(d[0]*SR)]
