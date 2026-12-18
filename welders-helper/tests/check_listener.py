# The phone test page's own word listener (TensorFlow speech commands), heard through a pretend mic: Windows' own two voices
# call the eight amps calls, clean and then with the arc sound mixed in loud. Needs the internet the first time (about 7 MB, kept after).
# It measures; it passes when the clean calls are heard well. Files: concepts/site/out/listener/
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, wave, difflib, numpy as np
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
OUT = P / "concepts/site/out/listener"; OUT.mkdir(parents=True, exist_ok=True); fails = []
def ok(c, t): print(("PASS " if c else "FAIL ") + t, flush=True); c or fails.append(t)
CALLS = ["Down", "Down, down", "Up, up, up", "Up five", "Down two", "Down five, down five", "Up, up, up, up, up", "Down"]
WANT = " ".join(c.lower().replace(",", "") for c in CALLS).split()
SR = 44100
def say(text, voice, path):
    ps = ("Add-Type -AssemblyName System.Speech;$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;$s.SelectVoice('%s');$s.Rate=1;"
          "$f=New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(44100,[System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen,[System.Speech.AudioFormat.AudioChannel]::Mono);"
          "$s.SetOutputToWaveFile('%s',$f);$s.Speak('%s');$s.Dispose()") % (voice, str(path), text)
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
    with wave.open(str(path)) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
def arc():
    with wave.open(str(P / "concepts/site/phonetest/arc.wav")) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, w.getnchannels()).mean(1) / 32768
    return a
def track(voice, mix):
    parts = [np.zeros(int(SR * 1.5), np.float32)]
    for i, c in enumerate(CALLS):
        v = say(c, voice, OUT / f"say_{voice.split()[1]}_{i}.wav"); nz = np.nonzero(np.abs(v) > .01)[0]; v = v[nz[0]:nz[-1] + 1] if len(nz) else v
        parts += [v * (.5 / max(np.abs(v).max(), 1e-6)), np.zeros(int(SR * 3.0), np.float32)]
    t = np.concatenate(parts); vr = np.sqrt(np.mean(np.concatenate(parts[1::2]) ** 2))
    t = t + np.random.default_rng(1).normal(0, .03 * vr, len(t)).astype(np.float32)  # a quiet room: a real mic is never silent, and dead silence throws the listener off (4 of 20 heard)
    if mix:
        a = arc(); a = np.tile(a, len(t) // len(a) + 1)[:len(t)]
        t = t + a * (mix * vr / np.sqrt(np.mean(a ** 2)))  # mix: the arc's loudness against the voice's
    t = t / max(1, np.abs(t).max() / .95); name = OUT / f"mic_{voice.split()[1]}_{'arc%d' % round(mix * 100) if mix else 'clean'}.wav"
    with wave.open(str(name), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((t * 32767).astype(np.int16).tobytes())
    return name, len(t) / SR
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts/site"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def listen(wav, secs):
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream", f"--use-file-for-fake-audio-capture={wav}%noloop", "--autoplay-policy=no-user-gesture-required", "--mute-audio"])
        c = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True); cdn_cache.use(c)
        def gs(route):
            try: route.fulfill(status=200, body=cdn_cache.fetch(route.request.url), headers={"access-control-allow-origin": "*"})
            except Exception: route.continue_()
        c.route("https://storage.googleapis.com/**", gs); g = c.new_page(); errs = []; g.on("pageerror", lambda e: errs.append(str(e)))
        g.goto(f"http://127.0.0.1:{srv.server_address[1]}/phonetest/index.html"); g.tap("#arc"); g.wait_for_selector("#mic", state="visible"); g.tap("#mic")
        g.wait_for_function("!document.getElementById('v2').hidden||!document.getElementById('verr').hidden", timeout=120000)
        if g.locator("#verr").is_visible(): print(g.locator("#verr").text_content()); b.close(); return None, errs
        time.sleep(secs + 1.5); wl = g.evaluate("WL.map(x=>[x[0],Math.round(x[1]*100)])"); wf = g.evaluate("WF"); (OUT / (pathlib.Path(wav).stem + "_frames.json")).write_text(__import__("json").dumps(wf)); be = g.evaluate("tf.getBackend()"); b.close()
        print(f"   backend {be}, all it heard: " + " ".join(f"{w}{p}" for w, p in wl)); return wl, errs
res = {}
for voice in ("Microsoft David Desktop", "Microsoft Zira Desktop"):
    for mix in (0, .5, 1.0):
        wav, secs = track(voice, mix); wl, errs = listen(wav, secs); tag = f"{voice.split()[1]}, {'quiet room' if not mix else 'arc at %d%% of the voice' % round(mix * 100)}"
        if wl is None: ok(False, f"{tag}: the listener did not start {errs}"); continue
        got = [w for w, p in wl if w in ("up", "down", "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")]
        m = sum(b.size for b in difflib.SequenceMatcher(None, WANT, got).get_matching_blocks()); extra = len(got) - m
        res[tag] = (m, extra); print(f"{tag}: heard {m} of {len(WANT)} words in order, {extra} extra   ({' '.join(got)})", flush=True)
        if not mix: ok(m >= .8 * len(WANT) and extra <= 3 and not errs, f"{tag}: the calls are heard (at least 80% of the words, 3 extra at most) {errs}")
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
