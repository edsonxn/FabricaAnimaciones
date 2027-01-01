"""Dónde queda un hueso, en yardas del mundo (x, altura, z): python exp/mide.py toma/f_p.json g,a Head,HandR t…"""
import json, sys, os; sys.path.insert(0, "../../nucleo/atlas3d"); import servidor as S, render as R; from playwright.sync_api import sync_playwright
d = json.load(open(sys.argv[1], encoding="utf8")); d.update(ancho=160, alto=90); d["capas"] = [c for c in d["capas"] if c["tipo"] not in ("pro", "fx_aire", "fx_haces")]; f = "toma/_que.json"; json.dump(d, open(f, "w", encoding="utf8")); s = S.servidor()
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--disable-gpu"]); pg = b.new_page(viewport=dict(width=160, height=90)); pg.on("console", lambda m: m.type == "error" and "404" not in m.text and print(m.text[:400])); pg.on("pageerror", lambda e: print("PE", e.stack[:600])); pg.goto(R.url_de(f, s.server_address[1])); pg.wait_for_function("window.LISTO === true || window.ERROR", timeout=60000)
    [print(q, t, n, [round(v, 2) for v in p]) for q in sys.argv[2].split(",") for t in map(float, sys.argv[4:]) for n, p in zip(sys.argv[3].split(","), pg.evaluate("([q, t, L]) => window.COMICOS[q].medir(t, L)", [q, t, sys.argv[3].split(",")]))]; b.close()
os.remove(f)
