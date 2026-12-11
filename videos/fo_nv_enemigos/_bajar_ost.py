# -*- coding: utf-8 -*-
"""BANDA SONORA OFICIAL de Fallout: New Vegas para fo_nv_enemigos (10-dic-2026; copia de fo_mojave_despues).
Canal oficial «Inon Zur» (YouTube Music): cada pista se baja SOLO si el `album` de sus metadatos es de New Vegas (o de sus DLC);
además, si hay, la música de la serie de Prime Video (Ramin Djawadi) con su álbum comprobado. Todo instrumental (sin canciones
de radio con letra).          python _bajar_ost.py   → audio/ost/*.wav + audio/ost/_ids.json
"""
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
OST = os.path.join(AQUI, "audio", "ost")
# candidatos (búsqueda «Inon Zur Fallout New Vegas soundtrack», 3-dic): se confirma el álbum antes de bajar
CAND = {
    "fnv_main_title": "QTw6EONlwZU", "fnv_gangs_of_new_vegas": "hC6kLSDmNSs", "fnv_rubble_of_the_forgotten": "FcyWMA1C7aM",
    "fnv_dam_nation": "HNXu0fr7xF8", "fnv_out_of_business": "H8ZNBMQ947s", "fnv_knock_on_my_cazador": "JFBfEXGEjgk",
    "fnv_not_my_vault": "K6u0KCY3n6Y", "fnv_mountaintop_movement": "rX4WA0lIivM", "fnv_industrial_de_evolution": "wH66lSczM0A",
    "fnv_primm_and_proper": "lKnxBT_Uu7k", "fnv_vipers_sting": "6gp9n_FRWJ0", "fnv_price_of_honor": "k1sRtbsL2Ns",
    "fnv_blood_and_the_bull": "RCVh-xIZR2Q", "fnv_no_rest_for_these_bones": "I_9LlC7mwy4",
    "fnv_monsters_of_the_mojave": "e4tp6MJeYWg", "fnv_hail_caesar": "BFMAwHZkC44",
}
BUSCAR = ["Inon Zur Lonesome Road", "Inon Zur Honest Hearts", "Inon Zur Old World Blues", "Inon Zur Dead Money",
          "Inon Zur Fallout New Vegas Topic", "Ramin Djawadi Fallout Prime Video soundtrack Topic",
          "Ramin Djawadi Fallout Season 2 soundtrack Topic"]


def meta(vid):
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "--skip-download", "--print",
                        "%(album)s\t%(title)s\t%(channel)s\t%(duration)s\t%(artist)s", "https://youtu.be/" + vid],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    p = (r.stdout.strip().splitlines() or [""])[-1].split("\t")
    return dict(album=p[0] if p and p[0] != "NA" else None, titulo=p[1] if len(p) > 1 else "", canal=p[2] if len(p) > 2 else "",
                duracion=p[3] if len(p) > 3 else "", artista=p[4] if len(p) > 4 else "")


def es_valido(m):
    a = (m["album"] or "").lower()
    return ("new vegas" in a or "lonesome road" in a or "honest hearts" in a or "old world blues" in a or "dead money" in a
            or ("fallout" in a and "djawadi" in (m["artista"] or "").lower()))


for q in BUSCAR:
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "--print", "%(id)s\t%(title)s\t%(channel)s",
                        "ytsearch12:" + q], capture_output=True, text=True, encoding="utf-8", errors="replace")
    for l in r.stdout.splitlines():
        p = l.split("\t")
        if len(p) == 3 and p[2] in ("Inon Zur", "Ramin Djawadi") and p[1] not in [v for v in CAND.values()]:
            slug = ("serie_" if p[2] == "Ramin Djawadi" else "fnv_") + "".join(c if c.isalnum() else "_" for c in p[1].lower()).strip("_")[:34]
            CAND.setdefault(slug, p[0])

os.makedirs(OST, exist_ok=True)
ids, fallos = {}, []
for s, vid in CAND.items():
    m = meta(vid)
    if not es_valido(m):
        print("·· fuera (álbum)", s, m["album"], m["titulo"])
        continue
    dst = os.path.join(OST, s + ".wav")
    if not os.path.exists(dst):
        subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-x", "--audio-format", "wav",
                        "-o", os.path.join(OST, s + ".%(ext)s"), "https://youtu.be/" + vid])
    ok = os.path.exists(dst)
    print("ok" if ok else "x ", s, "|", m["album"], "|", m["titulo"], m["duracion"])
    if ok:
        ids[s] = dict(id=vid, **m)
    else:
        fallos.append(s)
json.dump(ids, open(os.path.join(OST, "_ids.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{len(ids)} pistas" + (f" · FALTAN: {fallos}" if fallos else ""))
