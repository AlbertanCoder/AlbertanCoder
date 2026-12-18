# The sound of the arc on each pass, measured against a real joint (Shad 17 Dec: perfect the sound of 6010 and 8010, root, hot pass, fill and cap).
#   python tests/sound_passes.py [--check]
# Makes six seconds of the game's arc for each pass exactly as the game feeds it, saves them to concepts/site/out/sound/<pass>.wav, and measures
# them with tests/arc_texture.py beside the same numbers from a real downhill pipe joint (yPOjDCWl3bY: one welder, one microphone, all four
# passes, only the stretches with the arc on and nobody talking; 30 to 90 two-second windows a pass).
# I can't hear, so this is the ruler. --check fails if a pass is outside the allowed distance from the real one. The last word is Shad's ear.
import sys, pathlib, base64, wave, numpy as np
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import arc_texture as A
OUT = P / "concepts/site/out/sound"; OUT.mkdir(parents=True, exist_ok=True)
# hits a second, how far they stand out, how spiky (kurt), how dead between hits (lo), ms a hit lasts, and the level in seven bands
# (80-250, 250-500, 500-1k, 1-2k, 2-4k, 4-7k, 7-12k Hz; dB below the whole)
REAL = {
    "root": dict(hits=76.75, hi=3.7, kurt=12.5, lo=.57, var=.56, wid=.53, lv=[-17, -15, -15, -19.5, -15, -8, -2]),
    "hot":  dict(hits=91.0, hi=4.6, kurt=18.2, lo=.50, var=.69, wid=.53, lv=[-18, -20, -21, -21, -14, -7, -2]),
    "fill": dict(hits=74.5, hi=4.7, kurt=15.45, lo=.51, var=.70, wid=.55, lv=[-10.5, -10.5, -10.5, -13.5, -15, -8, -5]),
    "cap":  dict(hits=76.75, hi=4.8, kurt=18.25, lo=.51, var=.70, wid=.59, lv=[-18.5, -16, -18, -20, -14, -9, -2]),
}
# what the game sends ARCSND.set on a good run of each pass (play/hood.js)
OLD = "--old" in sys.argv  # --old: the one voice every pass had before 17 Dec, saved as <pass>_old.wav, for listening side by side
FEED = {"root": "{on:true,pass:'root',kh:2,push:.12}", "hot": "{on:true,pass:'hot',kh:.9,push:.12}", "fill": "{on:true,pass:'fill',kh:.9,push:.12}", "cap": "{on:true,pass:'cap',kh:.9,push:.12}"}
JS = """async(feed)=>{const sr=44100,c=new OfflineAudioContext(1,sr*6,sr),g=c.createGain();g.gain.value=.25;g.connect(c.destination);const a=ARCSND.make(c,g),p=eval('('+feed+')');for(let t=0;t<6;t+=.05)a.set(p,t);
 const d=(await c.startRendering()).getChannelData(0),o=new Int16Array(d.length);for(let i=0;i<d.length;i++)o[i]=Math.max(-1,Math.min(1,d[i]))*32000;const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)}"""
got = {}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto("about:blank"); pg.add_script_tag(path=str(P / "concepts/site/play/arcsound.js"))
    TRY = next((x[6:] for x in sys.argv if x.startswith("--try=")), None)  # --try='{"hot":{"arc":{"rate":280},"eq":[-8,-3,2]}}' tries numbers without editing the game
    if TRY: pg.evaluate("t=>{for(const k in t){Object.assign(ARCSND.PASS[k].arc,t[k].arc||{});if(t[k].eq)ARCSND.PASS[k].eq=t[k].eq}}", __import__("json").loads(TRY))
    for k, feed in FEED.items():
        raw = base64.b64decode(pg.evaluate(JS, feed.replace(f"pass:'{k}',", "") if OLD else feed)); f = OUT / (f"{k}_old.wav" if OLD else f"{k}.wav"); w = wave.open(str(f), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(raw); w.close()
        x = A.load(str(f))[A.SR:]; Q = [A.feat(x[i:i + A.W] - x[i:i + A.W].mean()) for i in range(0, len(x) - A.W + 1, A.SR // 2)]
        got[k] = {m: np.median([q[m] for q in Q], axis=0).tolist() for m in ("hits", "hi", "kurt", "lo", "var", "wid", "lv")}; got[k]["rms"] = 20 * np.log10(np.sqrt((x * x).mean()) + 1e-9)
    b.close()
bad = 0; print(f"{'':11}{'hits/s':>8}{'stand out':>11}{'spiky':>8}{'between':>9}{'uneven':>8}{'hit ms':>8}   level by band, low to high")
for k in FEED:
    for who, r in (("real", REAL[k]), ("game", got[k])): print(f"{k + ' ' + who:11}{r['hits']:8.0f}{r['hi']:11.1f}{r['kurt']:8.1f}{r['lo']:9.2f}{r['var']:8.2f}{r['wid']:8.2f}   " + " ".join(f"{v:5.0f}" for v in r["lv"]))
    g, r = got[k], REAL[k]; ok = abs(g["hits"] - r["hits"]) <= 12 and abs(g["hi"] - r["hi"]) <= .8 and abs(g["kurt"] - r["kurt"]) <= 4 and abs(g["wid"] - r["wid"]) <= .15 and abs(g["lo"] - r["lo"]) <= .12 and max(abs(a - c) for a, c in zip(g["lv"], r["lv"])) <= 5
    bad += not ok; print(f"{'':11}{'close to the real one' if ok else 'OFF'}   loudness {g['rms']:.1f} dB")
order = lambda d, m: sorted(FEED, key=lambda k: d[k][m]); same = order(got, "hits")[-1] == "hot" and order(got, "kurt")[0] == "root"
print(("ok    " if same else "FAIL  ") + "the hot pass crackles fastest and the root is the smoothest, as on the real joint"); bad += not same
print("PASS" if not bad else f"NOT YET ({bad})"); sys.exit(1 if bad and "--check" in sys.argv else 0)
