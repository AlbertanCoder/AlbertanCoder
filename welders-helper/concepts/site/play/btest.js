// The B test (Shad, 12 Dec: "if it's like a real B pressure simulation that would be ideal"), play.html?mode=btest. You (the helper) go
// for your own pressure ticket in a test shop booth: a 6" schedule 80 coupon on a 6G stand at 45 deg, 7018 uphill from root to cap, solo,
// then a Safety Codes Officer looks it over and four side-bend straps are cut and bent. This file runs the test: its job list, the coupon
// on the stand (the joint frame in play/weld.js), the passes in order and, as the steps come in, the prep, the clock and the grading.
(function(){
if(!window.BTEST)return;
const PLAY=window.PLAY,S=PLAY.state,V=(x,y,z)=>new THREE.Vector3(x,y,z);
// ---------- the passes (Shad: 7018 uphill, root to cap): the root (play/weld.js), then the hot pass, two fills and the cap, each run with
// your thumb (play/runrod.js), side 1 then side 2, 6 up to 12. The root's a 3/32 rod; the rest are 1/8, so the amps go up after it.
const PASSES={hot:{t:'Run the hot pass',done:'Hot pass in',want:115,rods:2.4,heat:1.15},fill1:{t:'Run the first fill',done:'First fill in',want:120,rods:2.4,heat:1.25},
 fill2:{t:'Run the second fill',done:'Second fill in',want:120,rods:2.4,heat:1.25},cap:{t:'Run the cap',done:'Cap in',want:115,rods:2.6,heat:1.2}};
const PASSN=['root','hot','fill1','fill2','cap'],SEQ=PASSN.flatMap(n=>[n,'clean_'+n]);/* chip and brush after every pass (play/btchip.js) */
// the test's jobs in order, changed in place (everything holds on to PLAY.JOBS); ?at= starts part way as on the pipeline
PLAY.JOBS.splice(0,PLAY.JOBS.length,...SEQ);
PLAY.at=new URLSearchParams(location.search).get('at')||'root';PLAY.griffStart=false;
// a job that isn't in the test is never ready (on the pipeline a job missing from the list counts as ready: the clamp order adds and drops some)
const rd=PLAY.ready;PLAY.ready=n=>PLAY.JOBS.indexOf(n)>=0&&rd(n);
// ---------- the coupon on the stand: parts/booth.js says where the joint is and how it leans (until the booth's built, at 1.05 m tilted
// 45 deg, 3 and 9 level)
const joint=()=>window.BOOTH&&BOOTH.JOINT||{pos:V(0,1.05,0),quat:new THREE.Quaternion().setFromAxisAngle(V(1,0,0),Math.PI/4)};
function frame(){const W=window.WELD;if(!W)return;const J=joint();W.setFrame(J.pos,J.quat);
 /* the machine: a 3/32 7018 root runs about 80 A (until the prep has you set it) */if(window.AMPS)AMPS.amps=80;W.G.want=80;
 /* the rods come out of the oven: the weld code's rod can (its mouth is where you take a rod) sits at the oven's mouth, out of sight;
    the stub bucket stands at the stand's foot on your side */
 W.kit=(can,bucket,s)=>{const J=joint(),O=window.BOOTH&&BOOTH.oven;can.rotation.set(0,0,0);
  if(O&&O.mouth){can.position.copy(O.mouth()).sub(V(0,0,.21));can.visible=false}else can.position.set(J.pos.x+s*.45,J.pos.y-.25,J.pos.z-.21);
  bucket.position.set(J.pos.x+s*.5,0,J.pos.z+.3);return true}}
// the coupon's root gap round the joint, mm at each clock hour (index 0 is 12 o'clock): set with a 3/32 rod stub (2.4 mm until the prep's in)
const gaps=Array(12).fill(2.4);
const gapAt=ph=>{const c=((ph/(2*Math.PI))*12%12+12)%12,i=Math.floor(c),f=c-i;return gaps[i]*(1-f)+gaps[(i+1)%12]*f};
// ---------- each pass after the root: its ribbons (the hot pass's own; the fills and cap are play/fillcap.js's), the amps, then the thumb
const JS={};for(const n in PASSES)JS[n]={ph:'idle'};
let HOT=null,BOT=null;
function hotBeads(){if(HOT)return HOT;const W=window.WELD,gm=W.GLOW[0].material;HOT={beads:[],glows:[]};
 for(const s of[1,2]){const B=W.beadGeo(s,{r:PR-.006,h:.0026,w:.0033});B.mesh=new THREE.Mesh(B.g,W.beadMat());B.mesh.visible=false;W.jf().add(B.mesh);
  const L=new THREE.Mesh(B.gg,gm);L.visible=false;L.renderOrder=3;W.jf().add(L);HOT.beads.push(B);HOT.glows.push(L)}return HOT}
function run(n){const W=window.WELD,P=PASSES[n],J=JS[n];if(!W||J.ph!=='idle')return;J.ph='weld';
 if(window.AMPS)AMPS.amps=P.want;/* 1/8 7018 from the hot pass on (until the prep has you dial it) */
 const k=n==='hot'?hotBeads():FILLCAP.beads(n);if(n!=='hot'){FILLCAP.K[n].last=[-1,-1];FILLCAP.paint(n,()=>1)}/* the crust forms right behind the puddle */
 W.runPass({name:n,beads:k.beads,glows:k.glows,rods:P.rods,heat:P.heat,want:P.want,done:r=>end(n,r)});if(BOT!=null)W.G.bot=BOT}
function end(n,r){const f=r.faults.map(x=>({clock:x.clock,kind:x.kind,why:x.why}));JS[n].ph='done';
 const rep=[...new Set((r.repairs||[]).map(x=>x.clock))],L=a=>a.slice(0,3).map(c=>c+" o'clock").join(', ').replace(/, ([^,]*)$/,' and $1'),
 line=`${PASSES[n].done}.${rep.length?` Had to grind out a blow-through at ${L(rep)}, but it's fixed.`:''}${f.length?` ${f.length} spot${f.length>1?'s':''} the bends could find.`:''}`;
 const res={faults:f,repairs:r.repairs||[],rods:r.stops.length,time:r.time,line,ban:f.length?`${f.length} spot${f.length>1?'s':''} the bends could find`:'clean, both sides'};
 PLAY.job[n]=res;if(n!=='hot')FILLCAP.paint(n,()=>1);setTimeout(()=>PLAY.say(line,4),400)}
// a start part way (?at=): the passes before it are in, brushed
function skipTo(){const i=SEQ.indexOf(PLAY.at);for(let k=1;k<i;k++){const n=SEQ[k];if(n.startsWith('clean_')){PLAY.job[n]={skipped:true,slagLeft:[],left:null,time:0,line:''};continue}JS[n].ph='done';PLAY.job[n]={skipped:true,faults:[],repairs:[],line:''};
  if(n==='hot'){for(const B of hotBeads().beads){B.mesh.visible=true;B.g.setDrawRange(0,WELD.N*36)}}else{FILLCAP.show(n);FILLCAP.paint(n,()=>0)}}}
// each pass is a job: the orange button when it's next, and its card (play/ui.js reads __W.jobs)
for(const n of PASSN)PLAY.ACTS.unshift({label:()=>n==='root'?'Run the root':PASSES[n].t,
 can:()=>!!window.WELD&&PLAY.ready(n)&&!PLAY.job[n]&&(n==='root'?WELD.G.ph==='idle':JS[n].ph==='idle')&&!PLAY.tool&&!S.busy,run:()=>n==='root'?__W.enter():run(n)});
function jobs(){const W_=window.__W;if(!W_)return;W_.jobs=W_.jobs||{};
 for(const n in PASSES)W_.jobs[n]={title:PASSES[n].t,done:PASSES[n].done,on:()=>JS[n].ph==='weld',walk:'Back to the stand.',
  hint:()=>(window.RUNROD&&RUNROD.card())||'Watch your puddle.',bar:()=>{const W=window.WELD,G=W&&W.G;return JS[n].ph==='weld'&&W.pass().name===n?(G.side===1?G.u/2:.5+G.u/2):null}}}
// the pipeline's open pipe ends (thaw, buff, land) and its bore are built at the old joint, which is where the coupon hangs: out of the scene
function clearPipe(){const B=window.BOOTH,J=joint().pos,keep=new Set([B&&B.group,window.WELD&&WELD.jf()]),box=new THREE.Box3();
 for(const o of scene.children.slice())if(o.isMesh&&!keep.has(o)&&o.geometry&&/^(Lathe|Cylinder)Geometry$/.test(o.geometry.type)&&box.setFromObject(o).distanceToPoint(J)<.6)scene.remove(o)}
// every frame: the tests' stand-in welder starts each pass once the one before it is in
let first=true;
function step(){if(first){first=false;try{clearPipe();jobs();skipTo()}catch(e){console.error('btest',e)}}
 if(BOT==null||PLAY.tool)return;const n=SEQ.find(x=>!PLAY.job[x]);if(!n||!PLAY.ready(n))return;
 if(n==='root'){if(WELD.G.ph==='idle'){__W.enter();WELD.G.bot=BOT}}else if(n.startsWith('clean_')){if(window.BTC)BTC.start(n.slice(6),BOT)}else if(JS[n].ph==='idle')run(n)}
const st0=PLAY.start;PLAY.start=function(){st0();try{frame();STEPS.push(step)}catch(e){console.error('btest',e)}};
window.BT={frame,joint,gaps,gapAt,gapSeen:()=>gaps.slice(),PASSES,JS,SEQ,run,hot:hotBeads,bot:m=>{BOT=m;if(window.WELD&&WELD.G.ph!=='idle'&&WELD.G.ph!=='done')WELD.G.bot=m}};
})();
