# -*- coding: utf-8 -*-
"""Clona Remy Eleven en la cuenta 4 de ElevenLabs con LAS MISMAS muestras del clon de la cuenta 3 (el usuario, 2-dic-2026:
«clónalo en la cuenta 4»; la 3 quedó con ~836 créditos y la 2 tiene el pago fallido). Baja las muestras del clon original
(GET /voices/{id} → samples) y crea el clon nuevo (POST /voices/add). Nunca imprime claves. Uso: python <este archivo>"""
import json
import os
import sys

import requests

sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
import tts_eleven as E

ORIGEN = "sm2N86ydG2QhV8LIVa9b"   # Remy Eleven en la cuenta 3
AQUI = os.path.dirname(os.path.abspath(__file__))
MUESTRAS = os.path.join(AQUI, "muestras_clon")
os.makedirs(MUESTRAS, exist_ok=True)
claves = dict(E.cuentas())
k3, k4 = claves[3], claves[4]

v = requests.get(f"{E.URL}/voices/{ORIGEN}", headers={"xi-api-key": k3}, timeout=60).json()
print("origen:", v.get("name"), "·", len(v.get("samples") or []), "muestras")
rutas = []
for s in v.get("samples") or []:
    r = requests.get(f"{E.URL}/voices/{ORIGEN}/samples/{s['sample_id']}/audio", headers={"xi-api-key": k3}, timeout=120)
    r.raise_for_status()
    ext = os.path.splitext(s.get("file_name") or "x.mp3")[1] or ".mp3"
    p = os.path.join(MUESTRAS, f"{s['sample_id']}{ext}")
    open(p, "wb").write(r.content)
    rutas.append(p)
    print("  muestra", s.get("file_name"), len(r.content) // 1024, "KB")
if not rutas:
    raise SystemExit("el clon de la cuenta 3 no devolvió muestras")

files = [("files", (os.path.basename(p), open(p, "rb"), "audio/mpeg")) for p in rutas]
data = dict(name=v.get("name") or "Remy Eleven", remove_background_noise="false",
            description="Remy Eleven: clon de la voz Applio de Crónicas de Warcraft (copia de la cuenta 3, 2-dic-2026)")
r = requests.post(f"{E.URL}/voices/add", headers={"xi-api-key": k4}, data=data, files=files, timeout=300)
print(r.status_code, r.text[:300])
if r.status_code == 200:
    nuevo = r.json()["voice_id"]
    json.dump(dict(cuenta=4, voice_id=nuevo, origen=ORIGEN), open(os.path.join(AQUI, "clon_cuenta4.json"), "w"), indent=1)
    print("NUEVO voice_id cuenta 4:", nuevo)
