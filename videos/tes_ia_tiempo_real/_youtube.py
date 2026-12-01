# -*- coding: utf-8 -*-
"""Escribe youtube.json (calco de tes_pierdes_siempre/_youtube.py, 30-nov-2026): capítulos desde timeline + avisos, fuentes UESP de investigacion.md
y créditos de gameplay. YouTube mide BYTES (máx. 5 000)."""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding="utf-8")
t = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
fx = open(os.path.join(AQUI, "efectos.py"), encoding="utf-8").read()
nom = {"p" + n: f"#{n} {s}" for n, s in re.findall(r'aviso\("[^"]+", "?(\d+)"?, "([^"]+)"', fx)}
nom.update(intro="20 cosas que llevas años haciendo mal en Skyrim", cr1="Correo: ¿Skyrim al 99 %?", ag1="Gracias por comentar",
           cr2="Correo: ¿pura IA?", ag2="Gracias, veteranos de 2011", cr3="Correo: la voz triste",
           cierre="El top y cuántas hacías mal")
caps = []
for e in t["escenas"]:
    if e["id"] in ("campana",):
        continue
    s = int(round(e["t0"]))
    caps.append(f"{s // 60}:{s % 60:02d} {nom.get(e['id'], e['id'])}")
F = list(dict.fromkeys(u.rstrip(").,;»*`") for u in re.findall(  # sin plantillas tipo <Página>: YouTube rechaza < y >
r"https://\S+", open(os.path.join(AQUI, "investigacion.md"), encoding="utf-8").read())))
F = [u for u in F if "<" not in u and ">" not in u]
F = list(dict.fromkeys(u + ")" if u.count("(") > u.count(")") else u for u in F))   # Elocuencia_(Skyrim) perdía su «)» con el rstrip
cred =" · ".join(dict.fromkeys(v["canal"] for k, v in json.load(open(os.path.join(AQUI, "fuentes.json"), encoding="utf-8")).items()
                               if k.startswith("scene-") and isinstance(v, dict) and v.get("canal")))
N = "\n"
d = ("Llevas años durmiendo en cualquier saco, lanzando con las dos manos, bebiéndote tres pociones iguales y dándole tus mejores "
     "flechas a Lydia. Estas son las 20 cosas que llevas AÑOS haciendo MAL en Skyrim, sin mods y sin trucos: lo que el juego hace de "
     "verdad, con sus números, y cómo hacerlo bien. Del tendero sin oro a la piedra del amante, pasando por las habilidades "
     "legendarias, el tope de resistencia a la magia, el ataque furtivo con martillo y el golpe con escudo que le corta el grito a un "
     "dragón. Y el número uno te lo recomendamos nosotros: fe de erratas incluida." + N + N +
     "Gracias a @BaruchDeSpinoza-ik5td, @zack_6969, @dantemeira6720, @JackMarston9 y @a.warrior7l por comentar; "
     "y a @juliachm5295, @estebanxmoreno4127 y @Petrusco2 por el correo con críticas, que también leemos." + N + N +
     "CAPÍTULOS" + N + N.join(caps) + N + N +
     "¿Cuántas hacías mal? ¿Cuál te dolió más? Déjalo en los comentarios: leemos todos, los que nos felicitan y los que nos corrigen." + N + N +
     "¿Te gusta Fallout? Nuestro canal hermano RADIO YERMO es todo Fallout → https://www.youtube.com/@RadioYermo" + N + N +
     "FUENTES (cada dato, con su enlace):" + N + N.join(F) +
     N + "NOTA: el ranking es nuestro; los datos son del juego base en PC con todos los DLC (Dawnguard, Hearthfire y Dragonborn), sin el parche no oficial." + N + N +
     "VIDEO RECOMENDADO: Las 15 cosas de Skyrim que PIERDES para siempre → https://youtu.be/T61QyUVeabo" + N + N +
     "MÚSICA: The Elder Scrolls V: Skyrim, Dawnguard y Dragonborn (Jeremy Soule) — Bethesda Softworks / ZeniMax.")
pie = N + N + "#skyrim #elderscrolls #skyrimconsejos"
gp = "\n\nGAMEPLAY DE: " + cred + ". Gracias a todos los creadores."


def _cabe(d, gp, pie, tope=4850):
    b = lambda x: len(x.encode("utf-8"))
    cab, resto = d.split("FUENTES (cada dato, con su enlace):\n", 1)
    enl, cola = resto.split("\nNOTA:", 1)
    enl = enl.split("\n")
    junta = lambda: cab + "FUENTES (cada dato, con su enlace):\n" + "\n".join(enl) + "\nNOTA:" + cola
    while len(enl) > 30 and b(junta() + gp + pie) > tope:
        enl.pop()
    while b(junta() + gp + pie) > tope and " · " in gp:
        gp = gp.rsplit(" · ", 1)[0] + ". Gracias a todos los creadores."
        gp = gp.replace(". Gracias a todos los creadores.. Gracias", ". Gracias")
    while enl and b(junta() + gp + pie) > tope:
        enl.pop()
    return junta() + gp + pie


yt = dict(titulo="20 cosas que llevas AÑOS haciendo MAL en Skyrim",
          titulos_alternativos=["Llevas AÑOS haciendo MAL estas 20 cosas en Skyrim",
                                "20 ERRORES de Skyrim que cometes desde hace años"],
          descripcion=_cabe(d, gp, pie),
          etiquetas=["skyrim errores", "skyrim cosas que haces mal", "skyrim consejos", "skyrim trucos", "skyrim en español",
                     "piedra del amante", "habilidades legendarias", "golpe con escudo", "ataque furtivo", "skyrim alquimia",
                     "skyrim herreria", "skyrim secretos", "elder scrolls", "cronicas de tamriel"],
          categoria=20, idioma="es", idioma_audio="es", miniatura="salida/miniatura.jpg", subtitulos="salida/tes_haces_mal.srt")
json.dump(yt, open(os.path.join(AQUI, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(yt["descripcion"].encode("utf-8")), "bytes;", len(caps), "capítulos;", caps[1], caps[-2])
