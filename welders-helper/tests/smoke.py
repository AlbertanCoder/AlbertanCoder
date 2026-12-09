"""Load check for Welder's Helper: opens the game in test mode and fails on any script error.
Usage: python smoke.py <path-to-index.html> [extra JS expression that must return true]"""
import sys, pathlib
from playwright.sync_api import sync_playwright

page_path = pathlib.Path(sys.argv[1]).resolve()
extra = sys.argv[2] if len(sys.argv) > 2 else None
url = page_path.as_uri() + "?bot&n=1"
problems = []

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(844, 390), (740, 300), (390, 844)]:
        pg = b.new_page(viewport={"width": w, "height": h})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(url)
        pg.wait_for_function("window.__G && window.__F && window.__S3", timeout=20000)
        pg.wait_for_timeout(1500)
        if extra:
            ok = pg.evaluate(extra)
            if ok is not True:
                errs.append(f"check failed: {extra} -> {ok}")
        print(f"{w}x{h}: {'OK' if not errs else 'PROBLEMS'}")
        for e in errs:
            print("   ", e[:200])
        problems += errs
        pg.close()
    b.close()

sys.exit(1 if problems else 0)
