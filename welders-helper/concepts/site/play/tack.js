'use strict';
// play/tack.js: the tacks (Shad 12 Dec, gear step 7), with the tack clamp only. Once Griff's passed the fit-up (play/fitup.js), four tacks
// about an inch long, 1:30 and 4:30, over the pipe, then 10:30 and 7:30, through the root's own routine (play/weld.js WELD.runPass with tack
// windows): hood nods, stances, the step over the pipe. You hand him the rods and catch his stubs (helper), or run them yourself (welder).
// The tacks stay; the root runs over them. Then you pull the clamp (fitup.js 'unclamp'). The no-tack clamp skips this job.
// PLAY.job.tack = {tacks, faults, time, line}
(function(){
const PLAY=window.PLAY,S=PLAY.state;
const pick=a=>a[Math.floor(Math.random()*a.length)];
let built=false;const TB=[],TG=[],WINS=[[],[]];const TK={ph:'idle',bot:null};
// the tack windows (u along each side) at the half-hours: each about 25 mm of weld
function windows(){const W=window.WELD,half=.0125/(W.SPAN*W.RB());
 for(const c of[1,3,5,7].map(k=>k*Math.PI/4)){let best=null;
  for(const s of[1,2])for(let i=0;i<=W.N;i++){const u=i/W.N,ph=W.phAt(s,u),d=Math.abs(Math.atan2(Math.sin(ph-c),Math.cos(ph-c)));if(!best||d<best.d)best={s,u,d}}
  WINS[best.s-1].push([best.u-half,best.u+half])}
 for(const w of WINS)w.sort((a,b)=>a[0]-b[0])}
// a tack bead: the root's ribbon, a shade smaller (the root covers it), squashed flat into the joint everywhere outside the windows
function build(){const W=window.WELD;if(!W||!W.beadMat())return;windows();const gm=W.GLOW[0].material,RB=W.RB();
 for(const s of[1,2]){const B=W.beadGeo(s,{r:RB,h:W.H0*.9,w:W.W0*.9}),P=B.g.attributes.position;
  for(let i=0;i<=W.N;i++){const u=i/W.N;if(WINS[s-1].some(w=>u>=w[0]-.5/W.N&&u<=w[1]+.5/W.N))continue;const ph=W.phAt(s,u);
   for(let k=0;k<B.M;k++)P.setXYZ(i*B.M+k,Math.sin(ph)*(RB-.0008),PY+Math.cos(ph)*(RB-.0008),0)}
  P.needsUpdate=true;B.g.computeVertexNormals();
  B.mesh=new THREE.Mesh(B.g,W.beadMat());B.mesh.visible=false;scene.add(B.mesh);const L=new THREE.Mesh(B.gg,gm);L.visible=false;L.renderOrder=3;scene.add(L);TB.push(B);TG.push(L)}
 built=true;
 if(PLAY.before('tack')||PLAY.JOBS.indexOf('tack')<0&&PLAY.before('root')&&PLAY.job.clampKind!=='notack')show();// started past it: the tacks are in
 if(PLAY.before('tack'))PLAY.job.tack={skipped:true,tacks:4,faults:[],line:''}}
function show(){for(const B of TB){B.mesh.visible=true;B.g.setDrawRange(0,window.WELD.N*36)}}
// ---------- the job
const atJoint=()=>Math.abs(S.x)>.2&&Math.abs(S.x)<2.6&&S.z>-2.1&&S.z<1.6;
PLAY.ACTS.unshift({label:()=>PLAY.welder()?'Tack it':'Help Griff tack it',can:()=>built&&PLAY.JOBS.includes('tack')&&PLAY.ready('tack')&&!PLAY.job.tack&&TK.ph==='idle'&&!PLAY.tool&&!S.busy&&atJoint(),run:()=>start()});
function start(){if(TK.ph!=='idle')return;TK.ph='weld';const W=window.WELD;
 W.runPass({name:'tack',beads:TB,glows:TG,rods:2.5,heat:1,want:window.AMPS?AMPS.WANT:130,tacks:WINS,done:end});if(TK.bot!=null)W.G.bot=TK.bot;
 PLAY.say(pick(W.G.me?["Griff: Tack 'er. Four, an inch each. 1:30 and 4:30, then the other side.","Griff: Your tacks, bud. An inch apiece, four of 'em."]:["Griff: Four tacks, then you pull the clamp. Rod.","Griff: Let's tack 'er. Rod, butt first."]),4)}
function end(r){TK.ph='done';show();const W=window.WELD,n=W.G.tacks||4,me=W.G.me,at=[...new Set(r.faults.map(f=>f.clock))].slice(0,2).join(' and ');
 const line=r.faults.length?(me?`Griff: Your tacks are ugly at ${at}. They'll hold. Pull your clamp.`:`Griff: Tacked, but they're ugly at ${at}. Pull the clamp.`):pick(me?["Griff: Good tacks. Pull your clamp, bud.","Griff: Four tacks, dialled. Get that clamp off."]:["Griff: That's tacked. Pull the clamp.","Griff: Four tacks. She's not going anywhere. Pull your clamp."]);
 PLAY.job.tack={tacks:n,faults:r.faults,time:r.time,line};PLAY.say(line,4)}
window.__TK={TK,WINS,start,on:()=>TK.ph==='weld',bot:m=>{TK.bot=m;if(window.WELD&&TK.ph==='weld')WELD.G.bot=m}};
const st0=PLAY.start;PLAY.start=function(){st0();try{build()}catch(e){console.error('tack',e)}};
})();
