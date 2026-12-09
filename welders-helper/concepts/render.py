"""Build concept.html (logo code copied from the game) and render each look to look_<name>.png.
Usage: python render.py <game index.html> [look ...]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
here = pathlib.Path(__file__).parent
game = pathlib.Path(sys.argv[1]).read_bytes().decode("utf-8").split("\n")
start = next(i for i, l in enumerate(game) if l.startswith("const LOGO="))
end = next(i for i, l in enumerate(game) if i > start and "txt('TOP GUNN'" in l)
src = (here / "concept_src.html").read_text(encoding="utf-8")
assert src.count("/*LOGO*/") == 1
(here / "concept.html").write_text(src.replace("/*LOGO*/", "\n".join(game[start:end + 1])), encoding="utf-8")
looks = sys.argv[2:] or ["night", "day", "eyes", "cartoon"]
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for lk in looks:
        pg = b.new_page(viewport={"width": 1600, "height": 900})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.goto((here / "concept.html").as_uri() + "?look=" + lk)
        try: pg.wait_for_function("window.done===true", timeout=90000)
        except Exception as ex: errs.append("never finished: " + str(ex).splitlines()[0])
        pg.wait_for_timeout(500); pg.screenshot(path=str(here / f"look_{lk}.png"))
        print(lk, "->", f"look_{lk}.png", "| errors:", errs or "none"); pg.close()
    b.close()
