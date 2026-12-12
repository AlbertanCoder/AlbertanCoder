'use strict';
// play/fillcap.js: the fill and cap beads (Shad, 12 Dec: "run the root/bead, hot pass, fill and cap" with your finger). Only how they
// look: the thumb code shapes them point by point as you run them, the width from your weave and the height from your travel speed.
//  Fill: down in the V on top of the hot pass, toe to toe across the bevel walls at its depth (its toes tuck 0.3 mm into the walls).
//  Cap: 1.5 mm past each bevel edge (about 10.5 mm wide), a 1 mm crown (flat-topped), ripples that arc back from the puddle the way a downhill cap
//  freezes. A short weave leaves the walls (fill: cold lap) or the bevel edges (cap: undercut) showing; slow builds it high, fast leaves
//  it low (underfilled: on the fill the hot pass shows through, the cap sits under the pipe).
// Both follow the real groove: the string's end face is at z 0 and the new joint's at minus the gap (play/fitup.js jointVis), so the V's
// centre sits half a gap off z 0 and moves a little round the pipe with the fit-up. (The root and hot pass ribbons sit on z 0, higher than
// life so their tracks show; the hot pass's crown is level with the pipe, so the fill sits just proud of it to cover it.)
// One ribbon a side, as the root's and the hot pass's (weld.js beadGeo, 7 points across), so WELD.runPass grows them the same way.
// window.FILLCAP:
//  beads(name)  -> {beads:[side1,side2], glows:[side1,side2]} for WELD.runPass({name, beads, glows}); reshapes both to a good pass first
//  shape(name, side, i, {w, h, off})  point i (0..WELD.N) of a side. w: width, 1 = wall to wall (fill) or 1.5 mm past the edges (cap);
//          h: height, 1 = right, about 1.6 slow (high), 0.3 fast (low); off: metres across, + towards the string's end (z +)
//  upTo(name, side, i, o)  shape every point from the last one shaped on that side up to i (call it each frame as the pass goes)
//  dims(name, side, i)  the groove there: {c centre z, hw half-width wall to wall at the bead's toes, rb toe radius, h height} (metres)
//  paint(name, slag(ph))  0 brushed bright .. 1 slag crust, by angle round the pipe; reset(name)  hidden, good shape, crusted
//  show(name, {weave, speed, slag})  a finished pass round the whole joint, for pictures (?show=fill|cap&weave=short|good|wide&speed=slow|good|fast)
(function(){
const PLAY=window.PLAY,Q=new URLSearchParams(location.search);
const WT=.00635,LAND=.0016,TB=Math.tan(30*Math.PI/180),DEEP=WT-LAND;// the bevel (play/buff.js): 1/4 inch wall, 1/16 land, 30 degrees
// base: how far the toes sit under the pipe's outside; crown: the bead's height over its toes (fill) or over the pipe (cap);
// over: past the wall at the toes (fill, hidden in the steel) or past the bevel edge (cap); rip: ripple spacing along the joint
const P={fill:{base:.0008,crown:.0012,over:.0003,rip:.0034,chev:.8,pw:.8},cap:{base:.0005,crown:.0010,over:.0015,rip:.0022,chev:1.6,pw:.55}};
const K={},M=7;let built=false,SEED=null,pending=null;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const gapM=ph=>{const F=window.__F;let g=F&&F.gapAt?F.gapAt(ph):1.6;if(!(g>.2&&g<6))g=1.6;return g/1000};
function dims(name,side,i){const W=window.WELD,p=P[name],ph=W.phAt(side,i/W.N),g=gapM(ph);
 const hw=name==='fill'?g/2+(DEEP-p.base)*TB+p.over:g/2+DEEP*TB+p.over;
 return{c:-g/2,hw,rb:PR-p.base,h:name==='fill'?p.crown:p.base+p.crown,ph}}
// one point across: the crown fuller than a half-ellipse (sin^pw: the cap flatter on top, wetting in at its toes), the ripples' middles lag behind their edges, so each one points back up the joint the way the puddle's tail froze (chev)
function shape(name,side,i,o={}){const W=window.WELD,k=K[name];if(!k)return;const B=k.B[side-1],p=P[name],D=dims(name,side,i);
 const fw=clamp(o.w??1,.3,1.6),fh=clamp(o.h??1,.15,2.2),c=D.c+(o.off||0),hw=D.hw*fw,h=D.h*fh,sn=Math.sin(D.ph),cs=Math.cos(D.ph);
 const Pp=B.g.attributes.position,U=B.g.attributes.uv,ds=W.SPAN*PR/W.N;
 // ripples: closer when you're slow, wider when you're quick; each point carries on from the one before it so they don't jump
 const prev=i>0&&k.u[side-1][i-1]!=null?k.u[side-1][i-1]:i*ds/p.rip,u0=i>0?prev+ds/(p.rip*clamp(Math.sqrt(1/fh),.75,1.4)):0;k.u[side-1][i]=u0;
 for(let j=0;j<M;j++){const th=j/(M-1)*Math.PI,s=Math.pow(Math.sin(th),p.pw),r=D.rb+h*s,z=c-hw*Math.cos(th),q=Math.cos(th),ix=i*M+j;
  Pp.setXYZ(ix,sn*r,PY+cs*r,z);U.setXY(ix,u0-p.chev*q*q,j/(M-1))}
 Pp.needsUpdate=U.needsUpdate=true;k.last[side-1]=i;k.dirty=true}
function upTo(name,side,i,o){const k=K[name];if(!k)return;const W=window.WELD,a=Math.max(0,(k.last[side-1]??-1)+1),b=Math.min(W.N,i);for(let n=a;n<=b;n++)shape(name,side,n,o)}
function paint(name,slag){const W=window.WELD,k=K[name];if(!k)return;
 for(let s=0;s<2;s++){const C=k.B[s].g.attributes.color;
  for(let i=0;i<=W.N;i++){const sl=clamp(slag(W.phAt(s+1,i/W.N)),0,1);
   for(let j=0;j<M;j++){const o=i*M+j,toe=j<1||j>M-2,cr=.035+.06*SEED[o%SEED.length]+(toe?0:.015),br=toe?.55:name==='cap'?.9:.86,v=cr+(br-cr)*(1-sl);
    C.setXYZ(o,v*(sl>.5?.96:1),v*(sl>.5?.97:.99),v*(sl>.5?1.03:.97))}}C.needsUpdate=true}}
function good(name){const W=window.WELD;for(const s of[1,2]){K[name].last[s-1]=-1;for(let i=0;i<=W.N;i++)shape(name,s,i)}normals(name)}
function normals(name){const k=K[name];if(!k)return;for(const B of k.B)B.g.computeVertexNormals();k.dirty=false}
function reset(name){for(const n of name?[name]:Object.keys(K)){const k=K[n];good(n);paint(n,()=>1);for(const B of k.B){B.mesh.visible=false;B.g.setDrawRange(0,0);B.gg.setDrawRange(0,0)}for(const L of k.L)L.visible=false}}
function beads(name){const k=K[name];if(!k)return null;good(name);return{beads:k.B,glows:k.L}}
// a finished pass round the whole joint: weave short (doesn't reach the walls), good, wide; speed slow (high), good, fast (low)
function show(name,o={}){const W=window.WELD,k=K[name];if(!k)return;const wv={short:.7,good:1,wide:1.3}[o.weave||'good']??1,sp={slow:1.6,good:1,fast:.3}[o.speed||'good']??1;
 for(const s of[1,2]){k.last[s-1]=-1;for(let i=0;i<=W.N;i++){const n=Math.sin(i*.37+s)*.5+Math.sin(i*1.13+2*s)*.5;// a hand's wobble
   shape(name,s,i,{w:wv*(1+.035*n),h:sp*(1+.06*n),off:(o.off||0)+.00012*n})}}
 normals(name);paint(name,()=>o.slag??0);for(const B of k.B){B.mesh.visible=true;B.g.setDrawRange(0,W.N*36)}}
function build(){const W=window.WELD;if(!W||!W.beadMat()||built)return;const gm=W.GLOW[0].material;
 for(const name of['fill','cap']){const p=P[name],k=K[name]={B:[],L:[],u:[[],[]],last:[-1,-1],dirty:false};
  for(const s of[1,2]){const B=W.beadGeo(s,{r:PR-p.base,h:p.crown,w:.003});B.mesh=new THREE.Mesh(B.g,W.beadMat());B.mesh.visible=false;B.mesh.renderOrder=1;scene.add(B.mesh);
   const L=new THREE.Mesh(B.gg,gm);L.visible=false;L.renderOrder=3;scene.add(L);k.B.push(B);k.L.push(L)}}
 SEED=new Float32Array(K.fill.B[0].g.attributes.position.count);for(let i=0;i<SEED.length;i++)SEED[i]=Math.random();
 built=true;reset();STEPS.push(step);
 const sh=Q.get('show');if(sh==='fill'||sh==='cap')pending={name:sh,o:{weave:Q.get('weave')||'good',speed:Q.get('speed')||'good'}}}
// once a frame: normals after the thumb code's shape() calls; a ?show= pass waits for the first frame (the fit-up sets the gap after this file's build)
function step(){if(pending){const p=pending;pending=null;if(p.name==='cap')show('fill');show(p.name,p.o)}for(const n in K)if(K[n].dirty)normals(n)}
const st0=PLAY.start;PLAY.start=function(){st0();try{build()}catch(e){console.error('fillcap',e)}};
window.FILLCAP={beads,shape,upTo,dims,paint,reset,show,P,K};
})();
