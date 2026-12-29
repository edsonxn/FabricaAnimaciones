# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_prohibidos (29-dic-2026): capítulos del timeline real,
créditos de fuentes.json y de audio/ost/_catalogo.txt. Sin Overgear (la voz no lo nombra, §R80 no aplica)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: float(e["t0"]) + float(e.get("pre", 0)) for e in T["escenas"]}
CAP = [("intro", "La celda que nunca pudiste abrir"), ("p20", "#20 Los archiveros de Five"),
       ("p19", "#19 Los buzones de Nuketown"), ("p18", "#18 Las puertas secretas de Buried"), ("p17", "#17 Los cuartos que rodean Kino"),
       ("p16", "#16 El cuarto gemelo de Der Eisendrache"), ("p15", "#15 El cielo de Nuketown"), ("p14", "#14 El jefe de Zetsubou No Shima"),
       ("p13", "#13 El arsenal de Verrückt"), ("p12", "#12 El osito de Der Riese"), ("p11", "#11 Los gusanos de Shadows of Evil"),
       ("p10", "#10 La Tierra de Moon"), ("p09", "#9 El piso que falta en Die Rise"), ("p08", "#8 Lo que esconde Town"),
       ("p07", "#7 La casa del doctor Monty"), ("p06", "#6 El prisionero de TranZit"), ("p05", "#5 Las cabezas de los gigantes de Origins"),
       ("p04", "#4 La torre de Gorod Krovi"), ("p03", "#3 El cuarto tapiado de Five"), ("p02", "#2 El que flota afuera de Kino"),
       ("p01", "#1 Las celdas que nadie abre"), ("cierre", "Expediente cerrado")]
CAP_EN = ["The cell you could never open", "#20 Five's filing cabinets", "#19 The Nuketown mailboxes", "#18 Buried's secret doors",
          "#17 The rooms around Kino der Toten", "#16 Der Eisendrache's twin room", "#15 The Nuketown sky", "#14 The Zetsubou No Shima boss",
          "#13 The Verrückt arsenal", "#12 The Der Riese teddy bear", "#11 The Shadows of Evil worms", "#10 Moon's Earth",
          "#9 Die Rise's missing floor", "#8 What Town is hiding", "#7 Dr. Monty's house", "#6 The TranZit prisoner",
          "#5 The Origins giant robot heads", "#4 The Gorod Krovi tower", "#3 Five's sealed room", "#2 The one floating outside Kino",
          "#1 The cells nobody opens", "Case closed"]


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
caps_en = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for (k, _), n in zip(CAP, CAP_EN))
F = json.load(open("fuentes.json", encoding="utf-8"))
EXTRA_FX = ["LRlChbJCFf0", "ogQyYitlg6g"]   # audios de las citas
ANT = "rx8hj-RmKG8"   # cod_perturbadores
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
for v in EXTRA_FX:
    if v not in vids:
        vids.append(v)
desc = ("En una celda de Mob of the Dead hay una cabeza en el lavabo, y nunca pudiste entrar. Los 20 lugares PROHIBIDOS de los Zombies de Call of Duty: "
        "los cuartos que el juego construyó y no te dejó pisar. Los archiveros de Five, los buzones de Nuketown, las puertas secretas de Buried, "
        "los cuartos que flotan alrededor de Kino der Toten, el cuarto gemelo de Der Eisendrache, las ventajas en el cielo, el jefe de Zetsubou, "
        "las armas bajo Verrückt, el osito de Der Riese y la contraseña de Richtofen, los gusanos de Shadows of Evil, la Tierra plana de Moon, "
        "el piso invisible de Die Rise, el TranZit que esconde Town, la casa de Monty, Avogadro, las cabezas de Origins, "
        "la torre de Gorod Krovi, el retrato de Dempsey y el zombi sin cabeza de Kino."
        "\n\nEl Expediente 141 va por los 2000. Si te gustó, suscríbete y deja tu número en los comentarios."
        "\n\n¿A cuál te habrías metido? Escríbelo: todos los comentarios se leen y los mejores salen en el siguiente expediente."
        "\n\nLos 20 misterios de los Zombies que NADIE ha resuelto: https://youtu.be/oQZD_IQVgAI"
        "\nLos 20 secretos más PERTURBADORES de los Zombies: https://youtu.be/{ANT}"
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty (Five, Nuketown, Buried, Kino der Toten, Der Eisendrache, Zetsubou No Shima, Verrückt, Der Riese, "
        "Shadows of Evil, Moon, Die Rise, TranZit, Revelations, Avogadro, Origins, Gorod Krovi, Mob of the Dead) — https://callofduty.fandom.com · "
        "exploraciones fuera del mapa de los creadores enlazados abajo.\n"
        "Audio y gameplay del juego: Treyarch / Activision.\n\n"
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies (Kevin Sherwood, Brian Tuey, Treyarch).\n\n"
        "GAMEPLAY DE: {GP} y más creadores. Gracias a todos.\n\n#callofduty #zombies #eastereggs").replace("{ANT}", ANT)
desc_en = ("There's a head in the sink of a Mob of the Dead cell, and you were never allowed in. The 20 FORBIDDEN places in Call of Duty Zombies: "
           "the rooms the game built and never let you walk into. Five's filing cabinets, the Nuketown mailboxes, Buried's secret doors, the rooms floating "
           "around Kino der Toten, Der Eisendrache's twin room, the perks in the sky, the Zetsubou boss, the guns under Verrückt, the Der Riese teddy bear "
           "and Richtofen's password, the Shadows of Evil worms, Moon's flat Earth, Die Rise's invisible floor, the TranZit hiding behind Town, "
           "Monty's house, Avogadro, the Origins robot heads, the Gorod Krovi tower, Dempsey's sealed portrait and Kino's headless zombie."
           "\n\nWhich one would you have walked into? Tell us in the comments."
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
Y = {"titulo": "Los 20 lugares PROHIBIDOS de los Zombies de CoD",
     "titulos_alternativos": ["20 lugares PROHIBIDOS de los Zombies de CoD", "Zombies de CoD: 20 lugares donde NUNCA entraste"],
     "descripcion": desc,
     "etiquetas": ["call of duty zombies", "zombies cod", "fuera del mapa zombies", "lugares prohibidos zombies", "secretos zombies", "mob of the dead",
                   "kino der toten", "der riese", "tranzit", "gorod krovi", "origins zombies", "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg",
     "idiomas": {"en": {"titulo": "The 20 FORBIDDEN Places in Call of Duty Zombies", "descripcion": desc_en,
                        "miniatura": "salida/miniatura_en.jpg"}},
     "pantalla_final": "oQZD_IQVgAI",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
import _idiomas_yt
Y["idiomas"].update(_idiomas_yt.bloque(["0:00" if k == "intro" else mmss(t0[k]) for k, _ in CAP]))
Y["idiomas"]["en-US"] = dict(Y["idiomas"]["en"])
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
