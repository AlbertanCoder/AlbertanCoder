"""Does the tool sit under your thumb? For each thumb job: put a finger on the rim (or root), go round at a steady thumb speed (one turn in
3 s), then hold still 1.5 s. Every frame the tool's contact point is compared with the finger: the angle between them round the pipe, turned
into pixels at the rim's size on screen (so it's fair when the rim runs off the screen and the finger has to stay on it). Real touches
(phone/upright) or a mouse (desktop); the job is opened with its own enter() since this test is about feel, not finding the job.
Pass (the plan's rule): average under 12 px, worst under 25 px while moving, under 3 px of creep after the finger stops.
Usage (from welders-helper/): python -I tests/check_thumb.py [--mode=upright|phone|desktop] [job ...]   (jobs: thaw buff land preheat)"""
import sys, pathlib, threading, functools, http.server, socketserver, math, json
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--")); MODE = opt.get("mode", "upright")
W, H = {"phone": (844, 390), "upright": (390, 844)}.get(MODE, (1280, 720)); TOUCH = MODE in ("phone", "upright")
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); threading.Thread(target=srv.serve_forever, daemon=True).start()
# job: (?at, open it, the tool's angle round the pipe, z of the contact point)
JOBS = {
    "thaw": ("thaw", "__T.enter()", "__T.G.ph", .02),
    "buff": ("buff", "__B.enter()", "__B.G.ph", 0),
    "land": ("land", "__LD.enter()", "__LD.G.ph", 0),
    "preheat": ("preheat", "__H.enter()", "__H.G.ph", 0),
}
AVG, WORST, CREEP = 12, 25, 3
fails = []
def run(job):
    at, open_js, ph_js, z = JOBS[job]
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=TOUCH, is_mobile=TOUCH); pg = ctx.new_page(); cdp = ctx.new_cdp_session(pg)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?at={at}&manual=1&ui=1&seed=5"); pg.wait_for_function("window.ready===true", timeout=300000)
        E = pg.evaluate; T = lambda n=1: E(f"tick(.05,{n},false)&&0")
        if TOUCH: pg.locator("#uiTitle .uiB.main").tap()
        else: pg.locator("#uiTitle .uiB.main").click()
        T(40); pg.wait_for_timeout(3000); E("__P.put(.85,-.55,Math.atan2(.85,-.55))"); T(20)
        E(open_js); T(40)
        # the rim point at angle a, and the pipe's centre, on screen
        geo = lambda a: E(f"(()=>{{const P=a=>{{const v=a.project(cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]}};"
                          f"return{{c:P(new THREE.Vector3(0,PY,{z})),r:P(new THREE.Vector3(Math.sin({a})*PR,PY+Math.cos({a})*PR,{z}))}}}})()")
        if job == "preheat":  # the clock ring drawn round the joint: 12 at the top, clockwise
            def geo(a, _g=[None]):
                g = E("__H.ring()") or E("(T=>{tick(.05,1,true);return __H.ring()})()"); return {"c": [g["x"], g["y"]], "r": [g["x"] + math.sin(a) * g["r"], g["y"] - math.cos(a) * g["r"]]}
        def finger(a):  # on the rim if it's on screen, else along the same line from the centre, kept 24 px inside the edge
            g = geo(a); cx, cy = g["c"]; rx, ry = g["r"]; dx, dy = rx - cx, ry - cy; L = math.hypot(dx, dy) or 1
            k = 1.0
            for lim, d, c0 in ((W - 24, dx, cx), (24, dx, cx), (H - 24, dy, cy), (24, dy, cy)):
                if d and ((lim > c0 and d > 0) or (lim < c0 and d < 0)): k = min(k, (lim - c0) / d)
            return cx + dx * max(.05, k), cy + dy * max(.05, k), L
        def ts(kind, x=0, y=0):
            if TOUCH: cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [] if kind == "touchEnd" else [{"x": x, "y": y, "id": 4}]})
            elif kind == "touchStart": pg.mouse.move(x, y); pg.mouse.down()
            elif kind == "touchMove": pg.mouse.move(x, y)
            else: pg.mouse.up()
        tool = lambda: E(ph_js)
        err = lambda a, t: abs(math.atan2(math.sin(a - t), math.cos(a - t)))
        a = .6; fx, fy, R = finger(a); ts("touchStart", fx, fy); T(4)
        e_move = []
        for i in range(60):  # one turn in 3 s
            a += 2 * math.pi / 60; fx, fy, R = finger(a); ts("touchMove", fx, fy); E("new Promise(r=>requestAnimationFrame(()=>r(0)))"); T(1)  # the browser hands moves over on its next frame
            e_move.append(err(a, tool()) * R)
            if i == 30: E("tick(.05,1,true)&&0"); pg.screenshot(path=str(root / "site" / "out" / f"thumb_{job}_{MODE}.png"))  # what you see mid-turn
        t0 = tool(); e_hold = []
        for i in range(30):
            T(1); e_hold.append(err(a, tool()) * R)
        creep = abs(math.atan2(math.sin(tool() - t0), math.cos(tool() - t0))) * R; ts("touchEnd")
        avg, worst = sum(e_move[5:]) / len(e_move[5:]), max(e_move[5:])  # the first quarter second is the thumb landing
        ok = avg < AVG and worst < WORST and creep < CREEP and not errs
        print(f"{'ok  ' if ok else 'FAIL'} {job:8s} rim {2*R:4.0f} px across | moving: off by avg {avg:4.0f} px, worst {worst:4.0f} px | held still: off by {e_hold[-1]:4.0f} px, crept {creep:4.0f} px"
              + (f" | errors: {errs[:2]}" if errs else ""), flush=True)
        if not ok: fails.append(job)
        b.close()
for j in [a for a in sys.argv[1:] if not a.startswith("--")] or JOBS:
    try: run(j)
    except Exception as e: print("FAIL", j, "ERROR", str(e)[:200]); fails.append(j)
srv.shutdown()
print("PASS" if not fails else f"FAIL ({', '.join(fails)})")
sys.exit(1 if fails else 0)
