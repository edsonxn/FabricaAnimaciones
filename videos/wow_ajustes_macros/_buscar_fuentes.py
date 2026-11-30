# -*- coding: utf-8 -*-
"""Busca en YouTube (yt-dlp ytsearch, sin bajar) fuentes de gameplay por puesto -> _busqueda_yt.json / _busqueda_yt.txt
(30-nov-2026, wow_ajustes_macros; copiado de wow_oro_30_50). Lo MIRADO y vetado va a _candidatos.json (por escena) y
_fuentes_meta.json. `--extra` corre Q_EXTRA y lo suma; `--txt` rehace el .txt desde el json."""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

os.chdir(os.path.dirname(os.path.abspath(__file__)))
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")

Q = {
    "intro": ["WoW Forever not enough mana", "WoW Forever dungeon gameplay no commentary", "WoW Forever polymorph break dungeon",
              "WoW Forever healer out of mana dungeon"],
    "reglas": ["WoW Forever macro guide", "WoW Forever macros español", "WoW Forever como hacer macros", "WoW Forever settings search bar",
               "WoW Forever interfaz configuracion"],
    "p30": ["WoW Forever error speech sound", "WoW Forever sonidos de error", "WoW Forever audio settings"],
    "p29": ["WoW Forever wand macro", "WoW Forever auto shot macro", "WoW Forever varita macro"],
    "p28": ["WoW Forever status text numbers", "WoW Forever cooldown numbers setting"],
    "p27": ["WoW Forever potion macro", "WoW Forever macro pociones"],
    "p26": ["WoW Forever alt equipment slot", "WoW Forever hidden UI features"],
    "p25": ["WoW Forever ping system", "WoW Forever ping wheel"],
    "p24": ["WoW Forever keybinds guide", "WoW Forever action bars setup", "WoW Forever bindeos", "WoW Forever teclas configuracion"],
    "p23": ["WoW Forever bandage macro", "WoW Forever warrior macros", "WoW Forever rogue macros", "WoW Forever macros guerrero"],
    "p22": ["WoW Forever camera settings", "WoW Forever camera follow style never adjust"],
    "p21": ["WoW Forever hunter pet macro", "WoW Forever hunter macros", "WoW Forever cazador macros", "WoW Forever macros cazador español"],
    "p20": ["WoW Forever nameplates settings", "WoW Forever threat nameplates", "WoW Forever placas de nombre"],
    "p19": ["WoW Forever castsequence macro", "WoW Forever frost mage macros", "WoW Forever mago macros", "WoW Forever frost nova frostbolt"],
    "p18": ["WoW Forever raid frames settings", "WoW Forever party frames power bars", "WoW Forever edit mode guide"],
    "p17": ["WoW Forever targeting macro", "WoW Forever target nearest enemy macro"],
    "p16": ["WoW Forever target of target", "WoW Forever combat settings"],
    "p15": ["WoW Forever warrior stance macro", "WoW Forever warrior overpower macro", "WoW Forever warrior guide macros"],
    "p14": ["WoW Forever damage meter", "WoW Forever swing timer", "WoW Forever built in damage meter", "WoW Forever medidor de daño"],
    "p13": ["WoW Forever stopcasting macro", "WoW Forever warlock fear macro", "WoW Forever warlock macros", "WoW Forever brujo macros"],
    "p12": ["WoW Forever cooldown manager", "WoW Forever gestor de reutilizaciones", "WoW Forever warlock dots leveling"],
    "p11": ["WoW Forever priest mind flay", "WoW Forever priest macros", "WoW Forever sacerdote macros", "WoW Forever shadow priest leveling"],
    "p10": ["WoW Forever classic models vs new models", "WoW Forever character models setting", "WoW Forever field of view"],
    "p09": ["WoW Forever flare macro", "WoW Forever hunter flare", "WoW Forever cursor macro"],
    "p08": ["WoW Forever max camera distance", "WoW Forever camera zoom console command", "WoW Forever cameraDistanceMaxZoomFactor"],
    "p07": ["WoW Forever target macro rare", "WoW Forever rare finder macro", "WoW Forever quest mob crowded"],
    "p06": ["WoW Forever interact key", "WoW Forever tecla de interaccion", "WoW Forever auto loot"],
    "p05": ["WoW Forever mouseover macro", "WoW Forever priest healing macro", "WoW Forever druid macro", "WoW Forever healer macro"],
    "p04": ["WoW Forever looking for group tool", "WoW Forever group finder", "WoW Forever chat layers", "WoW Forever buscar grupo",
            "WoW Forever language setting layer"],
    "p03": ["WoW Forever assist macro", "WoW Forever focus assist tank"],
    "p02": ["WoW Forever mouseover casting setting", "WoW Forever focus cast key", "WoW Forever self cast settings"],
    "p01": ["WoW Forever focus target", "WoW Forever focus macro polymorph", "WoW Forever foco macro", "WoW Forever mage polymorph focus"],
    "neutro": ["WoW Forever gameplay no commentary", "WoW Forever dungeon no commentary", "WoW Forever Scarlet Monastery",
               "WoW Forever Onyxia raid"],
}

Q_EXTRA = {
    "p23": ["WoW Forever first aid bandage", "WoW Forever silk bandage", "WoW Forever rogue leveling no commentary"],
    "p27": ["WoW Forever healing potion", "WoW Forever drinking potion fight", "WoW Forever close fight potion"],
    "p09": ["WoW Forever hunter flare rogue", "WoW Forever hunter pvp flare", "WoW Forever hunter gameplay no commentary"],
    "p01": ["WoW Forever polymorph dungeon", "WoW Forever mage sheep crowd control", "WoW Forever mage dungeon gameplay"],
    "p11": ["WoW Forever shadow priest gameplay", "WoW Forever mind flay leveling", "WoW Forever priest dungeon dps"],
    "p13": ["WoW Forever warlock fear", "WoW Forever warlock gameplay no commentary", "WoW Forever warlock shadow bolt leveling"],
    "p15": ["WoW Forever warrior overpower", "WoW Forever warrior gameplay leveling", "WoW Forever warrior stance dance"],
    "p19": ["WoW Forever frost nova", "WoW Forever frost mage leveling gameplay", "WoW Forever mage frostbolt"],
    "p03": ["WoW Forever tank dungeon pov", "WoW Forever warrior tank dungeon", "WoW Forever dungeon dps pov"],
    "p04": ["WoW Forever LFG tool", "WoW Forever looking for group whisper", "WoW Forever chat trade channel"],
    "p26": ["WoW Forever equipment flyout", "WoW Forever character panel gear", "WoW Forever bags full quest items"],
    "reglas": ["WoW Forever create macro", "WoW Forever macro window", "WoW Forever how to make a macro"],
    "intro": ["WoW Forever out of mana", "WoW Forever wipe dungeon", "WoW Forever healer mana dungeon pull"],
    "p02": ["WoW Forever mouseover settings", "WoW Forever warlock curse multiple targets"],
    "p10": ["WoW Forever classic models toggle", "WoW Forever old models new models setting"],
}


def buscar(q, n=10):
    qq = q if ("wow" in q.lower().split() or "world of warcraft" in q.lower()) else q + " World of Warcraft"
    r = subprocess.run(["yt-dlp", f"ytsearch{n}:{qq}", "--flat-playlist", "--dump-json", "--no-warnings"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV, timeout=120)
    out = []
    for ln in r.stdout.splitlines():
        try:
            j = json.loads(ln)
        except ValueError:
            continue
        out.append([j.get("id"), j.get("duration") or 0, j.get("channel") or j.get("uploader") or "", j.get("title") or ""])
    return qq, out


def txt(c):
    lineas = []
    for g, qs in c.items():
        if g.startswith("_"):
            continue
        lineas.append(f"== {g}")
        for q, lst in qs.items():
            lineas.append(f" # {q}")
            for i, d, ch, t in lst:
                lineas.append(f"   {i} {int(float(d or 0))} {ch[:22]} | {t[:90]}")
    open("_busqueda_yt.txt", "w", encoding="utf-8").write("\n".join(lineas) + "\n")


if __name__ == "__main__":
    c = json.load(open("_busqueda_yt.json", encoding="utf-8")) if os.path.exists("_busqueda_yt.json") else {}
    if "--txt" in sys.argv:
        txt(c)
        raise SystemExit("ok")
    grupos = Q_EXTRA if "--extra" in sys.argv else Q
    trabajos = [(g, q) for g, qs in grupos.items() for q in qs if q not in c.get(g, {})]
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(lambda gq: (gq[0], gq[1], buscar(gq[1])), trabajos))
    for g, q, (qq, out) in res:
        c.setdefault(g, {})[q] = out
    json.dump(c, open("_busqueda_yt.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    txt(c)
    print(len(trabajos), "busquedas -> _busqueda_yt.txt")
