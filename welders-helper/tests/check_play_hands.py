"""The welding jobs played by hand, no auto-player: set the amps, help Griff on the root (catch stubs, feather, hand rods, the clamp,
his amp calls), grind the root, dial the hot pass, hand rods on it, wire-brush the slag. Real touches or mouse clicks only; the test
READS the game (where the stub, the rod can, Griff's glove are on screen) to decide where to tap, like your eyes would.
Starts at ?at=amps. The walk between the truck and the joint is a jump (walking is covered by check_play_full.py).
Usage (from welders-helper/): python -I tests/check_play_hands.py [--mode=phone|desktop]  -> pictures in concepts/site/out/hands_*.png"""
import sys, pathlib, threading, functools, http.server, socketserver, time, math, json
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; out = root / "site" / "out"; out.mkdir(exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--")); MODE = opt.get("mode", "phone")
W, H = {"phone": (844, 390), "upright": (390, 844)}.get(MODE, (1280, 720)); TOUCH = MODE in ("phone", "upright")
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?at=amps&manual=1&ui=1"
lock = out / ".render.lock"
while True:
    try: lock.mkdir(); break
    except FileExistsError:
        if time.time() - lock.stat().st_mtime > 300: lock.rmdir()
        else: time.sleep(2)
fails = []; errs = []; notes = []
def ok(c, msg): print(("ok  " if c else "FAIL"), msg, flush=True); c or fails.append(msg)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=TOUCH, is_mobile=TOUCH)
        pg = ctx.new_page(); cdp = ctx.new_cdp_session(pg)
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.goto(url); pg.wait_for_function("window.ready===true", timeout=300000)
        T = lambda n=1, draw=False: pg.evaluate(f"tick(.05,{n},{'true' if draw else 'false'})&&0")
        E = pg.evaluate
        shot = lambda n: (T(1, True), pg.screenshot(path=str(out / f"hands_{MODE}_{n}.png"), timeout=120000))
        def touch(kind, x=0, y=0):
            pts = [] if kind == "end" else [{"x": x, "y": y, "id": 7}]
            cdp.send("Input.dispatchTouchEvent", {"type": {"start": "touchStart", "move": "touchMove", "end": "touchEnd"}[kind], "touchPoints": pts})
        def tap(x, y):
            if TOUCH: touch("start", x, y); T(1); touch("end")
            else: pg.mouse.click(x, y)
            T(1)
        def press(x, y):
            if TOUCH: touch("start", x, y)
            else: pg.mouse.move(x, y); pg.mouse.down()
        def move(x, y):
            if TOUCH: touch("move", x, y)
            else: pg.mouse.move(x, y)
        def lift():
            if TOUCH: touch("end")
            else: pg.mouse.up()
        def tap_el(sel):
            r = E(f"(()=>{{const e=document.querySelector({json.dumps(sel)});if(!e)return null;const r=e.getBoundingClientRect();return r.width?[r.x+r.width/2,r.y+r.height/2]:null}})()")
            if r: tap(*r)
            return bool(r)
        def job_button(want):
            T(4); got = E("__P.cur()"); ok(got == want, f"the job button says {want} (got {got})")
            if TOUCH: tap_el("#act")
            else: pg.keyboard.press("KeyE"); T(1)
            T(4)
        caption = lambda: E("(()=>{const c=[...document.querySelectorAll('#cap,#uiCap,.cap')].map(e=>e.textContent).join(' ');return c})()")
        def dial_to(target):  # the amps panel: spin the dial for the big change, then the - / + buttons for the last few
            for _ in range(8):
                a = E("AMPS.amps"); d = target - a
                if abs(d) <= 3: break
                r = E("(()=>{const r=document.querySelector('#apanel canvas').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2,r.width*.36]})()")
                cx, cy, rad = r; turn = max(-.9, min(.9, d / 30)) * 2 * math.pi  # 30 amps a turn; a thumb does under a turn at a time
                press(cx, cy - rad); T(1)
                for i in range(1, 13):
                    a2 = turn * i / 12; move(cx + math.sin(a2) * rad, cy - math.cos(a2) * rad); T(1)
                lift(); T(2)
            for _ in range(20):
                d = target - E("AMPS.amps")
                if d == 0: break
                tap_el("#apanel .up" if d > 0 else "#apanel .dn")
            got = E("AMPS.amps"); tap_el("#apanel .set"); T(20); return got
        # ---------- start
        if TOUCH: pg.locator("#uiTitle .uiB.main").tap()
        else: pg.locator("#uiTitle .uiB.main").click()
        T(40)
        E("window.__pe=[];for(const t of['pointerdown','pointermove','pointerup','pointercancel','lostpointercapture','touchstart','touchmove','touchend','touchcancel'])addEventListener(t,e=>{__pe.push(t+':'+(e.target.id||e.target.className||e.target.tagName)+':'+e.pointerId+':'+(window.__W&&__W.G.ph)+':'+(window.__W&&__W.G.pid));if(__pe.length>60)__pe.shift()},true)")
        # ---------- 1. set Griff's amps at the welder on the truck
        sx, sz = E("[AMPS.stand().x,AMPS.stand().z]"); E(f"__P.put({sx},{sz})"); T(200)
        job_button("Set the amps"); shot("1_amps")
        want = E("AMPS.A.want"); got = dial_to(want)
        ok(E("!!PLAY.job.amps") and E("PLAY.job.amps.off") == 0, f"amps set by hand to {got} (Griff wants {want})")
        # ---------- 2. the root: walk back to the joint, help Griff
        E("__P.put(.85,-.55,Math.PI/2)"); T(40)
        job_button("Help Griff on the root"); T(40)
        seen = set(); t0 = time.time(); last = None; shots = set(); calls = 0; feathers = []
        def helper_loop(done_js, label, limit=500):
            global calls
            for i in range(limit):
                if E(done_js): return True
                g = E("(()=>{const G=__W.G,wb=document.getElementById('wbtn');return{ph:G.ph,stub:!!G.stubOut&&!G.caught,handed:!!G.handed,held:!!G.held,"
                      "wb:wb&&wb.style.display==='block'?wb.textContent:null,amps:AMPS.on()?{mode:AMPS.A.mode,ask:AMPS.A.ask,base:AMPS.A.base,amps:AMPS.amps}:null}})()")
                ph = g["ph"]; seen.add(ph)
                if g["amps"] and g["amps"]["mode"] == "call":
                    calls += 1; T(12); dial_to(g["amps"]["base"] + g["amps"]["ask"]); continue
                if g["wb"]:
                    T(10); notes.append(f"{label}: tapped the button '{g['wb']}'"); tap_el("#wbtn"); T(4); continue
                if ph in ("stub", "final") and g["stub"]:
                    if f"{label}stub" not in shots: shots.add(f"{label}stub"); shot(f"2_{label}_stub")
                    T(10); s = E("__W.spots().stub")
                    if s and s[2]: tap(s[0], s[1])
                    else: T(4)
                    continue
                if ph == "feather":
                    T(6); c = E("__W.spots().crater"); cx, cy = c[0], c[1]; rad = 50
                    press(cx, cy - rad)
                    for k in range(1, 50):  # about 3.5 turns round the stop
                        a = k * .46; move(cx + math.sin(a) * rad, cy - math.cos(a) * rad); T(1)
                    lift(); feathers.append(round(E("__W.G.fa") or 0, 1))
                    if f"{label}feather" not in shots: shots.add(f"{label}feather"); shot(f"3_{label}_feather")
                    T(4); continue
                if ph == "rod" and not g["handed"]:
                    if f"{label}rod" not in shots: shots.add(f"{label}rod"); shot(f"4_{label}_rod")
                    T(8); s = E("__W.spots()")
                    if not g["held"]: tap(s["can"][0], s["can"][1]); T(4); s = E("__W.spots()")
                    tap(s["glove"][0], s["glove"][1]); T(6); continue
                T(10)
            return False
        okr = helper_loop("!!PLAY.job.root", "root")
        r = E("PLAY.job.root"); ok(okr, f"root done by hand ({json.dumps(r)[:300]})")
        print("   root phases seen:", sorted(seen), " amp calls answered:", calls, " feather turn after each circle:", feathers, flush=True)
        fs = [s["feather"] for s in (r or {}).get("stops", [])]
        ok(fs and min(fs) >= .67, f"every stop feathered by hand (scores {fs})")
        # ---------- 3. grind the root: drag along the groove, all the way round both sides
        T(60); job_button("Grind the root"); T(30); shot("5_grind")
        def drag_round(done_js, laps=6):
            # the wheel follows finger travel along the root's line on screen; keep dragging along whichever way the groove runs
            for lap in range(laps * 40):
                if E(done_js): return True
                d = E("(()=>{const G=__RG.G,R=PR,s=Math.sin(G.ph),c=Math.cos(G.ph),a=new THREE.Vector3(s*R,PY+c*R,0).project(cam),"
                      "b=new THREE.Vector3(Math.sin(G.ph+.05)*R,PY+Math.cos(G.ph+.05)*R,0).project(cam);"
                      "return{x:(a.x+1)/2*innerWidth,y:(1-a.y)/2*innerHeight,dx:(b.x-a.x)/2*innerWidth,dy:-(b.y-a.y)/2*innerHeight,pct:G.pct,ph:G.ph,"
                      "done:getComputedStyle(document.getElementById('tdone')).display!=='none'}})()")
                if d["done"] and lap > 20: tap_el("#tdone"); T(20); continue
                L = math.hypot(d["dx"], d["dy"]) or 1; ux, uy = d["dx"] / L, d["dy"] / L
                sgn = 1 if (lap // 40) % 2 == 0 else -1  # one way round, then back
                x, y = W * .55, H * .55; press(x, y); T(1)
                for k in range(1, 9): move(x + ux * sgn * 14 * k, y + uy * sgn * 14 * k); T(2)
                lift(); T(1)
            return E(done_js)
        okg = drag_round("!!PLAY.job.rootgrind")
        r = E("PLAY.job.rootgrind"); ok(okg, f"root ground by hand ({json.dumps(r)[:250]})")
        if not okg: notes.append("grind: " + json.dumps(E("({pct:__RG.G.pct,ph:__RG.G.ph,t:__RG.G.t,clock:__RG.G.clock})")))
        # ---------- 4. hot pass: Griff wants 180 at the welder, then rods
        T(80); E(f"__P.put({sx},{sz})"); T(30)
        job_button("Set the amps: 180"); got = dial_to(180)
        if got is None: notes.append("amps read back as nothing: " + json.dumps(E("({on:AMPS.on(),A:Object.fromEntries(Object.entries(AMPS.A).filter(([k,v])=>typeof v!=='object'))})"))[:300])
        ok(got is not None and abs(got - 180) <= 1, f"hot pass amps dialled by hand to {got}")
        E("__P.put(.85,-.55,Math.PI/2)"); T(40)
        job_button("Help Griff on the hot pass"); T(40); shot("6_hot")
        okh = helper_loop("!!PLAY.job.hot", "hot")
        r = E("PLAY.job.hot"); ok(okh, f"hot pass done by hand ({json.dumps(r)[:250]})")
        # ---------- 5. wire-brush the slag
        T(80); job_button("Wire-brush the hot pass"); T(30); shot("7_brush")
        okb = drag_round("!!PLAY.job.brush1")
        r = E("PLAY.job.brush1"); ok(okb, f"slag brushed by hand ({json.dumps(r)[:250]})")
        T(200); shot("8_end")
        ok(not errs, "no console errors" + ("" if not errs else ": " + " | ".join(errs[:5])))
        print("   took %.0f s" % (time.time() - t0))
finally:
    try: lock.rmdir()
    except Exception: pass
    if srv: srv.shutdown()
for n in notes: print("   note:", n)
print("PASS" if not fails else f"FAIL ({len(fails)})")
sys.exit(1 if fails else 0)
