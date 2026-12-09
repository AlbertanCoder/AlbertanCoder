"""Career flow check for 'repairs come out at the next tailgate'.
Sign on, play one-joint shifts by skipping to the end, and check where the X-ray sheet shows up."""
import sys, pathlib, json
from playwright.sync_api import sync_playwright

here = pathlib.Path(__file__).parent
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
W, H = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (844, 390)

def txt(pg, sel):
    return pg.evaluate(f"(document.querySelector({json.dumps(sel)})||{{}}).textContent||''").strip()

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": W, "height": H})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url)
    pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("localStorage.removeItem('tgw.career')")
    pg.evaluate("__F.newCareer(); document.getElementById('orI').checked=false; document.getElementById('hireB').click()")
    C = lambda: pg.evaluate("__C()")
    print("signed on, shift:", C()["shift"], "rep:", C()["rep"])

    def play_shift(label):
        pg.evaluate("__F.careerShift(false)")
        pg.wait_for_timeout(600)
        reveal = pg.evaluate("!document.getElementById('end').hidden")
        head = txt(pg, "#end .endk") if reveal else ""
        print(f"[{label}] start: mode={pg.evaluate('__G().mode')}, sheet showing={reveal} {head}")
        if reveal:
            print("   sheet:", txt(pg, "#end .endt"), "|", txt(pg, "#end .stats").replace("\n", " ")[:160])
            pg.screenshot(path=str(here / f"reveal-{label}.png"))
            c = C(); print("   after reveal: rep", c["rep"], "lastX", c.get("lastX"), "pending", c.get("pendingX") is not None, "hitch reps", c["h"]["reps"], "bank", c["bank"])
            pg.click("#stubB"); pg.wait_for_timeout(300)
            print("   after Got it: overlay hidden =", pg.evaluate("document.getElementById('end').hidden"), "mode", pg.evaluate("__G().mode"))
        pg.evaluate("startJoint(0); __G().jr[0].def=[{k:'ip',at:'6'}]")  # one risk so the sheet can go either way
        pg.evaluate("jointDone()")
        pg.wait_for_timeout(300)
        c = C()
        print(f"   end of shift: '{txt(pg, '#end .endt')}' pending saved={c.get('pendingX') is not None} rep={c['rep']} shift={c['shift']}")
        print("   lede:", txt(pg, "#end .lede")[-90:])
        print("   button:", txt(pg, "#again"))
        return c

    play_shift("s1")
    pg.screenshot(path=str(here / "stub-s1.png"))
    pg.click("#again"); pg.wait_for_timeout(300)
    print("motel:", txt(pg, "#end .endk"))
    pg.click("#co button"); pg.wait_for_timeout(200); pg.click("#toTruck"); pg.wait_for_timeout(300)
    play_shift("s2")
    # jump to the last shift of the hitch
    pg.evaluate("(() => { const c=__C(); c.shift=4; })()")
    pg.click("#again"); pg.wait_for_timeout(300)
    pg.click("#co button"); pg.wait_for_timeout(200); pg.click("#toTruck"); pg.wait_for_timeout(300)
    play_shift("s5")
    pg.click("#again"); pg.wait_for_timeout(400)
    print("after shift 5 button:", txt(pg, "#end .endk"), "|", txt(pg, "#end .endt"))
    pg.screenshot(path=str(here / "reveal-dayoff.png"))
    pg.click("#stubB"); pg.wait_for_timeout(300)
    c = C()
    print("days off screen:", txt(pg, "#end .endk"), "| hitch reps", c["h"]["reps"], "joints", c["h"]["joints"], "pending", c.get("pendingX") is not None)
    print("errors:", errs or "none")
    b.close()
