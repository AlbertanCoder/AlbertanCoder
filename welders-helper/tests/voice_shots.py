# Before and after pictures of calling your amps out loud (play/listen.js), the same two moments every run:
#   1 your first rod is about to start (the new game asks with its card here)
#   2 just after you say "Up five" through a pretend mic (the new game: your call and Griff saying it back, and the remote's readout)
# --old=<commit> serves that commit's game (play.html, play/*.js) for the before. The after run writes how long after the arc lit the call
# landed, and the before run waits exactly as long. Needs tests/check_voice.py run once first (it makes the spoken words).
#   python -I tests/voice_shots.py after   then   python -I tests/voice_shots.py before --old=HEAD
# Output: concepts/site/out/voice/shots_<name>.jpg (both pictures side by side). Graphics card (d3d11).
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, wave, json, io, numpy as np
from playwright.sync_api import sync_playwright
from PIL import Image
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
OUT = P / "concepts/site/out/voice"; NAME = sys.argv[1]; OLD = next((a[6:] for a in sys.argv if a.startswith("--old=")), None); SR = 44100
with wave.open(str(OUT / "say_0.wav")) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768  # "Up five"
nz = np.nonzero(np.abs(v) > .01)[0]; v = v[nz[0]:nz[-1] + 1]; v = v * (.5 / np.abs(v).max())
t = np.concatenate([np.zeros(int(SR * 3.0), np.float32), v, np.zeros(int(SR * 6), np.float32)]); t = t + np.random.default_rng(1).normal(0, .01, len(t)).astype(np.float32)
WAV = OUT / "mic_upfive.wav"
with wave.open(str(WAV), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(t, -1, 1) * 32767).astype(np.int16).tobytes())
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def old(route):
    u = route.request.url.split("/site/")[1].split("?")[0]; r = subprocess.run(["git", "show", f"{OLD}:./concepts/site/{u}"], cwd=str(P), capture_output=True)
    route.fulfill(status=200, content_type="text/html" if u.endswith(".html") else "application/javascript", body=r.stdout) if r.returncode == 0 else route.continue_()
def page(p, q):
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist", "--mute-audio", "--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream", f"--use-file-for-fake-audio-capture={WAV}%noloop"])
    c = b.new_context(viewport={"width": 960, "height": 540}, device_scale_factor=1); cdn_cache.use(c)
    def gs(route):
        try: route.fulfill(status=200, body=cdn_cache.fetch(route.request.url), headers={"access-control-allow-origin": "*"})
        except Exception: route.continue_()
    c.route("https://storage.googleapis.com/**", gs); c.add_init_script("localStorage.setItem('wh_ampstep','2')")
    g = c.new_page()
    if OLD: g.route("**/site/play.html*", old); g.route("**/site/play/*.js*", old)
    g.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice&" + q); g.wait_for_function("window.ready===true", timeout=300000)
    g.evaluate("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);0"); g.locator("#uiTitle .uiB.main").click(); return b, g
def until(g, cond, secs, real):
    t0 = time.time()
    while time.time() - t0 < secs:
        t1 = time.time()
        if g.evaluate(f"tick(.05,1,false)&&0||({cond})"): return time.time() - t0
        if real: time.sleep(max(0, .05 - (time.time() - t1)))
    return None
def shot(g): g.evaluate("tick(1/60,1,true)&&0"); return Image.open(io.BytesIO(g.screenshot(type="png")))
ims = []; TF = OUT / "voice_shots_timing.json"
with sync_playwright() as p:
    b, g = page(p, "voicecard=1")  # 1: your first rod about to start
    until(g, "RUNROD.active()&&WELD.G.ph==='strike'", 240, False); time.sleep(.5)  # the card's own check runs every 0.2 s
    ims.append(shot(g)); b.close()
    b, g = page(p, "voice=1")  # 2: just after "Up five"
    until(g, "WELD.arcOn()&&RUNROD.active()", 240, False); a0 = g.evaluate("AMPS.amps")
    if not OLD:
        dt = until(g, "window.LISTEN&&LISTEN.log.length>0", 30, True); until(g, "false", 1.0, True); TF.write_text(json.dumps({"after_arc": (dt or 0) + 1.0}))
    else: until(g, "false", json.loads(TF.read_text())["after_arc"], True)
    ims.append(shot(g)); print("amps", a0, "->", g.evaluate("AMPS.amps"), "| listener", g.evaluate("window.LISTEN?LISTEN.state+' '+JSON.stringify(LISTEN.log):'none (old game)'")); b.close()
strip = Image.new("RGB", (960 * 2 + 10, 540)); [strip.paste(im.convert("RGB"), (970 * i, 0)) for i, im in enumerate(ims)]; strip.save(OUT / f"shots_{NAME}.jpg", quality=88)
print(OUT / f"shots_{NAME}.jpg")
