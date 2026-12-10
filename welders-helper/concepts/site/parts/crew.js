'use strict';
// parts/crew.js: the night crew. Body: CC0 Quaternius base character (window.CREW_GLB). Clips: CC0 Quaternius Universal Animation Library,
// trimmed into parts/crew_clips.json with the baked poses from concepts/poses. Fabric and leather: CC0 ambientCG (parts/tex/crew_*).
// Winter coveralls are pushed out along the normals (bulk) with folds and creases drawn in the shader; hi-vis vests and silver tape that
// flares when a lamp is near; balaclavas, hard hats with winter liners or toques; Griff in leathers and a pipeliner hood.
// Life: weight shifts with the feet pinned, breathing, head turns, a spotter giving the hoist signal, a man walking the lane, breath in the cold.
(function(){
const S={people:[],puffs:[],lights:[],tex:{},clips:{},poses:{}};
let seed=11;const rr=(a,b)=>{seed=(seed*16807)%2147483647;return a+(seed/2147483647)*(b-a)};
const sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);

// ---------- the people (site metres: the line runs along z at x=0, joint at z=0; 'ry' 0 faces +z)
// cov: coverall, vest: hi-vis vest or null, hat, head: 'liner' (winter hard-hat liner) | 'toque' | 'hood' (Griff), knit: balaclava colour
const WHO=[
 {id:'griff',pose:'griff_side_crouch',scale:.95,cov:0x2c303a,lth:0x6b4324,glove:0x9a8a70,boot:0x221f1c,knit:0x2b2b2e,head:'hood',hood:0x16181c,cap:0x3a3d42,gauntlet:1},
 {id:'helper',pose:'helper_wait_watch',scale:.97,at:[2.3,-1.5],ry:-.75,cov:0x1d2b45,vest:0xff5a0a,hat:0xf1efe6,head:'liner',liner:0x18191d,knit:0x1c1c1f,glove:0xc9a24a,look:'helper'},
 {id:'spotter',clip:'Idle_Loop',t0:.2,scale:.98,at:[1.55,-8.2],ry:-1.9,cov:0x2c4127,vest:0xb6ef12,hat:0x2a5bb8,head:'toque',toque:0x9e2020,knit:0x202022,glove:0x2a2a2a,signal:1,look:'spotter'},
 {id:'walker',clip:'Walk_Loop',scale:.96,cov:0x5a3e24,hat:0xd8241c,head:'liner',liner:0x22252b,knit:0x2a2624,glove:0xcfa448,walk:[[4.6,-9.5],[4.25,1.4]]},
 {id:'talk1',clip:'Idle_Talking_Loop',t0:.6,scale:.97,at:[2.7,-12.6],ry:2.6,cov:0xb84a10,hat:0xf1efe6,head:'toque',toque:0x2b2b2b,knit:0x242424,glove:0x353535,look:'talk1'},
 {id:'talk2',clip:'Idle_Loop',t0:1.4,scale:.95,at:[2.25,-13.5],ry:.45,cov:0x1a2233,vest:0xff6a12,hat:0xe8c21a,head:'liner',liner:0x15161a,knit:0x1a1a1a,glove:0xb48a50,look:'talk2'}];

// ---------- material: one shader for every body; colours and the kind of cloth ride on the vertices
const FS_PARS=`uniform sampler2D tSkin,tCanD,tLeaD,tLeaN;uniform float uTape,uVest,uHasVest;varying vec4 vKa;varying vec2 vKb;varying vec3 vB;varying vec2 vUv0;
float rib(float u,float s){return -pow(.5-.5*sin(u),s);}
float folds(vec3 p){float ax=abs(p.x),h=0.;
 if(p.y>1.24&&ax>.19){float e=exp(-pow((ax-.45)/.07,2.))+1.3*exp(-pow((ax-.64)/.035,2.))+.4;// sleeves: rings bunched at the elbow and the cuff
  h=e*rib(ax*105.+p.y*9.+p.z*14.+sin(p.z*40.+ax*9.)*1.6+sin(ax*21.)*2.4,3.);
  h+=.5*rib(p.z*60.+sin(ax*30.)*2.,4.)*exp(-pow((ax-.3)/.08,2.));}
 else if(p.y<.98){float e=exp(-pow((p.y-.54)/.06,2.))+1.5*exp(-pow((p.y-.2)/.045,2.))+.5*exp(-pow((p.y-.87)/.05,2.))+.3;// legs: knee, stacked over the boots, crotch
  h=e*rib(p.y*100.+ax*16.+sin(p.z*30.+ax*25.)*1.7+sin(p.y*23.+p.x*9.)*2.6,3.);
  h+=.45*rib(ax*70.+p.z*30.+sin(p.y*20.)*2.,5.)*smoothstep(.95,.6,p.y);}
 else{float e=exp(-pow((p.y-1.03)/.05,2.))+.35;// body: waist bunching, pull at the armpits, slack on the back
  h=e*rib(p.y*95.+sin(p.x*18.)*1.5,3.);
  h+=.8*smoothstep(.1,.18,ax)*smoothstep(1.22,1.4,p.y)*rib((ax+1.45-p.y)*80.,4.);
  h+=.4*rib(p.x*42.+sin(p.y*12.)*2.,5.)*smoothstep(1.42,1.1,p.y);}
 return h;}
float bnd(float v,float a,float b){float e=max(fwidth(v)*.75,.0015);return smoothstep(a-e,a+e,v)*(1.-smoothstep(b-e,b+e,v));}
float tapeAt(vec3 p,float kV){float ax=abs(p.x),t=0.;// silver tape: two bands round each shin and each arm, the vest's hoops and braces, or a chest band and braces on the coverall
 if(p.y<.95&&ax<.26)t=bnd(p.y,.215,.245)+bnd(p.y,.3,.33);
 else if(p.y>1.24&&ax>.2)t=bnd(ax,.335,.365)+bnd(ax,.56,.59);
 else if(uHasVest>.5)t=kV*(bnd(p.y,1.05,1.08)+bnd(p.y,1.13,1.16)+step(1.16,p.y)*bnd(ax,.071,.105));
 else t=bnd(p.y,1.29,1.32)+step(1.32,p.y)*bnd(ax,.073,.107);
 return clamp(t,0.,1.);}`;
function crewMat(P){const m=new T.MeshStandardMaterial({vertexColors:true,roughness:1,metalness:0,normalMap:S.tex.canN,normalScale:new T.Vector2(1,1)});
 m.customProgramCacheKey=()=>'crew-v3';
 m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,{tSkin:{value:S.tex.skin},tCanD:{value:S.tex.canD},tLeaD:{value:S.tex.leaD},tLeaN:{value:S.tex.leaN},uTape:P.uTape,uVest:P.uVest,uHasVest:{value:P.w.vest!=null?1:0}});
  sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nattribute float puff;attribute vec4 ka;attribute vec2 kb;varying vec4 vKa;varying vec2 vKb;varying vec3 vB;varying vec2 vUv0;')
   .replace('#include <begin_vertex>','#include <begin_vertex>\ntransformed+=normalize(normal)*puff;vB=position;vKa=ka;vKb=kb;vUv0=uv;');
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\n'+FS_PARS)
   .replace('#include <color_fragment>',`#include <color_fragment>
    float kV=vKa.y,kL=vKa.z,kS=vKa.w,kK=vKb.x,kB=vKb.y,kC=max(0.,1.-kV-kL-kS-kK-kB);float kT=tapeAt(vB,kV)*(kC+kV);kC*=1.-kT;kV*=1.-kT;
    float fold=folds(vB)*(kC+kV*.6+kL*.8+kB*.3+kK*.2)*smoothstep(28.,5.,length(vViewPosition));
    float canL=mix(1.,dot(texture2D(tCanD,vUv).rgb,vec3(.333))/.5,.6);
    float leaL=mix(1.,dot(texture2D(tLeaD,vUv*.6).rgb,vec3(.333))/.3,.75);
    vec3 skin=pow(texture2D(tSkin,vUv0).rgb,vec3(2.2));
    diffuseColor.rgb*=mix(vec3(1.),skin,kS)*mix(1.,canL,kC+kV+kK)*mix(1.,leaL,kL+kB*.6);
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.5,.52,.52)*(.9+.1*canL),kT);
    diffuseColor.rgb*=1.-kK*(.3*pow(.5+.5*sin(atan(vB.x,vB.z+.017)*38.),2.)+.15*smoothstep(.3,.9,sin(vB.y*260.)));// knit ribs
    diffuseColor.rgb*=1.+.7*fold;`)
   .replace('#include <roughnessmap_fragment>','float roughnessFactor=kC*.93+kK+kV*.78+kT*.3+kL*.62+kB*.42+kS*.55;')
   .replace('#include <normal_fragment_maps>',`vec3 mapN=texture2D(normalMap,vUv).xyz*2.-1.;vec3 lN=texture2D(tLeaN,vUv*.6).xyz*2.-1.;mapN=mix(mapN,lN,kL+kB*.5);
    mapN.xy*=normalScale*(kC*.9+kV*.5+kK*1.3+kL*1.3+kB*.6+kT*.1);normal=perturbNormal2Arb(-vViewPosition,normal,mapN,faceDirection);
    {float H=fold*.012;vec3 dpx=dFdx(-vViewPosition),dpy=dFdy(-vViewPosition);float hx=dFdx(H),hy=dFdy(H);
     vec3 r1=cross(dpy,normal),r2=cross(normal,dpx);float det=dot(dpx,r1)*faceDirection;normal=normalize(abs(det)*normal-sign(det)*(hx*r1+hy*r2));}`)
   .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*(kT*uTape+kV*uVest);')};
 return m}

// ---------- dress a body: paint regions by bone and height (bind pose, model metres, facing +z, his left is +x)
function dress(root,w,P){let body=null;
 root.traverse(o=>{if(!o.isMesh)return;if(o.name==='Body'){body=o;return}
  if(/Beard/.test(o.name))o.visible=false;else if(/Eyebrows/.test(o.name))o.material=new T.MeshStandardMaterial({color:0x2a2018,roughness:.9});o.castShadow=false});
 S.tex.skin=S.tex.skin||body.material.map;
 const g=body.geometry=body.geometry.clone(),Pp=g.attributes.position,N=Pp.count,SI=g.attributes.skinIndex,SW=g.attributes.skinWeight,BN=body.skeleton.bones;
 const col=new Float32Array(N*3),puff=new Float32Array(N),ka=new Float32Array(N*4),kb=new Float32Array(N*2);
 const C=h=>new T.Color(h),cov=C(w.cov),vest=w.vest!=null?C(w.vest):null,lth=w.lth!=null?C(w.lth):null,knit=C(QS.get('crewknit')?+QS.get('crewknit'):(w.knit||0x222222)),
  glv=C(w.glove||0x8a6a3a),boot=C(w.boot||0x1c1a18),frost=C(0xc4c9ce),skinT=new T.Color(.3,.2,.16);
 const band=(v,a,b)=>v>a&&v<b;
 for(let i=0;i<N;i++){let bi=0,bw=-1;for(let q=0;q<4;q++){const wt=SW['get'+'XYZW'[q]](i);if(wt>bw){bw=wt;bi=SI['get'+'XYZW'[q]](i)}}
  const n=BN[bi].name,x=Pp.getX(i),y=Pp.getY(i),z=Pp.getZ(i),ax=Math.abs(x);let c=cov,p=.026,k=[0,0,0,0,0,0];// tape vest leather skin knit boot
  const arm=/upperarm|lowerarm/.test(n),torso=/spine|clavicle/.test(n)||(n==='pelvis'&&y>.97);
  if(/Head|neck/.test(n)){
   if(n==='neck_01'&&y<1.548){p=.032}// the coverall's stand-up collar
   else{c=knit;p=.008;k[4]=1;
    if(z>.045&&band(y,1.672,1.736)&&ax<.058){c=skinT;p=0;k=[0,0,0,1,0,0]}// eyes and the bridge of the nose; the rest is under the balaclava
    else if(z>.055&&band(y,1.585,1.655)&&ax<.055)c=knit.clone().lerp(frost,.14)}}// frost where he breathes through it
  else if(/hand|index|middle|ring|pinky|thumb/.test(n)||(n==='lowerarm_l'||n==='lowerarm_r')&&ax>(w.gauntlet?.6:.665)){c=glv;p=/lowerarm/.test(n)?.03:.012;k[2]=1}
  else if(/foot|ball/.test(n)||(/calf/.test(n)&&y<.17)){c=boot;p=.017+(y<.035?.008:0);k[5]=1}
  else{p=arm?.024:torso?.032:.028;
   if(lth&&(torso||arm)){c=lth;p=.03;k[2]=1}
   else if(vest&&torso&&ax<.19&&y<1.53){c=vest;p=.04;k[1]=1;
}}
  col[i*3]=c.r;col[i*3+1]=c.g;col[i*3+2]=c.b;puff[i]=p;ka.set(k.slice(0,4),i*4);kb.set(k.slice(4),i*2)}
 g.setAttribute('color',new T.BufferAttribute(col,3));g.setAttribute('puff',new T.BufferAttribute(puff,1));g.setAttribute('ka',new T.BufferAttribute(ka,4));g.setAttribute('kb',new T.BufferAttribute(kb,2));
 body.material=crewMat(P);body.castShadow=true;body.receiveShadow=true;body.frustumCulled=false;
 root.traverse(o=>{if(o.isMesh)o.frustumCulled=false})}

// ---------- head gear, built in the head socket (his axes: x left, y up, z forward; origin at the head bone, skull top about y .21)
const std=(c,o={})=>new T.MeshStandardMaterial(Object.assign({color:c,roughness:.8},o));
function addM(geo,mat,x,y,z,parent){const m=new T.Mesh(geo,mat);m.position.set(x,y,z);m.castShadow=true;parent.add(m);return m}
function hatTex(colr,stk){return canvasTex(256,128,(g,w,h)=>{g.fillStyle='#'+new T.Color(colr).getHexString();g.fillRect(0,0,w,h);
 // stickers: v=0 at the crown; u wraps round (front is u=.75 with the sphere's default seam)
 for(const s of stk){g.save();g.translate(s[0]*w,s[1]*h);g.rotate(s[2]);g.fillStyle=s[3];if(s[5])g.beginPath(),g.arc(0,0,s[4]*h,0,7),g.fill();else g.fillRect(-s[4]*h,-s[4]*h*.6,s[4]*h*2,s[4]*h*1.2);
  if(s[6]){g.fillStyle=s[6];g.fillRect(-s[4]*h*.6,-s[4]*h*.15,s[4]*h*1.2,s[4]*h*.3);if(s[5])g.fillRect(-s[4]*h*.15,-s[4]*h*.6,s[4]*h*.3,s[4]*h*1.2)}g.restore()}
 g.fillStyle='rgba(0,0,0,.18)';g.fillRect(0,h*.9,w,h*.1)})}
function hardHat(colr,i){const g=new T.Group();
 const stk=[[.25,.62,.2,'#2e8b3a',.11,1,'#f4f4f4'],[.45,.7,-.3,'#1d1d1d',.1,0,'#e8c21a'],[.62,.55,.1,'#c81e1e',.09,0,'#f4f4f4'],[.9,.66,.4,'#2a4fae',.1,1],[.08,.72,-.2,'#f4f4f4',.08,0,'#c81e1e']].filter((s,j)=>(j+i)%5<3+i%2);
 const m=std(0xffffff,{roughness:.38,map:hatTex(colr,stk)});m.map.encoding=T.sRGBEncoding;
 const d=addM(new T.SphereGeometry(.125,28,12,0,Math.PI*2,0,Math.PI/2),m,0,0,0,g);d.scale.set(.95,.95,1.13);
 const rg=new T.TorusGeometry(.124,.008,6,24,Math.PI*.8);rg.rotateZ(Math.PI*.1);rg.rotateY(Math.PI/2);addM(rg,m,0,0,0,g).scale.set(1,.96,1.13);
 const rim=addM(new T.CylinderGeometry(.128,.132,.012,28),m,0,.003,0,g);rim.scale.set(.97,1,1.15);
 const pk=addM(new T.CylinderGeometry(.12,.125,.01,20,1,false,-Math.PI*.42,Math.PI*.84),m,0,.002,.03,g);pk.scale.set(1,1,1.32);pk.rotation.x=.12;
 addM(new T.CircleGeometry(.118,20),std(0x121212,{roughness:.9,side:T.DoubleSide}),0,-.002,0,g).rotation.x=Math.PI/2;
 if(i%2===0){const st=addM(new T.CylinderGeometry(.1205,.1205,.018,28,1,true),std(0xcfd2d0,{roughness:.3,metalness:.3}),0,.03,0,g);st.scale.set(.95,1,1.13)}// a reflective band
 return g}
function headgear(P,w){const s=P.sock.Head,hg=new T.Group();s.add(hg);
 if(w.head==='hood'){// Griff: knit cap and the fibreglass pipeliner hood flipped down (the hood from concepts/poses)
  const cap=addM(new T.SphereGeometry(.118,24,12,0,Math.PI*2,0,Math.PI*.56),std(w.cap,{roughness:1}),0,.1,-.012,hg);cap.scale.set(1,1,1.1);
  const piv=new T.Group();piv.position.set(0,.15,.01);hg.add(piv);const hm=std(w.hood,{roughness:.35,metalness:.15,side:T.DoubleSide});
  addM(new T.CylinderGeometry(.112,.1,.28,22,1,true,-Math.PI*.62,Math.PI*1.24),hm,0,-.12,.035,piv).scale.set(1,1,1.05);
  addM(new T.SphereGeometry(.112,22,8,-Math.PI*.12,Math.PI*1.24,0,Math.PI*.5),hm,0,.02,.035,piv).scale.set(1,.35,1.05);
  addM(new T.BoxGeometry(.11,.05,.012),std(0x07140d,{roughness:.08,metalness:.7}),0,-.085,.155,piv);
  const band=addM(new T.TorusGeometry(.107,.007,6,28),std(0x111111),0,.035,-.005,hg);band.rotation.x=Math.PI/2;return}
 // safety glasses: a wrap of smoked lens over the eye slot, catching the lamps
 const gl=addM(new T.CylinderGeometry(.124,.118,.036,18,1,true,-Math.PI*.33,Math.PI*.66),std(0x2e3842,{roughness:.06,metalness:.9,transparent:true,opacity:.88,side:T.DoubleSide}),0,.095,.02,hg);gl.scale.set(.88,1,1.06);gl.castShadow=false;
 const hat=hardHat(w.hat,P.i);hat.position.set(0,.148,.016);hat.rotation.x=-.06;hg.add(hat);
 if(w.head==='liner'){// winter liner: quilted flaps hanging from the hat round the ears and the back of the neck
  const lm=std(w.liner,{roughness:1,side:T.DoubleSide,normalMap:S.tex.canN});
  const l=addM(new T.CylinderGeometry(.112,.1,.15,22,3,true,Math.PI*.28,Math.PI*1.44),lm,0,.07,-.004,hg);l.scale.set(1,1,1.08);
  const lp=l.geometry.attributes.position;for(let j=0;j<lp.count;j++){const a=Math.atan2(lp.getX(j),lp.getZ(j));lp.setY(j,lp.getY(j)+(lp.getY(j)<0?Math.sin(a*9)*.006:0))}l.geometry.computeVertexNormals();
  const top=addM(new T.SphereGeometry(.112,20,8,0,Math.PI*2,0,Math.PI*.5),lm,0,.15,.01,hg);top.scale.set(1,.5,1.1)}
 else{// toque under the hat: the folded cuff shows below the rim
  const tm=std(w.toque,{roughness:1,normalMap:S.tex.canN});const cuff=addM(new T.CylinderGeometry(.106,.1,.06,24,1,true),tm,0,.13,.004,hg);cuff.scale.set(1,1,1.14)}}

// ---------- maths on bones
const Q=()=>new T.Quaternion(),wq=o=>o.getWorldQuaternion(Q()),wp=o=>o.getWorldPosition(new T.Vector3());
function setWorldQ(b,q){b.quaternion.copy(wq(b.parent).invert().multiply(q));b.updateMatrixWorld(true)}
function rotW(b,axis,ang){if(!b||!ang)return;setWorldQ(b,Q().setFromAxisAngle(axis,ang).multiply(wq(b)))}
function rotTo(b,from,to,f=1){const q=Q().setFromUnitVectors(from.normalize(),to.normalize());if(f<1)q.slerp(Q(),1-f);setWorldQ(b,q.multiply(wq(b)))}
function ik2(a,b,c,target){const A=wp(a),Bp=wp(b),C=wp(c),la=A.distanceTo(Bp),lb=Bp.distanceTo(C);
 const at=target.clone().sub(A),d=Math.min(at.length(),(la+lb)*.999),dir=at.normalize();
 const pole=Bp.clone().sub(A);pole.addScaledVector(dir,-pole.dot(dir));if(pole.lengthSq()<1e-8)return;pole.normalize();
 const an=Math.acos(Math.max(-1,Math.min(1,(la*la+d*d-lb*lb)/(2*la*d))));
 const knee=A.clone().addScaledVector(dir,Math.cos(an)*la).addScaledVector(pole,Math.sin(an)*la);
 rotTo(a,Bp.clone().sub(A),knee.sub(A));const B2=wp(b);rotTo(b,wp(c).sub(B2),target.clone().sub(B2))}

// ---------- one person
function charAxis(P,x,y,z){return new T.Vector3(x,y,z).applyQuaternion(P.root.quaternion)}
async function makePerson(gltf,w,i){
 const root=T.SkeletonUtils.clone(gltf.scene),P={w,i,root,bones:{},sock:{},uTape:{value:.2},uVest:{value:0},ph:rr(0,6.28),br:rr(3.4,4.4),sw:rr(6,9),look:new T.Vector3(0,0,1),lookW:new T.Vector3(0,0,1),nextLook:rr(.5,2.5),E:0,nextPuff:rr(0,2)};
 root.traverse(o=>{if(o.isBone)P.bones[o.name]=o});root.updateMatrixWorld(true);
 for(const n of['Head','hand_r','hand_l']){const b=P.bones[n],s=new T.Object3D();s.quaternion.copy(wq(b).invert());b.add(s);P.sock[n]=s}
 dress(root,w,P);headgear(P,w);
 root.scale.setScalar(w.scale||.96);scene.add(root);
 const pose=w.pose&&S.poses[w.pose];P.pose=pose;
 const clipName=pose?pose.clip:w.clip;P.act=sampler(P,S.clips[clipName]);P.t0=pose?pose.t:(w.t0||0);P.dur=S.clips[clipName].duration;
 if(pose){// offsets copied from the pose library: clip at its time, then per-bone turns
  P.off=Object.entries(pose.offsets).map(([n,q])=>[P.bones[n],new T.Quaternion(...q)]).filter(e=>e[0]);P.pel=new T.Vector3(...pose.pelvisLocal)}
 if(w.pose==='griff_side_crouch'||w.pose==='griff_brace_two_hand'){// pose world: pipe along x, Griff's side +z. Site: pipe along z, Griff on the -x side facing the lane
  const p=pose.root.pos;root.position.set(-p[2],0,p[0]);root.rotation.y=(pose.root.yaw-90)*Math.PI/180}
 else if(w.walk){P.walkA=new T.Vector3(w.walk[0][0],0,w.walk[0][1]);P.walkB=new T.Vector3(w.walk[1][0],0,w.walk[1][1]);P.idleAct=sampler(P,S.clips.Idle_Loop);P.tw=0;P.wstate=0;P.wt=rr(0,3);P.dirSign=1}
 else{root.position.set(w.at[0],0,w.at[1]);root.rotation.y=w.ry}
 if(QS.get('crewdbg')==='lineup'){const z=-3.6+i*1.45;root.position.set(3,0,z);root.rotation.y=Math.PI/2+(i%2?.6:-.6);if(w.walk){P.walkA.set(2.6,0,z-.4);P.walkB.set(3.4,0,z+.4)}}
 root.updateMatrixWorld(true);
 // settle the base pose once, then pin the feet where they landed
 baseFrame(P,0);P.feet=['l','r'].map(s=>({th:P.bones['thigh_'+s],ca:P.bones['calf_'+s],ft:P.bones['foot_'+s]})).map(f=>Object.assign(f,{p:wp(f.ft),q:wq(f.ft)}));
 P.lookRest=new T.Vector3(0,0,1).applyQuaternion(wq(P.sock.Head)).applyQuaternion(P.root.quaternion.clone().invert());P.look.copy(P.lookRest);P.lookW.copy(P.lookRest);
 tools(P,w);
 return P}

// tools from the pose library, put in the hand once the pose is set (they then ride on the hand bone)
function tools(P,w){const pose=P.pose;if(!pose)return;
 for(const ts of pose.tools||[]){let g=null,at,x,y,z;
  if(ts.type==='stinger'){g=new T.Group();// rod tip at origin, rod runs +z back to the jaw, handle beyond
   const rod=addM(new T.CylinderGeometry(.0027,.0027,.22,6),std(0xb79a92,{roughness:.85}),0,0,.11,g);rod.rotation.x=Math.PI/2;
   addM(new T.BoxGeometry(.03,.026,.06),std(0xb8733f,{roughness:.35,metalness:.9}),0,0,.245,g);
   addM(new T.CylinderGeometry(.019,.021,.15,12),std(0x1b1c1e,{roughness:.6}),0,0,.35,g).rotation.x=Math.PI/2;
   const a=ts.at.clock/12*Math.PI*2,pw=new T.Vector3(0,.78+Math.cos(a)*.162,Math.sin(a)*.162),bw=new T.Vector3(...ts.back);
   at=new T.Vector3(-pw.z,pw.y,pw.x);z=new T.Vector3(-bw.z,bw.y,bw.x).normalize();const y0=new T.Vector3(0,1,0);x=new T.Vector3().crossVectors(y0,z).normalize();y=new T.Vector3().crossVectors(z,x)}
  else if(ts.type==='grinder'){g=new T.Group();// gearhead at origin, spindle +y, body +z, side handle +x
   addM(new T.CylinderGeometry(.089,.089,.006,28),std(0x3a3632,{roughness:.9}),0,-.05,0,g);
   addM(new T.CylinderGeometry(.1,.1,.004,20,1,false,Math.PI*.5,Math.PI),std(0x2b2d30,{metalness:.4,roughness:.5,side:T.DoubleSide}),0,-.035,0,g);
   addM(new T.BoxGeometry(.07,.07,.08),std(0x2a2b2d,{metalness:.5,roughness:.5}),0,0,0,g);
   addM(new T.CylinderGeometry(.042,.038,.3,14),std(0x4a4f55,{roughness:.6}),0,0,.19,g).rotation.x=Math.PI/2;
   addM(new T.CylinderGeometry(.006,.006,.6,5),std(0x111111,{roughness:.6}),0,-.25,.5,g).rotation.x=.9;// the cord
   const b=ts.at.body;at=P.root.position.clone().add(charAxis(P,b[0],b[1],b[2]));y=charAxis(P,...ts.up.char).normalize();z=charAxis(P,...ts.back.char);z.addScaledVector(y,-z.dot(y)).normalize();x=new T.Vector3().crossVectors(y,z)}
  if(!g)continue;g.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z));g.position.copy(at);scene.add(g);g.updateMatrixWorld(true);P.bones.hand_r.attach(g);
  if(ts.type==='stinger'){// the lead: from the handle down to the snow and away under the tarp
   const e=g.localToWorld(new T.Vector3(0,0,.43)),c=new T.CatmullRomCurve3([e,e.clone().add(new T.Vector3(.05,-.25,.06)),new T.Vector3(e.x-.25,.04,e.z+.35),new T.Vector3(-1.1,.03,1.0),new T.Vector3(-1.3,.03,1.7)]);
   const lead=new T.Mesh(new T.TubeGeometry(c,30,.011,6),std(0x0e0e0e,{roughness:.45}));lead.castShadow=true;scene.add(lead)}}}

// clips are sampled straight onto the bones every frame (the mixer skips writes when a value hasn't changed, which would let the layers below pile up)
function sampler(P,clip){return clip.tracks.map(tr=>{const[n,prop]=tr.name.split('.'),o=P.bones[n];return o&&{o,q:prop==='quaternion',v:o[prop],ip:tr.createInterpolant()}}).filter(Boolean)}
const _q=new THREE.Quaternion(),_p=new THREE.Vector3();
function sample(list,t,w){if(w<=0)return;for(const s of list){const r=s.ip.evaluate(t);if(s.q){_q.fromArray(r);if(w>=1)s.v.copy(_q);else s.v.slerp(_q,w)}else{_p.fromArray(r);if(w>=1)s.v.copy(_p);else s.v.lerp(_p,w)}}}
// clip + pose offsets (+ a little of the clip's own idle movement around the pose time)
function baseFrame(P,t){const w=P.w;
 if(w.walk)return;
 let ct=P.t0;if(P.pose)ct=P.t0+Math.sin(t*.9+P.ph)*.12;else ct=(P.t0+t)%P.dur;
 sample(P.act,Math.max(0,Math.min(P.dur-.001,ct)),1);
 if(P.pose){P.bones.pelvis.position.copy(P.pel);for(const[b,q]of P.off)b.quaternion.multiply(q)}
 P.root.updateMatrixWorld(true)}

// ---------- the walker: walks the lane, stops, looks about, turns, walks back
function walkFrame(P,dt,t){const sp=1.0*(P.w.scale||.96)/.95,A=P.dirSign>0?P.walkA:P.walkB,B=P.dirSign>0?P.walkB:P.walkA,L=A.distanceTo(B);
 P.wt+=dt;let wW=1,pos,face;
 if(P.wstate===0){const d=Math.min(L,P.wt*sp);pos=A.clone().lerp(B,d/L);face=B.clone().sub(A);wW=sm(Math.min(P.wt/.5,(L-d)/(sp*.5)));if(d>=L){P.wstate=1;P.wt=0}}
 else{pos=B.clone();const tt=Math.min(1,Math.max(0,(P.wt-2)/1.4));face=B.clone().sub(A).lerp(A.clone().sub(B),sm(tt));if(Math.abs(face.x)+Math.abs(face.z)<1e-3)face.set(1,0,0);wW=0;
  if(P.wt>3.6){P.wstate=0;P.wt=0;P.dirSign*=-1}}
 P.root.position.copy(pos);P.root.rotation.y=Math.atan2(face.x,face.z);
 P.tw+=dt*wW;sample(P.act,P.tw%P.dur,1);sample(P.idleAct,(t*.9)%S.clips.Idle_Loop.duration,1-wW);P.root.updateMatrixWorld(true);P.walking=wW>.5}

// ---------- life on top of the base: weight shift with the feet pinned, breathing, cold shoulders, signals, head turns
function lifeFrame(P,t){const DB=QS.get('crewdbg')||'';if(DB.includes('nolife'))return;const B=P.bones,w=P.w,crouch=P.pose&&/crouch|brace/.test(P.w.pose);
 const ax=charAxis(P,1,0,0),az=charAxis(P,0,0,1);
 if(!w.walk&&!DB.includes('nosway')){
  // weight shift: pelvis slides over one foot and back, hips tip, the spine leans back over the feet
  const s=Math.sin(t*2*Math.PI/P.sw+P.ph),s2=Math.sin(t*2*Math.PI/(P.sw*1.7)+P.ph*2);
  const amp=crouch?.012:.028,pel=B.pelvis,wpel=wp(pel).addScaledVector(ax,s*amp).addScaledVector(az,(crouch?.012:.006)*s2).add(new T.Vector3(0,-Math.abs(s)*(crouch?0:.008),0));
  pel.position.copy(pel.parent.worldToLocal(wpel));pel.updateMatrixWorld(true);
  rotW(pel,az,-s*(crouch?.02:.06));rotW(B.spine_01,az,s*(crouch?.02:.05));rotW(B.spine_02,az,s*.02);
  if(crouch)rotW(pel,ax,s2*.02);
 }
 // breathing: chest rises, shoulders lift; hunched against the cold
 const bp=(t/P.br+P.ph/6.283)%1,b=Math.sin(bp*2*Math.PI);P.breath=bp;
 rotW(B.spine_02,ax,-.012*b);rotW(B.spine_03,ax,-.014*b);
 rotW(B.clavicle_l,az,-(.05+.015*b));rotW(B.clavicle_r,az,.05+.015*b);
 if(w.signal)signal(P,t);
 if(!DB.includes('nolook'))look(P,t);
 if(!w.walk&&!DB.includes('noik'))for(const f of P.feet){ik2(f.th,f.ca,f.ft,f.p);setWorldQ(f.ft,f.q)}}

// spotter: right arm out, forearm up, finger circling (hoist), then arm down, look, repeat
function signal(P,t){const B=P.bones,ph=(t+3)%9,wgt=ph<5.5?sm(ph/.6)*sm((5.5-ph)/.6):0;P.signalling=wgt>.5;if(wgt<=0)return;
 const c=Math.cos(t*5.5),s=Math.sin(t*5.5);
 rotTo(B.upperarm_r,wp(B.lowerarm_r).sub(wp(B.upperarm_r)),charAxis(P,-.9,.32,.3),wgt);
 rotTo(B.lowerarm_r,wp(B.hand_r).sub(wp(B.lowerarm_r)),charAxis(P,.05+.09*c,1,.12+.09*s),wgt);
 rotTo(B.hand_r,wp(B.middle_01_r).sub(wp(B.hand_r)),charAxis(P,.02+.12*c,1,.15+.12*s),wgt);
 for(const[n,q]of P.fist||[])B[n].quaternion.slerp(B[n].quaternion.clone().multiply(q),wgt)}

// head: drifts between things worth looking at; split between neck and head
function lookTargets(P){const w=P.w,cp=cam.position.clone(),j=new T.Vector3(0,.8,0),sb=new T.Vector3(-3.5,3,SZ),pr=S.byId;
 switch(w.look){case'helper':return[[j,4],[cp,1.2],[new T.Vector3(6,1.4,-2),1],[new T.Vector3(0,1,-8),.8]];
  case'spotter':return[[sb,4],[new T.Vector3(0,1,SZ),2],[cp,.6],[new T.Vector3(0,1,0),.8]];
  case'talk1':return[[wp(pr.talk2.bones.Head),5],[new T.Vector3(0,1.5,0),1],[sb,.6]];
  case'talk2':return[[wp(pr.talk1.bones.Head),5],[cp,.5],[new T.Vector3(0,1,SZ),1]];
  default:return null}}
function look(P,t){const B=P.bones;
 if(t>=P.nextLook){P.nextLook=t+rr(1.8,4.8);const L=lookTargets(P);
  if(P.w.walk){P.lookW.set(rr(-.5,.5),rr(-.25,.05),1).normalize()}
  else if(P.pose&&/crouch|brace/.test(P.w.pose)){P.lookW.copy(P.lookRest).add(new T.Vector3(rr(-.06,.06),rr(-.04,.04),0)).normalize()}// welding: eyes stay on the puddle
  else if(L){let tot=L.reduce((a,e)=>a+e[1],0),r=rr(0,tot),pick=L[0][0];for(const e of L){r-=e[1];if(r<=0){pick=e[0];break}}
   const eye=wp(P.sock.Head);P.lookW.copy(pick).sub(eye).normalize().applyQuaternion(P.root.quaternion.clone().invert());
   const yaw=Math.atan2(P.lookW.x,P.lookW.z),pit=Math.asin(Math.max(-1,Math.min(1,P.lookW.y)));const cy=Math.max(-1.25,Math.min(1.25,yaw)),cpit=Math.max(-.5,Math.min(.4,pit));
   P.lookW.set(Math.sin(cy)*Math.cos(cpit),Math.sin(cpit),Math.cos(cy)*Math.cos(cpit))}}
 P.look.lerp(P.lookW,1-Math.exp(-(P.dtl||.033)*3.2)).normalize();
 const want=P.look.clone().applyQuaternion(P.root.quaternion);
 const fwd=()=>new T.Vector3(0,0,1).applyQuaternion(wq(P.sock.Head));
 rotTo(B.neck_01,fwd(),want.clone(),.4);rotTo(B.Head,fwd(),want.clone(),.85)}

// ---------- breath in the cold: a few soft puffs on each exhale, lit by whatever lamp is near
function puffTex(){return canvasTex(64,64,(g)=>{for(let k=0;k<7;k++){const x=32+rr(-9,9),y=32+rr(-9,9),r=rr(10,20),gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(255,255,255,.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64)}},false)}
function spawnPuff(P){let s=S.puffs.find(p=>!p.visible);if(!s){s=new T.Sprite(new T.SpriteMaterial({map:S.tex.puff,transparent:true,depthWrite:false,fog:true}));scene.add(s);S.puffs.push(s)}
 const hs=P.sock.Head,pos=hs.localToWorld(new T.Vector3(0,.04,P.w.head==='hood'?.22:.2+(P.walking?.25:0))),fw=new T.Vector3(0,-.15,1).applyQuaternion(wq(hs)).normalize();
 s.visible=true;s.position.copy(pos);s.material.rotation=rr(0,6.28);s.userData={v:fw.multiplyScalar(rr(.22,.34)).add(new T.Vector3(.06,.1,0)),age:0,life:rr(1.6,2.4),E:P.E};}
function stepPuffs(dt){for(const s of S.puffs){if(!s.visible)continue;const u=s.userData;u.age+=dt;const f=u.age/u.life;if(f>=1){s.visible=false;continue}
 s.position.addScaledVector(u.v,dt);u.v.multiplyScalar(1-dt*.9);u.v.y+=dt*.05;s.scale.setScalar(.07+.42*Math.sqrt(f));
 const lv=Math.min(1,.18+u.E*.9);s.material.color.setRGB(.8*lv+.06,.82*lv+.065,.86*lv+.075);s.material.opacity=.6*Math.pow(Math.sin(Math.PI*Math.min(1,f*1.6)),.6)*(1-f)}}

// ---------- light near each man (drives the tape flare, the vest glow and how bright the breath is)
function gatherLights(){S.lights=[];scene.traverse(o=>{if(o.isPointLight||o.isSpotLight)S.lights.push(o)})}
function lightAt(P){const c=wp(P.bones.spine_03),toC=cam.position.clone().sub(c).normalize();let E=0,R=0;
 for(const l of S.lights){if(!l.visible||l.intensity<=0)continue;const lp=wp(l),d=lp.clone().sub(c),d2=Math.max(d.lengthSq(),.6);if(l.distance&&d2>l.distance*l.distance)continue;
  let k=1;if(l.isSpotLight){const ld=wp(l.target).sub(lp).normalize(),cs=-d.clone().normalize().dot(ld),co=Math.cos(l.angle);k=sm((cs-co)/Math.max(.02,(1-co)*(l.penumbra||.2)))}
  const e=l.intensity*k/d2;E+=e;const al=Math.max(0,d.normalize().dot(toC));R+=e*(.25+2.5*Math.pow(al,6))}
 P.E=Math.min(1.5,E*.05);P.uTape.value=Math.min(2.4,.05+R*.035);P.uVest.value=Math.min(.35,E*.004)}

// ---------- the part
PARTS.crew=async function(){window.CREW_STAGE='start';if(!window.CREW_GLB)return;
 const TLc=new T.TextureLoader(),ld=(n,srgb)=>{const t=TLc.load('parts/tex/crew_'+n+'.jpg');t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;if(srgb)t.encoding=T.sRGBEncoding;return t};
 S.tex.canD=ld('canvas_diff');S.tex.canN=ld('canvas_nor');S.tex.canN.repeat.set(7,7);S.tex.leaD=ld('leather_diff');S.tex.leaN=ld('leather_nor');S.tex.puff=puffTex();
 const bin=Uint8Array.from(atob(window.CREW_GLB),c=>c.charCodeAt(0)).buffer;
 const[gltf,data]=await Promise.all([new Promise((res,rej)=>new T.GLTFLoader().parse(bin,'',res,rej)),fetch('parts/crew_clips.json').then(r=>r.json())]);
 window.CREW_STAGE='loaded';for(const c of data.clips)S.clips[c.name]=T.AnimationClip.parse(c);S.poses=data.poses;
 S.byId={};for(const[i,w]of WHO.entries()){window.CREW_STAGE='person '+w.id;const P=await makePerson(gltf,w,i);S.people.push(P);S.byId[w.id]=P}
 // the spotter's fist for the hoist signal: the curled grip from the pose library, minus the pointing finger
 const fist=S.poses.helper_wait_watch.offsets;if(S.byId.spotter)S.byId.spotter.fist=Object.entries(fist).filter(([n])=>/_0[123]_r$/.test(n)&&!/index/.test(n)).map(([n,q])=>[n,new T.Quaternion(...q)]);
 if(QS.get('crewdbg')==='lineup'){const l=new T.PointLight(0xfff2e0,60,0,2);l.position.set(6.5,2.6,1.5);scene.add(l)}
 gatherLights();window.CREW_S=S;window.CREW_DBG=()=>S.people.map(P=>P.w.id+' E='+P.E.toFixed(2)+' tape='+P.uTape.value.toFixed(2)).join(' | ')};
let simT=0;
PARTS.stepCrew=function(dt){simT+=dt;const t=simT;
 for(const P of S.people){P.dtl=dt;if(P.w.walk)walkFrame(P,dt,t);else baseFrame(P,t);lifeFrame(P,t);lightAt(P);
  const bp=P.breath;if(P.lastB!=null&&P.lastB<.5&&bp>=.5){P.puffN=3;P.puffT=0}// exhale starts as the chest falls
  if(P.puffN>0){P.puffT-=dt;if(P.puffT<=0){spawnPuff(P);P.puffN--;P.puffT=.14}}P.lastB=bp}
 stepPuffs(dt)};
})();
