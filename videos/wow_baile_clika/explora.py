import sys, json; import render_baile as M
from playwright.sync_api import sync_playwright
V = json.loads(sys.argv[1])
with sync_playwright() as p:
    b, pg, s = M.pagina(p)
    M.hoja([(str(v)[:46], M.jpg(pg.evaluate("v=>camara(...v)", v))) for v in V], "previews/explora.jpg", 6, 300)
    for x, z in json.loads(sys.argv[2]) if len(sys.argv) > 2 else []: print(x, z, pg.evaluate("([x,z])=>piso(x,z)", [x, z]))
