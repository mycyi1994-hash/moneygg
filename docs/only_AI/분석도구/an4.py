import sys, numpy as np, pandas as pd, collections
for f in sys.argv[1:]:
    d=pd.read_csv(f); n=len(d)
    big=d.rawdiff>15
    C=collections.Counter(); ex=collections.defaultdict(list)
    i=0
    while i<n:
        if big[i]:
            j=i
            while j+1<n and big[j+1]: j+=1
            a=max(0,i-1); b=min(n-1,j+1); w=d.iloc[a:b+1]
            ok=(w.inl>0.6)&(w.n>=30)
            tm=np.hypot(w.tx,w.ty).where(ok); zs=(w.scale-1).abs().where(ok)
            if (w.dark>0.92).any() and not (d.dark[a]>0.9 and d.dark[b]>0.9): k='dip-black'
            elif tm.max()>8: k='slide/pan'
            elif zs.max()>0.02: k='zoom'
            elif (j-i+1)>=2: k='dissolve/morph(>=0.5s)'
            else: k='cut/fast-change'
            C[k]+=1; ex[k].append("%d:%02d"%divmod(int(d.t[i]),60))
            i=j+1
        else: i+=1
    print("==",f.split('/')[-1],dict(C))
    for k,v in ex.items(): print("  ",k,", ".join(v[:12]))
