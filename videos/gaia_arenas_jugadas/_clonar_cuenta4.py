# -*- coding: utf-8 -*-
"""Copia el clon de la voz de Gaia (cuenta 2, BwV6RplmLHPGm7QVf6II) a la cuenta 4 de ElevenLabs con LAS MISMAS muestras
originales (el usuario, 20-dic-2026: la cuenta 2 quedó en 0 créditos). Patrón de canales/voces_prueba/warcraft_eleven/
_clonar_cuenta4.py. Nunca imprime claves. Uso: python <este archivo>"""
import json
import os
import sys

import requests

sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
import tts_eleven as E

ORIGEN = "BwV6RplmLHPGm7QVf6II"
AQUI = os.path.dirname(os.path.abspath(__file__))
MUESTRAS = os.path.join(AQUI, "voz", "muestras_clon")
os.makedirs(MUESTRAS, exist_ok=True)
claves = dict(E.cuentas())
k2, k4 = claves[2], claves[4]

v = requests.get(f"{E.URL}/voices/{ORIGEN}", headers={"xi-api-key": k2}, timeout=60).json()
print("origen:", v.get("name"), "·", len(v.get("samples") or []), "muestras")
rutas = []
for s in v.get("samples") or []:
    r = requests.get(f"{E.URL}/voices/{ORIGEN}/samples/{s['sample_id']}/audio", headers={"xi-api-key": k2}, timeout=120)
    r.raise_for_status()
    ext = os.path.splitext(s.get("file_name") or "x.mp3")[1] or ".mp3"
    p = os.path.join(MUESTRAS, f"{s['sample_id']}{ext}")
    open(p, "wb").write(r.content)
    rutas.append(p)
    print("  muestra", s.get("file_name"), len(r.content) // 1024, "KB")
if not rutas:
    raise SystemExit("el clon de la cuenta 2 no devolvió muestras")

files = [("files", (os.path.basename(p), open(p, "rb"), "audio/mpeg")) for p in rutas]
data = dict(name=v.get("name") or "Gaia Eterna", remove_background_noise="false",
            description="Voz de Gaia (narradora de Gaia Eterna): copia del clon de la cuenta 2, 20-dic-2026")
r = requests.post(f"{E.URL}/voices/add", headers={"xi-api-key": k4}, data=data, files=files, timeout=300)
print(r.status_code, r.text[:300])
if r.status_code == 200:
    nuevo = r.json()["voice_id"]
    json.dump(dict(cuenta=4, voice_id=nuevo, origen=ORIGEN), open(os.path.join(AQUI, "voz", "clon_cuenta4.json"), "w"), indent=1)
    print("NUEVO voice_id cuenta 4:", nuevo)
