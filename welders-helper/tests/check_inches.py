"""Checks the inch readouts: the helper on known values, then the fit-up step as the player taps."""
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
    pg.evaluate("startShift(1,{}); enterFit()")
    pg.wait_for_timeout(3000)
    rd = "document.getElementById('fG').querySelector('b').textContent + ' ' + document.getElementById('vG').textContent + ' | ' + document.getElementById('fH').querySelector('b').textContent + ' ' + document.getElementById('vH').textContent"
    print("fit start:", pg.evaluate(rd))
    for a in ["g+", "g-", "g-", "h+", "h+"]:
        pg.evaluate(f"fitAct('{a}')")
        print(f"after {a}:", pg.evaluate(rd))
    pg.evaluate("__G().t.gap = 2.0; __G().t.hl = 0; updFitUI()")
    for gap in [0.4, 0.8, 1.2, 1.6, 2.4, 2.8, 3.2]:
        pg.evaluate(f"__G().t.gap = {gap}; updFitUI()")
        print(f"gap {gap} mm shows", pg.evaluate("document.getElementById('vG').textContent"))
    pg.evaluate("__G().t.gap = 2.0; updFitUI()")
    print("set 2.0 / 0:", pg.evaluate(rd))
    pg.screenshot(path=str(pathlib.Path(__file__).with_name("fit.png")))
    pg.evaluate("tack()")
    pg.wait_for_timeout(300)
    print("tack result:", pg.evaluate("document.querySelector('.det') ? document.querySelector('.det').textContent : document.getElementById('pb').textContent.slice(0,200)"))
    print("errors:", errs or "none")
    b.close()
