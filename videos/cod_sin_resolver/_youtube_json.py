# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_sin_resolver (copia de cod_mitos_zombies, 17-dic-2026) (capítulos del timeline real, créditos de fuentes.json y de audio/ost/_catalogo.txt)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: float(e["t0"]) + float(e.get("pre", 0)) for e in T["escenas"]}
CAP = [("intro", "Expediente 141: el robot que nadie derribó"), ("p20", "#20 El zombi verde de Black Ops 7"),
       ("p19", "#19 Las pantallas 847.01 de Five"), ("p18", "#18 El panel vacío de The Final Reich"),
       ("p17", "#17 El proyector de Kino en Revelations"), ("p16", "#16 La moneda de Blood of the Dead"),
       ("p15", "#15 El noir de Shadows of Evil"), ("p14", "#14 La máquina de Pruebas de Cold War"),
       ("p13", "#13 Los dos Easter eggs de Infinite Warfare"), ("p12", "#12 La estantería rota"),
       ("p11", "#11 Tesla y Bloodthirst"), ("p10", "#10 Las pistas de Der Eisendrache"), ("p09", "#9 Los locutores de Revelations"),
       ("p08", "#8 La torre de las bobinas"), ("p07", "#7 La mujer de ceniza"), ("p06", "#6 Los dibujos de Arlington"),
       ("p05", "#5 Arthur de Buried"), ("p04", "#4 Shangri-La y el Grupo 935"), ("p03", "#3 Los susurros de la puerta de Kino"),
       ("p02", "#2 El canto de la grieta de Moon"), ("p01", "#1 El cuarto robot de Origins"), ("cierre", "Expediente abierto")]
CAP_EN = ["Case File 141: the robot nobody brought down", "#20 Black Ops 7's green zombie", "#19 Five's 847.01 screens",
          "#18 The Final Reich's empty panel", "#17 Kino's projector in Revelations", "#16 The Blood of the Dead coin",
          "#15 Shadows of Evil's noir", "#14 Cold War's Trials machine", "#13 Infinite Warfare's two Easter eggs",
          "#12 The broken shelf", "#11 Tesla and Bloodthirst", "#10 Der Eisendrache's clues", "#9 Revelations' announcers",
          "#8 The coil tower", "#7 The ash woman", "#6 Arlington's drawings", "#5 Arthur in Buried", "#4 Shangri-La and Group 935",
          "#3 Whispers behind Kino's door", "#2 The song in Moon's crack", "#1 Origins' fourth robot", "Case still open"]

def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
caps_en = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for (k, _), n in zip(CAP, CAP_EN))
F = json.load(open("fuentes.json", encoding="utf-8"))
EXTRA_FX = ["WqIxO8-dzhg", "0Ih1NmNLn7M"]   # citas de audio (p03 Kino, p02 Moon) y el robot de Origins
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
# 3-dic (revisar-antes-de-render #61): fuentes de los FX tipo video y de las ventanas de clip real (no están en fuentes.json)
for v in EXTRA_FX:
    if v not in vids:
        vids.append(v)
desc = ("En Origins hay tres robots gigantes caminando. Y un cuarto, tirado fuera del mapa. Nadie sabe quién lo derribó. "
        "Los 20 misterios de los Zombies de Call of Duty que NADIE ha resuelto: las pantallas 847.01 de Five, la moneda de Blood of the Dead, "
        "la máquina de Pruebas de Cold War, la mujer de ceniza de Black Ops 7, los dibujos de Arlington, Arthur de Buried, "
        "los susurros detrás de la puerta de Kino, el canto de la grieta de Moon y el cuarto robot de Origins. "
        "Ni la comunidad ni los desarrolladores los han cerrado."
        "\n\nEl Expediente 141 va por la monetización: faltan unos 470 suscriptores para llegar a los 1000. Si te gustó, suscríbete y deja tu número en los comentarios."
        "\n\n¿Tienes una teoría para alguno? Escríbela: todos los comentarios se leen y las mejores salen en el siguiente expediente."
        "\n\nLos 20 efectos Mandela de los Zombies: https://youtu.be/2IMKj6fClXM"
        "\nLos 20 MITOS de los Zombies: https://youtu.be/KG1vEAJ9RE8"
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty: Five, The Final Reich, Revelations, Blood of the Dead, Shadows of Evil, Der Eisendrache, "
        "Buried, Shangri-La, Kino der Toten, Moon, Origins, Tag der Toten y Black Ops 7 Zombies — https://callofduty.fandom.com\n"
        "Investigaciones de la comunidad sobre cada misterio.\nAudio y gameplay del juego: Treyarch / Activision.\n\n"
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies (Kevin Sherwood, Jack Wall, Brian Tuey, Treyarch): «Archangel», «115», "
        "«Snakeskin Boots», «Echoes of the Damned», «Carrion», «Dead Again», «The Gift», «Where Are We Going», «Always Running», "
        "«Pareidolia», «Coming Home» y más.\n\n"
        "GAMEPLAY DE: {GP} y más creadores. Gracias a todos.\n\n#callofduty #zombies #misterios")
desc_en = ("In Origins there are three giant robots walking. And a fourth one, lying outside the map. Nobody knows who brought it down. "
           "The 20 Call of Duty Zombies mysteries NOBODY has solved: Five's 847.01 screens, the Blood of the Dead coin, "
           "Cold War's Trials machine, Black Ops 7's ash woman, Arlington's drawings, Arthur in Buried, the whispers behind Kino's door, "
           "the song in Moon's crack and Origins' fourth robot."
           "\n\nGot a theory for any of them? Tell us in the comments."
           "\n\n20 Mandela effects of Zombies: https://youtu.be/2IMKj6fClXM"
           "\n\nCHAPTERS\n" + caps_en +
           "\n\nSOURCES:\nCall of Duty Wiki — https://callofduty.fandom.com\nGame audio and gameplay: Treyarch / Activision.\n"
           "MUSIC: official Call of Duty Zombies soundtracks.\n\n#callofduty #zombies #mysteries")
# YouTube: descripción ≤ 5000 (cuenta bytes; 19-nov-2026 una de 5123 la rechazó la API): enlaces hasta 4900 bytes
_n = len(vids)
while len(desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n])).encode("utf-8")) > 4900:
    _n -= 1
desc = desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n]))
srt = sorted(glob.glob("salida/*.srt"))
Y = {"titulo": "Los 20 misterios de los Zombies que NADIE ha resuelto",
     "titulos_alternativos": ["20 misterios de CoD Zombies que NADIE ha resuelto", "Zombies: 20 MISTERIOS que siguen sin resolver"],
     "descripcion": desc,
     "etiquetas": ["call of duty zombies", "misterios de zombies", "misterios sin resolver", "origins", "kino der toten", "moon",
                   "five", "shadows of evil", "der eisendrache", "buried", "black ops 7 zombies", "call of duty en español", "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg",
     "idiomas": {"en": {"titulo": "20 Call of Duty Zombies Mysteries NOBODY Has Solved", "descripcion": desc_en,
                        "miniatura": "salida/miniatura_en.jpg"}},
     "pantalla_final": "2IMKj6fClXM",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
