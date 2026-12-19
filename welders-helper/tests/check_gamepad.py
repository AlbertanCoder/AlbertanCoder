# A controller (play/gamepad.js, PLAN Stage 1: one stick for each hand), with a pretend pad the page reads like a real one.
# A plays from the title; at the strike the cursor drifts onto the green ring; A nods the hood; the right trigger with a wiggle strikes the arc;
# the left stick runs the rod down the joint; the right stick lays the rod down and takes the angle from Griff; the right bumper calls the amps up;
# letting go of the trigger stops. Run: python tests/check_gamepad.py
import sys, pathlib, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
class Srv(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = Srv(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
fails = []
def ok(c, t): print(("PASS " if c else "FAIL ") + t, flush=True); c or fails.append(t)
PAD = """window.__pad={id:'pretend pad',index:0,connected:true,mapping:'standard',timestamp:0,axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,touched:false,value:0}))};
Object.defineProperty(navigator,'getGamepads',{configurable:true,value:()=>[window.__pad]});"""
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]); ctx = b.new_context(viewport={"width": 1280, "height": 800}); cdn_cache.use(ctx); ctx.add_init_script(PAD)
    g = ctx.new_page(); errs = []; g.on("pageerror", lambda e: errs.append(str(e)[:200]))
    g.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level=apprentice&nod=1"); g.wait_for_function("window.ready===true", timeout=300000)
    E = g.evaluate; tk = lambda n=1, dt=.05: E(f"tick({dt},{n},false)&&0")
    btn = lambda i, on: E(f"(()=>{{const b=__pad.buttons[{i}];b.pressed={'true' if on else 'false'};b.value={1 if on else 0}}})()")
    axes = lambda a: E(f"__pad.axes={list(a)}")
    st0 = E("!!PLAY._started"); btn(0, True); g.wait_for_timeout(400); btn(0, False); g.wait_for_timeout(200)
    ok(not st0 and E("!!PLAY._started"), "A on the title plays")
    tk(10); E("window.NO_DEMO=1;NOD.force=true;__W.enter()"); n = 0
    while not E("WELD.G.ph==='strike'&&RUNROD.RR.settled") and n < 300: tk(4); n += 1
    E("NOD.down=false"); tk(30)
    d = E("(()=>{const r=document.getElementById('rrR');return Math.hypot(parseFloat(r.style.left)-GPAD.cx,parseFloat(r.style.top)-GPAD.cy)})()")
    ok(d < 8, f"hands off the stick at the strike, the cursor drifts onto the green ring ({d:.1f} px off)")
    btn(0, True); tk(); btn(0, False); tk(10)
    ok(E("NOD.down"), "A nods the hood down")
    btn(7, True); tk(3)
    for i in range(8): axes([.9 if i % 2 == 0 else -.9, 0, 0, 0]); tk(2)
    axes([0, 0, 0, 0]); n = 0
    while not E("WELD.arcOn()") and n < 40: tk(); n += 1
    ok(E("WELD.arcOn()"), "the right trigger with a wiggle of the left stick strikes the arc")
    u0 = E("WELD.G.u"); y0 = E("GPAD.cy")
    for _ in range(60): axes([0, .45, 0, 0]); tk()
    u1 = E("WELD.G.u"); ok(u1 > u0 + .01 and E("GPAD.cy") > y0 and E("WELD.arcOn()"), f"the left stick runs the rod down the joint ({u0:.3f} to {u1:.3f} of the side)")
    a0 = E("RODPAD.ang"); axes([0, .45, 0, 1]); tk(20); axes([0, .45, 0, 0]); tk(2); a1 = E("RODPAD.ang")
    ok(a1 > a0 + 4 and E("RODPAD.yours()"), f"the right stick pulled toward you lays the rod down and takes it from Griff ({a0:.1f} to {a1:.1f})")
    am0 = E("AMPS.amps"); btn(5, True); tk(); btn(5, False)
    for _ in range(80): axes([0, .45, 0, 0]); tk()
    am1 = E("AMPS.amps"); ok(am1 > am0, f"the right bumper calls the amps up, and the helper turns it ({am0} to {am1})")
    axes([0, 0, 0, 0]); btn(7, False); tk(10)
    ok(not E("WELD.arcOn()") and not E("GPAD.down"), "letting go of the trigger stops")
    ok(E("document.getElementById('gpC').style.display") == "block", "a small ring shows where the rod tip is")
    ok(not errs, f"no page errors {errs[:3]}"); b.close()
print("ALL PASS []" if not fails else f"FAILED {fails}"); sys.exit(1 if fails else 0)
