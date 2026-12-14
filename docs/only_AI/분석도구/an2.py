import sys, numpy as np, pandas as pd
def runs(mask):
    out=[];r=0
    for m in list(mask)+[False]:
        if m: r+=1
        elif r: out.append(r); r=0
    return np.array(out)
for f in sys.argv[1:]:
    d = pd.read_csv(f); dt=0.25; T=len(d)*dt
    ok = (d.inl>0.6)&(d.n>=30)
    tm = np.hypot(d.tx,d.ty).where(ok,0); zs=(d.scale-1).where(ok,0)
    mv = (tm>0.05)|(zs.abs()>0.0002)
    mvN = (tm>0.25)|(zs.abs()>0.0008)
    zoomdom = (zs.abs()*300 > tm)
    print("==",f.split('/')[-1], "dur %.0fs"%T)
    print(" camera moving(any) %.0f%%  noticeable %.0f%%"%(mv.mean()*100, mvN.mean()*100))
    print("  of noticeable: zoom-dominant %.0f%% pan-dominant %.0f%%"%((mvN&zoomdom).sum()/mvN.sum()*100, (mvN&~zoomdom).sum()/mvN.sum()*100))
    z = zs[mvN&zoomdom]; p = tm[mvN&~zoomdom]
    print("  zoom: push-in %.0f%% pull-out %.0f%%, median rate %.2f%%/s, p90 %.2f%%/s"%((z>0).mean()*100,(z<0).mean()*100, z.abs().median()*4*100, z.abs().quantile(.9)*4*100))
    print("  pan: median %.1f px/s (=%.1f%% width/s), p90 %.1f px/s"%(p.median()*4, p.median()*4/640*100, p.quantile(.9)*4))
    # direction of pans
    tx=d.tx.where(mvN&~zoomdom); ty=d.ty.where(mvN&~zoomdom)
    horiz = (tx.abs()>ty.abs()).sum()/ (mvN&~zoomdom).sum()
    print("  pan horizontal-dominant %.0f%%; content moves left (camera right) %.0f%%"%(horiz*100, (tx<0).sum()/(mvN&~zoomdom).sum()*100))
    rm = runs(mv)*dt
    print("  camera-move runs: n=%d median %.1fs p90 %.1fs max %.1fs"%(len(rm), np.median(rm), np.quantile(rm,.9), rm.max()))
    # frozen: no camera motion & little local change
    still = (~mv)&(d.local<0.002)&(d.rawdiff<0.6)
    rs = runs(still)*dt
    for L in (1,2,3,4,6):
        print("  frozen runs >=%ds: %d"%(L,(rs>=L).sum()), end=";")
    print(" total frozen %.0f%% of time, max %.1fs"%(rs[rs>=1].sum()/T*100, rs.max()))
    # new element events
    ev = d.local>0.01
    starts = np.where(ev & ~ev.shift(1,fill_value=False))[0]*dt
    gaps = np.diff(starts)
    print("  local-change events: %d, every %.1fs median gap %.1fs p90 %.1fs max %.1fs"%(len(starts), T/len(starts), np.median(gaps), np.quantile(gaps,.9), gaps.max()))
    cuts = (d.rawdiff>25)&(d.inl<0.3)
    cs = np.where(cuts & ~cuts.shift(1,fill_value=False))[0]
    print("  hard-cut-like big changes: %d"%len(cs))
    bg = np.where(d.paper>0.4,"paper",np.where(d.dark>0.4,"dark","other"))
    for k in ("paper","dark","other"): print("  bg %s %.0f%%"%(k,(bg==k).mean()*100), end="")
    print()
    # bg runs
    seg=[];cur=bg[0];L=0
    for b in bg:
        if b==cur: L+=1
        else: seg.append((cur,L*dt)); cur=b; L=1
    seg.append((cur,L*dt))
    big=[s for s in seg if s[1]>=3]
    print("  bg switches (segments>=3s): %d, median len %.1fs"%(len(big), np.median([s[1] for s in big])))
