# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_villanos_zombies (capítulos del timeline real, créditos de fuentes.json y de audio/ost/_catalogo.txt)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: float(e["t0"]) + float(e.get("pre", 0)) for e in T["escenas"]}
CAP = [("intro", "Expediente 141: el final que no viste"), ("p20", "#20 Victor Zakhaev"), ("p19", "#19 George Romero"),
       ("p18", "#18 Oz"), ("p17", "#17 Willard Wyler"), ("p16", "#16 Peter Straub"), ("p15", "#15 Takeshi y Mitsuhime"),
       ("p14", "#14 Wolfram Von List"), ("p13", "#13 Yuri Zavoyski"), ("p12", "#12 S.A.M."), ("p11", "#11 Aleksandra Valentina"),
       ("p10", "#10 Doctor Groph"), ("p09", "#9 Revati Modi"), ("p08", "#8 El Avogadro"), ("p07", "#7 Brutus"),
       ("p06", "#6 El Hombre Sombra"), ("p05", "#5 El Alcaide"), ("p04", "#4 Ludvig Maxis"), ("p03", "#3 El Forsaken"),
       ("p02", "#2 William Peck"), ("p01", "#1 Doctor Monty"), ("cierre", "Expediente cerrado")]


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
F = json.load(open("fuentes.json", encoding="utf-8"))
EXTRA_FX = ["OwHRVzN6i18", "Z8Wdi1otxJE", "loPy9rXSdBY",
            "u9XRwdjK9HI", "ohdyNbdzIpI", "Q9-FIr48d7Y", "NzGNqj1pVvc", "Khmb8HrNPZE", "F50zibyptug", "Gln1xw97Nvg",
            "rO5sRpf4zRM", "UsUwBBTsz6g", "K31WqBmTdcw", "W8DizqUcYw0", "GQ3VpoO1Ptg", "kZwzoTjvU8g", "S0FRMcx-7A0",
            "I3qHCKnYF8w", "1hDpLpdWGbw", "FcS91Id3nro"]   # ventanas y audios nuevos de _inv/rev2 (el globo 1cJCIEVn5h0 salió)
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
# 3-dic (revisar-antes-de-render #61): fuentes de los FX tipo video y de las ventanas de clip real (no están en fuentes.json)
for v in EXTRA_FX:
    if v not in vids:
        vids.append(v)
desc = ("Al villano más odiado de los Zombies no lo mató nadie: lo dejaron tirado en el Éter por una pizza. Uno sigue vivo con los "
        "viales de un héroe muerto, a otra se la tragó su propio paciente y del villano final de toda la saga solo quedó una bufanda. "
        "Los 20 villanos de los Zombies de Call of Duty, de World at War a Black Ops 7, y lo que pasó con cada uno DESPUÉS: no cómo "
        "los matas tú, sino su final real, con la cinemática, el intel y el audio del juego en pantalla."
        "\n\n¿Cuál de estos finales no conocías? Escríbelo: todos los comentarios se leen y los mejores salen en el siguiente expediente."
        "\n\nLas 20 cosas ELIMINADAS de los Zombies: https://youtu.be/upGOacb9se8"
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty: fichas de cada personaje (Victor Zakhaev, George Romero, Oz, Willard Wyler, Peter Straub, "
        "Takeo Masaki, Wolfram Von List, Yuri Zavoyski, S.A.M., Aleksandra Valentina, Doctor Groph, Revati Modi, El Avogadro, Brutus, "
        "El Hombre Sombra, El Alcaide, Ludvig Maxis, El Forsaken, William Peck y Doctor Monty), sus intel y las transcripciones de "
        "Moon, Der Eisendrache, Alpha Omega, Blood of the Dead, Tag der Toten, Terminus, Reckoning y Rex Infernus — "
        "https://callofduty.fandom.com\n"
        "Audio y cinemáticas del juego: Treyarch, Sledgehammer Games, Infinity Ward / Activision.\n\n"
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies de Kevin Sherwood («Damned 7», «Coming Home», «115», «Dead Again», "
        "«The Gift», «The One», «We All Fall Down», «Abracadavre», «No One There», «Archangel», «Where Are We Going»).\n\n"
        "GAMEPLAY DE: {GP} y más creadores. Gracias a todos.\n\n#callofduty #zombies #blackops7")
# YouTube: descripción ≤ 5000 (cuenta bytes; 19-nov-2026 una de 5123 la rechazó la API): enlaces hasta 4900 bytes
_n = len(vids)
while len(desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n])).encode("utf-8")) > 4900:
    _n -= 1
desc = desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n]))
srt = sorted(glob.glob("salida/*.srt"))
Y = {"titulo": "Los 20 VILLANOS de los Zombies de Call of Duty",
     "titulos_alternativos": ["20 VILLANOS de los Zombies y el final que no viste", "Los 20 VILLANOS de Zombies: su final real"],
     "descripcion": desc,
     "etiquetas": ["call of duty zombies", "villanos de zombies", "doctor monty", "william peck", "richtofen", "maxis", "samantha",
                   "black ops 7 zombies", "black ops 6 zombies", "terminus", "reckoning", "cold war zombies", "lore zombies",
                   "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
