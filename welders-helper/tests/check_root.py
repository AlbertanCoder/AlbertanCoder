"""Opens the root step 40 times and checks the amp targets and gauge."""
import sys, pathlib
from playwright.sync_api import sync_playwright

url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 844, "height": 390})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url)
    pg.wait_for_function("window.__G && window.__F", timeout=20000)
    print("enterRoot is global:", pg.evaluate("typeof enterRoot"))
    res = pg.evaluate("""() => {
      const out = {targets: [], start: [], ticks: '', reading: '', needle: ''};
      startShift(1,{});
      for (let i = 0; i < 40; i++) {
        __G().amps = 114 + Math.floor(Math.random() * 17);
        enterRoot();
        out.targets.push(...__G().t.tg);
        out.start.push(Math.round(__G().t.amps));
      }
      out.ticks = [...document.querySelectorAll('.gauge .tk')].map(e => e.textContent + '@' + e.style.left).join(' ');
      out.reading = document.getElementById('aR').textContent;
      out.needle = document.getElementById('aN').style.left;
      out.want = document.querySelector('.want').textContent;
      step(-5); step(-5);
      out.after = document.getElementById('aR').textContent;
      return out;
    }""")
    t = res["targets"]
    print("targets min/max:", min(t), max(t))
    print("start amps min/max:", min(res["start"]), max(res["start"]))
    print("gauge ticks:", res["ticks"])
    print("reading:", res["reading"], "needle:", res["needle"], "after -10:", res["after"])
    print("line:", res["want"])
    print("errors:", errs or "none")
    b.close()
