"""The human-like player: the whole game from the title screen, the way a first-timer plays it on a phone held upright.
Real touches (or mouse/keys on a computer) only: no teleports, no auto-players, no code calls into the jobs. It decides what to do from what
a person can see: the job card's words, the orange button, arrows and edge pointers on screen, and the thing each job puts in front of you
(the pipe end, the crater, Griff's glove, the dial...). The game's state is read only to know where those things are on screen.

The hiccup detector (the plan's rules) stops the run at the first hiccup, with a screenshot and the reason:
  stuck (8 s with no orange button, no tool in your hands, no panel, and no arrow or pointer on screen) · the card and the button disagree
  · a caption or banner covers the button or another message · the tool is more than 25 px off your thumb for half a second (rim jobs)
  · a job takes more than its time budget · any console error.
Steps still being rebuilt (the clamp's hi-lo screws, the gap) are played by the game's own auto-player and the run is then marked
NOT CLEAN: it can't count toward the 10 clean runs until those steps are hand-played too.

Usage (from welders-helper/): python -I tests/check_play_human.py [--mode=upright|phone|android|desktop] [--seed=N] [--style=careful|sloppy|
  twothumbs|backout|straytaps|mix] [--url=...] [--stop=<job title>] [--role=welder] [--flaw=tight|open|hilo|none] [--clamp=notack] [--shift=day|night] [--look=1|0]   -> concepts/site/out/human_<mode>_<seed>/ (pictures + sheet.png)"""
import sys, pathlib, threading, functools, http.server, socketserver, time, math, json, random
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cdn_cache  # three.js from a disk cache: a stalled CDN fetch hung the load for 5 minutes
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--")); MODE = opt.get("mode", "upright"); SEED = int(opt.get("seed", "1"))
W, H = {"phone": (844, 390), "upright": (390, 844), "android": (412, 915)}.get(MODE, (1280, 720)); TOUCH = MODE in ("phone", "upright", "android")
rng = random.Random(SEED)
STYLES = ["careful", "sloppy", "twothumbs", "backout", "straytaps"]
STYLE = opt.get("style", "mix"); STYLE = STYLES[(SEED - 1) % len(STYLES)] if STYLE == "mix" else STYLE
SHIFT = opt.get("shift", ""); LOOKQ = opt.get("look", "")  # --shift=day|night (default: the title card's own choice), --look=1 comic, 0 realistic
out = root / "site" / "out" / (f"human_{MODE}_{SEED}" + ("_welder" if opt.get("role") == "welder" else "") + (f"_{SHIFT}" if SHIFT else "") + ("_real" if LOOKQ == "0" else "")); out.mkdir(parents=True, exist_ok=True)
for f in out.glob("*.png"): f.unlink()
srv = None; url = opt.get("url")
if not url:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    socketserver.ThreadingTCPServer.daemon_threads = True; srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?mode=crew"
ROLE = opt.get("role", "helper")
url += ("&" if "?" in url else "?") + f"manual=1&ui=1&seed={SEED}" + (f"&role={ROLE}" if ROLE != "helper" else "") + (f"&shift={SHIFT}" if SHIFT else "") + (f"&look={LOOKQ}" if LOOKQ else "")
url += (f"&flaw={opt['flaw']}" if opt.get("flaw") else "") + ("&clamp=notack" if ROLE == "welder" and opt.get("clamp") == "notack" else "")  # the welder role starts past the clamp pick
lock = root / "site" / "out" / ".render.lock"
while True:
    try: lock.mkdir(); break
    except FileExistsError:
        if time.time() - lock.stat().st_mtime > 300: lock.rmdir()
        else: time.sleep(2)
class Hiccup(Exception): pass
class RanOff(Exception): pass  # Dylan ran you off (3 strikes): the next morning you head back out and pick the job up again
fallbacks = []; log = []; shots = []
def say(*a): s = " ".join(str(x) for x in a); log.append(s); print(s, flush=True)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=TOUCH, is_mobile=TOUCH)
        cdn_cache.use(ctx)
        pg = ctx.new_page(); cdp = ctx.new_cdp_session(pg); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.goto(url); pg.wait_for_function("window.ready===true", timeout=300000)
        E = pg.evaluate
        clock = [0.0]
        # ---------------- what's on screen
        SCREEN = """(()=>{const t=id=>{const e=typeof id==='string'?document.getElementById(id):id;if(!e)return null;const s=getComputedStyle(e);
          if(s.display==='none'||+s.opacity<.05||s.visibility==='hidden')return null;const r=e.getBoundingClientRect();if(r.width<2)return null;
          return{t:e.innerText.replace(/\\n+/g,' | ').slice(0,160),r:[r.x,r.y,r.right,r.bottom]}};
          const rings=[];const cones=[];scene.traverse(o=>{if(o.isMesh&&o.geometry&&o.geometry.type==='RingGeometry'&&o.visible&&o.material&&o.material.color&&o.material.color.r>.9&&o.material.color.b<.4){const w=o.getWorldPosition(new THREE.Vector3()),s=w.clone().project(cam);rings.push({x:w.x,z:w.z,on:Math.abs(s.x)<.95&&Math.abs(s.y)<.95&&s.z<1})}
            if(o.isMesh&&o.geometry&&o.geometry.type==='ConeGeometry'&&o.material&&o.material.color&&o.material.color.r>.9&&o.material.color.b<.4){let v=true,q=o;while(q){if(!q.visible)v=false;q=q.parent}
            if(v){const w=o.getWorldPosition(new THREE.Vector3()),s=w.clone().project(cam);cones.push({x:w.x,z:w.z,on:Math.abs(s.x)<.95&&Math.abs(s.y)<.95&&s.z<1})}}});
          const ptr=[...document.querySelectorAll('[data-guide]')].filter(e=>getComputedStyle(e).display!=='none').map(e=>({x:+e.dataset.x,z:+e.dataset.z}));
          const panel=!!(window.AMPS&&AMPS.on())||!!(document.getElementById('sigpad')&&getComputedStyle(document.getElementById('sigpad')).display!=='none');
          const low=['wbtn','sigpad','apanel','fchip','fpanel','tstrip','ldpanel','hpanel','rglens','rgpanel','tpanel','tdone','hint','wtip','hring'].map(id=>{const b=t(id);return b&&{id,r:b.r}}).filter(Boolean);
          const grab=['fpanel','fchip','lpanel','tpanel','ldpanel','hpanel','rgpanel','rglens','wtip','wcue','hring','guidePtr','say','uiBanner'].filter(id=>{const e=document.getElementById(id);if(!t(id))return false;
            return getComputedStyle(e).pointerEvents!=='none'||[...e.querySelectorAll('*')].some(c=>getComputedStyle(c).pointerEvents!=='none')});
          return{grab,low,card:t('uiJob'),act:t('act'),say:t('say'),ban:t('uiBanner'),done:t('tdone'),back:t('tback'),wb:t('wbtn'),end:t('endcard'),
            tool:!!PLAY.tool,panel,cones,rings,ptr,x:__P.S.x,z:__P.S.z,yaw:__P.S.yaw,runoff:(()=>{const r=document.getElementById('runoff');return !!r&&r.style.display==='flex'})(),paused:!!PLAY.paused,title:UI&&UI.screen}})()"""
        def look(): return E(SCREEN)
        def shot(name):
            E("tick(.05,1,true)&&0"); k = len(shots) + 1; f = out / f"{k:03d}_{name}.png"; pg.screenshot(path=str(f)); shots.append(f); return f
        # ---------------- the hiccup detector, run every step
        D = {"stuck": 0.0, "job": None, "jobT": 0.0, "off": 0.0}
        BUDGET = 240.0  # game seconds for any one job, generous; a careful thumb takes 10-120
        def card_title(s): return (s["card"]["t"].split(" | ")[1] if s["card"] and " | " in s["card"]["t"] else "")
        def hit(a, c): return a and c and not (a["r"][2] <= c["r"][0] or c["r"][2] <= a["r"][0] or a["r"][3] <= c["r"][1] or c["r"][3] <= a["r"][1])
        KEEP = "keep-going" in opt  # baseline audits: log the hiccups you can carry on from, stop only when truly stuck
        def hiccup(why, fatal=True):
            f = shot("HICCUP"); say(f"HICCUP at {clock[0]:.1f} s ({card_title(look()) or '-'}): {why}  [{f.name}]")
            if fatal or not KEEP: raise Hiccup(why)
        def watch(dt):
            if errs: hiccup("console error: " + errs[0][:200])
            s = look()
            if s.get("runoff"):  # a running gag, not a game over: wait for the morning phone screen, head back out
                if D.get("ro_busy"): return s  # already handling it: the tap below steps the world, which comes back here
                D["ro_busy"] = True; D["runoffs"] = D.get("runoffs", 0) + 1; say(f"   run off by Dylan (time {D['runoffs']}): heading back out in the morning"); shot("runoff")
                try:
                    for _ in range(12):  # the phone screen and its button come up about 3 s after the stamp (real time)
                        pg.wait_for_timeout(1000)
                        if tap_el("#runoff .uiB.main"): E("tick(.05,4,false)&&0")
                        if not E("(()=>{const r=document.getElementById('runoff');return !!r&&r.style.display==='flex'})()"): break
                    else: hiccup("the run-off screen never let you head back out")
                finally: D["ro_busy"] = False
                say("   tapped Head back out"); E("tick(.05,20,false)&&0"); D["stuck"] = 0.0; D["jobT"] = 0.0; raise RanOff()
            if s["title"] or s["paused"] or s["end"]: D["stuck"] = 0; return s
            ct = card_title(s)
            if ct != D["job"]: D["job"] = ct; D["jobT"] = 0.0
            D["jobT"] += dt
            if D["jobT"] > BUDGET: hiccup(f"the job '{ct}' has taken over {BUDGET:.0f} s")
            on_screen_pointer = any(c["on"] for c in s["cones"] + s["rings"]) or bool(s["ptr"])
            if s["act"] or s["tool"] or s["panel"] or s["wb"] or on_screen_pointer or helper_busy(s): D["stuck"] = 0.0
            else:
                D["stuck"] += dt
                if D["stuck"] > 8: hiccup("stuck: 8 s with no orange button, no tool in hand and no arrow or pointer on screen")
            k = (s["ban"] or {}).get("t", "")[:20] + (s["say"] or {}).get("t", "")[:20] + str(bool(s["act"]))
            if k != D.get("ovk"):  # report each overlap once
                D["ovk"] = k
                if hit(s["ban"], s["act"]): hiccup("the banner covers the orange button", fatal=False)
                for g in s["grab"]: hiccup(f"#{g} is showing and would swallow a touch on the work under it", fatal=False)
                if hit(s["say"], s["act"]): hiccup("a caption covers the orange button", fatal=False)
                if hit(s["ban"], s["say"]): hiccup(f"the banner covers the caption ('{s['say']['t'][:50]}')", fatal=False)
                for b in s["low"]:
                    if hit(s["say"], b): hiccup(f"a caption covers #{b['id']} ('{s['say']['t'][:40]}')", fatal=False)
                    if hit(s["card"], b): hiccup(f"the job card overlaps #{b['id']}", fatal=False)
            return s
        def helper_busy(s): return "YOUR HELPER'S" in ((s["card"] or {}).get("t") or "").upper()  # the welder role: his job, you wait
        def T(n=1, draw=False):  # step the world n frames of 50 ms, watching for hiccups every 4 frames
            while n > 0:
                k = min(4, n); n -= k
                E(f"tick(.05,{k},{'true' if draw and n == 0 else 'false'})&&0"); clock[0] += .05 * k; watch(.05 * k)
        # ---------------- hands
        def ts(kind, x=0, y=0, i=5):
            if TOUCH:
                pts = {} if not hasattr(ts, "held") else ts.held; ts.held = pts
                if kind == "touchEnd":  # CDP lifts the fingers listed in a touchEnd, so list only the one lifting
                    if i not in pts: return
                    v = pts.pop(i); cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": v[0], "y": v[1], "id": i}]}); return
                pts[i] = (x, y)
                cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": v[0], "y": v[1], "id": k} for k, v in pts.items()]})
                E("new Promise(r=>requestAnimationFrame(()=>r(0)))")  # the browser hands touches over on its next frame, as on a phone
            elif i in (5, 2):
                if kind == "touchStart": pg.mouse.move(x, y); pg.mouse.down()
                elif kind == "touchMove": pg.mouse.move(x, y)
                else: pg.mouse.up()
        def tap(x, y): ts("touchStart", x, y); T(1); ts("touchEnd"); T(1)
        def tap_el(sel):
            r = E(f"(()=>{{const e=document.querySelector({json.dumps(sel)});if(!e||getComputedStyle(e).display==='none')return null;const r=e.getBoundingClientRect();return r.width?[r.x+r.width/2,r.y+r.height/2]:null}})()")
            if r: tap(*r)
            return r
        def press_act():
            if TOUCH or rng.random() < .5: return tap_el("#act")
            pg.keyboard.press("KeyE"); T(2); return True
        thumb2 = [False]
        def rest_second_thumb(on):  # style twothumbs: a left thumb resting low-left while you work
            if STYLE != "twothumbs" or not TOUCH or on == thumb2[0]: return
            if on: ts("touchStart", W * .12, H * .9, 9)
            else: ts("touchEnd", i=9)
            thumb2[0] = on
        def stray_tap():
            if STYLE == "straytaps" and rng.random() < .25: tap(rng.uniform(.1, .9) * W, rng.uniform(.25, .75) * H); T(4)
        def wob(): return 1 + (rng.uniform(-.15, .15) if STYLE == "sloppy" else rng.uniform(-.03, .03))
        def proj(x, y, z):
            return E(f"(()=>{{const v=new THREE.Vector3({x},{y},{z}).project(cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight,v.z<1]}})()")
        # ---------------- walking: look for the orange arrow (or the edge pointer), walk to it
        GAIN = [None]
        def drag_look(px):
            x0, y0 = W * .75, H * .45; ts("touchStart", x0, y0, 3) if TOUCH else (pg.mouse.move(x0, y0), pg.mouse.down())
            for i in range(1, 7):
                ts("touchMove", x0 + px * i / 6, y0, 3) if TOUCH else pg.mouse.move(x0 + px * i / 6, y0); T(1)
            ts("touchEnd", i=3) if TOUCH else pg.mouse.up(); T(2)
        def turn_to(yw):
            if GAIN[0] is None:
                y0 = look()["yaw"]; drag_look(60); GAIN[0] = (look()["yaw"] - y0) / 60 or -.0052
            for _ in range(8):
                e = math.atan2(math.sin(yw - look()["yaw"]), math.cos(yw - look()["yaw"]))
                if abs(e) < .1: return
                drag_look(max(-260, min(260, e / GAIN[0])))
        def step_walk(dx, dz, k):
            turn_to(math.atan2(-dx, -dz))
            if TOUCH: ts("touchStart", W * .2, H * .8, 1); ts("touchMove", W * .2, H * .8 - 55, 1); T(k); ts("touchEnd", i=1)
            else: pg.keyboard.down("KeyW"); T(k); pg.keyboard.up("KeyW")
            T(2)
        def find_pointer():
            s = look()
            for c in s["rings"]:  # the ring on the snow: where to stand
                if c["on"]: return c
            for c in s["cones"]:
                if c["on"]: return c
            if s["ptr"]: return s["ptr"][0]
            return None
        def walk_until_button(why, max_legs=40):
            """Walk toward the arrow/pointer until the orange button comes up. Turn round to look for it if none is on screen."""
            last = None; blocked = 0
            for leg in range(max_legs):
                s = look()
                if s["act"] and s["act"]["t"].upper().startswith("STEP OVER"):  # the pipe's in the way: step over it like a person would, then keep walking
                    say("  stepping over the pipe"); press_act(); T(40); continue
                if s["act"]: return True
                tgt = find_pointer()
                if not tgt:
                    step = 110; turns = int(2 * math.pi / abs((GAIN[0] or -.0052) * step)) + 1
                    for k in range(turns):  # look all the way round for it, like a person would
                        drag_look(step); tgt = find_pointer()
                        if tgt: break
                if not tgt: hiccup(f"{why}: no arrow or pointer anywhere, even turning all the way round")
                dx, dz = tgt["x"] - s["x"], tgt["z"] - s["z"]; d = math.hypot(dx, dz)
                if last and math.hypot(s["x"] - last[0], s["z"] - last[1]) < .03:
                    blocked += 1; a = math.atan2(-dx, -dz) + (1.2 if blocked % 2 else -1.2); step_walk(-math.sin(a), -math.cos(a), 10)  # side-step round it
                    if blocked > 6: hiccup(f"{why}: can't walk to the arrow at ({tgt['x']:.1f},{tgt['z']:.1f}), blocked at ({s['x']:.2f},{s['z']:.2f})")
                else: blocked = 0
                last = (s["x"], s["z"])
                if d < .35:  # at the arrow and still no button: step round it a little
                    step_walk(math.cos(leg), math.sin(leg), 4); continue
                step_walk(dx, dz, max(2, min(16, int(d / .07))))
            hiccup(f"{why}: walked {max_legs} legs and the orange button never came up")
        def maybe_backout(name):
            if STYLE == "backout" and rng.random() < .5 and look()["back"]:
                say(f"   (backs out of {name} mid-way, then comes back)"); tap_el("#tback"); T(30)
                s = look()
                if not s["act"]: walk_until_button(f"coming back to {name}")
                press_act(); T(30)
        # ---------------- the rim jobs: your thumb round the pipe end (or the joint)
        def rim_job(name, z, done_js, ph_js=None, inner=1.0, turns=40, then_done=True):
            T(16); rest_second_thumb(True)
            a = rng.uniform(0, 6.28); backed = False; t_off = 0.0
            for lap in range(turns):
                g = E(f"(()=>{{const P=v=>{{const s=v.project(cam);return[(s.x+1)/2*innerWidth,(1-s.y)/2*innerHeight]}};return{{c:P(new THREE.Vector3(0,PY,{z}))}}}})()")
                def fpos(a):
                    r = proj(math.sin(a) * PR_ * inner, PY_ + math.cos(a) * PR_ * inner, z); cx, cy = g["c"]; dx, dy = (r[0] - cx) * wob(), (r[1] - cy) * wob()
                    k = 1.0
                    for lim, d, c0 in ((W - 24, dx, cx), (24, dx, cx), (H - 24, dy, cy), (24, dy, cy)):
                        if d and ((lim > c0 and d > 0) or (lim < c0 and d < 0)): k = min(k, (lim - c0) / d)
                    return cx + dx * max(.05, k), cy + dy * max(.05, k), math.hypot(r[0] - cx, r[1] - cy)
                x, y, R = fpos(a); ts("touchStart", x, y, 2); T(3)
                steps = 60 if STYLE != "sloppy" else rng.randint(40, 90)
                for i in range(steps):
                    a += 2 * math.pi / steps * (1 if STYLE != "sloppy" or rng.random() > .1 else -.5); x, y, R = fpos(a); ts("touchMove", x, y, 2); T(1)
                    if i % 8 == 0 and E(done_js): break
                    if ph_js and i > 6 and PLAY_TOOL():
                        t = E(ph_js); e = abs(math.atan2(math.sin(a - t), math.cos(a - t))) * min(R, min(W, H) / 2)
                        t_off = t_off + .05 if e > 25 else 0.0
                        if t_off >= .5 and not D.get("off_" + name): D["off_" + name] = 1; hiccup(f"{name}: the tool is {e:.0f} px off your thumb for half a second", fatal=False)
                    if STYLE == "sloppy" and rng.random() < .02: T(rng.randint(4, 12))
                ts("touchEnd", i=2); T(4)
                if lap == 0: shot(f"{name}_working")
                if not backed and lap == 1: backed = True; maybe_backout(name)
                if E(done_js): break
                s = look()
                if then_done and s["done"]: tap_el("#tdone"); T(30)
                if E(done_js): break
                stray_tap()
            rest_second_thumb(False)
        PR_ = E("PR"); PY_ = E("PY")
        def PLAY_TOOL(): return E("!!PLAY.tool&&PLAY.tool.cam&&true")
        # ---------------- the jobs, chosen by what the card says
        def job_done(n): return E(f"!!PLAY.job.{n}")
        def do_until(n, fn, limit=60):
            for _ in range(limit):
                if job_done(n): return
                fn()
            hiccup(f"{n}: still not done after trying {limit} times")
        def frost(): rim_job("frost", .02, "!!PLAY.job.thaw", "__T.G.ph")
        def buff(): do_until("buff", lambda: (rim_job("buff", 0, "!!PLAY.job.buff", "__B.G.ph"), (not job_done("buff") and look()["act"]) and (press_act(), T(20))), 6)
        def land():
            rim_job("land", 0, "!!PLAY.job.land||__LD.G.phase==='file'", "__LD.G.ph")
            if not job_done("land"): rim_job("land_file", 0, "!!PLAY.job.land", None, inner=.93)
        CLAMP = opt.get("clamp", "tack")
        def strip_pick(k):  # tap a tool's picture on the strip (if it isn't already the one in your hand)
            if E("PLAY.strip.on&&PLAY.strip.sel") == k: return
            q = E(f"PLAY.strip.spot('{k}')")
            if not q or not (0 < q["x"] < W and 0 < q["y"] < H): hiccup(f"the {k} isn't on the tool strip to pick")
            tap(q["x"], q["y"]); T(4)
        def swipe(x0, y0, x1, y1, n=3):
            ts("touchStart", x0, y0, 2)
            for k in range(1, n + 1): ts("touchMove", x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n, 2)
            ts("touchEnd", i=2); T(12)
        def hang():
            T(10)
            if E("__F.G.ph") == "pick":  # the two clamps on the skid: tap the one you want
                q = E("__F.spots()")["skid"][CLAMP]
                if not (q and q["z"] < 1 and 0 < q["x"] < W and 0 < q["y"] < H): hiccup(f"hang: the {CLAMP} clamp isn't on screen to tap")
                shot("hang_pick"); tap(q["x"] + rng.uniform(-12, 12), q["y"] + rng.uniform(-12, 12)); T(40)
                for _ in range(20):
                    if not look()["tool"]: break
                    T(10)
                if not look()["act"]: walk_until_button("carrying the clamp to the joint")
                shot("hang_carry"); press_act(); T(30)
            for _ in range(6):  # tap the joint to set it over (again if Kurt says it's off centre)
                if job_done("hang"): return
                if E("__F.G.ph") in ("aim", "aim2"):
                    q = E("__F.spots()")["joint"]; j = 25 if STYLE == "sloppy" else 6
                    if not (0 < q["x"] < W and 0 < q["y"] < H): hiccup("hang: the joint isn't on screen to tap")
                    tap(q["x"] + rng.uniform(-j, j), q["y"] + rng.uniform(-j, j)); T(30); shot("hang_set"); continue
                T(20)
            if not job_done("hang"): hiccup("hang: the clamp never went on")
        def signal():
            T(20); KEYS = {"hoist": "ArrowUp", "lower": "ArrowDown", "left": "ArrowLeft", "right": "ArrowRight", "stop": "Space"}
            def screen_of(w): return w if w not in ("left", "right") else E(f"__L.worldSide('{w}')==='{w}'?'{w}':'{'left' if w == 'right' else 'right'}'")
            held = None; gest = None; ga = 0.0; wait = 0.0
            def hold(s_):
                if TOUCH:
                    r = E(f"(()=>{{const e=document.querySelector('#sigpad [data-s={s_}]').getBoundingClientRect();return[e.x+e.width/2,e.y+e.height/2]}})()"); ts("touchStart", r[0], r[1], 2)
                else: pg.keyboard.down(KEYS[s_])
            def let_go(s_):
                if TOUCH: ts("touchEnd", i=2)
                else: pg.keyboard.up(KEYS[s_])
            for i in range(2400):  # reading the target panel like a player would
                L = E("({ex:__L.G.ex||0,ey:__L.G.ey||0,vx:__L.L.vx,vy:__L.L.vy,sig:__L.G.sig,stopT:__L.G.stopT||0,done:!!__L.G.result})")
                if L["done"] or job_done("lineup"): break
                ex, ey, vx, vy = L["ex"], L["ey"], L["vx"], L["vy"]; px, py = ex + vx * 1.6, ey + vy * 1.2; want = None
                if abs(py) > .025: want = "lower" if py > 0 else "hoist"
                elif abs(px) > .025: want = "right" if px < 0 else "left"
                elif abs(vx) > .02: want = "stop"
                if math.hypot(ex, ey) < .022 and abs(vx) < .03 and abs(vy) < .03: want = None
                if want == "stop" and L["sig"] == "stop" and L["stopT"] > .3: want = None
                close = (want in ("hoist", "lower") and abs(ey) < .1) or (want in ("left", "right") and abs(ex) < .15); wait -= .05
                if close:
                    if gest == want and ga > max(.1, min(.6, 6 * (abs(ey) if want in ("hoist", "lower") else abs(ex)))): want = None; wait = 1.4
                    elif gest != want and wait > 0: want = None
                if want != gest:
                    if held: let_go(held); held = None
                    gest, ga = want, 0.0
                    if want: held = screen_of(want); hold(held)
                if want: ga += .05
                T(1)
                if i == 120: shot("signal_working")
            if held: let_go(held)
            T(40)
        def fallback(name, js, n):
            fallbacks.append(name); say(f"   NOT HAND-PLAYED: {name} (being rebuilt in Phase 4), the game's auto-player does it")
            E(js)
            for _ in range(n):
                if job_done(name): return
                T(20)
            hiccup(f"{name}: never finished")
        def circle_at(x, y, turns, r=42):  # thumb circles clockwise round a point on screen
            ts("touchStart", x, y - r, 2); a = 0.0; n = max(1, int(abs(turns) * 14)); sg = 1 if turns > 0 else -1
            for k in range(n): a += sg * 2 * math.pi / 14 * wob(); ts("touchMove", x + math.sin(a) * r, y - math.cos(a) * r, 2); T(1)
            ts("touchEnd", i=2); T(3)
        def fit():
            T(20)
            for _ in range(4):  # lock: thumb on the lever's grip, pull it round its pivot down past centre till it snaps
                sp = E("__F.spots()")
                if sp["shutDone"] or sp["ph"] != "shut": break
                P, U, D = sp["pivot"], sp["lever"], sp["down"]; R = math.hypot(U["x"] - P["x"], U["y"] - P["y"])
                a0 = math.atan2(U["x"] - P["x"], -(U["y"] - P["y"])); a1 = math.atan2(D["x"] - P["x"], -(D["y"] - P["y"])); span = math.atan2(math.sin(a1 - a0), math.cos(a1 - a0))
                if R < 20: hiccup("fit: the lever is too small on screen to pull", fatal=False); R = 40
                ts("touchStart", U["x"], U["y"], 2); T(2)
                for k in range(1, 25):
                    a = a0 + span * 1.15 * k / 24 * wob(); ts("touchMove", P["x"] + math.sin(a) * R, P["y"] - math.cos(a) * R, 2); T(1)
                ts("touchEnd", i=2); T(20)
                if _ == 0: shot("fit_lever")
            T(40); tgt = E("PLAY.gapMM()"); hi = tgt + .8
            for _ in range(160):  # the gap: spacing wedge in the tight spot, drive it with the 4 lb hammer, trim with the ball-peen, rod-stub it, knock it out
                if job_done("fit"): return
                sp = E("__F.spots()"); g = sp["gap"]; ph = sp["ph"]
                if ph == "wedge":
                    strip_pick("spacing"); q = g["tightPt"]
                    if not (q and q["z"] < 1 and 0 < q["x"] < W and 0 < q["y"] < H): hiccup("gap: the tight spot isn't on screen to tap")
                    tap(q["x"], q["y"]); T(20); shot("gap_wedge"); continue
                if ph in ("hammer", "pull"):
                    h, i_ = g["head"], g["inn"]
                    if ph == "hammer" and g["g"] is not None and tgt - .1 <= g["g"] <= hi - .1 and look()["done"]: tap_el("#tdone"); T(20); continue  # reads right: Rod stub
                    if not h: T(10); continue
                    ux, uy = i_["x"] - h["x"], i_["y"] - h["y"]; L = math.hypot(ux, uy) or 1; ux, uy = ux / L, uy / L
                    if ph == "pull" or (g["g"] is not None and g["g"] > hi - .1):  # knock it out, or back it off: swipe across the wedge head
                        strip_pick("drill"); swipe(h["x"] + uy * 70, h["y"] - ux * 70, h["x"] - uy * 70, h["y"] + ux * 70)
                        if ph == "pull": T(30); shot("gap_out")
                        continue
                    strip_pick("drill" if g["g"] is None or g["g"] < tgt - .35 else "peen")
                    j = rng.uniform(-.15, .15) if STYLE == "sloppy" else 0; vx, vy = ux - uy * j, uy + ux * j
                    swipe(h["x"] - vx * 50, h["y"] - vy * 50, h["x"] + vx * 110, h["y"] + vy * 110); continue
                if ph == "stub":  # slide your finger along the gap to run the stub round
                    a_, b_ = g["stubA"], g["stubB"]; tx, ty = b_["x"] - a_["x"], b_["y"] - a_["y"]; L = math.hypot(tx, ty) or 1
                    x, y = min(W - 30, max(30, (a_["x"] + b_["x"]) / 2)), min(H - 30, max(30, (a_["y"] + b_["y"]) / 2)); ts("touchStart", x, y, 2)
                    for k in range(1, 9): ts("touchMove", x + tx / L * 9 * k, y + ty / L * 9 * k, 2); T(1)
                    ts("touchEnd", i=2); T(2); continue
                T(10)
            hiccup("fit: still not finished after 160 goes")
        def hilo():
            T(20); kind = "jack" if CLAMP == "notack" else "hilo"
            for _ in range(120):
                if job_done("hilo"): return
                sp = E("__F.spots()")
                if sp["ph"] != "hilo": T(20); continue
                hw, hs = sp["hw"], sp["high"]
                if not hw or (abs(math.atan2(math.sin(hw["a"] - hs["slot"]), math.cos(hw["a"] - hs["slot"]))) > .01 and hw["v"] < .5):  # set it on the high side, by the ring
                    strip_pick(kind); q = hs["pt"]
                    if not (q["z"] < 1 and 0 < q["x"] < W and 0 < q["y"] < H): hiccup("hilo: the high side isn't on screen to tap")
                    tap(q["x"], q["y"]); T(20); shot("hilo_set"); continue
                v = hw["v"]
                if kind == "jack" and (v > .05 or v < -.4):  # thumb round the T-handle: clockwise runs it in
                    strip_pick("jack"); c = sp["jackHub"]
                    if not c: T(10); continue
                    circle_at(c["x"], c["y"], max(-1.0, min(1.0, v / .5 + (.1 if v > 0 else -.1)))); continue
                if kind == "hilo" and (v > .05 or v < -.4):
                    h, i_ = sp["gap"]["head"], sp["gap"]["inn"]
                    if not h: T(10); continue
                    ux, uy = i_["x"] - h["x"], i_["y"] - h["y"]; L = math.hypot(ux, uy) or 1; ux, uy = ux / L, uy / L
                    if v < -.4: strip_pick("drill"); swipe(h["x"] + uy * 70, h["y"] - ux * 70, h["x"] - uy * 70, h["y"] + ux * 70); continue
                    strip_pick("drill" if v > 1.2 else "peen"); swipe(h["x"] - ux * 50, h["y"] - uy * 50, h["x"] + ux * 110, h["y"] + uy * 110); continue
                if sp["worst"]["mm"] >= 1.6:  # flush at the wedge but out elsewhere: knock the joint into line where it's high
                    strip_pick("drill"); q = hs["tapPt"]; swipe(q["x"] + 30, q["y"] - 60, q["x"], q["y"]); continue
                T(10)
            hiccup("hilo: still not finished after 120 goes")
        def unclamp():  # the hi-lo gear out, the lever up round its pivot, tap the clamp to lift it, carry it back to the skid
            T(20); shot_lift = False
            for _ in range(80):
                if job_done("unclamp"): return
                g = E("({on:__F.G.on,carry:__F.G.carry})")
                if not g["on"] and g["carry"]:
                    if not look()["act"]: walk_until_button("carrying the clamp back to the skid")
                    shot("unclamp_carry"); press_act(); T(40); continue
                sp = E("__F.spots()"); ph = sp["ph"]
                if ph == "wout":
                    hw = sp["hw"]
                    if hw and hw["k"] == "jack":  # thumb round the T-handle the other way
                        strip_pick("jack"); c = sp["jackHub"]
                        if not c: T(10); continue
                        circle_at(c["x"], c["y"], -1.0); T(6); continue
                    h, i_ = sp["gap"]["head"], sp["gap"]["inn"]
                    if not h: T(10); continue
                    ux, uy = i_["x"] - h["x"], i_["y"] - h["y"]; L = math.hypot(ux, uy) or 1; ux, uy = ux / L, uy / L
                    strip_pick("drill"); swipe(h["x"] + uy * 70, h["y"] - ux * 70, h["x"] - uy * 70, h["y"] + ux * 70); T(20); shot("unclamp_wedge"); continue
                if ph == "lift":  # thumb on the grip, push it back up round its pivot
                    P, U, D = sp["pivot"], sp["lever"], sp["up"]; R = math.hypot(U["x"] - P["x"], U["y"] - P["y"])
                    a0 = math.atan2(U["x"] - P["x"], -(U["y"] - P["y"])); a1 = math.atan2(D["x"] - P["x"], -(D["y"] - P["y"])); span = math.atan2(math.sin(a1 - a0), math.cos(a1 - a0))
                    if R < 20: hiccup("unclamp: the lever is too small on screen to push", fatal=False); R = 40
                    ts("touchStart", U["x"], U["y"], 2); T(2)
                    for k in range(1, 25):
                        a = a0 + span * 1.15 * k / 24 * wob(); ts("touchMove", P["x"] + math.sin(a) * R, P["y"] - math.cos(a) * R, 2); T(1)
                        if k == 12 and not shot_lift: shot_lift = True; shot("unclamp_lever")
                    ts("touchEnd", i=2); T(20); continue
                if ph == "off":
                    q = sp["pivot"]
                    if not (0 < q["x"] < W and 0 < q["y"] < H): hiccup("unclamp: the clamp isn't on screen to tap")
                    shot("unclamp_off"); tap(q["x"] + rng.uniform(-8, 8), q["y"] + rng.uniform(-8, 8)); T(40); continue
                T(10)
            hiccup("unclamp: still not finished after 80 goes")
        def preheat():
            T(16); rest_second_thumb(True); g = E("__H.ring()")  # the clock ring on screen round the joint
            if not g: hiccup("preheat: no clock ring on screen to put your thumb on")
            cx, cy, rr = g["x"], g["y"], g["r"]; a = rng.uniform(0, 6.28); ts("touchStart", cx + rr * math.sin(a), cy - rr * math.cos(a), 2)
            for i in range(2400):
                if job_done("preheat"): break
                s = look()
                if s["done"] and not E("__H.G.stick"):
                    ts("touchEnd", i=2); shot("preheat_hot"); tap_el("#tdone"); T(60); ts("touchStart", cx + rr * math.sin(a), cy - rr * math.cos(a), 2); continue
                a += .2 * wob(); r2 = rr * (1 + (rng.uniform(-.2, .2) if STYLE == "sloppy" else 0)); ts("touchMove", cx + r2 * math.sin(a), cy - r2 * math.cos(a), 2); T(1)
                if i > 8 and not s["done"]:
                    t = E("__H.G.ph"); e = abs(math.atan2(math.sin(a - t), math.cos(a - t))) * rr; D["phoff"] = D.get("phoff", 0) + .05 if e > 25 else 0
                    if D["phoff"] >= .5 and not D.get("off_preheat"): D["off_preheat"] = 1; hiccup(f"preheat: the flame is {e:.0f} px off your thumb for half a second", fatal=False)
                if i == 150: shot("preheat_working")
            ts("touchEnd", i=2); rest_second_thumb(False); T(20)
        def dial(target):
            for _ in range(10):
                d = target - E("AMPS.amps")
                if abs(d) <= 3: break
                cx, cy, rad = E("(()=>{const r=document.querySelector('#apanel canvas').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2,r.width*.36]})()")
                turn = max(-.9, min(.9, d / 30)) * 2 * math.pi; ts("touchStart", cx, cy - rad, 2); T(1)
                for i in range(1, 13): a2 = turn * i / 12; ts("touchMove", cx + math.sin(a2) * rad, cy - math.cos(a2) * rad, 2); T(1)
                ts("touchEnd", i=2); T(2)
            for _ in range(20):
                d = target - E("AMPS.amps")
                if d == 0: break
                tap_el("#apanel .up" if d > 0 else "#apanel .dn")
            shot("amps_dialed"); tap_el("#apanel .set"); T(30)
        def amps(): T(20); dial(E("AMPS.A.want"))
        def helper(name):
            T(30)
            for i in range(900):
                if job_done(name): return
                if E("!!__W.G.gm"):  # you're Griff: the crew hand does the rod changes; you watch the puddle
                    if not D.get("hood_" + name) and E("__W.G.ph") in ("strike", "weld"):
                        D["hood_" + name] = 1; shot(f"{name}_hood")
                        if not E("!!__W.G.lens"): hiccup(f"{name}: the weld view didn't start through the hood", fatal=False)
                    T(15); continue
                g = E("(()=>{const G=__W.G;return{ph:G.ph,stub:!!G.stubOut&&!G.caught,handed:!!G.handed,held:!!G.held,amps:AMPS.on()?{mode:AMPS.A.mode,ask:AMPS.A.ask,base:AMPS.A.base}:null}})()")
                s = look(); ph = g["ph"]
                if g["amps"] and g["amps"]["mode"] == "call": T(12); dial(g["amps"]["base"] + g["amps"]["ask"]); continue
                if s["wb"]: T(rng.randint(6, 16)); say(f"   taps '{s['wb']['t']}'"); tap_el("#wbtn"); T(4); continue
                if ph in ("stub", "final") and g["stub"]:
                    T(rng.randint(6, 14)); sp = E("__W.spots().stub")
                    for _w in range(8):  # a moment for the view to settle
                        if sp and sp[2] and 0 < sp[0] < W and 0 < sp[1] < H: break
                        T(5); sp = E("__W.spots().stub")
                    if not sp or not sp[2] or not (0 < sp[0] < W and 0 < sp[1] < H): hiccup(f"{name}: Griff's hot stub isn't on screen to tap", fatal=False); T(20); continue
                    tap(sp[0], sp[1]); continue
                if ph == "feather":
                    T(6); c = E("__W.spots().crater"); cx, cy = c[0], c[1]; rad = 45 * wob(); ts("touchStart", cx, cy - rad, 2)
                    for k in range(1, 50): a = k * .46; ts("touchMove", cx + math.sin(a) * rad, cy - math.cos(a) * rad, 2); T(1)
                    ts("touchEnd", i=2); T(4); continue
                if ph == "rod" and not g["handed"]:
                    T(rng.randint(6, 12)); sp = E("__W.spots()")
                    def seen(q): return q[2] and 0 < q[0] < W and 0 < q[1] < H
                    for _w in range(8):  # a person gives the view a moment to settle
                        if seen(sp["can"]) and seen(sp["glove"]): break
                        T(5); sp = E("__W.spots()")
                    for k in ("can", "glove"):
                        if not sp[k][2] or not (0 < sp[k][0] < W and 0 < sp[k][1] < H): hiccup(f"{name}: the {'rod can' if k == 'can' else 'glove'} isn't on screen", fatal=False)
                    if not g["held"]: tap(sp["can"][0], sp["can"][1]); T(4); sp = E("__W.spots()")
                    tap(sp["glove"][0], sp["glove"][1]); T(6); continue
                if i == 60: shot(f"{name}_watching")
                T(10)
            hiccup(f"{name}: still going after {900} tries")
        def drag_root(name, done_js):
            T(16); rest_second_thumb(True)
            for lap in range(30):
                if E(done_js): break
                s = look()
                if s["done"] and lap > 4: tap_el("#tdone"); T(30); continue
                d = E("(()=>{const G=__RG.G,s=Math.sin(G.ph),c=Math.cos(G.ph),P=v=>{const q=v.project(cam);return[(q.x+1)/2*innerWidth,(1-q.y)/2*innerHeight]},"
                      "a=P(new THREE.Vector3(s*PR,PY+c*PR,0)),b=P(new THREE.Vector3(Math.sin(G.ph+.05)*PR,PY+Math.cos(G.ph+.05)*PR,0));return[a[0],a[1],b[0]-a[0],b[1]-a[1]]})()")
                L = math.hypot(d[2], d[3]) or 1; ux, uy = d[2] / L, d[3] / L; sg = 1 if (lap // 6) % 2 == 0 else -1
                x, y = min(W - 30, max(30, d[0])), min(H - 30, max(30, d[1])); ts("touchStart", x, y, 2); T(1)
                for k in range(1, 25): ts("touchMove", x + ux * sg * 6 * k * wob(), y + uy * sg * 6 * k * wob(), 2); T(2)
                ts("touchEnd", i=2); T(2)
                if lap == 2: shot(f"{name}_working")
            rest_second_thumb(False); T(20)
        def check():
            T(20); sent = False
            for go in range(80):
                if job_done("check"): return
                s = look()
                if not s["tool"]:  # sent back: he's fixing it; then the button comes back and you look again
                    if helper_busy(s): T(20); continue
                    if not s["act"]: walk_until_button("back to the joint to check it again")
                    say("   checks it again"); press_act(); T(30); continue
                seen = E("__F.CK.seen.map(v=>v||'').join(',')").split(",")  # the gauge's ring: each clock you've looked at, green or red
                if all(seen):
                    red = [i or 12 for i, v in enumerate(seen) if v != "good"]
                    if red and not sent and E("getComputedStyle(document.getElementById('tfix')).display!=='none'"):
                        say(f"   red at {red}: taps Fix it"); shot("check_red"); tap_el("#tfix"); sent = True; T(30); continue
                    say("   all green: taps Good, I'll strike" + (f" (red at {red}, passing it anyway)" if red else "")); shot("check_read"); tap_el("#tdone"); T(30); continue
                ph = E("__F.CK.ph")  # slide along the gap from the stub, along the joint's line on screen
                a = proj(math.sin(ph - .06) * PR_, PY_ + math.cos(ph - .06) * PR_, 0); b_ = proj(math.sin(ph + .06) * PR_, PY_ + math.cos(ph + .06) * PR_, 0)
                tx, ty = b_[0] - a[0], b_[1] - a[1]; L = math.hypot(tx, ty) or 1
                x, y = min(W - 40, max(40, (a[0] + b_[0]) / 2)), min(H - 60, max(60, (a[1] + b_[1]) / 2)); ts("touchStart", x, y, 2); T(1)
                for k in range(1, 17): ts("touchMove", x + tx / L * 14 * k * wob(), y + ty / L * 14 * k * wob(), 2); T(1)
                ts("touchEnd", i=2); T(3)
                if go == 3: shot("check_sliding")
            hiccup("check: still not done after 80 goes")
        def grind(): drag_root("grind", "!!PLAY.job.rootgrind")
        def brush(): drag_root("brush", "!!PLAY.job.brush1")
        # the card's title -> what a person does once the job's in their hands
        JOBS = [("DRY THE FROST OFF", "thaw", frost), ("BUFF THE BEVEL", "buff", buff), ("TOUCH UP THE BEVEL", "buff", lambda: rim_job("touchup", 0, "!PLAY.job.buff.wantTouch", "__B.G.ph")), ("PUT THE LAND ON", "land", land),
                ("SIGNAL THE JOINT IN", "lineup", signal), ("SET THE CLAMP", "hang", hang), ("LOCK IT", "fit", fit),
                ("TAKE OUT THE HI-LO", "hilo", hilo), ("PREHEAT THE JOINT", "preheat", preheat), ("SET GRIFF'S AMPS", "amps", amps), ("HELP GRIFF TACK IT", "tack", lambda: helper("tack")), ("TACK IT", "tack", lambda: helper("tack")), ("PULL THE CLAMP", "unclamp", unclamp), ("SET YOUR AMPS", "amps", amps), ("CHECK THE FIT-UP", "check", check),
                ("HELP GRIFF ROOT THE BAYS", "bays", lambda: helper("bays")), ("ROOT BETWEEN THE BARS", "bays", lambda: helper("bays")),  # the no-tack clamp: root between the bars first
                ("HELP GRIFF ON THE ROOT", "root", lambda: helper("root")), ("RUN THE ROOT", "root", lambda: helper("root")), ("GRIND THE ROOT", "rootgrind", grind),
                ("HOT PASS", "hot", None), ("RUN THE HOT PASS", "hot", None), ("WIRE-BRUSH", "brush1", brush)]
        # ---------------- play
        say(f"human player: {MODE} {W}x{H}, seed {SEED}, style {STYLE}, role {ROLE}")
        shot("title")
        if TOUCH: pg.locator("#uiTitle .uiB.main").tap()
        else: pg.locator("#uiTitle .uiB.main").click()
        pg.wait_for_timeout(3500); T(40); shot("start")
        t0 = time.time(); guard = 0
        while True:
          try:
              guard += 1
              if guard > 80: hiccup("the run went round 80 times without reaching the end")
              s = look()
              if s["end"]: shot("end"); say("reached the end card"); break
              ct = card_title(s); job = next((j for j in JOBS if ct.upper().startswith(j[0])), None)
              if helper_busy(s) and not s["tool"]:
                  if D.get("waitk") != ct: D["waitk"] = ct; say(f"-- {ct} ({clock[0]:.0f} s): your helper's on it, you wait"); shot("helper_working")
                  guard -= 1; T(20); continue  # waiting isn't a lap of the run (the job's own time budget still applies)
              if not job: T(20); continue
              title, name, fn = job
              if fn is None:  # the hot pass: amps first, then rods
                  fn = amps if "WELDER" in ((s["card"] or {}).get("t") or "").upper() or E("__HP.H.ph") == "amps" else (lambda: helper("hot"))
              say(f"-- {ct} ({clock[0]:.0f} s): card says: {(s['card'] or {}).get('t','')[:120]}")
              if s["tool"]:  # the last job's tool may still be easing out of your hands: give it a moment
                  T(40); s = look()
              if s["tool"]:  # still in your hands from last time round: carry on
                  fn(); T(30); continue
              if not s["act"]: walk_until_button(ct)
              s = look(); label = s["act"]["t"]
              if label.upper().startswith(("BUFF IT AGAIN", "TOUCH IT UP", "SIGNAL IT AGAIN")) and not ct.upper().startswith(("BUFF", "SIGNAL", "TOUCH UP")):
                  hiccup(f"the card says '{ct}' but the orange button offers '{label}'", fatal=False)
              shot(name + "_button"); press_act(); T(30)
              if not look()["tool"] and not look()["panel"]: hiccup(f"tapped '{label}' and nothing came into your hands")
              shot(name + "_view"); fn(); T(30); shot(name + "_after")
              if opt.get("stop") and ct.upper().startswith(opt["stop"].upper()): break
          except RanOff:
              for i_ in list(getattr(ts, "held", {}).keys()): ts("touchEnd", i=i_)  # fingers that were down when he ran you off
              if not TOUCH: pg.mouse.up()
              T(40); continue
        say(f"took {time.time() - t0:.0f} s real time, {clock[0]:.0f} s game time")
except Hiccup as h:
    pass
finally:
    try: lock.rmdir()
    except Exception: pass
    if srv: srv.shutdown()
    try:  # the contact sheet: every picture of the run, small, in order
        from PIL import Image, ImageDraw
        ims = [Image.open(f) for f in shots]
        if ims:
            s = .34 if H > W else .3; w, h = int(ims[0].width * s), int(ims[0].height * s); cols = 10 if H > W else 6
            sh = Image.new("RGB", (w * cols, (h + 14) * ((len(ims) + cols - 1) // cols)), "black"); dr = ImageDraw.Draw(sh)
            for i, (im, f) in enumerate(zip(ims, shots)):
                x, y = (i % cols) * w, (i // cols) * (h + 14); sh.paste(im.resize((w, h)), (x, y)); dr.text((x + 2, y + h), f.stem[:28], fill="white")
            sh.save(out / "sheet.png")
    except Exception as e: print("sheet:", e)
clean = not any("HICCUP" in l for l in log) and any("reached the end card" in l for l in log) and not fallbacks
(out / "log.txt").write_text("\n".join(log), encoding="utf-8")
print("RESULT:", "CLEAN RUN" if clean else ("HICCUP" if any("HICCUP" in l for l in log) else ("FINISHED, NOT CLEAN (auto-played: " + ", ".join(fallbacks) + ")" if fallbacks else "DID NOT FINISH")), f"-> {out}")
sys.exit(0 if clean else 1)
