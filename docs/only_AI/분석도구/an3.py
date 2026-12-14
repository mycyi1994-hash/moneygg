import sys, numpy as np, pandas as pd
for f in sys.argv[1:]:
    d = pd.read_csv(f); dt=0.25
    big = d.rawdiff>15
    cl=[];i=0;n=len(d)
    while i<n:
        if big[i]:
            j=i
            while j+1<n and big[j+1]: j+=1
            cl.append((d.t[i], (j-i+1)*dt, d.rawdiff[i:j+1].max(), np.nanmax(np.hypot(d.tx[i:j+1],d.ty[i:j+1])) if d.tx[i:j+1].notna().any() else np.nan))
            i=j+1
        else: i+=1
    durs=np.array([c[1] for c in cl])
    whip=(np.hypot(d.tx,d.ty)>8)
    ws=np.where(whip & ~whip.shift(1,fill_value=False))[0]
    print("==",f.split('/')[-1],"big-change clusters",len(cl),"dur median %.2fs p90 %.2fs"%(np.median(durs),np.quantile(durs,.9)), "whip-pan starts",len(ws))
    print("  whip times:", ", ".join("%d:%02d"%divmod(int(d.t[k]),60) for k in ws[:40]))
    gaps=np.diff([c[0] for c in cl])
    print("  big-change gap median %.1fs"%np.median(gaps))
