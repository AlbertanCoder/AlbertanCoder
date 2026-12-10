"""Playable joint, step 2: buffing the bevel. Loads concepts/site/play.html with ?manual (the test steps the world itself), walks up to
the open pipe end, takes the grinder, circles a thumb (the mouse) round the end and checks the steel comes clean all the way round,
that Griff passes it, that sitting on one spot rounds the land at the right clock position, and that there are no errors.
Usage (from welders-helper/): python -I tests/check_play_buff.py [--size=1280x720]  -> pictures in concepts/site/out/play_buff_*.png"""
import sys, pathlib, threading, functools, http.server, socketserver, time, math, io
from playwright.sync_api import sync_playwright
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; out = root / "site" / "out"; out.mkdir(exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--")); W, H = map(int, opt.get("size", "1280x720").split("x"))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
lock = out / ".render.lock"
while True:
    try: lock.mkdir(); break
    except FileExistsError:
        if time.time() - lock.stat().st_mtime > 300: lock.rmdir()
        else: time.sleep(2)
fails = []; errs = []
def ok(c, msg): print(("ok  " if c else "FAIL"), msg); c or fails.append(msg)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.goto(f"http://127.0.0.1:{port}/site/play.html?manual=1")
        pg.wait_for_function("window.ready===true", timeout=240000); pg.wait_for_function("__B.ready()", timeout=60000)
        T = lambda n, dt=.05: pg.evaluate(f"tick({dt},{n})&&0")
        shot = lambda name: pg.screenshot(path=str(out / f"play_buff_{name}_{W}x{H}.png"))
        T(10)
        g = pg.evaluate("(()=>{const p=CREW_S.byId.griff.root.position;return[p.x,p.z]})()")
        ok(abs(g[0]-2.55) < .1 and abs(g[1]-2.35) < .1, f"Griff waits outside the door, not at the joint ({g[0]:.2f},{g[1]:.2f})")
        ok(pg.evaluate("ARC_SPR[0].material.color.r") == 0, "no arc yet")
        pg.evaluate("__P.put(.85,-.95,Math.PI);__P.S.pitch=-.35"); T(30)
        ok(pg.evaluate("__P.cur()") == "Buff the bevel", "context button offers to buff the bevel at the open end")
        shot("walkup")
        pg.evaluate("__P.act()"); T(20)
        ok(pg.evaluate("!!PLAY.tool"), "the grinder is in your hands")
        shot("view")
        c = pg.evaluate("(()=>{const v=new THREE.Vector3(0,PY,0).project(cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]})()")
        rr = min(W, H) * .3
        def at(a, k=1): return c[0] + rr*k*math.cos(a), c[1] - rr*k*math.sin(a)  # k<1: on the pipe end itself, where the disc goes where you point
        # circle the thumb counter-clockwise at about 2 rad/s
        a = 0.0; pg.mouse.move(*at(a)); pg.mouse.down(); T(4)
        for i in range(32): a += .1; pg.mouse.move(*at(a)); T(1)
        shot("grinding")
        half = pg.evaluate("__B.G.pct")
        for i in range(480):
            a += .1; pg.mouse.move(*at(a)); T(1)
            if i % 40 == 39 and pg.evaluate("__B.G.pct") > .998: break
        pg.mouse.up()
        pct = pg.evaluate("__B.G.pct"); ok(0 < half < .5 and pct > .99, f"steel comes clean as you circle ({half*100:.0f}% after a quarter turn, {pct*100:.0f}% at the end)")
        T(60)
        r = pg.evaluate("PLAY.job.buff")
        ok(bool(r) and r["clean"] >= 99 and not r["misses"] and not r["flats"], f"Griff passes it: {r and r['line']}")
        ok(pg.evaluate("PLAY.tool===null&&PLAY.me.root.visible"), "you get your hands back and can walk again")
        T(10); shot("done")
        # sit on 3 o'clock (screen right) after it's clean: it should heat up there and round the land
        ok(pg.evaluate("__P.cur()") == "Signal the joint in", "once Griff passes it, the next job is signalling the joint in")
        pg.evaluate("__B.enter()"); T(20)
        ok(pg.evaluate("__B.G.pct") == 0, "buff it again starts from a dirty end")
        a = 0.0; pg.mouse.move(*at(a, .5)); pg.mouse.down(); T(4)
        for i in range(160):
            a = .35*math.sin(i*.25); pg.mouse.move(*at(a, .5)); T(1)
        pg.mouse.move(*at(0, .5)); T(80)
        shot("hot")
        pg.mouse.up(); T(30)
        ok(pg.evaluate("__B.G.warned"), "Griff warns you to keep it moving")
        u3, want = pg.evaluate("[__B.uvAt(-Math.PI/2),__B.uOf(-Math.PI/2)]")
        ok(u3 is not None and min(abs(u3-want), 1-abs(u3-want)) < .02, f"the steel brightens where the disc is: 3 o'clock on the pipe is u {u3}, the disc cleans u {want:.3f}")
        pg.evaluate("__B.hands(true)")
        pg.evaluate("__B.finish()"); r = pg.evaluate("PLAY.job.buff")
        ok(3 in r["flats"], f"rounded land called at 3 o'clock (flats {r['flats']}, misses {r['misses'][:4]})")
        T(30); shot("hot_after")
        print("  ", r["line"])
        b.close()
finally:
    lock.rmdir(); srv.shutdown()
ok(not errs, "no console errors" + ("" if not errs else ": " + " | ".join(errs[:3])))
print("PASS" if not fails else f"{len(fails)} FAILED")
