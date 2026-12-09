# -*- coding: utf-8 -*-
"""Baja a audio/ost/ la OST OFICIAL (canales «- Topic») para «15 tesoros ESCONDIDOS de Skyrim que NUNCA encontraste» (8-dic-2026): pistas de
Skyrim (Jeremy Soule) que NO usaron los 2 videos anteriores del canal (tes_haces_mal, tes_ia_tiempo_real) ni tes_pierdes_siempre.
Busca por nombre (ytsearch5) y se queda con el primer resultado de un canal «- Topic».   python _bajar_ost.py
"""
import json
import os
import subprocess

PISTAS = {   # 8-dic tes_tesoros_escondidos: tono exploración/misterio; NINGUNA de los 2 videos anteriores (tes_haces_mal, tes_ia_tiempo_real)
    # ni de tes_pierdes_siempre; ~19 min ≈ 21 secciones. Solstheim (p5, p3) con pistas de Dragonborn.
    'ancient_stones': 'Jeremy Soule Ancient Stones Skyrim',
    'silent_footsteps': 'Jeremy Soule Silent Footsteps Skyrim',
    'far_horizons': 'Jeremy Soule Far Horizons Skyrim',
    'from_past_to_present': 'Jeremy Soule From Past to Present Skyrim',
    'the_jerall_mountains': 'Jeremy Soule The Jerall Mountains Skyrim',
    'into_darkness': 'Jeremy Soule Into Darkness Skyrim',
    'out_of_the_cold': 'Jeremy Soule Out of the Cold Skyrim',
    'kynes_peace': "Jeremy Soule Kyne's Peace Skyrim",
    'under_an_ancient_sun': 'Jeremy Soule Under an Ancient Sun Skyrim',
    'silence_unbroken': 'Jeremy Soule Silence Unbroken Skyrim',
    'journeys_end': "Jeremy Soule Journey's End Skyrim",
    'the_frozen_hearth': 'Jeremy Soule The Frozen Hearth Skyrim',
    'dawn': 'Jeremy Soule Dawn Skyrim',
    'solitude': 'Jeremy Soule Solitude Skyrim',
    'wind_guide_you': 'Jeremy Soule Wind Guide You Skyrim',
    'sky_above_voice_within': 'Jeremy Soule Sky Above Voice Within Skyrim',
    'shed_your_travails': 'Jeremy Soule Shed Your Travails Skyrim Dragonborn',
    'over_the_next_hill': 'Jeremy Soule Over the Next Hill Skyrim Dragonborn',
    'imperial_throne': 'Jeremy Soule Imperial Throne Skyrim',
    'around_the_fire': 'Jeremy Soule Around the Fire Skyrim',
    'dragonsreach': 'Jeremy Soule Dragonsreach Skyrim',
}
OUT = os.path.join("audio", "ost")
os.makedirs(OUT, exist_ok=True)
ids = {}
for slug, q in PISTAS.items():
    dest = os.path.join(OUT, slug + ".wav")
    r = subprocess.run(["python", "-m", "yt_dlp", "--flat-playlist", "-J", f"ytsearch6:{q}"], capture_output=True, text=True,
                       encoding="utf-8")
    try:
        ents = json.loads(r.stdout).get("entries", [])
    except ValueError:
        ents = []
    ent = next((e for e in ents if "topic" in (e.get("channel") or e.get("uploader") or "").lower()), None)
    if not ent:
        print("x (sin Topic)", slug)
        continue
    ids[slug] = dict(id=ent["id"], titulo=ent.get("title"), canal=ent.get("channel"))
    if not os.path.exists(dest):
        subprocess.run(["python", "-m", "yt_dlp", "-q", "-x", "--audio-format", "wav", "-o", os.path.join(OUT, slug + ".%(ext)s"),
                        "https://youtu.be/" + ent["id"]], capture_output=True)
    print("ok" if os.path.exists(dest) else "x", slug, ent["id"], ent.get("title"), "|", ent.get("channel"))
json.dump(ids, open(os.path.join(OUT, "_ids.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
