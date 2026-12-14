import sys, subprocess, numpy as np
p = sys.argv[1]; W, H = 160, 90
raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"fps=4,scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True).stdout
f = np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.int16)
d = np.abs(np.diff(f,axis=0)).mean(axis=(1,2))   # per 0.25s
sec = d[:len(d)//4*4].reshape(-1,4).max(axis=1)
moving = sec > 0.6
# longest still run
run=best=0
for m in moving:
    run = 0 if m else run+1; best=max(best,run)
still2 = 0; run=0
for m in list(moving)+[True]:
    if not m: run+=1
    else:
        if run>=2: still2+=1
        run=0
big = (d>12).sum()
print(f"seconds={len(sec)} moving={moving.mean()*100:.0f}% longest_still={best}s still_runs>=2s={still2} big_changes={big} (~every {len(sec)/max(big,1):.1f}s)")
