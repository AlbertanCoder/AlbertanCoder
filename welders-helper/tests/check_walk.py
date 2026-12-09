"""Screenshots the root step: normal camera, then a wide camera, to see the helper at the welder."""
import sys, pathlib
from playwright.sync_api import sync_playwright

here = pathlib.Path(__file__).parent
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 844, "height": 390})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url)
    pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{}); enterRoot()")
    pg.wait_for_timeout(5000)
    pg.screenshot(path=str(here / "root_joint.png"))
    pg.evaluate("__S3.view('grind')")
    pg.wait_for_timeout(2500)
    pg.screenshot(path=str(here / "root_wide.png"))
    print("errors:", errs or "none")
    b.close()
