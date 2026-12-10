'use strict';
// parts/truck.js: Griff's rig rebuilt with sculpted panels. Red 2016-style one-ton crew-cab dually, no badges.
// Same local frame and placement as the old rig(): x forward (nose at +x), y up, z across (+z = passenger side).
// Rear axle x=1.42, front axle x=5.77. Body panels are lofted cross-sections and swept arcs with smooth normals;
// wheels are lathed. Paint, plastic and rubber get a shader for road grime, salt crust and snow on top faces.
PARTS.rig=function(){
 const g=new T.Group(),k=new Kit(),TX='parts/tex/';
 const FA=5.77,RA=1.42,WR=.405;// axles, tyre radius
 const sm=(a,b,x)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t)};
 // ---------- textures and materials
 const tx=(n,rep,srgb)=>{const t=TL.load(TX+n);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rep,rep);t.anisotropy=4;if(srgb)t.encoding=T.sRGBEncoding;return t};
 // world-space grime: mud and salt crust up the lower panels (higher behind the wheels and at the back), snow on up-facing faces
 const NOISE='float tkH(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}\nfloat tkN(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(tkH(i),tkH(i+vec3(1,0,0)),f.x),mix(tkH(i+vec3(0,1,0)),tkH(i+vec3(1,1,0)),f.x),f.y),mix(mix(tkH(i+vec3(0,0,1)),tkH(i+vec3(1,0,1)),f.x),mix(tkH(i+vec3(0,1,1)),tkH(i+vec3(1,1,1)),f.x),f.y),f.z);}\n';
 function fx(m,o){o=Object.assign({dirt:1,top:1.0,snow:1,salt:1,mud:[.11,.095,.08]},o);
  m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 tkW,tkL,tkWN;')
    .replace('#include <begin_vertex>','#include <begin_vertex>\ntkL=transformed;tkW=(modelMatrix*vec4(transformed,1.)).xyz;tkWN=normalize(mat3(modelMatrix)*objectNormal);');
   sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 tkW,tkL,tkWN;\n'+NOISE)
    .replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
 float n1=tkN(tkW*vec3(1.5,3.,1.5)),st=tkN(tkW*vec3(30.,3.,30.)),n2=tkN(tkW*vec3(7.,10.,7.)),fine=tkN(tkW*95.);
 float spray=.3*exp(-pow((tkL.x-${(RA-.75).toFixed(2)})/.45,2.))+.2*exp(-pow((tkL.x-${(FA-.7).toFixed(2)})/.4,2.))+.12*smoothstep(.35,-.05,tkL.x);
 float dirt=smoothstep(${o.top.toFixed(2)}+spray,${(o.top-.75).toFixed(2)}+spray*.6,tkW.y+(n1-.5)*.2+(st-.5)*.22)*${o.dirt.toFixed(2)};
 vec3 mud=vec3(${o.mud.join(',')})*(.75+.4*n2);
 float salt=(smoothstep(.25,1.,dirt)*.55+.45*smoothstep(.5,.85,st*.75+fine*.35)*dirt)*${o.salt.toFixed(2)};
 diffuseColor.rgb=mix(diffuseColor.rgb,mud,dirt*.85);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.42,.415,.4)*(.85+.25*fine),clamp(salt,0.,1.)*.62);
 roughnessFactor=mix(roughnessFactor,.9,max(dirt,salt));
 float snw=smoothstep(.72,.9,tkWN.y+(n2-.5)*.35+(n1-.5)*.2)*smoothstep(.95,1.25,tkW.y)*(1.-.75*smoothstep(4.45,4.75,tkL.x)*(1.-smoothstep(.45,.75,abs(tkL.z)))*smoothstep(4.6,5.2,tkL.x))*${o.snow.toFixed(2)};
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.8,.84,.9)*(.9+.1*fine),snw);roughnessFactor=mix(roughnessFactor,.8,snw);`)
    .replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\n#ifdef USE_CLEARCOAT\nmaterial.clearcoat*=1.-max(dirt,snw);\n#endif\n').replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nmetalnessFactor*=1.-max(dirt,snw);')};
  m.customProgramCacheKey=()=>'tk'+JSON.stringify(o);return m}
 M.tk_paint=fx(new T.MeshPhysicalMaterial({map:tx('truck_paint_diff.jpg',1,true),roughnessMap:tx('truck_paint_rough.jpg',1),normalMap:tx('truck_paint_nor.jpg',1),normalScale:new T.Vector2(.3,.3),roughness:1,metalness:.25,clearcoat:.75,clearcoatRoughness:.18}));
 M.tk_trim=fx(new T.MeshStandardMaterial({color:0x121314,roughness:.55,metalness:.1,normalMap:tx('truck_plastic_nor.jpg',2),normalScale:new T.Vector2(.5,.5)}),{mud:[.16,.14,.12]});
 M.tk_steel=fx(new T.MeshStandardMaterial({color:0x1a1b1d,roughness:.45,metalness:.6,normalMap:tx('truck_plastic_nor.jpg',2)}),{mud:[.16,.14,.12],top:.95});// ranch bumper, frame, rack
 M.tk_chrome=fx(new T.MeshStandardMaterial({color:0xb4b8bd,roughness:.2,metalness:1,roughnessMap:tx('truck_metal_rough.jpg',2)}),{top:.8,snow:.5,mud:[.2,.18,.16]});
 M.tk_rim=fx(new T.MeshStandardMaterial({side:T.DoubleSide,color:0xc8ccd0,roughness:.22,metalness:1,normalMap:tx('truck_metal_nor.jpg',1),normalScale:new T.Vector2(.4,.4)}),{top:.75,dirt:.7,mud:[.18,.16,.14]});
 M.tk_tire=fx(new T.MeshStandardMaterial({color:0x161616,roughness:.88,normalMap:tx('truck_rubber_nor.jpg',3),normalScale:new T.Vector2(.8,.8)}),{top:.85,mud:[.13,.115,.1],salt:.55,snow:0});
 M.tk_dark=new T.MeshStandardMaterial({color:0x0b0b0c,roughness:.9,side:T.DoubleSide});// wheel wells, under the truck
 M.tk_frit=new T.MeshStandardMaterial({color:0x08090a,roughness:.6,side:T.DoubleSide});
 M.tk_glass=new T.MeshPhysicalMaterial({color:0x020304,roughness:.05,metalness:.2,clearcoat:1,clearcoatRoughness:.05,side:T.DoubleSide});
 M.tk_glow_head=new T.MeshBasicMaterial({color:new T.Color(7,7,7.5)});M.tk_glow_drl=new T.MeshBasicMaterial({color:new T.Color(4,4.2,4.6)});
 M.tk_glow_amber=new T.MeshBasicMaterial({color:new T.Color(3,1.25,.08)});M.tk_glow_tail=new T.MeshBasicMaterial({color:new T.Color(2.6,.07,.04)});
 M.tk_lens=new T.MeshPhysicalMaterial({color:0x6a7078,roughness:.05,metalness:.9,clearcoat:1});// chrome reflector behind clear lens
 M.tk_snow=new T.MeshStandardMaterial({color:0xdde3ec,roughness:.92,map:tex('snow_soft',[1,1],true)});
 M.tk_grille=new T.MeshStandardMaterial({color:0xffffff,roughness:.35,metalness:.8,map:canvasTex(256,128,(d,w,h)=>{d.fillStyle='#0a0a0b';d.fillRect(0,0,w,h);
  for(let y=0,r=0;y<h+8;y+=9,r++)for(let x=(r%2)*8;x<w+8;x+=16){d.fillStyle='#3a3c40';d.beginPath();for(let i=0;i<6;i++){const a=i/6*Math.PI*2;d.lineTo(x+Math.cos(a)*7.5,y+Math.sin(a)*5.6)}d.closePath();d.fill();d.fillStyle='#050505';d.beginPath();for(let i=0;i<6;i++){const a=i/6*Math.PI*2;d.lineTo(x+Math.cos(a)*5.2,y+Math.sin(a)*3.8)}d.closePath();d.fill()}})});
 M.tk_grille.map.wrapS=M.tk_grille.map.wrapT=T.RepeatWrapping;
 // ---------- geometry helpers
 // per-triangle box projection UVs (metres), so the paint chips and normal maps sit right on any shape
 function bu(geo,s=1){geo=geo.index?geo.toNonIndexed():geo;const P=geo.attributes.position,n=P.count,uv=new Float32Array(n*2),a=V(0,0,0),b=V(0,0,0),c=V(0,0,0);
  for(let i=0;i<n;i+=3){a.fromBufferAttribute(P,i);b.fromBufferAttribute(P,i+1);c.fromBufferAttribute(P,i+2);const fn=b.clone().sub(a).cross(c.clone().sub(a));const ax=Math.abs(fn.x),ay=Math.abs(fn.y),az=Math.abs(fn.z);
   for(let j=0;j<3;j++){const x=P.getX(i+j),y=P.getY(i+j),z=P.getZ(i+j);let u,v;if(ax>=ay&&ax>=az){u=z;v=y}else if(ay>=az){u=x;v=z}else{u=x;v=y}uv[(i+j)*2]=u*s;uv[(i+j)*2+1]=v*s}}
  geo.setAttribute('uv',new T.BufferAttribute(uv,2));return geo}
 // loft: rings of equal length -> smooth indexed surface; caps fan to each end ring's centre; flips itself so normals face away from 'mid'
 function loft(rings,caps=[true,true],mid){const pos=[],idx=[],n=rings[0].length;for(const r of rings)for(const p of r)pos.push(p.x,p.y,p.z);
  for(let i=0;i<rings.length-1;i++)for(let j=0;j<n-1;j++){const a=i*n+j,b=a+1,c=a+n,d=c+1;idx.push(a,c,b,b,c,d)}
  const cap=(r,flip)=>{const c=V(0,0,0);r.forEach(p=>c.add(p));c.multiplyScalar(1/r.length);const ci=pos.length/3,b0=ci+1;pos.push(c.x,c.y,c.z);for(const p of r)pos.push(p.x,p.y,p.z);for(let j=0;j<n-1;j++)flip?idx.push(ci,b0+j+1,b0+j):idx.push(ci,b0+j,b0+j+1)};
  if(caps[0])cap(rings[0],false);if(caps[1])cap(rings[rings.length-1],true);
  const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setIndex(idx);geo.computeVertexNormals();
  if(mid){const P=geo.attributes.position,N=geo.attributes.normal;let s=0;for(let i=0;i<P.count;i++)s+=(P.getX(i)-mid.x)*N.getX(i)+(P.getY(i)-mid.y)*N.getY(i)+(P.getZ(i)-mid.z)*N.getZ(i);
   if(s<0){for(let i=0;i<idx.length;i+=3){const t=idx[i];idx[i]=idx[i+1];idx[i+1]=t}geo.setIndex(idx);geo.computeVertexNormals()}}
  return geo}
 // smooth an extrusion: weld vertices and recompute normals (bevels become round instead of faceted)
 function smooth(geo){geo.deleteAttribute('normal');geo.deleteAttribute('uv');geo=T.BufferGeometryUtils.mergeVertices(geo,1e-4);geo.computeVertexNormals();return geo}
 function ext(pts,depth,bev=.02,seg=2,steps=1,curve=4){const s=pts instanceof T.Shape?pts:new T.Shape(pts.map(p=>new T.Vector2(p[0],p[1])));
  const geo=new T.ExtrudeGeometry(s,{depth,steps,bevelEnabled:bev>0,bevelThickness:bev,bevelSize:bev,bevelSegments:seg,curveSegments:curve});geo.translate(0,0,-depth/2);return smooth(geo)}
 // a rounded-rectangle shape (centre cx,cy, size w,h, corner radius r)
 function rrect(cx,cy,w,h,r){const s=new T.Shape(),x0=cx-w/2,x1=cx+w/2,y0=cy-h/2,y1=cy+h/2;s.moveTo(x0+r,y0);s.lineTo(x1-r,y0);s.quadraticCurveTo(x1,y0,x1,y0+r);s.lineTo(x1,y1-r);s.quadraticCurveTo(x1,y1,x1-r,y1);s.lineTo(x0+r,y1);s.quadraticCurveTo(x0,y1,x0,y1-r);s.lineTo(x0,y0+r);s.quadraticCurveTo(x0,y0,x0+r,y0);return s}
 // sweep a profile [(r,z)] round an arc about (cx,cy) in the x-y plane; z mirrored by sd
 function sweep(cx,cy,a0,a1,na,prof,sd,caps=[true,true]){const rings=[];for(let i=0;i<=na;i++){const a=lerp(a0,a1,i/na),c=Math.cos(a),s=Math.sin(a);rings.push(prof.map(([r,z])=>V(cx+c*r,cy+s*r,sd*z)))}
  return loft(rings,caps,V(cx,cy,0))}
 const add=(mat,geo,pos,rot,scl)=>k.add(mat,bu(geo,.85),pos,rot,scl);
 // ---------- cab and front end: one lofted skin from the back of the cab to the nose
 const archY=(x,ax,R,cy,base)=>{const d=x-ax;return Math.abs(d)<R?Math.max(base,cy+Math.sqrt(R*R-d*d)):base};
 const yb=x=>{let b=lerp(.5,.56,sm(4.9,5.15,x));b=lerp(b,.64,sm(6.45,6.7,x));return archY(x,FA,.535,.43,b)};
 const yt=x=>x<4.45?1.405:x<6.56?lerp(1.392,1.325,sm(4.45,6.56,x)):1.325-Math.pow((x-6.56)/.17,2)*.075;// beltline, then the hood edge
 const ww=x=>{let w=x<6.4?(x<4.5?1.0:lerp(1.0,.985,sm(4.5,5.0,x))):.985-Math.pow((x-6.4)/.32,2)*.07;if(x<2.82)w-=Math.pow((2.82-x)/.09,2)*.035;return w};
 const dome=x=>sm(4.6,5.0,x)*(1-sm(6.35,6.68,x));
 function bodyRing(x){const w=ww(x),b=yb(x),t=yt(x),rt=.07,rb=.06,pts=[];
  const side=(sd)=>{const s=[];for(let i=0;i<=7;i++){const y=lerp(b,t-rt,i/7);s.push(V(x,y,sd*(w-.035*Math.pow(1-sm(b,b+.22,y),2)+.006*Math.exp(-Math.pow((y-1.12)/.05,2)))))}return s};
  const L=side(-1),Rr=side(1).reverse();pts.push(...L);
  for(let i=1;i<=4;i++){const a=i/5*Math.PI/2;pts.push(V(x,t-rt+Math.sin(a)*rt,-(w-rt+Math.cos(a)*rt)))}
  for(let i=0;i<=14;i++){const z=lerp(-(w-rt),w-rt,i/14),u=Math.abs(z)/w,d=dome(x);pts.push(V(x,t+.022*(1-u*u)*(x>4.5?1:0)+.06*d*(1-sm(.34,.46,Math.abs(z)))-.006*d*sm(.5,.56,Math.abs(z))*(1-sm(.62,.7,Math.abs(z))),z))}
  for(let i=4;i>=1;i--){const a=i/5*Math.PI/2;pts.push(V(x,t-rt+Math.sin(a)*rt,(w-rt+Math.cos(a)*rt)))}
  pts.push(...Rr);return pts}
 {const xs=[];for(let x=2.72;x<6.74;){xs.push(x);x+=Math.abs(x-FA)<.62?.035:x>6.4||x<2.86?.03:.09}xs.push(6.74);
  add('tk_paint',loft(xs.map(bodyRing),[true,true],V(4.7,1,0)))}
 // greenhouse: side profile extruded across, rounded by the bevel, tumblehome and roof crown bent in afterwards
 const TH=y=>1-.075*clamp((y-1.4)/.6,0,1);
 const warp=(geo)=>{const P=geo.attributes.position;for(let i=0;i<P.count;i++){const y=P.getY(i),z=P.getZ(i);P.setZ(i,z*TH(y));if(y>1.9)P.setY(i,y+.028*(1-Math.pow(z/1.0,2))*sm(1.9,1.97,y))}geo.computeVertexNormals();return geo};
 const GS=new T.Shape();GS.moveTo(2.80,1.36);GS.lineTo(2.80,1.86);GS.quadraticCurveTo(2.80,1.945,2.9,1.945);GS.lineTo(3.56,1.945);GS.quadraticCurveTo(3.66,1.945,3.71,1.905);GS.lineTo(4.47,1.36);GS.lineTo(2.80,1.36);
 const GD=1.86;add('tk_paint',warp(ext(GS,GD,.06,4,5,10)));
 // windshield line (outer surface): from roof corner to cowl, offset outward by the bevel
 const wsA=V(3.71,1.905,0),wsB=V(4.47,1.36,0),wsN=V(wsA.y-wsB.y,wsB.x-wsA.x,0).normalize();
 function glassOn(sh,place,frame=.018){// a flat shape placed in 3D by place(u,v)->V, with a black frit border behind it
  for(const [mat,off,grow] of [['tk_frit',0,frame],['tk_glass',.0025,0]]){const geo=new T.ShapeGeometry(sh(grow),6),P=geo.attributes.position;
   for(let i=0;i<P.count;i++){const p=place(P.getX(i),P.getY(i),off);P.setXYZ(i,p.x,p.y,p.z)}geo.computeVertexNormals();add(mat,warp(geo))}}
 {const wsL=wsA.distanceTo(wsB),dir=wsB.clone().sub(wsA).normalize(),halfZ=GD/2+.02;// windshield
  glassOn(gr=>rrect(wsL/2,0,wsL-.05+gr*2,halfZ*2-.08+gr*2,.06),(u,v,o)=>wsA.clone().addScaledVector(dir,u).addScaledVector(wsN,.062+o).setZ(v));
  for(const sd of[-1,1]){const z=sd*(GD/2+.062);// side glass: front door, rear door; rear window
   const fw=gr=>{const s=new T.Shape();s.moveTo(3.27-gr,1.44-gr);s.lineTo(4.36+gr,1.44-gr);s.lineTo(3.70+gr*.6,1.9+gr);s.quadraticCurveTo(3.66,1.915+gr,3.6,1.915+gr);s.lineTo(3.27-gr,1.915+gr);s.lineTo(3.27-gr,1.44-gr);return s};
   const rw=gr=>{const s=new T.Shape();s.moveTo(2.9-gr,1.44-gr);s.lineTo(3.17+gr,1.44-gr);s.lineTo(3.17+gr,1.915+gr);s.lineTo(2.97,1.915+gr);s.quadraticCurveTo(2.9-gr,1.915+gr,2.9-gr,1.84);s.lineTo(2.9-gr,1.44-gr);return s};
   glassOn(fw,(u,v,o)=>V(u,v,z+sd*o));glassOn(rw,(u,v,o)=>V(u,v,z+sd*o))}
  glassOn(gr=>rrect(0,1.66,1.5+gr*2,.4+gr*2,.07),(u,v,o)=>V(2.80-.062-o,v,u))}
 // B-pillar black applique, door seams, handles, beltline trim
 for(const sd of[-1,1]){const z=sd*(1.0+.004);
  add('tk_trim',new T.BoxGeometry(.09,.47,.006),V(3.22,1.68,sd*(GD/2+.062)*TH(1.68)+sd*.003));
  for(const [x0,y0,x1,y1] of[[4.47,.56,4.47,1.40],[3.225,.52,3.225,1.40],[2.84,.52,2.84,1.40],[2.84,.52,4.47,.52]]){const L=Math.hypot(x1-x0,y1-y0);add('tk_dark',new T.BoxGeometry(Math.max(.006,x1-x0),Math.max(.006,y1-y0),.004),V((x0+x1)/2,(y0+y1)/2,z+sd*(x0===x1?.004:-.03)))}
  for(const x of[4.02,3.10]){add('tk_trim',ext(rrect(0,0,.2,.045,.02),.03,.008,2),V(x,1.31,sd*1.012));add('tk_dark',new T.BoxGeometry(.16,.03,.004),V(x,1.31,sd*1.0))}
  add('tk_trim',new T.BoxGeometry(1.66,.022,.03),V(3.63,1.43,sd*.993));
  // hood-to-fender shut line and the cowl
  {const pts=[];for(let x=4.6;x<=6.55;x+=.1)pts.push(V(x,yt(x)+.022*(1-Math.pow(.86/ww(x),2))+.002,sd*.86));add('tk_dark',new T.TubeGeometry(new T.CatmullRomCurve3(pts),20,.004,4))}}
 add('tk_trim',new T.BoxGeometry(.06,.035,1.7),V(4.53,1.405,0));
 // ---------- front: squared grille with heavy chrome surround (no badge), headlamps, ranch bumper with a guard
 const FX=6.74;
 {const fr=rrect(0,0,1.32,.58,.06);fr.holes.push(rrect(0,0,1.2,.47,.035));add('tk_chrome',ext(fr,.05,.025,3),V(FX+.015,.985,0),[0,Math.PI/2,0]);
  add('tk_grille',new T.PlaneGeometry(1.24,.5),V(FX+.0,.985,0),[0,Math.PI/2,0]);
  for(const y of[.87,1.10])add('tk_chrome',ext(rrect(0,0,1.22,.045,.02),.035,.012,2),V(FX+.045,y,0),[0,Math.PI/2,0]);
  add('tk_paint',ext(rrect(0,0,1.9,.06,.03),.06,.02,2),V(FX-.02,1.285,0),[0,Math.PI/2,0]);// header panel over the grille
  for(const sd of[-1,1]){// headlamp: black housing, chrome reflector, two lit projectors, an LED strip, amber corner marker
   const hz=sd*.765;add('tk_trim',ext(rrect(0,0,.3,.25,.04),.06,.015,2),V(FX-.01,1.13,hz),[0,Math.PI/2,0]);
   add('tk_lens',new T.PlaneGeometry(.28,.22),V(FX+.037,1.13,hz),[0,Math.PI/2,0]);
   for(const dz of[-.065,.065])add('tk_glow_head',new T.CircleGeometry(.046,16),V(FX+.04,1.16,hz+dz),[0,Math.PI/2,0]);
   add('tk_glow_drl',new T.PlaneGeometry(.24,.018),V(FX+.04,1.06,hz),[0,Math.PI/2,0]);
   add('tk_glow_amber',new T.PlaneGeometry(.05,.14),V(FX-.08,1.13,sd*.94),[0,sd>0?0:Math.PI,0]);
   // fender arch lip in body colour
   add('tk_paint',sweep(FA,.43,.12,Math.PI-.12,22,[[.535,.93],[.535,1.0],[.55,1.012],[.585,1.012],[.62,ww(FA)-.004]],sd))}
  // ranch bumper: heavy black steel face, wings angled back, guard hoop in front of the grille, two LED pods, tow hooks
  const bumpSh=[[0,0],[.22,0],[.26,.06],[.26,.30],[.2,.34],[0,.34]];
  add('tk_steel',ext(bumpSh,1.5,.02,2),V(FX-.04,.42,0));
  for(const sd of[-1,1]){add('tk_steel',ext([[0,.07],[.15,.07],[.18,.11],[.18,.27],[.13,.3],[0,.3]],.24,.02,2),V(FX-.1,.42,sd*.85),[0,-sd*.6,0]);
   add('tk_glow_head',new T.CircleGeometry(.04,14),V(FX+.245,.58,sd*.5),[0,Math.PI/2,0]);add('tk_chrome',new T.TorusGeometry(.045,.008,6,16),V(FX+.245,.58,sd*.5),[0,Math.PI/2,0]);
   add('tk_steel',new T.TorusGeometry(.04,.014,6,10,Math.PI),V(FX+.23,.42,sd*.3),[0,Math.PI/2,Math.PI])}
  const hoop=new T.CatmullRomCurve3([V(FX+.12,.76,-.6),V(FX+.14,1.12,-.6),V(FX+.15,1.2,-.5),V(FX+.16,1.22,0),V(FX+.15,1.2,.5),V(FX+.14,1.12,.6),V(FX+.12,.76,.6)]);
  add('tk_steel',new T.TubeGeometry(hoop,28,.028,8));for(const y of[.9,1.04])add('tk_steel',new T.CylinderGeometry(.018,.018,1.2,8),V(FX+.135,y,0),[Math.PI/2,0,0]);
  // block heater cord hanging out of the grille
  add('tk_trim',new T.TubeGeometry(new T.CatmullRomCurve3([V(FX+.02,.82,.25),V(FX+.12,.78,.28),V(FX+.2,.62,.3),V(FX+.18,.44,.33),V(FX+.12,.38,.34)]),12,.008,5));
  add('tk_dark',new T.BoxGeometry(.04,.06,.04),V(FX+.12,.36,.34))}
 // ---------- pickup box with dually fenders, tailgate, tail lamps, step bumper
 {const BX0=.04,BX1=2.66,BW=.985;
  for(const sd of[-1,1]){const ra=arc(RA,.43,.56,Math.PI,0,14);
   add('tk_paint',ext([[BX0,.62],...ra.map(p=>[p[0],Math.max(p[1],.62)]).filter(p=>p[0]>BX0&&p[0]<BX1),[BX1,.62],[BX1,1.36],[BX0+.01,1.36]],.03,.03,3),V(0,0,sd*(BW-.03)));
   add('tk_trim',new T.CylinderGeometry(.034,.034,BX1-BX0+.02,10),V((BX0+BX1)/2,1.4,sd*(BW-.025)),[0,0,Math.PI/2],V(1,1,1.4));// plastic rail cap
   // the dually fender: a swept bulge round the rear duals, out past the box side
   add('tk_paint',sweep(RA,.43,.06,Math.PI-.06,30,[[.555,BW-.06],[.555,1.14],[.56,1.19],[.585,1.222],[.63,1.236],[.69,1.228],[.75,1.2],[.8,1.14],[.83,1.06],[.845,BW-.005],[.85,BW-.04]],sd));
   add('tk_dark',new T.CylinderGeometry(.56,.56,.52,20,1,true,0,Math.PI).rotateX(Math.PI/2).rotateZ(Math.PI/2),V(RA,.43,sd*.86));
   add('tk_dark',new T.CylinderGeometry(.53,.53,.36,18,1,true,0,Math.PI).rotateX(Math.PI/2).rotateZ(Math.PI/2),V(FA,.43,sd*.8));
   // tail lamp: tall lens set into the box corner, lit
   const tl=new T.Shape();tl.moveTo(0,0);tl.lineTo(.08,0);tl.lineTo(.08,.38);tl.quadraticCurveTo(.08,.42,.04,.42);tl.lineTo(0,.42);
   add('tk_trim',ext(tl,.06,.008,2),V(BX0-.03,.96,sd*(BW-.05)));
   add('tk_glow_tail',new T.PlaneGeometry(.05,.36),V(BX0-.042,1.17,sd*(BW-.05)),[0,-Math.PI/2,0]);
   add('tk_glow_amber',new T.PlaneGeometry(.05,.06),V(BX0-.042,.99,sd*(BW-.05)),[0,-Math.PI/2,0]);
   // mud flaps behind both axles
   add('tk_trim',new T.BoxGeometry(.012,.4,.36),V(RA-.62,.36,sd*1.0));add('tk_trim',new T.BoxGeometry(.012,.3,.2),V(FA-.6,.4,sd*.88))}
  add('tk_paint',ext(rrect(0,1.01,2*BW-.24,.7,.05),.06,.02,3),V(BX0,0,0),[0,Math.PI/2,0]);// tailgate
  add('tk_trim',ext(rrect(0,0,.24,.07,.03),.02,.006,2),V(BX0-.06,1.27,0),[0,Math.PI/2,0]);
  add('tk_trim',ext(rrect(0,0,2*BW-.22,.04,.018),.08,.01,2),V(BX0,1.375,0),[0,Math.PI/2,0]);// tailgate top cap
  add('tk_dark',new T.BoxGeometry(.004,.006,2*BW-.3),V(BX0-.052,1.12,0));add('tk_dark',new T.BoxGeometry(.004,.006,2*BW-.3),V(BX0-.052,.8,0));
  add('tk_paint',new T.BoxGeometry(.05,.74,2*BW-.08),V(BX1-.02,1.0,0));// front wall
  add('tk_dark',new T.BoxGeometry(BX1-BX0-.06,.03,2*BW-.08),V((BX0+BX1)/2,.96,0));// bed floor
  // step bumper: chrome with black step pads, plate, hitch receiver
  add('tk_chrome',ext([[0,.02],[.14,0],[.18,.05],[.18,.17],[.14,.2],[0,.2]],1.96,.03,3),V(-.19,.42,0));
  for(const sd of[-1,1])add('tk_trim',new T.BoxGeometry(.16,.012,.5),V(-.1,.645,sd*.6));
  add('tk_steel',new T.BoxGeometry(.3,.07,.07),V(-.25,.44,0));add('tk_steel',new T.TorusGeometry(.03,.01,6,12),V(-.42,.44,0));
  const plate=new T.MeshStandardMaterial({roughness:.5,map:canvasTex(256,128,(d,w,h)=>{d.fillStyle='#e8e6dc';d.fillRect(0,0,w,h);d.fillStyle='#b01818';d.font='bold 74px Arial,sans-serif';d.textAlign='center';d.fillText('CTR-5521',w/2,96);d.font='bold 16px Arial';d.fillText('WILD ROSE COUNTRY',w/2,122)})});
  M.tk_plate=fx(plate,{top:.75});add('tk_plate',new T.PlaneGeometry(.3,.15),V(-.226,.52,0),[0,-Math.PI/2,0])}
 // ---------- under the truck: frame rails, axles, diff, fuel tank, exhaust, running boards
 for(const sd of[-1,1]){add('tk_steel',new T.BoxGeometry(6.6,.18,.08),V(3.35,.5,sd*.46));
  add('tk_steel',ext(rrect(0,0,2.25,.07,.03),.12,.015,2),V(3.95,.43,sd*1.07));// running board
  for(const x of[3.1,4.6])add('tk_steel',new T.BoxGeometry(.06,.06,.5),V(x,.45,sd*.82))}
 add('tk_steel',new T.CylinderGeometry(.065,.065,1.9,10),V(RA,.43,0),[Math.PI/2,0,0]);add('tk_steel',new T.SphereGeometry(.17,12,8),V(RA,.4,.05),null,V(1,1,.8));
 add('tk_steel',new T.CylinderGeometry(.06,.06,1.6,10),V(FA,.43,0),[Math.PI/2,0,0]);add('tk_steel',new T.SphereGeometry(.15,12,8),V(FA,.4,-.1),null,V(1,1,.8));
 add('tk_steel',new T.BoxGeometry(.8,.3,.5),V(2.3,.5,-.65));add('tk_dark',new T.BoxGeometry(6,.05,1.4),V(3.6,.62,0));
 add('tk_steel',new T.CylinderGeometry(.045,.045,1.2,8),V(.6,.36,.55),[0,0,Math.PI/2]);
 // ---------- wheels: lathed LT tyres with lugs on the shoulders; dished fronts, flat rear outers with a hub extension and chrome cap
 const tyreP=[[.215,-.105],[.24,-.112],[.29,-.12],[.34,-.12],[.375,-.114],[.395,-.1],[.404,-.08],[.407,-.03],[.407,.03],[.404,.08],[.395,.1],[.375,.114],[.34,.12],[.29,.12],[.24,.112],[.215,.105]].map(p=>new T.Vector2(p[0],p[1]));
 const tyreG=new T.LatheGeometry(tyreP,32);tyreG.rotateX(Math.PI/2);
 const lugs=(()=>{const L=[],N=22;for(let i=0;i<N;i++){const a=i/N*Math.PI*2;for(const s of[-1,1]){const b=new T.BoxGeometry(.075,.028,.055);b.translate(0,WR-.004,s*(.07+(i%2)*.012));const m4=new T.Matrix4().makeRotationZ(a+(s>0?0:Math.PI/N));b.applyMatrix4(m4);L.push(b.toNonIndexed())}}
  return T.BufferGeometryUtils.mergeBufferGeometries(L)})();
 const latheZ=(pts,seg)=>{const geo=new T.LatheGeometry(pts.map(p=>new T.Vector2(p[0],p[1])),seg);geo.rotateX(Math.PI/2);return geo};
 const rimFront=latheZ([[.001,.2],[.06,.2],[.075,.19],[.09,.16],[.14,.13],[.19,.11],[.215,.115],[.222,.105],[.218,.06]],28);
 const rimRear=latheZ([[.001,.15],[.05,.15],[.07,.13],[.08,.07],[.12,.06],[.19,.085],[.215,.115],[.222,.105],[.218,.07]],28);
 const rimIn=latheZ([[.001,-.05],[.215,-.05],[.22,-.11]],20);
 function wheel(x,zc,sd,kind){const s=sd>0?1:-1,rot=[0,s>0?0:Math.PI,0];
  add('tk_tire',tyreG.clone(),V(x,WR,zc),rot);if(kind!=='in')add('tk_tire',lugs.clone(),V(x,WR,zc),rot);
  if(kind==='in'){add('tk_dark',rimIn.clone(),V(x,WR,zc),rot);return}
  add('tk_rim',(kind==='front'?rimFront:rimRear).clone(),V(x,WR,zc),rot);
  add('tk_dark',new T.CylinderGeometry(.205,.205,.01,24),V(x,WR,zc+s*.055),[Math.PI/2,0,0]);
  for(let i=0;i<8;i++){const a=i/8*Math.PI*2+.2,r=kind==='front'?.165:.15;
   if(kind!=='front')add('tk_dark',new T.CylinderGeometry(.028,.028,.02,10),V(x+Math.cos(a)*r,WR+Math.sin(a)*r,zc+s*.07),[Math.PI/2,0,0],V(1,1,1.4));
   add('tk_chrome',new T.CylinderGeometry(.013,.013,.03,6),V(x+Math.cos(a+.39)*.095,WR+Math.sin(a+.39)*.095,zc+s*(kind==='front'?.165:.08)),[Math.PI/2,0,0])}}
 for(const sd of[-1,1]){wheel(FA,sd*.865,sd,'front');wheel(RA,sd*.775,sd,'in');wheel(RA,sd*1.035,sd,'rear')}
 // ---------- mirrors, roof lights, snow
 for(const sd of[-1,1]){add('tk_trim',ext(rrect(0,0,.2,.12,.04),.06,.015,2),V(4.3,1.48,sd*1.0),[0,0,0]);
  for(const y of[1.47,1.62])add('tk_steel',new T.CylinderGeometry(.016,.016,.3,8),V(4.27,y,sd*1.15),[Math.PI/2,0,0]);
  add('tk_trim',ext(rrect(0,0,.24,.42,.05),.11,.02,3),V(4.25,1.6,sd*1.32),[0,Math.PI/2,0]);
  add('tk_chrome',ext(rrect(0,0,.24,.2,.05),.04,.015,2),V(4.29,1.7,sd*1.32),[0,Math.PI/2,0]);
  add('tk_glass',new T.PlaneGeometry(.2,.37),V(4.17,1.6,sd*1.32),[0,-Math.PI/2,0]);
  add('tk_glow_amber',new T.PlaneGeometry(.12,.02),V(4.33,1.42,sd*1.32),[0,Math.PI/2,0])}
 for(let i=-2;i<=2;i++){add('tk_glow_amber',new T.BoxGeometry(.05,.025,.075),V(3.6,2.012+.028*(1-Math.pow(i*.17,2)),i*.17))}
 add('tk_glow_tail',new T.BoxGeometry(.03,.03,.24),V(2.77,1.98,0));
 add('tk_snow',new T.SphereGeometry(1,20,6,0,Math.PI*2,0,Math.PI/2),V(3.22,2.01,0),null,V(.4,.075,.86));
 add('tk_snow',new T.SphereGeometry(1,16,5,0,Math.PI*2,0,Math.PI/2),V(4.62,1.4,0),null,V(.12,.03,.8));
 // ---------- headache rack: square-tube posts with rounded bends, expanded-metal mesh, two work lights, amber strobe
 {const P3=(x,y,z)=>V(x,y,z);const rx=2.53;
  const fr=new T.CatmullRomCurve3([P3(rx,1.38,-.96),P3(rx,2.08,-.96),P3(rx,2.17,-.9),P3(rx,2.19,-.6),P3(rx,2.19,.6),P3(rx,2.17,.9),P3(rx,2.08,.96),P3(rx,1.38,.96)],false,'centripetal');
  add('tk_steel',new T.TubeGeometry(fr,40,.032,8));add('tk_steel',new T.BoxGeometry(.05,.05,1.9),V(rx,1.75,0));
  for(const z of[-.32,.32])add('tk_steel',new T.BoxGeometry(.04,.8,.04),V(rx,1.78,z));
  k.box('mesh',rx-.01,rx+.01,1.4,2.15,-.94,.94);
  for(const z of[-.45,.45]){add('tk_steel',ext(rrect(0,0,.2,.15,.03),.1,.015,2),V(2.47,2.29,z),[0,Math.PI/2,0]);k.add('lamp',new T.PlaneGeometry(.17,.12),V(2.405,2.29,z),[0,-Math.PI/2,0])}
  k.cylY('black',.07,.06,2.53,2.23,0,12).cylY('strobe',.06,.12,2.53,2.32,0,12)}
 // ---------- the welder: red box along the driver's side, louvred doors, panel at the back end, upright exhaust with a rain cap
 const wx0=.22,wx1=1.92,wz0=-.9,wz1=-.3,wy0=.96,wy1=2.02;
 k.add('welder',ext(rrect((wx0+wx1)/2,(wy0+.08+wy1)/2,wx1-wx0-.03,wy1-wy0-.11,.03),wz1-wz0-.03,.015,2),V(0,0,(wz0+wz1)/2));
 k.box('black',wx0+.05,wx1-.05,wy0,wy0+.08,wz0+.05,wz1-.05);
 for(let i=0;i<7;i++)for(const z of[wz0-.004,wz1+.004])k.box('louvre',.5+i*.12,.56+i*.12,1.3,1.82,z-.003,z+.003);
 k.box('panel',wx0-.01,wx0,1.2,1.85,wz0+.06,wz1-.06);for(const[y,z]of[[1.68,-.75],[1.68,-.47],[1.42,-.6]])k.add('gauge',new T.CylinderGeometry(.045,.045,.012,14),V(wx0-.012,y,z),[0,0,Math.PI/2]);
 k.box('pilot',wx0-.016,wx0-.008,1.3,1.33,-.42,-.38);
 k.cylY('black',.045,.55,1.75,wy1+.27,-.75,10).box('black',1.71,1.8,wy1+.54,wy1+.56,-.8,-.7,[0,0,.3]);k.box('dark',.9,1.1,wy1,wy1+.08,-.62,-.58);
 add('tk_snow',new T.SphereGeometry(1,14,4,0,Math.PI*2,0,Math.PI/2),V((wx0+wx1)/2,wy1-.005,-.6),null,V(.8,.04,.29));
 // two lead reels on the passenger side, axles across the truck, black leads wound on, red flanges
 for(const x of[.75,1.55]){const y=1.42;for(const d of[-.17,.17])k.cylZ('reel',.4,.025,x,y,.5+d,26);k.cylZ('lead',.3,.32,x,y,.5,20);k.cylZ('dark',.035,.5,x,y,.5,8);
  for(const d of[-.2,.2])for(const sx of[-1,1])k.box('dark',x-.02,x+.02,.96,1.44,.5+d-.02,.5+d+.02,[0,0,sx*.32])}
 // buggy whip with a flag at the back corner
 k.rod('black',V(.15,1.42,.94),V(.15,3.9,.94),.014).add('flag',new T.PlaneGeometry(.3,.2),V(.3,3.72,.94));
 // TOP GUNN on the front doors
 const door=new T.MeshStandardMaterial({map:canvasTex(512,160,(d,w,h)=>{d.clearRect(0,0,w,h);d.fillStyle='rgba(245,245,240,.95)';d.font='italic 900 80px Arial Black,Arial,sans-serif';d.textAlign='center';d.fillText('TOP GUNN',w/2,96);d.font='700 40px Arial,sans-serif';d.fillText('WELDING LTD.',w/2,146)}),transparent:true,roughness:.4,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2});
 for(const sd of[-1,1]){const p=new T.Mesh(new T.PlaneGeometry(.74,.23),door);p.position.set(3.86,1.0,sd*1.011);if(sd<0)p.rotation.y=Math.PI;g.add(p)}
 k.build(g);
 // the rig sits on the travel lane, nose down the line, a few metres off the joint
 const RP=(QS.get('rig')||'8.6,-2.6,93').split(',').map(Number);g.position.set(RP[0],0,RP[1]);g.rotation.y=RP[2]*Math.PI/180;scene.add(g);g.updateMatrixWorld(true);RIG=g;
 const W=(x,y,z)=>V(x,y,z).applyMatrix4(g.matrixWorld);
 // lights: rack work lights (one spot, no shadow) over the box and the snow behind; strobe; headlights pushing into the fog
 const wl=new T.SpotLight(0xfff0d8,70,26,.75,.55,2);wl.position.copy(W(2.38,2.3,0));wl.target.position.copy(W(-4,0,-.4));scene.add(wl,wl.target);
 for(const z of[-.45,.45])glowSprite([2.6,2.4,2.1],.6,W(2.38,2.29,z));
 STROBE_S=glowSprite([6,3,.5],1.3,W(2.53,2.34,0));STROBE_L=new T.PointLight(0xffa020,0,18,2);STROBE_L.position.copy(W(2.53,2.6,0));scene.add(STROBE_L);
 for(const z of[-.765,.765]){glowSprite([3.5,3.5,3.8],.55,W(6.82,1.16,z));glowSprite([1.4,.15,.1],.5,W(-.06,1.18,z*1.18))}
 // a little fill from the dash and the rack so the body shape reads (soft, no shadow)
 const fill=new T.PointLight(0xffd6b0,6,7,2);fill.position.copy(W(1.6,2.6,-1.6));scene.add(fill);
 const hl=new T.SpotLight(0xe8eeff,60,40,.42,.5,2);hl.position.copy(W(6.9,1.1,0));hl.target.position.copy(W(30,0,.4));scene.add(hl,hl.target);
 beam(W(6.9,1.15,-.8),W(22,-.2,-1.5),.12,2.2,[.10,.10,.12]);beam(W(6.9,1.15,.8),W(22,-.2,1.5),.12,2.2,[.10,.10,.12]);
 // exhaust vapour off the welder stack
 RIG_STACK=W(1.75,2.58,-.75);const vm=softSprite('rgba(220,224,232,.6)','rgba(220,224,232,0)');
 for(let i=0;i<14;i++){const s=new T.Sprite(new T.SpriteMaterial({map:vm,transparent:true,depthWrite:false,opacity:0,color:0xb8bcc4}));s.userData={l:i/14*3.5};scene.add(s);VAPOUR.push(s)}
 // leads: off the reels, over the tailgate, across the snow to the hoarding; ground lead to the pipe
 const a=W(-.02,1.35,.42),b=W(-.02,1.32,.6);const lm=M.lead;
 scene.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([W(.75,1.12,.42),a,V(a.x-.1,.05,a.z+.6),V(6.2,.03,-.2),V(3.5,.03,1.2),V(1.9,.03,.6),V(1.0,.3,.6)]),60,.018,6),lm));
 scene.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([W(1.55,1.12,.6),b,V(b.x-.2,.05,b.z+.9),V(6.6,.03,-1.4),V(4.2,.03,-1.6),V(1.8,.03,-2.3),V(.6,.04,-1.9),V(.18,PY,-1.85)]),60,.018,6),lm));
 // diesel exhaust off the truck's own tailpipe (it idles all shift), passenger side behind the rear wheels
 const TP=W(.0,.36,.62),tv=[];for(let i=0;i<10;i++){const s=new T.Sprite(new T.SpriteMaterial({map:vm,transparent:true,depthWrite:false,opacity:0,color:0xa8acb4}));s.userData={l:i/10*3};scene.add(s);tv.push(s)}
 const back=W(-1,0,0).sub(W(0,0,0));
 STEPS.push((dt)=>{for(const s of tv){const u=s.userData;u.l+=dt;if(u.l>3)u.l-=3;const f=u.l/3;s.position.copy(TP).addScaledVector(back,f*1.4).add(V(Math.sin(u.l*1.7)*.1,f*.5,f*.3));s.scale.setScalar(.12+f*1.2);s.material.opacity=.3*Math.sin(f*Math.PI)}});
};
