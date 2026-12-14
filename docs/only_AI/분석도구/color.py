import sys, subprocess, numpy as np, cv2
from sklearn.cluster import KMeans
W,H=320,180
allpx=[];paperpx=[];darkpx=[];sat=[]
for src in sys.argv[1:]:
    raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-vf",f"fps=1/2,scale={W}:{H}","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
    for f in F:
        a=f[5:150].reshape(-1,3).astype(np.float32)   # exclude subtitle band
        L=a.mean(1); mx=a.max(1); mn=a.min(1); s=(mx-mn)/np.maximum(mx,1)
        pap=(L>185)&(L<245)&(s<0.18)
        drk=L<55
        if pap.mean()>0.4: paperpx.append(a[pap][::7])
        if drk.mean()>0.4: darkpx.append(a[drk][::7])
        allpx.append(a[~pap&~drk][::5])
P=np.concatenate(paperpx); D=np.concatenate(darkpx); A=np.concatenate(allpx)
hexf=lambda c:'#%02x%02x%02x'%tuple(int(round(x)) for x in c)
print("paper median",hexf(np.median(P,0)),"p10",hexf(np.quantile(P,.1,0)),"p90",hexf(np.quantile(P,.9,0)))
print("dark median",hexf(np.median(D,0)),"p10",hexf(np.quantile(D,.1,0)),"p90",hexf(np.quantile(D,.9,0)))
# ink colors: saturated non-paper pixels
lab=cv2.cvtColor(A.reshape(-1,1,3).astype(np.uint8),cv2.COLOR_RGB2LAB).reshape(-1,3).astype(np.float32)
mx=A.max(1);mn=A.min(1);s=(mx-mn)/np.maximum(mx,1)
idx=np.random.default_rng(0).choice(len(A),min(len(A),300000),replace=False)
km=KMeans(14,n_init=3,random_state=0).fit(lab[idx])
cnt=np.bincount(km.labels_,minlength=14)/len(idx)
for k in np.argsort(-cnt):
    m=A[idx][km.labels_==k]; c=np.median(m,0); ss=np.median(s[idx][km.labels_==k])
    print("cluster %s share %.1f%% sat %.2f"%(hexf(c),cnt[k]*100,ss))
# saturated accents only
sel=s>0.35
lab2=lab[sel]; A2=A[sel]
idx2=np.random.default_rng(1).choice(len(A2),min(len(A2),200000),replace=False)
km2=KMeans(8,n_init=3,random_state=0).fit(lab2[idx2])
cnt2=np.bincount(km2.labels_,minlength=8)/len(idx2)
print("-- saturated accents (sat>0.35, %.1f%% of non-bg px)"%(sel.mean()*100))
for k in np.argsort(-cnt2):
    print("  %s %.1f%%"%(hexf(np.median(A2[idx2][km2.labels_==k],0)),cnt2[k]*100))
