import sys, wave, numpy as np
p=sys.argv[1]; w=wave.open(p); sr=w.getframerate()
a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=int(sr*0.02); n=len(a)//hop; fr=a[:n*hop].reshape(n,hop)
db=20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
sp=np.percentile(db,90)
print(f"dur={len(a)/sr:.0f}s  speech-ish level p90={sp:.1f} dBFS  p50={np.percentile(db,50):.1f}  p10={np.percentile(db,10):.1f}  p2={np.percentile(db,2):.1f}")
# low-energy runs (pauses): below p90-25 dB
thr=sp-22; low=db<thr
runs=[];r=0
for x in list(low)+[False]:
    if x: r+=1
    else:
        if r: runs.append(r*0.02)
        r=0
runs=np.array(runs); pr=runs[runs>=0.15]
print(f"pauses>=0.15s: n={len(pr)} per_min={len(pr)/(len(a)/sr/60):.1f}  median={np.median(pr):.2f}s  p90={np.percentile(pr,90):.2f}s  max={pr.max():.2f}s  >=1s:{(pr>=1).sum()}")
# level inside pauses (music bed?)
inside=db[low]; print(f"level inside pauses: median={np.median(inside):.1f} dBFS (speech p90 {sp:.1f}) -> bed is {sp-np.median(inside):.0f} dB under speech")
# spectrum in pauses vs speech: is there tonal music in pauses?
import numpy.fft as F
def spec(mask):
    idx=np.where(mask)[0][:3000]
    S=np.zeros(hop//2+1)
    for i in idx: S+=np.abs(F.rfft(fr[i]*np.hanning(hop)))**2
    return 10*np.log10(S/len(idx)+1e-12)
freqs=F.rfftfreq(hop,1/sr); sl=spec(low); ss=spec(~low)
for lo,hi in [(50,150),(150,400),(400,1000),(1000,3000),(3000,8000)]:
    m=(freqs>=lo)&(freqs<hi); print(f"  band {lo}-{hi}Hz: pause {sl[m].mean():.1f} dB / speech {ss[m].mean():.1f} dB")
