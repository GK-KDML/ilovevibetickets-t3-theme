import json, struct, sys, os
A="/Applications/T3 Code (Nightly).app/Contents/Resources/app.asar"
f=open(A,'rb')
_, hps, hs, jl = struct.unpack('<4I', f.read(16))
hdr=json.loads(f.read(jl))
base=8+hps
files=[]
def walk(n,p):
    for k,v in n.get('files',{}).items():
        q=p+'/'+k if p else k
        if 'files' in v: walk(v,q)
        elif 'offset' in v: files.append((q,int(v['offset']),v['size']))
walk(hdr,'')
mode=sys.argv[1]
if mode=='ls':
    pat=sys.argv[2]
    for q,o,s in files:
        if pat in q and 'node_modules' not in q: print(s,q)
else:
    out=sys.argv[2]
    for pat in sys.argv[3:]:
        for q,o,s in files:
            if q==pat:
                f.seek(base+o); d=f.read(s)
                p=os.path.join(out,os.path.basename(q)); open(p,'wb').write(d); print(p,s)
