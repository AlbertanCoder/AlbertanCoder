"""Opens the root and pack steps, lets the 3D scene run in each, and prints what the player sees."""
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
    pg.evaluate("startShift(1,{}); enterRoot()")
    pg.wait_for_timeout(2500)
    print("root, Griff says:", pg.evaluate("document.getElementById('wline') ? document.getElementById('wline').textContent : ''"))
    pg.evaluate("enterPack()")
    pg.wait_for_timeout(1500)
    print("pack buttons:", pg.evaluate("[...document.querySelectorAll('.pk button')].map(b => b.textContent.trim()).join(' | ')"))
    pg.screenshot(path=str(pathlib.Path(__file__).with_name("pack.png")))
    print("errors:", errs or "none")
    b.close()
