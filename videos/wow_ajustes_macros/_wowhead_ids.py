# -*- coding: utf-8 -*-
"""_wowhead_ids.json de «30 AJUSTES y MACROS que DEBES poner en WoW Forever» (copiado de wow_oro_30_50/_wowhead_ids.py, 30-nov-2026).
Regla 5 de los CAMBIOS DEL KIT del 25-nov-2026: TOOLTIP REAL de Wowhead junto a cada hechizo/objeto de las macros.
slug o_* → forever/<id> COMPROBADO en nether.wowhead.com/forever/tooltip (nombre inglés locale=0 y es-MX locale=11) y además la URL
EXACTA que pide `fab.py <v> apoyos` (nether.wowhead.com/forever/mx/tooltip/<tipo>/<id>) tiene que responder con tooltip.
Si Forever no trae el es-MX (sale entre corchetes) se anota el de Wowhead Classic y ref = classic/mx. Toma los ids de ICONOS de _pegatinas.py.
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
    for slug, (tipo, i, que, esc) in P.ICONOS.items():
        en, mx = tt(tipo, i, 0), tt(tipo, i, 11)
        nom = mx.get("name") or ""
        env = "forever"
        d = dict(ref=f"forever/{i}", tipo=tipo, nombre_tooltip=nom, nombre_en=en.get("name"),
                 tooltip_url=f"https://nether.wowhead.com/forever/mx/tooltip/{tipo}/{i}", icono=en.get("icon"),
                 equipado=None, fuente_equipado=None, escena=esc)
        if nom.startswith("[") or not nom:
            cl = tt(tipo, i, 11, "classic").get("name")
            env = "classic"
            d.update(ref=f"classic/{i}", tooltip_url=f"https://nether.wowhead.com/classic/mx/tooltip/{tipo}/{i}",
                     nota=f"Forever no trae el nombre es-MX (tooltip «{nom}»); es-MX de Wowhead Classic: «{cl}».")
        # la URL que usará apoyos.py
        mxu = json.loads(P.get(d["tooltip_url"]))
        d["tooltip_ok"] = bool(mxu.get("tooltip")) and mxu.get("name") == (nom if env == "forever" else mxu.get("name"))
        if (nom or "").lower() != que.split(" (")[0].lower():
            d["aviso"] = f"el nombre del tooltip «{nom}» no es el del guion «{que}»"
        txt = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", mx.get("tooltip", "")))
        m = re.search(r"Precio de venta: ([\d ]+)", txt)
        if m:
            d["precio_venta_tooltip"] = m.group(1).strip()
        out[slug] = d
        print(slug, d["ref"], nom, "|", "OK" if d["tooltip_ok"] else "SIN TOOLTIP", d.get("aviso", ""))
    json.dump(out, open(os.path.join(D, "_wowhead_ids.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "ids")


if __name__ == "__main__":
    main()
