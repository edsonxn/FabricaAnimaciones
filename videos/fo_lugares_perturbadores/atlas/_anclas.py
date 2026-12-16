"""Rehace render/<T>.anclas.json SIN re-renderizar el 3D (window.soloAnclas de atlas.js, 15-dic).
Uso (dentro de turno.py): python -X utf8 videos/fo_lugares_perturbadores/atlas/_anclas.py T9 T10 ...
Compara con el .anclas.json viejo: solo cambian las anclas cuya posición 3D se movió en tomas.py."""
import json, os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "nucleo", "atlas3d"))
import render as R  # noqa: E402
import servidor as S  # noqa: E402
from playwright.sync_api import sync_playwright

s = S.servidor(); puerto = s.server_address[1]
with sync_playwright() as p:
    for T in sys.argv[1:]:
        toma = os.path.join(AQUI, "tomas", T + ".json")
        E = json.load(open(toma, encoding="utf-8"))
        fps = 30; de, hasta = E.get("de", 0), E["a"]; n = int(round((hasta - de) * fps))
        t0 = time.time()
        b, pg = R.abrir(p, R.url_de(toma, puerto), E.get("ancho", 1920), E.get("alto", 1080))
        an = pg.evaluate("([de, n, fps]) => { const r = []; for (let i = 0; i < n; i++) r.push(window.soloAnclas(de + i / fps)); return r; }", [de, n, fps])
        b.close()
        ruta = os.path.join(AQUI, "render", T + ".anclas.json")
        viejo = json.load(open(ruta))["anclas"]
        if len(viejo) != len(an):
            raise SystemExit(f"{T}: {len(an)} cuadros contra {len(viejo)} del render: la toma cambió de duración, re-renderizar")
        json.dump(dict(fps=fps, de=de, anclas=an), open(ruta, "w"))
        print(f"{T}: {n} anclas en {time.time() - t0:.0f} s", flush=True)
s.shutdown()
