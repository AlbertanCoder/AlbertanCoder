# The PC's angle controls (play/rodpad.js, PLAN answer 54): the mouse wheel and W and S set the rod angle while you strike or weld.
# A notch is 2 degrees, toward you lays it down; a trackpad's small scrolls add up and can't race; the machine's dial keeps the wheel when it's open;
# on Apprentice the first notch takes the angle from Griff; walking around, the wheel does nothing. Also Settings > Lens shade (answer 32). Run: python tests/check_controls.py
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
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]); ctx = b.new_context(viewport={"width": 1280, "height": 800}); cdn_cache.use(ctx)
    g = ctx.new_page(); errs = []; g.on("pageerror", lambda e: errs.append(str(e)[:200]))
    g.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level=apprentice"); g.wait_for_function("window.ready===true", timeout=300000)
    g.locator("#uiTitle .uiB", has_text="Settings").click(); sh = g.locator(".uiRow", has_text="Lens shade")
    ok(sh.count() == 1 and g.evaluate("PLAY.shade()") == 10, "Settings has the lens shade, 10 to start")
    sh.locator("button", has_text="12").click(); g.wait_for_timeout(200)
    ok(g.evaluate("PLAY.shade()") == 12 and g.evaluate("JSON.parse(localStorage.getItem('wh-settings')).shade") == 12 and "on" in (sh.locator("button", has_text="12").get_attribute("class") or ""), "picking shade 12 sticks and is kept on the device")
    sh.locator("button", has_text="10").click(); g.locator(".uiB", has_text="Back").last.click(); g.wait_for_timeout(300)
    g.locator("#uiTitle .uiB.main").click(); g.evaluate("tick(.05,10,false)&&0"); g.mouse.move(640, 400)
    ang = lambda: g.evaluate("RODPAD.ang"); a0 = ang(); g.mouse.wheel(0, 100); g.evaluate("tick(.05,2,false)&&0")
    ok(abs(ang() - a0) < .01, "walking around, the wheel leaves the rod alone")
    g.evaluate("window.NO_DEMO=1;__W.enter()"); n = 0
    while g.evaluate("WELD.G.ph") != "strike" and n < 200: g.evaluate("tick(.05,4,false)&&0"); n += 1
    ok(g.evaluate("getComputedStyle(document.getElementById('rdP')).display") == "block" and not g.evaluate("RODPAD.yours()"), "at the strike: the pad shows, Griff has the angle (Apprentice)")
    ok("W" in g.locator("#rdP").inner_text() and "S" in g.locator("#rdP").inner_text(), "on a PC the pad shows the keys: " + g.locator("#rdP").inner_text().replace("\n", " "))
    a0 = ang(); g.mouse.wheel(0, 100); g.evaluate("tick(.05,1,false)&&0"); a1 = ang()
    ok(abs(a1 - a0 - 2) < .01 and g.evaluate("RODPAD.yours()"), f"one notch toward you lays it down 2 degrees ({a0:.1f} to {a1:.1f}) and takes it from Griff")
    for _ in range(5): g.mouse.wheel(0, -100)
    g.evaluate("tick(.05,1,false)&&0"); a2 = ang(); ok(abs(a2 - (a1 - 10)) < .01, f"five notches away stand it up 10 ({a1:.1f} to {a2:.1f})")
    for _ in range(30): g.mouse.wheel(0, 10)
    g.evaluate("tick(.05,1,false)&&0"); a3 = ang(); ok(abs(a3 - (a2 + 6)) < .01, f"a trackpad's 30 small scrolls add up to 3 notches, 6 degrees ({a2:.1f} to {a3:.1f})")
    g.mouse.wheel(0, 3000); g.evaluate("tick(.05,1,false)&&0"); a4 = ang(); ok(abs(a4 - (a3 + 6)) < .01, f"one wild swipe is held to 3 notches ({a3:.1f} to {a4:.1f})")
    g.keyboard.press("w"); g.evaluate("tick(.05,1,false)&&0"); a5 = ang(); ok(abs(a5 - (a4 - 2)) < .01, f"a tap of W stands it up 2 ({a4:.1f} to {a5:.1f})")
    g.keyboard.down("s"); g.evaluate("tick(.05,20,false)&&0"); g.keyboard.up("s"); g.evaluate("tick(.05,4,false)&&0"); a6 = ang()
    ok(abs(a6 - (a5 + 2 + 18 * .7)) < 1.2, f"holding S a second lays it down about 15 ({a5:.1f} to {a6:.1f}), and it stops when you let go")
    g.evaluate("AMPS.A.on=true"); g.mouse.wheel(0, 100); g.evaluate("tick(.05,1,false)&&0"); a7 = ang(); g.evaluate("AMPS.A.on=false")
    ok(abs(a7 - a6) < .01, "with the machine's dial open the wheel turns the amps, not the rod")
    g.evaluate("RODPAD.set(70,0)"); ok(ang() <= 55, "the angle stays in the pad's range")
    ok(not errs, f"no errors {errs}"); b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
