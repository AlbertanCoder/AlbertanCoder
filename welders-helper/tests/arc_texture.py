"""How an arc's sound is made up, measured: hard hits a second, how far they stand out, how long they last, where the energy sits. Any sound or video file.
Real arcs (research/real_weld_study_2.md): hits 30 to 80 (middle 60), hi 3 to 4, kurt 7 to 20, wid .5 to 1. Grinding: hits 0. Clip 6, the "sizzling eggs": hits 28, hi 2.6, kurt 4.7.
Run: python tests/arc_texture.py file [file ...]"""
import sys, subprocess, numpy as np
SR = 32000; W = 2 * SR
B=[(80,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,7000),(7000,12000)]
fr=np.fft.rfftfreq(W,1/SR);MASK=[(fr>=a)&(fr<b) for a,b in B];band=(fr>=80)&(fr<12000)
def feat(x):
    X=np.fft.rfft(x);tot=(abs(X[band])**2).sum()+1e-12;lv=[10*np.log10((abs(X[m])**2).sum()/tot+1e-9) for m in MASK]
    y=np.fft.irfft(np.where(fr>=400,X,0),W);e=np.sqrt(np.convolve(y*y,np.ones(32)/32,'same'))[::16]  # 1 ms window, 2000 Hz
    md=np.median(e)+1e-9;k=((y/y.std())**4).mean();on=e>2*md;st=np.flatnonzero(on[1:]&~on[:-1]);ee=e-e.mean();E=abs(np.fft.rfft(ee*np.hanning(len(ee))))**2;f=np.fft.rfftfreq(len(ee),1/2000)
    mod=[100*E[(f>=a)&(f<b)].sum()/E[(f>=1)&(f<500)].sum() for a,b in ((1,6),(6,20),(20,60),(60,150),(150,500))]
    z=np.fft.irfft(np.where(fr>=2500,X,0),W);ez=np.sqrt(np.convolve(z*z,np.ones(6)/6,'same'));pk=[int(i*800+ez[i*800:i*800+800].argmax()) for i in range(W//800)];wd=[]
    for i in pk:
        h=ez[i]/3;l=i
        while l>0 and ez[l]>h: l-=1
        j=i
        while j<W-1 and ez[j]>h: j+=1
        wd.append((j-l)/SR*1000)
    sl=np.sqrt(np.convolve(z*z,np.ones(3200)/3200,'same'))[1600:-1600:400]
    # how dead it goes between hits, and how far the hits stick out
    return dict(lv=[round(v) for v in lv],kurt=round(float(k),1),hits=round(len(st)/2,1),lo=round(float(np.percentile(e,10)/md),2),hi=round(float(np.percentile(e,99)/md),1),var=round(float(e.std()/e.mean()),2),wid=round(float(np.median(wd)),2),crest=round(float(abs(y).max()/y.std()),1),swell=round(float(sl.std()/sl.mean()),2),mod=[round(m) for m in mod])
def load(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4")
if __name__ == "__main__":
    for f in sys.argv[1:]:
        x = load(f); Q = [feat(x[i:i + W] - x[i:i + W].mean()) for i in range(0, len(x) - W + 1, SR) if x[i:i + W].std() > 1e-3]
        print(f, {k: np.round(np.median([q[k] for q in Q], axis=0), 2).tolist() for k in Q[0]})
