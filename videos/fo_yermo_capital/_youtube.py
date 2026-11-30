# -*- coding: utf-8 -*-
"""Escribe youtube.json: capítulos desde timeline.json, fuentes (Fallout Wiki) desde las investigaciones, créditos de gameplay
(canal de cada video usado en busquedas.json, con yt-dlp) y música (audio/ost/_ids.json).      python _youtube.py"""
import json
import re
import subprocess

tl = {e["id"]: e["t0"] for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"]}
CAP = [("intro", "Buenos días, Yermo"), ("linea", "Las fechas: 2277 → 2296"), ("c1", "1 · Los Lyons"), ("c2", "2 · Arthur Maxson"),
       ("c3", "3 · La Ciudadela y el Prydwen"), ("c4", "4 · El agua del Proyecto Pureza"), ("c5", "5 · La doctora Madison Li"),
       ("c6", "6 · Rivet City y el androide"), ("c7", "7 · Los supermutantes"), ("c8", "8 · El Enclave"),
       ("c9", "9 · Megatón y los Hijos de Átomo"), ("c10", "10 · Little Lamplight y MacCready"), ("c11", "11 · Moira Brown"),
       ("c12", "12 · Three Dog y Galaxy News Radio"), ("c13", "13 · El del Refugio 101"), ("c14", "14 · Liberty Prime"),
       ("epilogo", "Epílogo: el año 2296 en la serie"), ("cierre", "Cierre")]


def mmss(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(tl[k])} {n}" for k, n in CAP)
fuentes = []
for f in ("_investigacion.md",):
    for u in re.findall(r"https://fallout\.fandom\.com/(?:es/)?wiki/[^\s)>,·`;]+", open(f, encoding="utf-8").read()):
        if "(" in u and ")" not in u:      # el regex corta en «)»: Timeline_(2250-2300 → …2300)
            u += ")"
        if u not in fuentes and "File:" not in u:
            fuentes.append(u)
ids = sorted({v["url"].rsplit("/", 1)[1] for v in json.load(open("busquedas.json", encoding="utf-8")).values()})
canales = []
for i in ids:
    r = subprocess.run(["python", "-m", "yt_dlp", "--print", "%(channel)s", "https://youtu.be/" + i], capture_output=True, text=True,
                       encoding="utf-8")
    c = r.stdout.strip()
    if c and c not in canales:
        canales.append(c)
juegos = {"fo1": "Fallout (Mark Morgan)", "fo3": "Fallout 3 (Inon Zur)", "fnv": "Fallout: New Vegas (Inon Zur)",
          "fo4": "Fallout 4 (Inon Zur)", "fo76": "Fallout 76 (Inon Zur)", "fot": "Fallout Tactics"}
desc = f"""Buenos días, Yermo. Bethesda está rehaciendo Fallout 3, así que volvemos al Yermo Capital con una pregunta que el juego nunca contesta: ¿qué pasó DESPUÉS? Qué fue de los Lyons, del niño Arthur Maxson, del agua del Proyecto Pureza, de Madison Li, de Megatón, de MacCready, de Moira, de Three Dog, de Liberty Prime… y de ti, el del Refugio 101. Todo sale de terminales y diálogos de Fallout 4 y de la serie.

¿Qué quieres ver en el remaster de Fallout 3? Te leemos en los comentarios.

CAPÍTULOS
{caps}

FUENTES (lore oficial, Fallout Wiki):
""" + "\n".join(fuentes[:60]) + f"""

MÚSICA: banda sonora oficial de {', '.join(juegos.values())} — Bethesda Softworks / ZeniMax / Interplay.

GAMEPLAY DE: {' · '.join(canales)}. Gracias a todos los creadores.

#fallout #fallout3 #falloutlore"""
y = dict(titulo="Fallout 3: qué pasó con el Yermo Capital DESPUÉS",
         titulos_alternativos=["Qué pasó con el Yermo Capital DESPUÉS de Fallout 3", "Así terminó el Yermo Capital 19 AÑOS después"],
         descripcion=desc,
         etiquetas=["fallout", "fallout 3", "yermo capital", "capital wasteland", "que paso despues de fallout 3", "fallout 3 remaster",
                    "fallout 4", "serie de fallout", "arthur maxson", "elder lyons", "sarah lyons", "madison li", "maccready",
                    "moira brown", "three dog", "liberty prime", "hermandad del acero", "lore de fallout en español", "radio yermo"],
         categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos="salida/fo_yermo_capital.srt")
json.dump(y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
