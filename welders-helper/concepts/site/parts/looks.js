'use strict';
// parts/looks.js: drawn looks for Shad to pick from. Round 3 (2026-12-11 night). Round 2's ten read as "photo filters" (his answer): they
// were drawn over the realistic frame, so its photo textures, noise and lighting showed through. Now the drawing starts from a clean,
// cel-shaded base instead, and the realistic frame isn't used at all:
//  - a flat-colour pass: every object in its own colour (its photo texture blurred away, its clothing colours kept), plus how much light
//    reaches it (sun, shade, the arc, work lights), stored with it;
//  - a normals and depth pass, for the outlines;
//  - a glow pass: the arc, its haze, sparks and light glare, depth-tested against the scene.
// A full-screen pass then smooths the flat colours (keeping their edges), cuts the light into clean shadow bands, and draws each style
// from those, so hatching follows the light, not texture noise. Off unless the page is opened with ?look=N, so the game itself is
// unchanged until Shad picks one. ?boil=8 redraws the line wobble 8 times a second (the "boiling line" of hand-drawn animation).
// 1 rough pencil  2 clean ink line art  3 comic book  4 cartoon animation  5 watercolour  6 charcoal  7 blueprint  8 marker doodle
// 9 storyboard  10 soapstone on steel (white soapstone on scuffed plate, the way welders mark pipe). 11 and 12 are tuning views (the flat
// colours, the light). window.LOOK.set(n) switches look (0 off); LOOK.names lists them; LOOK.boil sets the wobble rate; LOOK.ls the light scale.
(function(){
const QS=new URLSearchParams(location.search);if(!QS.has('look'))return;
const NAMES=['off','Rough pencil sketch','Clean ink line art','Comic book','Cartoon animation','Watercolour','Charcoal','Blueprint','Marker doodle','Storyboard','Soapstone on steel','(flat colours)','(light)'];
const L={n:+QS.get('look')||1,boil:+(QS.get('boil')||0),ls:+(QS.get('ls')||.3),names:NAMES};
let rtA=null,rtN=null,rtG=null,quad=null,qs=null,qc=null,W=0,H=0;
const FS=`uniform sampler2D tA,tN,tD,tG;uniform vec2 res;uniform float dp,time,look,cn,cf,boil,ls;varying vec2 vUv;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1.,0.)),f.x),mix(h21(i+vec2(0.,1.)),h21(i+vec2(1.,1.)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*vn(p);p*=2.03;a*=.5;}return s;}
float lum(vec3 c){return dot(c,vec3(.299,.587,.114));}
float tb(){return boil>0.?floor(time*boil):0.;}
vec2 wob(vec2 p,float a){float s=tb()*17.31;return p+a*(vec2(vn(p*.045+s),vn(p*.045+s+31.7))-.5);}
vec3 A(vec2 px){return texture2D(tA,px/res).rgb;}
float Dr(vec2 px){return texture2D(tD,px/res).r;}
float lin(float d){return cn*cf/(cf-d*(cf-cn));}
/* the flat colours, smoothed inside each colour area (an edge-keeping blur: neighbours of a different colour don't count), as display values */
vec3 flat_(vec2 px){vec3 c0=A(px),s=c0;float w=1.;for(int i=0;i<14;i++){float a=float(i)*2.39996,r=1.2+float(i)*.42;vec3 c=A(px+vec2(cos(a),sin(a))*r);vec3 d=c-c0;float k=exp(-dot(d,d)*80.);s+=c*k;w+=k;}
 return pow(max(s/w,vec3(0.)),vec3(.4545));}
/* the light reaching a spot, 0 (dark) to 1 (full sun), from the flat-colour pass's light term */
float light(vec2 px){vec2 uv=px/res,o=vec2(1.,0.)/res;float l=(texture2D(tA,uv).a*2.+texture2D(tA,uv+o).a+texture2D(tA,uv-o).a)*.5;return 1.-exp(-l*ls);}
/* outlines: where the surface turns (normals), where one thing stands in front of another (depth), and where one flat colour meets another;
   fainter with distance, the way a hand drawing loses detail toward the horizon */
float edge(vec2 px,float w){vec2 uv=px/res;vec3 n0=texture2D(tN,uv).rgb;float d0=lin(texture2D(tD,uv).r);vec3 a0=sqrt(max(A(px),vec3(0.)));float en=0.,ed=0.,ec=0.;
 for(int i=0;i<8;i++){float a=float(i)*.7854;vec2 o=vec2(cos(a),sin(a))*w;en=max(en,length(texture2D(tN,(px+o)/res).rgb-n0));float d=lin(Dr(px+o));ed=max(ed,abs(d-d0)/max(min(d,d0),.05));
  ec=max(ec,length(sqrt(max(A(px+o),vec3(0.)))-a0));}
 float near=1.-.85*smoothstep(14.,70.,d0);
 return clamp(max(max(smoothstep(.35,.75,en)*near,smoothstep(.04,.12,ed)*(.35+.65*near)),smoothstep(.2,.38,ec)*.85*near),0.,1.);}
float hatch(vec2 p,float ang,float per,float th){vec2 r=vec2(cos(ang),sin(ang));float v=dot(p,r)+(vn(p*.07+tb()*3.1)-.5)*3.;float f=abs(fract(v/per)-.5)*per;return 1.-smoothstep(th*.5,th*.5+.9,f);}
float ruled(vec2 p,float ang,float per,float th){vec2 r=vec2(cos(ang),sin(ang));float f=abs(fract(dot(p,r)/per)-.5)*per;return 1.-smoothstep(th*.5,th*.5+.6,f);}
vec3 sat(vec3 c,float k){float l=lum(c);return clamp(mix(vec3(l),c,k),0.,1.);}
/* the marker doodle's box of felt-tips: the nearest one to each flat colour; anything light stays bare paper */
vec3 pal(vec3 k){if(lum(k)>.7)return vec3(1.);float b=9.,d;vec3 r=vec3(1.);
 d=distance(k,vec3(.72,.74,.78));if(d<b){b=d;r=vec3(.8,.82,.86);}d=distance(k,vec3(.45,.47,.52));if(d<b){b=d;r=vec3(.58,.6,.65);}
 d=distance(k,vec3(.12,.12,.14));if(d<b){b=d;r=vec3(.28,.28,.32);}d=distance(k,vec3(.98,.5,.08));if(d<b){b=d;r=vec3(.98,.5,.08);}
 d=distance(k,vec3(.84,.16,.14));if(d<b){b=d;r=vec3(.84,.16,.14);}d=distance(k,vec3(1.,.85,.12));if(d<b){b=d;r=vec3(1.,.85,.12);}
 d=distance(k,vec3(.2,.55,.26));if(d<b){b=d;r=vec3(.2,.55,.26);}d=distance(k,vec3(.22,.45,.85));if(d<b){b=d;r=vec3(.22,.45,.85);}
 d=distance(k,vec3(.17,.22,.42));if(d<b){b=d;r=vec3(.2,.26,.48);}d=distance(k,vec3(.52,.32,.16));if(d<b){b=d;r=vec3(.55,.34,.17);}
 d=distance(k,vec3(.9,.72,.52));if(d<b){b=d;r=vec3(.9,.72,.52);}return r;}
void main(){vec2 px=gl_FragCoord.xy/dp,pw=wob(px,2.2);vec3 al=flat_(px);float Ln=light(px),d0=lin(Dr(px)),far=smoothstep(20.,95.,d0),pap=fbm(px*.35)*.6+fbm(px*.02)*.4,n1=vn(px*.3+tb()*7.),
 sky=step(.99999,Dr(px)),gnd=1.-sky,sh=(1.-smoothstep(.34,.42,Ln))*gnd,deep=(1.-smoothstep(.14,.2,Ln))*gnd,la=lum(al),
 tone=clamp(1.-la*mix(.5,1.,1.-sh),0.,1.),vy=px.y/res.y;
 vec3 gl=texture2D(tG,px/res).rgb;float gv=clamp(max(gl.r,max(gl.g,gl.b)),0.,1.),gring=smoothstep(.1,.15,gv)-smoothstep(.17,.24,gv);vec3 col;
 if(look<1.5){/* rough pencil: graphite on warm paper, every line drawn twice (one loose, one firmer); hatching for the shadow bands, cross-hatching
   where a dark thing sits in shadow; the sky left as paper; the arc in yellow and orange pencil round a bare white core */
  vec3 paper=vec3(.97,.955,.92)-.05*pap;float e=edge(pw,1.),e2=edge(wob(px,5.)+vec2(1.6,-1.2),1.),g=max(e*(.6+.4*n1),e2*.32*(.4+.6*vn(px*.2+tb()*5.)));
  g=max(g,hatch(pw,.8,6.5,1.2)*sh*.34);g=max(g,hatch(pw,-.75,6.5,1.2)*smoothstep(.45,.65,1.-la)*gnd*.36);g=max(g,hatch(pw,.15,4.,1.)*deep*smoothstep(.4,.6,1.-la)*.44);
  col=mix(paper,vec3(.2,.2,.23),g*(1.-.6*far));
  col=mix(col,vec3(1.,.76,.28),hatch(pw,.3,3.2,1.8)*smoothstep(.04,.3,gv)*.9);col=mix(col,vec3(1.,.99,.94),smoothstep(.5,.8,gv));}
 else if(look<2.5){/* clean ink line art: bright white paper, one even black line, solid blacks where a dark thing sits in shadow, ruled lines
   for the shadows; the arc as one flat spot colour with an ink ring */
  float e=edge(px,1.),ink=smoothstep(.24,.42,e)*(1.-.5*far);ink=max(ink,step(.62,tone)*step(.5,sh)*step(la,.3));ink=max(ink,step(la,.09)*gnd);
  ink=max(ink,ruled(px,.785,5.5,.75)*sh*(1.-far)*.9);ink=max(ink,ruled(px,-.785,5.5,.75)*deep*step(la,.5)*.9);
  col=mix(vec3(1.),vec3(.04,.04,.05),ink);
  col=mix(col,vec3(1.,.84,.18),step(.12,gv));col=mix(col,vec3(1.),step(.55,gv));col=mix(col,vec3(.04),gring);}
 else if(look<3.5){/* comic book: each colour flat in a lit, a shadow and a deep tone, halftone dots in the shadows, thick black outlines, a flat sky
   with dots at the top; the arc as a flat yellow and white burst */
  vec3 k=sat(al,1.3)*(1.-.36*sh-.2*deep);vec2 q=mat2(.707,-.707,.707,.707)*px/5.;float dt=length(fract(q)-.5),r=sqrt(sh*.55+deep*.3)*.5;
  col=mix(k,k*.45,(1.-smoothstep(r-.06,r+.06,dt))*sh);
  vec3 sk=mix(vec3(.55,.8,.98),vec3(.3,.58,.92),vy);float r2=.42*smoothstep(.55,1.,vy);sk=mix(sk,sk*.78,(1.-smoothstep(r2-.06,r2+.06,dt))*step(.01,r2));
  col=mix(col,sk,sky);col=mix(col,mix(sk,col,.4),far*gnd);col=mix(col,vec3(0.),smoothstep(.16,.4,edge(pw,1.9))*(1.-.5*far));
  col=mix(col,vec3(1.,.82,.1),smoothstep(.1,.14,gv));col=mix(col,vec3(1.,1.,.88),smoothstep(.42,.5,gv));col=mix(col,vec3(0.),gring);}
 else if(look<4.5){/* cartoon animation: cel-painted, each colour in a lit and a cool shadow tone, a bright flat sky, thick dark lines in the
   thing's own colour, boiling lines */
  vec3 k=sat(mix(al,vec3(1.),.06),1.45),shd=k*.6*vec3(.8,.86,1.12);col=mix(k,shd,sh);
  vec3 sk=mix(vec3(.62,.84,1.),vec3(.38,.64,.97),vy);col=mix(col,sk,sky);col=mix(col,mix(sk,col,.5),far*gnd);
  col=mix(col,k*.16,smoothstep(.2,.45,edge(pw,2.1))*(1.-.6*far));
  col=mix(col,vec3(1.,.78,.16),smoothstep(.08,.12,gv));col=mix(col,vec3(1.,1.,.92),smoothstep(.38,.46,gv));col=mix(col,vec3(.55,.2,.05),gring);}
 else if(look<5.5){/* watercolour: see-through washes laid over white paper, light colours left as bare paper, the colour bleeding a little
   past each shape, uneven pigment, darker where a wash dries at a shape's edge, a cool second wash for the shadows, a few thin sepia pen
   lines; a soft graded sky; the arc a warm wet bloom with the paper left bare at its core */
  vec3 paper=vec3(.985,.975,.95)-.04*pap;vec2 bl=4.*(vec2(fbm(px*.025),fbm(px*.025+9.))-.5);vec3 a2=flat_(px+bl),pig=sat(a2,1.35);float L2=lum(a2);
  float dens=smoothstep(.1,.8,1.-L2)*(.8+.4*fbm(px*.06+3.))*gnd*(1.-.55*far);
  col=paper*mix(vec3(1.),pig,clamp(dens,0.,1.));col*=1.-.07*vn(px*.8)*dens;
  col*=mix(vec3(1.),vec3(.7,.77,.95),sh*(.65+.35*fbm(px*.04+5.)));
  col*=1.-.22*smoothstep(.25,.6,edge(px+bl*.5,1.5))*gnd;
  vec3 sk=mix(paper,paper*vec3(.66,.8,.97),.6*smoothstep(.3,1.,vy+.15*(fbm(px*.012)-.5)));col=mix(col,sk,sky);
  col=mix(col,vec3(.36,.25,.17),smoothstep(.5,.8,edge(pw,1.))*.4*(1.-.7*far));
  col=mix(col,vec3(1.,.8,.38),smoothstep(.03,.32,gv+.08*(fbm(px*.04)-.5))*.85);col=mix(col,paper,smoothstep(.5,.8,gv));}
 else if(look<6.5){/* charcoal on toned paper: tone from each thing's colour and its shadow, smudged, white chalk for what the sun hits */
  vec3 paper=vec3(.74,.7,.64)-.08*pap;vec2 sp=mat2(.9,.43,-.43,.9)*px;float sm=fbm(vec2(sp.x*.02,sp.y*.15)+tb());
  float t=smoothstep(.3,.85,tone+(sm-.5)*.35)*gnd*(1.-.5*far);col=mix(paper,vec3(.08,.075,.07),t*.92);
  col=mix(col,vec3(.97,.96,.93),smoothstep(.62,.8,Ln)*smoothstep(.62,.85,la)*(1.-sh)*.8*gnd*(.6+.4*sm));
  col=mix(col,vec3(.04),edge(pw,1.)*(.7+.3*sm)*(1.-.5*far));col=mix(col,vec3(1.,.98,.94),smoothstep(.05,.4,gv)*(.65+.35*sm));}
 else if(look<7.5){/* blueprint: white linework on blue with a ruled grid, light hatching in the shadows; the arc in white */
  vec3 bg=vec3(.07,.2,.42)+.03*pap;float gx=min(abs(fract(px.x/24.)-.5),abs(fract(px.y/24.)-.5))*24.,gX=min(abs(fract(px.x/120.)-.5),abs(fract(px.y/120.)-.5))*120.;
  col=bg+vec3(.1,.15,.2)*(1.-smoothstep(0.,1.,gx-11.))*.45+vec3(.12,.18,.25)*(1.-smoothstep(0.,1.3,gX-59.));
  col=mix(col,vec3(.75,.85,1.),hatch(pw,.8,7.,1.)*sh*.4*(1.-far));col=mix(col,vec3(.93,.97,1.),edge(pw,1.));col=mix(col,vec3(1.),smoothstep(.08,.45,gv));}
 else if(look<8.5){/* marker doodle: felt-tip colours on white paper, laid in as streaky strokes that slip past the lines, a second pass of the
   same marker in the shadows, a fat black felt-pen outline, a scribbled sky; the arc a yellow marker blob ringed in orange */
  vec3 paper=vec3(.99,.985,.97);vec2 sp=mat2(.8,.6,-.6,.8)*px;float st=vn(vec2(sp.x*.016,sp.y*.28)+tb()*.7);
  vec3 k=sat(flat_(px+12.*(vec2(vn(px*.008+tb()),vn(px*.008+5.+tb()))-.5)),1.5);float kl=lum(k),lq=kl>.7?1.:kl>.5?.62:kl>.28?.42:.22;
  vec3 q=kl>.7?vec3(1.):clamp(k*(lq/max(kl,.02)),0.,1.);/* the same hue, in one of three marker values; light things stay bare paper */float m=step(.5,length(q-vec3(1.)))*(.8+.2*st)*gnd*(1.-.6*far);
  col=mix(paper,q*(.9+.1*st),m);col=mix(col,col*.72,sh*hatch(pw,.6,7.,4.)*.9);col=mix(col,mix(paper,vec3(.6,.72,.92),.5),sh*(1.-m)*hatch(pw,.6,9.,3.)*.6);
  col=mix(col,vec3(.5,.72,1.),hatch(pw,.25,10.,5.)*sky*smoothstep(.55,.9,vy)*.8);col=mix(col,vec3(.06),smoothstep(.2,.45,edge(pw,1.8))*(1.-.5*far));
  col=mix(col,vec3(1.,.9,.1),smoothstep(.08,.14,gv));col=mix(col,vec3(1.,.55,.08),gring);}
 else if(look<9.5){/* storyboard: three cool-grey marker values from each thing's tone, streaky, black felt-pen lines, white paper, one warm
   accent marker for the arc */
  vec2 sp=mat2(.87,.5,-.5,.87)*px;float streak=vn(vec2(sp.x*.01,sp.y*.35)),v=tone+(streak-.5)*.1;
  float m=(v<.32?0.:v<.52?.22:v<.74?.45:.68)*gnd*(1.-.6*far);col=vec3(1.)-m*vec3(.92,.9,.86);col*=1.-.05*streak*gnd;col=mix(col,vec3(.05),smoothstep(.2,.5,edge(pw,1.))*(1.-.5*far));
  col=mix(col,vec3(1.,.68,.22)*(.92+.08*streak),smoothstep(.06,.18,gv)*.9);col=mix(col,vec3(1.),smoothstep(.5,.7,gv));}
 else if(look<10.5){/* soapstone on steel: white soapstone lines, and chalky strokes where the sun hits, on a dark plate with mill scale,
   grinder scratches and pits */
  vec2 sp=mat2(.98,.17,-.17,.98)*px;float scr=vn(vec2(sp.x*.004,sp.y*1.3)),scr2=vn(vec2(sp.x*.01+40.,sp.y*2.1));
  vec3 st=vec3(.21,.225,.245)+.07*fbm(px*.008+7.)-.05*fbm(px*.05)+.05*(scr-.5)+.03*(scr2-.5);
  st=mix(st,vec3(.13,.11,.1),smoothstep(.55,.75,fbm(px*.012+2.))*.55);st*=1.-.35*step(.93,vn(px*.5+3.));
  float gr=vn(px*.9+tb()*5.),lit=(1.-sh)*smoothstep(.45,.75,la)*gnd*(1.-far),ch=hatch(pw,.6,5.,1.7)*lit*.42;
  ch=max(ch,hatch(pw,-.7,5.,1.7)*lit*smoothstep(.75,.9,Ln)*.4);ch=max(ch,edge(pw,1.2)*(1.-.5*far));
  col=mix(st,vec3(.9,.9,.86),ch*(.5+.5*gr));col=mix(col,vec3(.97,.96,.92),smoothstep(.06,.4,gv)*(.6+.4*gr));}
 else if(look<11.5)col=mix(al,vec3(.6,.8,1.),sky);
 else col=vec3(Ln)*gnd+vec3(.3,.5,.9)*sky;
 gl_FragColor=vec4(col,1.);}`;
function build(){const T=THREE;
 qs=new T.Scene();qc=new T.OrthographicCamera(-1,1,1,-1,0,1);
 quad=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:{tA:{value:null},tN:{value:null},tD:{value:null},tG:{value:null},res:{value:new T.Vector2()},dp:{value:1},time:{value:0},look:{value:L.n},cn:{value:.1},cf:{value:100},boil:{value:L.boil},ls:{value:L.ls}},
  vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:FS,depthTest:false,depthWrite:false}));qs.add(quad)}
function size(){const T=THREE,v=R.getDrawingBufferSize(new T.Vector2());if(v.x===W&&v.y===H)return;W=v.x;H=v.y;
 if(rtA)rtA.dispose();rtA=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType});/* half float: the light term goes past 1 in full sun */
 if(rtG){rtG.depthTexture=null;rtG.dispose()}if(rtN){rtN.depthTexture.dispose();rtN.dispose()}
 rtN=new T.WebGLRenderTarget(W,H);rtN.depthTexture=new T.DepthTexture(W,H);rtN.depthTexture.type=T.UnsignedIntType;
 rtG=new T.WebGLRenderTarget(W,H);rtG.depthTexture=rtN.depthTexture;/* the glow pass tests against the normals pass's depth: the arc stays behind his hood */
 const d=R.getPixelRatio();quad.material.uniforms.dp.value=d;quad.material.uniforms.res.value.set(W/d,H/d)}
// the flat-colour pass: each material's own colour (its texture read from a small mip level, so the photo detail is gone; vertex colours,
// snow tops and the crew's painted-in clothing kept) with the light reaching it, from the material's own lighting with shine and bumps off
/* every texture the material reads (its own and any its custom code adds: the ground's mud, the crew's cloth weave) is read from a small mip
   level; textures without mip levels (shadow maps) aren't changed by that */
const P0=THREE.Material.prototype.onBeforeCompile,BLUR='#if __VERSION__>=300\n#undef texture2D\n#define texture2D(s,u) texture(s,u,LKB)\n#endif\n';
function aMat(m){const T=THREE;if(m._lookA)return m._lookA;const c=m.clone(),ob=m.onBeforeCompile,custom=!!ob&&ob!==P0,k=custom&&m.customProgramCacheKey?m.customProgramCacheKey():'',bias=m.alphaTest>0?'1.0':'7.0';
 if('metalness'in c)c.metalness=0;if('roughness'in c)c.roughness=1;if('envMapIntensity'in c)c.envMapIntensity=.6;
 if(!custom){for(const p of['normalMap','bumpMap','roughnessMap','metalnessMap','displacementMap','clearcoatNormalMap'])if(p in c)c[p]=null}
 c.transparent=false;c.blending=T.NormalBlending;c.depthWrite=true;c.opacity=1;
 c.onBeforeCompile=(sh,r)=>{if(custom)ob.call(c,sh,r);let f=BLUR.replace('LKB',bias)+sh.fragmentShader;
  const lit=f.includes('reflectedLight.directDiffuse');
  f=f.replace('#include <dithering_fragment>','#include <dithering_fragment>\n'+(lit?
   'float lkA=max(dot(diffuseColor.rgb,vec3(.299,.587,.114)),.02);float lkL=dot(reflectedLight.directDiffuse+reflectedLight.indirectDiffuse,vec3(.299,.587,.114))*3.14159/lkA;gl_FragColor=vec4(diffuseColor.rgb,lkL*.5);':
   'gl_FragColor=vec4(diffuseColor.rgb,.5);'));
  sh.fragmentShader=f};
 c.customProgramCacheKey=()=>k+'|lookA'+bias;m._lookA=c;return c}
// the normals pass: plain normal colours; cut-out cards (spruce, the safety fence) keep their cut-out shape, so a tree draws as a tree
const NM={},NRM='gl_FragColor=vec4(normalize(normal)*.5+.5,1.);',FLAT='gl_FragColor=vec4(.5,.5,1.,1.);';
function nMat(m){const T=THREE;if(m.alphaTest>0&&(m.map||m.alphaMap)){if(!m._lookN){const c=m.clone(),ob=m.onBeforeCompile,k=m.customProgramCacheKey?m.customProgramCacheKey():'',lit=m.isMeshStandardMaterial||m.isMeshPhongMaterial;
   c.onBeforeCompile=(sh,r)=>{if(ob)ob.call(c,sh,r);sh.fragmentShader=sh.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\n'+(lit?NRM:FLAT))};c.customProgramCacheKey=()=>k+'|lookN';m._lookN=c}return m._lookN}
 return NM[m.side]||(NM[m.side]=new T.MeshNormalMaterial({side:m.side}))}
const hid=[],swp=[],glo=[],GL=7;
L.apply=function(t){if(!L.n)return;if(!quad)build();size();const T=THREE,u=quad.material.uniforms;
 // no sprites, glows, snow or mostly see-through bits in the solid passes (they'd draw as hard squares); things drawn see-through but
 // mostly solid (your body has fade-able materials) count as solid. In the job views your body is cut down
 // to your gloves (crew.js meCut): the flat-colour pass keeps that cut, the normals pass can't, so your body sits out of the normals pass there
 const me=window.PLAY&&PLAY.me&&PLAY.me.root,meOff=!!(me&&me.visible&&window.__ME_U&&__ME_U.meCut.value>0);
 hid.length=0;swp.length=0;glo.length=0;scene.traverse(o=>{if(!o.visible)return;const m=o.material;if(!m)return;
  if(o.isSprite||o.isPoints||o.isLine||Array.isArray(m)||(m.transparent&&m.opacity<.5)||m.blending===T.AdditiveBlending||m.isShaderMaterial||m.depthWrite===false||m.colorWrite===false){o.visible=false;hid.push(o);if(!Array.isArray(m)&&m.blending===T.AdditiveBlending)glo.push(o);return}
  if(o.isMesh)swp.push(o,m)});
 const bg=scene.background,fog=scene.fog,tm=R.toneMapping,au=R.shadowMap.autoUpdate,cc=R.getClearColor(new T.Color()),ca=R.getClearAlpha(),ac=R.autoClear;
 scene.background=null;scene.fog=null;R.toneMapping=T.NoToneMapping;R.shadowMap.autoUpdate=false;
 for(let i=0;i<swp.length;i+=2)swp[i].material=aMat(swp[i+1]);R.setRenderTarget(rtA);R.setClearColor(0x000000,0);R.clear();R.render(scene,cam);if(meOff)me.visible=false;
 for(let i=0;i<swp.length;i+=2)swp[i].material=nMat(swp[i+1]);R.setRenderTarget(rtN);R.setClearColor(0x8080ff,1);R.clear();R.render(scene,cam);
 for(let i=0;i<swp.length;i+=2)swp[i].material=swp[i+1];
 // the glow pass: only the additive things, on their own layer, depth-tested against the solid scene, onto black
 const lm=cam.layers.mask;R.autoClear=false;for(const o of glo){o.visible=true;o.layers.enable(GL)}cam.layers.set(GL);
 R.setRenderTarget(rtG);R.setClearColor(0x000000,1);R.clear(true,false,false);R.render(scene,cam);cam.layers.mask=lm;for(const o of glo)o.layers.disable(GL);
 R.setClearColor(cc,ca);scene.background=bg;scene.fog=fog;R.toneMapping=tm;R.shadowMap.autoUpdate=au;for(const o of hid)o.visible=true;if(meOff)me.visible=true;R.setRenderTarget(null);
 u.tA.value=rtA.texture;u.tN.value=rtN.texture;u.tD.value=rtN.depthTexture;u.tG.value=rtG.texture;u.time.value=t||0;u.look.value=L.n;u.boil.value=L.boil;u.ls.value=L.ls;u.cn.value=cam.near;u.cf.value=cam.far;
 R.render(qs,qc);R.autoClear=ac};
L.set=n=>{L.n=n};
window.LOOK=L;
})();
