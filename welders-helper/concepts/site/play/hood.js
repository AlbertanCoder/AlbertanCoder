'use strict';
// play/hood.js: the view from inside the hood (the real pipeline weld, research/REAL_WELD_PROMPT.md). While the hood's down this draws the
// frame instead of the comic look: a near black lens, with only what the arc lights up (the puddle, the rod tip, a few centimetres of
// bevel), the orange flame, the sparks, and after the arc breaks nothing but the bead fading from red.
// Why it has its own small scene: the comic look (parts/looks.js) flattens every glow into a burst and ignores exposure, so a dark lens
// can't be drawn through it. Every surface here is lit in its own shader by the arc's position, with no scene lights, so nothing gets
// rebuilt mid-weld and a phone draws about a dozen small things instead of the whole right-of-way.
// The picture is the game camera's, magnified ZOOM times about the rod tip. The tip stays exactly where the thumb control (play/runrod.js)
// has it, the steel slides past under it, and 1 mm across the joint comes out near runrod's PXMM, so the rod moves sideways as far as your thumb.
//  HOOD.draw(t) draws a frame; HOOD.on() is it down; HOOD.K the numbers to tune; HOOD.heat the bead's glow by side and sample
(function(){
const T=THREE,V=(x,y,z)=>new T.Vector3(x,y,z),TAU=Math.PI*2,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const WT=.00635,LAND=.0016,GAP=.0016,TB=Math.tan(Math.PI/6),HW=GAP/2+(WT-LAND)*TB;// the joint: 1/4" wall, 1/16 land, 1/16 gap, 30 degree bevels
const K={zoom:3/* times, upright */,zoomL:2.2/* a phone on its side */,lift:1/* how far the steel near the arc is brought up for a phone: 0 a real lens */,glow:2.6/* s for the bead to lose most of its red */};
let built=false,HS=null,HC=null,U=null,M={},HT=null,HD=null,NS=0,last=0,fl=1,flT=0;
const W=()=>window.WELD,RR=()=>window.RUNROD&&RUNROD.RR;
// ---------- shared shader code
const NOISE=`float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return ns(p)*.55+ns(p*2.1+7.)*.3+ns(p*4.3+3.)*.15;}`;
const LIT=`uniform vec3 uA,uF,uE;uniform float uI,uFl,uLift;
vec3 lit(vec3 P,vec3 N,vec3 base,float gloss){vec3 L=uA-P;float d2=dot(L,L);L/=sqrt(d2);vec3 E=normalize(uE-P);
 float f=uI*pow(1.1e-4/(d2+2.2e-5),1.25),nl=max(0.,dot(N,L))*.85+.15*uLift,s=pow(max(0.,dot(N,normalize(L+E))),18.)*gloss;
 vec3 c=vec3(.78,.93,1.)*f*(base*nl+s);
 vec3 G=uF-P;float g2=dot(G,G);c+=vec3(1.,.42,.1)*base*uFl*pow(1.6e-4/(g2+1.2e-4),1.1)*(.3+.7*max(0.,dot(N,G/sqrt(g2))));return c;}
vec3 hot(float h){return vec3(1.9*h,.95*h*h,.75*h*h*h*h);}
vec3 film(vec3 c){c=1.-exp(-c*1.5);return pow(c,vec3(.4545));}`;
const VS=`varying vec3 vP,vN;varying vec2 vU;void main(){vec4 p=modelMatrix*vec4(position,1.);vP=p.xyz;vN=normalize(mat3(modelMatrix)*normal);vU=uv;gl_Position=projectionMatrix*viewMatrix*p;}`;
const mat=(fs,o={})=>new T.ShaderMaterial(Object.assign({uniforms:U,vertexShader:VS,fragmentShader:`precision highp float;varying vec3 vP,vN;varying vec2 vU;uniform float uT;${NOISE}${LIT}${fs}`},o));
// ---------- the steel: both pipe ends as one ring of cross-sections (outside, bevel, land), uv = along (m), across (m from the gap's middle)
function steelGeo(){const n=240,prof=[[-.06,0],[-.02,0],[-HW,0],[-HW,0],[-GAP/2,1],[-GAP/2,1],[-GAP/2,2]],R=[PR,PR,PR,PR,PR-WT+LAND,PR-WT+LAND,PR-WT],pos=[],nor=[],uv=[],ix=[];
 const nm=[[1,0],[1,0],[1,0],[Math.sin(Math.PI/6),Math.cos(Math.PI/6)],[Math.sin(Math.PI/6),Math.cos(Math.PI/6)],[0,1],[0,1]];
 for(const s of[1,-1]){const b0=pos.length/3;for(let i=0;i<=n;i++){const a=i/n*TAU,sn=Math.sin(a),cs=Math.cos(a);
   for(let k=0;k<7;k++){pos.push(sn*R[k],PY+cs*R[k],prof[k][0]*s);nor.push(sn*nm[k][0],cs*nm[k][0],nm[k][1]*s);uv.push(a*PR,prof[k][0]*s)}}
  for(let i=0;i<n;i++)for(const k of[0,1,3,5]){const a=b0+i*7+k,b=a+1,c=a+7,d=c+1;ix.push(a,b,c,b,d,c)}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('normal',new T.Float32BufferAttribute(nor,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);return g}
const quad=()=>new T.PlaneGeometry(1,1);
const SN=window.LOW_GFX?70:120,SPK=[],SP=new Float32Array(SN*3),SS=new Float32Array(SN);let spi=0;
function build(){HS=new T.Scene();HC=new T.PerspectiveCamera();HC.matrixAutoUpdate=false;NS=W().N+1;
 HD=new Float32Array(NS*2*4);HT=new T.DataTexture(HD,NS,2,T.RGBAFormat,T.FloatType);HT.magFilter=HT.minFilter=T.NearestFilter;HT.needsUpdate=true;
 U={uA:{value:V(0,0,0)},uF:{value:V(0,0,0)},uE:{value:V(0,0,0)},uI:{value:0},uFl:{value:0},uLift:{value:1},uT:{value:0},uH:{value:HT},uSide:{value:0},uKH:{value:.0012},uPh:{value:0}};
 const jf=new T.Group();jf.name='hood joint';HS.add(jf);M.jf=jf;
 // pipe ends: dull scale outside, ground bright on the bevel with the wheel's fine scratches running round the joint
 M.steel=new T.Mesh(steelGeo(),mat(`void main(){float z=abs(vU.y),bev=step(z,${(HW+.00005).toFixed(5)});vec3 N=normalize(vN);
  float sc=ns(vec2(vU.x*900.,vU.y*60000.))*.5+ns(vec2(vU.x*260.,vU.y*21000.))*.5,bl=fb(vec2(vU.x*70.,vU.y*260.));
  vec3 b=mix(vec3(.16,.165,.17)*(.55+.8*bl),vec3(.52,.54,.56)*(.65+.6*sc),max(bev,smoothstep(.026,.02,z)*.42));
  gl_FragColor=vec4(film(lit(vP,N,b,mix(.12,.5,bev))),1.);}`,{side:T.DoubleSide}));jf.add(M.steel);
 // the bead: the game's own ribbons (their shape is the weld you ran), with ripples, dark glassy slag along the toes, and their heat
 M.bead=[1,2].map(s=>{const m=new T.Mesh(W().BEAD[s-1].g,mat(`uniform sampler2D uH;uniform float uSide;
  void main(){vec3 N=normalize(vN);if(dot(N,uE-vP)<0.)N=-N;float v=vU.y*2.-1.,q=vU.x*2.1+(1.-v*v)*1.5+ns(vU*vec2(1.3,3.))*.5,r=sin(q*6.2832),toe=smoothstep(.55,.95,abs(v));
  float h=texture2D(uH,vec2((vU.x/${(W().SPAN*PR/.0055).toFixed(4)}*${(NS-1).toFixed(1)}+.5)/${NS.toFixed(1)},uSide)).r;
  vec3 tg=normalize(cross(N,vec3(0.,0.,1.)));N=normalize(N+tg*r*.42);
  vec3 b=mix(vec3(.4,.41,.42)*(.7+.3*r),vec3(.05,.05,.055),toe*.85);
  vec3 c=lit(vP,N,b,mix(.55,.9,toe));c+=hot(h)*(.72+.28*r)*(1.-.45*toe);gl_FragColor=vec4(film(c),1.);}`,{side:T.DoubleSide,uniforms:Object.assign({},U,{uSide:{value:s===1?.25:.75}})}));m.frustumCulled=false;jf.add(m);return m});
 // the puddle: a flat teardrop just behind the rod, bright and wet, its edge freezing; the keyhole ahead of it, a black hole with a melting rim
 // and the fire inside the pipe showing through. uv: x across (-1..1), y along (+ is the way you're travelling)
 M.pud=new T.Mesh(quad(),mat(`uniform float uKH;uniform float uPh;
  void main(){vec2 p=(vU-.5)*vec2(14.,26.);/* mm */float y=p.y,x=p.x,k=uKH*1000.;
   float w=3.1*(1.-smoothstep(-1.,2.6,y)*.55)*smoothstep(-11.5,-5.,y),e=abs(x)/max(w,.01),body=(1.-smoothstep(.86,1.,e))*step(y,2.6)*step(-11.5,y);
   float kd=length(vec2(x/(1.+.12*k),y-2.2-k*.35)*vec2(1.,.82)),hole=1.-smoothstep(k*.82,k*.94,kd),rim=smoothstep(k*1.5+.35,k*.95,kd)*(1.-hole);
   float a=max(body,max(hole,rim)*step(.02,uI+uPh));if(a<.02)discard;
   float near=exp(-dot(vec2(x,y-.6),vec2(x,y-.6))*.06),sw=fb(vec2(x*.7,y*.45+uT*1.9)),cool=smoothstep(-10.5,-1.,y);
   vec3 c=hot(uPh*(.36+.62*cool)*(.82+.36*sw))*(.8+.2*(1.-e*e));
   c+=vec3(.85,.95,1.)*uI*(near*1.5+.5*pow(max(0.,1.-abs(e-.35-.3*sw)),9.)*near);
   c=mix(c,vec3(2.6,1.5,.55)*(uPh*.75+uI*.35),rim*.8);
   float fire=fb(vec2(x*1.1,y*1.1-uT*7.));c=mix(c,vec3(1.1,.36,.05)*uI*fire*fire*1.1,hole);
   gl_FragColor=vec4(film(c),a);}`,{transparent:true,depthWrite:false,side:T.DoubleSide}));M.pud.renderOrder=2;HS.add(M.pud);
 // the rod: a dark bar, its flux burnt back to a glowing cup at the tip
 const rg=new T.CylinderGeometry(1,1,1,14,1,true);rg.translate(0,.5,0);
 M.rod=[0,1].map(i=>{const m=new T.Mesh(rg,mat(`uniform float uPh;void main(){vec3 N=normalize(vN);float d=length(vP-uA),n=fb(vP.xy*900.+vP.z*700.);
  vec3 c=lit(vP,N,vec3(.17,.15,.13)*(.7+.5*n),.06)*.5;c+=hot(exp(-d*330.)*1.5*(uI*.8+uPh*.3))*${i?'0.':'1.'};gl_FragColor=vec4(film(c),1.);}`));m.frustumCulled=false;m.renderOrder=3;HS.add(m);return m});
 // seen face on: the arc (a small white hook under the cup), its blue haze with smoke curling in it, and the flame
 const face=`uniform vec2 uSz;uniform vec3 uC,uX,uY;varying vec2 vU;void main(){vU=uv*2.-1.;vec3 p=uC+uX*vU.x*uSz.x+uY*vU.y*uSz.y;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`;
 const bb=(fs,o)=>{const u={uSz:{value:new T.Vector2(.01,.01)},uC:{value:V(0,0,0)},uX:{value:V(1,0,0)},uY:{value:V(0,1,0)},uI:U.uI,uT:U.uT,uFl:U.uFl};
  const m=new T.Mesh(quad(),new T.ShaderMaterial(Object.assign({uniforms:u,vertexShader:face,fragmentShader:`precision highp float;varying vec2 vU;uniform float uI,uT,uFl;${NOISE}${fs}`,transparent:true,depthWrite:false,depthTest:false},o)));m.frustumCulled=false;HS.add(m);return m};
 M.haze=bb(`void main(){float r=length(vU);if(r>1.)discard;float w=fb(vU*3.2+vec2(uT*.7,-uT*1.6)),a=pow(1.-r,2.6);gl_FragColor=vec4((vec3(.16,.42,.62)*a*.5+vec3(.4,.75,.95)*a*pow(w,3.)*1.5)*uI,1.);}`,{blending:T.AdditiveBlending});M.haze.renderOrder=4;
 M.flame=bb(`void main(){float y=vU.y*.5+.5,x=vU.x;float s=fb(vec2(x*1.6,y*2.-uT*4.2))-.5;x+=s*1.15*y;float n=fb(vec2(x*2.2+3.,y*2.6-uT*5.6));
  float w=mix(.2,.62,smoothstep(0.,.4,y))*(1.-smoothstep(.45,1.,y)*.75),b=(1.-smoothstep(w*.35,w,abs(x)))*smoothstep(0.,.05,y);
  float d=b*smoothstep(.16+.5*y,.42+.52*y,n+.28);if(d<.01)discard;
  vec3 c=mix(vec3(.82,.24,.03),vec3(1.,.56,.1),smoothstep(.2,.8,d));c=mix(c,vec3(1.,.9,.5),smoothstep(.34,0.,y)*d);gl_FragColor=vec4(c*(.5+.6*d),d*clamp(uFl,0.,1.)*.92);}`,{});M.flame.renderOrder=5;
 M.arc=bb(`void main(){float r=length(vU),hk=smoothstep(.5,.12,length(vU*vec2(1.,1.25)-vec2(0.,-.12))),g=pow(max(0.,1.-r),3.);gl_FragColor=vec4(vec3(.92,.98,1.)*hk*1.6*uI+vec3(.55,.8,1.)*g*.9*uI,1.);}`,{blending:T.AdditiveBlending});M.arc.renderOrder=6;
 // sparks: small white and orange dots
 for(let i=0;i<SN;i++)SPK.push({p:V(0,-9,0),v:V(0,0,0),l:1,m:0});const sg=new T.BufferGeometry();sg.setAttribute('position',new T.BufferAttribute(SP,3));sg.setAttribute('aS',new T.BufferAttribute(SS,1));
 M.spk=new T.Points(sg,new T.ShaderMaterial({uniforms:{uPx:{value:1}},vertexShader:`attribute float aS;varying float vS;uniform float uPx;void main(){vS=aS;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);gl_PointSize=aS>0.?uPx*(1.2+2.2*aS):0.;}`,
  fragmentShader:`precision mediump float;varying float vS;void main(){float r=length(gl_PointCoord-.5)*2.;if(r>1.||vS<=0.)discard;gl_FragColor=vec4(mix(vec3(1.,.42,.1),vec3(1.,.95,.85),smoothstep(.2,.7,vS))*(1.-r*r)*min(1.,vS*2.5),1.);}`,transparent:true,depthWrite:false,blending:T.AdditiveBlending}));
 M.spk.frustumCulled=false;M.spk.renderOrder=7;HS.add(M.spk);
 built=true}
// ---------- every game frame, hood up or down: the bead's heat, so a bead you flip the hood down on is as hot as it should be
const _n=V(0,0,0),_tv=V(0,0,0),_a=V(0,0,0),_b=V(0,0,0),_c=V(0,0,0),_d=V(0,0,0),_u=V(0,0,0),_x=V(0,0,0),Y=V(0,1,0),Z=V(0,0,1);let hPh=0;
function step(dt){if(!built){if(!W()||!W().BEAD.length)return;build();hook();try{R.compile(HS,cam)}catch(e){console.error('hood',e)}}
 const w=W(),G=w.G,arc=w.arcOn(),n=Math.round(clamp(G.u,0,1)*w.N),k=Math.exp(-dt/K.glow*1.6);
 for(let i=0;i<NS*2;i++)HD[i*4]*=k;
 if(arc&&G.side){const o=(G.side-1)*NS;for(let i=Math.max(0,n-2);i<=Math.min(w.N,n);i++)HD[(o+i)*4]=1}
 hPh=arc?Math.min(1,hPh+dt*4):hPh*Math.exp(-dt/(K.glow*.5));HT.needsUpdate=true;
 // the arc's flicker: a fast shiver, with now and then a drop of metal crossing and dimming it
 flT-=dt;if(flT<=0){flT=.03+Math.random()*.09;fl=Math.random()<.16?.35+Math.random()*.2:.82+Math.random()*.36}
 last+=dt;
 for(let i=0;i<SN;i++){const s=SPK[i];if(s.l>=s.m){SS[i]=0;continue}s.l+=dt;s.v.y-=9.8*dt;s.p.addScaledVector(s.v,dt);SP[i*3]=s.p.x;SP[i*3+1]=s.p.y;SP[i*3+2]=s.p.z;SS[i]=Math.max(0,1-s.l/s.m)}
 if(arc){frame(G);let q=dt*(window.LOW_GFX?60:110);while(q>0){if(Math.random()<q){const s=SPK[spi=(spi+1)%SN];s.p.copy(_a);s.v.set(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(1.5).addScaledVector(_n,.8).normalize().multiplyScalar(.25+Math.random()*1.3);s.l=0;s.m=.12+Math.random()*.45}q--}}
 M.spk.geometry.attributes.position.needsUpdate=M.spk.geometry.attributes.aS.needsUpdate=true}
// where the arc is: _a the tip down in the joint, _n out of the pipe, _tv the way you're travelling
function frame(G){const w=W(),ph=w.phAt(G.side||1,G.u);_n.set(Math.sin(ph),Math.cos(ph),0);_tv.set(Math.cos(ph),-Math.sin(ph),0).multiplyScalar(G.side===2?-1:1);w.toWD(_n);w.toWD(_tv);
 w.arcPoint(_a);_a.addScaledVector(_n,-.0024)}
const on=()=>!!(built&&window.__W&&__W.hood&&__W.hood()>.5);
const _m=new T.Matrix4(),_q=new T.Vector4(),_bg=new T.Color();
function draw(t){const w=W(),G=w.G,arc=w.arcOn(),P=innerWidth/innerHeight<1;frame(G);U.uT.value=last;U.uLift.value=K.lift;
 const I=arc?fl:0;U.uI.value=I;U.uFl.value=arc?.75+.25*fl:0;U.uPh.value=hPh;
 U.uA.value.copy(_a).addScaledVector(_n,.0052);U.uE.value.copy(cam.position);
 // the flame goes up; where up is into the pipe it spills out round it, and it always trails back over the bead a little
 _u.copy(Y);const dn=_u.dot(_n);if(dn<.15)_u.addScaledVector(_n,.15-dn);_u.addScaledVector(_tv,-.35).normalize();U.uF.value.copy(_a).addScaledVector(_u,.02).addScaledVector(_n,.008);
 // the puddle and keyhole lie along the joint
 const rr=RR(),k=rr&&rr.kh!=null?rr.kh:.0009+.0011*clamp(rr&&rr.k||1,.2,2.2);U.uKH.value=k;
 _x.crossVectors(_tv,_n).normalize();_m.makeBasis(_x,_tv,_n);M.pud.quaternion.setFromRotationMatrix(_m);M.pud.position.copy(_a).addScaledVector(_n,.0011);M.pud.scale.set(.014,.026,1);M.pud.visible=hPh>.02;
 for(const i of[0,1])M.bead[i].visible=w.BEAD[i].mesh.visible;M.jf.matrixAutoUpdate=false;M.jf.matrix.copy(w.jf().matrixWorld);M.jf.matrixWorldNeedsUpdate=true;
 // the rod, with its bend for the bottom
 const len=G.rodLen||0,d=G.tipD||_n,b=Math.min(len,.1),lead=arc||G.ph==='strike';for(const r of M.rod)r.visible=lead&&len>.004;
 _b.copy(_a).addScaledVector(_n,.0012);put(M.rod[0],_b,d,b,.0027);_c.copy(_b).addScaledVector(d,b);if(G.jaw&&len-b>.004){_d.copy(G.jaw).sub(_c);const L=_d.length();put(M.rod[1],_c,_d.multiplyScalar(1/L),L,.0027)}else M.rod[1].visible=false;
 // the picture: the game's camera, magnified about the tip
 const z=P?K.zoom:K.zoomL;cam.updateMatrixWorld();_q.set(_a.x,_a.y,_a.z,1).applyMatrix4(cam.matrixWorldInverse).applyMatrix4(cam.projectionMatrix);const nx=_q.x/_q.w,ny=_q.y/_q.w;
 _m.set(z,0,0,nx*(1-z),0,z,0,ny*(1-z),0,0,1,0,0,0,0,1);HC.projectionMatrix.multiplyMatrices(_m,cam.projectionMatrix);HC.projectionMatrixInverse.copy(HC.projectionMatrix).invert();HC.matrix.copy(cam.matrixWorld);HC.matrixWorld.copy(cam.matrixWorld);HC.matrixWorldInverse.copy(cam.matrixWorldInverse);
 // things that face you
 const e=cam.matrixWorld.elements;_x.set(e[0],e[1],e[2]);_b.set(e[4],e[5],e[6]);_d.copy(_a).addScaledVector(_n,.002);
 set(M.arc,_d,_x,_b,.0075*(.9+.2*fl),.0075*(.9+.2*fl));set(M.haze,_d,_x,_b,.05,.05);
 const h=.03*(.9+.2*Math.sin(last*3.1)),vz=_c.set(e[8],e[9],e[10]);_u.addScaledVector(vz,-_u.dot(vz)*.85);const ul=_u.length();_u.multiplyScalar(1/Math.max(.001,ul));const hh=h*clamp(ul*1.15,.55,1);
 _b.crossVectors(_u,vz).normalize();_d.addScaledVector(_u,hh*.93);set(M.flame,_d,_b,_u,.017,hh);M.arc.visible=M.haze.visible=M.flame.visible=arc;
 M.spk.material.uniforms.uPx.value=R.getPixelRatio();
 const ac=R.autoClear,tm=R.toneMapping,ca=R.getClearAlpha();R.getClearColor(_bg);R.setRenderTarget(null);R.autoClear=true;R.toneMapping=T.NoToneMapping;R.setClearColor(0x010202,1);R.render(HS,HC);R.autoClear=ac;R.toneMapping=tm;R.setClearColor(_bg,ca)}
function put(m,p,d,L,r){m.position.copy(p);m.quaternion.setFromUnitVectors(Y,d);m.scale.set(r,Math.max(1e-4,L),r)}
function set(m,c,x,y,sx,sy){const u=m.material.uniforms;u.uC.value.copy(c);u.uX.value.copy(x);u.uY.value.copy(y);u.uSz.value.set(sx,sy)}
// ---------- takes the frame from the comic look while the hood's down
function hook(){const L=window.LOOK;if(!L||L._hood)return;const a=L.apply;L._hood=true;L.apply=function(t){if(on())draw(t);else a.call(L,t)}}
const go=()=>STEPS.push((dt)=>step(dt||0));
if(window.ready)go();else{const st0=PLAY.start;PLAY.start=function(){st0();go()}}
window.HOOD={draw,on,K,M,step,get heat(){return HD}};
})();
