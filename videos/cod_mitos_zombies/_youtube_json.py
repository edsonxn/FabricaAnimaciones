# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_mitos_zombies (capítulos del timeline real, créditos de fuentes.json y de audio/ost/_catalogo.txt)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: float(e["t0"]) + float(e.get("pre", 0)) for e in T["escenas"]}
CAP = [("intro", "Expediente 141: la salida secreta de Kino"), ("p20", "#20 La Time Bomb de Buried"), ("p19", "#19 El cerdo de Five"),
       ("p18", "#18 El mono en la ventana"), ("p17", "#17 La nevera de la granja"), ("p16", "#16 La ruta B del autobús"),
       ("p15", "#15 La risa de Buried"), ("p14", "#14 Double Tap"), ("p13", "#13 Deadshot Daiquiri"),
       ("p12", "#12 Guardar el Max Ammo"), ("p11", "#11 La escalera de Kino"), ("p10", "#10 PhD Flopper en Die Rise"),
       ("p09", "#9 FEAR TEDDY"), ("p08", "#8 Las armas fantasma de Der Riese"), ("p07", "#7 La Olympia que da Ray Gun"),
       ("p06", "#6 Los rituales de la caja"), ("p05", "#5 El perro de la Luna"), ("p04", "#4 El búnker de Nuketown"),
       ("p03", "#3 Los teléfonos de Ascension"), ("p02", "#2 La salida secreta de Kino"), ("p01", "#1 La ronda 163"),
       ("cierre", "Expediente cerrado")]
CAP_EN = ["Case File 141: Kino's secret exit", "#20 Buried's Time Bomb", "#19 The pig in Five", "#18 Monkey in the window",
          "#17 The farm fridge", "#16 Bus route B", "#15 The Buried laugh", "#14 Double Tap", "#13 Deadshot Daiquiri",
          "#12 Saving the Max Ammo", "#11 Kino's ladder", "#10 PhD Flopper in Die Rise", "#9 FEAR TEDDY",
          "#8 Der Riese's ghost weapons", "#7 The Olympia that gives a Ray Gun", "#6 Mystery Box rituals", "#5 The Moon dog",
          "#4 The Nuketown bunker", "#3 Ascension's phones", "#2 Kino's secret exit", "#1 Round 163", "Case closed"]

def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
caps_en = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for (k, _), n in zip(CAP, CAP_EN))
F = json.load(open("fuentes.json", encoding="utf-8"))
EXTRA_FX = ["6twqOolwhTA", "LOoNFYwVAnY", "WqBt9aS9zJY"]   # citas de audio y pruebas de la risa (p15)
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
# 3-dic (revisar-antes-de-render #61): fuentes de los FX tipo video y de las ventanas de clip real (no están en fuentes.json)
for v in EXTRA_FX:
    if v not in vids:
        vids.append(v)
desc = ("En 2011, más de cinco millones de personas vieron cómo «escapar» de Kino der Toten en la ronda 50. Hoy ves cómo terminaba. "
        "Los 20 MITOS de los Zombies de Call of Duty que todos nos creímos: la Time Bomb de Buried, el cerdo de Five, la nevera de la granja, "
        "la Olympia que daba Ray Gun, el perro de la Luna, el búnker de Nuketown, los teléfonos de Ascension y la ronda 163. "
        "Unos eran mentira. Otros, para sorpresa de todos, eran verdad."
        "\n\nEl Expediente 141 va por la monetización: faltan unos 580 suscriptores para llegar a los 1000. Si te gustó, suscríbete y deja tu número en los comentarios."
        "\n\n¿Cuál te creíste tú? Escríbelo: todos los comentarios se leen y los mejores salen en el siguiente expediente."
        "\n\nLos 20 efectos Mandela de los Zombies: https://youtu.be/2IMKj6fClXM"
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty: Time Bomb, Weapon Locker, Bus, Double Tap Root Beer, Deadshot Daiquiri, Power-Ups, Mystery Box, "
        "Olympia, Nuketown Zombies, Alpha Omega, Ascension, Exfil y rondas altas — https://callofduty.fandom.com\n"
        "Pruebas de la comunidad (myth busting) sobre cada mito.\nAudio y gameplay del juego: Treyarch / Activision.\n\n"
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies de Kevin Sherwood: «Alone», «Remember Us», «I Am the Well», "
        "«Shockwave», «Drowning», «Falling To Pieces» y «Damned 100ae».\n\n"
        "GAMEPLAY DE: {GP} y más creadores. Gracias a todos.\n\n#callofduty #zombies #mitos")
desc_en = ("In 2011, more than five million people watched how to \"escape\" Kino der Toten at round 50. Today you see how it ended. "
           "The 20 MYTHS of Call of Duty Zombies we all believed: Buried's Time Bomb, the pig in Five, the farm fridge, "
           "the Olympia that gave a Ray Gun, the Moon dog, the Nuketown bunker, Ascension's phones and round 163. "
           "Some were lies. Others, to everyone's surprise, were true."
           "\n\nWhich one did you believe? Tell us in the comments."
           "\n\n20 Mandela effects of Zombies: https://youtu.be/2IMKj6fClXM"
           "\n\nCHAPTERS\n" + caps_en +
           "\n\nSOURCES:\nCall of Duty Wiki — https://callofduty.fandom.com\nGame audio and gameplay: Treyarch / Activision.\n"
           "MUSIC: official Call of Duty Zombies soundtracks by Kevin Sherwood.\n\n#callofduty #zombies #myths")
# YouTube: descripción ≤ 5000 (cuenta bytes; 19-nov-2026 una de 5123 la rechazó la API): enlaces hasta 4900 bytes
_n = len(vids)
while len(desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n])).encode("utf-8")) > 4900:
    _n -= 1
desc = desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n]))
srt = sorted(glob.glob("salida/*.srt"))
Y = {"titulo": "Los 20 MITOS de los Zombies de Call of Duty",
     "titulos_alternativos": ["20 MITOS de Call of Duty Zombies que te creíste", "Call of Duty Zombies: 20 MITOS que eran verdad"],
     "descripcion": desc,
     "etiquetas": ["call of duty zombies", "mitos de zombies", "mitos call of duty", "kino der toten", "buried", "tranzit",
                   "ascension", "moon", "nuketown zombies", "ronda 163", "black ops zombies", "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg",
     "idiomas": {"en": {"titulo": "20 MYTHS of Call of Duty Zombies We All Believed", "descripcion": desc_en,
                        "miniatura": "salida/miniatura_en.jpg"}},
     "pantalla_final": "2IMKj6fClXM",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
