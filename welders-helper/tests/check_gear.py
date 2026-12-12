"""The line-up gear (parts/gear.js): pictures of every tool and of both cage clamps on the joint, and the clamp's fit numbers.

    python -I tests/check_gear.py [--look=1|0] [--out=DIR]

Fit numbers (in the clamp's own frame, measured on the built meshes):
  - locked: every pad face within 1 mm of the pipe, on both rings
  - closed but not locked: the pads stand off the pipe (a few mm)
  - nothing inside the pipe wall anywhere
  - the hinge pin at 6 o'clock, the toggle at 12, and the toggle's crank past centre when the lever's down
Pictures go to concepts/site/out/gear/ (gitignored): tools_<look>.png, clamp_*_<look>.png, sheet_<look>.png.
"""
import functools, http.server, json, pathlib, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent / "concepts"
args = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
LOOK = args.get("look", "1")
OUT = pathlib.Path(args.get("out", ROOT / "site" / "out" / "gear")); OUT.mkdir(parents=True, exist_ok=True)

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(ROOT))); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()

DRAW = "(()=>{if(window.LOOK&&LOOK.n)LOOK.apply(0);else if(typeof comp!=='undefined'&&comp)comp.render();else R.render(scene,cam);return 1})()"
SETUP = """(()=>{const T=THREE;window.__GT={};
 if(window.__F&&__F.clamp&&__F.clamp())__F.clamp().visible=false;/* the old chain clamp, out of the way */
 for(const k of['tack','notack']){const c=GEAR.cage(k);c.root.position.set(0,PY,0);c.root.visible=false;scene.add(c.root);__GT[k]=c}
 const tools={drill:GEAR.drillHammer(),peen:GEAR.ballPeen(),chip:GEAR.chipHammer(),spacing:GEAR.spacingWedge(),hilo:GEAR.hiloWedge(),jack:GEAR.jackWedge()};
 for(const k in tools){tools[k].visible=false;scene.add(tools[k])}__GT.tools=tools;
 /* hide the page's own panels so the pictures are just the scene */
 for(const e of document.body.children){if(!e.querySelector||e.tagName==='CANVAS'||e.querySelector('canvas'))continue;e.style.visibility='hidden'}
 return Object.keys(tools).length})()"""
FIT = """(()=>{const T=THREE,out={};
 for(const k of['tack','notack']){const c=__GT[k],D=GEAR.dims,r=v=>Math.hypot(v.x,v.y),o={};
  c.set(0,1);let pd=0;for(const z of[-D.ZR,D.ZR])for(const v of c.padFaces(z))pd=Math.max(pd,Math.abs(r(v)-PR));o.padOffLocked_mm=+(pd*1000).toFixed(2);
  c.set(0,0);let pl=1;for(const v of c.padFaces(D.ZR))pl=Math.min(pl,r(v)-PR);o.padOffLoose_min_mm=+(pl*1000).toFixed(1);
  c.set(0,1);c.root.updateMatrixWorld(true);let minR=9,meshes=0,tris=0;const inv=new T.Matrix4().copy(c.root.matrixWorld).invert(),v=new T.Vector3(),m=new T.Matrix4();
  c.root.traverse(x=>{if(!x.isMesh)return;meshes++;const p=x.geometry.attributes.position;tris+=p.count/3;m.multiplyMatrices(inv,x.matrixWorld);
   for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(m);if(Math.abs(v.z)<.2)minR=Math.min(minR,Math.hypot(v.x,v.y))}});
  o.insidePipe_mm=+((PR-minR)*1000).toFixed(2);o.meshes=meshes;o.triangles=tris;
  const s=c.spots();o.hinge=[+s.hinge.x.toFixed(3),+s.hinge.y.toFixed(3)];o.toggle=[+s.toggle.x.toFixed(3),+s.toggle.y.toFixed(3)];
  o.leverEndLocked=[+s.leverEnd.x.toFixed(3),+s.leverEnd.y.toFixed(3)];c.set(0,0);const s0=c.spots();o.leverEndUp=[+s0.leverEnd.x.toFixed(3),+s0.leverEnd.y.toFixed(3)];
  /* past centre: the crank's angle relative to the line from the lever pin to the link's far pin, with the lever down and a little short of down */
  /* the crank (lever pin to link pin) against the line running on from the link's far pin through the lever pin: below it (negative) = past centre */
  const ang=l=>{c.set(0,l);const sp=c.spots(),A=sp.leverPivot,B=sp.toggle,K=sp.crank;let d=Math.atan2(K.y-A.y,K.x-A.x)-Math.atan2(A.y-B.y,A.x-B.x);d=Math.atan2(Math.sin(d),Math.cos(d));return d*180/Math.PI};o.crankPastCentre_deg_locked=+ang(1).toFixed(1);o.crankPastCentre_deg_at90=+ang(.9).toFixed(1);
  c.set(0,1);out[k]=o}return out})()"""
def place_cam(pg, pos, look, fov=50):
    pg.evaluate("""([p,l,f])=>{cam.position.set(p[0],p[1],p[2]);cam.lookAt(l[0],l[1],l[2]);cam.fov=f;cam.updateProjectionMatrix();cam.updateMatrixWorld()}""", [pos, look, fov])
def shot(pg, name):
    pg.evaluate(DRAW); time.sleep(.2); pg.evaluate(DRAW)
    pg.screenshot(path=str(OUT / f"{name}_look{LOOK}.png")); return OUT / f"{name}_look{LOOK}.png"

with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 800, "height": 600}); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=0&seed=3&shift=day&look={LOOK}&at=preheat", timeout=300000)
    pg.wait_for_function("window.ready===true", timeout=600000)
    pg.evaluate("document.querySelector('#uiTitle .uiB.main')&&document.querySelector('#uiTitle .uiB.main').click()"); pg.evaluate("tick(.05,30,false)&&0")
    n = pg.evaluate(SETUP)
    fit = pg.evaluate(FIT)
    pics = []
    # the tools, floating in front of the camera: the three hammers side on, then the three wedges turned to show their taper
    place_cam(pg, [1.35, .66 + .25, 1.1], [0.0, .66 + .25, -2.0], 45)
    LAY = """([list,dist])=>{const T=THREE,f=new T.Vector3(),r=new T.Vector3(),u=new T.Vector3();cam.getWorldDirection(f);r.crossVectors(f,cam.up).normalize();u.crossVectors(r,f).normalize();
     for(const k in __GT.tools)__GT.tools[k].visible=false;
     for(const[k,x,y,ry,rx]of list){const o=__GT.tools[k];o.visible=true;o.quaternion.copy(cam.quaternion);o.rotateY(ry);o.rotateX(rx);
      o.position.copy(cam.position).addScaledVector(f,dist).addScaledVector(r,x).addScaledVector(u,y)}}"""
    pg.evaluate(LAY, [[["drill", -.17, .12, -.5, .2], ["peen", 0, .12, -.5, .2], ["chip", .17, .12, -.5, .2]], .55]); pics.append(shot(pg, "hammers"))
    pg.evaluate(LAY, [[["spacing", -.075, -.08, -1.15, .15], ["hilo", 0, -.08, -1.15, .15], ["jack", .08, -.1, -.6, .15]], .34]); pics.append(shot(pg, "wedges"))
    pg.evaluate("()=>{for(const k in __GT.tools)__GT.tools[k].visible=false}")
    for kind in ("tack", "notack"):
        pg.evaluate(f"()=>{{__GT.tack.root.visible=__GT.notack.root.visible=false;__GT['{kind}'].root.visible=true;__GT['{kind}'].set(0,1)}}")
        place_cam(pg, [.62, .66 + .42, .58], [0, .66 + .02, 0], 45); pics.append(shot(pg, f"clamp_{kind}_locked"))
        place_cam(pg, [.1, .66 + .62, .52], [0, .66 + .12, 0], 45); pics.append(shot(pg, f"clamp_{kind}_top"))
        pg.evaluate(f"()=>__GT['{kind}'].set(0,0)"); pics.append(shot(pg, f"clamp_{kind}_leverup"))
        pg.evaluate(f"()=>__GT['{kind}'].set(1,0)"); place_cam(pg, [.75, .66 + .1, .45], [0, .66 - .05, 0], 50); pics.append(shot(pg, f"clamp_{kind}_open"))
        place_cam(pg, [.55, .66 - .42, .38], [0, .66 - .2, 0], 50); pg.evaluate(f"()=>__GT['{kind}'].set(0,1)"); pics.append(shot(pg, f"clamp_{kind}_hinge"))
    b.close()
srv.shutdown()
from PIL import Image
ims = [Image.open(x).convert("RGB") for x in pics]
W, H = 400, 300; cols = 4; rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (W * cols, H * rows), (20, 20, 20))
for i, im in enumerate(ims): im.thumbnail((W, H)); sheet.paste(im, ((i % cols) * W, (i // cols) * H))
sheet.save(OUT / f"sheet_look{LOOK}.png")
print(json.dumps(fit, indent=1))
bad = []
for k, o in fit.items():
    if o["padOffLocked_mm"] > 1: bad.append(f"{k}: locked pads {o['padOffLocked_mm']} mm off the pipe")
    if o["padOffLoose_min_mm"] < 1: bad.append(f"{k}: pads don't stand off when unlocked ({o['padOffLoose_min_mm']} mm)")
    if o["insidePipe_mm"] > .6: bad.append(f"{k}: something {o['insidePipe_mm']} mm inside the pipe")
    if not (o["hinge"][1] < 0 and abs(o["hinge"][0]) < .002): bad.append(f"{k}: hinge not at 6 ({o['hinge']})")
    if not (o["toggle"][1] > 0): bad.append(f"{k}: toggle not at the top ({o['toggle']})")
    if not (o["crankPastCentre_deg_locked"] < 0 < o["crankPastCentre_deg_at90"]): bad.append(f"{k}: toggle not over centre ({o['crankPastCentre_deg_locked']}, {o['crankPastCentre_deg_at90']})")
for e in errs: bad.append("console: " + e[:200])
print("pictures:", OUT)
for x in bad: print("FAIL", x)
print("PASS" if not bad else "FAIL")
sys.exit(1 if bad else 0)
