# -*- coding: utf-8 -*-
"""Escribe youtube.json de fo_mojave_despues: capítulos desde timeline.json, fuentes desde _investigacion.md (wiki, prensa y
entrevistas), créditos de gameplay (canal de cada video usado en busquedas.json, con yt-dlp) y música (audio/ost/_ids.json).
    python _youtube.py"""
import json
import re
import subprocess

tl = {e["id"]: e["t0"] for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"]}
CAP = [("intro", "Buenos días, Mojave"), ("linea", "Las fechas: 2281 → 2296"), ("c1", "1 · Shady Sands"), ("c2", "2 · La RNC"),
       ("c3", "3 · El Strip y las garras mortales"), ("c4", "4 · Los Grandes Khan"), ("c5", "5 · Víctor"),
       ("c6", "6 · Goodsprings y Primm"), ("c7", "7 · La Presa Hoover"), ("c8", "8 · La Hermandad del Acero"),
       ("c9", "9 · Los desaparecidos"), ("c10", "10 · Los DLC"), ("c11", "11 · Los refugios de Las Vegas"),
       ("c12", "12 · El Enclave"), ("c13", "13 · La Legión de César"), ("c14", "14 · El señor House"), ("cierre", "Cierre")]


def mmss(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(tl[k])} {n}" for k, n in CAP)
fuentes = []
for u in re.findall(r"https?://[^\s)>`\]]+", open("_investigacion.md", encoding="utf-8").read()):
    u = u.rstrip(".,;:")
    if "(" in u and ")" not in u:
        u += ")"
    if u not in fuentes and "File:" not in u and "instagram.com" not in u and not u.endswith("/wiki/X"):
        fuentes.append(u)
ids = sorted({v["url"].rsplit("/", 1)[1] for v in json.load(open("busquedas.json", encoding="utf-8")).values()})
canales = []
for i in ids:
    r = subprocess.run(["python", "-m", "yt_dlp", "--print", "%(channel)s", "https://youtu.be/" + i], capture_output=True, text=True,
                       encoding="utf-8")
    c = "".join(ch for ch in r.stdout if not 0x200B <= ord(ch) <= 0x200F).strip()   # 4-dic: un U+200E invisible venía en un nombre de canal
    if c and c not in canales:
        canales.append(c)
desc = f"""Buenos días, Mojave. En Fallout New Vegas tú decidías quién se quedaba con todo: la RNC, la Legión de César, el señor House o nadie. Quince años después, la serie volvió a New Vegas… y enseña qué quedó en pie. Qué fue de Shady Sands, de la RNC, del Strip, de los Grandes Khan, de Víctor, de Goodsprings, de la Presa Hoover, de la Hermandad, de los DLC, del Enclave, de la Legión y del señor House. Y del Mensajero: tú.

¿Con qué final terminaste New Vegas? Todos los comentarios se leen, y los mejores salen en la próxima transmisión.

CAPÍTULOS
{caps}

FUENTES (lore oficial, entrevistas y prensa):
""" + "\n".join(fuentes[:60]) + f"""

MÚSICA: banda sonora oficial de Fallout: New Vegas (Inon Zur) — Bethesda Softworks / Obsidian Entertainment.

GAMEPLAY Y CLIPS DE: {' · '.join(canales)}. Gracias a todos los creadores.

¿Te gusta Skyrim? Pásate por Crónicas de Tamriel, nuestro canal hermano: https://www.youtube.com/channel/UCWeCfdm8py6dYKHq7HwUIXw

#fallout #falloutnewvegas #falloutlore"""
y = dict(titulo="Fallout New Vegas: qué pasó con el Mojave DESPUÉS",
         titulos_alternativos=["Qué pasó con el Mojave 15 AÑOS después de New Vegas", "New Vegas 15 AÑOS después: quién ganó el Mojave"],
         descripcion=desc,
         etiquetas=["fallout", "fallout new vegas", "new vegas", "mojave", "que paso despues de new vegas", "serie de fallout",
                    "fallout temporada 2", "shady sands", "rnc", "legion de cesar", "señor house", "mr house", "victor fallout",
                    "lucky 38", "presa hoover", "hermandad del acero", "grandes khan", "lore de fallout en español", "radio yermo"],
         categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos="salida/fo_mojave_despues.srt")
json.dump(y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(fuentes), "fuentes ·", len(canales), "canales de gameplay ·", len(y["titulo"]), "caracteres de título")
