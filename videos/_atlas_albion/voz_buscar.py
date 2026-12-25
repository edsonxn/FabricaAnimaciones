# -*- coding: utf-8 -*-
"""Busca narradores en inglés para la prueba de Albion (biblioteca pública de ElevenLabs, cuenta 4). Solo lista."""
import os, sys, requests
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "nucleo"))
import tts_eleven as T
k = dict(T.cuentas()).get(4) or T.clave()
print("saldo", T.saldo(k))
vistos = set()
for q in ("dark storyteller documentary", "serious narrator tense", "deep epic history narrator", "true crime narrator"):
    r = requests.get(T.URL + "/shared-voices", headers={"xi-api-key": k}, timeout=30,
                     params=dict(search=q, language="en", gender="male", page_size=12, sort="usage_character_count_1y")).json()
    for v in r.get("voices", []):
        if v["voice_id"] in vistos: continue
        vistos.add(v["voice_id"])
        print(v["voice_id"], "|", v["name"][:60], "|", v.get("accent"), v.get("age"), v.get("descriptive"), v.get("use_case"), v.get("usage_character_count_1y"), v.get("preview_url", "")[:0])
