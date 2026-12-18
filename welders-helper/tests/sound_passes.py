# The sound of the arc on each pass, measured against a real joint (Shad 17 Dec: perfect the sound of 6010 and 8010, root, hot pass, fill and cap).
#   python tests/sound_passes.py [--check] [--old]
# Makes six seconds of the game's arc for each pass exactly as the game feeds it, saves them to concepts/site/out/sound/<pass>.wav, and measures
# them beside a real 8 inch joint welded downhill with 1/8 6010 and 5/32 8010 (FyM4wm0cdQM, "Sounds of an 8 inch Pipe Weld": the same pipe and
# rods as the game, 21 minutes of arc with nobody talking). Fill and cap are measured from close up, through the lens. The root and hot pass
# were only filmed from a few metres back, so theirs are the far numbers moved by what fill and cap change when the camera comes close: a guess.
# I can't hear, so this is the ruler. --check fails if a pass is outside the allowed distance. The last word is Shad's ear.
import sys, pathlib, base64, wave, numpy as np
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import arc_texture as A
OUT = P / "concepts/site/out/sound"; OUT.mkdir(parents=True, exist_ok=True)
# hits a second, how far they stand out (hi), how spiky (kurt), how dead between hits (lo), how uneven (var), ms a hit lasts (wid), and the tone
# in twelve half-octave bands from 250 Hz to 16 kHz (dB against their own average), with the yard's background taken off the real one
REAL = {
    "root": dict(hits=43.6, hi=2.63, kurt=5.24, lo=0.56, var=0.45, wid=0.66, bands=[0.2, 3.6, 0.8, -4.7, 0.1, 3.5, 3.1, 5.4, 4.8, -2.9, -6.7, -7.4]),
    "hot": dict(hits=57.08, hi=3.08, kurt=8.36, lo=0.55, var=0.52, wid=0.77, bands=[-4.8, 2.7, 2.9, -1.2, -0.3, 2.3, 3.4, 5.7, 5.5, -1.9, -5.9, -8.6]),
    "fill": dict(hits=60.0, hi=3.8, kurt=17.2, lo=0.55, var=0.61, wid=0.78, bands=[-7.4, -1.6, 1.4, -0.3, -0.5, 1.2, 6.7, 7.5, 6.3, -1.1, -4.5, -7.7]),
    "cap": dict(hits=46.0, hi=3.3, kurt=11.0, lo=0.59, var=0.53, wid=0.7, bands=[-4.4, 1.8, 1.7, -0.4, 0.8, 4.1, 3.3, 6.6, 5.1, 0.1, -7.5, -11.1]),
}
ED = [250, 355, 500, 710, 1000, 1400, 2000, 2800, 4000, 5600, 8000, 11000, 16000]; SR = 44100; NF = 8192; FR = np.fft.rfftfreq(NF, 1 / SR)
def bands(X):
    Pw = np.zeros(NF // 2 + 1)
    for i in range(0, len(X) - NF, NF // 2): Pw += np.abs(np.fft.rfft(X[i:i + NF] * np.hanning(NF))) ** 2
    b = np.array([10 * np.log10(max(Pw[(FR >= ED[j]) & (FR < ED[j + 1])].sum(), 1e-12)) for j in range(12)]); nb = lambda f, w: 10 * np.log10(Pw[(FR >= f - w) & (FR < f + w)].mean())
    return (b - b.mean()).tolist(), [nb(635, 15) - (nb(575, 20) + nb(690, 15)) / 2, nb(1291, 25) - (nb(1150, 60) + nb(1430, 60)) / 2]
# what the game sends ARCSND.set on a good run of each pass (play/hood.js)
OLD = "--old" in sys.argv  # --old: the one voice every pass had before 17 Dec, saved as <pass>_old.wav, for listening side by side
FEED = {"root": "{on:true,pass:'root',kh:2,push:.12}", "hot": "{on:true,pass:'hot',kh:.9,push:.12}", "fill": "{on:true,pass:'fill',kh:.9,push:.12}", "cap": "{on:true,pass:'cap',kh:.9,push:.12}"}
JS = """async(feed)=>{const sr=44100,c=new OfflineAudioContext(1,sr*6,sr),g=c.createGain();g.gain.value=.25;g.connect(c.destination);const a=ARCSND.make(c,g),p=eval('('+feed+')');for(let t=0;t<6;t+=.05)a.set(p,t);
 const d=(await c.startRendering()).getChannelData(0),o=new Int16Array(d.length);for(let i=0;i<d.length;i++)o[i]=Math.max(-1,Math.min(1,d[i]))*32000;const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)}"""
got = {}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto("about:blank"); pg.add_script_tag(path=str(P / "concepts/site/play/arcsound.js"))
    for k, feed in FEED.items():
        raw = base64.b64decode(pg.evaluate(JS, feed.replace(f"pass:'{k}',", "") if OLD else feed)); f = OUT / (f"{k}_old.wav" if OLD else f"{k}.wav"); w = wave.open(str(f), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(raw); w.close()
        x = A.load(str(f))[A.SR:]; Q = [A.feat(x[i:i + A.W] - x[i:i + A.W].mean()) for i in range(0, len(x) - A.W + 1, A.SR // 2)]
        got[k] = {m: float(np.median([q[m] for q in Q])) for m in ("hits", "hi", "kurt", "lo", "var", "wid")}; X = np.frombuffer(raw, "<i2").astype(np.float32)[SR:] / 32000; got[k]["bands"], got[k]["notes"] = bands(X); got[k]["rms"] = 20 * np.log10(np.sqrt((X * X).mean()) + 1e-9)
    b.close()
bad = 0; print(f"{'':11}{'hits/s':>8}{'stand out':>11}{'spiky':>8}{'between':>9}{'uneven':>8}{'hit ms':>8}   tone by band, 250 Hz to 16 kHz")
for k in FEED:
    for who, r in (("real", REAL[k]), ("game", got[k])): print(f"{k + ' ' + who:11}{r['hits']:8.0f}{r['hi']:11.1f}{r['kurt']:8.1f}{r['lo']:9.2f}{r['var']:8.2f}{r['wid']:8.2f}   " + " ".join(f"{v:4.0f}" for v in r["bands"]))
    g, r = got[k], REAL[k]; ok = abs(g["hits"] - r["hits"]) <= 10 and abs(g["hi"] - r["hi"]) <= .5 and abs(g["kurt"] - r["kurt"]) <= max(3, r["kurt"] * .3) and abs(g["wid"] - r["wid"]) <= .25 and abs(g["lo"] - r["lo"]) <= .1 and max(abs(a - c) for a, c in zip(g["bands"], r["bands"])) <= 4
    bad += not ok; print(f"{'':11}{'close to the real one' if ok else 'OFF'}   loudness {g['rms']:.1f} dB")
if not OLD:
    lev = [got[k]["rms"] for k in FEED]; even = max(lev) - min(lev) <= 2; print(("ok    " if even else "FAIL  ") + f"the four passes are as loud as each other (within 2 dB: {max(lev) - min(lev):.1f})"); bad += not even
    smooth = min(FEED, key=lambda k: got[k]["kurt"]) == "root" and min(FEED, key=lambda k: got[k]["hi"]) == "root"; print(("ok    " if smooth else "FAIL  ") + "the root is the smoothest of the four, as on the real joint"); bad += not smooth
    n = got["root"]["notes"]; o = max(max(got[k]["notes"]) for k in ("hot", "fill", "cap")); ring = min(n) > 1.5 and o < 1.5; print(("ok    " if ring else "FAIL  ") + f"only the root makes the pipe sing: its two notes stand {n[0]:.1f} and {n[1]:.1f} dB proud (real: 3.7 and 2.4), the other passes at most {o:.1f}"); bad += not ring
print("PASS" if not bad else f"NOT YET ({bad})"); sys.exit(1 if bad and "--check" in sys.argv else 0)
