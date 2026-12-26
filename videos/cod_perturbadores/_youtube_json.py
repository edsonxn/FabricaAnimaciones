# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_perturbadores (25-dic-2026; plantilla de cod_easter_eggs): capítulos del timeline real,
créditos de fuentes.json y de audio/ost/_catalogo.txt. Sin Overgear (la voz no lo nombra, §R80 no aplica)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: float(e["t0"]) + float(e.get("pre", 0)) for e in T["escenas"]}
CAP = [("intro", "Expediente 141: la máquina que era una mujer"), ("p20", "#20 El cuerpo del techo de Shi No Numa"),
       ("p19", "#19 Los números de Verrückt"), ("p18", "#18 El maniquí que sangra en Kino"), ("p17", "#17 El contador de Mob of the Dead"),
       ("p16", "#16 Los sustos en la mira"), ("p15", "#15 La mira que recuerda"), ("p14", "#14 Los pacientes de TranZit"),
       ("p13", "#13 El que te espera en Zetsubou"), ("p12", "#12 El elevador de Terminus"), ("p11", "#11 La cabeza de Firebase Z"),
       ("p10", "#10 Lo que era el teatro de Kino"), ("p09", "#9 El cerebro del dron"), ("p08", "#8 Banana y Smokey"),
       ("p07", "#7 El secreto de Stuhlinger"), ("p06", "#6 La radio de Der Riese"), ("p05", "#5 Brock y Gary"),
       ("p04", "#4 El avión que nunca existió"), ("p03", "#3 Los cachorros de Fluffy"), ("p02", "#2 Los tanques de la Luna"),
       ("p01", "#1 Sophia"), ("cierre", "Expediente cerrado")]
CAP_EN = ["Case File 141: the machine that used to be a woman", "#20 The hanging body in Shi No Numa", "#19 The numbers on the Verrückt wall",
          "#18 Kino's bleeding mannequin", "#17 The Mob of the Dead counter", "#16 The scope jumpscares", "#15 The scope that remembers",
          "#14 The TranZit patients", "#13 The doppelganger in Zetsubou", "#12 The Terminus elevator", "#11 The head in Firebase Z",
          "#10 What Kino's theater really was", "#9 The brain in the drone", "#8 Banana and Smokey", "#7 Stuhlinger's secret",
          "#6 The Der Riese radio", "#5 Brock and Gary", "#4 The plane that never existed", "#3 Fluffy's puppies",
          "#2 The tanks on the Moon", "#1 Sophia", "Case closed"]


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
caps_en = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for (k, _), n in zip(CAP, CAP_EN))
F = json.load(open("fuentes.json", encoding="utf-8"))
EXTRA_FX = ["LY1uyfnpfKQ", "UanUkXi7tH8", "iLT4_dJr1is"]   # audios de las citas
ANT = "jsT6GQMPlB0"   # cod_easter_eggs
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
for v in EXTRA_FX:
    if v not in vids:
        vids.append(v)
desc = ("La máquina que te da órdenes en Gorod Krovi fue una mujer. Y no es lo peor que esconden los Zombies. "
        "Los 20 secretos más PERTURBADORES de los Zombies de Call of Duty: el cuerpo del techo de Shi No Numa, los números de Verrückt, "
        "el maniquí que sangra en Kino der Toten, el contador 115 de Mob of the Dead que se vuelve 666, los sustos escondidos en la mira, "
        "el semáforo en Morse de TranZit, los pacientes, el doble de Zetsubou No Shima, el elevador de Terminus, la cabeza de Firebase Z, "
        "el paciente 2-6, el cerebro dentro del dron de Origins, Banana y Smokey, Stuhlinger y La Carne, la radio de Der Riese, Brock y Gary, "
        "el avión de Alcatraz, Fluffy, los tanques de Moon y Sophia."
        "\n\nEl Expediente 141 va por los 2000. Si te gustó, suscríbete y deja tu número en los comentarios."
        "\n\n¿Cuál te dejó peor cuerpo? Escríbelo: todos los comentarios se leen y los mejores salen en el siguiente expediente."
        "\n\nLos 20 misterios de los Zombies que NADIE ha resuelto: https://youtu.be/oQZD_IQVgAI"
        "\nLos 20 EASTER EGGS más difíciles de los Zombies: https://youtu.be/{ANT}"
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty: Peter McCain, Verrückt, Kino der Toten, Mob of the Dead, TranZit, Denizen, Zetsubou No Shima, "
        "Terminus, Firebase Z, Maxis Drone, Radios (Der Riese, Shangri-La, Moon, Revelations), Samuel Stuhlinger, Fluffy, Hellhound y Sophia "
        "— https://callofduty.fandom.com · Cronología oficial de Treyarch.\n"
        "Audio y gameplay del juego: Treyarch / Activision.\n\n"
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies (Kevin Sherwood, Brian Tuey, Treyarch).\n\n"
        "GAMEPLAY DE: {GP} y más creadores. Gracias a todos.\n\n#callofduty #zombies #eastereggs").replace("{ANT}", ANT)
desc_en = ("The machine giving you orders in Gorod Krovi used to be a woman. And that's not the worst thing Zombies is hiding. "
           "The 20 most DISTURBING secrets in Call of Duty Zombies: the hanging body in Shi No Numa, the Verrückt numbers, Kino's bleeding "
           "mannequin, the Mob of the Dead 115 dials that turn to 666, the scope jumpscares, TranZit's Morse code traffic light, "
           "the Zetsubou No Shima doppelganger, the Terminus elevator, the head in Firebase Z, test subject 2-6, the brain inside the Maxis Drone, "
           "Banana and Smokey, Stuhlinger and the Flesh, the Der Riese radio, Brock and Gary, the Alcatraz plane, Fluffy, the tanks on Moon and Sophia."
           "\n\nWhich one disturbed you the most? Tell us in the comments."
           "\n\n20 Zombies mysteries NOBODY has solved: https://youtu.be/oQZD_IQVgAI"
           "\n\nCHAPTERS\n" + caps_en +
           "\n\nSOURCES:\nCall of Duty Wiki — https://callofduty.fandom.com\nGame audio and gameplay: Treyarch / Activision.\n"
           "MUSIC: official Call of Duty Zombies soundtracks.\n\n#callofduty #zombies #eastereggs")
# YouTube: descripción ≤ 5000 (cuenta bytes; 19-nov-2026 una de 5123 la rechazó la API): enlaces hasta 4900 bytes
_n = len(vids)
while len(desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n])).encode("utf-8")) > 4900:
    _n -= 1
desc = desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n]))
srt = sorted(glob.glob("salida/*.srt"))
Y = {"titulo": "Los 20 secretos más PERTURBADORES de los Zombies de CoD",
     "titulos_alternativos": ["20 secretos PERTURBADORES de los Zombies de CoD", "Zombies de CoD: 20 secretos PERTURBADORES"],
     "descripcion": desc,
     "etiquetas": ["call of duty zombies", "secretos zombies", "secretos perturbadores", "easter eggs zombies", "sophia gorod krovi",
                   "mob of the dead", "der riese", "kino der toten", "shi no numa", "zetsubou no shima", "terminus black ops 6",
                   "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "miniatura/miniatura_es.jpg",
     "idiomas": {"en": {"titulo": "The 20 Most DISTURBING Secrets in Call of Duty Zombies", "descripcion": desc_en,
                        "miniatura": "miniatura/miniatura_en.jpg"}},
     "pantalla_final": "oQZD_IQVgAI",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
