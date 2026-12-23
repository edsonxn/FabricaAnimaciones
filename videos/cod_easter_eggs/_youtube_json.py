# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_easter_eggs (22-dic-2026; plantilla de cod_cambios_zombies): capítulos del timeline real,
créditos de fuentes.json y de audio/ost/_catalogo.txt. Sin Overgear (la voz no lo nombra, §R80 no aplica)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: float(e["t0"]) + float(e.get("pre", 0)) for e in T["escenas"]}
CAP = [("intro", "Expediente 141: 24 días buscando algo que no existía"), ("p20", "#20 La trampa para moscas de Der Riese"),
       ("p19", "#19 El gran plan de Richtofen en Moon"), ("p18", "#18 Los cuatro bastones de Origins"),
       ("p17", "#17 El faro de Call of the Dead"), ("p16", "#16 TranZit del lado de Maxis"),
       ("p15", "#15 El examen de química de Infinite Warfare"), ("p14", "#14 El Morse de Shaolin Shuffle"),
       ("p13", "#13 Los cilindros de Gorod Krovi"), ("p12", "#12 Torcer el tiempo en Shangri-La"),
       ("p11", "#11 El mahjong de Die Rise"), ("p10", "#10 El Titanic de Black Ops 4"), ("p09", "#9 El hardcore de The Final Reich"),
       ("p08", "#8 Los cuatro arcos de Der Eisendrache"), ("p07", "#7 Los interruptores de Ascension"),
       ("p06", "#6 Ashes of the Damned: la victoria anulada"), ("p05", "#5 Buried y el final de Black Ops 2"),
       ("p04", "#4 El pájaro de Blood of the Dead"), ("p03", "#3 Los pecadores de Shadows of Evil"),
       ("p02", "#2 Revelations: el récord de 9 días"), ("p01", "#1 Classified: la ronda 150"), ("cierre", "Expediente cerrado")]
CAP_EN = ["Case File 141: 24 days hunting for something that didn't exist", "#20 Der Riese's Fly Trap", "#19 Richtofen's Grand Scheme on Moon",
          "#18 The four staffs of Origins", "#17 The Call of the Dead lighthouse", "#16 TranZit, Maxis side",
          "#15 Infinite Warfare's chemistry exam", "#14 Shaolin Shuffle's Morse code", "#13 Gorod Krovi's cylinders",
          "#12 Bending time in Shangri-La", "#11 Die Rise's mahjong", "#10 The Black Ops 4 Titanic", "#9 The Final Reich hardcore",
          "#8 Der Eisendrache's four bows", "#7 Ascension's switches", "#6 Ashes of the Damned: the voided win",
          "#5 Buried and the Black Ops 2 ending", "#4 Blood of the Dead's bird", "#3 Shadows of Evil's sinners",
          "#2 Revelations: the 9-day record", "#1 Classified: round 150", "Case closed"]


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
caps_en = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for (k, _), n in zip(CAP, CAP_EN))
F = json.load(open("fuentes.json", encoding="utf-8"))
EXTRA_FX = []
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
for v in EXTRA_FX:
    if v not in vids:
        vids.append(v)
desc = ("Veinticuatro días tardó la comunidad en terminar el Easter egg de Classified, y al final no había ningún acertijo: "
        "había que llegar a la ronda 150 en un juego que se cerraba antes. "
        "Los 20 EASTER EGGS más difíciles de los Zombies de Call of Duty, del más rápido al que más costó: la trampa para moscas de Der Riese, "
        "el gran plan de Richtofen en Moon, los bastones de Origins, el faro de Call of the Dead, TranZit del lado de Maxis, "
        "el examen de química de Infinite Warfare, el Morse de Shaolin Shuffle, Gorod Krovi, Shangri-La, Die Rise, el Titanic de Black Ops 4, "
        "The Final Reich, Der Eisendrache, Ascension, la victoria anulada de Black Ops 7, Buried, Blood of the Dead, Shadows of Evil, "
        "Revelations y Classified."
        "\n\nEl Expediente 141 va por los 1000 suscriptores para monetizar. Si te gustó, suscríbete y deja tu número en los comentarios."
        "\n\n¿Cuál te costó más a ti? Escríbelo: todos los comentarios se leen y los mejores salen en el siguiente expediente."
        "\n\nLos 20 misterios de los Zombies que NADIE ha resuelto: https://youtu.be/oQZD_IQVgAI"
        "\nLos 20 CAMBIOS de los Zombies de Call of Duty: https://youtu.be/lAzAQPLQ3iM"
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty: Fly Trap, Richtofen's Grand Scheme, Little Lost Girl, Ensemble Cast, Tower of Babble, Mined Games, "
        "High Maintenance, Time Travel Will Tell, Love and War, Dark Reunion, Abandon Ship, Seeds of Doubt, Pest Control, Attack of the Radioactive Thing, "
        "Shaolin Shuffle, Gorod Krovi, Voyage of Despair, The Final Reich, Der Eisendrache, Ascension, Ashes of the Damned, Blood of the Dead, Shadows of Evil, Revelations y Classified "
        "— https://callofduty.fandom.com · Dexerto, Charlie Intel y GameRant (récords y fechas de resolución).\n"
        "Audio y gameplay del juego: Treyarch / Infinity Ward / Sledgehammer Games / Activision.\n\n"
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies (Kevin Sherwood, Brian Tuey, Treyarch).\n\n"
        "GAMEPLAY DE: {GP} y más creadores. Gracias a todos.\n\n#callofduty #zombies #eastereggs")
desc_en = ("It took the community twenty-four days to finish the Classified Easter egg, and in the end there was no puzzle at all: "
           "you just had to reach round 150 in a game that crashed long before. "
           "The 20 hardest Call of Duty Zombies EASTER EGGS, from the fastest to the one that took the longest: Der Riese's Fly Trap, "
           "Moon, Origins, Call of the Dead, TranZit, Attack of the Radioactive Thing, Shaolin Shuffle, Gorod Krovi, Shangri-La, Die Rise, "
           "Voyage of Despair, The Final Reich, Der Eisendrache, Ascension, Ashes of the Damned, Buried, Blood of the Dead, "
           "Shadows of Evil, Revelations and Classified."
           "\n\nWhich one took you the longest? Tell us in the comments."
           "\n\n20 Zombies mysteries NOBODY has solved: https://youtu.be/oQZD_IQVgAI"
           "\n\nCHAPTERS\n" + caps_en +
           "\n\nSOURCES:\nCall of Duty Wiki — https://callofduty.fandom.com\nGame audio and gameplay: Treyarch / Infinity Ward / "
           "Sledgehammer Games / Activision.\nMUSIC: official Call of Duty Zombies soundtracks.\n\n#callofduty #zombies #eastereggs")
# YouTube: descripción ≤ 5000 (cuenta bytes; 19-nov-2026 una de 5123 la rechazó la API): enlaces hasta 4900 bytes
_n = len(vids)
while len(desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n])).encode("utf-8")) > 4900:
    _n -= 1
desc = desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n]))
srt = sorted(glob.glob("salida/*.srt"))
Y = {"titulo": "Los 20 EASTER EGGS más difíciles de los Zombies de CoD",
     "titulos_alternativos": ["20 EASTER EGGS de CoD Zombies que costaron semanas", "Zombies: los 20 EASTER EGGS más difíciles"],
     "descripcion": desc,
     "etiquetas": ["call of duty zombies", "easter eggs zombies", "easter egg classified", "revelations easter egg", "shadows of evil",
                   "origins easter egg", "der riese", "moon easter egg", "black ops 7 zombies", "ashes of the damned",
                   "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "miniatura/miniatura_es.jpg",
     "idiomas": {"en": {"titulo": "The 20 HARDEST Call of Duty Zombies Easter Eggs", "descripcion": desc_en,
                        "miniatura": "miniatura/miniatura_en.jpg"}},
     "pantalla_final": "oQZD_IQVgAI",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
