"""Screenshot the game's logo (SVG version) big, and Griff's hood in 3D."""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 900, "height": 420})
    pg.goto(url)
    pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("""() => { const d=document.createElement('div'); d.style.cssText='position:fixed;inset:0;z-index:999;background:#888;display:flex;align-items:center;justify-content:center';
      d.innerHTML=logoSVG('x'); d.firstChild.style.width='800px'; document.body.appendChild(d); }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(here / "logo_now.png"))
    b.close()
