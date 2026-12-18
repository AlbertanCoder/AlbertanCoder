# one ruler for real footage and the game: what the arc, the fire, the glow and the sparks do, frame by frame
import subprocess, sys, json, numpy as np
from scipy import ndimage as ndi
W,H=640,360
def load(f,ss,t,crop=None):
    vf=f"fps=30,{crop+',' if crop else ''}scale={W}:{H}"
    p=subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-ss",str(ss),"-t",str(t),"-i",f,"-vf",vf,"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3)
def ac(x,k):
    x=np.asarray(x,float); x=x-x.mean(); return float((x[:-k]*x[k:]).mean()/max(x.var(),1e-9))
def pct(x,qs=(5,50,95)): return [round(float(np.percentile(x,q)),2) for q in qs]
def measure(a,mask=None):
    n=len(a); r,g,b=(a[...,i].astype(np.int16) for i in range(3)); lum=(r*3+g*6+b)//10
    if mask is not None: lum=lum*mask; r=r*mask; g=g*mask; b=b*mask
    wh=np.minimum(np.minimum(r,g),b)>232
    fire=(r>150)&(r>g+35)&(g>b+25)&~wh
    blue=(b>90)&(b>r+30)&(b>=g-10)&~wh
    A=wh.reshape(n,-1).sum(1).astype(float); F=fire.reshape(n,-1).sum(1).astype(float); B=blue.reshape(n,-1).sum(1).astype(float); lit=A>12
    o={"frames":n,"white_gone_share":round(float(1-lit.mean()),3)}
    o["white_size_swing_p95_over_p5"]=round(float(np.percentile(A[lit],95)/max(np.percentile(A[lit],5),1)),1)
    o["white_same_next_frame"]=round(ac(A,1),2)
    st=[];cx=[];cy=[];sp=[];spl=[];fa=[];fst=[];fh=[]
    for i in range(0,n,2):
        if lit[i]:
            ys,xs=np.nonzero(wh[i]); c=np.cov(np.vstack([xs,ys])); ev=np.sort(np.linalg.eigvalsh(c)); st.append(np.sqrt(ev[1]/max(ev[0],.2))); cx.append(xs.mean()); cy.append(ys.mean())
        # sparks: small bright things well away from the arc and the fire
        big=ndi.binary_dilation(wh[i]|fire[i],iterations=6); s=(lum[i]>70)&~big; lab,k=ndi.label(s)
        if k:
            sz=ndi.sum(s,lab,range(1,k+1)); ok=(sz<=60); sp.append(int(ok.sum()))
            for sl in [x for x,o_ in zip(ndi.find_objects(lab),ok) if o_][:40]: spl.append(max(sl[0].stop-sl[0].start,sl[1].stop-sl[1].start))
        else: sp.append(0)
        if F[i]>40:
            ys,xs=np.nonzero(fire[i]); c=np.cov(np.vstack([xs,ys])); ev=np.sort(np.linalg.eigvalsh(c)); fst.append(np.sqrt(ev[1]/max(ev[0],.2)))
            # how full the fire is: its area over the box it sits in (a smooth teardrop is full, a torn flame is not)
            fh.append(len(xs)/max((xs.max()-xs.min()+1)*(ys.max()-ys.min()+1),1))
    med=np.median(A[lit]); u=np.sqrt(med)
    o["white_stretch"]=round(float(np.median(st)),2); o["white_wanders_in_own_widths"]=round(float(np.hypot(np.std(cx),np.std(cy))/u),2)
    o["fire_area_over_white"]=pct(F[lit]/np.maximum(A[lit],1)); o["fire_size_swing"]=round(float(np.percentile(F,95)/max(np.percentile(F,5),1)),1); o["fire_same_next_frame"]=round(ac(F,1),2); o["fire_same_after_10"]=round(ac(F,10),2)
    o["fire_stretch"]=round(float(np.median(fst)),2) if fst else None; o["fire_fullness"]=round(float(np.median(fh)),2) if fh else None
    m=fire; o["fire_colour_rgb"]=[int(a[...,i][m].mean()) for i in range(3)] if m.any() else None
    o["fire_brightness_spread"]=round(float(np.std(lum[m])/max(np.mean(lum[m]),1)),2) if m.any() else None
    o["blue_area_over_white"]=pct(B[lit]/np.maximum(A[lit],1)); o["blue_same_next_frame"]=round(ac(B,1),2)
    mb=blue; o["blue_colour_rgb"]=[int(a[...,i][mb].mean()) for i in range(3)] if mb.any() else None
    o["sparks_per_frame"]=pct(sp); o["spark_length_over_white_width"]=round(float(np.median(spl)/u),2) if spl else None
    o["black_share_of_picture"]=round(float((lum<14).mean()),2); o["picture_brightness_swing"]=round(float(np.percentile(lum.reshape(n,-1).mean(1),95)/max(np.percentile(lum.reshape(n,-1).mean(1),5),.5)),1)
    return o
if __name__=="__main__":
    S="study/"; G=sys.argv[1] if len(sys.argv)>1 else None
    segs=[("real 7010 fill close (xK)",S+"v/xKtuxoLA1BY.mp4",54,40,None),("real pipe, 6 inch (d8)",S+"v/d8BYcS1mW9Y.mp4",398,20,None),("real 8010 fill (FyM)",S+"a/FyM4wm0cdQM_v.mp4",1125,40,"crop=iw:ih*0.86:0:0"),("real 8010 cap (FyM)",S+"a/FyM4wm0cdQM_v.mp4",1300,40,"crop=iw:ih*0.86:0:0")]
    if G: segs.append(("GAME",G,0,10,"crop=1280:720:320:0"))
    out={}
    for name,f,ss,t,crop in segs: out[name]=measure(load(f,ss,t,crop))
    json.dump(out,open(S+"arc/arc_compare.json","w"),indent=1)
    keys=list(next(iter(out.values())).keys())
    for k in keys: print(k.ljust(34),"  |  ".join(str(out[n][k]) for n in out))
    print("columns:"," | ".join(out))
