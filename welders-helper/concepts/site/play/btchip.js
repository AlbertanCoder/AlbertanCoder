'use strict';
// play/btchip.js: chip and brush between the B test's passes (Shad 12 Dec, the B test: "Rod oven, chip and brush"). 7018 leaves a crust of
// slag over every pass. On the test you knock it off with the chipping hammer and wire-brush it bright before the next pass goes on, root to
// cap. Slag you leave gets buried under the next pass, and a side bend opens up on it (the grading in play/btest.js reads where).
// Job clean_<pass> after each pass (play/btest.js puts them in the job list): your finger drags the hammer along the joint, all the way round,
// and the view follows it. The crust comes off under it as you go: the hammer knocks off the thick of it, the brush takes it to bright. Go too
// quick and some stays. The ring at the side is the whole joint (12 at the top): grey is crust, green is clean. It finishes on its own once
// it's clean all round, or tap Done.
//  PLAY.job.clean_<pass> = {slagLeft:[clocks], left:[crust per bin, 0 to 1], time, line}
// Test hooks: BTC.bot(1) sweeps round steadily, slower on crust (clean); bot(0) races round once and quits (slag left); null: off.
// play/btest.js's BT.bot hands its setting on when it starts a clean job.
(function(){
if(!window.BTEST)return;
const PLAY=window.PLAY,S=PLAY.state,$=id=>document.getElementById(id),V=(x,y,z)=>new THREE.Vector3(x,y,z),TAU=Math.PI*2;
const NB=48/* bins round the joint, 11 mm each */,HW=1.6/* the tool's bite either side, bins */,W_MAX=2.4/* fastest the tool follows your finger, rad/s */,
 RATE=1.6/* crust off per second right under it: a steady lap of about 12 s gets it all */;
const PASSN=['root','hot','fill1','fill2','cap'],NAME={root:'the root',hot:'the hot pass',fill1:'the first fill',fill2:'the second fill',cap:'the cap'},
 DONE={root:'Root',hot:'Hot pass',fill1:'First fill',fill2:'Second fill',cap:'Cap'};
const SL={};for(const n of PASSN)SL[n]=new Float32Array(NB).fill(1);
const B={n:null,on:false,dir:1,glide:0,ph:0,target:0,phc:0,pid:null,lx:0,ly:0,touch:false,touched:false,t:0,bot:null,b:null,botOn:false,knock:0,doneT:0,pct:0,fov0:60};
const binOf=ph=>(Math.floor(((ph/TAU)%1+1)%1*NB)%NB+NB)%NB,phOfBin=k=>(k+.5)/NB*TAU;
function at(A,ph){const f=((ph/TAU)%1+1)%1*NB-.5,k=Math.floor(f),a=f-k;return A[(k+NB)%NB]*(1-a)+A[(k+1)%NB]*a}
const clockOf=ph=>window.WELD?WELD.clockOf(((ph%TAU)+TAU)%TAU):12;
const clocksWhere=(A,f)=>{const s=new Set();for(let k=0;k<NB;k++)if(f(A[k]))s.add(clockOf(phOfBin(k)));return[...s].sort((a,b)=>a-b)};
const list=a=>a.slice(0,3).map(c=>c+" o'clock").join(', ').replace(/, ([^,]*)$/,' and $1');
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),ease=f=>f<.5?2*f*f:1-2*(1-f)*(1-f),mix=(a,b,f)=>a+(b-a)*f;
const job=n=>'clean_'+n;
// ---------- the crust on each pass: the root's and the hot pass's ribbons (play/weld.js beadGeo) go dark over their own colours; the fills
// and the cap have play/fillcap.js's paint (1 crust, 0 bright)
const C0=new WeakMap();
function ribbons(n){const W=window.WELD;if(n==='root')return W.BEAD;if(n==='hot')return window.BT&&BT.hot?BT.hot().beads:[];return null}
function paint(n){const A=SL[n],fn=ph=>at(A,ph);if(n!=='root'&&n!=='hot'){if(window.FILLCAP)FILLCAP.paint(n,fn);return}
 const W=window.WELD,R=ribbons(n);if(!W||!R)return;
 R.forEach((Bd,s)=>{const C=Bd.g.attributes.color,M=Math.round(C.count/(W.N+1));let c0=C0.get(Bd.g);if(!c0){c0=C.array.slice();C0.set(Bd.g,c0)}
  for(let i=0;i<=W.N;i++){const sl=cl(fn(W.phAt(s+1,i/W.N)),0,1);
   for(let k=0;k<M;k++){const o=(i*M+k)*3,cr=k<1||k>M-2?.03:.055;/* the crust: near black at the toes, dark grey over the crown */
    for(let j=0;j<3;j++){const br=Math.min(1,c0[o+j]*1.3+.08);/* brushed: brighter than it came off the rod */C.array[o+j]=br+(cr*(1-.03*j)-br)*sl}}}
  C.needsUpdate=true})}
// a pass that's just gone in crusts over; a pass the start skipped (?at=) comes up already clean
const crusted={};
function crustCheck(){for(const n of PASSN){if(crusted[n]||!PLAY.job[n])continue;const c=PLAY.job[job(n)];if(c&&!c.skipped)continue;
  crusted[n]=true;SL[n].fill(c&&c.skipped?0:1);paint(n)}}
// ---------- the tools: the booth's own chipping hammer and wire brush (parts/booth.js), copies in your hands while you work, set in the
// joint's own frame (play/weld.js jf: the joint in its x-y plane, the pipe along z, the coupon's free end toward -z)
let HM=null,BR=null,built=false,panel=null,pctx=null,ptxt=null,cue=null,doneLabel='Done';
function build(){const W=window.WELD,BO=window.BOOTH;if(!W||!W.jf||!BO||!BO.hammer||!BO.brush)return;
 HM=BO.hammer.group.clone(true);BR=BO.brush.group.clone(true);for(const o of[HM,BR]){o.visible=false;o.position.set(0,0,0);o.rotation.set(0,0,0);o.scale.set(1,1,1);W.jf().add(o)}
 built=true}
// the bead's crown off the pipe's centre, m (the fills' and cap's from play/fillcap.js's shapes; the root sits deep in the V on the coupon)
const topR=n=>{const p=window.FILLCAP&&FILLCAP.P[n];return n==='root'?PR-.006:n==='hot'?PR-.0034:p?PR-p.base+p.crown+(n==='cap'?p.base:0):PR};
const _a=V(0,0,0),_b=V(0,0,0),_c=V(0,0,0),_n=V(0,0,0),_t=V(0,0,0),_p=V(0,0,0),_q=V(0,0,0),_l=V(0,0,0),_m=new THREE.Matrix4();
// the hammer: the chisel end (+x) down on the crust, the head leaning in from the far side, the spring handle back along the joint below it; it knocks
// about six times a second while you drag it. The brush: bristles (-y) down on the bead, the handle along the joint behind them, scrubbing.
function pose(dt,under,work){const ph=B.ph,s=Math.sin(ph),c=Math.cos(ph),R=topR(B.n);_n.set(s,c,0);_t.set(c,-s,0);_c.set(s*R,PY+c*R,0);
 const ham=under>.35;HM.visible=B.on&&ham;BR.visible=B.on&&!ham;
 if(ham){B.knock=(B.knock+dt*(work?6:1.2))%1;const lift=.004+(work?.022:.012)*Math.pow(Math.sin(B.knock*Math.PI),2);
  _a.copy(_n).add(_q.set(0,0,.9)).normalize().negate();_q.copy(_t).negate();_b.crossVectors(_q,_a);_m.makeBasis(_a,_b,_q);HM.quaternion.setFromRotationMatrix(_m);
  HM.position.copy(_c).addScaledVector(_a,-(.1+lift))}
 else{const scrub=work?.009*Math.sin(B.t*26):0;_m.makeBasis(_t,_n,_q.set(0,0,1));BR.quaternion.setFromRotationMatrix(_m);
  BR.position.copy(_c).addScaledVector(_t,-.0825+scrub).addScaledVector(_n,.04+.001)}}
// ---------- the view: out from the bead and off toward the coupon's free end, the joint running up the screen into the tool
const LO=new THREE.PerspectiveCamera(),g0={p:V(0,0,0),q:new THREE.Quaternion()},g1={p:V(0,0,0),q:new THREE.Quaternion()};
const portrait=()=>innerWidth/innerHeight<1;
function frame(){const W=window.WELD,ph=B.phc,s=Math.sin(ph),c=Math.cos(ph),R=topR(B.n),d=portrait()?.15:.13;
 _c.set(s*R,PY+c*R,0);_n.set(s,c,0);_t.set(c,-s,0);
 _p.copy(_c).addScaledVector(_n,d).addScaledVector(_t,-.04).add(_q.set(0,0,-d*.55));W.toW(_p);W.toW(_l.copy(_c).addScaledVector(_t,.02));W.toWD(_q.copy(_t));
 LO.position.copy(_p);LO.up.copy(_q);LO.lookAt(_l);g1.p.copy(_p);g1.q.copy(LO.quaternion)}
function scr(v){_p.copy(v).project(cam);return[(_p.x+1)/2*innerWidth,(1-_p.y)/2*innerHeight]}
// your finger drags the tool along the joint: finger travel along the bead's line on screen moves it the same distance
function drag(dx,dy){const W=window.WELD,s=Math.sin(B.ph),c=Math.cos(B.ph),R=topR(B.n);const[x0,y0]=scr(W.toW(_a.set(s*R,PY+c*R,0)));
 const[x1,y1]=scr(W.toW(_a.set(s*R+c*.01,PY+c*R-s*.01,0))),tx=x1-x0,ty=y1-y0,L2=tx*tx+ty*ty;if(L2<1)return;B.target+=cl((dx*tx+dy*ty)/L2,-6,6)*.01/R}
const GF=()=>window.CREW_S&&CREW_S.byId&&CREW_S.byId.griff;
const TOOL={body:false,
 ptr(type,e){if(type==='lost'){B.pid=null;B.touch=false;return}
  if(type==='down'){B.touched=true;if(B.pid!=null||B.dir<0)return;B.pid=e.pointerId;B.lx=e.clientX;B.ly=e.clientY;B.touch=true;B.target=B.ph;return}
  if(e.pointerId!==B.pid)return;if(type==='move'){drag(e.clientX-B.lx,e.clientY-B.ly);B.lx=e.clientX;B.ly=e.clientY}if(type==='up'){B.pid=null;B.touch=false}},
 cam(dt){B.glide=cl(B.glide+B.dir*dt/.7,0,1);const f=ease(B.glide);B.phc+=(B.ph-B.phc)*(1-Math.exp(-dt*10));frame();
  cam.position.lerpVectors(g0.p,g1.p,f);cam.quaternion.copy(g0.q).slerp(g1.q,f);
  const fz=mix(B.fov0,portrait()?48:40,f);if(Math.abs(cam.fov-fz)>.01){cam.fov=fz;cam.updateProjectionMatrix()}
  if(B.dir<0&&B.glide<=0){PLAY.tool=null;B.on=false;HM.visible=BR.visible=false;const g=GF();if(g)g.root.visible=true;
   const BO=window.BOOTH;if(BO){BO.hammer.group.visible=BO.brush.group.visible=true}cam.fov=B.fov0;cam.updateProjectionMatrix()}}};
// ---------- the job
function enter(n,bot){if(B.on||!built)return;const W=window.WELD;B.n=n;B.on=true;B.dir=1;B.glide=0;B.touched=false;B.touch=false;B.pid=null;B.doneT=0;B.t=0;B.b=null;B.botOn=false;
 B.bot=bot===undefined?B.bot:bot;B.ph=B.target=B.phc=W.phAt(1,0)/* start at 6, where the passes start */;B.fov0=cam.fov;
 g0.p.copy(cam.position);g0.q.copy(cam.quaternion);PLAY.tool=TOOL;paint(n);const g=GF();if(g)g.root.visible=false;/* your arms aren't in this close view */
 const BO=window.BOOTH;if(BO){BO.hammer.group.visible=BO.brush.group.visible=false}/* off the bench and in your hands */
 $('camb').style.display='none';const d=$('tdone');doneLabel=d.textContent;d.textContent='Done';d.style.display='none'}
function leave(){if(B.dir<0)return;B.dir=-1;B.glide=1;B.touch=false;B.pid=null;const d=$('tdone');d.style.display='none';d.textContent=doneLabel;showPanel(false);
 if(cue)cue.style.display='none';$('camb').style.display=''}
function finish(){const n=B.n,j=job(n);if(PLAY.job[j])return;const A=SL[n],slagLeft=clocksWhere(A,v=>v>.3);
 const line=slagLeft.length>6?'Slag still on nearly all the way round. That\'s under the next pass now.':slagLeft.length?`Slag still on at ${list(slagLeft)}. That's under the next pass now.`:n==='cap'?'Cap\'s clean. Bright all round.':`${DONE[n]}'s clean. Next pass.`;
 PLAY.job[j]={slagLeft,left:Array.from(A,v=>+v.toFixed(2)),time:Math.round(B.t),line,ban:slagLeft.length?`slag left at ${list(slagLeft)}`:'clean all round'};
 leave();setTimeout(()=>PLAY.say(line,4),500)}
// the stand-in welder: bot(1) sweeps round steadily, slower on crust, and lifts off once it's clean; bot(0) races round once and quits
function bot(dt){const b=B.b||(B.b={t:0});b.t+=dt;B.botOn=true;
 if(B.bot){if(B.pct>=1){B.botOn=false;return}B.target=B.ph+dt*(at(SL[B.n],B.ph)>.04?.42:1.5)}
 else{if(b.t<3)B.target=B.ph+dt*2.4;else{B.botOn=false;if(b.t>3.6){B.b=null;finish()}}}}
// every frame
function step(dt){if(!built)build();if(!built)return;crustCheck();if(!B.on)return;B.t+=dt;
 const live=B.dir>0&&B.glide>=1;if(live&&B.bot!=null)bot(dt);
 const d=cl(B.target-B.ph,-W_MAX*dt,W_MAX*dt);B.ph+=d;const work=live&&(B.touch||B.botOn),A=SL[B.n];
 if(work){const p0=((B.ph%TAU)+TAU)%TAU;let any=false;
  for(let k=0;k<NB;k++){let dd=Math.abs(phOfBin(k)-p0);dd=Math.min(dd,TAU-dd)*NB/TAU;if(dd<HW&&A[k]>0){A[k]=Math.max(0,A[k]-dt*RATE*(1-.5*dd/HW));any=true}}
  if(any)paint(B.n)}
 pose(dt,at(A,B.ph),work);
 let n=0;for(let k=0;k<NB;k++)if(A[k]<.1)n++;B.pct=n/NB;
 if(cue){const show=live&&B.touch;cue.style.display=show?'block':'none';if(show){const W=window.WELD,R=topR(B.n);const[x,y]=scr(W.toW(_a.set(Math.sin(B.ph)*R,PY+Math.cos(B.ph)*R,0)));cue.style.left=x+'px';cue.style.top=y+'px';cue.style.borderColor=at(A,B.ph)>.05?'#4ee27a':'rgba(255,255,255,.85)'}}
 showPanel(live);if(live)drawPanel();
 if(live){$('tdone').style.display=B.pct>.85||B.t>40?'block':'none';
  if(B.pct>=1&&!B.touch&&(B.touched||B.bot!=null)&&!B.botOn){B.doneT+=dt;if(B.doneT>.9){B.doneT=0;finish()}}else B.doneT=0}}
// ---------- the ring: the whole joint (12 at the top), where the tool is, how much is clean
function showPanel(on){if(panel&&panel._on!==on){panel._on=on;panel.style.display=on?'flex':'none'}}
function drawPanel(){const c=pctx,W=256,C=W/2,A=SL[B.n];c.clearRect(0,0,W,W);
 for(let k=0;k<NB;k++){const a0=phOfBin(k)-Math.PI/NB-Math.PI/2,a1=a0+TAU/NB;c.strokeStyle=A[k]>.1?(A[k]>.6?'#5d6168':'#8f8a7a'):'#4ee27a';c.lineWidth=26;c.beginPath();c.arc(C,C,86,a0,a1+.004);c.stroke()}
 const a=B.ph-Math.PI/2;c.fillStyle='#fff';c.beginPath();c.arc(C+Math.cos(a)*86,C+Math.sin(a)*86,11,0,7);c.fill();
 c.textAlign='center';c.textBaseline='middle';c.fillStyle='#f3efe6';c.font='900 34px system-ui,sans-serif';c.fillText(Math.floor(B.pct*100)+'%',C,C-10);
 c.font='700 17px system-ui,sans-serif';c.fillStyle='#c6cfe2';c.fillText('clean',C,C+20);
 const txt=B.pct>=1?'Clean all round. Lift off.':'Grey is slag. Drag the hammer along it, all the way round.';if(ptxt._t!==txt){ptxt._t=txt;ptxt.textContent=txt}}
addEventListener('DOMContentLoaded',()=>{
 const css=document.createElement('style');css.textContent=`
#btcpanel{position:fixed;z-index:3;display:none;pointer-events:none;flex-direction:column;align-items:center;gap:6px;left:max(14px,calc(env(safe-area-inset-left) + 8px));bottom:max(14px,calc(env(safe-area-inset-bottom) + 8px))}
#btcpanel canvas{width:128px;height:128px;border-radius:16px;background:rgba(11,18,38,.78);border:1px solid rgba(255,177,59,.35)}
#btcpanel .d{font:900 13px var(--ui-font,system-ui),sans-serif;letter-spacing:.04em;color:#f2efe8;background:rgba(11,18,38,.78);border-radius:10px;padding:4px 9px;text-align:center;max-width:180px}
@media (orientation:portrait){#btcpanel{left:auto;bottom:auto;right:max(10px,env(safe-area-inset-right));top:calc(max(10px,env(safe-area-inset-top)) + 100px)}#btcpanel canvas{width:104px;height:104px}}`;document.head.appendChild(css);
 panel=document.createElement('div');panel.id='btcpanel';panel.innerHTML='<canvas width="256" height="256"></canvas><div class="d"></div>';document.body.appendChild(panel);
 pctx=panel.querySelector('canvas').getContext('2d');ptxt=panel.querySelector('.d');cue=$('cue');
 // Done belongs to whichever job is in your hands: take it first while this one is
 $('tdone').addEventListener('click',e=>{if(B.on&&PLAY.tool===TOOL){e.stopPropagation();e.stopImmediatePropagation();finish()}},true)});
// each clean-up is a job: the orange button when it's next, and its card (play/ui.js reads __W.jobs)
for(const n of PASSN)PLAY.ACTS.unshift({label:`Chip and brush ${NAME[n]}`,can:()=>built&&PLAY.ready(job(n))&&!PLAY.job[job(n)]&&!PLAY.tool&&!S.busy,run:()=>enter(n)});
let reg=false;
function jobs(){const W_=window.__W;if(reg||!W_)return;W_.jobs=W_.jobs||{};reg=true;
 for(const n of PASSN)W_.jobs[job(n)]={title:`Chip and brush ${NAME[n]}`,done:`${DONE[n]} cleaned`,on:()=>B.on&&B.n===n,walk:'Back to the stand.',
  hint:()=>B.on&&B.n===n?(B.pct>=1?'Clean all round.':'Drag along the joint, all the way round. Slow over the slag.'):'Knock the slag off before the next pass.',
  bar:()=>B.on&&B.n===n?B.pct:null}}
const st0=PLAY.start;PLAY.start=function(){st0();STEPS.push(dt=>{jobs();step(dt)})};
window.BTC={SL,start:(n,bot)=>enter(n,bot),bot:m=>{B.bot=m},state:()=>({n:B.n,on:B.on,pct:B.pct,ph:B.ph,t:B.t}),paint};
})();
