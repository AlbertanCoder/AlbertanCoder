"""Save the on-page transcript of each video to yt/tx_<id>.txt. Usage: python yt_tx.py <id>[,<id>...]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
out = pathlib.Path(__file__).with_name("yt")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(locale="en-US", viewport={"width": 1280, "height": 900})
    for vid in sys.argv[1].split(","):
        pg.goto(f"https://www.youtube.com/watch?v={vid}", wait_until="domcontentloaded"); pg.wait_for_timeout(5000)
        try:
            pg.locator("#description-inline-expander #expand").first.click(timeout=6000); pg.wait_for_timeout(1000)
            pg.get_by_role("button", name="Show transcript").first.click(timeout=6000)
        except Exception as ex: print(vid, "button:", str(ex).splitlines()[0]); continue
        txt = ""
        for _ in range(10):
            pg.wait_for_timeout(1500)
            txt = pg.evaluate("""()=>{const p=document.querySelector('ytd-engagement-panel-section-list-renderer[target-id*=transcript]')||document.querySelector('[target-id*=transcript]');
              return p?p.innerText:''}""")
            if txt.count("\n") > 20: break
        (out / f"tx_{vid}.txt").write_text(txt, encoding="utf-8"); print(vid, "transcript lines:", txt.count("\n"))
    b.close()
