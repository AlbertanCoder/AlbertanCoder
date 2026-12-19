# Calling your amps out loud in the game (play/listen.js, ROADMAP Chapter 0 step 3). Three runs of the weld with the practice bot on the rod:
#   heard   Windows' own voice says "Up five", "Down, down", "Up" through a pretend mic while the arc is on, with the remote's step at 2:
#           the listener must hear them (+5, -4, +2), each goes through the remote's queue (You: ... then Griff says it back) and the amps move.
#   card    the card before your first weld comes up when your rod is about to start, pauses the game, and Skip / Use my voice set it.
#   refused the mic is refused: the listener gives up, Griff says once to use the buttons, and the buttons still turn the machine.
# Needs the internet the first time (the listener, about 7 MB, kept after). Graphics card (d3d11). Files: concepts/site/out/voice/
#   python -I tests/check_voice.py [--only=heard|card|refused]
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, wave, json, numpy as np
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
OUT = P / "concepts/site/out/voice"; OUT.mkdir(parents=True, exist_ok=True); fails = []
ONLY = next((a[7:] for a in sys.argv if a.startswith("--only=")), None)
def ok(c, t): print(("PASS " if c else "FAIL ") + t, flush=True); c or fails.append(t)
SR = 44100; CALLS = ["Up five", "Down, down", "Up"]; WANT = [5, -4, 2]
def say(text, path):
    ps = ("Add-Type -AssemblyName System.Speech;$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;$s.SelectVoice('Microsoft David Desktop');$s.Rate=1;"
          "$f=New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(44100,[System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen,[System.Speech.AudioFormat.AudioChannel]::Mono);"
          "$s.SetOutputToWaveFile('%s',$f);$s.Speak('%s');$s.Dispose()") % (str(path), text)
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
    with wave.open(str(path)) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
def track():
    parts = [np.zeros(int(SR * 3.0), np.float32)]  # the listener ignores its first 1.2 s
    for i, c in enumerate(CALLS):
        v = say(c, OUT / f"say_{i}.wav"); nz = np.nonzero(np.abs(v) > .01)[0]; v = v[nz[0]:nz[-1] + 1] if len(nz) else v
        parts += [v * (.5 / max(np.abs(v).max(), 1e-6)), np.zeros(int(SR * 3.2), np.float32)]
    t = np.concatenate(parts); vr = np.sqrt(np.mean(np.concatenate(parts[1::2]) ** 2))
    t = t + np.random.default_rng(1).normal(0, .03 * vr, len(t)).astype(np.float32)  # a real mic is never silent
    t = t / max(1, np.abs(t).max() / .95); name = OUT / "mic_calls.wav"
    with wave.open(str(name), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((t * 32767).astype(np.int16).tobytes())
    return name, len(t) / SR
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
BOTS = "window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);0"
def game(p, q, wav=None, refuse=False):
    args = ["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist", "--autoplay-policy=no-user-gesture-required", "--mute-audio"]
    if wav: args += ["--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream", f"--use-file-for-fake-audio-capture={wav}%noloop"]
    b = p.chromium.launch(args=args); c = b.new_context(viewport={"width": 960, "height": 540}, device_scale_factor=1); cdn_cache.use(c)
    def gs(route):
        try: route.fulfill(status=200, body=cdn_cache.fetch(route.request.url), headers={"access-control-allow-origin": "*"})
        except Exception: route.continue_()
    c.route("https://storage.googleapis.com/**", gs)
    c.add_init_script("localStorage.setItem('wh_ampstep','2');" + ("navigator.mediaDevices.getUserMedia=()=>Promise.reject(Object.assign(new Error('Permission denied'),{name:'NotAllowedError'}));" if refuse else ""))
    g = c.new_page(); errs = []; g.on("pageerror", lambda e: errs.append(str(e)[:200])); g.on("console", lambda m: m.type == "error" and "favicon" not in m.text and errs.append(m.text[:200]))
    g.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice&" + q); g.wait_for_function("window.ready===true", timeout=300000)
    g.evaluate("window.__SAID=[];const s=PLAY.say;PLAY.say=function(t,...a){__SAID.push(t);return s.call(this,t,...a)};0")
    g.evaluate(BOTS); g.locator("#uiTitle .uiB.main").click(); return b, g, errs
def run_until(g, cond, secs, real=True):
    # the game runs only when ticked (?manual=1): tick it at about real speed, so the listener (real time) and the weld line up
    t0 = time.time()
    while time.time() - t0 < secs:
        t1 = time.time(); r = g.evaluate(f"tick(.05,1,false)&&0||({cond})")
        if r: return r
        if real: time.sleep(max(0, .05 - (time.time() - t1)))
    return None
with sync_playwright() as p:
    if ONLY in (None, "heard"):
        wav, secs = track(); b, g, errs = game(p, "voice=1", wav=wav)
        st = run_until(g, "LISTEN.state==='listening'&&WELD.arcOn()", 240, real=False)
        ok(bool(st), "heard: the listener starts once the arc is on"); a0 = g.evaluate("AMPS.amps")
        run_until(g, "false", secs + 4.5)
        r = g.evaluate("({fr:LISTEN.fr,log:LISTEN.log,heard:LISTEN.heard,amps:AMPS.amps,said:__SAID.filter(t=>/^(You|Griff):/.test(t)),state:LISTEN.state,arc:WELD.arcOn(),by:RUNROD.by})")
        (OUT / "heard.json").write_text(json.dumps(r, indent=1)); ds = []
        for x in r["log"]:  # "down, down" may land as one call of -4 or two of -2 (same thing at the machine): join calls the same way in a row
            if ds and ds[-1] * x["d"] > 0: ds[-1] += x["d"]
            else: ds.append(x["d"])
        print(f"   heard: {' '.join(r['heard'])} | calls {ds} | amps {a0} -> {r['amps']} | step {r['by']} | said {r['said']}")
        ok(ds == WANT, f"heard: the three calls came through as {WANT} (got {ds})")
        ok(r["amps"] - a0 == sum(WANT), f"heard: the machine moved {sum(WANT):+} (got {r['amps'] - a0:+})")
        ok(sum(1 for t in r["said"] if t.startswith("Griff:")) >= len(WANT), "heard: the helper said each call back")
        ok(not errs, f"heard: no page errors {errs[:2]}"); b.close()
    if ONLY in (None, "card"):
        for pick in ("Skip", "Use my voice"):
            b, g, errs = game(p, "voicecard=1", wav=OUT / "mic_calls.wav" if (OUT / "mic_calls.wav").exists() else None)
            up = run_until(g, "!!document.getElementById('lsCard')", 240, real=False)
            ok(bool(up), f"card ({pick}): it comes up before your first weld")
            if up:
                t0 = g.evaluate("PLAY.paused")  # the game's own frame loop holds while PLAY.paused (a test's tick() steps regardless, so that's what's checked)
                ok(t0 is True, f"card ({pick}): the game is paused while it's up")
                g.locator("#lsYes" if pick != "Skip" else "#lsNo").click(); time.sleep(.5)
                r = g.evaluate("({card:!!document.getElementById('lsCard'),paused:PLAY.paused,voice:PLAY.voice(),saved:JSON.parse(localStorage.getItem('wh-settings')||'{}').voice})")
                want = pick != "Skip"
                ok(not r["card"] and not r["paused"] and r["voice"] is want and r["saved"] is want, f"card ({pick}): gone, the weld goes on, the setting is {want} and kept {r}")
            ok(not errs, f"card ({pick}): no page errors {errs[:2]}"); b.close()
    if ONLY in (None, "refused"):
        b, g, errs = game(p, "voice=1", refuse=True)
        st = run_until(g, "LISTEN.state==='failed'", 240, real=False)
        ok(bool(st), "refused: the listener gives up when the mic is refused")
        r = g.evaluate("({err:LISTEN.err,said:__SAID.filter(t=>/Hit the buttons/.test(t)).length})")
        ok(r["said"] == 1, f"refused: Griff says once to use the buttons ({r})")
        a0 = g.evaluate("AMPS.amps"); g.evaluate("RUNROD.callAmps(RUNROD.by)"); run_until(g, "false", 1.5, real=False); a1 = g.evaluate("AMPS.amps")
        ok(a1 - a0 == 2, f"refused: the remote's Up button still turns the machine ({a0} -> {a1})")
        run_until(g, "false", 6, real=False)
        ok(g.evaluate("__SAID.filter(t=>/Hit the buttons/.test(t)).length") == 1, "refused: he doesn't say it again on the next strike")
        ok(not [e for e in errs if "Permission denied" not in e], f"refused: no page errors {errs[:2]}"); b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
