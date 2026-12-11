# -*- coding: utf-8 -*-
"""Escribe youtube.json de fo_nv_enemigos (copia de fo_commonwealth_despues/_youtube.py): capítulos desde timeline.json,
fuentes desde investigacion.md, créditos de gameplay (canal de cada video de busquedas.json, con yt-dlp), música
(audio/ost/_ids.json) e idiomas.en (§R70: título, descripción y miniatura en inglés).
    python -X utf8 _youtube.py"""
import json
import re
import subprocess

tl = {e["id"]: e["t0"] for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"]}
CAP = [("intro", "Buenos días, Mojave", "Good morning, Mojave"),
       ("p15", "15 · El rey acechador del lago", "15 · The lakelurk king"),
       ("p14", "14 · La Supervisora del Refugio 34", "14 · The Vault 34 Overseer"),
       ("p13", "13 · El geco de fuego legendario", "13 · The legendary fire gecko"),
       ("p12", "12 · Roedores de tamaño poco corriente", "12 · Rodents of unusual size"),
       ("p11", "11 · La hormiga gigante reina", "11 · The giant ant queen"),
       ("p10", "10 · Espécimen 73", "10 · Specimen 73"),
       ("p9", "9 · La reina excarvadora", "9 · The tunneler queen"),
       ("p8", "8 · El acechador nocturno legendario", "8 · The legendary nightstalker"),
       ("p7", "7 · La Mutascorpius reina", "7 · The radscorpion queen"),
       ("p6", "6 · Ironbelly", "6 · Ironbelly"),
       ("p5", "5 · El arnés de lesiones del Y-17", "5 · The Y-17 trauma harness"),
       ("subs", "Una pausa en la radio", "A short break on the radio"),
       ("p4", "4 · Las abuelitas de Freeside", "4 · The Freeside grannies"),
       ("p3", "3 · El fantasma de Ella", "3 · The Ghost of She"),
       ("p2", "2 · El coronel Royez", "2 · Colonel Royez"),
       ("p1", "1 · Los alienígenas del Mojave", "1 · The Mojave aliens"),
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
ids = sorted({v["url"].rsplit("/", 1)[1] for v in json.load(open("busquedas.json", encoding="utf-8")).values()})
canales = []


def _canal(i):
    r = subprocess.run(["python", "-m", "yt_dlp", "--skip-download", "--print", "%(channel)s", "https://youtu.be/" + i],
                       capture_output=True, text=True, encoding="utf-8", timeout=90)
    return "".join(ch for ch in r.stdout if not 0x200B <= ord(ch) <= 0x200F).strip()


from concurrent.futures import ThreadPoolExecutor  # noqa: E402
with ThreadPoolExecutor(8) as ex:
    for c in ex.map(_canal, ids):
        if c and c not in canales:
            canales.append(c)
lista = ", ".join(es.split(" · ", 1)[1] for k, es, _ in CAP if k.startswith("p"))
lista_en = ", ".join(en.split(" · ", 1)[1] for k, _, en in CAP if k.startswith("p"))
desc = f"""Buenos días, Mojave. Fallout New Vegas esconde enemigos que la mayoría de los jugadores nunca vio: unos solo existen con el rasgo Yermo Salvaje, otros dependen de una decisión al final de una expansión, y otros viven donde el Pip-Boy no marca nada. Los quince: {lista}.

¿Cuántos encontraste tú? ¿Jugaste con Yermo Salvaje o sin él? Todos los comentarios se leen, y los mejores salen en la próxima transmisión.

CAPÍTULOS
{caps_es}

FUENTES (wiki, datos del juego y entrevistas):
""" + chr(10).join(fuentes[:60]) + f"""

MÚSICA: banda sonora oficial de Fallout New Vegas y sus expansiones (Inon Zur) — Bethesda Softworks / Obsidian Entertainment.

GAMEPLAY Y CLIPS DE: {' · '.join(canales)}. Gracias a todos los creadores.

¿Te gusta Skyrim? Pásate por Crónicas de Tamriel, nuestro canal hermano: https://www.youtube.com/channel/UCWeCfdm8py6dYKHq7HwUIXw

#fallout #falloutnewvegas #falloutlore"""
desc_en = f"""Good morning, Mojave. Fallout: New Vegas hides enemies most players never met: some only exist with the Wild Wasteland trait, some depend on one choice at the end of a DLC, and some live where your Pip-Boy shows nothing. All fifteen: {lista_en}.

How many did you find? Did you play with Wild Wasteland or without it? Narrated in Spanish; every comment gets read.

CHAPTERS
{caps_en}

SOURCES (wiki, game data and interviews):
""" + chr(10).join(fuentes[:40]) + f"""

MUSIC: official Fallout: New Vegas soundtrack and DLCs (Inon Zur) — Bethesda Softworks / Obsidian Entertainment.

GAMEPLAY AND CLIPS BY: {' · '.join(canales)}. Thanks to every creator.

#fallout #falloutnewvegas #falloutlore"""
y = dict(titulo="15 ENEMIGOS ocultos de New Vegas que casi nadie vio",
         titulos_alternativos=["15 ENEMIGOS de Fallout New Vegas que casi nadie vio", "Fallout New Vegas: 15 ENEMIGOS ocultos"],
         descripcion=desc,
         etiquetas=["fallout", "fallout new vegas", "new vegas", "enemigos ocultos fallout new vegas", "secretos de fallout new vegas",
                    "yermo salvaje", "wild wasteland", "coronel royez", "lonesome road", "old world blues", "honest hearts",
                    "especimen 73", "ironbelly", "fantasma de ella", "alienigenas new vegas", "reina mutascorpius",
                    "lore de fallout en español", "radio yermo"],
         categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg",
         subtitulos="salida/fo_nv_enemigos.srt",
         idiomas={"en": {"titulo": "15 HIDDEN Enemies in Fallout New Vegas Nobody Saw", "descripcion": desc_en,
                         "miniatura": "salida/miniatura_en.jpg"}})
json.dump(y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(fuentes), "fuentes ·", len(canales), "canales de gameplay ·", len(y["titulo"]), "/", len(y["idiomas"]["en"]["titulo"]),
      "caracteres de título · descripción", len(desc), "/", len(desc_en))
