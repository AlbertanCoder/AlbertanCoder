"""Screenshot a step. Usage: python shot.py <index.html> "<js to run>" <out-name> [wait-ms]
Takes one shot at each of 844x390, 740x300 and 390x844, named <out-name>-<w>x<h>.png in this folder,
and reports script errors and any panel content that overflows."""
import sys, pathlib
from playwright.sync_api import sync_playwright

here = pathlib.Path(__file__).parent
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
js, name = sys.argv[2], sys.argv[3]
wait = int(sys.argv[4]) if len(sys.argv) > 4 else 2500
OVER = """() => { const pb = document.getElementById('pb'); if (!pb) return 'no panel';
  const bad = [...pb.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(), q = pb.getBoundingClientRect();
    return r.width && (r.bottom > q.bottom + 1 || r.right > q.right + 1); }).map(e => e.tagName + '.' + e.className + ' ' + (e.textContent || '').trim().slice(0, 30));
  return bad.length ? bad.slice(0, 6).join(' / ') : 'fits'; }"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(844, 390), (740, 300), (390, 844)]:
        pg = b.new_page(viewport={"width": w, "height": h})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(url)
        pg.wait_for_function("window.__G && window.__F", timeout=20000)
        pg.evaluate(js)
        pg.wait_for_timeout(wait)
        out = here / f"{name}-{w}x{h}.png"
        pg.screenshot(path=str(out))
        print(f"{w}x{h}: panel {pg.evaluate(OVER)}; errors: {errs or 'none'}")
        pg.close()
    b.close()
