"""Vistazo barato (procesador, 480x270, sin efectos) de cuadros sueltos: python exp/mira.py toma/x.json salida.jpg t… — solo para ver si una pieza quedó en su lugar; lo bueno va por turno.py"""
import json, sys, os, io, base64; sys.path.insert(0, "../../nucleo/atlas3d"); import servidor as S, render as R; from playwright.sync_api import sync_playwright; from PIL import Image
d = json.load(open(sys.argv[1], encoding="utf8")); d.update(ancho=(W := int(os.environ.get("W", 480))), alto=W * 9 // 16); d["capas"] = [c for c in d["capas"] if c["tipo"] not in ("pro", "fx_aire", "fx_haces")]; f = f"toma/_mira{os.getpid()}.json"; json.dump(d, open(f, "w", encoding="utf8")); s = S.servidor(); L = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--disable-gpu"]); pg = b.new_page(viewport=dict(width=W, height=W * 9 // 16)); pg.goto(R.url_de(f, s.server_address[1])); pg.wait_for_function("window.LISTO === true || window.ERROR", timeout=60000); e = pg.evaluate("window.ERROR || null"); e and print("ERROR", e[:900])
    if not e:
        for t in map(float, sys.argv[3:]): u = pg.evaluate(f"window.cuadro({t}, 'image/jpeg', .9)"); u = u if isinstance(u, str) else u.get("img", u.get("url")); L.append(Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))))
    b.close()
os.remove(f)
if L: H = W * 9 // 16; n = min(3, len(L)); c = Image.new("RGB", (W * n, H * -(-len(L) // n))); [c.paste(i.resize((W, H)), (W * (k % n), H * (k // n))) for k, i in enumerate(L)]; c.save(sys.argv[2], quality=90)
