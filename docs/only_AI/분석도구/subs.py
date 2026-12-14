import sys, subprocess, numpy as np
W,H=640,360; FPS=10
for src in sys.argv[1:]:
    raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-vf",f"fps={FPS},crop=640:26:0:320,format=gray","-f","rawvideo","-"],capture_output=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,26,W)
    txt=(F>243)
    # text rows / extents
    cols=txt.any(1)            # (n, W)
    has=cols.sum(1)>20
    widths=[]; 
    for c in cols[has]:
        xs=np.where(c)[0]; widths.append(xs.max()-xs.min())
    widths=np.array(widths)
    rows=txt.any(2)
    ys=[np.where(r)[0] for r in rows[has]]
    ytop=np.median([y.min() for y in ys])+320; ybot=np.median([y.max() for y in ys])+320
    # change detection
    d=np.array([ (txt[i]^txt[i-1]).sum() for i in range(1,len(txt))])
    ch=np.where(d>120)[0]+1
    ev=[ch[0]]
    for c in ch[1:]:
        if c-ev[-1]>3: ev.append(c)
    ev=np.array(ev)/FPS
    dur=np.diff(ev); dur=dur[(dur>0.4)&(dur<15)]
    print("==",src.split('/')[-2])
    print(" subtitle present %.0f%% of time; text y %d-%d of 360 (center %.1f%%), cap height ~%dpx (%.1f%% of H)"%(has.mean()*100,ytop,ybot,(ytop+ybot)/2/360*100,ybot-ytop,(ybot-ytop)/360*100))
    print(" text width px@640: median %d p90 %d max %d -> est chars(10px/char) median %d p90 %d max %d"%(np.median(widths),np.quantile(widths,.9),widths.max(),np.median(widths)/10,np.quantile(widths,.9)/10,widths.max()/10))
    print(" subtitle changes %d -> mean shown %.2fs median %.2fs p10 %.2fs p90 %.2fs"%(len(ev),dur.mean(),np.median(dur),np.quantile(dur,.1),np.quantile(dur,.9)))
