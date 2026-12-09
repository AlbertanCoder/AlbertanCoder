"""Plays one whole quick-shift joint. Answers choices correctly, lets every hands-on step run out its
timer, and prints the order the steps came in. Fails on any script error.
Usage: python bot_joint.py <path-to-index.html> [seconds-limit] [--shots]  (--shots saves bm_NN_<step>.png at each new step)"""
import sys, time, pathlib
from playwright.sync_api import sync_playwright

url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
SHOTS = "--shots" in sys.argv
limit = float(args[1]) if len(args) > 1 else 420

TICK = """() => {
  const G = __G(); if (!G) return {m: 'none'};
  const m = G.mode, t = G.t || {};
  if (m === 'verdict') afterVerdict();
  else if (m === 'tailgate') startJoint(0);
  else if (m === 'inter') startJoint(G.j + 1);
  else if (m === 'signal' && t.ph === 'stance') { let i = t.opts.findIndex(o => o.ok); if (i < 0) i = t.opts.findIndex(o => !o.run); stance(i); }
  else if (m === 'prob' && !t.done) choose(t.opts.findIndex(o => o.ok));
  else if (m === 'tool' && !t.done) pickTool(t.tool.k);
  else if (m === 'dylan' && t.ph === 1 && !t.done) { const i = t.opts.findIndex(o => o.ok); dyAns(i < 0 ? 0 : i); }
  return {m, over: !!G.over, tasks: (G.tasks || []).join(','), clock: G.clock, stamp: (document.querySelector('.stamp') || {}).textContent || ''};
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 844, "height": 390})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url)
    pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{})")
    seen, last, stamps, t0 = [], None, [], time.time()
    tasks = ""
    while time.time() - t0 < limit:
        r = pg.evaluate(TICK)
        tasks = r.get("tasks") or tasks
        if r["m"] != last:
            seen.append(r["m"]); last = r["m"]
            if SHOTS: pg.wait_for_timeout(1800); pg.screenshot(path=str(pathlib.Path(__file__).with_name(f"bm_{len(seen):02d}_{r['m']}.png")))
        if r.get("stamp") and (not stamps or stamps[-1] != r["stamp"]):
            stamps.append(r["stamp"])
        if r.get("over") or r["m"] in ("end", "none"):
            break
        pg.wait_for_timeout(400)
    print("planned steps:", tasks)
    print("steps seen:  ", " > ".join(x for x in seen if x != "verdict"))
    print("results:     ", " | ".join(stamps))
    print("finished:", bool(r.get("over")) or r["m"] == "end", f"in {time.time() - t0:.0f}s")
    print("errors:", errs or "none")
    pg.screenshot(path=str(pathlib.Path(__file__).with_name("bot_end.png")))
    b.close()
    sys.exit(1 if errs else 0)
