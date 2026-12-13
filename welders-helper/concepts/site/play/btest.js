// The B test (Shad, 12 Dec: "if it's like a real B pressure simulation that would be ideal"), play.html?mode=btest. You (the helper) go
// for your own pressure ticket in a test shop booth: a 6" schedule 80 coupon on a 6G stand at 45 deg, 7018 uphill from root to cap, solo,
// then a Safety Codes Officer looks it over and four side-bend straps are cut and bent. This file runs the test: its job list, the coupon
// on the stand (the joint frame in play/weld.js) and, as the steps come in, the prep, the passes, the clock and the grading.
(function(){
if(!window.BTEST)return;
const PLAY=window.PLAY,V=(x,y,z)=>new THREE.Vector3(x,y,z);
// the test's jobs in order, changed in place (everything holds on to PLAY.JOBS); ?at= starts part way as on the pipeline
PLAY.JOBS.splice(0,PLAY.JOBS.length,'root');
PLAY.at=new URLSearchParams(location.search).get('at')||'root';PLAY.griffStart=false;
// a job that isn't in the test is never ready (on the pipeline a job missing from the list counts as ready: the clamp order adds and drops some)
const rd=PLAY.ready;PLAY.ready=n=>PLAY.JOBS.indexOf(n)>=0&&rd(n);
// where the coupon's joint is and how it leans: parts/booth.js says (until the booth's built, at 1.05 m tilted 45 deg, 3 and 9 level)
const joint=()=>window.BOOTH&&BOOTH.JOINT||{pos:V(0,1.05,0),quat:new THREE.Quaternion().setFromAxisAngle(V(1,0,0),Math.PI/4)};
function frame(){const W=window.WELD;if(!W)return;const J=joint();W.setFrame(J.pos,J.quat);
 /* the machine: a 3/32 7018 root runs about 80 A (until the prep has you set it) */if(window.AMPS)AMPS.amps=80;W.G.want=80;
 /* the rods come out of the oven: the weld code's rod can (its mouth is where you take a rod) sits at the oven's mouth, out of sight;
    the stub bucket stands at the stand's foot on your side */
 W.kit=(can,bucket,s)=>{const J=joint(),O=window.BOOTH&&BOOTH.oven;can.rotation.set(0,0,0);
  if(O&&O.mouth){can.position.copy(O.mouth()).sub(V(0,0,.21));can.visible=false}else can.position.set(J.pos.x+s*.45,J.pos.y-.25,J.pos.z-.21);
  bucket.position.set(J.pos.x+s*.5,0,J.pos.z+.3);return true}}
// the pipeline's open pipe ends (thaw, buff, land) and its bore are built at the old joint, which is where the coupon hangs: out of the scene
function clearPipe(){const B=window.BOOTH,J=joint().pos,keep=new Set([B&&B.group,window.WELD&&WELD.jf()]),box=new THREE.Box3();
 for(const o of scene.children.slice())if(o.isMesh&&!keep.has(o)&&o.geometry&&/^(Lathe|Cylinder)Geometry$/.test(o.geometry.type)&&box.setFromObject(o).distanceToPoint(J)<.6)scene.remove(o)}
let first=true;function step(){if(first){first=false;try{clearPipe()}catch(e){console.error('btest',e)}}}
const st0=PLAY.start;PLAY.start=function(){st0();try{frame();STEPS.push(step)}catch(e){console.error('btest',e)}};
// the coupon's root gap round the joint, mm at each clock hour: set with a 3/32 rod stub (3/32 = 2.4 mm until the prep's in)
const gaps=Array(12).fill(2.4);
window.BT={frame,joint,gaps,gapSeen:()=>gaps.slice()};
})();
