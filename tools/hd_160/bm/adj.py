import numpy as np
exec(open("render160.py",encoding="utf-8").read().split('def down(x)')[0])
inv={v:k for k,v in lix.items()}
pairs=set()
for a,b in ((T[:-1],T[1:]),(T[:,:-1],T[:,1:])):
    m=(a!=b)&(a>0)&(b>0)
    for x,y in set(zip(a[m].tolist(),b[m].tolist())): pairs.add(tuple(sorted((inv[x],inv[y]))))
out=[]
for p,q in pairs:
    if p in FACT and q in FACT:
        d=np.linalg.norm(np.array(FACT[p])-np.array(FACT[q])); out.append((d,p,q))
for d,p,q in [x for x in sorted(out) if x[0]>0][:10]: print(round(d),p,q)
