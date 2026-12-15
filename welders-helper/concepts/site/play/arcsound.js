'use strict';
// play/arcsound.js: the sound of your own arc in the pipe, following the weld (Shad 15 Dec: "sizzling bacon... but it's in a tube").
// Matched by ear-measure to a real 12 inch downhill root: steady crackle, flat from 1.2 to 10 kHz, with a hollow body at 250 to 800 Hz. A 12 inch
// pipe rings across itself at about 620, 1030 and 1300 Hz, so the arc is also played through a pipe made of those. All made in code except the
// arc recording the game already had (parts/snd/CREDITS.txt).
//  kh     the keyhole, mm: open, and more of the arc blows through and roars inside the pipe
//  chill  0..1 too cold: it stutters, spits and drops out, duller and lower
//  lng    0..1 the arc pulled long: loud, harsh and out in the open instead of down in the pipe
//  stuck  the rod's frozen to the weld: no arc, the machine grunting into a dead short
// make(ctx,dest,rec) builds it on any audio context, so the test clips are made with the very same sound: {set(p,t), pop(t,k), snap(t)}
(function(){
function rng(s){return()=>{s=s*16807%2147483647;return s/2147483647}}
function buf(c,secs,fn,seed){const n=c.sampleRate*secs|0,b=c.createBuffer(1,n,c.sampleRate);fn(b.getChannelData(0),c.sampleRate,rng(seed));return b}
const norm=(d,r)=>{let s=0;for(const v of d)s+=v*v;s=r/Math.sqrt(s/d.length||1);for(let i=0;i<d.length;i++)d[i]*=s};
// crackle: noise chopped by the metal crossing the arc, at random, most of it 60 to 300 times a second
function crackle(d,sr,r){let e=.6,t=.6,n=0,l=0;for(let i=0;i<d.length;i++){if(--n<=0){n=sr/(60+r()*r()*420);t=.45+r()*.65+(r()<.05?1.1:0)}e+=(t-e)*.02;const w=r()*2-1;l+=(w-l)*.75;d[i]=l*e}norm(d,.2)}
// bacon: fat little spits, each one a ringing tick
function bacon(d,sr,r){for(let k=0,N=d.length/sr*34;k<N;k++){const p=r()*d.length|0,f=1400+r()*r()*4200,a=.25+r()*r()*1.6,q=sr*(.0012+r()*.005),L=q*6|0;for(let i=0;i<L;i++){const j=(p+i)%d.length;d[j]+=a*Math.exp(-i/q)*(Math.sin(i*f*6.283/sr)*.5+(r()*2-1)*.6)}}norm(d,.13)}
function noise(d,sr,r){let l=0;for(let i=0;i<d.length;i++){l+=((r()*2-1)-l)*.5;d[i]=l}norm(d,.2)}
// the pipe: the rings across it, and the sound running to the open ends and back
function pipe(d,sr,r){const M=[[620,.16,1],[655,.11,.5],[1030,.10,.55],[1295,.08,.4],[410,.12,.45],[1790,.05,.2]];for(let i=0;i<d.length;i++){const t=i/sr;let v=0;for(const m of M)v+=m[2]*Math.exp(-t/m[1])*Math.sin(6.283*m[0]*t);d[i]=v*.5+(r()*2-1)*Math.exp(-t/.10)*.5}
 for(const[t,g]of[[.035,.5],[.071,.38],[.106,.2],[.142,.12]]){const o=t*sr|0;for(let i=d.length-1;i>=o;i--)d[i]+=d[i-o]*g*.5}for(let i=0;i<d.length;i++)d[i]*=1-i/d.length;let s=0;for(const v of d)s+=v*v;s=1/Math.sqrt(s);for(let i=0;i<d.length;i++)d[i]*=s}
function make(c,dest,rec){const G=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g},F=(type,f,q,to,gain)=>{const b=c.createBiquadFilter();b.type=type;b.frequency.value=f;b.Q.value=q;if(gain!=null)b.gain.value=gain;b.connect(to);return b};
 const play=(b,to,rate=1)=>{const s=c.createBufferSource();s.buffer=b;s.loop=true;s.playbackRate.value=rate;s.connect(to);s.start(0);return s};
 const out=G(1,dest),lp=F('lowpass',11000,.4,out),gate=G(0,lp),tail=G(0,out);
 const near=G(1,gate),cv=c.createConvolver();cv.normalize=false;cv.buffer=buf(c,.7,pipe,11);const wet=G(.5,out),wl=F('lowpass',2600,.5,wet);cv.connect(wl);const send=G(.5,cv);gate.connect(send);
 const cr=G(.62,F('highpass',700,.5,near));play(buf(c,5.3,crackle,21),cr);
 const bc=G(.8,near),bb=buf(c,7.1,bacon,31);play(bb,bc);const bt=G(1,tail);play(bb,F('highpass',1800,.5,bt),1.31);
 if(rec){const e=F('highshelf',4500,.7,near,-7),r=G(1.1,F('peaking',1500,.8,e,6));play(rec,r)}
 // the arc blowing through the hole, inside the pipe
 const nz=buf(c,4.7,noise,41),jet=G(0,out);play(nz,F('bandpass',560,1.1,G(2.1,jet)));play(nz,F('bandpass',330,1.2,G(1.9,jet)),.83);
 // a dead short: the machine's hum
 const hum=G(0,out),hl=F('lowpass',900,.8,hum);for(const[f,g]of[[120,.10],[240,.07],[361,.035],[121.3,.05]]){const o=c.createOscillator();o.type='sawtooth';o.frequency.value=f;o.connect(G(g,hl));o.start(0)}
 const r=rng(77);let on=false,drop=0,lt=-1;
 const to=(p,v,t,k)=>p.setTargetAtTime(v,t,k);
 return{out,set(p,t){const dt=lt<0?.05:Math.min(.2,t-lt);lt=t;const ch=p.chill||0,kh=Math.max(0,Math.min(1.3,((p.kh||1.6)-1.5)/2.4)),a=!!p.on&&!p.stuck;
   if(drop>0)drop-=dt;else if(a&&r()<dt*9*ch*ch)drop=.04+r()*.16;
   const lg=p.lng||0,br=a&&!(drop>0)?(.85+.3*r()-.25*ch)*(1+.75*lg)*(1+(r()-.5)*.9*lg):a?.10:0;to(gate.gain,br,t,a?.02:.018);if(on&&!a)to(tail.gain,p.stuck?.05:.20,t,.01);else if(!a)to(tail.gain,0,t,.75);else to(tail.gain,0,t,.05);on=a;
   to(lp.frequency,9000-4500*ch+7000*lg,t,.08);to(send.gain,(.34+.55*kh)*(1-.75*lg),t,.10);to(jet.gain,a&&!(drop>0)?(.16+.95*kh*kh)*(1-.8*lg)*(.8+.4*r())*(1-.7*ch):0,t,.05);to(bc.gain,.7+1.3*ch,t,.1);to(hum.gain,p.stuck?.9:0,t,p.stuck?.03:.05)},
  pop(t,k=1){const s=c.createBufferSource(),g=c.createGain();s.buffer=bb;g.gain.setValueAtTime(1.5*k,t);g.gain.exponentialRampToValueAtTime(.001,t+.12);s.playbackRate.value=.55+r()*.4;s.connect(g);g.connect(out);g.connect(cv);s.start(t,r()*6,.14)},
  snap(t){const s=c.createBufferSource(),g=c.createGain();s.buffer=nz;g.gain.setValueAtTime(3.2,t);g.gain.exponentialRampToValueAtTime(.001,t+.06);s.connect(g);g.connect(out);g.connect(cv);s.start(t,r()*3,.08)}}}
// live: made the first time your arc lights after the phone's let sound start
let A=null,want=false;
function live(){const L=window.SITE_SOUND&&SITE_SOUND.live,c=L&&L.ctx;if(!c||c.state!=='running')return null;if(!A){if(!L.buf||!L.buf.arc&&!want){want=true;setTimeout(()=>want=2,4000);}if(!L.buf.arc&&want!==2)return null;A=make(c,(()=>{const g=c.createGain();g.gain.value=.19;g.connect(L.master);return g})(),L.buf.arc)}return A}
window.ARCSND={make,set(p){const a=live();if(a)a.set(p,a.out.context.currentTime)},pop(k){const a=A;if(a)a.pop(a.out.context.currentTime,k)},snap(){const a=A;if(a)a.snap(a.out.context.currentTime)}};
})();
