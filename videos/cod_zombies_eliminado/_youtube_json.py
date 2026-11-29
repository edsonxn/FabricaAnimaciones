# -*- coding: utf-8 -*-
"""Genera youtube.json de cod_zombies_eliminado (capítulos del timeline real, créditos de fuentes.json y de audio/ost/_catalogo.txt)."""
import glob
import json
import os

T = json.load(open("timeline.json", encoding="utf-8"))
t0 = {e["id"]: e["t0"] + e.get("pre", 0) for e in T["escenas"]}
CAP = [("intro", "Expediente 141: lo que nunca llegaste a ver"), ("p20", "#20 La Amm-O-Matic"), ("p19", "#19 El jingle de Juggernog"),
       ("p18", "#18 Sabertooth"), ("p17", "#17 La Fire Sale de Samantha"), ("p16", "#16 Los jefes de Blackout"),
       ("p15", "#15 El cohete de Revelations"), ("p14", "#14 Perros infernales en Five"), ("p13", "#13 Monty y el Hombre Sombra"),
       ("p12", "#12 El Ingeniero"), ("p11", "#11 Tessie contra la pirámide"), ("p10", "#10 El modo de defensa de torres"),
       ("p09", "#9 El TranZit original"), ("p08", "#8 Mob of the Dead completo"), ("p07", "#7 Zombies en Modern Warfare 2019"),
       ("p06", "#6 Las habitaciones cerradas de BO4"), ("p05", "#5 zm_blue"), ("p04", "#4 Operation Requiem"), ("p03", "#3 París"),
       ("p02", "#2 El Origins original"), ("p01", "#1 El DLC 5 de Black Ops 2"), ("cierre", "Expediente cerrado")]


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


caps = "\n".join(f"{'0:00' if k == 'intro' else mmss(t0[k])} {n}" for k, n in CAP)
F = json.load(open("fuentes.json", encoding="utf-8"))
vids = []
for k in sorted(F):
    v = F[k].get("video") if isinstance(F[k], dict) else None
    if v and v not in vids:
        vids.append(v)
gameplay = "{GP}"
desc = ("Un pack de mapas entero de Black Ops 2 que se canceló, París con la Torre Eiffel, un modo de defensa de torres escondido "
        "en el disco 16 años, perros infernales en el Pentágono y la Fire Sale con la voz de Samantha. 20 cosas que Treyarch quitó de "
        "los Zombies de Call of Duty y que solo encontraron los mineros de datos, las builds filtradas y los propios desarrolladores, "
        "con el clip y el archivo en pantalla.\n\n¿Cuál te habría gustado jugar? Escríbelo: los mejores comentarios salen en el "
        "siguiente expediente."
        "\n\nCAPÍTULOS\n" + caps +
        "\n\nFUENTES:\nWiki de Call of Duty: páginas de contenido cortado de World at War, Black Ops, Black Ops II, Black Ops III, "
        "Black Ops 4, Cold War, Modern Warfare 2019 y Black Ops 7, y fichas de Amm-O-Matic, Juggernog, Sabertooth, Hellhound, "
        "Wunderwaffe DG-2, Engineer Zombie, Map Pack 4, Moon y Der Riese — https://callofduty.fandom.com\n"
        "Código de Black Ops 4 (playlists.json, zm_orange) — https://github.com/ate47/bo4-source\n"
        "GameSpot, making of de TranZit (xkmCnZE5hHI); un desarrollador de Treyarch en directo sobre Ashes of the Damned (Twitch); Jason Blundell "
        "sobre el pack de París (entrevista, vía JohnyJ25).\n\n"
        "MÚSICA: bandas sonoras oficiales de Call of Duty Zombies: Kevin Sherwood («Beauty of Annihilation», «Pareidolia», «Archangel», "
        "«Where Are We Going», «Carrion», «Lullaby for a Deadman», «Always Running», «Evencry») y Brian Tuey («Damned 3»). Audio del "
        "juego: Treyarch / Activision.\n\n"
        "GAMEPLAY DE: " + gameplay + " y más creadores. Gracias a todos.\n\n#callofduty #zombies #blackops2")
# YouTube: descripción ≤ 5000 (cuenta bytes; 19-nov-2026 la de Turbo dio 5123 y la API la rechazó): enlaces hasta 4900 bytes
_n = len(vids)
while len(desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n])).encode("utf-8")) > 4900:
    _n -= 1
desc = desc.replace("{GP}", " · ".join("https://youtu.be/" + v for v in vids[:_n]))
srt = sorted(glob.glob("salida/*.srt"))
Y = {"titulo": "Las 20 cosas ELIMINADAS de los Zombies de Call of Duty",
     "titulos_alternativos": ["20 cosas que BORRARON de los Zombies de Call of Duty", "Lo que Treyarch QUITÓ de los Zombies: 20 cosas"],
     "descripcion": desc,
     "etiquetas": ["call of duty zombies", "contenido eliminado", "cut content", "zombies eliminado", "black ops 2 dlc 5", "paris zombies",
                   "origins", "tranzit", "mob of the dead", "der riese", "five", "kino der toten", "zm_blue", "call of duty en español",
                   "expediente 141"],
     "categoria": 20, "idioma": "es", "idioma_audio": "es", "miniatura": "salida/miniatura.jpg",
     "subtitulos": srt[0].replace(os.sep, "/") if srt else None}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(desc), "caracteres,", len(desc.encode("utf-8")), "bytes;", _n, "de", len(vids), "videos de gameplay enlazados; srt:", Y["subtitulos"])
print(caps)
