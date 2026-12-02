# -*- coding: utf-8 -*-
"""Busca en YouTube (yt-dlp ytsearch, sin bajar) fuentes por tema del guion -> _busqueda_yt.json / _busqueda_yt.txt
(2-dic-2026, wow_bandas_9dic; copiado de wow_ajustes_macros). Lo MIRADO y vetado va a _candidatos.json y _fuentes_meta.json."""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

os.chdir(os.path.dirname(os.path.abspath(__file__)))
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")

Q = {
    "oficial": ["WoW Forever raids trailer Barrow Deeps Hyjal Summit Onyxia", "World of Warcraft Forever announcement trailer",
                "World of Warcraft Forever launch trailer", "WoW Forever BlizzCon what's next", "WoW Forever dungeons endgame trailer",
                "WoW Forever Blackmaw Hold", "World of Warcraft Forever developer interview raids"],
    "barrow": ["Barrow Deeps WoW Forever", "Barrow Deeps raid", "WoW Forever Barrow Deeps entrance", "Watchers faction WoW Forever",
               "WoW Forever Winterspring", "WoW Forever Mount Hyjal zone", "Blackmaw Hold dungeon gameplay", "WoW Forever furbolg"],
    "hyjal": ["Hyjal Summit WoW Forever", "WoW Forever Wild King", "WoW Forever Mount Hyjal flight master", "Nordrassil World Tree WoW",
              "Mount Hyjal Cataclysm zone", "Mount Hyjal Cataclysm no commentary"],
    "wc3": ["Warcraft 3 Brothers in Blood", "Warcraft 3 Reforged Brothers in Blood Illidan", "Warcraft 3 Illidan freed Maiev cinematic",
            "Warcraft 3 Battle of Mount Hyjal Archimonde", "Warcraft 3 Archimonde death cinematic", "Warcraft 3 Reforged Archimonde Nordrassil",
            "Warcraft 3 Reforged Night Elf ending"],
    "onyxia": ["Onyxia's Lair WoW Forever", "WoW Forever Onyxia raid", "Onyxia Classic raid full fight", "Onyxia's Lair classic no commentary",
               "Onyxia deep breath", "Onyxia whelps", "Onyxia classic entrance Dustwallow Marsh", "Onyxia phase 3 fear eruptions"],
    "alianza": ["Onyxia attunement alliance", "Onyxia attunement alliance full chain", "Marshal Windsor escort Stormwind", "Lady Prestor reveal Onyxia Stormwind",
                "Morgan's Vigil Burning Steppes", "Jail Break Blackrock Depths Windsor", "Lakeshire Magistrate Solomon", "Mazthoril Haleh Winterspring",
                "Ragged John Burning Steppes", "Blackrock Depths Argelmach", "Upper Blackrock Spire Drakkisath"],
    "horda": ["Onyxia attunement horde", "Onyxia attunement horde full chain", "Rexxar Desolace classic", "Myranda the Hag Western Plaguelands",
              "Emberstrife Dustwallow Marsh", "Test of Skulls Scryer Mazthoril", "Test of Skulls Somnus", "Test of Skulls Chronalis",
              "Test of Skulls Axtroz Grim Batol", "Rend Blackhand Upper Blackrock Spire", "Lower Blackrock Spire Omokk Voone Wyrmthalak",
              "Thrall Orgrimmar classic", "Kargath Badlands classic"],
    "prep": ["WoW Forever raid consumables", "WoW Forever fire resistance gear", "WoW Forever 40 man raid", "WoW Forever pre raid bis dungeons",
             "WoW Forever Blackrock Depths", "WoW Forever Upper Blackrock Spire", "WoW Forever Molten Core"],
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
    grupos = Q
    trabajos = [(g, q) for g, qs in grupos.items() for q in qs if q not in c.get(g, {})]
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda gq: (gq[0], gq[1], buscar(gq[1])), trabajos))
    for g, q, (qq, out) in res:
        c.setdefault(g, {})[q] = out
    json.dump(c, open("_busqueda_yt.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    txt(c)
    print(len(trabajos), "busquedas -> _busqueda_yt.txt")
