'use strict';
// parts/looks.js: drawn looks for Shad to pick from. Round 2 (2026-12-11 night, his brief: "show me 10 different hand-drawn art style
// concepts, let me pick one, then restyle the whole game in that style"). Off unless the page is opened with ?look=N (1-10), so the
// game itself is unchanged until he picks one.
// How it works: the finished frame (lit, graded, tone-mapped) is copied off the screen; the scene is drawn again with plain normals and a
// depth buffer; the glowing things (the arc, its haze, sparks, light glare) are drawn once more on their own, against that depth, so each
// look can draw the weld's light in its own medium; then a full-screen pass draws outlines from where normals, depth or brightness jump,
// and shading (hatching, washes, flat tones, streaks) from how dark each spot is. ?boil=8 redraws the wobble 8 times a second, the
// "boiling line" of hand-drawn animation.
// 1 rough pencil  2 clean ink line art  3 comic book  4 cartoon animation  5 watercolour  6 charcoal  7 blueprint  8 marker doodle
// 9 storyboard  10 soapstone on steel (the wild card: white soapstone on scuffed plate, the way welders mark pipe).
// window.LOOK.set(n) switches look (n=0 off); LOOK.names lists them; LOOK.boil sets the wobble rate.
(function(){
const QS=new URLSearchParams(location.search);if(!QS.has('look'))return;
const NAMES=['off','Rough pencil sketch','Clean ink line art','Comic book','Cartoon animation','Watercolour','Charcoal','Blueprint','Marker doodle','Storyboard','Soapstone on steel'];
const L={n:+QS.get('look')||1,boil:+(QS.get('boil')||0),names:NAMES};
let ft=null,rtN=null,rtG=null,quad=null,qs=null,qc=null,W=0,H=0;
const FS=`uniform sampler2D tC,tN,tD,tG;uniform vec2 res;uniform float dp,time,look,cn,cf,boil;varying vec2 vUv;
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
/* hand hatching (a little wobble in each stroke) and ruled lines (dead straight, for the clean ink look) */
float hatch(vec2 p,float ang,float per,float th){vec2 r=vec2(cos(ang),sin(ang));float v=dot(p,r)+(vn(p*.07+tb()*3.1)-.5)*3.;float f=abs(fract(v/per)-.5)*per;return 1.-smoothstep(th*.5,th*.5+.9,f);}
float ruled(vec2 p,float ang,float per,float th){vec2 r=vec2(cos(ang),sin(ang));float f=abs(fract(dot(p,r)/per)-.5)*per;return 1.-smoothstep(th*.5,th*.5+.6,f);}
vec3 sat(vec3 c,float k){float l=lum(c);return clamp(mix(vec3(l),c,k),0.,1.);}
/* the marker doodle's box of felt-tips: the nearest one to each colour; anything light stays bare paper */
vec3 pal(vec3 k){if(lum(k)>.6)return vec3(1.);float b=9.,d;vec3 r=vec3(1.);
 d=distance(k,vec3(.72,.74,.78));if(d<b){b=d;r=vec3(.78,.8,.84);}d=distance(k,vec3(.45,.47,.52));if(d<b){b=d;r=vec3(.56,.58,.63);}
 d=distance(k,vec3(.12,.12,.14));if(d<b){b=d;r=vec3(.3,.3,.34);}d=distance(k,vec3(.98,.5,.08));if(d<b){b=d;r=vec3(.98,.5,.08);}
 d=distance(k,vec3(.84,.16,.14));if(d<b){b=d;r=vec3(.84,.16,.14);}d=distance(k,vec3(1.,.85,.12));if(d<b){b=d;r=vec3(1.,.85,.12);}
 d=distance(k,vec3(.2,.55,.26));if(d<b){b=d;r=vec3(.2,.55,.26);}d=distance(k,vec3(.22,.45,.85));if(d<b){b=d;r=vec3(.22,.45,.85);}
 d=distance(k,vec3(.17,.22,.42));if(d<b){b=d;r=vec3(.17,.22,.42);}d=distance(k,vec3(.52,.32,.16));if(d<b){b=d;r=vec3(.52,.32,.16);}
 d=distance(k,vec3(.9,.72,.52));if(d<b){b=d;r=vec3(.9,.72,.52);}return r;}
void main(){vec2 px=gl_FragCoord.xy/dp,pw=wob(px,2.2);vec3 c=wash(px,2.),c0=C(px);float l=lum(c),dk=1.-l,pap=fbm(px*.35)*.6+fbm(px*.02)*.4,n1=vn(px*.3+tb()*7.),
 sky=step(.99999,Dr(px)),gnd=1.-sky;vec3 gl=texture2D(tG,px/res).rgb;float gv=clamp(max(gl.r,max(gl.g,gl.b)),0.,1.),gring=smoothstep(.1,.15,gv)-smoothstep(.17,.24,gv);vec3 col;
 if(look<1.5){/* rough pencil: graphite on warm paper, every line drawn twice (one loose, one firmer), three layers of hatching, the sky left as paper;
   the arc in yellow and orange pencil round a bare white core */
  vec3 paper=vec3(.97,.955,.92)-.05*pap;float t=dk*1.15+(pap-.5)*.12,e=edge(pw,1.),e2=edge(wob(px,5.)+vec2(1.6,-1.2),1.);
  float g=max(e*(.6+.4*n1),e2*.3*(.4+.6*vn(px*.2+tb()*5.)));
  g=max(g,hatch(pw,.8,7.,1.2)*smoothstep(.48,.62,t)*.28*gnd);g=max(g,hatch(pw,-.75,7.,1.2)*smoothstep(.64,.78,t)*.38*gnd);g=max(g,hatch(pw,.15,4.5,1.1)*smoothstep(.8,.92,t)*.48*gnd);
  col=mix(paper,vec3(.2,.2,.23),g);
  col=mix(col,vec3(1.,.76,.28),hatch(pw,.3,3.2,1.8)*smoothstep(.04,.3,gv)*.9);col=mix(col,vec3(1.,.99,.94),smoothstep(.5,.8,gv));}
 else if(look<2.5){/* clean ink line art: bright white paper, one even black line, solid blacks in the deepest shadow, ruled lines for the half-dark;
   the arc as one flat spot colour with an ink ring */
  float e=edge(px,1.),ink=smoothstep(.24,.42,e);ink=max(ink,step(.82,dk)*gnd);ink=max(ink,ruled(px,.785,5.,.8)*step(.6,dk)*gnd*.9);
  col=mix(vec3(1.),vec3(.04,.04,.05),ink);
  col=mix(col,vec3(1.,.84,.18),step(.12,gv));col=mix(col,vec3(1.),step(.55,gv));col=mix(col,vec3(.04),gring);}
 else if(look<3.5){/* comic book: four flat tones, thick black outlines, halftone dots in the shadows; the arc as a flat yellow and white burst */
  float b=l<.2?.12:l<.42?.34:l<.7?.62:.9;vec3 k=sat(c/max(l,.05)*b,1.35);
  vec2 q=mat2(.707,-.707,.707,.707)*px/5.;float dot_=length(fract(q)-.5),r=sqrt(clamp((.55-l)*1.6,0.,1.))*.55;
  col=mix(k,k*.3,(1.-smoothstep(r-.06,r+.06,dot_))*step(l,.55)*gnd);col=mix(col,vec3(0.),smoothstep(.15,.4,edge(pw,1.9)));
  col=mix(col,vec3(1.,.82,.1),smoothstep(.1,.14,gv));col=mix(col,vec3(1.,1.,.88),smoothstep(.42,.5,gv));col=mix(col,vec3(0.),gring);}
 else if(look<4.5){/* cartoon animation: cel-painted, each colour in a lit and a shadow tone (shadows go cool), bright flat sky, thick dark lines in the
   object's own colour, boiling lines */
  vec3 hue=min(c/max(l,.08),vec3(1.6)),k=sat(min(hue*.78,vec3(1.)),1.55);vec3 shd=k*.58*vec3(.82,.86,1.08);
  col=mix(shd,k,smoothstep(.34,.4,l));col=mix(col,vec3(1.),smoothstep(.86,.92,l)*.55*gnd);
  col=mix(col,mix(vec3(.58,.8,1.),vec3(.36,.62,.96),px.y/res.y),sky);
  col=mix(col,k*.16,smoothstep(.2,.45,edge(pw,2.1)));
  col=mix(col,vec3(1.,.78,.16),smoothstep(.08,.12,gv));col=mix(col,vec3(1.,1.,.92),smoothstep(.38,.46,gv));col=mix(col,vec3(.55,.2,.05),gring);}
 else if(look<5.5){/* watercolour: soft washes in a few values that pool darker at their edges, granulation, bleeding colour, thin sepia pen lines;
   the arc as a warm wet bloom */
  vec3 paper=vec3(.98,.965,.93)-.05*pap,w=sat(wash(pw+3.*(vec2(fbm(px*.03),fbm(px*.03+9.))-.5),5.),1.5);float wl=lum(w),q=floor(wl*4.+.45*fbm(px*.06))/4.;
  w=mix(w,w*(q+.12)/max(wl,.04),.6*gnd);float pool=smoothstep(.03,.15,length(w-sat(wash(pw+vec2(3.,2.),5.),1.2)));
  float cov=(1.-smoothstep(.5,.8,wl+.12*(fbm(px*.05)-.5)))*gnd+sky*.3;w=mix(w,vec3(1.),.28);
  col=mix(paper,w*.97,cov);col*=1.-.2*pool*gnd*cov;col*=1.-.1*vn(px*.6)*cov;col=mix(col,vec3(.32,.22,.15),smoothstep(.3,.65,edge(pw,1.))*.6);
  col=mix(col,vec3(1.,.83,.42),smoothstep(.03,.32,gv+.08*(fbm(px*.04)-.5))*.85);col=mix(col,paper,smoothstep(.5,.8,gv));}
 else if(look<6.5){/* charcoal on toned paper, smudged, white chalk for the lights and the arc */
  vec3 paper=vec3(.74,.7,.64)-.08*pap;vec2 sp=mat2(.9,.43,-.43,.9)*px;float smudge=fbm(vec2(sp.x*.02,sp.y*.15)+tb());
  float t=smoothstep(.25,.85,dk+(smudge-.5)*.4)*gnd;col=mix(paper,vec3(.08,.075,.07),t*.92);
  col=mix(col,vec3(.97,.96,.93),smoothstep(.76,.95,l+(smudge-.5)*.2)*.85*gnd);col=mix(col,vec3(.04),edge(pw,1.)*(.7+.3*smudge));
  col=mix(col,vec3(1.,.98,.94),smoothstep(.05,.4,gv)*(.65+.35*smudge));}
 else if(look<7.5){/* blueprint: white linework on blue, a ruled grid, light hatching only in the dark; the arc in white */
  vec3 bg=vec3(.07,.2,.42)+.03*pap;float gx=min(abs(fract(px.x/24.)-.5),abs(fract(px.y/24.)-.5))*24.,gX=min(abs(fract(px.x/120.)-.5),abs(fract(px.y/120.)-.5))*120.;
  col=bg+vec3(.1,.15,.2)*(1.-smoothstep(0.,1.,gx-11.))*.45+vec3(.12,.18,.25)*(1.-smoothstep(0.,1.3,gX-59.));
  col=mix(col,vec3(.75,.85,1.),hatch(pw,.8,7.,1.)*smoothstep(.5,.7,dk)*.35*gnd);col=mix(col,vec3(.93,.97,1.),edge(pw,1.));
  col=mix(col,vec3(1.),smoothstep(.08,.45,gv));}
 else if(look<8.5){/* marker doodle: felt-tip colours on white paper, laid in as streaky strokes that slip past the lines, a second pass in the shadows,
   a fat black felt-pen outline; the arc a yellow marker blob ringed in orange */
  vec3 paper=vec3(.99,.985,.97);vec2 sp=mat2(.8,.6,-.6,.8)*px;float st=vn(vec2(sp.x*.016,sp.y*.28)+tb()*.7);
  vec3 k=sat(C(px+12.*(vec2(vn(px*.008+tb()),vn(px*.008+5.+tb()))-.5)),1.3),q=pal(k);
  float m=step(.5,length(q-vec3(1.)))*(.78+.22*st)*gnd;col=mix(paper,q*(.9+.1*st),m);
  col=mix(col,mix(vec3(.55,.8,1.),paper,.35),hatch(pw,.25,10.,5.)*sky*.8);
  col*=1.-.28*step(.55,dk)*gnd*hatch(pw,.6,8.,4.);col=mix(col,vec3(.06),smoothstep(.2,.45,edge(pw,1.8)));
  col=mix(col,vec3(1.,.9,.1),smoothstep(.08,.14,gv));col=mix(col,vec3(1.,.55,.08),gring);}
 else if(look<9.5){/* storyboard: three cool-grey marker values in streaky strokes, black felt-pen lines, white paper, one warm accent marker for the arc */
  vec2 sp=mat2(.87,.5,-.5,.87)*px;float streak=vn(vec2(sp.x*.01,sp.y*.35));float v=dk+(streak-.5)*.12;
  float m=(v<.3?0.:v<.5?.22:v<.72?.45:.68)*gnd;col=vec3(1.)-m*vec3(.92,.9,.86);col*=1.-.05*streak*gnd;col=mix(col,vec3(.05),smoothstep(.2,.5,edge(pw,1.)));
  col=mix(col,vec3(1.,.68,.22)*(.92+.08*streak),smoothstep(.06,.18,gv)*.9);col=mix(col,vec3(1.),smoothstep(.5,.7,gv));}
 else{/* soapstone on steel: white soapstone lines and chalky fills on a dark plate with mill scale, grinder scratches and pits */
  vec2 sp=mat2(.98,.17,-.17,.98)*px;float scr=vn(vec2(sp.x*.004,sp.y*1.3)),scr2=vn(vec2(sp.x*.01+40.,sp.y*2.1));
  vec3 st=vec3(.21,.225,.245)+.07*fbm(px*.008+7.)-.05*fbm(px*.05)+.05*(scr-.5)+.03*(scr2-.5);
  st=mix(st,vec3(.13,.11,.1),smoothstep(.55,.75,fbm(px*.012+2.))*.55);st*=1.-.35*step(.93,vn(px*.5+3.));
  float gr=vn(px*.9+tb()*5.),ch=hatch(pw,.6,5.,1.7)*smoothstep(.55,.8,l)*.42*gnd;
  ch=max(ch,hatch(pw,-.7,5.,1.7)*smoothstep(.78,.93,l)*.48*gnd);ch=max(ch,edge(pw,1.2));
  col=mix(st,vec3(.9,.9,.86),ch*(.5+.5*gr));col=mix(col,vec3(.97,.96,.92),smoothstep(.06,.4,gv)*(.6+.4*gr));}
 gl_FragColor=vec4(col,1.);}`;
function build(){const T=THREE;
 qs=new T.Scene();qc=new T.OrthographicCamera(-1,1,1,-1,0,1);
 quad=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:{tC:{value:null},tN:{value:null},tD:{value:null},tG:{value:null},res:{value:new T.Vector2()},dp:{value:1},time:{value:0},look:{value:L.n},cn:{value:.1},cf:{value:100},boil:{value:L.boil}},
  vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:FS,depthTest:false,depthWrite:false}));qs.add(quad)}
function size(){const T=THREE,v=R.getDrawingBufferSize(new T.Vector2());if(v.x===W&&v.y===H)return;W=v.x;H=v.y;
 if(ft)ft.dispose();ft=new T.FramebufferTexture(W,H,T.RGBAFormat);
 if(rtG){rtG.depthTexture=null;rtG.dispose()}if(rtN){rtN.depthTexture.dispose();rtN.dispose()}
 rtN=new T.WebGLRenderTarget(W,H);rtN.depthTexture=new T.DepthTexture(W,H);rtN.depthTexture.type=T.UnsignedIntType;
 rtG=new T.WebGLRenderTarget(W,H);rtG.depthTexture=rtN.depthTexture;/* the glow pass tests against the normals pass's depth: the arc stays behind his hood */
 const d=R.getPixelRatio();quad.material.uniforms.dp.value=d;quad.material.uniforms.res.value.set(W/d,H/d)}
// the normals pass: plain normal colours; cut-out cards (spruce, the safety fence) keep their cut-out shape, so a tree draws as a tree
const NM={},NRM='gl_FragColor=vec4(normalize(normal)*.5+.5,1.);',FLAT='gl_FragColor=vec4(.5,.5,1.,1.);';
function nMat(m){const T=THREE;if(m.alphaTest>0&&(m.map||m.alphaMap)){if(!m._lookN){const c=m.clone(),ob=m.onBeforeCompile,k=m.customProgramCacheKey?m.customProgramCacheKey():'',lit=m.isMeshStandardMaterial||m.isMeshPhongMaterial;
   c.onBeforeCompile=(sh,r)=>{if(ob)ob.call(c,sh,r);sh.fragmentShader=sh.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\n'+(lit?NRM:FLAT))};c.customProgramCacheKey=()=>k+'|lookN';m._lookN=c}return m._lookN}
 return NM[m.side]||(NM[m.side]=new T.MeshNormalMaterial({side:m.side}))}
const hid=[],swp=[],glo=[],GL=7;
L.apply=function(t){if(!L.n)return;if(!quad)build();size();const T=THREE,u=quad.material.uniforms;
 R.setRenderTarget(null);R.copyFramebufferToTexture(new T.Vector2(0,0),ft);
 // no sprites, glows, snow or see-through bits in the normals pass (they'd draw as hard squares), and not your own body in the job
 // views (only your gloves are drawn there; its outline would show)
 const me=window.PLAY&&PLAY.me&&PLAY.me.root,meOff=me&&me.visible&&PLAY.tool&&PLAY.tool.body&&!PLAY.tool.wholeBody;if(meOff)me.visible=false;
 hid.length=0;swp.length=0;glo.length=0;scene.traverse(o=>{if(!o.visible)return;const m=o.material;if(!m)return;
  if(o.isSprite||o.isPoints||o.isLine||Array.isArray(m)||m.transparent||m.blending===T.AdditiveBlending||m.isShaderMaterial||m.depthWrite===false||m.colorWrite===false){o.visible=false;hid.push(o);if(!Array.isArray(m)&&m.blending===T.AdditiveBlending)glo.push(o);return}
  if(o.isMesh){swp.push(o,m);o.material=nMat(m)}});
 const bg=scene.background,fog=scene.fog,au=R.shadowMap.autoUpdate,tm=R.toneMapping;scene.background=null;scene.fog=null;R.shadowMap.autoUpdate=false;R.toneMapping=T.NoToneMapping;
 const cc=R.getClearColor(new T.Color()),ca=R.getClearAlpha();R.setRenderTarget(rtN);R.setClearColor(0x8080ff,1);R.clear();R.render(scene,cam);
 for(let i=0;i<swp.length;i+=2)swp[i].material=swp[i+1];
 // the glow pass: only the additive things, on their own layer, depth-tested against the solid scene, onto black
 const ac=R.autoClear,lm=cam.layers.mask;R.autoClear=false;for(const o of glo){o.visible=true;o.layers.enable(GL)}cam.layers.set(GL);
 R.setRenderTarget(rtG);R.setClearColor(0x000000,1);R.clear(true,false,false);R.render(scene,cam);cam.layers.mask=lm;for(const o of glo)o.layers.disable(GL);
 R.setClearColor(cc,ca);scene.background=bg;scene.fog=fog;R.shadowMap.autoUpdate=au;R.toneMapping=tm;for(const o of hid)o.visible=true;if(meOff)me.visible=true;R.setRenderTarget(null);
 u.tC.value=ft;u.tN.value=rtN.texture;u.tD.value=rtN.depthTexture;u.tG.value=rtG.texture;u.time.value=t||0;u.look.value=L.n;u.boil.value=L.boil;u.cn.value=cam.near;u.cf.value=cam.far;
 R.render(qs,qc);R.autoClear=ac};
L.set=n=>{L.n=n};
window.LOOK=L;
})();
