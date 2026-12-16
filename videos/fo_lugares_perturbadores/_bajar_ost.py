# -*- coding: utf-8 -*-
"""BANDA SONORA OFICIAL (Inon Zur) para fo_lugares_perturbadores (15-dic-2026): New Vegas copiada de fo_nv_enemigos; Fallout 3 y 4
con los ids ya comprobados por álbum en fo_yermo_capital y fo_commonwealth_despues (audio/ost/_ids.json de cada uno).
    python _bajar_ost.py   → audio/ost/*.wav + audio/ost/_ids.json
"""
import json
import os
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
OST = os.path.join(AQUI, "audio", "ost")
V = os.path.dirname(AQUI)
os.makedirs(OST, exist_ok=True)
ids = {}
nv = json.load(open(os.path.join(V, "fo_nv_enemigos", "audio", "ost", "_ids.json"), encoding="utf-8"))
for k in ("fnv_main_title", "fnv_rubble_of_the_forgotten", "fnv_dam_nation", "fnv_hail_caesar", "fnv_no_rest_for_these_bones",
          "fnv_industrial_de_evolution", "fnv_the_doctor_is_in", "fnv_the_courier_walks_softly", "fnv_vipers_sting", "fnv_not_my_vault"):
    shutil.copy(os.path.join(V, "fo_nv_enemigos", "audio", "ost", k + ".wav"), OST)
    ids[k] = nv.get(k)
QUIERO = {"fo_yermo_capital": ["fo3_forgotten", "fo3_unwelcome_guest", "fo3_the_ferals", "fo3_what_remains", "fo3_wandering_the_wastes"],
          "fo_commonwealth_despues": ["fo4_lonely_walls", "fo4_covert_action", "fo4_of_green_and_grey", "fo4_portal_to_the_past",
                                      "fo4_still_standing", "fo4_the_gulch", "fo4_explore_and_discover"]}
for d, ks in QUIERO.items():
    j = json.load(open(os.path.join(V, d, "audio", "ost", "_ids.json"), encoding="utf-8"))
    for k in ks:
        ids[k] = j[k]
        dst = os.path.join(OST, k + ".wav")
        if os.path.exists(dst):
            continue
        r = subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-x", "--audio-format", "wav",
                            "-o", os.path.join(OST, k + ".%(ext)s"), "https://music.youtube.com/watch?v=" + j[k]["id"]])
        print(k, "ok" if os.path.exists(dst) else f"FALLÓ rc={r.returncode}", flush=True)
json.dump(ids, open(os.path.join(OST, "_ids.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
