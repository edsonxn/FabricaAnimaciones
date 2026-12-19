# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_cambios_zombies (18-dic-2026; plantilla de cod_sin_resolver): capítulos del timeline real,
créditos de fuentes.json y de audio/ost/_catalogo.txt. Sin Overgear (la voz no lo nombra, §R80 no aplica)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: float(e["t0"]) + float(e.get("pre", 0)) for e in T["escenas"]}
CAP = [("intro", "Expediente 141: el meteorito que cambió de color"), ("p20", "#20 El letrero del Pack-a-Punch"),
       ("p19", "#19 El Thompson de 1500 que costaba 1200"), ("p18", "#18 El mono del iPhone"),
       ("p17", "#17 La Springfield que se volvió Kar98k"), ("p16", "#16 El reloj de los potenciadores"),
       ("p15", "#15 Deadshot más barata en PC"), ("p14", "#14 Las neveras de Die Rise"),
       ("p13", "#13 El Nacht que se quedó callado"), ("p12", "#12 Adiós a la PhD Flopper"),
       ("p11", "#11 Los Zombies de la Wii"), ("p10", "#10 Alcatraz sin puente"), ("p09", "#9 Der Riese con nieve"),
       ("p08", "#8 Moon en solitario"), ("p07", "#7 Perros en el Pentágono"), ("p06", "#6 Call of the Dead sin actores"),
       ("p05", "#5 La Wunderwaffe que te robaba el Jugger-Nog"), ("p04", "#4 El Kino del iPhone"),
       ("p03", "#3 El meteorito rojo que se volvió azul"), ("p02", "#2 Los Zombies del Nintendo DS"),
       ("p01", "#1 El nombre del modo"), ("cierre", "Expediente cerrado")]
CAP_EN = ["Case File 141: the meteor that changed color", "#20 The Pack-a-Punch sign", "#19 The Thompson listed at 1500 that cost 1200",
          "#18 The iPhone monkey", "#17 The Springfield that became a Kar98k", "#16 The power-up timer",
          "#15 Cheaper Deadshot on PC", "#14 Die Rise's fridges", "#13 The Nacht that went silent", "#12 Goodbye PhD Flopper",
          "#11 Zombies on the Wii", "#10 Alcatraz without the bridge", "#9 Der Riese with snow", "#8 Moon solo",
          "#7 Hellhounds in the Pentagon", "#6 Call of the Dead without the actors", "#5 The Wunderwaffe that stole your Juggernog",
          "#4 Kino on iPhone", "#3 The red meteor that turned blue", "#2 Zombies on the Nintendo DS", "#1 The mode's name",
          "Case closed"]


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
caps_en = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for (k, _), n in zip(CAP, CAP_EN))
F = json.load(open("fuentes.json", encoding="utf-8"))
EXTRA_FX = ["szhGQHMCNXk", "WuBtePfkduc"]   # cita de audio de p13 (Nacht de Black Ops) y el Nacht de Black Ops 3
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
for v in EXTRA_FX:
    if v not in vids:
        vids.append(v)
desc = ("Fuera de Shi No Numa hay un meteorito gigante. En 2009 era rojo. Hoy es azul. Y nadie te avisó. "
        "Los 20 CAMBIOS de los Zombies de Call of Duty que nadie notó, porque solo jugaste una de las dos versiones: "
        "el letrero del Pack-a-Punch, el Thompson que marcaba 1500 y cobraba 1200, el mono del iPhone, la Springfield que se volvió Kar98k, "
        "las neveras de Die Rise, el Nacht que se quedó mudo en Black Ops 3, Der Riese con nieve, Alcatraz sin puente, "
        "los perros del Pentágono, la Wunderwaffe que te robaba el Jugger-Nog, los Zombies del Nintendo DS y el nombre que el modo perdió."
        "\n\nEl Expediente 141 va por la monetización: faltan unos 420 suscriptores para llegar a los 1000. Si te gustó, suscríbete y deja tu número en los comentarios."
        "\n\n¿Notaste otro cambio entre versiones? Escríbelo: todos los comentarios se leen y los mejores salen en el siguiente expediente."
        "\n\nLos 20 efectos Mandela de los Zombies: https://youtu.be/2IMKj6fClXM"
        "\nLos 20 misterios de los Zombies que NADIE ha resuelto: https://youtu.be/oQZD_IQVgAI"
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty: Nacht der Untoten, Verrückt, Shi No Numa, Der Riese, Kino der Toten, Five, Zombies Chronicles, "
        "Classified, Blood of the Dead, The Giant, Moon, Call of the Dead, Die Rise, Pack-a-Punch Machine, Wunderwaffe DG-2, Thundergun, "
        "Deadshot Daiquiri, PhD Flopper, Call of Duty: Zombies (iOS), Call of Duty: Black Ops Zombies y Call of Duty: Black Ops (Nintendo DS) "
        "— https://callofduty.fandom.com\nAudio y gameplay del juego: Treyarch / Activision / n-Space.\n\n"
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies (Kevin Sherwood, Brian Tuey, Treyarch): «Archangel», «Damned», «115», "
        "«No One There», «Echoes of the Damned», «Carrion», «Coming Home», «Where Are We Going», «Dead Again», «The Gift», "
        "«Always Running», «Snakeskin Boots», «Pareidolia», «Damned 8» y «Dead Fragment».\n\n"
        "GAMEPLAY DE: {GP} y más creadores. Gracias a todos.\n\n#callofduty #zombies #cambios")
desc_en = ("Outside Shi No Numa there is a giant meteor. In 2009 it was red. Today it's blue. And nobody told you. "
           "The 20 Call of Duty Zombies CHANGES nobody noticed, because you only played one of the two versions: the Pack-a-Punch sign, "
           "the Thompson listed at 1500 that cost 1200, the iPhone monkey, the Springfield that became a Kar98k, Die Rise's fridges, "
           "the Nacht that went silent in Black Ops III, Der Riese with snow, Alcatraz without the bridge, the Pentagon hellhounds, "
           "the Wunderwaffe that stole your Juggernog, Zombies on the Nintendo DS and the name the mode lost."
           "\n\nSpotted another change between versions? Tell us in the comments."
           "\n\n20 Mandela effects of Zombies: https://youtu.be/2IMKj6fClXM"
           "\n\nCHAPTERS\n" + caps_en +
           "\n\nSOURCES:\nCall of Duty Wiki — https://callofduty.fandom.com\nGame audio and gameplay: Treyarch / Activision / n-Space.\n"
           "MUSIC: official Call of Duty Zombies soundtracks.\n\n#callofduty #zombies #changes")
# YouTube: descripción ≤ 5000 (cuenta bytes; 19-nov-2026 una de 5123 la rechazó la API): enlaces hasta 4900 bytes
_n = len(vids)
while len(desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n])).encode("utf-8")) > 4900:
    _n -= 1
desc = desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n]))
srt = sorted(glob.glob("salida/*.srt"))
Y = {"titulo": "Los 20 CAMBIOS de los Zombies de Call of Duty",
     "titulos_alternativos": ["20 CAMBIOS de CoD Zombies que nadie notó", "Zombies: 20 CAMBIOS entre versiones que no viste"],
     "descripcion": desc,
     "etiquetas": ["call of duty zombies", "cambios zombies", "zombies chronicles", "nacht der untoten", "der riese", "the giant",
                   "shi no numa", "kino der toten", "die rise", "moon", "black ops zombies", "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "miniatura/miniatura_es.jpg",
     "idiomas": {"en": {"titulo": "20 Call of Duty Zombies CHANGES Nobody Noticed", "descripcion": desc_en,
                        "miniatura": "miniatura/miniatura_en.jpg"}},
     "pantalla_final": "2IMKj6fClXM",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
