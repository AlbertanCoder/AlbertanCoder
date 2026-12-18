# The playtest plan's checks (PLAN.md, "How each stage gets proved"). So far: keyhole and angle.
#   python tests/check_playtest.py [--pc] [--first] [--only=keyhole,angle]
# keyhole: the drawn rod hides no more than 10% of the keyhole at six spots down each side of the root.
# angle:   the drawn rod's lay toward travel is within 2 degrees of the angle you're judged on (RODPAD.ang).
# droplet: a bead on the rod tip that swells and drops 10 to 30 times a second, .3 to 1.4 mm across the half, drawn while the arc is on.
#          Eight frames in a row around the tip: concepts/site/out/playtest/<pc|phone>_droplet.png
# Phone size with a finger by default, --pc for 1920 x 1080 with a mouse. Pictures: concepts/site/out/playtest/
import sys, json, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
PC = "--pc" in sys.argv; ONLY = next((a[7:].split(",") for a in sys.argv if a.startswith("--only=")), ["keyhole", "angle", "droplet"]); OUT = P / "concepts/site/out/playtest"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
JS="""(()=>{const M=HOOD.M,C=window.__HC,V=THREE.Vector3,G=WELD.G;if(!C)return null;const w=innerWidth,h=innerHeight,pr=v=>{const q=v.clone().project(C);return[(q.x+1)/2*w,(1-q.y)/2*h]};
const k=M.pud.material.uniforms.uKH.value,o=M.pud.position,X=new V(1,0,0).applyQuaternion(M.pud.quaternion),T=new V(0,1,0).applyQuaternion(M.pud.quaternion),N=new V(0,0,1).applyQuaternion(M.pud.quaternion);
const y0=.0031+.8*k,hc=o.clone().addScaledVector(T,y0),R=M.rod[0],d=new V(0,1,0).applyQuaternion(R.quaternion),a=R.position.clone(),b=a.clone().addScaledVector(d,R.scale.y);
const pa=pr(a),pb=pr(b),ph=pr(hc),rad=Math.hypot(pr(hc.clone().addScaledVector(X,k))[0]-ph[0],pr(hc.clone().addScaledVector(X,k))[1]-ph[1]);
const camX=new V().setFromMatrixColumn(C.matrixWorld,0),hw=Math.hypot(pr(a.clone().addScaledVector(camX,.0028))[0]-pa[0],0);const dx=pb[0]-pa[0],dy=pb[1]-pa[1],L=Math.hypot(dx,dy);
let hid=0,n=0;for(let i=0;i<40;i++)for(let j=0;j<40;j++){const u=(i+.5)/20-1,v=(j+.5)/20-1;if(u*u+v*v>1)continue;n++;const p=pr(hc.clone().addScaledVector(X,u*k).addScaledVector(T,v*k));const s=((p[0]-pa[0])*dx+(p[1]-pa[1])*dy)/L,t=Math.abs((p[0]-pa[0])*dy-(p[1]-pa[1])*dx)/L;if(s>0&&s<L&&t<hw)hid++}
const pt=pr(o.clone().addScaledVector(T,.01)),po=pr(o),deg=r=>+(r*180/Math.PI).toFixed(1);
return{clock:+(RUNROD.hrs?RUNROD.hrs(G.u):Math.abs(WELD.phAt(G.side,G.u))*6/Math.PI).toFixed(2),side:G.side,holeR_mm:+(k*1000).toFixed(2),holeR_px:+rad.toFixed(1),rodHalf_px:+hw.toFixed(1),holeHiddenByRod:+(hid/n).toFixed(2),
 padAngle:+RODPAD.ang.toFixed(1),push:+RODPAD.push.toFixed(2),drawnLeanToTravel:deg(Math.atan2(d.dot(T),d.dot(N))),drawnLeanSideways:deg(Math.atan2(d.dot(X),d.dot(N))),drawnFromStraightIn:deg(Math.acos(d.dot(N))),rodOnScreen_clockwiseFromUp:deg(Math.atan2(dx,-dy)),travelOnScreen:deg(Math.atan2(pt[0]-po[0],-(pt[1]-po[1]))),viewFromStraightOn:deg(Math.acos(new V().setFromMatrixColumn(C.matrixWorld,2).dot(N))),tip:pa.map(Math.round),hole:ph.map(Math.round),rodLen_mm:Math.round(G.rodLen*1000)}})()"""
SPOTS = [(s, c) for s in (1, 2) for c in (.5, 1.5, 3, 4.5, 5.2, 5.75)]
if "--first" in sys.argv: SPOTS = SPOTS[:3]  # a quick look at the top of the first side
res = []; errs = []; DROP = None
def droplet(ev, pg, r):
    from PIL import Image; import io
    n0 = ev("HOOD.BD.n"); rs = []; vis = 0; x, y = r["tip"]; k = 2 if not PC else 1; fr = []
    for i in range(120):
        ev("tick(1/60,1,%s)&&0" % ("true" if i < 8 else "false")); rs.append(ev("HOOD.BD.r*1000")); vis += bool(ev("HOOD.M.bd.visible")) if i < 8 else 0
        if i < 8: im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); fr.append(im.crop((int(x * k) - 90, int(y * k) - 70, int(x * k) + 90, int(y * k) + 70)).resize((720, 560), Image.LANCZOS))
    sh = Image.new("RGB", (720 * 4, 560 * 2))
    for i, im in enumerate(fr): sh.paste(im, ((i % 4) * 720, (i // 4) * 560))
    sh.save(OUT / f"{'pc' if PC else 'phone'}_droplet.png"); return {"rate": (ev("HOOD.BD.n") - n0) / 2, "rmin": min(rs), "rmax": max(rs), "drawn": vis}
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}) if PC else b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, has_touch=True, is_mobile=True)
    cdn_cache.use(ctx); pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice"); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);0"); m = pg.locator("#uiTitle .uiB.main"); m.click() if PC else m.tap(); want = list(SPOTS); t0 = time.time(); seen = False
    while want and time.time() - t0 < 420:
        j, arc, side, c, rt = ev("[tick(.05,3,false)&&WELDSIM.cur()||'film',WELD.arcOn()&&!(WELD.G.top>0),WELD.G.side,Math.abs(WELD.phAt(WELD.G.side||1,WELD.G.u))*6/Math.PI,WELD.G.rodT]")
        if j != "root":
            if seen: break
            continue
        seen = True
        while want and (side > want[0][0] or (side == want[0][0] and c > want[0][1] + .6)): res.append({"tag": "s%d_%s" % want.pop(0), "missed": True})
        if not want or not arc or rt < 1.2 or side != want[0][0] or c < want[0][1]: continue
        s, cw = want.pop(0); ev("HOOD.M.pud&&(HOOD.M.pud.onBeforeRender=(r,s,c)=>{window.__HC=c});tick(1/60,20,true);0"); r = ev(JS); r["tag"] = f"s{s}_{cw}"; res.append(r); pg.screenshot(path=str(OUT / f"{'pc' if PC else 'phone'}_{r['tag']}.png"))
        if "droplet" in ONLY and DROP is None: DROP = droplet(ev, pg, r)
    b.close()
bad = 0
for r in res:
    if r.get("missed"): print(f"{r['tag']:9} MISSED (no arc there)"); bad += 1; continue
    k = r["holeHiddenByRod"] <= .10; a = abs(r["drawnLeanToTravel"] - r["padAngle"]) <= 2; ok = (k or "keyhole" not in ONLY) and (a or "angle" not in ONLY); bad += not ok
    print(f"{r['tag']:9} {'ok  ' if ok else 'FAIL'} keyhole hidden {r['holeHiddenByRod']*100:3.0f}%   judged {r['padAngle']:5.1f}  drawn {r['drawnLeanToTravel']:5.1f}   lean {abs(r['drawnLeanSideways']):4.1f}   rod left {r['rodLen_mm']} mm   hole {r['holeR_mm']} mm")
for w in want: print("s%d_%s   NOT REACHED" % w); bad += 1
if "droplet" in ONLY:
    d = DROP or {"rate": 0, "rmin": 0, "rmax": 0, "drawn": 0}; ok = 10 <= d["rate"] <= 30 and d["rmin"] >= .3 and d["rmax"] <= 1.4 and d["drawn"] == 8; bad += not ok
    print(f"droplet   {'ok  ' if ok else 'FAIL'} {d['rate']:.1f} drops a second, {d['rmin']:.2f} to {d['rmax']:.2f} mm, drawn in {d['drawn']} of 8 frames")
print("page errors:", errs[:3] if errs else "none"); print("PASS" if not bad and not errs else f"FAIL ({bad} spots)"); sys.exit(1 if bad or errs else 0)
