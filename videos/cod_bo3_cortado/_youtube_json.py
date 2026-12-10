# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_bo3_cortado (capítulos del timeline real, créditos de fuentes.json y de audio/ost/_catalogo.txt)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: float(e["t0"]) + float(e.get("pre", 0)) for e in T["escenas"]}
CAP = [("intro", "Expediente 141: el arma que se enamoraba"), ("p20", "#20 La caja que te tragaba"), ("p19", "#19 Calendario maya"),
       ("p18", "#18 Li'l Arnies en frascos"), ("p17", "#17 Un reencuentro que nunca pasó"), ("p16", "#16 Dificultades y trajes"),
       ("p15", "#15 Munición cortada"), ("p14", "#14 El jardín asesino"), ("p13", "#13 Botas para las paredes"),
       ("p12", "#12 El Pack-a-Punch de Frankenstein"), ("p11", "#11 Una dimensión paralela"), ("p10", "#10 Crías de dragón"),
       ("p09", "#9 La gallina"), ("p08", "#8 El escudo equivocado"), ("p07", "#7 Arañas de los árboles"),
       ("p06", "#6 Los arcos del castillo"), ("p05", "#5 La Arena Oscura"), ("p04", "#4 Morg City por los tejados"),
       ("p03", "#3 El Hombre Sombra gigante"), ("p02", "#2 Un traje de poder"), ("p01", "#1 El arma que se enamoraba"),
       ("cierre", "Expediente cerrado")]


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
F = json.load(open("fuentes.json", encoding="utf-8"))
EXTRA_FX = ["DMEh_O-T-sU", "Q2JyUIeT2DI", "vFkADNoWASQ"]   # citas de audio (sfx/s_dempsey, s_gallina, s_apoticon)
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
# 3-dic (revisar-antes-de-render #61): fuentes de los FX tipo video y de las ventanas de clip real (no están en fuentes.json)
for v in EXTRA_FX:
    if v not in vids:
        vids.append(v)
desc = ("El arma maravilla de Shadows of Evil está viva, tiene nombre y te habla. Según los documentos internos de Treyarch, "
        "también iba a tener pareja: dos Siervos Apoticones que cantaban para encontrarse, atacaban juntos y guardaban luto. "
        "Los 20 secretos CORTADOS de los Zombies de Black Ops 3: una Caja Misteriosa que te tragaba, un traje de poder en Stalingrado, "
        "una gallina en Revelations, el Hombre Sombra gigante y más. Todo sacado de documentos de desarrollo filtrados, versiones alfa "
        "y archivos del propio juego. Nada de esto lo jugaste."
        "\n\n¿Cuál de estos te habría gustado jugar? Escríbelo: todos los comentarios se leen y los mejores salen en el siguiente expediente."
        "\n\nLas 20 cosas ELIMINADAS de los Zombies: https://youtu.be/upGOacb9se8"
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty: contenido cortado de Shadows of Evil, Der Eisendrache, Zetsubou No Shima, Gorod Krovi y "
        "Revelations, y fichas del Siervo Apoticón, la Ray Gun Mark III y el Escudo Cohete — https://callofduty.fandom.com\n"
        "Documentos de diseño de Black Ops III Zombies filtrados y archivos del juego recopilados por la comunidad.\n"
        "Audio y gameplay del juego: Treyarch / Activision.\n\n"
        "MÚSICA: bandas sonoras oficiales de Black Ops III Zombies: Jack Wall («Snakeskin Boots»), Kevin Sherwood («Dead Again», "
        "«Dead Flowers», «Dead Ended», «The Gift») y temas de Shadows of Evil y Revelations («Round Change», «Nostalgia»).\n\n"
        "GAMEPLAY DE: {GP} y más creadores. Gracias a todos.\n\n#callofduty #zombies #blackops3")
# YouTube: descripción ≤ 5000 (cuenta bytes; 19-nov-2026 una de 5123 la rechazó la API): enlaces hasta 4900 bytes
_n = len(vids)
while len(desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n])).encode("utf-8")) > 4900:
    _n -= 1
desc = desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n]))
srt = sorted(glob.glob("salida/*.srt"))
Y = {"titulo": "Los 20 secretos CORTADOS de Black Ops 3 Zombies",
     "titulos_alternativos": ["20 secretos CORTADOS de los Zombies de Black Ops 3", "Black Ops 3 Zombies: 20 secretos CORTADOS"],
     "descripcion": desc,
     "etiquetas": ["black ops 3 zombies", "contenido cortado", "secretos de zombies", "shadows of evil", "der eisendrache",
                   "zetsubou no shima", "gorod krovi", "revelations", "siervo apoticon", "call of duty zombies",
                   "lore zombies", "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
