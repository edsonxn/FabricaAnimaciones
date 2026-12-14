# -*- coding: utf-8 -*-
"""5 voces masculinas en inglés con el MISMO gancho (el del creeper de _atlas_minecraft, traducido) — 14-dic-2026.
   python videos/_muestras_voz_mc_en/_generar.py  → opcion_N_<nombre>.mp3"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import tts_eleven as T
T.config = None
GUION = ("[curious] In August 2009, Notch was trying to code a pig... [short pause] and he got it wrong. "
         "He mixed up the height and the width, and the pig ended up standing tall. [short pause] It looked so unsettling "
         "that he decided to keep it... as a monster. [serious] That's how the creeper was born. It barely makes a sound "
         "as it sneaks up on you. [short pause] Once you hear that hiss, you've got a second and a half... before it swells "
         "up and explodes. [short pause] Today I'm telling you the secrets hidden inside Minecraft's mobs... "
         "[amused] and this is only the first one.")
VOCES = [("1_alex", "yl2ZDV1MzN4HbQJbMihG"), ("2_brian", "UGTtbzgh3HObxRjWaSpr"), ("3_michael", "uju3wxzG5OhpWcoi3SMy"),
         ("4_james", "EkK5I93UQWFDigLMpZcX"), ("5_russell", "NYC9WEgkq1u4jiqBseQ9")]
for nom, vid in VOCES:
    dst = os.path.join(AQUI, f"opcion_{nom}.mp3")
    if os.path.exists(dst):
        continue
    r = T.post(f"text-to-speech/{vid}?output_format=mp3_44100_128",
               json=dict(text=GUION, model_id="eleven_v4_turbo", language_code="en",
                         voice_settings=dict(stability=0.5, similarity_boost=0.8, style=0.3)), timeout=180)
    if r.status_code != 200:
        print(nom, r.status_code, r.text[:200]); continue
    open(dst, "wb").write(r.content); print(nom, "ok", len(r.content))
