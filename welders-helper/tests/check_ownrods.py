"""You change your own rods on the root, with a real finger at upright iPhone size (play/rodchange.js, and the strike an inch back in play/runrod.js).
Griff shows you first: one run lets him finish, the other taps to skip. Then the whole root: jab and lift near the end of each rod, flick the stub out, hold the
stinger out for the helper to slap a rod in, rub the grinder over the stop, strike on the green ring, run up the bead and drop in. Checks every change is 12 s or less
and leaves no fault, the side swap, and the last stub. --rush runs up the bead too quick on the first restart: that has to be one cold tie-in.
Usage (from welders-helper/): python -I tests/check_ownrods.py [--level=journeyman] [--rush]"""
import sys, pathlib, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
sys.stdout.reconfigure(encoding="utf-8")
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--")); LV = opt.get("level") or "apprentice"; RUSH = "rush" in opt; fails = []
def ok(c, m):
    print(("ok   " if c else "FAIL ") + m, flush=True); c or fails.append(m)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
TIP = """()=>{const G=WELD.G,o=G.off,u=G.u,f=(q,z)=>{G.u=q;G.off=z||0;const v=WELD.arcPoint(new THREE.Vector3()).project(cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]},a=f(u),b=f(u+.01),c=f(u,.001);G.u=u;G.off=o;return[a,b,c,G.ph,G.side]}"""
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []
    pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:300])); pg.on("pageerror", lambda e: errs.append("PAGE " + str(e)[:200]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level={LV}" + (f"&pipe={opt["pipe"]}" if opt.get("pipe") else "")); pg.wait_for_function("window.ready===true", timeout=300000)
    ev = pg.evaluate; pg.locator("#uiTitle .uiB.main").tap(); tk = lambda n=1: ev(f"tick(.05,{n},false)&&0"); tk(10); ev("__W.bot(1);RUNROD.bot('good');__W.enter()")
    for _ in range(4000):
        if ev("(tick(.05,1,false),__W.G.ph==='strike'&&RUNROD.RR.settled)"): break
    ev("RUNROD.bot(null);__W.bot(null)"); cdp = ctx.new_cdp_session(pg); down = [False]; extra = [0.0]; pace = 1 / ev('WELD.pass().rods*WELD.ROD'); ph = lambda: ev("WELD.G.ph")
    def T(k, x=0, y=0): cdp.send("Input.dispatchTouchEvent", {"type": k, "touchPoints": [] if k == "touchEnd" else [{"x": x, "y": y}]}); down[0] = k != "touchEnd"
    def up():
        if down[0]: T("touchEnd")
    called = [0]
    def finger(k):
        # calls the amps like a welder: down 10 going into the bottom, back up for the top of the second side
        c, off = ev("[RUNROD.hrs(WELD.G.u),AMPS.amps-WELD.G.want]"); want = -10 if c > 4 else 0 if c < 3.5 else called[0]
        if want != called[0]: ev(f"RUNROD.callAmps({want - called[0]})"); called[0] = want
        a, n, c, _, side = ev(TIP); dx, dy = n[0] - a[0], n[1] - a[1]; L = (dx * dx + dy * dy) ** .5; dx /= L; dy /= L; v = ev("RUNROD.RR.v") / pace
        extra[0] = max(-30, min(40, extra[0] + (k - v) * .6)); adv = pace * .05 * k * L / .01 + extra[0]; T("touchMove", a[0] + dx * adv, a[1] + dy * adv + 110)
    def ring():
        for _ in range(120):
            q = ev("(()=>{const d=document.getElementById('rrR');return[d.style.display,d.style.left,d.style.top]})()")
            if q[0] == "block": break
            tk()
        if q[0] != "block": ok(False, "the green ring showed where to strike"); return
        T("touchStart", float(q[1][:-2]), float(q[2][:-2])); extra[0] = 0; tk(); tk(); tk(); tk(); T("touchMove", float(q[1][:-2]), float(q[2][:-2]) + 22)  # the rod's on: scratch it (play/runrod.js scratched)
        for _ in range(60):
            if ph() == "weld": break
            tk()
    def drag(a, z, n):
        T("touchStart", *a); tk()
        for i in range(1, n + 1): T("touchMove", a[0] + (z[0] - a[0]) * i / n, a[1] + (z[1] - a[1]) * i / n); tk()
    def flick(): j = ev("MYROD.jaw()"); drag(j, (j[0] + 130, j[1] - 60), 3); up()
    # Griff shows you
    for _ in range(60):
        if ph() == "weld": break
        tk()
    ok(ev("MYROD.demoing()") and ph() == "weld", "Griff runs the first bit")
    pt = ev("document.getElementById('rdP')?document.getElementById('rdP').textContent:''"); ok("·" not in pt, f"on a phone the pad shows no key letters ({pt[:60]})")
    if RUSH: tk(15); T("touchStart", 195, 500); tk(); up(); ok(not ev("MYROD.demoing()") and ev("WELD.G.u") < .05, "one tap skips him")
    else:
        for _ in range(260):
            if not ev("MYROD.demoing()"): break
            tk()
        ok(not ev("MYROD.demoing()") and .08 * 27 / ev("WELD.ROD") < ev("WELD.G.u") < (.3 if opt.get("pipe") == "8" else .2), f"then it's yours, a few inches in ({ev('WELD.G.u'):.2f} of the side)")
    ring(); n = 0; done = False
    while n < 9 and not done:
        n += 1
        for _ in range(1400):
            if ph() != "weld" or ev("WELD.G.rodMax-WELD.G.rodT") < 1.2: break
            finger(1); tk()
        if ph() == "weld":
            a = ev(TIP)[0]; y = a[1] + 110
            for i in range(3): y += 18; T("touchMove", a[0], y); tk()
        up(); tk(); side, u, t0, f0 = ev("[WELD.G.side,WELD.G.u,WELD.G.t,WELD.G.faults.length]")
        if side == 2 and u >= 1: tk(10); flick(); tk(160); done = True; break
        tk(8); flick()
        for _ in range(40):
            if ph() == "rod": break
            tk()
        tk(8); j = ev("MYROD.jaw()"); T("touchStart", j[0], j[1]); tk(16); slapped = ev("!!(MYROD.M.sl&&MYROD.M.sl.in)"); up(); tk(4)  # squeeze the stinger and hold it out: he slaps a rod in; let go to clamp
        n == 1 and ok(slapped and ev("WELD.G.handed||WELD.G.ph!=='rod'"), "hold the stinger out: the helper slaps a rod in, let go and it's clamped"); c = ev("(()=>{const p=WELD.G.crater.clone().project(cam);return[(p.x+1)/2*innerWidth,(1-p.y)/2*innerHeight]})()"); T("touchStart", *c); k = 0
        while ph() == "feather" and k < 300: k += 1; T("touchMove", c[0] + (30 if k % 4 < 2 else -30), c[1]); tk()
        up()
        if u >= .999:
            for _ in range(1500):
                if ev("WELD.G.ph==='strike'&&WELD.G.side===2&&RUNROD.RR.settled"): break
                tk()
            ok(ev("WELD.G.side") == 2, "over to side two"); ring(); continue
        for _ in range(60):
            if ev("WELD.G.ph==='strike'&&RUNROD.RR.settled"): break
            tk()
        ring(); rush = RUSH and n == 1; k = 0; back = ev("(WELD.G.top-WELD.G.u)*Math.PI*.1619*1000")
        while ev("WELD.G.top>0&&WELD.G.ph==='weld'") and k < 300: k += 1; finger(2.6 if rush else 1.8 if LV == 'journeyman' else .9); tk()
        took = ev("WELD.G.t") - t0; f = ev(f"WELD.G.faults.slice({f0}).map(x=>x.why)")
        ok(took <= (15 if LV == 'journeyman' else 12) and 12 < back < 45, f"rod change {n}: {took:.1f} s, struck {back:.0f} mm back on the bead")
        ok(f == (["rushed the tie-in"] if rush else []), f"rod change {n}: {'rushed, a cold tie-in' if rush else 'tied in clean'} ({f})")
        if rush: break
    if not RUSH: r = ev("PLAY.job.root&&[PLAY.job.root.line,PLAY.job.root.faults.length]"); ok(done and r and r[1] == 0, f"the root's in, clean, all yours ({r})")
    if not RUSH: li = ev("MYROD.M.li||0"); ok(li == 0 if LV == "journeyman" else li >= 3, f"Griff gives you one new thing to watch each rod ({li} said{', none for a journeyman' if LV == 'journeyman' else ''})")
    ok(not errs, f"no console errors {errs[:3]}"); b.close()
print("PASS" if not fails else f"FAIL: {len(fails)}: {fails}"); sys.exit(1 if fails else 0)
