# M6 of Shad's digital twin: the engine's arc sound (play/arcvoice.js, made by tests/twin_sound.js) measured beside a real 8 inch root (the
# numbers and the ruler are tests/sound_passes.py's: FyM4wm0cdQM, 1/8 6010 downhill). I can't hear, so this is the ruler; Shad's ear is the last word.
#   python -I tests/twin_sound.py [--arc=1.6] [--amps=90] [--o={json}] [--name=twin_root] [--fit] [--check] [--behave] [--keyhole]
# --behave: the sound as feedback (Shad's doc, M6): a longer arc louder, hissier and more uneven (it thins to hiss and flutter); more amps louder
# --keyhole: the pipe's notes driven by the arc's share through the root (a steady stand-in share: none, a core-sized keyhole's, twice that),
#   then by the engine's own opening (the tight root, and the root closed under it as on a hot pass)
# --stick: about to stick. A tight root, then from 3 s the hand pushes the rod in at 1 mm/s and never backs off (freezing once it sticks):
#   the hits come faster as the arc closes, then a last loud hit (the dead short) and near silence while it's stuck; and a short arc held
#   (0.8 mm, the hand backing off each short) crackles faster than the tight root
# --fit: set the fixed filter (the pipe, hood and air: twelve half-octave gains) so the bands match the real root, and print it for ROOT.eq
import sys, json, subprocess, pathlib, numpy as np
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import arc_texture as A
OUT = P / "concepts/site/out/sound"; OUT.mkdir(parents=True, exist_ok=True)
REAL = dict(hits=43.6, hi=2.63, kurt=5.24, lo=0.56, var=0.45, wid=0.66, bands=[0.2, 3.6, 0.8, -4.7, 0.1, 3.5, 3.1, 5.4, 4.8, -2.9, -6.7, -7.4])
ED = [250, 355, 500, 710, 1000, 1400, 2000, 2800, 4000, 5600, 8000, 11000, 16000]; SR = 44100; NF = 8192; FR = np.fft.rfftfreq(NF, 1 / SR)
def bands(X):
    Pw = np.zeros(NF // 2 + 1)
    for i in range(0, len(X) - NF, NF // 2): Pw += np.abs(np.fft.rfft(X[i:i + NF] * np.hanning(NF))) ** 2
    b = np.array([10 * np.log10(max(Pw[(FR >= ED[j]) & (FR < ED[j + 1])].sum(), 1e-12)) for j in range(12)]); nb = lambda f, w: 10 * np.log10(Pw[(FR >= f - w) & (FR < f + w)].mean())
    return (b - b.mean()).tolist(), [nb(635, 15) - (nb(575, 20) + nb(690, 15)) / 2, nb(1291, 25) - (nb(1150, 60) + nb(1430, 60)) / 2]
opt = lambda k, d: next((a[len(k) + 3:] for a in sys.argv if a.startswith(f"--{k}=")), d)
def run(o, name, arc=None, amps=None, extra=()):
    f = OUT / f"{name}.wav"; r = subprocess.run(["node", str(P / "tests/twin_sound.js"), str(f), f"--arc={arc or opt('arc', '1.6')}", f"--amps={amps or opt('amps', '90')}", f"--o={json.dumps(o)}", *extra], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[:300])
    x = A.load(str(f)); Q = [A.feat(x[i:i + A.W] - x[i:i + A.W].mean()) for i in range(0, len(x) - A.W + 1, A.SR // 2)]
    g = {m: float(np.median([q[m] for q in Q])) for m in ("hits", "hi", "kurt", "lo", "var", "wid")}
    import wave; w = wave.open(str(f)); X = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32000; g["bands"], g["notes"] = bands(X); g["rms"] = 20 * np.log10(np.sqrt((X ** 2).mean()) + 1e-9); return g
o = json.loads(opt("o", "{}"))
if "--stick" in sys.argv:
    g1, g0 = run(o, "twin_arc08", "0.8"), run(o, "twin_root")   # a short arc held (the hand backing off each short), and the tight root
    g = run(o, "twin_stick", None, None, ["--push=1", "--pushAt=3", "--secs=7"]); J = json.loads((OUT / "twin_stick.json").read_text())
    if J["stuckAt"] is None: print(f"FAIL  pushed in at 1 mm/s the rod never stuck (it ended {J['state']}); shorts each quarter second {J['shorts']}\nNOT YET"); sys.exit(1 if "--check" in sys.argv else 0)
    import wave; w = wave.open(str(OUT / "twin_stick.wav")); X = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32000
    F = np.fft.rfft(X); fr = np.fft.rfftfreq(len(X), 1 / SR); y = np.fft.irfft(np.where(fr >= 400, F, 0), len(X))
    e = np.sqrt(np.convolve(y * y, np.ones(44) / 44, "same"))[::22]; er = len(e) / (len(X) / SR)   # the 1 ms envelope, 2,000 a second (arc_texture's)
    span = lambda a, b: e[int(a * er):int(b * er)]; st = span(.25, 2.0); md = np.median(st); on = e > 2 * md; starts = np.flatnonzero(on[1:] & ~on[:-1]) / er
    rate = lambda a, b: ((starts >= a) & (starts < b)).sum() / (b - a); sa = J["stuckAt"]; r0 = rate(.25, 2.0)
    print(f"the engine: shorts each quarter second {J['shorts'][7:17]} (from 1.75 s), stuck at {sa} s")
    win = [(a, rate(a, a + .25)) for a in np.arange(1.75, sa + .25, .25)]; print("hits a second each quarter: " + " ".join(f"{a:.2f}:{r:.0f}" for a, r in win))
    # the dead short: the rod held in the metal for tStick (1 + 2 dig) = 0.4 s before the engine calls it stuck, so the loudest moment in the
    # 0.6 s before then, and nothing as loud after it
    i0 = int((sa - .6) * er); last = (i0 + int(np.argmax(e[i0:int(sa * er)]))) / er; pk = e[int(last * er)]
    quiet = 20 * np.log10(np.sqrt((y[int((sa + .05) * SR):] ** 2).mean()) / np.sqrt((y[int(.25 * SR):int(2 * SR)] ** 2).mean()) + 1e-12)
    peak0 = np.percentile(st, 99.5); bad = 0
    for ok, msg in ((g1["hits"] >= 1.5 * g0["hits"], f"a short arc held (0.8 mm) crackles faster: {g1['hits']:.0f} hits a second against {g0['hits']:.0f} at 1.6 mm"),
                    (max(r for a, r in win if a >= 2) >= 1.5 * r0, f"the hits come faster as the arc closes (up to {max(r for a, r in win if a >= 2):.0f} a second against the root's {r0:.0f})"),
                    (pk >= peak0 and e[int((last + .06) * er):].max() < peak0, f"a last loud hit at {last:.2f} s, the dead short ({20 * np.log10(pk / peak0):+.1f} dB over the root's loudest), then nothing as loud"),
                    (quiet <= -20, f"then near silence while it's stuck ({quiet:.0f} dB against the root)")):
        print(("ok    " if ok else "FAIL  ") + msg); bad += not ok
    print("PASS" if not bad else "NOT YET"); sys.exit(1 if bad and "--check" in sys.argv else 0)
if "--keyhole" in sys.argv:
    G = {k: run(o, f"twin_kh_{k}", None, None, a) for k, a in (("none", ["--pk=0"]), ("core", ["--pk=0.45"]), ("twice", ["--pk=0.9"]), ("engine", ["--keyhole"]), ("closed", ["--keyhole", "--gap=0", "--land=3.2"]))}
    for k, g in G.items(): print(f"{k:7} the pipe's notes {g['notes'][0]:5.1f} and {g['notes'][1]:5.1f} dB proud")
    pr = lambda g: min(g["notes"]); bad = 0
    for ok, msg in ((pr(G["none"]) < 1.5, f"no opening, no notes ({pr(G['none']):.1f} dB)"), (pr(G["core"]) > 1.5, f"a keyhole the core's size sings as the real root ({pr(G['core']):.1f} dB)"),
                    (pr(G["twice"]) > pr(G["core"]) + 1, f"a bigger one louder ({pr(G['twice']) - pr(G['core']):+.1f} dB)"), (pr(G["closed"]) < 1.5, f"the root closed under the arc (a hot pass): no notes ({pr(G['closed']):.1f} dB)")):
        print(("ok    " if ok else "FAIL  ") + msg); bad += not ok
    print(("known " if pr(G["engine"]) < 1.5 else "ok    ") + f"the engine's own root: notes {pr(G['engine']):.1f} dB proud (under 1.5: its pool runs ahead and fills the gap, no keyhole yet)")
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
ok = dict(hits=abs(g["hits"] - r["hits"]) <= 10, hi=abs(g["hi"] - r["hi"]) <= .5, kurt=abs(g["kurt"] - r["kurt"]) <= max(3, r["kurt"] * .3), wid=abs(g["wid"] - r["wid"]) <= .25, lo=abs(g["lo"] - r["lo"]) <= .1, bands=max(abs(a - c) for a, c in zip(g["bands"], r["bands"])) <= 3, notes=min(g["notes"]) > 1.5)
print("      " + "  ".join(f"{k} {'ok' if v else 'OFF'}" for k, v in ok.items()), f"  the pipe's notes stand {g['notes'][0]:.1f} and {g['notes'][1]:.1f} dB proud")
print("PASS" if all(ok.values()) else "NOT YET"); sys.exit(0 if all(ok.values()) or "--check" not in sys.argv else 1)
