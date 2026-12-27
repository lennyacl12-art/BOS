import re,base64,json,sys
V=sys.argv[1]
s=open(V+'/pk1/package/voice.js').read(); d=json.loads(s[s.index('{'):s.rindex('}')+1])
for n,f in d['files'].items():
    b=b''
    for p in f['parts']:
        i=re.search(r'multi(?:-(\d))?@',p).group(1) or '1'; c=p.split('/c/')[1]
        t=open(f'{V}/pk{i}/package/c/{c}').read(); b+=base64.b64decode(t[t.index('"')+1:t.rindex('"')])
    assert len(b)==f['size'],(n,len(b),f['size']); open(f'{V}/modele/{n}','wb').write(b); print(n,len(b))
