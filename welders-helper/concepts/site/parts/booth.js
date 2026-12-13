'use strict';
// parts/booth.js: the B pressure test's booth (play.html?mode=btest, window.BTEST). Looks only: the game's jobs drive it through window.BOOTH.
// A welding test booth against the long wall of a test shop: grey concrete floor, a back wall of grey sheet steel, orange-red vinyl strip
// curtains on the other three sides (the door gap on the +x side), an overhead fluorescent fixture, a steel bench with a vise, a stick
// welder with a rod oven on top, a fume extractor arm off the back wall, a bucket for stubs, a 4.5" grinder, a chipping hammer and a wire
// brush. In the middle a 6G stand holds the coupon: two 6" schedule 80 pieces (168.3 mm outside, 10.97 mm wall, 150 mm long each), 37.5 deg
// bevels with a 1.6 mm land and a 2.4 mm root gap, the pipe's axis 45 deg off level. Outside the door: a made-up Safety Codes Officer
// (parts/crew.js 'examiner') with a clipboard and a flashlight, and a small hydraulic bend tester with the four side-bend straps.
// Layout (metres): the coupon's joint is at the origin's plumb line, 1.05 up; the booth runs x -1.25..1.25 (the steel wall at -x, the door
// at +x), z -1.25..1.25; neighbouring booths either side along z; the shop floor opens out toward +x. Nothing here is lit or built late:
// every light and mesh is made while loading (the game can't add lights later), materials are shared, most of it is merged per material.
// No brand names, logos, writing or phone numbers anywhere.
(function(){
if(!window.BTEST)return;
/* indoors under the shop's lights the shift doesn't matter: the booth is always built with the day shift's settings (no night-blue shadows in
   the comic look, the day's film exposure); the sun and sky are re-aimed as the shop's overhead lights (shopLights below) */
window.SHIFT='day';
let sd=97;const r=(a,b)=>{sd=(sd*16807)%2147483647;return a+(sd/2147483647)*(b-a)};
const D2R=Math.PI/180;
// ---------- sizes (metres)
const BX=1.25,BZ=1.25,RAIL=2.0;// booth half-sizes and the curtain rail's height
const OD=.1683,R0=OD/2,WALL=.01097,RI=R0-WALL,LAND=.0016,BEV=37.5*D2R,PL=.15,GAP0=.0024;// the coupon: 6" schedule 80
const DOOR=[-.2,.7];// the gap in the front strips (z), where you walk in
const ST={t:.010,w:WALL,L:.200,Rn:.025};// a side-bend strap: 10 mm thick (the way it bends), as wide as the wall (root edge to cap edge), 200 mm long;
// it bends round a 40 mm plunger (radius 20 mm), so the middle of its thickness runs at 25 mm
const B={};// what's exported (window.BOOTH)
let V_,J,JQ;
const cylX=(k,m,rd,l,x,y,z,sg)=>k.add(m,new T.CylinderGeometry(rd,rd,l,sg||18),V_(x,y,z),[0,0,Math.PI/2]);
// ---------- small canvas textures (photo detail; the comic look blurs these away and keeps the material's colour)
function concreteTex(){const t=canvasTex(512,512,(g,W,H)=>{g.fillStyle='#8e8d89';g.fillRect(0,0,W,H);
 for(let i=0;i<9000;i++){const v=r(105,170)|0;g.fillStyle=`rgba(${v},${v-1},${v-5},${r(.03,.12)})`;g.fillRect(r(0,W),r(0,H),r(1,3),r(1,3))}
 for(let i=0;i<60;i++){const v=r(50,80);g.fillStyle=`rgba(${v|0},${v*.96|0},${v*.88|0},${r(.03,.08)})`;g.beginPath();g.ellipse(r(0,W),r(0,H),r(10,70),r(6,34),r(0,3),0,7);g.fill()}// trowel marks, old stains
 for(let i=0;i<12;i++){g.strokeStyle=`rgba(40,38,34,${r(.08,.2)})`;g.lineWidth=1;g.beginPath();let x=r(0,W),y=r(0,H);g.moveTo(x,y);for(let k=0;k<8;k++){x+=r(-14,14);y+=r(-14,14);g.lineTo(x,y)}g.stroke()}// hairline cracks
 g.fillStyle='rgba(38,36,33,.75)';g.fillRect(0,0,W,3);g.fillRect(0,0,3,H)});// the saw-cut joints (the texture is one 4 m bay)
 t.wrapS=t.wrapT=T.RepeatWrapping;return t}
function spatterTex(){return canvasTex(512,512,(g,W,H)=>{g.clearRect(0,0,W,H);// welding spatter, slag and grinding dust on the booth floor
 const gr=g.createRadialGradient(W/2,H/2,20,W/2,H/2,W/2);gr.addColorStop(0,'rgba(55,50,44,.45)');gr.addColorStop(1,'rgba(55,50,44,0)');g.fillStyle=gr;g.fillRect(0,0,W,H);
 for(let i=0;i<1600;i++){const a=r(0,7),d=Math.pow(r(0,1),.7)*W*.48,v=r(20,60);g.fillStyle=`rgba(${v|0},${v*.88|0},${v*.72|0},${r(.25,.8)})`;g.beginPath();g.arc(W/2+Math.cos(a)*d,H/2+Math.sin(a)*d,r(.6,2.6),0,7);g.fill()}
 for(let i=0;i<90;i++){const v=r(60,90);g.fillStyle=`rgba(${v|0},${v+3|0},${v+7|0},${r(.3,.6)})`;g.save();g.translate(r(60,W-60),r(60,H-60));g.rotate(r(0,6));g.fillRect(-r(2,7),-1.5,r(4,14),3);g.restore()}})}// slag chips
function sheetTex(){return canvasTex(512,256,(g,W,H)=>{g.fillStyle='#9a9fa4';g.fillRect(0,0,W,H);// the booth's back sheets: mill finish, heat tint and spatter round where the work is
 for(let y=0;y<H;y+=2){g.fillStyle=`rgba(${r(0,1)<.5?'255,255,255':'0,0,0'},${r(.01,.04)})`;g.fillRect(0,y,W,2)}
 for(let i=0;i<7;i++){const x=r(.3,.75)*W,y=r(.35,.7)*H,gr=g.createRadialGradient(x,y,2,x,y,r(30,70));gr.addColorStop(0,'rgba(70,52,40,.2)');gr.addColorStop(1,'rgba(70,52,40,0)');g.fillStyle=gr;g.fillRect(0,0,W,H)}
 for(let i=0;i<420;i++){const v=r(25,60);g.fillStyle=`rgba(${v|0},${v*.9|0},${v*.8|0},${r(.25,.6)})`;g.beginPath();g.arc(r(.25,.8)*W,r(.3,.8)*H,r(.4,1.3),0,7);g.fill()}})}
function benchTex(){return canvasTex(256,256,(g,W,H)=>{g.fillStyle='#7b7f84';g.fillRect(0,0,W,H);// a steel bench top: grinder swirls, spatter, scale
 for(let i=0;i<260;i++){g.strokeStyle=`rgba(${r(0,1)<.5?'230,232,236':'40,40,42'},${r(.04,.12)})`;g.lineWidth=r(.5,1.5);g.beginPath();const x=r(0,W),y=r(0,H),rd=r(6,30),a=r(0,6);g.arc(x,y,rd,a,a+r(.5,1.6));g.stroke()}
 for(let i=0;i<500;i++){const v=r(20,50);g.fillStyle=`rgba(${v|0},${v*.92|0},${v*.82|0},${r(.3,.8)})`;g.beginPath();g.arc(r(0,W),r(0,H),r(.4,1.5),0,7);g.fill()}})}
function millTex(){const t=canvasTex(512,128,(g,W,H)=>{g.fillStyle='#575c63';g.fillRect(0,0,W,H);// hot-rolled pipe: blue-grey mill scale, faintly mottled, rolling lines along it
 for(let i=0;i<900;i++){const v=r(70,100)|0;g.fillStyle=`rgba(${v},${v+3},${v+8},${r(.04,.12)})`;g.beginPath();g.ellipse(r(0,W),r(0,H),r(1,6),r(1,3),0,0,7);g.fill()}
 for(let i=0;i<40;i++){g.fillStyle=`rgba(${r(0,1)<.5?'120,126,134':'40,43,48'},${r(.05,.12)})`;g.fillRect(r(0,W),0,r(1,3),H)}
 for(let i=0;i<25;i++){g.fillStyle=`rgba(118,78,48,${r(.06,.14)})`;g.beginPath();g.arc(r(0,W),r(0,H),r(.8,2.5),0,7);g.fill()}});t.wrapS=t.wrapT=T.RepeatWrapping;return t}
function groundTex(){return canvasTex(256,64,(g,W,H)=>{g.fillStyle='#c9cdd2';g.fillRect(0,0,W,H);// a freshly ground band: fine scratches round the pipe
 for(let i=0;i<500;i++){g.fillStyle=`rgba(${r(0,1)<.5?'240,242,246':'70,72,76'},${r(.05,.18)})`;g.fillRect(r(0,W),r(0,H),r(6,40),.8)}})}
function formTex(){return canvasTex(256,352,(g,W,H)=>{g.fillStyle='#f4f2ea';g.fillRect(0,0,W,H);// the examiner's sheet: boxes and lines, no words
 g.fillStyle='#9aa0a8';g.fillRect(18,18,120,10);g.fillRect(18,34,80,6);g.strokeStyle='#8a9098';g.lineWidth=1.5;
 for(let y=60;y<330;y+=22){g.beginPath();g.moveTo(18,y);g.lineTo(W-18,y);g.stroke();g.strokeRect(W-44,y-16,12,12);g.strokeRect(W-26,y-16,12,12)}
 g.fillStyle='#c4c8cc';for(let y=60;y<330;y+=22)g.fillRect(18,y-12,r(50,130),5);
 g.strokeStyle='#2a3a7a';g.lineWidth=2;for(let y=60;y<200;y+=22){g.beginPath();g.moveTo(W-42,y-10);g.lineTo(W-38,y-5);g.lineTo(W-33,y-15);g.stroke()}})}// a few ticks in pen
// ---------- materials (shared; most have no maps so they share shader programs)
function mats(){const S_=(c,o)=>new T.MeshStandardMaterial(Object.assign({color:c,roughness:.6,metalness:0},o||{}));
 const fl=concreteTex();fl.repeat.set(15.3/4,24/4);
 Object.assign(M,{
  bFloor:S_(0xffffff,{map:fl,roughness:.88}),bSpat:new T.MeshStandardMaterial({map:spatterTex(),transparent:true,depthWrite:false,roughness:.9}),
  bClad:S_(0xb4b9be,{roughness:.5,metalness:.4}),bShop:S_(0x9ea2a6,{roughness:.8}),bCeil:S_(0x4b4f54,{roughness:.9}),bDoor:S_(0xd9dbdc,{roughness:.5,metalness:.2}),
  bSheet:S_(0xffffff,{map:sheetTex(),roughness:.45,metalness:.55}),bTube:S_(0x8b9095,{roughness:.4,metalness:.65}),
  bCurt:S_(0xc8381a,{roughness:.32,transparent:true,opacity:.84,side:T.DoubleSide}),
  bBench:S_(0x34383c,{roughness:.55,metalness:.55}),bTop:S_(0xffffff,{map:benchTex(),roughness:.4,metalness:.7}),
  bStand:S_(0x2f4050,{roughness:.5,metalness:.4}),bSteel:S_(0x9ea3a8,{roughness:.35,metalness:.85}),bDarkS:S_(0x2a2c2f,{roughness:.45,metalness:.6}),
  bMach:S_(0x4a4f55,{roughness:.45,metalness:.35}),bPanel:S_(0x17191b,{roughness:.45}),bGlass:S_(0x0b1410,{roughness:.1,metalness:.3}),
  bOven:S_(0x8b9096,{roughness:.38,metalness:.6}),bRed:S_(0xa81e16,{roughness:.5}),bWood:S_(0x9a6b3c,{roughness:.75}),bCopper:S_(0xb8733f,{roughness:.35,metalness:.9}),
  bHose:S_(0x25272a,{roughness:.75}),bHood:S_(0xc4c8cb,{roughness:.45,metalness:.3}),bLine:S_(0xe2b21b,{roughness:.6}),bHous:S_(0xe6e7e6,{roughness:.5,metalness:.2}),
  bLamp:new T.MeshBasicMaterial({color:new T.Color(4.2,4.3,4.5)}),bPilot:new T.MeshBasicMaterial({color:new T.Color(2.6,1.1,.15)}),
  bPress:S_(0x34404c,{roughness:.5,metalness:.35}),bBlack:S_(0x131416,{roughness:.55,metalness:.3}),bGauge:S_(0xf1f0ea,{roughness:.3}),bRubber:S_(0x101010,{roughness:.6}),
  bBoard:S_(0x7a5634,{roughness:.75}),bPaper:S_(0xffffff,{map:formTex(),roughness:.9}),bLens:new T.MeshBasicMaterial({color:new T.Color(.12,.12,.11)}),
  bFlux:S_(0x8a7f74,{roughness:.9}),bLead:M.lead||S_(0x0e0e0e,{roughness:.45})});
 // the coupon: mill scale on the outside, a ground band an inch back from each bevel (outside and in), ground bevels and land, dark bore
 const mt=millTex();mt.repeat.set(1,1);const gt=groundTex();
 Object.assign(M,{cpScale:S_(0xaeb3bb,{map:mt,roughness:.7,metalness:.25}),cpClean:S_(0xe2e5e8,{map:gt,roughness:.32,metalness:.9}),
  cpBevel:S_(0xf2f4f6,{map:gt,roughness:.28,metalness:.9}),cpBore:S_(0x34302c,{roughness:.85,metalness:.3}),cpCut:S_(0x9a9ea3,{roughness:.4,metalness:.8}),
  cpRaw:S_(0x7d8186,{roughness:.5,metalness:.7})});
 brightSteel(M.cpBevel,true);brightSteel(M.cpClean,false);/* the ground band too, without the bevel's outline normals */
 // a side-bend strap: the cut faces etched (the weld's cross-section shows darker), the other faces machined; the crack is ink-black
 M.stEtch=etchMat();M.stPlain=S_(0xa4a8ad,{roughness:.35,metalness:.75});M.stCrack=new T.MeshBasicMaterial({color:0x050404,side:T.DoubleSide});}
/* the bevels and land are freshly ground steel (Shad, 12 Dec): never in shadow. Comic: drawn lit; realistic: they keep most of their own colour.
   Unlike the pipeline's (parts/looks.js L.steel) this needs no radius test: only the bevel and land faces use this material. */
function brightSteel(m,bevel){m.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader
  .replace('#include <dithering_fragment>','#ifdef LOOK_FLAT\nlkLit=2.4;\n#endif\n#include <dithering_fragment>')
  .replace('#include <output_fragment>','#ifndef LOOK_FLAT\noutgoingLight=max(outgoingLight,diffuseColor.rgb*.75);\n#endif\n#include <output_fragment>')};
 m.customProgramCacheKey=()=>'boothSteel';if(!bevel)return;
 /* comic outlines: the bevel faces lean halfway out to the pipe's own outward direction (in the coupon's frame, so it works tilted) and say
    they're a bevel (.5), so the lines along the groove draw faint, the way parts/looks.js L.bevelN does on the pipeline */
 const n=new T.MeshNormalMaterial();n.onBeforeCompile=sh=>{
  sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 lkR;varying float lkr;').replace('#include <begin_vertex>','#include <begin_vertex>\nlkr=length(position.xy);lkR=normalMatrix*vec3(position.xy,0.);');
  sh.fragmentShader=sh.fragmentShader.replace('#include <packing>','#include <packing>\n#undef OPAQUE\nvarying vec3 lkR;varying float lkr;').replace('#include <normal_fragment_begin>',
   '#include <normal_fragment_begin>\nnormal=normalize(mix(normal,normalize(lkR),.55*smoothstep('+(RI+.0008).toFixed(5)+','+(RI+.0016).toFixed(5)+',lkr)));')
   .replace('gl_FragColor = vec4( packNormalToRGB( normal ), opacity );','gl_FragColor=vec4(packNormalToRGB(normal),.5);')};
 n.customProgramCacheKey=()=>'boothBevN';m.lookN=n}
/* the etched cut face of a strap: uv.x is mm along the strap from the weld's centre line, uv.y runs 0 at the root edge to 1 at the cap edge.
   Weld metal mid-grey with the passes' boundaries bowing up toward the cap (root, hot pass, two fills, cap), a dark heat-affected band
   along each fusion line, light parent metal. Worked out per pixel, so the comic look (which blurs textures away) still shows it. */
function etchMat(){const m=new T.MeshStandardMaterial({color:0xffffff,roughness:.45,metalness:.35});
 m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec2 vEt;').replace('#include <begin_vertex>','#include <begin_vertex>\nvEt=uv;');
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec2 vEt;').replace('#include <color_fragment>',`#include <color_fragment>
   {float y=clamp(vEt.y,0.,1.),hw=mix(2.7,9.2,y)+1.3*smoothstep(.82,1.,y),d=abs(vEt.x)-hw;
    float wm=1.-smoothstep(-.12,.12,d),hz=smoothstep(-.12,.12,d)*(1.-smoothstep(1.5,2.1,d));
    float q=y-.07*pow(clamp(abs(vEt.x)/hw,0.,1.),2.),pl=0.;
    for(int i=1;i<5;i++){float b=float(i)*.2-.03;pl=max(pl,1.-smoothstep(.006,.02,abs(q-b)));}
    vec3 c=vec3(.52,.51,.49)*(1.+.035*sin(vEt.x*.9+y*4.));c=mix(c,vec3(.13,.12,.115),hz);c=mix(c,vec3(.25,.24,.23)*(1.-.45*pl),wm);
    diffuseColor.rgb=c;}`)};
 m.customProgramCacheKey=()=>'strapEtch';return m}
// ---------- the shop round the booths: floor, the long wall the booths stand against, the far walls, ceiling and its lamps
function shop(){const k=new Kit(),G=new T.Group();
 const fl=new T.Mesh(new T.PlaneGeometry(15.32,24),M.bFloor);fl.rotation.x=-Math.PI/2;fl.position.set(-1.32+15.32/2,0,0);fl.receiveShadow=true;G.add(fl);
 const sp=new T.Mesh(new T.PlaneGeometry(2.4,2.4),M.bSpat);sp.rotation.x=-Math.PI/2;sp.position.set(0,.002,0);sp.receiveShadow=true;G.add(sp);// spatter round the stand
 // the long wall: ribbed steel cladding (12" ribs), a concrete block knee wall below it
 {const x0=-1.33,Lz=24,P=.305,prof=[[0,0],[.1,0],[.125,.032],[.165,.032],[.19,0]],pos=[],H0=1.2,H1=6.5;
  for(let z=-Lz/2;z<Lz/2-1e-6;z+=P)for(let i=0;i<prof.length;i++){const a=prof[i],b=i+1<prof.length?prof[i+1]:[P,0];
   const za=z+a[0],zb=z+b[0],xa=x0+a[1],xb=x0+b[1];pos.push(xa,H0,za,xb,H1,zb,xb,H0,zb,xa,H0,za,xa,H1,za,xb,H1,zb)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.computeVertexNormals();
  const w=new T.Mesh(g,M.bClad);w.receiveShadow=true;G.add(w);
  k.box('bShop',x0-.2,x0,0,H0,-Lz/2,Lz/2)}
 k.box('bShop',14,14.2,0,6.5,-12,12).box('bShop',-1.33,14,0,6.5,12,12.2).box('bShop',-1.33,14,0,6.5,-12.2,-12);// far walls
 k.box('bDoor',13.96,14,0,4.4,-2.6,2.6);for(let y=.55;y<4.4;y+=.55)k.box('bDarkS',13.94,13.96,y-.02,y,-2.6,2.6);// the big overhead door, its panel joints
 k.box('bDarkS',13.95,14,4.4,4.6,-2.75,2.75).box('bDarkS',13.95,14,0,4.6,-2.75,-2.6).box('bDarkS',13.95,14,0,4.6,2.6,2.75);
 k.box('bCeil',-1.33,14,6.5,6.6,-12,12);for(const x of[2,6,10])k.box('bDarkS',x-.08,x+.08,5.9,6.5,-12,12);// ceiling, its trusses
 for(const x of[4,9])for(const z of[-5,0,5]){k.cylY('bDarkS',.24,.2,x,6.15,z,14,.12);k.add('bLamp',new T.CircleGeometry(.22,14),V_(x,6.04,z),[Math.PI/2,0,0])}// high-bay lamps (glow only)
 k.box('bLine',1.42,1.52,0,.003,-12,12);// the yellow walkway line in front of the booths
 // a fire extinguisher on its hook by the press stand, a cabinet down the wall
 k.cylY('bRed',.075,.42,2.5,.3,-1.28,14).cylY('bBlack',.03,.08,2.5,.55,-1.28,8).rod('bBlack',V_(2.5,.56,-1.28),V_(2.58,.4,-1.21),.009,5);
 k.box('bPress',-1.3,-.75,0,1.9,4.2,5.1).box('bDarkS',-.752,-.746,.95,.97,4.25,5.05);
 k.build(G,false);return G}
// ---------- a curtain booth: steel tube frame, vinyl strips on the sides and the front (the front gapped for a door if given)
function curtains(k,z0,z1,door){const x0=-BX,x1=BX,tb=.019;
 for(const[x,z]of[[x1,z0],[x1,z1],[x0+.03,z0],[x0+.03,z1]]){k.box('bTube',x-tb,x+tb,0,RAIL+.03,z-tb,z+tb).box('bTube',x-.07,x+.07,0,.008,z-.07,z+.07)}
 k.box('bTube',x1-.012,x1+.012,RAIL,RAIL+.024,z0,z1);for(const z of[z0,z1])k.box('bTube',x0,x1,RAIL,RAIL+.024,z-.012,z+.012);
 if(door)for(const z of door)k.box('bTube',x1-tb,x1+tb,0,RAIL+.03,z-tb,z+tb);// door posts
 const strip=(pos,ry,bow,h=RAIL-.16)=>{const g=new T.PlaneGeometry(.2,h,1,6),p=g.attributes.position,b=r(-.012,.012),tw=r(-.1,.1);
  for(let i=0;i<p.count;i++){const y=p.getY(i)/h+.5,x=p.getX(i);p.setZ(i,b*Math.sin(y*Math.PI)+x*tw*y+bow*y*y)}g.computeVertexNormals();k.add('bCurt',g,pos,[0,ry+r(-.06,.06),0])};
 const H=RAIL-.16,yc=.14+H/2;
 for(const z of[z0+.06,z1-.06])for(let x=x0+.12;x<x1-.05;x+=.17)strip(V_(x,yc,z),0,r(-.01,.01));// side walls
 for(let z=z0+.1;z<z1-.05;z+=.17){if(door&&z>door[0]-.02&&z<door[1]+.02)continue;strip(V_(x1,yc,z),Math.PI/2,r(-.01,.01))}// the front
 if(door)for(const[z,s]of[[door[0]+.02,-1],[door[1]-.02,1]])for(let i=0;i<3;i++)strip(V_(x1+.012+i*.012,yc,z-s*(.05+i*.035)),Math.PI/2+s*(.35+i*.14),s*.02);}// strips pushed back off the door, bunched by the posts
// ---------- the booth's back wall: two sheets of grey steel on the frame, bolted, scorched round where the work is
function backWall(k){for(const[z0,z1]of[[-BZ,0],[0,BZ]])k.box('bSheet',-BX,-BX+.006,0,2.25,z0+.003,z1-.003);
 for(const y of[.1,1.1,2.15])for(let z=-1.15;z<1.2;z+=.3)k.add('bDarkS',new T.CylinderGeometry(.008,.008,.006,8),V_(-BX+.009,y,z),[0,0,Math.PI/2])}
// ---------- the bench along the -z curtain: steel top, angle legs, a shelf, a bench vise; the tools and the loose coupon pieces on it
const BENCH={x0:-.75,x1:.35,z0:-1.2,z1:-.62,y:.872};
function bench(k){const{x0,x1,z0,z1,y}=BENCH;
 k.box('bTop',x0,x1,y-.012,y,z0,z1);
 for(const x of[x0+.02,x1-.02])for(const z of[z0+.02,z1-.02]){k.box('bBench',x-.025,x+.025,0,y-.012,z-.025,z+.025)}
 k.box('bBench',x0,x1,y-.08,y-.012,z1-.006,z1).box('bBench',x0,x1,.16,.17,z0+.01,z1-.01).box('bBench',x0,x1,.1,.17,z0,z0+.006);// apron, shelf
 // bench vise at the front right corner: base, fixed jaw, sliding jaw, screw and its handle
 const vx=.22,vz=z1+.02;k.box('bStand',vx-.06,vx+.06,y,y+.02,vz-.13,vz-.01).box('bStand',vx-.045,vx+.045,y+.02,y+.1,vz-.12,vz-.07).box('bStand',vx-.045,vx+.045,y+.02,y+.1,vz-.04,vz-.005);
 k.box('bDarkS',vx-.044,vx+.044,y+.088,y+.1,vz-.071,vz-.067).box('bDarkS',vx-.044,vx+.044,y+.088,y+.1,vz-.045,vz-.041);// the jaws' hardened faces
 k.rod('bSteel',V_(vx,y+.05,vz-.005),V_(vx,y+.05,vz+.05),.009,8).rod('bSteel',V_(vx-.09,y+.05,vz+.05),V_(vx+.09,y+.05,vz+.05),.005,6);
 for(const s of[-1,1])k.add('bBlack',new T.SphereGeometry(.011,8,6),V_(vx+s*.092,y+.05,vz+.05));
 // a box of rods and a pair of pliers on the shelf, a scrap offcut
 k.box('bOven',x0+.1,x0+.5,.17,.23,z0+.1,z0+.22).box('bSteel',x0+.6,x0+.85,.17,.18,z0+.15,z0+.35)}
// ---------- the welder: a generic stick machine on a cart, front panel toward the joint (+x), leads plugged in; the rod oven on top
const MACH={x0:-1.2,x1:-.64,z0:.6,z1:.94,y0:.14,y1:.6};
function machine(k){const{x0,x1,z0,z1,y0,y1}=MACH,zc=(z0+z1)/2;
 k.box('bMach',x0,x1,y0,y1,z0,z1).box('bPanel',x1-.002,x1+.004,y0+.04,y1-.03,z0+.02,z1-.02);
 k.box('bDarkS',x0-.02,x1+.02,.1,y0,z0-.02,z1+.02);for(const x of[x0,x1])for(const z of[z0,z1])k.cylZ('bRubber',.045,.03,x,.045,z,12);// cart and its wheels
 for(const z of[z0-.002,z1-.004])for(let y=y0+.1;y<y1-.08;y+=.03)k.box('bPanel',x0+.08,x1-.1,y,y+.012,z,z+.006);// louvres on both sides
 k.cylZ('bTube',.012,.3,x1+.03,y1-.03,zc,8).box('bTube',x1-.02,x1+.03,y1-.045,y1-.015,z0+.01,z0+.03).box('bTube',x1-.02,x1+.03,y1-.045,y1-.015,z1-.03,z1-.01);// handle
 // the panel: big amps knob, a meter window, the on/off switch, a pilot light, the two output sockets with the leads plugged in
 k.add('bBlack',new T.CylinderGeometry(.034,.036,.028,24),V_(x1+.018,.45,zc-.07),[0,0,Math.PI/2]).box('bSteel',x1+.03,x1+.034,.45,.475,zc-.073,zc-.067);
 k.box('bGlass',x1+.003,x1+.006,.48,.52,zc+.03,zc+.12).box('bSteel',x1+.003,x1+.012,.4,.43,zc+.09,zc+.11).box('bSteel',x1+.012,x1+.03,.415,.42,zc+.097,zc+.103);
 k.add('bPilot',new T.SphereGeometry(.007,8,6),V_(x1+.006,.4,zc+.05));
 for(const z of[zc-.07,zc+.07]){k.cylZ('bBlack',.02,.03,x1+.015,.25,z,14);k.add('bRubber',new T.CylinderGeometry(.016,.016,.07,10),V_(x1+.06,.25,z),[0,0,Math.PI/2])}
 B.machine={knob:{pos:V_(x1+.032,.45,zc-.07),normal:V_(1,0,0)},plus:V_(x1+.09,.25,zc-.07),minus:V_(x1+.09,.25,zc+.07)}}
// the rod oven: a grey can on the machine, a hinged lid with a handle, a thermostat dial and a pilot light, its cord; 7018 rods inside
function oven(G){const g=new T.Group(),k=new Kit(),R=.08,H=.4,x=-.95,z=(MACH.z0+MACH.z1)/2,y0=MACH.y1;
 const can=new T.CylinderGeometry(R,R,H,24,1,true);k.add('bOven',can,V_(0,H/2,0)).add('bDarkS',new T.CircleGeometry(R,20),V_(0,.004,0),[-Math.PI/2,0,0]);
 k.add('bOven',new T.TorusGeometry(R,.006,6,24),V_(0,H,0),[Math.PI/2,0,0]).add('bOven',new T.TorusGeometry(R,.006,6,24),V_(0,.03,0),[Math.PI/2,0,0]);// rolled rims
 k.cylY('bDarkS',.05,.02,0,.005,0,16);// its foot
 k.add('bBlack',new T.CylinderGeometry(.018,.018,.012,16),V_(R+.004,.09,0),[0,0,Math.PI/2]).box('bSteel',R+.01,R+.012,.09,.105,-.002,.002);// thermostat dial and its pointer
 k.add('bPilot',new T.SphereGeometry(.006,8,6),V_(R*.92,.14,R*.38));
 k.rod('bLead',V_(-R,.06,0),V_(-R-.03,.0,-.02),.005,5);
 for(let i=0;i<14;i++){const a=r(0,6.28),d=Math.sqrt(r(0,1))*R*.75;k.cylY('bFlux',.0024,.06,Math.cos(a)*d,H-.035,Math.sin(a)*d,5)}// rod ends in the can
 k.build(g);const lid=new T.Group(),lk=new Kit();lk.cylY('bOven',R+.006,.026,R+.006,.013,0,24).rod('bBlack',V_(R+.006-.03,.04,0),V_(R+.006+.03,.04,0),.006,6).box('bBlack',R-.03,R-.026,.026,.04,-.004,.004).box('bBlack',R+.032,R+.036,.026,.04,-.004,.004);
 lk.build(lid);lid.position.set(-R-.006,H,0);g.add(lid);// hinged at the back (-x)
 g.position.set(x,y0,z);G.add(g);
 B.oven={group:g,lid:o=>{lid.rotation.z=o?-1.9:0},mouth:()=>g.localToWorld(V_(0,H,0)),dial:()=>g.localToWorld(V_(R+.01,.09,0))}}
// ---------- the fume extractor: a wall bracket on the back sheets, two arms of ribbed hose with struts, a hood aimed at the joint
function extractor(k){const W0=V_(-BX+.02,1.95,-.5),E=V_(-.72,2.08,-.46),Hd=V_(-.16,1.58,-.38),aim=J.clone().sub(Hd).normalize();
 k.box('bDarkS',-BX+.006,-BX+.05,1.85,2.05,-.58,-.42).cylY('bDarkS',.05,.16,W0.x+.06,W0.y,W0.z,14);
 const hose=(a,b)=>{const L=a.distanceTo(b),n=Math.round(L/.025),pts=[];for(let i=0;i<=n;i++){const t=i/n;pts.push(new T.Vector2(.068+(i%2?.006:0),t*L))}
  const g=new T.LatheGeometry(pts,14),q=new T.Quaternion().setFromUnitVectors(V_(0,1,0),b.clone().sub(a).normalize());g.applyQuaternion(q);g.translate(a.x,a.y,a.z);k.add('bHose',g);
  for(const s of[-1,1]){const o=V_(0,0,s*.085);k.rod('bTube',a.clone().add(o),b.clone().add(o),.008,6)}};
 hose(V_(W0.x+.06,W0.y,W0.z),E);const hb=Hd.clone().addScaledVector(aim,-.12);hose(E,hb);
 k.add('bDarkS',new T.SphereGeometry(.085,14,10),E);
 const bell=[[.07,0],[.075,.04],[.1,.09],[.15,.15],[.165,.17]].map(p=>new T.Vector2(p[0],p[1]));const bg=new T.LatheGeometry(bell,24);
 bg.applyQuaternion(new T.Quaternion().setFromUnitVectors(V_(0,1,0),aim));bg.translate(hb.x,hb.y,hb.z);k.add('bHood',bg);
 const rim=new T.TorusGeometry(.17,.008,6,24);rim.applyQuaternion(new T.Quaternion().setFromUnitVectors(V_(0,0,1),aim));const rp=hb.clone().addScaledVector(aim,.17);rim.translate(rp.x,rp.y,rp.z);k.add('bBlack',rim)}
// ---------- the light: a two-tube fluorescent fixture on chains over the booth; its one light is the hoarding's light in the pipeline game
function fixture(k){const y=2.48,L=1.25;k.box('bHous',-.09,.09,y,y+.07,-L/2,L/2).box('bHous',-.095,-.085,y-.03,y,-L/2,L/2).box('bHous',.085,.095,y-.03,y,-L/2,L/2);
 for(const x of[-.04,.04]){k.cylZ('bLamp',.013,L-.06,x,y-.012,0,10);for(const s of[-1,1])k.box('bHous',x-.018,x+.018,y-.03,y,s*(L/2-.03)-.015,s*(L/2-.03)+.015)}
 for(const s of[-1,1])k.rod('bDarkS',V_(0,y+.07,s*.5),V_(0,6.5,s*.5),.005,4);
 const l=new T.PointLight(0xf1f5ff,+(new URLSearchParams(location.search).get('flu')||26),10,2);l.position.set(0,y-.1,0);return l}
// ---------- the 6G stand: base plate, post, an arm along under the low end, a swivel hub (set at 45), a V-block and a band round the pipe
function stand(k){const P=V_(0,0,.42),ya=.80,JM=new T.Matrix4().compose(J,JQ,V_(1,1,1));
 k.box('bStand',P.x-.25,P.x+.25,0,.028,P.z-.25,P.z+.25).cylY('bStand',.0445,ya+.02,P.x,ya/2+.01,P.z,16).cylY('bStand',.055,.09,P.x,ya-.01,P.z,16);
 k.rod('bSteel',V_(P.x+.055,ya-.01,P.z),V_(P.x+.12,ya-.01,P.z),.008,6).add('bBlack',new T.SphereGeometry(.014,8,6),V_(P.x+.125,ya-.01,P.z));// collar's T-screw
 for(const s of[-1,1])k.add('bStand',new T.CylinderGeometry(.008,.008,.02,6),V_(P.x+s*.2,.038,P.z+s*.2));// floor bolts
 k.box('bStand',P.x-.025,P.x+.025,ya-.025,ya+.025,-.06,P.z);// the arm, 2" square tube
 cylX(k,'bStand',.05,.07,0,ya+.012,-.04);cylX(k,'bSteel',.012,.16,.06,ya+.012,-.04,8);k.add('bBlack',new T.SphereGeometry(.016,8,6),V_(.14,ya+.012,-.04));// swivel hub and its locking handle
 // the V-block and band, made in the coupon's frame (z along the pipe, y to its 12 o'clock) at 120 mm down the low piece
 const loc=(g,m)=>{g.applyMatrix4(JM);k.add(m,g)},zc=.118;
 const vs=new T.Shape([[-.062,-.17],[.062,-.17],[.062,-.0545],[0,-.119],[-.062,-.0545]].map(p=>new T.Vector2(p[0],p[1])));
 const vg=new T.ExtrudeGeometry(vs,{depth:.06,bevelEnabled:false});vg.translate(0,0,zc-.03);loc(vg,'bStand');
 const pl=new T.BoxGeometry(.05,.035,.05);pl.translate(0,-.188,zc);loc(pl,'bStand');// the bracket down to the hub
 const band=new T.CylinderGeometry(R0+.004,R0+.004,.028,40,1,true,-Math.PI*.76,Math.PI*1.52);band.rotateX(Math.PI/2);band.rotateZ(Math.PI);band.translate(0,0,zc);loc(band,'bSteel');
 for(const s of[-1,1]){const lug=new T.BoxGeometry(.016,.03,.03);lug.translate(s*.066,-.06,zc);loc(lug,'bSteel')}
 const sc=new T.CylinderGeometry(.006,.006,.08,6);sc.rotateZ(Math.PI/2);sc.translate(.09,-.06,zc);loc(sc,'bSteel');const kn=new T.SphereGeometry(.012,8,6);kn.translate(.13,-.06,zc);loc(kn,'bBlack');// tensioning screw
 // the ground clamp on the post, the stinger hook
 k.box('bCopper',P.x+.04,P.x+.07,.4,.44,P.z-.02,P.z+.02).rod('bRed',V_(P.x+.07,.42,P.z),V_(P.x+.17,.36,P.z),.009,6).rod('bRed',V_(P.x+.07,.43,P.z+.01),V_(P.x+.17,.42,P.z+.03),.009,6);
 k.rod('bSteel',V_(P.x+.044,.9-.1,P.z),V_(P.x+.09,.9-.1,P.z),.005,5).rod('bSteel',V_(P.x+.09,.8,P.z),V_(P.x+.09,.83,P.z),.005,5);
 return P}
// the stinger hanging on its hook, its lead and the work lead running to the machine
function leads(G,P){const k=new Kit(),hx=P.x+.09,hy=.83;
 const g=new T.Group();{const s=new Kit();s.box('bCopper',-.014,.014,-.05,0,-.012,.012).cylY('bBlack',.019,.15,0,-.13,0,12).cylY('bBlack',.022,.03,0,-.055,0,12);s.build(g)}
 g.position.set(hx,hy,P.z);G.add(g);B.stinger={group:g};
 const tube=(pts)=>k.add('bLead',new T.TubeGeometry(new T.CatmullRomCurve3(pts),48,.011,6));const mz=(MACH.z0+MACH.z1)/2,mx=MACH.x1+.09;
 tube([V_(hx,hy-.2,P.z),V_(hx+.04,.3,P.z+.05),V_(hx,.012,P.z+.25),V_(-.2,.012,.62),V_(mx+.06,.012,mz-.07),V_(mx,.25,mz-.07)]);
 tube([V_(P.x+.17,.39,P.z),V_(P.x+.22,.1,P.z+.04),V_(P.x+.1,.012,P.z+.2),V_(-.3,.012,.75),V_(mx+.08,.012,mz+.07),V_(mx,.25,mz+.07)]);
 k.build(G)}
// ---------- the coupon: one piece is a lathe of its outline (land, bevel, ground band, mill scale, saw-cut end, bore) from z=0 (its land)
// to z=PL, outward faces only. o.clean false: as it comes, mill scale up to a machined bevel and a feather-thin land (the loose pieces)
function piece(o={}){const g=new T.Group(),land=o.land??LAND,clean=o.clean!==false,bh=(R0-RI-land)*Math.tan(BEV),N=96;
 const seg=(pts,m,n=N)=>{const ge=new T.LatheGeometry(pts.map(p=>new T.Vector2(p[0],p[1])),n);ge.rotateX(Math.PI/2);const me=new T.Mesh(ge,M[m]);me.castShadow=me.receiveShadow=true;g.add(me);return me};
 const bv=clean?'cpBevel':'cpRaw',band=.025;
 seg([[RI,0],[RI+land,0],[R0,bh]],bv);
 if(clean){seg([[R0,bh],[R0,bh+band]],'cpClean');seg([[R0,bh+band],[R0,PL]],'cpScale',64);seg([[RI,PL],[RI,band]],'cpBore',48);seg([[RI,band],[RI,0]],'cpClean')}
 else{seg([[R0,bh],[R0,PL]],'cpScale',64);seg([[RI,PL],[RI,0]],'cpBore',48)}
 seg([[R0,PL],[RI,PL]],'cpCut',64);return g}
function coupon(){const grp=new T.Group(),hi=piece(),lo=piece();
 hi.rotation.x=Math.PI;lo.rotation.x=0;/* hi runs along local -z (the upper piece on the stand), lo along +z (the one the stand's band holds) */
 grp.add(hi,lo);grp.position.copy(J);grp.quaternion.copy(JQ);let gap=GAP0;
 const set=mm=>{gap=Math.max(0,mm)/1000;hi.position.z=-gap/2;lo.position.z=gap/2};set(GAP0*1000);
 B.coupon={group:grp,pieces:{upper:hi,lower:lo},setGap:set,gap:()=>gap*1000,show:v=>{grp.visible=!!v},
  size:{od:OD,wall:WALL,length:PL,bevelDeg:37.5,land:LAND,gapMM:GAP0*1000}};return grp}
// the loose pieces on the bench, before prep: lying on their sides, bevel ends out
function loose(G){const g=new T.Group(),a=piece({clean:false,land:.0003}),b=piece({clean:false,land:.0003});
 a.position.set(-.64,BENCH.y+R0,-.9-PL/2);b.position.set(-.44,BENCH.y+R0,-.98+PL/2);b.rotation.y=Math.PI;a.rotation.z=.4;b.rotation.z=-1.1;
 g.add(a,b);G.add(g);B.loose={group:g,pieces:[a,b],show:v=>{g.visible=!!v}}}
// ---------- tools on the bench: 4.5" grinder (on its side, handle up), chipping hammer with a spring handle, a long-handled wire brush
function tools(G){const y=BENCH.y;
 {const g=new T.Group(),k=new Kit();// grinder: disc centre at the origin, spindle along +y, body along +x
  k.cylY('bBlack',.057,.006,0,.003,0,28).cylY('bDarkS',.012,.012,0,.012,0,10);
  k.add('bSteel',new T.CylinderGeometry(.064,.064,.03,24,1,true,Math.PI*.5,Math.PI),V_(0,.02,0)).add('bSteel',new T.CylinderGeometry(.064,.064,.004,24,1,false,Math.PI*.5,Math.PI),V_(0,.035,0));// guard
  k.box('bDarkS',-.035,.035,.03,.075,-.03,.03);k.add('bMach',new T.CylinderGeometry(.03,.028,.2,16),V_(.13,.052,0),[0,0,Math.PI/2]);
  k.add('bBlack',new T.CylinderGeometry(.031,.031,.05,16),V_(.2,.052,0),[0,0,Math.PI/2]).box('bBlack',.06,.08,.075,.082,-.008,.008);// grip, switch
  k.rod('bBlack',V_(0,.055,.03),V_(0,.055,.12),.011,8);// side handle
  k.add('bLead',new T.TubeGeometry(new T.CatmullRomCurve3([V_(.23,.052,0),V_(.32,.04,.03),V_(.42,.01,-.02),V_(.5,.006,.06)]),20,.0045,5));
  k.build(g);g.rotation.set(0,.5,-.12,'YXZ');g.position.set(-.13,y+.002,-.95);G.add(g);B.grinder={group:g}}/* set down on its disc, the back of the body resting on the bench */
 {const g=new T.Group(),k=new Kit();// chipping hammer: head along x (chisel one end, point the other), coil spring handle along +z
  k.box('bDarkS',-.06,.06,-.009,.009,-.009,.009);k.add('bDarkS',new T.ConeGeometry(.0095,.05,4),V_(-.085,0,0),[0,0,Math.PI/2,'XYZ']);
  k.add('bDarkS',new T.BoxGeometry(.04,.018,.004).translate(.08,0,0));
  const pts=[];for(let i=0;i<=140;i++){const t=i/140,a=t*Math.PI*2*24;pts.push(V_(Math.cos(a)*.011,Math.sin(a)*.011,.012+t*.17))}k.add('bSteel',new T.TubeGeometry(new T.CatmullRomCurve3(pts),420,.0022,4));
  k.cylZ('bSteel',.012,.012,0,0,.19,10);k.build(g);g.position.set(.2,y+.0095,-1.12);g.rotation.y=-.3;G.add(g);B.hammer={group:g}}
 {const g=new T.Group(),k=new Kit();// wire brush: a long wooden handle, a block of steel bristles underneath at one end
  k.box('bWood',-.14,.14,0,.012,-.014,.014).box('bWood',.02,.14,-.016,0,-.014,.014);
  for(let i=0;i<4;i++)for(let j=0;j<19;j++)k.box('bSteel',.025+j*.0062,.027+j*.0062,-.04,-.016,-.012+i*.008,-.010+i*.008);
  k.build(g);g.rotation.set(Math.PI/2,.25,0,'YXZ');g.position.set(-.3,y+.015,-.74);G.add(g);B.brush={group:g}}}/* on its side */
// the stub bucket: a steel pail with its bail, stubs in it
function bucket(G){const g=new T.Group(),k=new Kit();
 k.add('bOven',new T.CylinderGeometry(.135,.115,.26,22,1,true),V_(0,.13,0)).add('bDarkS',new T.CircleGeometry(.115,18),V_(0,.004,0),[-Math.PI/2,0,0]).add('bOven',new T.TorusGeometry(.135,.005,5,22),V_(0,.26,0),[Math.PI/2,0,0]);
 k.add('bSteel',new T.TorusGeometry(.14,.003,4,20,Math.PI),V_(0,.25,0),[0,.3,0]);
 for(let i=0;i<22;i++){const a=r(0,6.28),d=Math.sqrt(r(0,1))*.09,l=r(.03,.06);k.add(i%3?'bFlux':'bSteel',new T.CylinderGeometry(.0024,.0024,l,5),V_(Math.cos(a)*d,.02+r(0,.05),Math.sin(a)*d),[r(-1.2,1.2),0,r(-1.2,1.2)])}
 k.build(g);g.position.set(.5,0,.32);G.add(g);B.bucket={group:g}}
// ---------- the press table outside the booth, with a small hydraulic bend tester and the four straps
const PRESS={x:1.92,y:.8,z:-.8};// the table's centre and height; the press sits on it with its front toward +x, the straps beside it
function pressTable(k){const x0=PRESS.x-.3,x1=PRESS.x+.3,z0=PRESS.z-.45,z1=PRESS.z+.45,y=PRESS.y;
 k.box('bTop',x0,x1,y-.02,y,z0,z1);for(const x of[x0+.03,x1-.03])for(const z of[z0+.03,z1-.03])k.box('bBench',x-.025,x+.025,0,y-.02,z-.025,z+.025);
 k.box('bBench',x0+.03,x1-.03,.15,.165,z0+.03,z1-.03)}
// the strap's shape: s along it (m, 0 at the weld), n through its thickness (+ = the outside of the bend, the side that stretches), z across
// its face (- = root edge). Bent by phi each side round a mandrel at the origin (bendPt); straight legs carry on from the arc.
function bendPt(s,n,z,phi,out){const Rr=ST.Rn+n,a0=ST.Rn*phi;
 if(Math.abs(s)<=a0&&phi>0){const a=s/ST.Rn;return out.set(Rr*Math.sin(a),-Rr*Math.cos(a),z)}
 const sg=s<0?-1:1,e=Math.abs(s)-a0,a=sg*phi;return out.set(Rr*Math.sin(a)+sg*e*Math.cos(phi),-Rr*Math.cos(a)+e*Math.sin(phi),z)}
function gridMesh(mat,faces){// faces: [{a:[...], b:[...], f:(a,b)=>[s,n,z], uv:(a,b)=>[u,v], out:[x,y,z]}] -> one mesh, each face its own vertices
 const S=[],U=[],I=[];let base=0;
 for(const F of faces){const na=F.a.length,nb=F.b.length,o=base;for(const a of F.a)for(const b of F.b){S.push(F.f(a,b));U.push(F.uv?F.uv(a,b):[0,0])}
  const tri=[];for(let i=0;i<na-1;i++)for(let j=0;j<nb-1;j++){const p=o+i*nb+j,q=p+nb;tri.push([p,q,q+1],[p,q+1,p+1])}
  // keep the triangles facing out of the strap when it's flat
  const t0=tri[0],P=t0.map(k=>bendPt(...S[k],0,V_())),nrm=P[1].clone().sub(P[0]).cross(P[2].clone().sub(P[0]));if(nrm.dot(V_(...F.out))<0)for(const t of tri)t.reverse();
  for(const t of tri)I.push(...t);base+=na*nb}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(new Float32Array(S.length*3),3));g.setAttribute('uv',new T.Float32BufferAttribute(U.flat(),2));g.setIndex(I);
 const m=new T.Mesh(g,M[mat]);m.castShadow=m.receiveShadow=true;m.userData.S=S;m.frustumCulled=false;return m}
function shapeMesh(m,phi){const S=m.userData.S,p=m.geometry.attributes.position,v=V_();for(let i=0;i<S.length;i++){bendPt(S[i][0],S[i][1],S[i][2],phi,v);p.setXYZ(i,v.x,v.y,v.z)}
 p.needsUpdate=true;m.geometry.computeVertexNormals();m.geometry.computeBoundingSphere()}
function makeStrap(i){const{t,w,L}=ST,g=new T.Group(),sl=[];for(let s=-L/2;s<-.046;s+=.02)sl.push(s);for(let s=-.046;s<.0461;s+=.0023)sl.push(s);for(let s=.06;s<L/2;s+=.02)sl.push(s);sl.push(L/2);
 const ss=[...new Set(sl.map(v=>+v.toFixed(5)))].sort((a,b)=>a-b),zz=[-w/2,w/2],nn=[-t/2,t/2];
 const etch=gridMesh('stEtch',[-1,1].map(sn=>({a:ss,b:zz,f:(s,z)=>[s,sn*t/2,z],uv:(s,z)=>[s*1000,(z+w/2)/w],out:[0,-sn,0]})));
 const plain=gridMesh('stPlain',[...[-1,1].map(sz=>({a:ss,b:nn,f:(s,n)=>[s,n,sz*w/2],out:[0,0,sz]})),...[-1,1].map(se=>({a:nn,b:zz,f:(n,z)=>[se*L/2,n,z],out:[se,0,0]}))]);
 // the crack: a jagged dark slot across the outer face at the weld's centre line, opening along the strap (built once, reshaped by crack())
 const cr=gridMesh('stCrack',[{a:[...Array(13).keys()],b:[0,1],f:(i,j)=>[0,t/2+.00012,0],out:[0,-1,0]}]);cr.visible=false;cr.castShadow=false;
 const jag=[...Array(13)].map(()=>[r(-.25,.25),r(.75,1.25),r(.75,1.25)]);
 g.add(etch,plain,cr);const st={i,group:g,etch,plain,crack:cr,t:0,where:.5,mm:0,jag,inPress:false};shapeStrap(st);return st}
function shapeStrap(st){const phi=st.t*Math.PI/2;shapeMesh(st.etch,phi);shapeMesh(st.plain,phi);
 if(st.mm>0){const{t,w}=ST,len=Math.min(st.mm,6)/1000,half=w/2-.0003,zc=Math.max(-half+len/2,Math.min(half-len/2,-w/2+st.where*w)),op=Math.max(.0003,.2*len)*(.35+.65*st.t),S=st.crack.userData.S;
  for(let i=0;i<13;i++){const f=i/12,z=zc-len/2+f*len,h=op/2*Math.pow(Math.sin(Math.PI*f),.7),c=st.jag[i][0]*op*.6;S[i*2]=[c-h*st.jag[i][1],t/2+.00012,z];S[i*2+1]=[c+h*st.jag[i][2],t/2+.00012,z]}
  shapeMesh(st.crack,phi);st.crack.visible=true}else st.crack.visible=false}
function press(G){const g=new T.Group(),rig=new T.Group(),k=new Kit(),yr=.13,xr=.0436,rr=.012,RX=.1;// rig: the die's centre, in the press group
 g.position.set(PRESS.x,PRESS.y,PRESS.z);g.rotation.y=Math.PI/2;rig.position.x=RX;g.add(rig);G.add(g);
 k.box('bPress',-.2,.2,0,.025,-.12,.12);for(const s of[-1,1]){k.box('bPress',s*.032,s*.085,.025,yr,-.045,.045);k.cylZ('bSteel',rr,.08,s*xr,yr,0,16)}// base, die blocks, rollers
 for(const s of[-1,1])k.cylY('bSteel',.016,.53,s*.165,.025+.265,0,12);// columns
 k.box('bPress',-.2,.2,.53,.6,-.06,.06).cylY('bBlack',.045,.17,0,.445,0,20).cylY('bBlack',.052,.02,0,.52,0,20);// crosshead, cylinder
 k.add('bGauge',new T.CylinderGeometry(.03,.03,.012,20),V_(.06,.57,.065),[Math.PI/2,0,0]).add('bBlack',new T.TorusGeometry(.03,.004,6,20),V_(.06,.57,.072));// pressure gauge, no markings
 k.rod('bBlack',V_(.06,.57,.06),V_(.06,.57,.04),.004,6).box('bBlack',.059,.061,.57,.592,.0715,.0725);
 k.box('bBlack',.2,.32,.025,.09,-.05,.05).rod('bSteel',V_(.26,.09,0),V_(.36,.36,0),.007,6).add('bRed',new T.CylinderGeometry(.011,.011,.07,8),V_(.375,.39,0),[0,0,.35]);// hand pump and its lever
 k.add('bRubber',new T.TubeGeometry(new T.CatmullRomCurve3([V_(.24,.09,0),V_(.26,.25,.03),V_(.17,.5,.04),V_(.04,.52,.03)]),20,.006,5));
 k.build(rig);
 const ram=new T.Mesh(new T.CylinderGeometry(.018,.018,1,14),M.bSteel),plunger=new T.Group();ram.castShadow=true;rig.add(ram,plunger);
 {const pk=new Kit();pk.box('bSteel',-.02,.02,0,.045,-.035,.035).cylZ('bSteel',.02,.07,0,0,0,20);pk.box('bPress',-.03,.03,.045,.06,-.04,.04);pk.build(plunger)}
 const Cy=phi=>{const lo=yr-.04,lim=89.5*D2R;if(phi>=lim)return lo;return Math.max(lo,yr-(xr*Math.sin(phi)-(ST.Rn+ST.t/2+rr))/Math.cos(phi))};
 const setRam=phi=>{const c=Cy(phi);plunger.position.y=c;const top=.36,bot=c+.06;ram.scale.y=Math.max(.01,top-bot);ram.position.y=(top+bot)/2};setRam(0);
 const straps=[0,1,2,3].map(makeStrap),slot=i=>V_(-.4+i*.045,ST.Rn+ST.t/2+.001,-.02);
 const home=st=>{st.inPress=false;g.add(st.group);st.group.position.copy(slot(st.i));st.group.rotation.set(0,-Math.PI/2,0)};straps.forEach(home);
 let cur=null;
 B.press={group:g,straps,SIZE:Object.assign({},ST),
  strap:i=>straps[i],
  /* t 0..1: strap i goes into the die (the one there before goes back to the table, as bent as it was) and bends from flat to a U */
  bend(i,t){const st=straps[i];if(!st)return;if(cur&&cur!==st)home(cur);cur=st;if(!st.inPress){st.inPress=true;rig.add(st.group);st.group.rotation.set(0,0,0)}
   st.t=Math.max(0,Math.min(1,t));const phi=st.t*Math.PI/2;st.group.position.set(0,Cy(phi),0);setRam(phi);shapeStrap(st)},
  /* a crack (an open discontinuity) on the outside of the bend at the weld: where 0 at the root edge .. 1 at the cap edge, mm long (0 = none) */
  crack(i,where,mm){const st=straps[i];if(!st)return;st.where=Math.max(0,Math.min(1,where));st.mm=Math.max(0,mm||0);shapeStrap(st)},
  /* strap i out of the die and onto the table beside the press, upside down: the outside of its bend (where cracks show) on top */
  lay(i){const st=straps[i];if(!st)return;if(cur===st){cur=null;setRam(0)}st.inPress=false;g.add(st.group);const phi=st.t*Math.PI/2,{Rn,t,L}=ST;
   st.group.rotation.set(0,-Math.PI/2,Math.PI);st.group.position.set(-.13-i*.03,-(Rn-t/2)*Math.cos(phi)+(L/2-Rn*phi)*Math.sin(phi)+.0005,0)},
  reset(){for(const st of straps){st.t=0;st.mm=0;home(st);shapeStrap(st)}cur=null;setRam(0)},
  die:()=>rig.localToWorld(V_(0,yr,0))}}
// ---------- the examiner's clipboard and flashlight (crew.js builds him); they follow his hands every frame (exFrame)
const EX={pose:'hold',target:null,on:false,board:null,lamp:null,lens:null,auto:true};
function exProps(G){const b=new T.Group(),k=new Kit();k.box('bBoard',-.115,.115,-.16,.16,-.002,.002).box('bSteel',-.05,.05,.13,.16,.002,.012).add('bPaper',new T.PlaneGeometry(.21,.28),V_(0,-.012,.0025));k.build(b);
 const f=new T.Group(),fk=new Kit();fk.cylZ('bBlack',.0125,.12,0,0,-.06,14).cylZ('bBlack',.016,.032,0,0,.016,14).cylZ('bSteel',.0165,.004,0,0,.033,14);fk.build(f);
 const lens=new T.Mesh(new T.CircleGeometry(.013,14),M.bLens.clone());lens.position.z=.0372;f.add(lens);
 G.add(b,f);EX.board=b;EX.lamp=f;EX.lens=lens}
function exFrame(){const P=window.CREW_S&&CREW_S.byId&&CREW_S.byId.examiner;if(!P||!EX.board)return;const q=P.root.quaternion,o=P.root.position,dir=(x,y,z)=>V_(x,y,z).applyQuaternion(q),at=(x,y,z)=>dir(x,y,z).add(o);
 const B_=P.bones,palm=sd=>B_['hand_'+sd].getWorldPosition(V_()).lerp(B_['middle_01_'+sd].getWorldPosition(V_()),.55);
 const tg=EX.target||J;
 // the clipboard in his left hand, its face tilted up toward him; up to his chest to read it
 if(!EX.auto){EX.board.position.copy(palm('l'));EX.lamp.position.copy(palm('r'));EX.lens.material.color.setScalar(EX.on?6:.12);return}/* the game is posing him: the props just stay in his hands */
 P.drv.autoMaxF=.08;/* he stands up straight: no leaning in after what his hands hold */
 const rd=EX.pose==='read',bh=rd?at(.06,1.22,.3):at(.13,1.08,.28),up=dir(0,rd?.85:.55,rd?.52:.83).normalize(),nm=dir(0,rd?.52:.83,rd?-.85:-.55).normalize(),rt=up.clone().cross(nm).normalize();
 P.reach('l',bh,{dir:up,tight:true});
 EX.board.position.copy(palm('l')).addScaledVector(rt,.1).addScaledVector(up,-.02);EX.board.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(rt,up,nm));/* paper side toward his face, his hand on its left edge */
 // the flashlight in his right hand: hanging by his side, or raised and shone at the work
 let fa;if(EX.pose==='shine'){const sh=at(-.19,1.42,.02);fa=tg.clone().sub(sh).normalize();P.reach('r',sh.addScaledVector(fa,.46),{dir:fa,tight:true})}
 else{P.reach('r',null);fa=palm('r').sub(B_.lowerarm_r.getWorldPosition(V_())).normalize()}/* his arm hangs, the light pointing down along it */EX.lamp.position.copy(palm('r')).addScaledVector(fa,.06);/* gripped round its body */EX.lamp.quaternion.setFromUnitVectors(V_(0,0,1),fa);
 EX.lens.material.color.setScalar(EX.on?6:.12);
 if(rd)P.lookAt(EX.board.position);else P.lookAt(tg)}
// ---------- the part
PARTS.booth=function(){V_=(x,y,z)=>new T.Vector3(x,y,z);
 J=V_(0,1.05,0);JQ=new T.Quaternion().setFromAxisAngle(V_(1,0,0),Math.PI/4);/* the pipe's axis (local z) runs down toward +z at 45 deg; local x is world x: 3 and 9 o'clock level */
 mats();
 scene.background=new T.Color(0x5f6267);scene.fog=new T.FogExp2(0x8a8d90,.012);
 {// reflections: a shop interior made in the page (grey walls, warm concrete, bright lamp panels up high)
  const sk=new T.Scene(),bx=new T.Mesh(new T.BoxGeometry(20,8,20),new T.MeshBasicMaterial({color:0x40444a,side:T.BackSide}));bx.position.y=3;sk.add(bx);
  const fl=new T.Mesh(new T.PlaneGeometry(20,20),new T.MeshBasicMaterial({color:0x3a3631}));fl.rotation.x=-Math.PI/2;fl.position.y=-.9;sk.add(fl);
  for(const[x,z]of[[3,-3],[-3,3],[3,3],[-3,-3],[0,0]]){const p=new T.Mesh(new T.PlaneGeometry(1.4,.4),new T.MeshBasicMaterial({color:new T.Color(5,5,5)}));p.rotation.x=Math.PI/2;p.position.set(x,6.8,z);sk.add(p)}
  const pm=new T.PMREMGenerator(R);scene.environment=pm.fromScene(sk,.04).texture;pm.dispose()}
 const G=new T.Group();scene.add(G);B.group=G;
 G.add(shop());
 const k=new Kit();curtains(k,-BZ,BZ,DOOR);curtains(k,BZ+.1,BZ+2.6,null);curtains(k,-BZ-2.6,-BZ-.1,null);
 backWall(k);bench(k);machine(k);extractor(k);const SP=stand(k);pressTable(k);const lamp=fixture(k);k.build(G);
 G.add(lamp);
 oven(G);leads(G,SP);G.add(coupon());loose(G);tools(G);bucket(G);press(G);exProps(G);
 // stand-ins for what scene.js's step() drives on the pipeline: the hoarding's light is the fluorescent here (left alone: 'flood'), and
 // the arc, tower beacon and rig strobe sprites are kept out of the scene
 HOARD_L=lamp;lamp.userData.flood=true;TARPS=[];VAPOUR=[];
 const spr=()=>{const s=new T.Sprite(new T.SpriteMaterial({color:0}));s.position.copy(J);return s};ARC_SPR=[spr(),spr()];
 BEACON={material:{color:new T.Color()}};STROBE_S={material:{color:new T.Color()}};STROBE_L={intensity:0};
 B.JOINT={pos:J.clone(),quat:JQ.clone()};B.light=lamp;
 B.spots={door:V_(1.6,0,(DOOR[0]+DOOR[1])/2),examiner:V_(1.85,0,.4),press:V_(PRESS.x+.55,0,PRESS.z),bench:V_(-.2,0,-.35)};
 B.examiner={get P(){return window.CREW_S&&CREW_S.byId&&CREW_S.byId.examiner},
  place(x,z,ry){const P=this.P;if(P)P.place(x,z,ry)},
  /* 'hold' (clipboard in front, flashlight by his side), 'read' (clipboard up, looking at it), 'shine' (flashlight raised at target) */
  pose(name,target){EX.pose=name||'hold';if(target)EX.target=target.clone();if(name==='shine')EX.on=true},
  lookAt(v){EX.target=v?v.clone():null},light(on){EX.on=!!on},board:()=>EX.board,flashlight:()=>EX.lamp,
  /* off: the booth stops posing him (his hands, head and lean) so the game can, with P.go, P.reach, P.lookAt; on again: back to pose() */
  auto(on){EX.auto=!!on;if(!on){const P=this.P;if(P){P.reach('l',null);P.reach('r',null)}}}};
 window.BOOTH=B};
// the shop's overhead lights, once the scene's sun and sky light exist (before the shaders are built): the sun is re-aimed from high
// overhead, softer, with a tight shadow over the booths; the sky light goes neutral grey
function shopLights(){const s=window.SUN;if(s){s.intensity=+(new URLSearchParams(location.search).get('shop')||3.2);s.color.set(0xfff6ec);const tg=new T.Vector3(.4,0,0);s.target.position.copy(tg);s.position.copy(tg).addScaledVector(new T.Vector3(.35,1,.22).normalize(),14);
  if(R.shadowMap.enabled){s.castShadow=true;const h=s.shadow;h.mapSize.setScalar(LOW?1024:2048);Object.assign(h.camera,{left:-4.2,right:4.2,top:4.2,bottom:-4.2,near:4,far:26});h.camera.updateProjectionMatrix();h.bias=-.0003;h.normalBias=.015}}
 scene.traverse(o=>{if(o.isHemisphereLight){o.color.set(0xe3e6e9);o.groundColor.set(0x8b867f);o.intensity=1.1}})}
const st0=PLAY.start;PLAY.start=function(){try{shopLights()}catch(e){console.error('booth lights',e)}st0()};
STEPS.push(()=>{try{exFrame()}catch(e){}});
})();
