# -*- coding: utf-8 -*-
"""Escribe youtube.json de fo_commonwealth_despues: capítulos desde timeline.json, fuentes desde _investigacion.md (wiki, prensa y
entrevistas), créditos de gameplay (canal de cada video usado en busquedas.json, con yt-dlp) y música (audio/ost/_ids.json).
    python _youtube.py"""
import json
import re
import subprocess

tl = {e["id"]: e["t0"] for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"]}
CAP = [("intro", "Buenos días, Commonwealth"), ("linea", "Las fechas: 2287 → 2296"), ("c1", "1 · Mamá Murphy"),
       ("c2", "2 · Sanctuary y el Refugio 111"), ("c3", "3 · Diamond City"), ("c4", "4 · Goodneighbor y Hancock"),
       ("c5", "5 · Nick Valentine"), ("c6", "6 · El Mar Resplandeciente"), ("c7", "7 · Far Harbor"), ("c8", "8 · Nuka-World"),
       ("c9", "9 · Los Minutemen"), ("c10", "10 · El Ferrocarril"), ("c11", "11 · El Superviviente y Shaun"),
       ("c12", "12 · El Instituto"), ("c13", "13 · La Hermandad de la Commonwealth"), ("mundo", "Fuera del juego"),
       ("cierre", "Cierre")]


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


def _canal(i):
    r = subprocess.run(["python", "-m", "yt_dlp", "--skip-download", "--print", "%(channel)s", "https://youtu.be/" + i],
                       capture_output=True, text=True, encoding="utf-8", timeout=90)
    return "".join(ch for ch in r.stdout if not 0x200B <= ord(ch) <= 0x200F).strip()


from concurrent.futures import ThreadPoolExecutor  # noqa: E402
with ThreadPoolExecutor(8) as ex:
    for c in ex.map(_canal, ids):
        if c and c not in canales:
            canales.append(c)
desc = f"""Buenos días, Commonwealth. Fallout 4 tiene cuatro finales y ninguno es canon. Nueve años después, la serie llegó con un dirigible llamado Prydwen… y escondió pistas en el fondo de cada plano. Qué fue de Mamá Murphy, de Sanctuary y el Refugio 111, de Diamond City, de Hancock, de Nick Valentine, del Mar Resplandeciente, de Far Harbor, de Nuka-World, de los Minutemen, del Ferrocarril, del Superviviente y Shaun, del Instituto y de la Hermandad de la Commonwealth.

¿Con qué facción terminaste Fallout 4? Todos los comentarios se leen, y los mejores salen en la próxima transmisión.

CAPÍTULOS
{caps}

FUENTES (lore oficial, entrevistas y prensa):
""" + chr(10).join(fuentes[:60]) + f"""

MÚSICA: banda sonora oficial de Fallout 4, Far Harbor y Nuka-World (Inon Zur) — Bethesda Softworks.

GAMEPLAY Y CLIPS DE: {' · '.join(canales)}. Gracias a todos los creadores.

¿Te gusta Skyrim? Pásate por Crónicas de Tamriel, nuestro canal hermano: https://www.youtube.com/channel/UCWeCfdm8py6dYKHq7HwUIXw

#fallout #fallout4 #falloutlore"""
y = dict(titulo="Fallout 4: qué pasó con la Commonwealth DESPUÉS",
         titulos_alternativos=["Qué pasó con la Commonwealth 9 AÑOS después de Fallout 4", "Fallout 4: qué FINAL es canon en la serie"],
         descripcion=desc,
         etiquetas=["fallout", "fallout 4", "commonwealth", "que paso despues de fallout 4", "serie de fallout", "fallout temporada 2",
                    "final canon fallout 4", "prydwen", "hermandad del acero", "instituto fallout 4", "ferrocarril fallout 4",
                    "minutemen", "nick valentine", "mama murphy", "hancock", "far harbor", "nuka world", "elder maxson",
                    "lore de fallout en español", "radio yermo"],
         categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos="salida/fo_commonwealth_despues.srt")
json.dump(y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(fuentes), "fuentes ·", len(canales), "canales de gameplay ·", len(y["titulo"]), "caracteres de título")
