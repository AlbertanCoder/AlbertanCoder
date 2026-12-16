'use strict';
// play/stand.js: the setup at the pipe for the weld by itself (Shad 15 Dec: "helpers don't walk to the truck to change heat. A magnetic grinder stand sits on
// the pipe holding 2 to 3 grinders, plugged into a remote that also controls the welder. Ground clamp and stinger"). Modelled on photos of the racks pipe
// welders buy (a notched plate the grinders hang in by the neck, the remote under it, magnets that swivel to fit pipe 3" and up; Shad asked me to look
// them up, 15 Dec) and on an engine drive's remote with plug-ins on it: the grinders live plugged into the remote. Our own shapes, no brands. The dial on the box is the real one: play/welder.js turns it and looks at it (AMPS.place).
//  STAND.take('wheel'|'wire'|'flap'|null)  that grinder's off the rack and in your hands     STAND.root  the group, on top of the pipe at ZS
(function(){
if(window.MODE!=='weld')return;
const PLAY=window.PLAY,ZS=1.08/* along the string from the joint: clear of the rod can, the gloves and where you lean */,PI=Math.PI;
let T=null,root=null,box=null,built=false;const GRN={},V=(x,y,z)=>new THREE.Vector3(x,y,z);
const mats={};function mat(n){if(mats[n])return mats[n];const o={plate:{color:0x17181a,roughness:.42,metalness:.4},tube:{color:0x9c2f1d,roughness:.5,metalness:.35},mag:{color:0xa9adb1,roughness:.38,metalness:.9},box:{color:0x24272b,roughness:.6,metalness:.15},
 bar:{color:0xb9bdc1,roughness:.35,metalness:.9},cord:{color:0x151617,roughness:.75},orange:{color:0xc65a12,roughness:.7},brass:{color:0xa8843c,roughness:.4,metalness:.85},lead:{color:0x17181a,roughness:.7}}[n];return mats[n]=new T.MeshStandardMaterial(o)}
// many little parts into one mesh a material, so a phone draws the lot in a handful of calls
function bake(src,parent){src.updateMatrixWorld(true);const by=new Map(),inv=new T.Matrix4().copy(src.matrixWorld).invert(),m4=new T.Matrix4();
 (function walk(o){if(!o.visible)return;if(o.isMesh){let g=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();g.applyMatrix4(m4.multiplyMatrices(inv,o.matrixWorld));for(const k of Object.keys(g.attributes))if(!['position','normal','uv'].includes(k))g.deleteAttribute(k);
   if(!g.attributes.uv)g.setAttribute('uv',new T.BufferAttribute(new Float32Array(g.attributes.position.count*2),2));const k=o.material;by.has(k)||by.set(k,[]);by.get(k).push(g)}for(const c of o.children)walk(c)})(src);
 const out=new T.Group();for(const[m,l]of by){const x=new T.Mesh(T.BufferGeometryUtils.mergeBufferGeometries(l),m);x.castShadow=x.receiveShadow=true;out.add(x)}parent.add(out);return out}
const rod=(g,a,b,r,m)=>{const d=b.clone().sub(a),o=new T.Mesh(new T.CylinderGeometry(r,r,d.length(),10),mat(m));o.position.copy(a).add(b).multiplyScalar(.5);o.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());g.add(o);return o};
const bx=(g,w,h,d,p,m,r)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),mat(m));o.position.copy(p);if(r)o.rotation.set(...r);g.add(o);return o};
const tube=(g,pts,r,m,n=40)=>{const o=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts,false,'centripetal'),n,r,6),mat(m));g.add(o);return o};
// ---------- the face of the remote: a dial scale up top, the double plug-in under it
function face(){return canvasTex(256,360,(d,w,h)=>{d.fillStyle='#1d2023';d.fillRect(0,0,w,h);for(let i=0;i<500;i++){d.fillStyle=`rgba(${140+Math.random()*60|0},${135+Math.random()*50|0},${125+Math.random()*40|0},${Math.random()*.16})`;d.fillRect(Math.random()*w,Math.random()*h,1+Math.random()*2,1)}
  const cx=w/2,cy=118;d.strokeStyle='#e9e4d6';d.fillStyle='#e9e4d6';d.lineCap='round';d.font='800 21px sans-serif';d.textAlign='center';d.textBaseline='middle';
  for(let a=40;a<=300;a+=10){const t=-2.36+(a-40)/260*4.72,bg=(a-40)%52<10;d.lineWidth=bg?4:2;d.beginPath();d.moveTo(cx+Math.sin(t)*70,cy-Math.cos(t)*70);d.lineTo(cx+Math.sin(t)*(bg?84:78),cy-Math.cos(t)*(bg?84:78));d.stroke()}
  for(const a of[50,100,150,200,250]){const t=-2.36+(a-40)/260*4.72;d.fillText(a,cx+Math.sin(t)*102,cy-Math.cos(t)*100)}d.font='800 20px sans-serif';d.fillText('AMPS',cx,cy+88);
  d.fillStyle='#3a3d40';d.fillRect(14,240,w-28,108);d.fillStyle='#0c0d0e';for(const x of[47,128,209]){d.beginPath();d.ellipse(x,296,31,40,0,0,7);d.fill()}})}
function build(){T=THREE;root=new T.Group();root.position.set(0,PY+PR,ZS);
 /* the rack, off photos of the ones pipe welders buy: a black plate with round notches in its top edge, on a post, on a foot bar with four magnets that
    swivel to the pipe. The grinders hang by the neck in the notches, head up, handle down; the remote sits on a shelf under the plate and they stay
    plugged into it. It faces the side you weld first (+x) */
 const s=new T.Group(),XP=.03/* the plate */,YN=.4/* the notches */,ZG={wheel:-.27,wire:.07,flap:.25},ZB=-.1/* the remote */,NR=.0215;
 for(const z of[-.2,.2]){for(const k of[-1,1]){const a=k*.058/(PR+.03),g=new T.Group();g.position.set(Math.sin(a)*(PR+.0005),Math.cos(a)*(PR+.0005)-PR,z);g.rotation.z=-a;for(const[r,h,y,m]of[[.024,.012,.006,'mag'],[.0265,.007,.0125,'plate'],[.006,.026,.028,'mag']]){const c=new T.Mesh(new T.CylinderGeometry(r,r,h,24),mat(m));c.position.y=y;g.add(c)}s.add(g);
   bx(s,.006,.05,.05,V(Math.sin(a)*(PR+.045)+k*.014,.05,z),'plate',[0,0,-k*.25])}bx(s,.14,.008,.05,V(0,.072,z),'plate')}
 bx(s,.03,.03,.44,V(0,.085,0),'plate');bx(s,.03,.3,.03,V(0,.24,ZB),'plate');bx(s,.034,.05,.05,V(.012,.35,ZB),'plate');
 {const sh=new T.Shape(),y0=.315,y1=.445,ym=.49,n=[ZG.wheel,ZG.wire,ZG.flap],zl=-.345,zr=.325;sh.moveTo(zl+.02,y0);sh.lineTo(zr-.02,y0);sh.quadraticCurveTo(zr,y0,zr,y0+.02);sh.lineTo(zr-.012,y1-.01);sh.quadraticCurveTo(zr-.015,y1,zr-.03,y1);
  const notch=z=>{sh.lineTo(z+NR+.008,y1);sh.lineTo(z+NR,YN+.004);sh.absarc(z,YN,NR,0,-PI,true);sh.lineTo(z-NR-.008,y1)};notch(n[2]);notch(n[1]);sh.lineTo(ZB+.1,y1);sh.lineTo(ZB+.07,ym);sh.lineTo(ZB-.07,ym);sh.lineTo(ZB-.1,y1);notch(n[0]);sh.lineTo(zl+.02,y1);sh.quadraticCurveTo(zl,y1,zl,y1-.02);sh.lineTo(zl,y0+.02);sh.quadraticCurveTo(zl,y0,zl+.02,y0);
  const h=new T.Path();h.absarc(ZB+.04,.457,.013,-PI/2,PI/2,false);h.absarc(ZB-.04,.457,.013,PI/2,PI*1.5,false);sh.holes.push(h);const g=new T.ExtrudeGeometry(sh,{depth:.005,bevelEnabled:true,bevelThickness:.0008,bevelSize:.0008,bevelSegments:1,curveSegments:12});g.translate(0,0,-.0025);g.rotateY(-PI/2);const m=new T.Mesh(g,mat('plate'));m.position.x=XP;s.add(m)}
 bx(s,.12,.006,.17,V(.075,.102,ZB),'plate');bx(s,.006,.03,.17,V(.134,.115,ZB),'plate');/* the remote's shelf */
 bake(s,root);
 for(const k in ZG){const g=TOOLS.grinder({size:4.5,disc:k,side:k==='wire'?'right':'left',cord:[V(.56,0,0),V(.575,0,0)]}),h=new T.Group(),q=g.userData.k||g.scale.x||1;h.add(g);
  g.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(V(0,-1,0),V(1,0,0),V(0,0,1)));g.position.set(XP+.04*q,YN,ZG[k]);GRN[k]={g:bake(h,root)};h.updateMatrixWorld(true);GRN[k].tail=g.localToWorld(V(.57,0,0))}
 // the remote: its face to you, tipped back a little so you read it bent over the pipe
 box=new T.Group();box.rotation.order='YXZ';box.rotation.set(-.16,PI/2,0);box.position.set(.12,.212,ZB);const b=new T.Group();bx(b,.15,.2,.075,V(0,0,-.0385),'box');
 for(const x of[-1,1])bx(b,.004,.208,.094,V(x*.077,0,-.034),'plate');rod(b,V(-.055,.1,-.04),V(-.055,.128,-.04),.005,'plate');rod(b,V(.055,.1,-.04),V(.055,.128,-.04),.005,'plate');rod(b,V(-.055,.128,-.04),V(.055,.128,-.04),.006,'plate');
 const PL={wheel:[.045,-.064],wire:[0,-.064],flap:[-.045,-.064]};for(const k in PL)bx(b,.024,.03,.03,V(PL[k][0],PL[k][1],.015),'orange');bake(b,box);
 const f=new T.Mesh(new T.PlaneGeometry(.142,.196),new T.MeshStandardMaterial({map:face(),roughness:.6}));f.position.z=.0005;box.add(f);root.add(box);scene.add(root);root.updateMatrixWorld(true);
 // cords: each one drops out of its handle, hangs down the side of the pipe in a loop and comes back up to the remote. They're always plugged in
 for(const k in GRN){const t=GRN[k].tail,p=root.worldToLocal(box.localToWorld(V(PL[k][0],PL[k][1],.032))),o=new T.Group(),lo=k==='wheel'?-.2:k==='wire'?-.16:-.26;
  tube(o,[t,t.clone().add(V(.02,-.018,0)),V(PR-.002,-.045,t.z+(p.z-t.z)*.02),V(PR+.03,-.11,t.z+(p.z-t.z)*.05),V(PR+.045,Math.min(lo+.06,-.16),t.z+(p.z-t.z)*.12),V(PR+.06,lo,t.z+(p.z-t.z)*.5),V(PR+.07,lo+.1,t.z+(p.z-t.z)*.92),p.clone().add(V(.035,-.045,0)),p.clone().add(V(.03,-.004,0)),p],.0042,'cord',72);bake(o,GRN[k].g);
  /* off the rack: the same cord, still plugged in, down and along the snow to where you're working */const u=new T.Group(),gy=-(PY+PR)+.012,j=-ZS;tube(u,[p,p.clone().add(V(.03,-.004,0)),p.clone().add(V(.035,-.045,0)),V(PR+.07,-.14,p.z-.03),V(PR+.12,-.45,p.z-.1),V(PR+.2,gy,p.z-.22),V(.46,gy,-.5),V(.42,gy,j+.25),V(.5,gy,j+.02)],.0042,'cord',72);GRN[k].out=bake(u,root);GRN[k].out.visible=false}
 const cg=new T.Group(),W0=p=>root.worldToLocal(p);tube(cg,[root.worldToLocal(box.localToWorld(V(-.02,-.07,-.07))),V(.02,.06,ZB+.03),V(-.06,.05,ZB+.1),V(-PR-.03,-.06,.05),V(-PR-.05,-.3,.1),W0(V(-.3,.04,1.3)),W0(V(-.1,.03,1.6)),W0(V(1.2,.03,1.75)),W0(V(3.4,.03,1.5)),W0(V(6.2,.03,-.1))],.009,'lead',90);bake(cg,root);
 ground();knob();built=true}
// ---------- the ground: a spring clamp biting the string back of the joint, the lead off the truck made up to it (parts/truck.js runs the lead there)
function ground(){const g=new T.Group(),z=-1.85,a=1.15;g.position.set(Math.sin(a)*PR,PY+Math.cos(a)*PR,z);g.rotation.z=-a;const s=new T.Group();
 for(const k of[-1,1]){bx(s,.012,.07,.03,V(k*.03,.03,0),'brass',[0,0,k*.35]);bx(s,.014,.12,.026,V(k*.03,.115,0),'plate',[0,0,-k*.2])}rod(s,V(-.03,.066,0),V(.03,.066,0),.011,'mag');bx(s,.05,.012,.034,V(0,.004,0),'brass');bake(s,g);scene.add(g);STAND.ground=g}
// the truck's dial is out of it: the one on the box is yours
function knob(){if(!window.AMPS||!AMPS.place)return;const p=box.localToWorld(V(0,.0338,.001)),q=new T.Quaternion();box.getWorldQuaternion(q);AMPS.place({p,n:V(0,0,1).applyQuaternion(q),s:V(1,0,0).applyQuaternion(q),u:V(0,1,0).applyQuaternion(q),k:.32})}
let out=null;function take(k){if(k===out)return;out=k;for(const n in GRN){GRN[n].g.visible=n!==k;GRN[n].out.visible=n===k}}
function step(){if(!built)return;const R=window.__RG&&__RG.G,B=window.__BC&&__BC.B;take(R&&R.on?(R.mode==='grind'?'wheel':'wire'):B&&B.on?'wire':null)}
window.STAND={take,get root(){return root},get box(){return box},GRN,ZS};
const st0=PLAY.start;PLAY.start=function(){st0();try{build();STEPS.push(step)}catch(e){console.error('stand',e)}};
})();
