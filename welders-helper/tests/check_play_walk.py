"""Playable joint, step 1: walking the night site. Loads concepts/site/play.html with ?manual (the test steps the world itself), then checks
first person, walking, not walking through the truck, the hoarding stopping your eyes down, stepping over the pipe, third person, no errors.
Usage (from welders-helper/): python -I tests/check_play_walk.py [--size=1280x720]  -> pictures in concepts/site/out/play_*.png"""
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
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
        pg.goto(f"http://127.0.0.1:{port}/site/play.html?mode=crew&manual=1")
        pg.wait_for_function("window.ready===true", timeout=240000)
        T = lambda n, dt=.05: pg.evaluate(f"(()=>{{const s=tick({dt},{n});return {{x:s.x,z:s.z,y:s.y,speed:s.speed,exp:s.exp,fp:s.fp}}}})()")
        shot = lambda name: pg.screenshot(path=str(out / f"play_{name}_{W}x{H}.png"))
        T(10); ok(pg.evaluate("!!(PLAY.me&&PLAY.me.root)"), "your body is the site helper")
        shot("start")
        s0 = T(1); pg.evaluate("__P.IN.my=-1"); s1 = T(40); pg.evaluate("__P.IN.my=0"); T(6)
        d = ((s1["x"]-s0["x"])**2 + (s1["z"]-s0["z"])**2) ** .5; ok(1.5 < d < 3.2, f"walks forward about 2.5 m in 2 s (went {d:.2f} m)")
        shot("walked")
        pg.evaluate("__P.put(6.0,-5,-Math.PI/2)"); pg.evaluate("__P.IN.my=-1"); s = T(40); pg.evaluate("__P.IN.my=0")
        ok(s["x"] <= 6.51, f"stopped by the truck (x={s['x']:.2f})")
        pg.evaluate("__P.put(.95,.6,Math.PI/2)"); s = T(60); ok(s["exp"] < .8, f"eyes stop down inside the hoarding (exposure {s['exp']:.2f})")
        shot("inside")
        pg.evaluate("__P.put(3.3,2.2,Math.PI/2)"); s = T(40); ok(s["exp"] > .85, f"eyes open again outside (exposure {s['exp']:.2f})")
        pg.evaluate("__P.put(.9,3.2,Math.PI/2)"); T(2); ok(pg.evaluate("__P.cur()") == "Step over the pipe", "context button offers to step over the pipe")
        pg.evaluate("__P.act()"); s = T(32); ok(s["x"] < -.4 and s["y"] == 0, f"stepped over to the far side (x={s['x']:.2f})")
        pg.evaluate("__P.put(.9,-5,Math.PI/2)"); T(2); ok(pg.evaluate("__P.cur()") is None, "no stepping over under the hanging joint")
        pg.evaluate("__P.put(5.4,3.4,1.0);__P.flip()"); s = T(30); ok(not s["fp"], "camera flips to third person")
        shot("third")
        cam_d = pg.evaluate("cam.position.distanceTo(PLAY.me.bones.Head.getWorldPosition(new THREE.Vector3()))"); ok(1.6 < cam_d < 3.0, f"third person camera behind you ({cam_d:.2f} m)")
        pg.evaluate("__P.put(.9,.6,-Math.PI/2)"); T(30); cam_in = pg.evaluate("[cam.position.x,cam.position.z]")
        ok(-1.45 < cam_in[0] < 1.45 and -1.6 < cam_in[1] < 1.6, f"third person camera stays inside the hoarding walls ({cam_in[0]:.2f},{cam_in[1]:.2f})")
        shot("third_inside")
        b.close()
finally:
    lock.rmdir(); srv.shutdown()
ok(not errs, "no console errors" + ("" if not errs else ": " + " | ".join(errs[:3])))
print("PASS" if not fails else f"{len(fails)} FAILED")
