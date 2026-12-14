import sys, subprocess, numpy as np, cv2, csv
src, out = sys.argv[1], sys.argv[2]
W, H, FPS = 640, 360, 4
raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-vf",f"fps={FPS},scale={W}:{H}","-pix_fmt","bgr24","-f","rawvideo","-"],capture_output=True).stdout
F = np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
G = [cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F]
# mask out subtitle band and bottom credit (y>300) for camera estimation
mask = np.zeros((H,W),np.uint8); mask[10:300,10:630]=255
def sim(a,b):
    p = cv2.goodFeaturesToTrack(a,500,0.01,6,mask=mask)
    if p is None or len(p)<12: return None
    q, st, err = cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(21,21),maxLevel=3)
    ok = st.ravel()==1
    if ok.sum()<12: return None
    M, inl = cv2.estimateAffinePartial2D(p[ok],q[ok],method=cv2.RANSAC,ransacReprojThreshold=1.0)
    if M is None: return None
    s = np.sqrt(M[0,0]**2+M[1,0]**2); r = np.degrees(np.arctan2(M[1,0],M[0,0]))
    # translation of frame center
    c = np.array([W/2,H/2]); cc = M[:,:2]@c+M[:,2]
    return s, r, cc[0]-c[0], cc[1]-c[1], inl.mean(), int(ok.sum())
rows=[]
for i in range(len(G)-1):
    a,b = G[i],G[i+1]
    m = sim(a,b)
    hsv = cv2.cvtColor(F[i],cv2.COLOR_BGR2HSV)
    L = a[10:300]
    paper = ((L>185)&(L<245)&(hsv[10:300,:,1]<45)).mean()
    dark = (L<55).mean()
    # local change after compensation
    if m is not None and m[4]>0.5:
        s,r,tx,ty,inl,n = m
        M = cv2.getRotationMatrix2D((W/2,H/2),-r,s); M[:,2]+= [tx,ty]
        wa = cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
        d = cv2.absdiff(wa,b)[10:300,10:630]
    else:
        s=r=tx=ty=inl=n=np.nan
        d = cv2.absdiff(a,b)[10:300,10:630]
    ch = (cv2.GaussianBlur(d,(5,5),0)>28).mean()
    raw_d = cv2.absdiff(a,b)[10:300].mean()
    rows.append([i/FPS,s,r,tx,ty,inl,n,ch,raw_d,paper,dark])
with open(out,"w",newline="") as f:
    w=csv.writer(f); w.writerow(["t","scale","rot","tx","ty","inl","n","local","rawdiff","paper","dark"]); w.writerows(rows)
print("done",out,len(rows))
