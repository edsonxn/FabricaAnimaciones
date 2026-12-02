# -*- coding: utf-8 -*-
"""displayId (campo «model») de cada PNJ que nombra la voz de «Las 3 BANDAS de WoW Forever que abren el 9 de DIC» (2-dic-2026).
Wowhead bloquea curl en las páginas de PNJ (CloudFront): igual que nucleo/wow_png.py, abre Chrome FUERA de la pantalla y pide
www.wowhead.com/<env>/npc=<id> con fetch desde dentro; el modelo sale de WH.Gatherer.addData (…{"<npc>":{"name_enus":..,"model":N}}).
env "forever" = el PNJ tal como está en WoW Forever (webthumb classicplus); env "" = Wowhead retail (webthumb live) solo para
personajes de lore que no existen en Forever (Illidan, Maiev, Alamuerte, Archimonde, Nazgrim, Nozdormu).
Los PNJ con pin en el mapa mundial de Wowhead Forever (nether.wowhead.com/forever/data/world-map) ya traen «model» y no se piden aquí.
    python _modelos.py   → _modelos.json {slug: {npc, env, model, nombre_en}}"""
import json
import os
import re
import sys

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "_modelos.json")
# slug: (env, npc)
PEDIR = {
    "onyxia": ("forever", 10184), "lady_prestor": ("forever", 1749), "nefarian": ("forever", 11583),
    "drakkisath": ("forever", 10363), "argelmach": ("forever", 8983), "forjainquina": ("forever", 9033),
    "rend": ("forever", 10429), "omokk": ("forever", 9196), "voone": ("forever", 9237), "vermiothalak": ("forever", 9568),
    "windsor": ("forever", 9682), "windsor_escolta": ("forever", 12580), "maxwell": ("forever", 9560), "rowe": ("forever", 17804),
    "aruspice": ("forever", 10664), "somnus": ("forever", 12900), "chronalis": ("forever", 8197), "axtroz": ("forever", 12899),
    "dientegore": ("forever", 9077), "myranda": ("forever", 11872), "brasaliza": ("forever", 10321), "malfurion": ("forever", 15362),
    "thera": ("forever", 268606), "nelanna": ("forever", 266861),
    "illidan": ("", 22917), "maiev": ("", 23197), "alamuerte": ("", 46471), "alamuerte_2": ("", 56173), "archimonde": ("", 17968),
    "nazgrim": ("", 71515), "nozdormu": ("", 55624), "nozdormu_2": ("", 15185),
}


def main(solo=None):
    from playwright.sync_api import sync_playwright
    out = json.load(open(OUT, encoding="utf-8")) if os.path.isfile(OUT) else {}
    falta = {k: v for k, v in PEDIR.items() if (not solo or k in solo) and k not in out}
    trae = "async (u) => { const r = await fetch(u); return [r.status, await r.text()]; }"
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="chrome", headless=False, args=["--window-position=-2600,0"])
        pg = nav.new_page()
        pg.goto("https://www.wowhead.com/forever/npc=10184", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(5000)
        for slug, (env, npc) in falta.items():
            url = "https://www.wowhead.com/%snpc=%d" % (env + "/" if env else "", npc)
            st, html = pg.evaluate(trae, url)
            m = re.search(r'"%d":[{]"name_enus":"([^"]*)"[^{}]*?"model":([0-9]+)' % npc, html)
            if not m:
                m2 = re.search(r'"displayId":(\d+)', html) or re.search(r'data-mv-display-id="(\d+)"', html)
                print("  ?", slug, npc, st, "sin model en addData", m2.group(1) if m2 else "")
                continue
            out[slug] = dict(npc=npc, env=env or "retail", model=int(m.group(2)), nombre_en=m.group(1))
            print("  ✓", slug, npc, m.group(1), m.group(2))
            json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        nav.close()


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
