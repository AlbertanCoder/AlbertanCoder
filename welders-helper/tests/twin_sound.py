# M6 of Shad's digital twin: the engine's arc sound (play/arcvoice.js, made by tests/twin_sound.js) measured beside a real 8 inch root heard
# close (Weld.com's downhill 6010 root on 8 inch standard wall, TwvLku46I7k 7:15 to 8:30, research/sound_ear.md; the ranges are its 5 s
# windows' spread). Until 19 Dec, night, the ruler was a root filmed from metres back (FyM4wm0cdQM, kept as REAL_FAR): the twin passed it and
# Shad graded the sound 4 to 5 (hiss not crackle, no tube, too even, wrong pitch), so the ruler now also takes tests/sound_ear.py's measures
# for those four. I can't hear, so this is the ruler; Shad's ear is the last word.
#   python -I tests/twin_sound.py [--arc=1.6] [--amps=90] [--o={json}] [--name=twin_root] [--fit] [--check] [--behave] [--keyhole]
# --behave: the sound as feedback (Shad's doc, M6): a longer arc louder, hissier and more uneven (it thins to hiss and flutter); more amps louder
# --keyhole: the pipe's notes driven by the arc's share through the root (a steady stand-in share: none, a core-sized keyhole's, twice that),
#   then by the engine's own opening (the tight root, and the root closed under it as on a hot pass)
# --stick: about to stick. A tight root, then from 3 s the hand pushes the rod in at 1 mm/s and never backs off (freezing once it sticks):
#   the loud hits (over the steady root's 99th percentile) come faster as the arc closes, then a last loud hit (the dead short) and near silence while it's stuck; and a short arc held
#   (0.8 mm, the hand backing off each short) crackles faster than the tight root
# --fit: set the fixed filter (the pipe, hood and air: twelve half-octave gains) so the bands match the real root, and print it for ROOT.eq
import sys, json, subprocess, pathlib, numpy as np
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import arc_texture as A
OUT = P / "concepts/site/out/sound"; OUT.mkdir(parents=True, exist_ok=True)
REAL_FAR = dict(hits=43.6, hi=2.63, kurt=5.24, lo=0.56, var=0.45, wid=0.66, bands=[0.2, 3.6, 0.8, -4.7, 0.1, 3.5, 3.1, 5.4, 4.8, -2.9, -6.7, -7.4])
# the close root: medians of its twelve good 5 s windows (two with the arc thinning to 21 and 30 hits left out), and the ranges allowed (its
# windows' 10th to 90th percentiles, widened a little where the 6G roots run wider); ear: tests/sound_ear.py's measures
REAL = dict(hits=62, hi=4.2, kurt=16, lo=0.59, var=0.60, wid=0.66, bands=[-1.6, 2.8, -4.2, -3.0, 1.0, -5.0, -5.0, -0.2, 1.9, 4.0, 7.3, 1.6])
RANGE = dict(hits=(45, 95), hi=(3.6, 4.8), kurt=(11, 25), lo=(.49, .69), var=(.5, .7), wid=(.5, .9))
EAR = {"pop share": (.15, .40, "crackle: the share of the sound in pops"), "pop tilt": (-5, 5, "crackle: the pops' top over their middle, dB"),
       "centroid": (4000, 7000, "pitch: the tone's centre, Hz"), "echo": (.30, .55, "the tube: the repeat near 2.4 ms"),
       "swell dB": (1.4, 3.0, "rhythm: the 50 ms level's spread"), "slow 2-8": (10, 35, "rhythm: its wobble at 2 to 8 Hz, %"),
       # the texture (9e, 20 Dec): three real roots' 5 s windows (the close 8 inch, two 6G; medians 58, 88, 75 / 0.2, 7.6, 4.1 / 1.17, 2.74, 2.11 /
       # -0.32, -0.10, -0.22 / 1.28, 1.20, 1.88 / 1.12, 0.94, 1.04), the ranges their medians and a little either side
       "pops 10/s": (45, 110, "texture: pops 10 dB over their 10 ms, a second"), "pops 20/s": (0, 10, "texture: pops 20 dB over, a second (few big)"),
       "sizzle": (1.0, 3.0, "texture: the fine crackle between pops (0 is hiss)"), "roar": (-.5, .1, "texture: the roar under them, 600 Hz to 2 kHz (0 is smooth)"),
       "ring ms": (1.1, 2.0, "texture: how long a pop rings, 300 Hz to 3 kHz"), "gap cv": (.8, 1.3, "texture: the gaps between pops' spread (1 is random)")}
import sound_ear as E
ED = [250, 355, 500, 710, 1000, 1400, 2000, 2800, 4000, 5600, 8000, 11000, 16000]; SR = 44100; NF = 8192; FR = np.fft.rfftfreq(NF, 1 / SR)
def bands(X):
    Pw = np.zeros(NF // 2 + 1)
    for i in range(0, len(X) - NF, NF // 2): Pw += np.abs(np.fft.rfft(X[i:i + NF] * np.hanning(NF))) ** 2
    b = np.array([10 * np.log10(max(Pw[(FR >= ED[j]) & (FR < ED[j + 1])].sum(), 1e-12)) for j in range(12)]); nb = lambda f, w: 10 * np.log10(Pw[(FR >= f - w) & (FR < f + w)].mean())
    return (b - b.mean()).tolist(), [nb(635, 15) - (nb(575, 20) + nb(690, 15)) / 2, nb(1291, 25) - (nb(1150, 60) + nb(1430, 60)) / 2]
def rd(f):
    import wave; w = wave.open(str(f)); return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32000
def pops(X):
    # the times of pops: peaks of the 1 ms level (above 400 Hz) standing 8 dB over its 20 ms floor (s)
    from scipy.ndimage import minimum_filter1d, maximum_filter1d
    F = np.fft.rfft(X); f = np.fft.rfftfreq(len(X), 1 / SR); y = np.fft.irfft(np.where(f >= 400, F, 0), len(X))
    e = np.sqrt(np.convolve(y * y, np.ones(44) / 44, "same"))[::22]; L = 20 * np.log10(e + 1e-9)
    return np.flatnonzero((L == maximum_filter1d(L, 5)) & (L - minimum_filter1d(L, 41) >= 8)) / (SR / 22)
def tube(X):
    # the pipe's inside: how strongly the 300 Hz to 3 kHz sound repeats 2.0 to 2.9 ms later (0 to 1)
    F = np.fft.rfft(X); f = np.fft.rfftfreq(len(X), 1 / SR); z = np.fft.irfft(np.where((f >= 300) & (f < 3000), F, 0), len(X))
    ac = np.fft.irfft(np.abs(np.fft.rfft(z, 2 * len(z))) ** 2)[:int(.004 * SR)]; return float(ac[int(.002 * SR):int(.0029 * SR)].max() / ac[0])
opt = lambda k, d: next((a[len(k) + 3:] for a in sys.argv if a.startswith(f"--{k}=")), d)
def run(o, name, arc=None, amps=None, extra=()):
    f = OUT / f"{name}.wav"; r = subprocess.run(["node", str(P / "tests/twin_sound.js"), str(f), f"--arc={arc or opt('arc', '1.6')}", f"--amps={amps or opt('amps', '90')}", f"--o={json.dumps(o)}", *extra], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[:300])
    x = A.load(str(f)); Q = [A.feat(x[i:i + A.W] - x[i:i + A.W].mean()) for i in range(0, len(x) - A.W + 1, A.SR // 2) if x[i:i + A.W].std() > 1e-4]   # silent windows (stuck) left out
    g = {m: float(np.median([q[m] for q in Q])) for m in ("hits", "hi", "kurt", "lo", "var", "wid")}
    import wave; w = wave.open(str(f)); X = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32000; g["bands"], g["notes"] = bands(X); g["tube"] = tube(X.astype(np.float64)); g["ear"] = E.measure(E.load(str(f))); g["rms"] = 20 * np.log10(np.sqrt((X ** 2).mean()) + 1e-9); return g
o = json.loads(opt("o", "{}"))
if "--stick" in sys.argv:
    g1, g0 = run(o, "twin_arc08", "0.8"), run(o, "twin_root")   # a short arc held (the hand backing off each short), and the tight root
    g = run(o, "twin_stick", None, None, ["--push=1", "--pushAt=3", "--secs=7"]); J = json.loads((OUT / "twin_stick.json").read_text())
    if J["stuckAt"] is None: print(f"FAIL  pushed in at 1 mm/s the rod never stuck (it ended {J['state']}); shorts each quarter second {J['shorts']}\nNOT YET"); sys.exit(1 if "--check" in sys.argv else 0)
    import wave; w = wave.open(str(OUT / "twin_stick.wav")); X = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32000
    F = np.fft.rfft(X); fr = np.fft.rfftfreq(len(X), 1 / SR); y = np.fft.irfft(np.where(fr >= 400, F, 0), len(X))
    e = np.sqrt(np.convolve(y * y, np.ones(44) / 44, "same"))[::22]; er = len(e) / (len(X) / SR)   # the 1 ms envelope, 2,000 a second (arc_texture's)
    span = lambda a, b: e[int(a * er):int(b * er)]; st = span(.25, 2.0); md = np.median(st)
    # pops: peaks of the 1 ms level standing 8 dB over its 20 ms floor (since the crackle got sharp, 19 Dec night, an onset count over twice the
    # root's middle level reads nothing once the shorts come so fast the level never falls back between them)
    starts = pops(X); rate = lambda a, b: ((starts >= a) & (starts < b)).sum() / (b - a); sa = J["stuckAt"]; r0 = rate(.25, 2.0)
    print(f"the engine: shorts each quarter second {J['shorts'][7:17]} (from 1.75 s), stuck at {sa} s")
    win = [(a, rate(a, a + .25)) for a in np.arange(1.75, sa + .25, .25)]; print("pops a second each quarter: " + " ".join(f"{a:.2f}:{r:.0f}" for a, r in win))
    # the dead short: the rod held in the metal for tStick (1 + 2 dig) = 0.4 s before the engine calls it stuck, so the loudest moment in the
    # 0.6 s before then, and nothing as loud after it
    i0 = int((sa - .6) * er); last = (i0 + int(np.argmax(e[i0:int(sa * er)]))) / er; pk = e[int(last * er)]
    quiet = 20 * np.log10(np.sqrt((y[int((sa + .05) * SR):] ** 2).mean()) / np.sqrt((y[int(.25 * SR):int(2 * SR)] ** 2).mean()) + 1e-12)
    peak0 = np.percentile(st, 99.5); bad = 0
    # loud hits: peaks of the 1 ms level over the steady root's 99th percentile (9e, 20 Dec: with the micro-bursts the fine crackle alone gives
    # 150 to 210 of the 8 dB pops a second, as dense as a real root, so faster shorts can't raise that count; what speeds up is the loud hits)
    from scipy.ndimage import maximum_filter1d
    def envf(X):
        F = np.fft.rfft(X); f = np.fft.rfftfreq(len(X), 1 / SR); z = np.fft.irfft(np.where(f >= 400, F, 0), len(X)); return np.sqrt(np.convolve(z * z, np.ones(44) / 44, "same"))[::22]
    e0 = envf(rd(OUT / "twin_root.wav")); thr = np.percentile(e0[int(.25 * er):int(2 * er)], 99)
    loud = lambda ee: np.flatnonzero((ee == maximum_filter1d(ee, 5)) & (ee > thr)) / er
    p0, p1 = len(loud(e0)) / (len(e0) / er), len(loud(envf(rd(OUT / "twin_arc08.wav")))) / (len(envf(rd(OUT / "twin_arc08.wav"))) / er)
    lt = loud(e); lr = lambda a, b: ((lt >= a) & (lt < b)).sum() / (b - a); lwin = [(a, lr(a, a + .25)) for a in np.arange(1.75, sa + .25, .25)]; l0 = lr(.25, 2.0)
    print("loud hits a second each quarter: " + " ".join(f"{a:.2f}:{r:.0f}" for a, r in lwin))
    lq = lambda a: 20 * np.log10(np.sqrt((y[int(a * SR):int((a + .25) * SR)] ** 2).mean()) / np.sqrt((y[int(.25 * SR):int(2 * SR)] ** 2).mean()) + 1e-12)
    for ok, msg in ((p1 >= 1.2 * p0, f"a short arc held (0.8 mm) crackles faster: {p1:.0f} loud hits a second against {p0:.0f} at 1.6 mm"),
                    (max(r for a, r in lwin if a >= 2) >= 1.2 * max(l0, 1), f"the loud hits come faster as the arc closes (up to {max(r for a, r in lwin if a >= 2):.0f} a second against the root's {l0:.0f})"),
                    (max(lq(a) for a, r in win if 2 <= a < sa - .5) >= 3, f"and it gets louder (up to {max(lq(a) for a, r in win if 2 <= a < sa - .5):+.1f} dB a quarter second, before the dead short)"),
                    (pk >= peak0 and e[int((last + .06) * er):].max() < peak0, f"a last loud hit at {last:.2f} s, the dead short ({20 * np.log10(pk / peak0):+.1f} dB over the root's loudest), then nothing as loud"),
                    (quiet <= -20, f"then near silence while it's stuck ({quiet:.0f} dB against the root)")):
        print(("ok    " if ok else "FAIL  ") + msg); bad += not ok
    print("PASS" if not bad else "NOT YET"); sys.exit(1 if bad and "--check" in sys.argv else 0)
if "--keyhole" in sys.argv:
    # the tube's part: each case rendered twice from the same run, the pipe's inside driven and not (keyhole 0); what the inside adds to the
    # repeat near 2.4 ms is the difference (a short's own rattle, the sub-steps' 0.5 ms grid and the tone's low hump repeat there too)
    C = (("none", ["--pk=0"]), ("core", ["--pk=0.45"]), ("twice", ["--pk=0.9"]), ("engine", ["--keyhole"]), ("closed", ["--keyhole", "--gap=0", "--land=3.2"]))
    G = {k: (run(o, f"twin_kh_{k}", None, None, a), run(dict(o, keyhole=0), f"twin_kh_{k}_off", None, None, a)) for k, a in C}
    for k, (g, g0) in G.items(): print(f"{k:7} the tube (the repeat near 2.4 ms) {g['tube']:.2f}, without the pipe's inside {g0['tube']:.2f}")
    pr = lambda k: G[k][0]["tube"] - G[k][1]["tube"]; bad = 0
    for ok, msg in ((abs(pr("none")) < .05, f"no opening, no tube ({pr('none'):+.2f})"), (pr("core") >= .12 and G["core"][0]["tube"] >= .3, f"a keyhole the core's size sounds the tube ({pr('core'):+.2f}, to {G['core'][0]['tube']:.2f}; the real root 0.40 to 0.42 against its later passes' 0.09 to 0.18)"),
                    (pr("twice") > pr("core") + .03, f"a bigger one stronger ({pr('twice'):+.2f})"), (abs(pr("closed")) < .05, f"the root closed under the arc (a hot pass): no tube ({pr('closed'):+.2f})")):
        print(("ok    " if ok else "FAIL  ") + msg); bad += not ok
    print(("known " if pr("engine") < .05 else "ok    ") + f"the engine's own root: the tube {pr('engine'):+.2f} (under 0.05: its pool runs ahead and fills the gap, no keyhole yet)")
    print("PASS" if not bad else "NOT YET"); sys.exit(1 if bad and "--check" in sys.argv else 0)
if "--behave" in sys.argv:
    G = {k: run(o, f"twin_{k}", *a) for k, a in (("arc1.6", ("1.6", "90")), ("arc3", ("3", "90")), ("arc4.5", ("4.5", "90")), ("amps70", ("1.6", "70")), ("amps110", ("1.6", "110")))}
    hiss = lambda g: sum(g["bands"][8:]) / 4 - sum(g["bands"][:4]) / 4
    for k, g in G.items(): print(f"{k:8} loud {g['rms']:6.1f} dB  hiss {hiss(g):5.1f} dB  uneven {g['var']:.2f}  hits {g['hits']:.0f}")
    a, b, c = G["arc1.6"], G["arc3"], G["arc4.5"]; bad = 0
    for ok, msg in ((b["rms"] - a["rms"] >= 2 and c["rms"] > b["rms"], f"a longer arc is louder ({b['rms'] - a['rms']:+.1f} dB at 3 mm, {c['rms'] - a['rms']:+.1f} at 4.5)"),
                    (hiss(b) - hiss(a) >= 3 and hiss(c) >= hiss(b), f"and hissier (its top over its bottom {hiss(b) - hiss(a):+.1f} dB at 3 mm, {hiss(c) - hiss(a):+.1f} at 4.5)"),
                    (b["var"] > a["var"] and c["var"] > b["var"], f"and more uneven, it flutters ({a['var']:.2f}, {b['var']:.2f}, {c['var']:.2f})"),
                    (G["amps110"]["rms"] > a["rms"] + 1 and G["amps70"]["rms"] < a["rms"] - 1, f"more amps louder (70 A {G['amps70']['rms'] - a['rms']:+.1f} dB, 110 A {G['amps110']['rms'] - a['rms']:+.1f})")):
        print(("ok    " if ok else "FAIL  ") + msg); bad += not ok
    print("PASS" if not bad else "NOT YET"); sys.exit(1 if bad and "--check" in sys.argv else 0)
if "--fit" in sys.argv:
    o["eq"] = [0] * 12; o.setdefault("notes", [[635, 30, 0], [1291, 40, 0]])
    for it in range(3):
        g = run(o, "twin_fit"); o["eq"] = [round(e + (r - b), 1) for e, r, b in zip(o["eq"], REAL["bands"], g["bands"])]
    print("ROOT.eq =", json.dumps(o["eq"]))
g = run(o, opt("name", "twin_root")); r = REAL
print(f"{'':6}{'hits/s':>8}{'stand out':>11}{'spiky':>8}{'between':>9}{'uneven':>8}{'hit ms':>8}   tone by band, 250 Hz to 16 kHz")
for who, v in (("real", r), ("twin", g)): print(f"{who:6}{v['hits']:8.0f}{v['hi']:11.2f}{v['kurt']:8.1f}{v['lo']:9.2f}{v['var']:8.2f}{v['wid']:8.2f}   " + " ".join(f"{b:4.0f}" for b in v["bands"]))
ok = {k: RANGE[k][0] <= g[k] <= RANGE[k][1] for k in RANGE}; ok["bands"] = max(abs(a - c) for a, c in zip(g["bands"], r["bands"])) <= 3
print("      " + "  ".join(f"{k} {'ok' if v else 'OFF'}" for k, v in ok.items()))
for k, (lo, hi, what) in EAR.items():
    v = g["ear"][k]; ok[k] = lo <= v <= hi; print(f"      {'ok ' if ok[k] else 'OFF'} {what}: {v:.2f} (real {lo} to {hi})")
print("PASS" if all(ok.values()) else "NOT YET"); sys.exit(0 if all(ok.values()) or "--check" not in sys.argv else 1)
