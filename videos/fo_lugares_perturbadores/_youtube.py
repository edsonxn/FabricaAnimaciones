# -*- coding: utf-8 -*-
"""Escribe youtube.json de fo_lugares_perturbadores (copia de fo_nv_enemigos/_youtube.py): capítulos desde timeline.json,
fuentes desde investigacion.md, créditos de gameplay (canal de cada video de busquedas.json, con yt-dlp), música
(audio/ost/_ids.json) e idiomas.en (§R70: título, descripción y miniatura en inglés).
    python -X utf8 _youtube.py"""
import json
import re
import subprocess

tl = {e["id"]: e["t0"] for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"]}
CAP = [("intro", "Buenos días, Mojave", "Good morning, Mojave"),
       ("p25", "25 · Bitter Springs", "25 · Bitter Springs"),
       ("p24", "24 · La estación de rangers Charlie", "24 · Ranger Station Charlie"),
       ("p23", "23 · Black Mountain", "23 · Black Mountain"),
       ("p22", "22 · El Ultra-Luxe", "22 · The Ultra-Luxe"),
       ("p21", "21 · El Campamento Searchlight", "21 · Camp Searchlight"),
       ("p20", "20 · La Villa de la Sierra Madre", "20 · The Villa (Sierra Madre)"),
       ("p19", "19 · Hopeville, en la Divisoria", "19 · Hopeville, in the Divide"),
       ("p18", "18 · Nipton", "18 · Nipton"),
       ("p17", "17 · El Fuerte de César", "17 · The Fort, Fortification Hill"),
       ("p16", "16 · El casino Sierra Madre", "16 · The Sierra Madre Casino"),
       ("p15", "15 · El laboratorio de la nave nodriza Zeta", "15 · The Mothership Zeta lab"),
       ("p14", "14 · The Pitt", "14 · The Pitt"),
       ("p13", "13 · La Torre Tenpenny", "13 · Tenpenny Tower"),
       ("p12", "12 · El sótano quemado de Point Lookout", "12 · The burned basement of Point Lookout"),
       ("p11", "11 · Andale", "11 · Andale"),
       ("p10", "10 · El Edificio Dunwich", "10 · The Dunwich Building"),
       ("p9", "9 · La Mansión Croup", "9 · Croup Manor"),
       ("p8", "8 · La Galería Pickman", "8 · Pickman Gallery"),
       ("p7", "7 · La Mansión Misteriosa Grandchester", "7 · Grandchester Mystery Mansion"),
       ("p6", "6 · Med-Tek Research", "6 · Med-Tek Research"),
       ("subs", "Una pausa en la radio", "A short break on the radio"),
       ("p5", "5 · Covenant", "5 · Covenant"),
       ("p4", "4 · HalluciGen", "4 · HalluciGen, Inc."),
       ("p3", "3 · El laboratorio de FEV del Instituto", "3 · The Institute FEV lab"),
       ("p2", "2 · La guarida del Mecanista", "2 · The Mechanist's lair"),
       ("p1", "1 · Dunwich Borers", "1 · Dunwich Borers"),
       ("cierre", "Cierre", "Sign-off")]


def mmss(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


caps_es = "\n".join(f"{'0:00' if k == 'intro' else mmss(tl[k])} {es}" for k, es, _ in CAP)
caps_en = "\n".join(f"{'0:00' if k == 'intro' else mmss(tl[k])} {en}" for k, _, en in CAP)
fuentes = []
for u in re.findall(r"https?://[^\s)>`\]]+", open("investigacion.md", encoding="utf-8").read()):
    u = u.rstrip(".,;:")
    if "(" in u and ")" not in u:
        u += ")"
    if u not in fuentes and "File:" not in u and "instagram.com" not in u and "youtu" not in u and "FilePath" not in u:
        fuentes.append(u)
N_FU = 22   # tope: descripción < 5000 caracteres
# clips usados = fuentes.json (cada uno trae su canal)
canales = []
for v in json.load(open("fuentes.json", encoding="utf-8")).values():
    c = "".join(ch for ch in (v.get("canal") or "") if not 0x200B <= ord(ch) <= 0x200F).strip() if isinstance(v, dict) else ""
    if c and c not in canales:
        canales.append(c)
lista = ", ".join(es.split(" · ", 1)[1] for k, es, _ in CAP if k.startswith("p"))
lista_en = ", ".join(en.split(" · ", 1)[1] for k, _, en in CAP if k.startswith("p"))
desc = f"""Buenos días, Mojave. Hoy, los 25 lugares más perturbadores de Fallout, de New Vegas a Fallout 3 y Fallout 4: pueblos arrasados, casinos que no dejan salir a nadie, laboratorios donde el experimento eras tú y sótanos que el Pip-Boy ni marca. Cada uno con su historia, con lo que el juego esconde en terminales, notas y archivos, y con el lugar exacto en el mapa.

¿Cuál de estos te quitó el sueño a ti? ¿Cuál faltó? Todos los comentarios se leen, y los mejores salen en la próxima transmisión.

CAPÍTULOS
{caps_es}

FUENTES (wiki, datos del juego y entrevistas):
""" + chr(10).join(fuentes[:N_FU]) + f"""

MÚSICA: bandas sonoras oficiales de Fallout 3, Fallout New Vegas y Fallout 4 (Inon Zur) — Bethesda Softworks / Obsidian Entertainment.

GAMEPLAY Y CLIPS DE: {' · '.join(canales)}. Gracias a todos los creadores.

¿Te gusta Skyrim? Pásate por Crónicas de Tamriel, nuestro canal hermano: https://www.youtube.com/channel/UCWeCfdm8py6dYKHq7HwUIXw

#fallout #falloutnewvegas #fallout4"""
desc_en = f"""Good morning, Mojave. Today: the 25 most disturbing places in Fallout, from New Vegas to Fallout 3 and Fallout 4: wiped-out towns, casinos that never let anyone leave, labs where the experiment was you, and basements your Pip-Boy does not even mark. Each one with its story, what the game hides in terminals, notes and files, and its exact spot on the map.

Which one kept you up at night? Which one did we miss? Narrated in Spanish; every comment gets read.

CHAPTERS
{caps_en}

SOURCES (wiki, game data and interviews):
""" + chr(10).join(fuentes[:N_FU]) + f"""

MUSIC: official Fallout 3, Fallout: New Vegas and Fallout 4 soundtracks (Inon Zur) — Bethesda Softworks / Obsidian Entertainment.

GAMEPLAY AND CLIPS BY: {' · '.join(canales)}. Thanks to every creator.

#fallout #falloutnewvegas #fallout4"""
y = dict(titulo="Los 25 lugares más PERTURBADORES de Fallout",
         titulos_alternativos=["25 lugares PERTURBADORES de Fallout que no olvidas", "Fallout: los 25 lugares más PERTURBADORES"],
         descripcion=desc,
         etiquetas=["fallout", "fallout new vegas", "fallout 3", "fallout 4", "lugares perturbadores fallout", "secretos de fallout",
                    "sierra madre", "nipton", "dunwich borers", "covenant", "andale", "nave nodriza zeta", "the pitt",
                    "torre tenpenny", "halucigen", "mecanista", "lore de fallout en español", "radio yermo"],
         categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg",
         subtitulos="salida/fo_lugares_perturbadores.srt",
         idiomas={"en": {"titulo": "The 25 Most DISTURBING Places in Fallout", "descripcion": desc_en,
                         "miniatura": "salida/miniatura_en.jpg"}})
json.dump(y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(fuentes), "fuentes ·", len(canales), "canales de gameplay ·", len(y["titulo"]), "/", len(y["idiomas"]["en"]["titulo"]),
      "caracteres de título · descripción", len(desc), "/", len(desc_en))
