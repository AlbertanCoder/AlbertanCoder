'use strict';
// parts/night.js: the night itself. Navy overcast sky with a far spruce line, the ground (snow, rutted travel lane, trampled snow,
// the open ditch and the spoil pile), falling snow that only shows in the lights, light shafts, low ice fog, snow on the pipe and skids.
// Everything here runs at call time, after the main script has made T, scene, M and the helpers.
(function(){
const NT='parts/tex/';
const SKY={hor:[.040,.048,.074],zen:[.018,.023,.042],fogD:.028};// linear colours; the film curve crushes these to a deep navy
let NL=null;
function nt(n,srgb){NL=NL||new THREE.TextureLoader();const t=NL.load(NT+n+'.jpg');t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;if(srgb)t.encoding=THREE.sRGBEncoding;return t}
const mix=(a,b,t)=>a+(b-a)*t,sat=v=>Math.max(0,Math.min(1,v)),sstep=(a,b,v)=>{const t=sat((v-a)/(b-a));return t*t*(3-2*t)};
function h2(x,z){const s=Math.sin(x*127.1+z*311.7)*43758.5453;return s-Math.floor(s)}
function vn(x,z){const xi=Math.floor(x),zi=Math.floor(z),fx=x-xi,fz=z-zi,u=fx*fx*(3-2*fx),v=fz*fz*(3-2*fz);return mix(mix(h2(xi,zi),h2(xi+1,zi),u),mix(h2(xi,zi+1),h2(xi+1,zi+1),u),v)}
function fbm(x,z,o=4){let a=.5,s=0;for(let i=0;i<o;i++){s+=a*vn(x,z);x=x*2.03+1.7;z=z*2.03+9.2;a*=.5}return s/(1-Math.pow(.5,o))}// 0..1
const GN=`float nh3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float nn3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(nh3(i),nh3(i+vec3(1,0,0)),f.x),mix(nh3(i+vec3(0,1,0)),nh3(i+vec3(1,1,0)),f.x),f.y),mix(mix(nh3(i+vec3(0,0,1)),nh3(i+vec3(1,0,1)),f.x),mix(nh3(i+vec3(0,1,1)),nh3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float nfbm(vec3 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*nn3(p);p=p*2.03+vec3(1.7,9.2,3.1);a*=.5;}return s*1.07;}
`;
// ---------- fill: the site lights bouncing off the low overcast and the ice fog, only on the ground, spoil and trees (cheap, no real lights)
const SKYFILL=new THREE.Color(.022,.027,.042),FILL_N=6,FILL={P:[],C:[]};for(let i=0;i<FILL_N;i++){FILL.P.push(new THREE.Vector4(0,-99,0,1));FILL.C.push(new THREE.Color(0,0,0))}
function setFill(i,x,y,z,r,rgb){FILL.P[i].set(x,y,z,r);FILL.C[i].setRGB(...rgb)}
// patch a standard material: world position and normal varyings, fill light, optional sparkle and snow/trample/dirt blend
function nightPatch(m,o={}){const prev=m.onBeforeCompile;m.onBeforeCompile=(sh,r)=>{if(prev)prev.call(m,sh,r);
 sh.uniforms.fillP={value:FILL.P};sh.uniforms.skyC={value:SKYFILL};sh.uniforms.fillC={value:FILL.C};
 if(o.blend){sh.uniforms.tTr={value:o.blend.tr};sh.uniforms.tDirt={value:o.blend.dirt}}
 let vs=sh.vertexShader,fs=sh.fragmentShader;
 vs=vs.replace('#include <common>','#include <common>\nvarying vec3 nWP,nWN;'+(o.blend?'attribute vec3 aMix;varying vec3 vMix;':''))
  .replace('#include <project_vertex>','#include <project_vertex>\n{vec4 wp=vec4(transformed,1.);vec3 wn=objectNormal;\n#ifdef USE_INSTANCING\nwp=instanceMatrix*wp;wn=mat3(instanceMatrix)*wn;\n#endif\nnWP=(modelMatrix*wp).xyz;nWN=normalize(mat3(modelMatrix)*wn);}'+(o.blend?'vMix=aMix;':''));
 fs=fs.replace('#include <common>','#include <common>\nvarying vec3 nWP,nWN;uniform vec4 fillP['+FILL_N+'];uniform vec3 fillC['+FILL_N+'];uniform vec3 skyC;\n'+GN+(o.blend?'varying vec3 vMix;uniform sampler2D tTr,tDirt;':''));
 if(o.blend)fs=fs.replace('#include <map_fragment>',`{vec3 sn=texture2D(map,vUv).rgb;vec3 tr=texture2D(tTr,vUv*2.7).rgb*vec3(.92,.94,1.);vec3 dt=texture2D(tDirt,vUv*2.3).rgb;
   float br=nn3(nWP*vec3(.7,.7,.7));vec3 c=mix(sn,tr,clamp(vMix.y*(.8+.5*br),0.,1.));c=mix(c,dt*vec3(1.05,.95,.85),vMix.x);c=mix(c,c*vec3(.55,.56,.6),vMix.z);diffuseColor.rgb*=c;}`)
  .replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.28,vMix.z);');
 fs=fs.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
  {vec3 fi=vec3(0.);for(int i=0;i<${FILL_N};i++){vec3 d=fillP[i].xyz-nWP;float r=length(d)+.001;fi+=fillC[i]*(.35+.65*max(dot(nWN,d/r),0.))/(1.+r*r/(fillP[i].w*fillP[i].w));}
   reflectedLight.indirectDiffuse+=diffuseColor.rgb*(fi+skyC*(.45+.55*max(nWN.y,0.)));}`);
 if(o.sparkle)fs=fs.replace('#include <output_fragment>',`{vec3 sc=floor(nWP*75.);float s1=nh3(sc);float s2=nh3(sc+floor(normalize(nWP-cameraPosition)*30.));
   float sp=step(.988,s1)*step(.45,s2)*smoothstep(.04,.35,dot(outgoingLight,vec3(.3,.6,.1)))*(1.-${o.blend?'max(vMix.x,vMix.z)':'0.'})*smoothstep(.4,.9,nWN.y);outgoingLight+=outgoingLight*sp*7.;}
  #include <output_fragment>`);
 sh.vertexShader=vs;sh.fragmentShader=fs};
 const pk=m.customProgramCacheKey?m.customProgramCacheKey.bind(m):null;m.customProgramCacheKey=()=>(pk?pk():'')+'|night'+(o.blend?'b':'')+(o.sparkle?'s':'');m.needsUpdate=true;return m}
// snow lying on top of things: up-facing faces go white, with a hot zone round the joint where it has melted off
function snowTop(m,amt=1){const prev=m.onBeforeCompile;m.onBeforeCompile=(sh,r)=>{if(prev)prev.call(m,sh,r);
 sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 sWP,sWN;')
  .replace('#include <project_vertex>','#include <project_vertex>\n{vec4 wp=vec4(transformed,1.);vec3 wn=objectNormal;\n#ifdef USE_INSTANCING\nwp=instanceMatrix*wp;wn=mat3(instanceMatrix)*wn;\n#endif\nsWP=(modelMatrix*wp).xyz;sWN=normalize(mat3(modelMatrix)*wn);}');
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 sWP,sWN;\nfloat sh3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}')
  .replace('#include <color_fragment>',`#include <color_fragment>
  float snw=smoothstep(.6,.95,sWN.y-.25+.5*sh3(floor(sWP*vec3(9.,9.,2.3))))*${amt.toFixed(2)}*smoothstep(2.2,3.5,length(sWP.xz));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.78,.81,.86),snw);`)
  .replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.9,snw);')};
 const pk=m.customProgramCacheKey?m.customProgramCacheKey.bind(m):null;m.customProgramCacheKey=()=>(pk?pk():'')+'|snowtop';m.needsUpdate=true}

// ---------- sky: navy overcast, slow cloud texture, the site's glow on the cloud base low down, far spruce tops poking out of the ice fog
PARTS.oldSky=function(){
 const hor=new T.Color(...SKY.hor);scene.fog=new T.FogExp2(hor.clone(),SKY.fogD);scene.background=hor.clone();
 {// reflections and ambient: kept close to the old one (other parts were tuned on it), a touch bluer
  const sk=new T.Scene(),g=new T.SphereGeometry(10,32,16),P=g.attributes.position,col=new Float32Array(P.count*3),c=new T.Color();
  for(let i=0;i<P.count;i++){const y=P.getY(i)/10,x=P.getX(i)/10,z=P.getZ(i)/10;c.setRGB(.02,.027,.048).lerp(new T.Color(.1,.088,.078),Math.max(0,1-Math.abs(y)*4)*.8);if(y<0)c.setRGB(.06,.062,.072);
   const tw=Math.max(0,-x*.7-z*.2+y*.6);c.r+=Math.pow(tw,30)*6;c.g+=Math.pow(tw,30)*5.6;c.b+=Math.pow(tw,30)*4.8;col.set([c.r,c.g,c.b],i*3)}
  g.setAttribute('color',new T.BufferAttribute(col,3));sk.add(new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,side:T.BackSide})));
  scene.environment=new T.PMREMGenerator(R).fromScene(sk,.04).texture}
 const zen=new T.Color(...SKY.zen);
 const m=new T.ShaderMaterial({uniforms:{hor:{value:hor},zen:{value:zen},warm:{value:new T.Color(.05,.036,.022)},time:{value:0}},depthWrite:false,side:T.BackSide,
  vertexShader:'varying vec3 vD;void main(){vD=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:GN+`uniform vec3 hor,zen,warm;uniform float time;varying vec3 vD;
  void main(){vec3 d=normalize(vD);float y=max(d.y,0.);
   vec3 c=mix(hor,zen,pow(smoothstep(0.,.9,y),.55));
   vec2 q=d.xz/(y+.08)*1.1;float cl=nfbm(vec3(q*.9+vec2(time*.004,0.),time*.003));float cl2=nn3(vec3(q*3.3,1.));
   c*=mix(1.,.72+.62*cl+.12*cl2,smoothstep(.02,.25,y));
   float down=smoothstep(.2,1.,-d.z);// toward the rest of the spread
   c+=warm*pow(1.-y,7.)*(.5+1.1*down)*(.8+.4*cl);
   gl_FragColor=vec4(c,1.);}`});
 const dome=new T.Mesh(new T.SphereGeometry(300,48,24),m);dome.renderOrder=-10;dome.frustumCulled=false;scene.add(dome);
 STEPS.push((dt,t)=>{m.uniforms.time.value=t});
 // far spruce line on a ring: the tops stand out of the ice fog against the overcast
 const ring=canvasTex(2048,128,(g,W,H)=>{g.clearRect(0,0,W,H);for(let x=-10;x<W+10;x+=srnd(3,9)){const h=srnd(.35,.95)*H*.8,w=h*srnd(.16,.26);
   g.fillStyle='#fff';g.beginPath();g.moveTo(x,H-h);g.lineTo(x-w,H);g.lineTo(x+w,H);g.closePath();g.fill();
   for(let k=0;k<5;k++){const yy=H-h+h*k/5+h*.12,ww=w*(.35+k*.14);g.fillRect(x-ww,yy,ww*2,2)}}
  const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(.55,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.9)');g.globalCompositeOperation='destination-out';g.fillStyle=gr;g.fillRect(0,0,W,H)},false);
 ring.wrapS=T.RepeatWrapping;ring.repeat.set(5,1);
 const rm=new T.Mesh(new T.CylinderGeometry(230,230,26,64,1,true),new T.MeshBasicMaterial({map:ring,color:hor.clone().multiplyScalar(.5),transparent:true,depthWrite:false,fog:false,side:T.BackSide}));
 rm.position.y=8;rm.renderOrder=-9;rm.frustumCulled=false;scene.add(rm)};

// ---------- ground: one merged mesh: bush floor, spoil pile, open ditch, work strip by the pipe, rutted travel lane, far side
const LANE=[4.5,13.5],DITCH=[-9.5,-7.9],Z0=-95,Z1=38;
function laneH(x,z){// travel lane: two pairs of dually ruts, packed snow between, plowed windrows at the edges
 const w=Math.sin(z*.045)*.22+Math.sin(z*.13+1)*.06;let y=0,dirt=0,tr=.55,ice=0;
 for(const rc of[6.0,7.75,9.45,11.2]){const d=Math.abs(x-(rc+w)),r=sstep(.42,.12,d);y-=r*.075;dirt=Math.max(dirt,r*.5);ice=Math.max(ice,sstep(.3,.05,d)*(.35+.65*fbm(x*3,z*.6,2)));
  y+=sstep(.6,.42,d)*sstep(.2,.42,d)*.03}// slush ridge each side of a rut
 const e0=sstep(5.6,4.6,x),e1=sstep(12.4,13.4,x),berm=Math.max(e0,e1);// edges rise into the plowed bank, clean snow
 const bh=Math.max(0,(fbm(x*.9,z*.22,4)-.32))*.55+(fbm(x*4,z*3,2)-.5)*.06;y=y*(1-berm)+berm*bh*sstep(0,.8,Math.min(x-LANE[0],LANE[1]-x)+.01);
 y+=(fbm(x*2.2,z*2.2,3)-.5)*.025;
 return[y,dirt*(1-berm)+.08*(1-berm),tr*(1-berm),ice*(1-berm)]}
function spoilH(x,z){// spoil: frozen clay ridge ~2.3 m high, lumpy, snow on the tops and dusting the flanks
 const xc=-12.4+(fbm(z*.03,3.1,2)-.5)*1.2,hw=2.7+(fbm(z*.05,7.7,2)-.5)*.8,H=2.2+(fbm(z*.04,1.3,3)-.5)*.9;
 const u=(x-xc)/hw;let y=u*u<1?H*Math.pow(1-u*u,1.1):0;
 y+=(fbm(x*1.1,z*1.1,4)-.5)*.8*sstep(0,.4,y)+(fbm(x*4,z*4,3)-.5)*.22*sstep(0,.2,y);// clods and slumps
 y=Math.max(y,0)*sstep(DITCH[0],DITCH[0]-.5,x);
 const edge=sstep(DITCH[0]+.05,DITCH[0]-.7,x);// churned dirt on the lip of the ditch
 return[y,Math.max(.25*(1-edge)+.15,0),0,0]}
function workH(x,z){// work strip between the ditch and the lane: trampled round the joint and the tower, dirt spilled off the ditch lip
 let tr=0;for(const[cx,cz,r]of[[1.6,.3,5.5],[4.6,.6,3.2],[1.4,-8.8,3.6],[-2.2,-9.2,3.4],[-5.6,-4.8,3],[3.2,-4.2,3.5]]){const d=Math.hypot(x-cx,z-cz)/r;tr=Math.max(tr,sstep(1,.35,d+(fbm(x*.9,z*.9,2)-.5)*.5))}
 tr=Math.max(tr,sstep(1.3,.4,Math.abs(x-(-3.4+Math.sin(z*.2)*.3)))*.55);// sideboom track path along the line
 tr=Math.max(tr,sstep(.9,.2,Math.abs(x))*.45);// under the string, walked along by everyone
 const dl=sstep(-6.6,DITCH[1],x);
 return[(fbm(x*2,z*2,3)-.5)*.03*(1-dl),sat(dl*.85*(.6+.6*fbm(x*2,z*.8,3))),tr,0]}
function gridGeo(nx,nz,fn){const P=[],U=[],A=[],I=[];
 for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const r=fn(i/nx,j/nz);P.push(r[0],r[1],r[2]);U.push(r[3],r[4]);A.push(r[5],r[6],r[7])}
 for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+1,c=a+nx+1,d=c+1;I.push(a,c,b,b,c,d)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setAttribute('aMix',new T.Float32BufferAttribute(A,3));g.setIndex(I);g.computeVertexNormals();return g}
const TILE=4.44;
function strip(x0,x1,nx,z0,z1,nz,hf){return gridGeo(nx,nz,(u,v)=>{const x=mix(x0,x1,u),z=mix(z0,z1,v),r=hf?hf(x,z):[0,0,0,0];return[x,r[0],z,x/TILE,-z/TILE,r[1],r[2],r[3]]})}
function ditchGeo(){// cross-section from the spoil lip down the frozen wall, across the floor, up the near wall; walls wander a little
 const prof=[[0,0,.5],[.12,-.06,.8],[.24,-.5,1],[.3,-1.1,1],[.36,-1.62,.9],[.5,-1.8,.35],[.8,-1.82,.3],[1.1,-1.8,.35],[1.24,-1.62,.9],[1.3,-1.1,1],[1.36,-.5,1],[1.48,-.06,.8],[1.6,0,.5]];
 const nz=Math.round((Z1-Z0)/.6),L=[0];for(let i=1;i<prof.length;i++)L.push(L[i-1]+Math.hypot(prof[i][0]-prof[i-1][0],prof[i][1]-prof[i-1][1]));
 return gridGeo(prof.length-1,nz,(u,v)=>{const i=Math.round(u*(prof.length-1)),p=prof[i],z=mix(Z0,Z1,v),edge=i===0||i===prof.length-1;
  const j=edge?0:(fbm(z*.7,i*3.1,3)-.5)*.22,jy=edge?0:(fbm(z*1.3,i*1.7,2)-.5)*.1;
  const floorSnow=p[1]<-1.7?.55:0,frost=p[1]>-.15?.3:0;
  return[DITCH[0]+p[0]+j,p[1]+jy,z,L[i]/TILE*1.6,-z/TILE,Math.max(0,p[2]-floorSnow*.6-frost),floorSnow*.3,0]})}
PARTS.ground=function(){
 const sn=pbr('snow_02',[1,1],{roughness:1,color:0xc8d0dc});sn.map=tex('snow_soft',[1,1],true);sn.normalScale.set(1.1,1.1);
 const dirt=nt('night_dirt',true),trm=nt('night_trample',true);
 nightPatch(sn,{blend:{tr:trm,dirt},sparkle:true});M.nightGround=sn;
 const gs=[
  strip(-60,-16,22,Z0,Z1,40),// bush floor under the trees
  strip(-16,DITCH[0],30,Z0,Z1,Math.round((Z1-Z0)/.45),spoilH),
  ditchGeo(),
  strip(DITCH[1],LANE[0],50,Z0,Z1,Math.round((Z1-Z0)/.5),workH),
  strip(LANE[0],LANE[1],60,Z0,Z1,Math.round((Z1-Z0)/.4),laneH),
  strip(LANE[1],60,24,Z0,Z1,40),
  strip(-260,260,10,-330,Z0,10),strip(-260,-60,6,Z0,Z1,6),strip(60,260,6,Z0,Z1,6),strip(-260,260,10,Z1,160,6)];
 {const sg=gs[1],P=sg.attributes.position,N=sg.attributes.normal,A=sg.attributes.aMix;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);if(y<.05)continue;
  const sn_=sstep(.6,.88,N.getY(i)+(fbm(x*2.3,z*2.3,3)-.5)*.5);A.setX(i,Math.max(A.getX(i),(1-sn_)*.95))}}
 const g=new T.Mesh(T.BufferGeometryUtils.mergeBufferGeometries(gs),sn);g.receiveShadow=true;scene.add(g);
 // the black spruce wall each side of the right-of-way: stacked cones, snow caught on the boughs
 const tg=T.BufferGeometryUtils.mergeBufferGeometries([0,1,2,3,4].map(i=>{const g=new T.ConeGeometry(1.35-i*.25,2.4-i*.2,8,2).toNonIndexed();g.translate(0,1.3+i*1.35,0);
   const c=new Float32Array(g.attributes.position.count*3),P=g.attributes.position;for(let k=0;k<P.count;k++){const yl=P.getY(k)-(1.3+i*1.35),h=2.4-i*.2,low=sstep(-.1,-.5,yl/h);const s=low*(.5+.5*h2(k,i))*.4;c.set([mix(.11,.62,s),mix(.15,.66,s),mix(.12,.72,s)],k*3)}
   g.setAttribute('color',new T.BufferAttribute(c,3));return g}).concat([(()=>{const g=new T.CylinderGeometry(.12,.16,1.4,5).toNonIndexed().translate(0,.7,0);g.setAttribute('color',new T.BufferAttribute(new Float32Array(g.attributes.position.count*3).fill(.12),3));return g})()]));
 const tm=new T.MeshStandardMaterial({color:0x6f7a72,roughness:1,vertexColors:true});nightPatch(tm);
 const trees=new T.InstancedMesh(tg,tm,1100),m4=new T.Matrix4(),q=new T.Quaternion();let n=0;
 for(const side of[-1,1])for(let z=Z1+10;z>-210;z-=srnd(1.3,2.4))for(let row=0;row<4;row++){if(n>=1100)break;const x=side*(side<0?17.5:15.5)+side*row*srnd(2.2,3.4)+srnd(-1,1),s=srnd(.85,1.7);
  q.setFromEuler(new T.Euler(0,srnd(0,6),0));m4.compose(V(x,0,z+srnd(-.8,.8)),q,V(s*srnd(.8,1.05),s*srnd(1,1.6),s));trees.setMatrixAt(n++,m4)}
 trees.count=n;trees.receiveShadow=true;scene.add(trees)};

// ---------- falling snow: one instanced draw, moved on the GPU, lit only by the real lamps in the scene, streaked, soft when close
let FLAKES=null;const NL_=8;
PARTS.snow=function(){const N=+(QS.get('flakes')||9000),q=new T.InstancedBufferGeometry();
 q.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));q.setIndex([0,1,2,0,2,3]);
 const s=new Float32Array(N*4);for(let i=0;i<N*4;i++)s[i]=Math.random();q.setAttribute('aSeed',new T.InstancedBufferAttribute(s,4));q.instanceCount=N;
 const lp=[],ld=[],lc=[],lk=[];for(let i=0;i<NL_;i++){lp.push(V(0,-99,0));ld.push(V(0,1,0));lc.push(V(0,0,0));lk.push(V(-2,-1.9,0))}
 const m=new T.ShaderMaterial({uniforms:{uTime:{value:0},uBox:{value:V(30,11,38)},uRes:{value:new T.Vector2(1280,720)},uShut:{value:.05},uFocus:{value:2.6},uK:{value:+(QS.get('fk')||1.1)},uFar:{value:30},lP:{value:lp},lD:{value:ld},lC:{value:lc},lK:{value:lk}},
  transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,
  vertexShader:`uniform float uTime,uShut,uFocus,uK,uFar;uniform vec3 uBox;uniform vec2 uRes;uniform vec3 lP[${NL_}],lD[${NL_}],lC[${NL_}],lK[${NL_}];
  attribute vec4 aSeed;varying vec2 vQ;varying float vHL,vW;varying vec3 vCol;
  void main(){float r=aSeed.w;
   vec3 vel=vec3(.35+.25*sin(uTime*.37+r*20.),-(.5+.55*r),.1*cos(uTime*.29+r*17.));
   vec3 p=aSeed.xyz*uBox+vel*uTime+vec3(sin(uTime*1.7+r*40.),0.,cos(uTime*1.3+r*31.))*.12;
   vec3 fwd=-vec3(viewMatrix[0][2],viewMatrix[1][2],viewMatrix[2][2]);
   vec3 o=vec3(cameraPosition.x+fwd.x*uBox.z*.32-uBox.x*.5,0.,cameraPosition.z+fwd.z*uBox.z*.32-uBox.z*.5);
   p=mod(p-o,uBox)+o;
   vec3 L=vec3(0.);vec3 toCam=normalize(cameraPosition-p);
   for(int i=0;i<${NL_};i++){vec3 d=p-lP[i];float dd=dot(d,d);vec3 dn=d*inversesqrt(dd+1e-4);float sp=smoothstep(lK[i].x,lK[i].y,dot(dn,lD[i]));
    float rf=lK[i].z>0.?pow(clamp(1.-pow(sqrt(dd)/lK[i].z,4.),0.,1.),2.):1.;float ph=.55+2.2*pow(max(dot(dn,toCam),0.),6.);L+=lC[i]*sp*rf*ph/(dd+.4);}
   vec4 c0=projectionMatrix*viewMatrix*vec4(p,1.),c1=projectionMatrix*viewMatrix*vec4(p-vel*uShut,1.);
   if(c0.w<.12||c1.w<.12){gl_Position=vec4(2.,2.,2.,1.);return;}
   vec2 h=uRes*.5,s0=c0.xy/c0.w*h,s1=c1.xy/c1.w*h;float dist=c0.w;
   float pxm=h.y*projectionMatrix[1][1]/dist,rad=.005*pxm;
   float coc=dist<uFocus?(uFocus/dist-1.)*2.2:(1.-uFocus/dist)*.9;coc=min(coc,5.);
   float w=max(rad+coc,.85);vec2 ax=s0-s1;float len=length(ax);vec2 dir=len>.001?ax/len:vec2(0.,1.),nrm=vec2(-dir.y,dir.x);
   vec2 sp=(s0+s1)*.5+dir*position.y*(len*.5+w)+nrm*position.x*w;
   gl_Position=vec4(sp/h*c0.w,c0.z,c0.w);
   vQ=vec2(position.y*(len*.5+w),position.x*w);vHL=len*.5;vW=w;
   float fade=(1.-smoothstep(uFar*.45,uFar,dist))*smoothstep(1.,2.6,dist);
   vCol=L*uK*fade*min(1.,(rad*rad*3.+.08)/(w*(len+w)))*vec3(.95,.97,1.);}`,
  fragmentShader:`varying vec2 vQ;varying float vHL,vW;varying vec3 vCol;
  void main(){float da=max(abs(vQ.x)-vHL,0.);float d=length(vec2(da,vQ.y))/vW;float a=1.-smoothstep(.15,1.,d);gl_FragColor=vec4(vCol*a*a,1.);}`});
 FLAKES=new T.Mesh(q,m);FLAKES.frustumCulled=false;FLAKES.renderOrder=5;scene.add(FLAKES)};
let LIGHTS=[];
function gatherLights(){const L=[];scene.traverse(o=>{if((o.isSpotLight||o.isPointLight)&&o.visible)L.push(o)});
 L.sort((a,b)=>(b.intensity+(b===window.STROBE_L?40:0))-(a.intensity+(a===window.STROBE_L?40:0)));LIGHTS=L.slice(0,NL_)}
const _a=new THREE.Vector3(),_b=new THREE.Vector3(),_rs=new THREE.Vector2();
function lightUniforms(u,i,l){l.getWorldPosition(_a);u.lP.value[i].copy(_a);
 if(l.isSpotLight){l.target.getWorldPosition(_b);u.lD.value[i].copy(_b).sub(_a).normalize();u.lK.value[i].set(Math.cos(l.angle),Math.cos(l.angle*(1-l.penumbra))+.0001,l.distance)}
 else{u.lD.value[i].set(0,1,0);u.lK.value[i].set(-2,-1.9,l.distance)}
 u.lC.value[i].set(l.color.r,l.color.g,l.color.b).multiplyScalar(l.intensity*(l.isSpotLight?1:.25))}// point lights here sit inside tarps or on cabs: most of their light is blocked
PARTS.stepSnow=function(dt,t){if(!FLAKES)return;const u=FLAKES.material.uniforms;u.uTime.value=t;R.getDrawingBufferSize(_rs);if(comp&&comp.renderTarget1)_rs.set(comp.renderTarget1.width,comp.renderTarget1.height);u.uRes.value.copy(_rs);
 for(let i=0;i<LIGHTS.length;i++)lightUniforms(u,i,LIGHTS[i])};

// ---------- light shafts in the snow: soft additive cones, brighter at the lamp, drifting snow texture, faded at the ground and near the eye
function shaft(from,to,r0,r1,rgb,o={}){const L=from.distanceTo(to),g=new T.CylinderGeometry(r0,r1,L,28,10,true);g.translate(0,-L/2,0);
 const m=new T.ShaderMaterial({uniforms:{c:{value:new T.Color(...rgb)},L:{value:L},time:{value:0},gnd:{value:o.gnd??1.2}},transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,
  vertexShader:'varying float t;varying vec3 vN,vV,vW;uniform float L;void main(){t=-position.y/L;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vec4 mv=viewMatrix*w;vV=normalize(-mv.xyz);vN=normalize(normalMatrix*normal);gl_Position=projectionMatrix*mv;}',
  fragmentShader:GN+`varying float t;varying vec3 vN,vV,vW;uniform vec3 c;uniform float time,gnd;
  void main(){float e=abs(dot(vN,vV));float a=pow(1.-t,1.25)*pow(e,2.2)/(.25+t*2.);
   float n=nfbm(vW*vec3(1.4,.45,1.4)+vec3(0.,time*.9,time*.15));float s=nn3(vW*vec3(9.,1.6,9.)+vec3(0.,time*2.6,0.));
   a*=(.55+.75*n)*(.8+.5*s*s);
   a*=smoothstep(0.,gnd,vW.y)*smoothstep(.8,4.5,length(cameraPosition-vW));
   gl_FragColor=vec4(c*a,1.);}`});
 const b=new T.Mesh(g,m);b.position.copy(from);b.quaternion.setFromUnitVectors(V(0,-1,0),to.clone().sub(from).normalize());b.frustumCulled=false;b.renderOrder=4;scene.add(b);
 STEPS.push((dt,t)=>{m.uniforms.time.value=t});return b}

// ---------- low ice fog: one instanced draw of soft billboards along the right-of-way, lit by whatever lamp is near
function iceFog(){const N=78,q=new T.InstancedBufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3));q.setIndex([0,1,2,0,2,3]);
 const B=new Float32Array(N*4),C=new Float32Array(N*4),fc=scene.fog.color,glow=[...LIGHTS.map(l=>{const p=l.getWorldPosition(V(0,0,0));const s=l.isSpotLight?l.target.getWorldPosition(V(0,0,0)):p.clone();
   return{p:p.clone().lerp(s,.5),c:l.color.clone().multiplyScalar(Math.min(l.intensity,600)*.0009)}}),
  {p:V(-3,3,-31),c:new T.Color(.5,.47,.42)},{p:V(-3,3,-59),c:new T.Color(.45,.42,.37)},{p:V(0,1.5,-64),c:new T.Color(.5,.2,.06)},{p:V(-3,3,-113),c:new T.Color(.3,.28,.25)},{p:V(0,1.5,-118),c:new T.Color(.35,.14,.04)}];
 const tmp=new T.Color();
 for(let i=0;i<N;i++){const z=mix(26,-120,Math.pow(i/N,1.25))+srnd(-3,3),x=srnd(-15,15),w=srnd(7,15);B.set([x,srnd(-.25,-.05),z,w],i*4);
  tmp.copy(fc).multiplyScalar(1.35);for(const gl of glow){const d2=gl.p.distanceToSquared(V(x,1,z));tmp.r+=gl.c.r*8/(d2+8);tmp.g+=gl.c.g*8/(d2+8);tmp.b+=gl.c.b*8/(d2+8)}
  C.set([tmp.r,tmp.g,tmp.b,srnd(.16,.3)],i*4)}
 q.setAttribute('aB',new T.InstancedBufferAttribute(B,4));q.setAttribute('aC',new T.InstancedBufferAttribute(C,4));q.instanceCount=N;
 const m=new T.ShaderMaterial({uniforms:{time:{value:0}},transparent:true,depthWrite:false,
  vertexShader:'attribute vec4 aB,aC;varying vec2 vUv,vO;varying vec4 vC;varying float vF;void main(){vUv=position.xy+vec2(.5,0.);vec4 mv=viewMatrix*vec4(aB.xyz,1.);mv.xy+=position.xy*vec2(aB.w,aB.w*.22);vC=aC;vO=aB.xz*.071;vF=smoothstep(1.5,9.,-mv.z);gl_Position=projectionMatrix*mv;}',
  fragmentShader:GN+`uniform float time;varying vec2 vUv,vO;varying vec4 vC;varying float vF;
  void main(){float n=nfbm(vec3(vUv*vec2(3.,1.2)+vO+vec2(time*.02,0.),time*.03+vO.x));float u=abs(vUv.x*2.-1.);
   float m=pow(max(1.-u*u,0.),1.6)*smoothstep(0.,.3,vUv.y)*(1.-smoothstep(.25,1.,vUv.y));
   gl_FragColor=vec4(vC.rgb,vC.a*m*smoothstep(.2,.75,n)*vF);}`});
 const f=new T.Mesh(q,m);f.frustumCulled=false;f.renderOrder=3;scene.add(f);STEPS.push((dt,t)=>{m.uniforms.time.value=t})}

// ---------- after everything is built
PARTS.night=function(){
 gatherLights();
 // fill: the overcast over each lit spot throws a faint light on the snow, spoil and trees nearby
 let tw=null;for(const l of LIGHTS)if(l.isSpotLight&&l.castShadow&&(!tw||l.intensity>tw.intensity))tw=l;
 const twp=tw?tw.getWorldPosition(V(0,0,0)):V(-6.3,7,-4.6);
 setFill(0,twp.x,twp.y+1,twp.z,9,[.3,.29,.27]);// tower spill behind and to the sides, onto the spoil and the ditch
 setFill(1,-5.5,6,-31,9,[.35,.33,.3]);setFill(2,-5.8,6,-59,9,[.3,.28,.25]);setFill(3,-5.8,6,-113,9,[.22,.2,.18]);
 setFill(4,0,2.5,-64,5,[.12,.05,.015]);setFill(5,2,2.2,-1,4,[.012,.007,.003]);
 // light shafts: the tower gets one broad cone over its four lamps, other spot lamps get one each unless they already have one
 const have=[];scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.isShaderMaterial&&o.material.uniforms&&o.material.uniforms.L&&o.material.uniforms.c)have.push(o.position.clone())});
 for(const l of LIGHTS){if(!l.isSpotLight)continue;const p=l.getWorldPosition(V(0,0,0)),tg=l.target.getWorldPosition(V(0,0,0)),dir=tg.clone().sub(p).normalize(),len=Math.min(p.distanceTo(tg)*1.15,l.distance||30,30);
  const end=p.clone().addScaledVector(dir,len),r1=len*Math.tan(l.angle)*.8;
  if(l===tw)shaft(p,end,.75,r1,[.075,.072,.066].map(v=>v*+(QS.get('tb')||2.2)),{gnd:2.2});
  else if(!have.some(h=>h.distanceTo(p)<1.4))shaft(p,end,.12,r1,[.045,.044,.042].map(v=>v*Math.min(1.6,l.intensity/80)),{gnd:.8})}
 iceFog();
 // snow on what's been lying out: the strung pipe, skids, bags, caps, fence posts, the tower trailer
 for(const k of['coat','timber','bag','cap','post','tower'])if(M[k])snowTop(M[k],k==='coat'?.9:1);
};
})();
