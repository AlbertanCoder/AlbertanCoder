'use strict';
// play/stand.js: the setup at the pipe for the weld by itself (Shad 15 Dec: "helpers don't walk to the truck to change heat. A magnetic grinder stand sits on
// the pipe holding 2 to 3 grinders, plugged into a remote that also controls the welder. Ground clamp and stinger"). Modelled on the kind of rack pipe
// welders buy (holds the grinders and the rheostat box, four magnets that swivel to fit pipe 3" and up) and an engine drive's remote with a double
// plug-in on it. Our own shapes, no brands. The dial on the box is the real one: play/welder.js turns it and looks at it (AMPS.place).
//  STAND.take('wheel'|'wire'|'flap'|null)  that grinder's off the rack and in your hands     STAND.root  the group, on top of the pipe at ZS
(function(){
if(window.MODE!=='weld')return;
const PLAY=window.PLAY,ZS=1.02/* along the string from the joint: clear of the rod can, the gloves and where you lean */,PI=Math.PI;
let T=null,root=null,box=null,built=false;const GRN={},V=(x,y,z)=>new THREE.Vector3(x,y,z);
const mats={};function mat(n){if(mats[n])return mats[n];const o={plate:{color:0x2b2f34,roughness:.55,metalness:.55},tube:{color:0x9c2f1d,roughness:.5,metalness:.35},mag:{color:0xa9adb1,roughness:.38,metalness:.9},box:{color:0x24272b,roughness:.6,metalness:.15},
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
  d.fillStyle='#3a3d40';d.fillRect(38,228,w-76,112);d.fillStyle='#0c0d0e';for(const x of[82,174]){d.beginPath();d.ellipse(x,284,34,44,0,0,7);d.fill()}})}
function build(){T=THREE;root=new T.Group();root.position.set(0,PY+PR,ZS);
 const s=new T.Group();/* the rack: a plate on four swivel magnets, two uprights, a cross bar, a fork for each grinder's head */
 const a0=.052/(PR+.03),r0=PR+.034;for(const z of[-.17,.17])for(const k of[-1,1]){const a=k*a0*1.15,g=new T.Group();g.position.set(Math.sin(a)*(PR+.0005),Math.cos(a)*(PR+.0005)-PR,z);g.rotation.z=-a;const m=new T.Mesh(new T.CylinderGeometry(.026,.026,.022,22),mat('mag'));m.position.y=.011;g.add(m);const c=new T.Mesh(new T.CylinderGeometry(.009,.012,.02,12),mat('plate'));c.position.y=.03;g.add(c);s.add(g)}
 bx(s,.15,.008,.42,V(0,.044,0),'plate');for(const z of[-.19,.19])bx(s,.15,.03,.006,V(0,.055,z),'plate');
 for(const z of[-.16,.16])rod(s,V(0,.045,z),V(0,.235,z),.011,'tube');rod(s,V(0,.235,-.2),V(0,.235,.36),.011,'tube');rod(s,V(0,.14,-.16),V(0,.14,.16),.008,'tube');
 const ZG={wheel:-.155,wire:.005,flap:.165};for(const k in ZG){const z=ZG[k];/* two arms and a lip: the gear head drops in, the handle stands up and leans your way */for(const x of[-1,1]){rod(s,V(0,.235,z+.03),V(x*.046,.235,z+.005),.007,'tube');rod(s,V(x*.046,.235,z+.005),V(x*.046,.25,z-.045),.007,'tube')}}
 for(const k in ZG){const g=TOOLS.grinder({size:k==='flap'?7:4.5,disc:k,side:'left',cord:[V(.56,0,0),V(.575,0,0)]}),h=new T.Group();const q=g.scale.x||1;g.position.set(0,0,0);g.rotation.set(0,0,0);h.add(g);/* nose down, the back handle up: the motor (+x) stands up, the disc faces along the pipe */
  const M4=new T.Matrix4().makeBasis(V(.16,.987,0),V(0,0,1),V(.987,-.16,0));g.quaternion.setFromRotationMatrix(M4);g.position.set(0,.19,ZG[k]);GRN[k]={g:bake(h,root)};h.updateMatrixWorld(true);GRN[k].tail=g.localToWorld(V(.56,0,0))}
 bake(s,root);
 // the remote: on a bracket off the end of the cross bar, its face tipped back toward the joint so you read it bent over the weld
 box=new T.Group();box.position.set(0,.2,-.315);box.rotation.set(-.5,PI,0);const b=new T.Group();bx(b,.15,.205,.075,V(0,0,-.0385),'box');for(const x of[-1,1]){rod(b,V(x*.086,-.115,.02),V(x*.086,.115,.02),.0065,'bar');rod(b,V(x*.086,-.115,-.09),V(x*.086,.115,-.09),.0065,'bar');for(const y of[-.115,.115])rod(b,V(x*.086,y,-.09),V(x*.086,y,.02),.0065,'bar')}
 for(const y of[-.115,.115])for(const z of[-.09,.02])rod(b,V(-.086,y,z),V(.086,y,z),.0065,'bar');
 for(const x of[-.028,.028])bx(b,.026,.03,.034,V(x,-.063,.017),'orange');bake(b,box);
 const f=new T.Mesh(new T.PlaneGeometry(.142,.2),new T.MeshStandardMaterial({map:face(),roughness:.6}));f.position.z=.0005;box.add(f);root.add(box);
 rod(root,V(0,.235,-.2),V(0,.2,-.25),.009,'tube');
 scene.add(root);root.updateMatrixWorld(true);
 // cords: each grinder's, off its tail and round to the plug-ins; the remote's own cable and the leads run off the pipe to the truck
 const plug=x=>root.worldToLocal(box.localToWorld(V(x,-.063,.036))),cg=new T.Group(),lz=k=>GRN[k].tail;
 for(const k in GRN){const t=lz(k),p=plug(k==='wheel'?.028:-.028),o=new T.Group(),sx=k==='wire'?-1:1;const t1=t.clone().add(V(.03,.07,0)),side=.17+.03*(k==='flap');
  tube(o,[t,t1,V(sx*side+.02,t.y-.06,t.z+.03),V(sx*(PR+.055),.02,t.z+.02),V(sx*(PR+.06),-.02,-.12),V(sx*(PR+.03),.03,-.33),p.clone().add(V(0,-.03,-.05)),p],.0046,'cord',56);bake(o,GRN[k].g);}
 const W0=p=>root.worldToLocal(p);tube(cg,[root.worldToLocal(box.localToWorld(V(0,-.1,-.06))),V(-.1,.06,-.2),V(-PR-.03,-.06,-.1),V(-PR-.05,-.3,0),W0(V(-.3,.04,1.2)),W0(V(-.1,.03,1.5)),W0(V(1.2,.03,1.7)),W0(V(3.4,.03,1.5)),W0(V(6.2,.03,-.1))],.009,'lead',90);bake(cg,root);
 ground();knob();built=true}
// ---------- the ground: a spring clamp biting the string back of the joint, the lead off the truck made up to it (parts/truck.js runs the lead there)
function ground(){const g=new T.Group(),z=-1.85,a=1.15;g.position.set(Math.sin(a)*PR,PY+Math.cos(a)*PR,z);g.rotation.z=-a;const s=new T.Group();
 for(const k of[-1,1]){bx(s,.012,.07,.03,V(k*.03,.03,0),'brass',[0,0,k*.35]);bx(s,.014,.12,.026,V(k*.03,.115,0),'plate',[0,0,-k*.2])}rod(s,V(-.03,.066,0),V(.03,.066,0),.011,'mag');bx(s,.05,.012,.034,V(0,.004,0),'brass');bake(s,g);scene.add(g);STAND.ground=g}
// the truck's dial is out of it: the one on the box is yours
function knob(){if(!window.AMPS||!AMPS.place)return;const p=box.localToWorld(V(0,.0345,.001)),q=new T.Quaternion();box.getWorldQuaternion(q);AMPS.place({p,n:V(0,0,1).applyQuaternion(q),s:V(1,0,0).applyQuaternion(q),u:V(0,1,0).applyQuaternion(q),k:.32})}
let out=null;function take(k){if(k===out)return;out=k;for(const n in GRN)GRN[n].g.visible=n!==k}
function step(){if(!built)return;const R=window.__RG&&__RG.G,B=window.__BC&&__BC.B;take(R&&R.on?(R.mode==='grind'?'wheel':'wire'):B&&B.on?'wire':null)}
window.STAND={take,get root(){return root},get box(){return box},GRN,ZS};
const st0=PLAY.start;PLAY.start=function(){st0();try{build();STEPS.push(step)}catch(e){console.error('stand',e)}};
})();
