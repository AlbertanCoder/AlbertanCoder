"""Run JS in the game (test mode) and print the result. Usage: python ev.py <index.html> "<js expression>" [wait-ms]"""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 844, "height": 390})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url)
    pg.wait_for_function("window.__G && window.__F", timeout=20000)
    r = pg.evaluate(sys.argv[2])
    if len(sys.argv) > 3:
        pg.wait_for_timeout(int(sys.argv[3]))
    print(r)
    print("errors:", errs or "none")
    b.close()
