"""Playable joint, step 3: bringing the next joint in on the sideboom with hand signals. Loads concepts/site/play.html?step=3 (buffing
counted as done), takes the signalling spot, checks each drawn signal is read (circle high = hoist, circle low = lower, hold to a side =
swing, wave = stop), that the operator answers a beat late, that the joint swings on the hook, that a careful run lines it up and Griff
passes it, that rushing it bangs the bevels, that standing under the load gets you yelled at, and that there are no errors.
Usage (from welders-helper/): python -I tests/check_play_lineup.py [--size=1280x720]  -> pictures in concepts/site/out/play_lineup_*.png"""
import sys, pathlib, threading, functools, http.server, socketserver, time, json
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
# a gesture drawn through the same thumb reader the page uses: n frames of points, one per 0.05 s of game time
CIRCLE = "(cy,n)=>{const id=900+Math.floor(Math.random()*1e5),x0=innerWidth*.72,y0=innerHeight*cy;PLAY.tool.ptr('down',{pointerId:id,clientX:x0,clientY:y0});for(let i=0;i<n;i++){const a=i*.45;PLAY.tool.ptr('move',{pointerId:id,clientX:x0+50*Math.cos(a),clientY:y0+50*Math.sin(a)});tick(.05,1,false)}return id}"
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.goto(f"http://127.0.0.1:{port}/site/play.html?manual=1&step=3")
        pg.wait_for_function("window.ready===true", timeout=240000)
        T = lambda n, dt=.05: pg.evaluate(f"tick({dt},{n})&&0")
        shot = lambda name: pg.screenshot(path=str(out / f"play_lineup_{name}_{W}x{H}.png"), timeout=120000)
        pg.evaluate(f"window.__circle={CIRCLE};window.__up=id=>PLAY.tool.ptr('up',{{pointerId:id,clientX:0,clientY:0}});0")
        T(10)
        ok(pg.evaluate("!!window.NEXTJ&&NEXTJ.parent!==scene"), "the next joint hangs from the sideboom hook")
        ok(pg.evaluate("__P.cur()") == "Signal the joint in", f"context button offers to signal the joint in (got {pg.evaluate('__P.cur()')})")
        pg.evaluate("__P.act()"); T(25)
        ok(pg.evaluate("!!PLAY.tool&&PLAY.tool.crouch===false"), "you're standing, signalling")
        shot("start")
        y0 = pg.evaluate("__L.L.y")
        r = pg.evaluate("(()=>{const id=__circle(.28,12);const s=__L.G.sig,y1=__L.L.y;const id2=__circle(.28,14);const y2=__L.L.y;__up(id2);__up(id);return[s,y1,y2]})()")
        ok(r[0] == "hoist", f"circling high reads as hoist (got {r[0]})")
        ok(abs(r[1] - y0) < .003 and r[2] > r[1] + .005, f"the operator answers a beat late, then hoists ({y0:.3f} -> {r[1]:.3f} -> {r[2]:.3f})")
        T(40)
        r = pg.evaluate("(()=>{const id=__circle(.72,30);const s=__L.G.sig;__up(id);return s})()")
        ok(r == "lower", f"circling low reads as lower (got {r})")
        T(40)
        r = pg.evaluate("""(()=>{const id=77,x0=innerWidth*.7,y0=innerHeight*.5,rx=new THREE.Vector3(1,0,0).applyQuaternion(cam.quaternion).x>0?1:-1;
           PLAY.tool.ptr('down',{pointerId:id,clientX:x0,clientY:y0});const x1=__L.L.x;let th=0,s;
           for(let i=0;i<50;i++){PLAY.tool.ptr('move',{pointerId:id,clientX:x0+rx*Math.min(130,i*25),clientY:y0});tick(.05,1,false);if(i===10)s=__L.G.sig;th=Math.max(th,Math.abs(__L.L.th))}
           return[s,x1,__L.L.x,th,id]})()""")
        ok(r[0] == "right", f"holding your thumb out toward the line reads as swing that way (got {r[0]})")
        ok(r[2] > r[1] + .1, f"the boom swings the joint toward the line ({r[1]:.2f} -> {r[2]:.2f})")
        ok(r[3] > .004, f"the joint swings on the hook as the boom starts (up to {r[3]:.3f} rad)")
        T(1); shot("swing")
        r = pg.evaluate(f"""(()=>{{__up({r[4]});const id=78,x0=innerWidth*.7,y0=innerHeight*.5;PLAY.tool.ptr('down',{{pointerId:id,clientX:x0,clientY:y0}});let s=null;
           for(let i=0;i<14;i++){{PLAY.tool.ptr('move',{{pointerId:id,clientX:x0+55*Math.sin(i*.05*2*Math.PI*3),clientY:y0}});tick(.05,1,false);if(__L.G.sig==='stop')s='stop'}}
           __up(id);tick(.05,30);return[s,Math.abs(__L.L.vx)]}})()""")
        ok(r[0] == "stop" and r[1] < .005, f"waving side to side reads as stop and the boom stops (speed {r[1]:.3f})")
        # rushing it: bring it across fast at the right height and it bangs
        r = pg.evaluate("(()=>{__L.reset();__L.L.y=0;__L.L.x=-.6;__L.bot('fast');for(let i=0;i<10;i++)tick(.05,20);__L.bot(null);return[__L.G.bumps,document.getElementById('say').textContent]})()")
        ok(r[0] >= 1 and "Easy" in r[1], f"swinging it in at full speed bangs the bevels ({r[0]} bumps; {r[1]!r})")
        # a careful helper, with nudges close in
        pg.evaluate("__L.reset();__L.bot('careful')")
        for i in range(8):
            if pg.evaluate("!!__L.G.result"): break
            T(200)
        res = pg.evaluate("__L.G.result")
        ok(bool(res) and res["bumps"] == 0, f"a careful run lines it up with no bangs ({json.dumps(res)} {pg.evaluate('JSON.stringify(__L.G.blog)')})")
        ok(bool(res) and "lined up" in res["line"], f"Griff passes it: {res and res['line']}")
        T(30); ok(pg.evaluate("!PLAY.tool"), "you get your hands back after")
        shot("done")
        # don't stand under the load
        pg.evaluate("__L.reset();__P.put(-.85,-3,0)"); T(10)
        ok("Get out from under" in pg.evaluate("document.getElementById('say').textContent"), "standing under the hanging joint gets you yelled at")
        pg.evaluate("__P.put(.85,.3,Math.PI)"); T(10)
        ok(not errs, "no console errors" + ("" if not errs else ": " + " | ".join(errs[:3])))
        b.close()
finally:
    srv.shutdown(); lock.rmdir()
print("FAIL" if fails else "PASS"); sys.exit(1 if fails else 0)
