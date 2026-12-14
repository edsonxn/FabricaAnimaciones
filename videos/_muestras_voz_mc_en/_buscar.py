# -*- coding: utf-8 -*-
"""Voces masculinas en INGLÉS de la biblioteca pública de ElevenLabs para el canal nuevo de Minecraft (14-dic-2026)."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import requests
import tts_eleven as T
k = T.cuentas()[0][1]
out, ids = [], set()
for q in ("", "youtube", "gaming", "storyteller", "narrator", "energetic"):
    for edad in ("young", "middle_aged"):
        r = requests.get(f"{T.URL}/shared-voices", headers={"xi-api-key": k}, params=dict(
            language="en", gender="male", age=edad, page_size=40, sort="usage_character_count_1y", search=q or None), timeout=30)
        for v in r.json().get("voices", []):
            if v["voice_id"] in ids:
                continue
            ids.add(v["voice_id"])
            out.append(dict(voice_id=v["voice_id"], nombre=v["name"], acento=v.get("accent"), edad=edad, uso=v.get("use_case"),
                            descripcion=v.get("descriptive"), desc=(v.get("description") or "")[:120], usos=v.get("usage_character_count_1y"),
                            muestra=v.get("preview_url")))
out.sort(key=lambda o: -(o["usos"] or 0))
json.dump(out, open(os.path.join(AQUI, "_voces.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for o in out[:70]:
    print(o["voice_id"], "|", o["nombre"][:40], "|", o["acento"], "|", o["edad"], "|", o["uso"], "|", o["descripcion"], "|", o["usos"])
