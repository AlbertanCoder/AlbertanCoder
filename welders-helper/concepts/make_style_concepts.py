"""The 10 drawn-style concepts for Shad (2026-12-11 night): the same scene in each style, as a short looping clip, all on one page.
Scene (his answers): day shift, a three-quarter view; Griff squatting at 9 o'clock on the far side of the joint (the clamp is off by then),
his corrected pose set by hand for this scene only (back straighter so his hood sits beside the joint looking at the arc, his free hand
steadying his stinger wrist, the rod dragging), you (the helper) across the pipe, the pipe running off, the crew and trucks behind.
The game itself is not changed: the scene is held here from outside, and the styles are parts/looks.js, only on with ?look=N.
Each clip: 3.5 s at 20 frames a second (arc flicker, sparks, the drawn lines boiling), the last half second blended into the first so
it loops clean; ffmpeg makes an MP4 that plays on a phone.
Usage (from welders-helper/): python -I concepts/make_style_concepts.py [--only=1,5] [--w=720] -> concepts/site/out/style_concepts/"""
import functools, http.server, json, pathlib, shutil, socketserver, subprocess, sys, threading, time
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent; OUT = ROOT / "site" / "out" / "style_concepts"; OUT.mkdir(parents=True, exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
W = int(opt.get("w", 720)); H = W * 16 // 9; ONLY = [int(x) for x in opt.get("only", "1,2,3,4,5,6,7,8,9,10").split(",")]
STILL = "--stills" in sys.argv
FPS, LOOP, XF = 20, 70, 10  # frames a second, frames in the loop, frames blended across the seam
STYLES = {1: ("Rough pencil sketch", "Graphite on warm paper, every line drawn twice, hatching for the shadows.", 8),
          2: ("Clean ink line art", "One even black line on white, solid blacks, ruled half-tones, the arc in one spot colour.", 0),
          3: ("Comic book", "Flat colours, thick black outlines, halftone dots in the shadows.", 0),
          4: ("Cartoon animation", "Cel-painted: a lit and a shadow tone for each colour, bright flat sky, lines that boil.", 12),
          5: ("Watercolour", "See-through washes on white paper, bare paper for the snow, a cool wash for the shadows, a little sepia pen.", 6),
          6: ("Charcoal", "Smudged charcoal on toned paper, white chalk for the lights.", 8),
          7: ("Blueprint", "White linework on blueprint blue with a ruled grid.", 0),
          8: ("Marker doodle", "Felt-tip markers on white paper, colour slipping past a fat black outline.", 8),
          9: ("Storyboard", "Cool-grey markers and black felt pen, one warm marker for the arc.", 6),
          10: ("Soapstone on steel", "The wild card: white soapstone on a scuffed steel plate, the way welders mark pipe.", 6)}
SCENE = dict(cp=[-2.4, 1.75, 2.6], cl=[-0.15, 0.62, -0.35], fov=42, me=[0.45, -1.05], ml=[0.0, 0.0], lean=-0.2, drop=0.0, wl=0.2, lo=[0, -0.035, 0])
HOOK = r"""window.__CS={on:false};STEPS.push(function(dt){const c=__CS;if(!c.on)return;const G=__W.G,T=THREE,V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),g=CREW_S.byId.griff;
 G.u=c.u;G.rodT=c.rodT;G.rodCalled=true;/* hold the arc where it is: the clip loops */
 const hr=g.bones.hand_r.getWorldPosition(V()),la=g.bones.lowerarm_r.getWorldPosition(V());g.reach('l',hr.clone().lerp(la,c.wl).add(V(...c.lo)));/* his free hand steadies his stinger wrist */
 g.lean&&g.lean(c.lean);g.drop&&g.drop(c.drop);/* back straighter: his hood beside the joint, looking in */
 if(PLAY.tool&&!PLAY.tool.__stand){Object.defineProperty(PLAY.tool,'crouch',{get(){return false},set(){},configurable:true});PLAY.tool.__stand=1}/* you stand across the pipe to watch (weld.js puts you back on your hunkers every frame) */const me=PLAY.me;me.root.position.set(c.me[0],0,c.me[1]);me.root.rotation.y=Math.atan2(c.ml[0]-c.me[0],c.ml[1]-c.me[1]);me.bones.Head.scale.setScalar(1);__ME_U.meCut.value=0;
 cam.fov=c.fov;cam.updateProjectionMatrix();cam.position.set(...c.cp);cam.lookAt(...c.cl);cam.updateMatrixWorld();
 for(const k in CREW_S.byId){if(k==='griff'||k==='helper')continue;const r=CREW_S.byId[k].root;r.visible=Math.hypot(r.position.x-c.cp[0],r.position.z-c.cp[2])>2.8}/* nobody wanders into the lens */})"""
def slug(n): return f"{n:02d}_" + STYLES[n][0].lower().replace(" ", "_")
def write_page():  # one clip per screen, swiped sideways on a phone, numbered and named; chips jump to a number
    slides = "".join(f"""<section class="s" id="s{n}" data-n="{n}"><div class="h"><span class="n">{n}</span><div><h2>{STYLES[n][0]}</h2><p>{STYLES[n][1]}</p></div></div>
<video src="{slug(n)}.mp4" poster="{slug(n)}.jpg" muted loop playsinline preload="metadata"></video></section>""" for n in sorted(STYLES))
    chips = "".join(f'<a href="#s{n}" data-n="{n}">{n}</a>' for n in sorted(STYLES))
    (OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Welder's Helper drawing styles</title>
<meta name="claude:search" content="Ten numbered drawing-style concepts for a pipeline welding game, each a short looping clip of the same moment: a welder squatting at a pipe joint with the arc lit, his helper across the pipe, snow and trucks behind. Swipe sideways through rough pencil, ink line art, comic, cartoon, watercolour, charcoal, blueprint, marker doodle, storyboard and soapstone on steel, then pick a number. A style picker or look book.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Saira+Condensed:wght@600;800&family=Saira:wght@400;600&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f4f1ea,#15171a);--ink:light-dark(#16181b,#f1f0ec);--mut:light-dark(#4d5157,#b9bcc2);--hv:#ff5a0a;--card:light-dark(#ffffff,#202328)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Saira,system-ui,sans-serif;overflow-x:clip}}
header{{background:var(--hv);color:#111;padding:16px 16px 12px}}h1{{font:800 34px/1.05 "Saira Condensed",sans-serif;margin:0 0 4px}}header p{{margin:0;font-size:15px;max-width:60ch}}
nav{{position:sticky;top:0;z-index:2;display:flex;gap:6px;overflow-x:auto;padding:8px 12px;background:var(--bg);border-bottom:1px solid light-dark(#ddd6c8,#2b2f35)}}
nav a{{flex:none;width:44px;height:44px;border-radius:10px;display:grid;place-items:center;background:var(--card);color:var(--ink);text-decoration:none;font:800 20px "Saira Condensed",sans-serif}}
nav a.on{{background:var(--hv);color:#111}}
.track{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}}.track::-webkit-scrollbar{{display:none}}
.s{{flex:0 0 100%;scroll-snap-align:center;padding:12px 14px 6px;display:flex;flex-direction:column;align-items:center}}
.h{{display:flex;gap:12px;align-items:flex-start;width:100%;max-width:520px;margin-bottom:10px}}
.n{{flex:none;width:48px;height:48px;border-radius:10px;background:var(--hv);color:#111;display:grid;place-items:center;font:800 28px "Saira Condensed",sans-serif}}
h2{{font:800 24px/1.05 "Saira Condensed",sans-serif;margin:2px 0 3px}}.h p{{margin:0;color:var(--mut);font-size:14px}}
video{{display:block;height:min(calc(100svh - 230px),920px);max-width:100%;aspect-ratio:9/16;border-radius:12px;background:#000;object-fit:contain}}
.bar{{display:flex;justify-content:center;gap:10px;padding:8px 0 22px}}.bar button{{min-width:120px;height:46px;border:0;border-radius:10px;background:var(--card);color:var(--ink);font:600 16px Saira,sans-serif;cursor:pointer}}
.bar button:focus-visible,nav a:focus-visible{{outline:3px solid var(--hv);outline-offset:2px}}
@media (prefers-reduced-motion:reduce){{.track{{scroll-behavior:auto}}}}
</style></head><body>
<header><h1>Pick a drawing style</h1><p>Round 3: each one is now drawn from clean flat colours and shadow shapes, not laid over the 3D picture like a filter. The same moment in all ten: Griff squatting on the root at 9 o'clock with his fixed pose, you across the pipe, day shift. Swipe sideways, then tell me the number.</p></header>
<nav id="chips">{chips}</nav><div class="track" id="track">{slides}</div>
<div class="bar"><button id="prev" type="button">Previous</button><button id="next" type="button">Next</button></div>
<script>{{
const tr=document.getElementById('track'),ss=[...tr.children],cs=[...document.querySelectorAll('#chips a')];let cur=0;
function go(i){{i=Math.max(0,Math.min(ss.length-1,i));ss[i].scrollIntoView({{behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',inline:'center',block:'nearest'}})}}
function show(i){{cur=i;cs.forEach((c,k)=>c.classList.toggle('on',k===i));cs[i].scrollIntoView({{inline:'nearest',block:'nearest'}});
 ss.forEach((s,k)=>{{const v=s.querySelector('video');if(k===i){{const p=v.play();if(p)p.catch(()=>{{}})}}else v.pause()}});if(location.hash!=='#s'+(i+1))history.replaceState(null,'','#s'+(i+1))}}
const io=new IntersectionObserver(es=>{{for(const e of es)if(e.isIntersecting&&e.intersectionRatio>.6)show(ss.indexOf(e.target))}},{{root:tr,threshold:[.6]}});ss.forEach(s=>io.observe(s));
cs.forEach((c,k)=>c.addEventListener('click',e=>{{e.preventDefault();go(k)}}));
document.getElementById('prev').addEventListener('click',()=>go(cur-1));document.getElementById('next').addEventListener('click',()=>go(cur+1));
addEventListener('keydown',e=>{{if(e.key==='ArrowLeft')go(cur-1);if(e.key==='ArrowRight')go(cur+1)}});
const h=/^#s(\\d+)$/.exec(location.hash);if(h)setTimeout(()=>go(+h[1]-1),50);else show(0);
}}</script></body></html>""", encoding="utf-8")
    print("page:", OUT / "index.html")
if "--page" in sys.argv: write_page(); sys.exit(0)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
lock = ROOT / "site" / "out" / ".render.lock"
while True:
    try: lock.mkdir(); break
    except FileExistsError:
        if time.time() - lock.stat().st_mtime > 900: lock.rmdir()
        else: time.sleep(2)
FF = shutil.which("ffmpeg"); errs = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = b.new_context(viewport={"width": W, "height": H}).new_page()
        pg.on("console", lambda m: m.type == "error" and errs.append(m.text)); pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=3&at=root&shift=day&look=1"); pg.wait_for_function("window.ready===true", timeout=300000); E = pg.evaluate
        pg.locator("#uiTitle .uiB.main").click(); E("tick(.05,40,false)&&0"); E("__P.put(.85,-.55,Math.PI/2)"); E("tick(.05,40,false)&&0"); E("__P.act()"); E("tick(.05,20,false)&&0"); E("__W.G.bot=1")
        E(HOOK)
        for i in range(6000):  # Griff's root, played by the test helper, up to 9 o'clock on the far side
            E("tick(.05,2,false)&&0")
            if E("__W.G.ph==='weld'&&__W.G.side===2&&Math.abs(WELD.phAt(2,__W.G.u))>=1.45"): break
        u, rt = E("[__W.G.u,__W.G.rodT]")
        E("document.body.style.visibility='hidden';R.domElement.style.visibility='visible'")
        E(f"__CS={json.dumps(dict(SCENE, on=True, u=u, rodT=rt))};LOOK.set(0)"); E("tick(.05,60,false)&&0")
        for n in ONLY:
            if STILL:  # one frame per look, for tuning; 11 = the flat colours, 12 = the light
                (OUT / "stills").mkdir(exist_ok=True); E(f"LOOK.set({n});LOOK.boil=0;LOOK.ls={opt.get('ls', .3)}"); E("tick(.05,4,true)&&0")
                pg.screenshot(path=str(OUT / "stills" / f"{n:02d}.png")); print("still", n, flush=True); continue
            name, _, boil = STYLES[n]; tmp = OUT / f"_f{n}"; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir()
            E(f"LOOK.set({n});LOOK.boil={boil}"); E("tick(.05,10,false)&&0")
            for f in range(LOOP + XF):
                E("tick(.05,1,true)&&0"); pg.screenshot(path=str(tmp / f"{f:03d}.png"))
            fr = [Image.open(tmp / f"{f:03d}.png").convert("RGB") for f in range(LOOP + XF)]
            for i in range(XF): fr[i] = Image.blend(fr[LOOP + i], fr[i], (i + .5) / XF)  # the seam: the run's tail fades into its start
            for i in range(LOOP): fr[i].save(tmp / f"o{i:03d}.png")
            sl = slug(n)
            fr[0].save(OUT / f"{sl}.jpg", quality=85)
            subprocess.run([FF, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "o%03d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "24",
                            "-preset", "slow", "-movflags", "+faststart", "-an", str(OUT / f"{sl}.mp4")], check=True)
            shutil.rmtree(tmp); print(f"{n:>2} {name}: {(OUT / f'{sl}.mp4').stat().st_size // 1024} KB", flush=True)
        b.close()
finally:
    lock.rmdir(); srv.shutdown()
print("console errors:", errs[:3])
if not STILL: write_page()
