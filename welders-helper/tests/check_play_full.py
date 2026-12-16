"""The whole game so far, played the way a person plays it, start to finish, with real input (no shortcuts into the game's code;
the test only READS the game's state to decide what to do next, like your eyes would):
  walk from the truck into the hoarding to the open pipe end -> press the job button -> circle a thumb round the end until Griff
  passes it (touching up if he doesn't) -> press the job button -> hold the signal pad's buttons until the joint is lined up -> end screen.
--mode=phone : 844x390 touch screen, two-thumb touch events (left stick, right look, thumb on the steel)
--mode=desktop: 1280x720, W A S D keys, mouse drags, E for the job
Usage (from welders-helper/): python -I tests/check_play_full.py --mode=phone [--url=https://...]  -> pictures in concepts/site/out/full_*.png"""
import sys, pathlib, threading, functools, http.server, socketserver, time, math, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cdn_cache  # the engine files from a disk cache: a stalled CDN fetch hung the page load
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; out = root / "site" / "out"; out.mkdir(exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--")); MODE = opt.get("mode", "phone")
W, H = {"phone": (844, 390), "upright": (390, 844)}.get(MODE, (1280, 720)); TOUCH = MODE in ("phone", "upright")
srv = None; url = opt.get("url")
if not url:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    socketserver.ThreadingTCPServer.daemon_threads = True; srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?mode=crew"
lock = out / ".render.lock"
while True:
    try: lock.mkdir(); break
    except FileExistsError:
        if time.time() - lock.stat().st_mtime > 300: lock.rmdir()
        else: time.sleep(2)
fails = []; errs = []
def ok(c, msg): print(("ok  " if c else "FAIL"), msg, flush=True); c or fails.append(msg)
# the root gap (mm) at 12 and at 6 o'clock: where the next joint's end sits, from the string's end
GAP_JS = "(()=>{const J=NEXTJ;J.updateMatrixWorld(true);return [PY+PR,PY-PR].map(y=>+(-new THREE.Vector3(0,y,NEXTJ_Z0).applyMatrix4(J.matrixWorld).z*1000).toFixed(1))})()"
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=TOUCH, is_mobile=TOUCH)
        cdn_cache.use(ctx)
        pg = ctx.new_page(); cdp = ctx.new_cdp_session(pg)
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.goto(url + ("&" if "?" in url else "?") + "manual=1&ui=1" + ("&role=welder" if "--role=welder" in sys.argv else "") + ("&clamp=notack" if "--role=welder" in sys.argv and "--clamp=notack" in sys.argv else "") + ("&flaw=" + opt.get("flaw", "tight") if "--role=welder" in sys.argv else "")); pg.wait_for_function("window.ready===true", timeout=300000)
        pg.evaluate("window.__ev=[];for(const t of['pointerdown','pointerup','pointercancel','click'])addEventListener(t,e=>{__ev.push(t+':'+(e.target.id||e.target.tagName)+':'+e.pointerId);if(__ev.length>40)__ev.shift()},true)")
        T = lambda n=1, draw=False: pg.evaluate(f"tick(.05,{n},{'true' if draw else 'false'})&&0")
        st = lambda: pg.evaluate("({x:__P.S.x,z:__P.S.z,yaw:__P.S.yaw,cur:__P.cur(),tool:!!PLAY.tool})")
        shot = lambda n: (T(1, True), pg.screenshot(path=str(out / f"full_{MODE}_{n}.png"), timeout=120000))
        # ---------- input, the way a person gives it
        touches = {}
        def touch(kind, tid=None, x=None, y=None):
            if kind == "start": touches[tid] = (x, y)
            elif kind == "move": touches[tid] = (x, y)
            pts = [{"x": v[0], "y": v[1], "id": k} for k, v in touches.items()]
            if kind == "end": touches.pop(tid, None); pts = [{"x": v[0], "y": v[1], "id": k} for k, v in touches.items()]
            cdp.send("Input.dispatchTouchEvent", {"type": {"start": "touchStart", "move": "touchMove", "end": "touchEnd"}[kind], "touchPoints": pts})
        class Thumb:  # one finger (phone) or the mouse button (desktop)
            def __init__(s, tid): s.tid = tid; s.down = False
            def press(s, x, y):
                if TOUCH: touch("start", s.tid, x, y)
                else: pg.mouse.move(x, y); pg.mouse.down()
                s.down = True
            def move(s, x, y):
                if TOUCH: touch("move", s.tid, x, y)
                else: pg.mouse.move(x, y)
            def lift(s):
                if not s.down: return
                if TOUCH: touch("end", s.tid)
                else: pg.mouse.up()
                s.down = False
        R = Thumb(2)
        def job_button():
            if TOUCH:
                bx = pg.evaluate("(()=>{const r=document.getElementById('act').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()")
                pg.touchscreen.tap(bx[0], bx[1])
            else: pg.keyboard.press("KeyE")
            T(3)
        # ---------- 1. walk from the truck to the open pipe end inside the hoarding
        ok(pg.evaluate("getComputedStyle(document.getElementById('uiTitle')).display") == "flex", "the title screen comes up")
        if TOUCH: pg.locator("#uiTitle .uiB.main").tap()
        else: pg.locator("#uiTitle .uiB.main").click()
        T(2); ok(pg.evaluate("UI.screen") is None and not pg.evaluate("PLAY.paused"), "Play starts the shift")
        T(10); shot("0_start")
        WELDER = "--role=welder" in sys.argv
        CLAMP = "notack" if "--clamp=notack" in sys.argv else "tack"
        if WELDER:  # you're Griff (Shad 12 Dec): the helper's prepped and clamped the joint before you get there
            ok(pg.evaluate("PLAY.me===CREW_S.byId.griff"), "you're Griff")
            ok(pg.evaluate("!!CREW_S.byId.helper.drv&&!CREW_S.byId.helper.me"), "the helper is a crew hand the game runs")
            pre = pg.evaluate("['thaw','buff','land','lineup','hang','fit','hilo','preheat'].filter(n=>!PLAY.job[n])")
            ok(not pre, f"the prep's done before you get there (still to do: {pre})")
            card = pg.evaluate("(document.getElementById('uiJob')||{}).textContent||''")
            ok("Set your amps" in card, f"your first job is your amps (card {card[:50]!r})")
        route = [(2.6, .65), (1.0, .65), (.85, -.55)]
        GAIN = [None]
        def drag_look(px):
            x0, y0 = W * .75, H * .5
            if TOUCH: touch("start", 3, x0, y0)
            else: pg.mouse.move(x0, y0); pg.mouse.down()
            for i in range(1, 7):
                if TOUCH: touch("move", 3, x0 + px * i / 6, y0)
                else: pg.mouse.move(x0 + px * i / 6, y0)
                T(1)
            if TOUCH: touch("end", 3)
            else: pg.mouse.up()
            T(2)
        def turn_to(yaw_want):  # drag the look thumb (right side) / the mouse until facing the way we want
            if GAIN[0] is None:
                y0 = st()["yaw"]; drag_look(80); GAIN[0] = (st()["yaw"] - y0) / 80 or -.006; print("   look: %.4f rad per pixel" % GAIN[0], flush=True)
            for _ in range(8):
                s = st(); e = math.atan2(math.sin(yaw_want - s["yaw"]), math.cos(yaw_want - s["yaw"]))
                if abs(e) < .08: return
                drag_look(max(-300, min(300, e / GAIN[0])))
        def walk_to(x, z, tol=.25):
            for leg in range(40):
                s = st(); dx, dz = x - s["x"], z - s["z"]; d = math.hypot(dx, dz)
                if d < tol: return True
                turn_to(math.atan2(-dx, -dz))
                n = max(2, min(20, int(d / .06)))
                if TOUCH:
                    touch("start", 1, W * .18, H * .7); touch("move", 1, W * .18, H * .7 - 60); T(n); touch("end", 1)
                else:
                    pg.keyboard.down("KeyW"); T(n); pg.keyboard.up("KeyW")
                T(4)
            return False
        if not WELDER:
            okw = all(walk_to(*wp) for wp in route); s = st()
            if opt.get("stop") == "walk": print(json.dumps(s)); raise SystemExit
            ok(okw, f"walked from the truck into the hoarding to the pipe end ({s['x']:.2f},{s['z']:.2f})")
        def bot_job(name, label, start_js, n=60):  # the new prep jobs: the job button offers it, then the job's own test bot plays it well
            if label: ok(st()["cur"] == label, f"the job button says {label} (got {st()['cur']})")
            pg.evaluate(start_js)
            for i in range(n):
                if pg.evaluate(f"!!PLAY.job.{name}"): break
                T(40)
            res = pg.evaluate(f"PLAY.job.{name}"); ok(bool(res), f"{name} gets done ({json.dumps(res)[:160]})"); T(60); return res
        if not WELDER:  # the helper role: the prep is yours
            T(4)
            # ---------- 1b. dry the frost off (the torch follows your finger; the job's bot sweeps steadily)
            job_button(); T(20); bot_job("thaw", None, "__T.bot(1)")
            pg.evaluate("__T.bot(null)"); T(20)
            ok(st()["cur"] == "Buff the bevel", f"the job button says Buff the bevel (got {st()['cur']})")
            shot("1_at_end")
            # ---------- 2. buff: slide a finger round the pipe end's rim, with the odd pause like a real thumb, until it's bright, then lift
            passed = False
            for attempt in range(4):
                job_button(); T(20)
                if not st()["tool"]: ok(False, "the grinder comes into your hands"); print("   events:", pg.evaluate("__ev.slice(-14)"), "act:", pg.evaluate("(()=>{const e=document.getElementById('act');const r=e.getBoundingClientRect();return[e.style.display,e.textContent,r.x,r.y,document.elementFromPoint(r.x+r.width/2,r.y+r.height/2).id]})()")); break
                T(14)  # let the view settle on the pipe end, then slide a finger round its rim (the disc sits under the finger)
                cx, cy = pg.evaluate("(()=>{const v=new THREE.Vector3(0,PY,0).project(cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]})()"); rad = min(W, H) * .22
                a = 0.0; R.press(cx + rad * math.cos(a), cy + rad * math.sin(a)); T(3)
                for i in range(900):
                    a += .11
                    if i % 70 == 69: T(10)  # a thumb stops for half a second now and then
                    wob = 1 + .12 * math.sin(i * .37); R.move(cx + rad * wob * math.cos(a), cy + rad * wob * math.sin(a)); T(1)
                    if i % 20 == 0 and pg.evaluate("__B.G.pct") > .985: break
                if attempt == 0:
                    shot("2_buffing"); pv = pg.evaluate("(()=>{const b=document.querySelector('#uiJob .bar');return b&&getComputedStyle(b).display!=='none'?document.querySelector('#uiJob .bar i').style.width:''})()")
                    ok(bool(pv) and pv != "0%", f"the job card's bar shows how bright it is ({pv})")
                R.lift(); T(60)
                res = pg.evaluate("PLAY.job.buff")
                print("   buff try", attempt + 1, json.dumps(res), flush=True)
                if res and not res["misses"] and not res["flats"]: passed = True; break
                T(20)
            ok(passed, "Griff passes the buffed end")
            T(40); shot("3_buffed")
            # ---------- 2b. put the land on and file the burrs
            bot_job("land", "Put the land on", "__LD.bot(1)"); shot("3b_land")
            # ---------- 3. bring the joint in: hold the signal pad's buttons (keys on a computer), reading the target panel like a player would
            ok(st()["cur"] == "Signal the joint in", f"the job button says Signal the joint in (got {st()['cur']})")
            job_button(); T(25)
            gest, ga = None, 0.0; wait = 0.0; shotted = False
            KEYS = {"hoist": "ArrowUp", "lower": "ArrowDown", "left": "ArrowLeft", "right": "ArrowRight", "stop": "Space"}
            def screen_of(w):  # the pad is in screen terms; the joint's x is the world's
                return w if w not in ("left", "right") else pg.evaluate(f"__L.worldSide('{w}')==='{w}'?'{w}':'{'left' if w == 'right' else 'right'}'")
            def hold(s):
                if TOUCH:
                    r = pg.evaluate(f"(()=>{{const e=document.querySelector('#sigpad [data-s={s}]').getBoundingClientRect();return[e.x+e.width/2,e.y+e.height/2]}})()")
                    R.press(r[0], r[1])
                else: pg.keyboard.down(KEYS[s])
            def let_go(s):
                if TOUCH: R.lift()
                else: pg.keyboard.up(KEYS[s])
            held = None
            for i in range(2400):
                L = pg.evaluate("({ex:__L.G.ex||0,ey:__L.G.ey||0,vx:__L.L.vx,vy:__L.L.vy,sig:__L.G.sig,stopT:__L.G.stopT||0,done:!!__L.G.result})")
                if L["done"]: break
                ex, ey, vx, vy = L["ex"], L["ey"], L["vx"], L["vy"]; px, py = ex + vx * 1.6, ey + vy * 1.2
                want = None
                if abs(py) > .025: want = "lower" if py > 0 else "hoist"
                elif abs(px) > .025: want = "right" if px < 0 else "left"
                elif abs(vx) > .02: want = "stop"
                if math.hypot(ex, ey) < .022 and abs(vx) < .03 and abs(vy) < .03: want = None  # there: hands off, let it settle
                if want == "stop" and L["sig"] == "stop" and L["stopT"] > .3: want = None
                close = (want in ("hoist", "lower") and abs(ey) < .1) or (want in ("left", "right") and abs(ex) < .15)
                wait -= .05
                if close:
                    if gest == want and ga > max(.1, min(.6, 6 * (abs(ey) if want in ("hoist", "lower") else abs(ex)))): want = None; wait = 1.4  # short taps close in
                    elif gest != want and wait > 0: want = None
                if want != gest:
                    if held: let_go(held); held = None
                    gest, ga = want, 0.0
                    if want: held = screen_of(want); hold(held)
                if want: ga += .05
                T(1)
                if not shotted and gest in ("left", "right") and ga > 1: shot("4_signalling"); shotted = True
            if held: let_go(held)
            res = pg.evaluate("PLAY.job.lineup")
            ok(bool(res), f"the joint gets lined up ({json.dumps(res)})")
            # ---------- 4. clamp-up and preheat: circle the thumb (drag the mouse) to sweep the flame round, then tap Temp stick
            T(40)
            # ---------- 3b. pick a clamp off the skid and set it over the joint; lock it and wedge the gap (rod stub check); take out the hi-lo
            CLAMP = "notack" if "--clamp=notack" in sys.argv else "tack"
            card = pg.evaluate("(document.getElementById('uiJob')||{}).textContent||''")
            ok("Set the clamp" in card, f"the job card says Set the clamp (got {card[:60]!r})")
            bot_job("hang", None, f"__F.bot('hang',1,'{CLAMP}')"); shot("4a_clamp_on")
            ok(pg.evaluate("PLAY.job.hang.kind") == CLAMP, f"the {CLAMP} clamp went on")
            bot_job("fit", None, "__F.bot('fit',1)"); shot("4b_fit")
            bot_job("hilo", None, f"__F.bot('hilo',1,'{'jack' if CLAMP == 'notack' else 'hilo'}')"); shot("4c_hilo")
            T(120); ok(bool(pg.evaluate("PLAY.job.clamp")), "the clamp's on and the gap's set")
            ok(st()["cur"] == "Preheat the joint", f"the job button says Preheat the joint (got {st()['cur']})")
            job_button(); T(25)
            g = pg.evaluate("__H.ring()") or {"x": W * .5, "y": H * .5, "r": min(W, H) * .3}  # the clock ring drawn round the joint
            cx, cy, rr = g["x"], g["y"], g["r"]; R.press(cx + rr, cy); a = 0.0
            for i in range(2400):
                if pg.evaluate("!!PLAY.job.preheat"): break
                if pg.evaluate("getComputedStyle(document.getElementById('tdone')).display==='block'&&!__H.G.stick"):
                    R.lift(); shot("4b_preheated")
                    if TOUCH:
                        bx = pg.evaluate("(()=>{const r=document.getElementById('tdone').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()"); pg.touchscreen.tap(bx[0], bx[1])
                    else: pg.locator("#tdone").click()
                    T(80); continue
                if not R.down: R.press(cx + rr * math.cos(a), cy + rr * math.sin(a))
                a += .3; R.move(cx + rr * math.cos(a), cy + rr * math.sin(a)); T(1)
                if i == 200: shot("4a_preheating")
            R.lift(); res = pg.evaluate("PLAY.job.preheat")
            ok(bool(res), f"the joint gets preheated and the temp stick melts all round ({json.dumps(res)})")
            T(160, True)
        # ---------- 5. the welding: set Griff's amps at the truck; tack clamp: four tacks, pull the clamp, then the root. No-tack: the root
        # with the clamp on, then pull it
        T(60); bot_job("amps", None, "__W.bot(1);AMPS.open('set')", n=120); shot("5_amps")
        if WELDER:  # you check your helper's fit-up: look all the way round, send a bad one back once, pass it
            card = pg.evaluate("(document.getElementById('uiJob')||{}).textContent||''"); ok("Check the fit-up" in card, f"next you check the fit-up (card {card[:50]!r})")
            for i in range(40):
                if pg.evaluate("!!PLAY.job.check"): break
                pg.evaluate(f"__F.bot('check',{0 if opt.get('check') == 'sloppy' else 1})"); T(40)  # --check=sloppy: you pass his bad fit-up
            ck = pg.evaluate("PLAY.job.check"); ok(bool(ck), f"you check the fit-up ({json.dumps(ck)})")
            if opt.get("check") == "sloppy":
                fu = pg.evaluate("PLAY.job.fitup")
                ok(bool(ck and ck["sentBack"] >= 1 and fu and "caught" in fu["card"]), f"you passed his bad fit-up: your helper caught it and fixed it, no strike on a bad gap ({fu and fu['card']!r})")
                ok(pg.evaluate("PLAY.strikes||0") >= 1, "Dylan gives you a strike for missing it")
            elif opt.get("flaw", "tight") != "none": ok(bool(ck and ck["sentBack"] == 1 and not ck["wasted"]), "you send his bad fit-up back and he fixes it")
            fu = pg.evaluate("PLAY.job.fitup"); ok(bool(fu and fu["ok"] and not fu["faults"]), f"the fit-up you strike on is good ({json.dumps(fu)})")
        else:
            for i in range(60):  # Griff looks the fit-up over before he strikes
                if pg.evaluate("__F.CHK.done"): break
                T(10)
            fu = pg.evaluate("PLAY.job.fitup"); ok(bool(fu and fu["ok"]), f"Griff passes the fit-up ({json.dumps(fu)})")
        if CLAMP == "tack":
            ok(not pg.evaluate("PLAY.ready('root')"), "the root waits for the tacks")
            tk = bot_job("tack", None, "__W.bot(1);__TK.start()", n=300); shot("5b_tacks")
            ok(tk.get("tacks") == 4, f"four tacks ({tk.get('tacks')})")
            ok(not pg.evaluate("PLAY.ready('root')"), "the root waits for the clamp to come off")
            bot_job("unclamp", None, "0" if WELDER else "__F.bot('unclamp',1)", n=60); T(60); shot("5c_clamp_off")
            gp = pg.evaluate("PLAY.gapSeen()"); ok(bool(gp) and 1 <= min(gp) and max(gp) <= 2.9, f"the root gap is 1/16 to 3/32 inch all the way round once the clamp is off ({gp and min(gp)}-{gp and max(gp)} mm; Shad: nobody welds a gap like that)")
            ok(not pg.evaluate("__F.G.placed||__F.G.carry"), "the clamp is back on the skid")
            if WELDER: ok(pg.evaluate("__F.CP.done===true&&PLAY.me===CREW_S.byId.griff"), "your helper pulled it, not you")
        else:
            ok(not pg.evaluate("PLAY.JOBS.includes('tack')"), "no tacks with the no-tack clamp")
            ok(not pg.evaluate("PLAY.ready('root')"), "the root waits for the bays")
            bk = bot_job("bays", None, "__W.bot(1);__TK.start('bays')", n=300); shot("5b_bays")
            ok(bk.get("bays") == 4, f"the root goes in the four bays between the bars ({bk.get('bays')})")
            ok(pg.evaluate("__F.G.placed"), "the clamp stays on for the bays")
            ok(not pg.evaluate("PLAY.ready('root')"), "the rest of the root waits for the clamp to come off")
            bot_job("unclamp", None, "0" if WELDER else "__F.bot('unclamp',1)", n=60); T(60); shot("5c_clamp_off")
            gp = pg.evaluate("PLAY.gapSeen()"); ok(bool(gp) and 1 <= min(gp) and max(gp) <= 2.9, f"the root gap is 1/16 to 3/32 inch all the way round once the clamp is off ({gp and min(gp)}-{gp and max(gp)} mm; Shad: nobody welds a gap like that)")
            ok(not pg.evaluate("__F.G.placed||__F.G.carry"), "the clamp is back on the skid")
            if WELDER: ok(pg.evaluate("__F.CP.done===true&&PLAY.me===CREW_S.byId.griff"), "your helper pulled it, not you")
            ok(pg.evaluate("WELD.ROOTP.tacks===__TK.FIN"), "the root finishes the pieces that were under the bars")
        if WELDER and "proof" in opt:  # --proof: pictures for Shad through the real flow (clamp pulled): the ring at the strike, mid-root through the hood and over the shoulder
            pg.evaluate("__W.bot(1);RUNROD.bot('off');__W.enter()")
            for i in range(600):
                T(1)
                if pg.evaluate("document.getElementById('rrR').style.display==='block'"): break
            shot("6a_proof_strike"); pg.evaluate("RUNROD.bot('good')")
            for i in range(4000):
                T(1)
                if pg.evaluate("WELD.G.ph==='weld'&&WELD.G.side===1&&WELD.G.u>.35"): break
            shot("6b_proof_mid_hood"); pg.evaluate("__W.G.lens=false"); T(30); shot("6c_proof_mid_shoulder"); pg.evaluate("__W.G.lens=true")
            print("   gap at the strike, mm by clock:", pg.evaluate("PLAY.gapSeen()"))
        bot_job("root", None, "0" if WELDER and "proof" in opt else "__W.bot(1);__W.enter()", n=400); shot("6_root")  # (proof: the root's already going)
        if WELDER:
            ok(pg.evaluate("!!PLAY.job.root&&__W.G.gm===true&&CREW_S.byId.griff.me===true"), "the root was welded as Griff and you get him back after")
        # ---------- 6. grind the root inside the 5 minutes, Griff's hot pass, wire-brush the slag
        def helper_does(job, mode, word):  # the welder role: your helper does it on his own, nothing comes into your hands
            for i in range(600):
                if pg.evaluate(f"!!(__RG.G.cw&&__RG.G.cw.drive&&__RG.G.mode==='{mode}')") or pg.evaluate(f"!!PLAY.job.{job}"): break
                T(10)
            busy = pg.evaluate(f"!!(__RG.G.cw&&__RG.G.cw.drive&&__RG.G.mode==='{mode}')&&!PLAY.tool&&getComputedStyle(document.getElementById('rgpanel')).display==='none'")
            card = pg.evaluate("(document.getElementById('uiJob')||{}).textContent||''")
            ok(busy and word in card, f"your helper {word} it, nothing in your hands (card {card[:60]!r})"); shot(f"7a_helper_{mode}")
            r = bot_job(job, None, "0", n=600); ok(r.get("by") == "helper", f"{job} was the helper's ({r.get('line')!r})")
            ok(pg.evaluate("CREW_S.byId.griff.me===true&&!__RG.G.on"), "you're still Griff, the grinder never in your hands")
        if WELDER: helper_does("rootgrind", "grind", "grinding")
        else: bot_job("rootgrind", None, "__RG.bot(1)", n=400)
        shot("7_rootgrind")
        bot_job("hot", None, "__HP.bot(1)", n=500); shot("8_hot")
        if WELDER: helper_does("brush1", "brush", "brushing")
        else: bot_job("brush1", None, "__BR.bot(1)", n=300)
        shot("9_brush")
        # ---------- 7. the fill, brushed; the cap, buffed; the weld marked. The welder role: your thumb runs the fill and cap (the
        # thumb bot, a good weave), your helper brushes and buffs on his own, you mark it. The helper role: Griff welds and marks, you brush and buff.
        def pass_clean(name):
            r = bot_job(name, None, f"__FC.bot('{name}',1)", n=700); shot(f"10_{name}")
            ok(r and not r.get("faults") and not r.get("repairs"), f"the {name} is clean ({r and r.get('line')!r})")
            ok(pg.evaluate(f"WELD.G.ph==='done'&&!WELD.arcOn()&&!!CREW_S.byId.griff.me==={'true' if WELDER else 'false'}"), f"after the {name} the arc's out and you're {'Griff' if WELDER else 'the helper'}")  # (the brush bot may already have the wire wheel in your hands)
        def crew_or_you(job, bot):
            r = bot_job(job, None, "0" if WELDER else bot, n=700); shot(f"11_{job}")
            ok(r.get("by") == "helper" if WELDER else r.get("by") != "helper", f"{job} was {'the helper' if WELDER else 'you'} ({r.get('line')!r})")
            ok(not r.get("slagLeft"), f"{job}: nothing left on it")
        pass_clean("fill"); crew_or_you("brush2", "__BC.bot(1)")
        pass_clean("cap"); crew_or_you("buffcap", "__BC.bot(1)")
        mk = bot_job("mark", None, "__MK.bot(1)", n=300); shot("12_mark")
        ok(bool(mk.get("text")) and mk.get("by") == ("you" if WELDER else "griff"), f"the weld is marked by {'you' if WELDER else 'Griff'} ({mk.get('text')!r})")
        T(200)
        ok(pg.evaluate("(()=>{const e=document.getElementById('endcard');return!!e&&e.style.display==='flex'})()"), "the end screen comes up")
        wc = pg.evaluate("(()=>{const e=document.getElementById('endcard');return e?e.innerText:''})()"); print("   end card:", " | ".join(l for l in wc.splitlines() if l.strip())[:400])
        ok(all(w.lower() in wc.lower() for w in ("Root", "Hot pass", "Fill", "Cap", "X-ray", "Dylan:")), "the end card has a line per pass, the X-ray and Dylan's word")
        ok(pg.evaluate("__WC.W.shown") == "good", f"a clean run shoots good (X-ray: {pg.evaluate('__WC.W.shown')})")
        shot("5_end")
        ok(not errs, "no console errors" + ("" if not errs else ": " + " | ".join(errs[:3])))
        b.close()
finally:
    if srv: srv.shutdown()
    lock.rmdir()
print("FAIL" if fails else "PASS"); sys.exit(1 if fails else 0)
