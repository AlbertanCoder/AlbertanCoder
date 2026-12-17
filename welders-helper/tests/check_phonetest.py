# The phone test page (concepts/site/phonetest): a pretend speech service and pretend thumbs. Pictures: concepts/site/out/phonetest/
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; OUT = P / "concepts/site/out/phonetest"; OUT.mkdir(parents=True, exist_ok=True); fails = []
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts/site"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def ok(c, t): print(("PASS " if c else "FAIL ") + t, flush=True); c or fails.append(t)
FAKE = """window.__rec=null;window.webkitSpeechRecognition=window.SpeechRecognition=class{start(){__rec=this;this.t='';if(window.__deny)setTimeout(()=>this.onerror({error:__deny}),30);else setTimeout(()=>this.onstart(),30)}stop(){}
 hear(t){this.t+=' '+t;this.onresult({results:[[{transcript:this.t}]]})}drop(){this.onend()}}"""
with sync_playwright() as p:
    b = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required", "--mute-audio"])
    def page(js=""):
        c = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True); g = c.new_page(); g.errs = []; g.on("pageerror", lambda e: g.errs.append(str(e))); g.add_init_script(FAKE + ";" + js); g.goto(f"http://127.0.0.1:{srv.server_address[1]}/phonetest/index.html"); return c, g
    c, g = page(); g.screenshot(path=str(OUT / "start.png"), full_page=True)
    g.tap("#arc"); g.wait_for_selector("#mic", state="visible"); g.tap("#mic"); g.wait_for_selector("#loud button", state="visible"); g.tap("#loud button:nth-child(2)")
    for n, words in enumerate((["down"], ["down", "down"], ["up", "up up"], ["up 5"], ["down to"], ["down five", "town 5"], ["up up", "up up up"], None)):
        g.wait_for_function(f"!document.getElementById('v3').hidden&&document.getElementById('vn').textContent.startsWith('{n+1} ')", timeout=8000)
        if words is None: g.screenshot(path=str(OUT / "voice.png"), full_page=True); g.tap("#skip"); break
        for w in words: g.evaluate("w=>__rec.hear(w)", w); time.sleep(.25)  # a breath between words: still one call
        if n == 3: time.sleep(1.2); g.evaluate("__rec.drop()"); time.sleep(.3)  # the phone hangs up by itself: the page starts listening again
    g.wait_for_selector("#v4", state="visible"); r = g.input_value("#out"); ok("Right: 7 of 8" in r and "A bit quieter" in r and "restarts: 1" in r, "voice: 7 phrases right, the skipped one counted wrong, and it listens again after a drop")
    cdp = c.new_cdp_session(g)
    def T(t, x=0, y=0, rad=0): cdp.send("Input.dispatchTouchEvent", {"type": t, "touchPoints": [] if t == "touchEnd" else [{"x": x, "y": y, "radiusX": rad, "radiusY": rad, "id": 1}]})
    def press(g_, rads, secs=.5):
        bx = g.locator("#pad").bounding_box(); x, y = bx["x"] + bx["width"] / 2, bx["y"] + bx["height"] * .7; T("touchStart", x, y, rads[0]); time.sleep(.12); T("touchMove", x + 1, y, rads[1]); time.sleep(secs); T("touchEnd")
    def drags(rad):
        for _ in range(3):
            bx = g.locator("#pad").bounding_box(); x = bx["x"] + bx["width"] / 2
            T("touchStart", x, bx["y"] + 40, rad)
            for i in range(20): T("touchMove", x, bx["y"] + 40 + i * (bx["height"] - 80) / 19, rad + (i % 3)); time.sleep(.09)
            T("touchEnd"); time.sleep(.05)
    g.locator("#pgo").scroll_into_view_if_needed(); g.tap("#pgo"); T_quick = g.locator("#ps").text_content(); press(g, (15, 15), .02); ok("longer" in g.locator("#ps").text_content(), "pressure: too quick a tap is asked for again")
    for i in range(10): press(g, (12, 16 + i % 3), .4)
    g.screenshot(path=str(OUT / "press.png"))
    for i in range(10): press(g, (14, 25 + i % 4), .4)
    drags(17); g.wait_for_selector("#p2", state="visible"); r = g.input_value("#out"); ok("Works: it told light from hard 20 of 20" in r, "pressure: a phone that feels it passes"); g.screenshot(path=str(OUT / "done.png"), full_page=True); print(r)
    c.grant_permissions(["clipboard-read", "clipboard-write"]); g.tap("#copy"); g.wait_for_function("document.getElementById('copy').textContent.startsWith('Copied')", timeout=4000); ok(g.evaluate("navigator.clipboard.readText()").replace("\r", "") == r, "the copy button copies the whole result")
    g.tap("#pagain")
    for i in range(20): press(g, (20, 20), .36)
    drags(18); g.wait_for_selector("#p2", state="visible"); ok("Works" not in g.input_value("#out"), "pressure: a phone that always says the same doesn't: " + g.locator("#psum").text_content()); ok(not g.errs, f"no errors {g.errs}"); c.close()
    c, g = page("window.__deny='not-allowed'"); g.tap("#arc"); g.wait_for_selector("#mic", state="visible"); g.tap("#mic"); g.wait_for_selector("#verr", state="visible"); ok("not allowed" in g.locator("#verr").text_content() and not g.errs, "mic refused: it says so in plain words"); ok(g.locator("#mic").is_enabled(), "and you can try again"); c.close(); b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
