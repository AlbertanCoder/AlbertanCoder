"""Render a moving clip of the site at night with real sound: a slow first-person walk from the truck, past the crew,
to the hoarding door, ending looking in at Griff welding. Frames come from the page's own clock (step()), the walk from
parts/sound.js (?walk=T0), and the audio is an offline mix of the same sources, levels, distances and arc timing.
Usage (from welders-helper/): python -I concepts/site/clip.py [--dur=20] [--fps=24] [--t0=3.5] [--size=1280x720]
   [--chunk=150]  frames per browser session (the shared render lock is released between sessions)
   [--test=0,240,470]  render only these frames as PNGs (out/clip_test_NNNN.png), no video
   [--audio-only]  re-mix the sound onto frames already rendered
Output: concepts/site/out/clip_site.mp4 (frames in out/clip_frames/, git-ignored with the rest of out/)."""
import sys, os, json, math, pathlib, threading, functools, http.server, socketserver, subprocess, time
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
here = pathlib.Path(__file__).parent; out = here / "out"; out.mkdir(exist_ok=True)
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
DUR, FPS, T0 = float(opt.get("dur", 20)), int(opt.get("fps", 24)), float(opt.get("t0", 3.5))
W, H = map(int, opt.get("size", "1280x720").split("x")); CHUNK = int(opt.get("chunk", 150))
N = int(round(DUR * FPS)); frames = out / "clip_frames"; frames.mkdir(exist_ok=True)
SNDDIR = here / "parts" / "snd"; SR = 48000; LOCK = out / ".render.lock"
# Math.random seeded, so every browser session replays the same scene (the arc flicker uses it) and chunks join up
SEED_JS = "(()=>{let a=0x9e3779b9;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})()"

def take_lock():
    while True:
        try: LOCK.mkdir(); return
        except FileExistsError:
            if time.time() - LOCK.stat().st_mtime > 300: LOCK.rmdir()
            else: time.sleep(2)
def free_lock():
    try: LOCK.rmdir()
    except FileNotFoundError: pass

def render(which):
    """Render the frame numbers in `which` (sorted). Each browser session: take the lock, load, run the clock to the first
    frame without drawing, then draw frame by frame. Returns the spec from sound.js and per-frame camera records."""
    from playwright.sync_api import sync_playwright
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(here.parent))); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    spec, cams = None, {}
    groups = [which[i:i + CHUNK] for i in range(0, len(which), CHUNK)]
    with sync_playwright() as p:
        for g in groups:
            take_lock(); t0 = time.time()
            try:
                b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
                pg = b.new_page(viewport={"width": W, "height": H}); errs = []
                pg.add_init_script(SEED_JS)
                pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
                pg.goto(f"http://127.0.0.1:{port}/site/index.html?cap=1&walk={T0}")
                pg.wait_for_function("window.ready===true", timeout=300000)
                if spec is None: spec = pg.evaluate("SITE_SOUND.spec()")
                s0 = pg.evaluate(f"renderAt({T0})")  # frame 0 is drawn here; later frames step 1/FPS each
                done, cur = 0, 0
                if g[0] > 0:  # run the clock up to the session's first frame without drawing, then draw it
                    pg.evaluate(f"(()=>{{for(let i=1;i<{g[0]};i++)step({1 / FPS},false);step({1 / FPS},true)}})()"); cur = g[0]
                pg.screenshot(path=str(frames / f"{cur:04d}.png"))
                cams[cur] = pg.evaluate("[simT,cam.position.toArray(),cam.getWorldDirection(new THREE.Vector3()).toArray()]")
                for i in g[1:]:
                    if i - cur > 1: pg.evaluate(f"(()=>{{for(let k=0;k<{i - cur - 1};k++)step({1 / FPS},false)}})()")
                    pg.evaluate(f"step({1 / FPS},true)"); cur = i
                    pg.screenshot(path=str(frames / f"{i:04d}.png"))
                    cams[i] = pg.evaluate("[simT,cam.position.toArray(),cam.getWorldDirection(new THREE.Vector3()).toArray()]")
                    os.utime(LOCK, None); done += 1
                    if done % 24 == 0: print(f"  frame {i}/{N - 1}  {(time.time() - t0) / (done + 1):.1f} s/frame", flush=True)
                print(f"frames {g[0]}..{g[-1]} ({len(g)}) in {time.time() - t0:.0f}s | first frame simT {s0:.3f} | errors:", errs or "none", flush=True)
                pg.close(); b.close()
            finally: free_lock()
    srv.shutdown()
    return spec, cams

# ---------- offline mix: same sources, levels and timing as parts/sound.js
def load(name):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SNDDIR / name), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).astype(np.float64)
def onepole_lp(x, fc):  # fc may be an array (per sample)
    a = np.exp(-2 * np.pi * np.asarray(fc, dtype=np.float64) / SR) * np.ones(len(x)); y = np.empty_like(x); z = 0.0
    from scipy.signal import lfilter
    if np.ptp(a) == 0: return lfilter([1 - a[0]], [1, -a[0]], x)
    for i in range(len(x)): z = (1 - a[i]) * x[i] + a[i] * z; y[i] = z
    return y
def lp_var(x, fopen, fclosed, w):  # crossfade a closed (muffled) and an open version by weight w per sample
    from scipy.signal import butter, sosfilt
    c = sosfilt(butter(2, fclosed, 'lp', fs=SR, output='sos'), x); o = sosfilt(butter(2, fopen, 'lp', fs=SR, output='sos'), x)
    return c * (1 - w) + o * w
def sstep(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def dbg(db): return 10 ** ((np.asarray(db) - 100) / 20)

def mix(spec, cams):
    n = int(DUR * SR); t = np.arange(n) / SR
    fi = np.array(sorted(cams)); ft = fi / FPS
    sim = np.interp(t, ft, [cams[i][0] for i in fi])  # scene time at each sample
    P = np.stack([np.interp(t, ft, [cams[i][1][k] for i in fi]) for k in range(3)], 1)
    F = np.stack([np.interp(t, ft, [cams[i][2][k] for i in fi]) for k in range(3)], 1)
    Rv = np.stack([-F[:, 2], np.zeros(n), F[:, 0]], 1); Rv /= np.linalg.norm(Rv, axis=1, keepdims=True) + 1e-9  # right = forward x up
    S = spec["src"]; out = np.zeros((n, 2)); lv = {}
    def show(name, y):  # level of each source at the listener, start / middle / end of the walk (printed, to check the balance)
        lv[name] = [20 * np.log10(np.sqrt(np.mean(y[int(a * SR):int(b * SR)] ** 2)) + 1e-9) for a, b in ((0, 3), (8, 11), (16, DUR))]
    def place(x, pos, db, far=False, name=None):
        d = P - np.array(pos); dist = np.linalg.norm(d, axis=1); g = dbg(db - 20 * np.log10(np.maximum(dist, 1)))
        dirn = -d / dist[:, None]; pan = np.clip((dirn * Rv).sum(1), -1, 1) * .8
        behind = (dirn[:, [0, 2]] * F[:, [0, 2]]).sum(1) < 0; g = g * np.where(behind, 10 ** (-2.5 / 20), 1)
        if far: x = onepole_lp(x, 2800)
        a = (pan + 1) * np.pi / 4; out[:, 0] += x * g * np.cos(a); out[:, 1] += x * g * np.sin(a)
        if name: show(name, x * g)
    def looped(name, rate=None, offset=0.0):
        b = load(name); L = len(b)
        if rate is None: idx = (np.arange(n) + int(offset * SR)) % L; return b[idx]
        ph = (np.cumsum(rate) + offset * SR) % L; i0 = np.floor(ph).astype(int); f = ph - i0
        return b[i0] * (1 - f) + b[(i0 + 1) % L] * f
    def at(name, start, rate=1.0):
        b = load(name); y = np.zeros(n); s = int(start * SR)
        if rate != 1.0: b = np.interp(np.arange(0, len(b) - 1, rate), np.arange(len(b)), b)
        if s < n: y[s:s + len(b)] = b[:n - s]
        return y
    # the arc: crackle gated by the cycle (fast attack, quick release), a snap at each strike; muffled through the tarps
    P_ = spec["arcP"]; ON = spec["arcOn"]; c = sim % P_; on = (c < ON).astype(float)
    env = np.zeros(n); e = 0.0; aA, aR = np.exp(-1 / (.012 * SR)), np.exp(-1 / (.04 * SR))
    for i in range(n):
        k = aA if on[i] > e else aR; e = on[i] + (e - on[i]) * k; env[i] = e
    A = np.array(S["arc"]["pos"]); px, pz = P[:, 0], P[:, 2]
    zc = A[2] + (pz - A[2]) * (1.45 - A[0]) / np.maximum(px - A[0], 1e-3)
    open_ = np.where(px <= 1.45, 1.0, sstep((zc + .3) / .35) * sstep((1.6 - zc) / .35))
    thru = 10 ** (spec["arcOffDb"] * (1 - open_) / 20)
    arc = lp_var(looped("arc_6010.mp3", offset=1.3) * env, spec["arcLp"][1], spec["arcLp"][0], open_) * thru
    strikes = [i for i in range(1, n) if on[i] > on[i - 1]]
    sk = np.zeros(n)
    for s in strikes: sk += at("arc_strike.mp3", s / SR)
    sk = lp_var(sk, spec["arcLp"][1], spec["arcLp"][0], open_) * thru
    place(arc, A, S["arc"]["db"], name="arc"); place(sk, A, S["strike"]["db"], name="strike")
    # welder engine: idle until a strike, high while burning, back to idle shortly after the arc goes out
    rv = spec["rev"]; x = c - ON - rv["hold"]
    r = np.where(c < ON, rv["idle"] + (rv["high"] - rv["idle"]) * sstep(c / rv["up"]), np.where(x < 0, rv["high"], rv["high"] - (rv["high"] - rv["idle"]) * sstep(x / rv["down"])))
    eng = looped("welder_engine.mp3", rate=r, offset=2.0) * 10 ** (((r - rv["idle"]) / (rv["high"] - rv["idle"]) * 4 - 3) / 20)
    place(eng, S["welder"]["pos"], S["welder"]["db"], name="welder")
    place(looped("truck_idle.mp3", offset=3.1), S["truck"]["pos"], S["truck"]["db"], name="truck")
    place(looped("genset.mp3", offset=5.0), S["genset"]["pos"], S["genset"]["db"], name="genset")
    place(looped("sideboom_idle.mp3", rate=np.full(n, S["sideboom"].get("rate", 1)), offset=1.0), S["sideboom"]["pos"], S["sideboom"]["db"], name="sideboom")
    # now-and-then sounds, placed at fixed moments in the clip
    place(at("grinder.mp3", 2.4), S["grinder"]["pos"], S["grinder"]["db"], far=True, name="grinder")
    place(at("backup_beeper.mp3", 9.0), S["beeper"]["pos"], S["beeper"]["db"], far=True, name="beeper")
    place(at("radio.mp3", 11.6), S["radio"]["pos"], S["radio"]["db"], name="radio")
    # wind bed with slow gusts (same curve as the live page)
    wg = dbg(S["wind"]["db"] + 4 * np.sin(sim * .23) + 2.5 * np.sin(sim * .61 + 1))
    wnd = looped("wind.mp3", offset=4.0); out[:, 0] += wnd * wg; out[:, 1] += looped("wind.mp3", offset=11.0) * wg; show("wind", wnd * wg)
    bt = np.zeros(n)
    # boots: one squeak per heel strike from the walk, left and right feet a little apart
    boots = load("boots.mp3"); slot = int(.6 * SR); nsl = len(boots) // slot; rng = np.random.default_rng(3)
    first = cams[fi[0]][0]
    for j, w in enumerate(spec["walk"]["steps"]):
        s = int((w + T0 - first) * SR)
        if s < 0 or s >= n: continue
        k = j % nsl if j < nsl else rng.integers(nsl); g = boots[k * slot:k * slot + int(.55 * SR)]
        rate = rng.uniform(.95, 1.05); g = np.interp(np.arange(0, len(g) - 1, rate), np.arange(len(g)), g) * dbg(S["boots"]["db"] + rng.uniform(-2, 2))
        side = -.25 if j % 2 == 0 else .25; a = (side + 1) * np.pi / 4; m = min(len(g), n - s)
        out[s:s + m, 0] += g[:m] * np.cos(a); out[s:s + m, 1] += g[:m] * np.sin(a); bt[s:s + m] += g[:m]
    show("boots", bt)
    print("levels (dB, start/middle/end):", "  ".join(f"{k} {'/'.join(f'{v:.0f}' for v in l)}" for k, l in lv.items()))
    # master: level so the loud parts sit near -14 dBFS RMS, then a soft limit under -1 dBFS
    from scipy.signal import butter, sosfilt
    out = sosfilt(butter(2, 40, 'hp', fs=SR, output='sos'), out, axis=0)  # no sub rumble
    rms = np.sqrt(np.mean(out ** 2)); out *= 10 ** (-16 / 20) / rms; lim = 10 ** (-1 / 20)
    out = np.tanh(out / lim) * lim
    fade = int(.4 * SR); out[:fade] *= np.linspace(0, 1, fade)[:, None]; out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    wav = frames / "mix.wav"
    import wave
    with wave.open(str(wav), "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype("<i2").tobytes())
    print("mix:", wav.name, f"| strikes at {[round(s / SR, 2) for s in strikes]} s | peak {20 * np.log10(np.abs(out).max()):.1f} dBFS")
    return wav

if __name__ == "__main__":
    if "test" in opt:
        which = sorted(int(x) for x in opt["test"].split(","))
        spec, cams = render(which)
        for i in which: (frames / f"{i:04d}.png").replace(out / f"clip_test_{i:04d}.png")
        print("test frames ->", [f"clip_test_{i:04d}.png" for i in which]); sys.exit()
    meta = frames / "meta.json"
    if "audio-only" in opt:
        m = json.loads(meta.read_text()); spec, cams = m["spec"], {int(k): v for k, v in m["cams"].items()}
    else:
        have = json.loads(meta.read_text()) if meta.exists() and "fresh" not in opt else {"cams": {}}
        todo = [i for i in range(N) if str(i) not in have["cams"] or not (frames / f"{i:04d}.png").exists()]
        spec, cams = render(todo) if todo else (have["spec"], {})
        cams = {**{int(k): v for k, v in have["cams"].items()}, **cams}
        meta.write_text(json.dumps({"spec": spec, "cams": {str(k): v for k, v in cams.items()}, "fps": FPS, "t0": T0}))
    wav = mix(spec, cams)
    mp4 = out / "clip_site.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(frames / "%04d.png"), "-i", str(wav),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-preset", "slow", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "-movflags", "+faststart", str(mp4)], check=True)
    print("clip ->", mp4, f"{mp4.stat().st_size / 1e6:.1f} MB")
