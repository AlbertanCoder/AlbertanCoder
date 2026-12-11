'use strict';
// parts/looks.js: concept "drawn" looks for Shad to pick from (2026-12-11: "make it look like a drawing or a sketched drawing ... show me
// 10 different sketches"). Off unless the page is opened with ?look=N (1-10), so the game itself is unchanged until he picks one.
// How it works: the finished frame (lit, graded, tone-mapped) is copied off the screen; the scene is drawn again with plain normals and a
// depth buffer; a full-screen pass then draws outlines from where normals, depth or brightness jump, and shading (hatching, washes, dots,
// carved lines) from how dark each spot is. ?boil=8 redraws the wobble 8 times a second, the "boiling line" look of hand-drawn animation.
// 1 pencil  2 coloured pencil  3 ink and watercolour  4 comic  5 blueprint  6 charcoal  7 woodcut  8 storyboard marker  9 chalkboard
// 10 ballpoint on notebook paper. window.LOOK.set(n) switches look (n=0 off); LOOK.names lists them.
(function(){
const QS=new URLSearchParams(location.search);if(!QS.has('look'))return;
const NAMES=['off','Pencil sketch','Coloured pencil','Ink and watercolour','Comic book','Blueprint','Charcoal','Woodcut','Storyboard marker','Chalkboard','Ballpoint notebook'];
const L={n:+QS.get('look')||1,boil:+(QS.get('boil')||0),names:NAMES};
let ft=null,rtN=null,quad=null,qs=null,qc=null,W=0,H=0;
const FS=`uniform sampler2D tC,tN,tD;uniform vec2 res;uniform float dp,time,look,cn,cf,boil;varying vec2 vUv;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1.,0.)),f.x),mix(h21(i+vec2(0.,1.)),h21(i+vec2(1.,1.)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*vn(p);p*=2.03;a*=.5;}return s;}
float lum(vec3 c){return dot(c,vec3(.299,.587,.114));}
float tb(){return boil>0.?floor(time*boil):0.;}
vec2 wob(vec2 p,float a){float s=tb()*17.31;return p+a*(vec2(vn(p*.045+s),vn(p*.045+s+31.7))-.5);}
vec3 C(vec2 px){return texture2D(tC,px/res).rgb;}
float Dr(vec2 px){return texture2D(tD,px/res).r;}
float lin(float d){return cn*cf/(cf-d*(cf-cn));}
vec3 wash(vec2 px,float r){vec3 s=C(px);for(int i=0;i<8;i++){float a=float(i)*.7854+fbm(px*.05)*2.;s+=C(px+vec2(cos(a),sin(a))*r);}return s/9.;}
/* outlines: where the surface turns (normals), where one thing stands in front of another (depth), and big brightness steps; thinner
   and fainter with distance, the way a hand drawing loses detail toward the horizon */
float edge(vec2 px,float w){vec2 uv=px/res;vec3 n0=texture2D(tN,uv).rgb;float r0=texture2D(tD,uv).r,d0=lin(r0),l0=lum(wash(px,1.5)),en=0.,ed=0.,ec=0.;
 for(int i=0;i<8;i++){float a=float(i)*.7854;vec2 o=vec2(cos(a),sin(a))*w;vec3 n=texture2D(tN,(px+o)/res).rgb;float d=lin(Dr(px+o));
  en=max(en,length(n-n0));ed=max(ed,abs(d-d0)/max(min(d,d0),.05));if(i<4)ec=max(ec,abs(lum(C(px+o*1.5))-l0));}
 float near=1.-.85*smoothstep(14.,70.,d0);
 return clamp(max(max(smoothstep(.35,.75,en)*near,smoothstep(.04,.12,ed)*(.35+.65*near)),smoothstep(.22,.42,ec)*.5*near),0.,1.);}
float hatch(vec2 p,float ang,float per,float th){vec2 r=vec2(cos(ang),sin(ang));float v=dot(p,r)+(vn(p*.07+tb()*3.1)-.5)*3.;float f=abs(fract(v/per)-.5)*per;return 1.-smoothstep(th*.5,th*.5+.9,f);}
vec3 sat(vec3 c,float k){float l=lum(c);return clamp(mix(vec3(l),c,k),0.,1.);}
void main(){vec2 px=gl_FragCoord.xy/dp,pw=wob(px,2.2);vec3 c=wash(px,2.),c0=C(px);float l=lum(c),dk=1.-l,pap=fbm(px*.35)*.6+fbm(px*.02)*.4,e=edge(pw,1.),n1=vn(px*.3+tb()*7.),
 sky=step(.99999,Dr(px)),gnd=1.-sky;vec3 col;
 if(look<1.5){/* pencil: graphite outlines and up to three layers of hatching on warm paper; the sky left as paper */
  vec3 paper=vec3(.97,.955,.92)-.05*pap;float t=dk*1.15+(pap-.5)*.12,g=e*(.6+.4*n1);
  g=max(g,hatch(pw,.8,6.,1.1)*smoothstep(.4,.54,t)*.3*gnd);g=max(g,hatch(pw,-.8,6.,1.1)*smoothstep(.58,.72,t)*.42*gnd);g=max(g,hatch(pw,.12,4.,1.)*smoothstep(.76,.88,t)*.5*gnd);
  col=mix(paper,vec3(.17,.17,.2),g);}
 else if(look<2.5){/* coloured pencil: the scene's colours laid in as strokes, paper showing through, darker pencil outlines */
  vec3 paper=vec3(.98,.97,.94)-.04*pap,k=sat(c*1.1+.05,1.5);float cov=(.3+.6*dk)*(1.-.6*sky),s1=hatch(pw,.75,5.,2.2)*step(1.-cov,vn(px*.11)*.5+.5*n1+.2),s2=hatch(pw,-.6,5.,1.8)*smoothstep(.55,.75,dk)*gnd;
  s1=mix(s1,hatch(pw,.15,6.,2.6)*smoothstep(.25,.6,vn(vec2(px.x*.02,px.y*.2))),sky);col=mix(paper,k,max(s1*.7,.22*gnd+.1*sky));col=mix(col,k*.55,s2*.6);col=mix(col,k*.22,e*.9);}
 else if(look<3.5){/* ink and watercolour: soft washes in a few values that pool darker at their edges, granulation, black ink lines */
  vec3 paper=vec3(.98,.965,.93)-.05*pap,w=sat(wash(pw,5.),1.2);float wl=lum(w),q=floor(wl*4.+.4*fbm(px*.06))/4.;
  w=mix(w,w*(q+.12)/max(wl,.04),.6*gnd);float pool=smoothstep(.03,.15,length(w-sat(wash(pw+vec2(3.,2.),5.),1.2)));
  col=paper*mix(vec3(1.),w*1.06+.06,.85-.35*sky);col*=1.-.16*pool*gnd;col*=1.-.06*vn(px*.6);col=mix(col,vec3(.07,.06,.08),smoothstep(.22,.6,e));}
 else if(look<4.5){/* comic: four flat tones, thick black outlines, halftone dots in the shadows */
  float b=l<.2?.12:l<.42?.34:l<.7?.62:.9;vec3 k=sat(c/max(l,.05)*b,1.35);
  vec2 q=mat2(.707,-.707,.707,.707)*px/5.;float dot_=length(fract(q)-.5),r=sqrt(clamp((.55-l)*1.6,0.,1.))*.55;
  col=mix(k,k*.3,(1.-smoothstep(r-.06,r+.06,dot_))*step(l,.55)*gnd);col=mix(col,vec3(0.),smoothstep(.15,.4,edge(pw,1.9)));}
 else if(look<5.5){/* blueprint: white linework on blue, a ruled grid, light hatching only in the dark */
  vec3 bg=vec3(.07,.2,.42)+.03*pap;float gx=min(abs(fract(px.x/24.)-.5),abs(fract(px.y/24.)-.5))*24.,gX=min(abs(fract(px.x/120.)-.5),abs(fract(px.y/120.)-.5))*120.;
  col=bg+vec3(.1,.15,.2)*(1.-smoothstep(0.,1.,gx-11.))*.45+vec3(.12,.18,.25)*(1.-smoothstep(0.,1.3,gX-59.));
  col=mix(col,vec3(.75,.85,1.),hatch(pw,.8,7.,1.)*smoothstep(.5,.7,dk)*.35*gnd);col=mix(col,vec3(.93,.97,1.),e);}
 else if(look<6.5){/* charcoal on toned paper, white chalk for the lights */
  vec3 paper=vec3(.74,.7,.64)-.08*pap;vec2 sp=mat2(.9,.43,-.43,.9)*px;float smudge=fbm(vec2(sp.x*.02,sp.y*.15)+tb());
  float t=smoothstep(.25,.85,dk+(smudge-.5)*.4)*gnd;col=mix(paper,vec3(.08,.075,.07),t*.92);
  col=mix(col,vec3(.97,.96,.93),smoothstep(.76,.95,l+(smudge-.5)*.2)*.85*gnd);col=mix(col,vec3(.04),e*(.7+.3*smudge));}
 else if(look<7.5){/* woodcut: black ink on cream, tone cut as wavy lines that thicken in the dark, heavy outlines */
  vec3 paper=vec3(.95,.92,.84)-.04*pap;float v=px.y+fbm(px*.012)*24.+px.x*.18,f=abs(fract(v/6.)-.5)*2.,ink=step(f,clamp((dk-.22)*1.5,0.,1.))*gnd;
  ink=max(ink,step(.32,edge(pw,1.7)));ink=max(ink,step(.86,dk)*gnd);col=mix(paper,vec3(.08,.07,.06),ink*(.92+.08*vn(px*.9)));}
 else if(look<8.5){/* storyboard marker: three cool-grey marker values in streaky strokes, black felt-pen lines, white paper */
  vec2 sp=mat2(.87,.5,-.5,.87)*px;float streak=vn(vec2(sp.x*.01,sp.y*.35));float v=dk+(streak-.5)*.12;
  float m=(v<.3?0.:v<.5?.22:v<.72?.45:.68)*gnd;col=vec3(1.)-m*vec3(.92,.9,.86);col*=1.-.05*streak*gnd;col=mix(col,vec3(.05),smoothstep(.2,.5,e));}
 else if(look<9.5){/* chalkboard: outlines in chalk, a light chalk fill on the bright things, on a smudged board */
  vec3 bd=vec3(.1,.14,.12)+.04*fbm(px*.01+3.)+.02*pap;float gr=vn(px*.7+tb()*5.);float ch=hatch(pw,.6,6.,1.2)*smoothstep(.6,.8,l)*.32*gnd;
  ch=max(ch,hatch(pw,-.7,6.,1.2)*smoothstep(.82,.95,l)*.4*gnd);ch=max(ch,e*.95);col=mix(bd,vec3(.93,.95,.92),ch*(.55+.45*gr));}
 else{/* ballpoint on ruled notebook paper: blue ink lines and cross-hatching */
  vec3 paper=vec3(.985,.98,.96)-.03*pap;float rule=1.-smoothstep(0.,1.,abs(mod(px.y,28.)-14.)-13.);col=mix(paper,vec3(.62,.75,.9),rule*.6);
  col=mix(col,vec3(.9,.45,.45),(1.-smoothstep(0.,1.,abs(px.x-46.)-.7))*.7);float t=dk*1.1,g=e*(.7+.3*n1);
  g=max(g,hatch(pw,.9,5.,.9)*smoothstep(.42,.56,t)*.5*gnd);g=max(g,hatch(pw,-.5,5.,.9)*smoothstep(.62,.76,t)*.6*gnd);g=max(g,hatch(pw,.2,3.5,.8)*smoothstep(.8,.9,t)*.6*gnd);
  col=mix(col,vec3(.08,.16,.48),g);}
 gl_FragColor=vec4(col,1.);}`;
function build(){const T=THREE;
 qs=new T.Scene();qc=new T.OrthographicCamera(-1,1,1,-1,0,1);
 quad=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:{tC:{value:null},tN:{value:null},tD:{value:null},res:{value:new T.Vector2()},dp:{value:1},time:{value:0},look:{value:L.n},cn:{value:.1},cf:{value:100},boil:{value:L.boil}},
  vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:FS,depthTest:false,depthWrite:false}));qs.add(quad)}
function size(){const T=THREE,v=R.getDrawingBufferSize(new T.Vector2());if(v.x===W&&v.y===H)return;W=v.x;H=v.y;
 if(ft)ft.dispose();ft=new T.FramebufferTexture(W,H,T.RGBAFormat);
 if(rtN){rtN.depthTexture.dispose();rtN.dispose()}rtN=new T.WebGLRenderTarget(W,H);rtN.depthTexture=new T.DepthTexture(W,H);rtN.depthTexture.type=T.UnsignedIntType;
 const d=R.getPixelRatio();quad.material.uniforms.dp.value=d;quad.material.uniforms.res.value.set(W/d,H/d)}
// the normals pass: plain normal colours; cut-out cards (spruce, the safety fence) keep their cut-out shape, so a tree draws as a tree
const NM={},NRM='gl_FragColor=vec4(normalize(normal)*.5+.5,1.);',FLAT='gl_FragColor=vec4(.5,.5,1.,1.);';
function nMat(m){const T=THREE;if(m.alphaTest>0&&(m.map||m.alphaMap)){if(!m._lookN){const c=m.clone(),ob=m.onBeforeCompile,k=m.customProgramCacheKey?m.customProgramCacheKey():'',lit=m.isMeshStandardMaterial||m.isMeshPhongMaterial;
   c.onBeforeCompile=(sh,r)=>{if(ob)ob.call(c,sh,r);sh.fragmentShader=sh.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\n'+(lit?NRM:FLAT))};c.customProgramCacheKey=()=>k+'|lookN';m._lookN=c}return m._lookN}
 return NM[m.side]||(NM[m.side]=new T.MeshNormalMaterial({side:m.side}))}
const hid=[],swp=[];
L.apply=function(t){if(!L.n)return;if(!quad)build();size();const T=THREE,u=quad.material.uniforms;
 R.setRenderTarget(null);R.copyFramebufferToTexture(new T.Vector2(0,0),ft);
 // no sprites, glows, snow or see-through bits in the normals pass (they'd draw as hard squares), and not your own body in the job
 // views (only your gloves are drawn there; its outline would show)
 const me=window.PLAY&&PLAY.me&&PLAY.me.root,meOff=me&&me.visible&&PLAY.tool&&PLAY.tool.body&&!PLAY.tool.wholeBody;if(meOff)me.visible=false;
 hid.length=0;swp.length=0;scene.traverse(o=>{if(!o.visible)return;const m=o.material;if(!m)return;
  if(o.isSprite||o.isPoints||o.isLine||Array.isArray(m)||m.transparent||m.blending===T.AdditiveBlending||m.isShaderMaterial||m.depthWrite===false||m.colorWrite===false){o.visible=false;hid.push(o);return}
  if(o.isMesh){swp.push(o,m);o.material=nMat(m)}});
 const bg=scene.background,fog=scene.fog,au=R.shadowMap.autoUpdate,tm=R.toneMapping;scene.background=null;scene.fog=null;R.shadowMap.autoUpdate=false;R.toneMapping=T.NoToneMapping;
 const cc=R.getClearColor(new T.Color()),ca=R.getClearAlpha();R.setRenderTarget(rtN);R.setClearColor(0x8080ff,1);R.clear();R.render(scene,cam);R.setClearColor(cc,ca);
 for(let i=0;i<swp.length;i+=2)swp[i].material=swp[i+1];scene.background=bg;scene.fog=fog;R.shadowMap.autoUpdate=au;R.toneMapping=tm;for(const o of hid)o.visible=true;if(meOff)me.visible=true;R.setRenderTarget(null);
 u.tC.value=ft;u.tN.value=rtN.texture;u.tD.value=rtN.depthTexture;u.time.value=t||0;u.look.value=L.n;u.boil.value=L.boil;u.cn.value=cam.near;u.cf.value=cam.far;
 const ac=R.autoClear;R.autoClear=false;R.render(qs,qc);R.autoClear=ac};
L.set=n=>{L.n=n};
window.LOOK=L;
})();
