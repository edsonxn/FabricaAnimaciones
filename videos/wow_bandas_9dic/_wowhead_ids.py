# -*- coding: utf-8 -*-
"""_wowhead_ids.json de «Las 3 BANDAS de WoW Forever que abren el 9 de DIC» (2-dic-2026; copiado de wow_ajustes_macros/_wowhead_ids.py).
Regla 5 de los CAMBIOS DEL KIT del 25-nov-2026: TOOLTIP REAL de Wowhead junto a cada objeto (efectos.py: tarj() + APOYOS).
slug o_* → <env>/<id> COMPROBADO en nether.wowhead.com/<env>/tooltip (nombre inglés locale=0 y es-MX locale=11) y además la URL
EXACTA que pide `fab.py <v> apoyos` (nether.wowhead.com/<env>/mx/tooltip/item/<id>) tiene que responder con tooltip.
Si Forever no trae el es-MX (sale entre corchetes) se usa Wowhead Classic (ref = classic/<id>). Toma los ids de ICONOS de _pegatinas.py.
Los LOGROS (62035, 62034) van aparte con su lista de jefes: apoyos.py no admite «achievement», así que su tooltip real ya está
pintado como pegatina (pegatinas/logro_profundo.png, logro_salvaje.png) por _pegatinas.py.
    python _wowhead_ids.py"""
import json
import os
import re

import _pegatinas as P

D = os.path.dirname(os.path.abspath(__file__))


def tt(tipo, i, loc, env="forever"):
    return json.loads(P.get(f"https://nether.wowhead.com/{env}/tooltip/{tipo}/{i}?locale={loc}"))


def main():
    out = {}
    for slug, (tipo, i, que, esc, env) in P.ICONOS.items():
        en, mx = tt(tipo, i, 0, env), tt(tipo, i, 11, env)
        nom = mx.get("name") or ""
        d = dict(ref=f"{env}/{i}", tipo=tipo, nombre_tooltip=nom, nombre_en=en.get("name"),
                 tooltip_url=f"https://nether.wowhead.com/{env}/mx/tooltip/{tipo}/{i}", icono=en.get("icon"),
                 equipado=None, fuente_equipado=None, escena=esc)
        if nom.startswith("[") or not nom:
            cl = tt(tipo, i, 11, "classic").get("name")
            env = "classic"
            d.update(ref=f"classic/{i}", tooltip_url=f"https://nether.wowhead.com/classic/mx/tooltip/{tipo}/{i}",
                     nota=f"Forever no trae el nombre es-MX (tooltip «{nom}»); es-MX de Wowhead Classic: «{cl}».")
        mxu = json.loads(P.get(d["tooltip_url"]))
        d["tooltip_ok"] = bool(mxu.get("tooltip"))
        nom_final = mxu.get("name") or nom
        d["nombre_tooltip"] = nom_final
        if nom_final.lower() != que.split(" (")[0].lower():
            d["aviso"] = f"el nombre del tooltip «{nom_final}» no es el del guion «{que}»"
        txt = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", mxu.get("tooltip", "")))
        m = re.search(r"Requiere (Los Vig[ií]as ?: ?\w+|nivel \d+)", txt)
        if m:
            d["requiere"] = m.group(1)
        out[slug] = d
        print(slug, d["ref"], nom_final, "|", "OK" if d["tooltip_ok"] else "SIN TOOLTIP", d.get("aviso", ""))
    for slug, (i, que, esc) in P.LOGROS.items():
        mx = tt("achievement", i, 11)
        en = tt("achievement", i, 0)
        jefes = re.findall(r"<!--cr\d+:\d+:\d+-->- ([^<]+)", mx["tooltip"])
        jefes_en = re.findall(r"<!--cr\d+:\d+:\d+-->- ([^<]+)", en["tooltip"])
        out[slug] = dict(ref=f"forever/achievement/{i}", tipo="achievement", nombre_tooltip=mx.get("name"), nombre_en=en.get("name"),
                         tooltip_url=f"https://nether.wowhead.com/forever/tooltip/achievement/{i}?locale=11", icono=mx.get("icon"),
                         jefes=jefes, jefes_en=jefes_en, pegatina_tooltip=f"pegatinas/{slug}.png", pegatina_icono=f"pegatinas/o_{slug}.png",
                         nota="apoyos.py no admite logros: usar la pegatina del tooltip ya pintada", escena=esc, tooltip_ok=bool(mx.get("tooltip")))
        print(slug, mx.get("name"), len(jefes), "jefes")
    json.dump(out, open(os.path.join(D, "_wowhead_ids.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "ids")


if __name__ == "__main__":
    main()
