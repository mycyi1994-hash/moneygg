import sys, numpy as np, pandas as pd
for f in sys.argv[1:]:
    d = pd.read_csv(f)
    ok = (d.inl>0.6)&(d.n>=30)
    tm = np.hypot(d.tx,d.ty); zs = (d.scale-1).abs()
    print(f.split('/')[-1], "rows",len(d),"reliable %.0f%%"%(ok.mean()*100))
    q = [0.1,0.25,0.5,0.75,0.9,0.95]
    print(" |t| px/0.25s quantiles", np.round(tm[ok].quantile(q).values,3))
    print(" |s-1| quantiles", np.round(zs[ok].quantile(q).values,5))
    print(" rawdiff quantiles", np.round(d.rawdiff.quantile(q).values,2))
    print(" local quantiles", np.round(d.local.quantile(q).values,4))
    st = ok&(d.rawdiff<0.05)
    print(" static frames:",st.sum(), "t q95 %.3f s q95 %.5f"%(tm[st].quantile(.95), zs[st].quantile(.95)))
