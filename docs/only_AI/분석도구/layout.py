import sys, subprocess, numpy as np, cv2
W,H=320,180
for src in sys.argv[1:]:
    raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-vf",f"fps=1,scale={W}:{H}","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
    R=[]
    for f in F:
        a=f[:155].astype(np.int16)   # above subtitles
        L=a.mean(2); s=(a.max(2)-a.min(2))
        paper=(L>185)&(L<245)&(s<40); dark=L<55
        if paper.mean()>0.35: bg=paper; kind='paper'
        elif dark.mean()>0.35: bg=dark; kind='dark'
        else: R.append(('photo',1.0,1.0,0.5,0.5,1,1.0)); continue
        fg=(~bg).astype(np.uint8)
        fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
        n,lab,st,cen=cv2.connectedComponentsWithStats(fg)
        big=[i for i in range(1,n) if st[i,4]>0.004*W*155]
        fill=fg.mean()
        if big:
            ys,xs=np.where(np.isin(lab,big))
            bb=(xs.max()-xs.min())*(ys.max()-ys.min())/(W*155)
            cx=xs.mean()/W; cy=ys.mean()/155
            largest=max(st[i,4] for i in big)/(W*155)
        else: bb=cx=cy=largest=0
        R.append((kind,fill,bb,cx,cy,len(big),largest))
    import collections
    k=[r[0] for r in R]
    print("==",src.split('/')[-2], collections.Counter(k))
    for kind in ('paper','dark'):
        rr=np.array([r[1:] for r in R if r[0]==kind],float)
        if len(rr)==0: continue
        q=lambda c:np.round(np.quantile(rr[:,c],[.1,.5,.9]),2)
        print(" %s: fill %s  bbox %s  cx %s  cy %s  blobs %s  largest %s"%(kind,q(0),q(1),q(2),q(3),q(4),q(5)))
        print("   low-fill(<8%%) seconds %d (%.0f%%)"%((rr[:,0]<0.08).sum(),(rr[:,0]<0.08).mean()*100))
