# -*- coding: utf-8 -*-
"""Clips PROPIOS (gameplay del dueño del canal, OBS) a medios/scene-NNN.mp4, sin audio (el audio va en las PISTAS g_* de efectos.py).
1) Beat del `post` de cada escena de gameplay: el recorte se ALINEA para que el segundo `a` del bloque (guion.GAMEPLAY) caiga justo
   donde arranca su PISTA (fin de la última frase de la escena + 0,15 s): imagen y voces de los NPC van juntas.
2) Beats de narración (RELLENO): tramos de las grabaciones que NO usa ningún bloque, en orden y sin repetir; la tienda con la 1.ª
   grabación, lo de afuera con la 2.ª/3.ª. Historia, «cómo funciona», futuro y cierre = clips de YouTube (busquedas.json).
Correr ANTES de `bajar` (bajar salta los medios que ya existen).
  python _obs.py          (escribe y lista)        python _obs.py --ver    (solo lista)
"""
import json
import os
import subprocess
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
import guion  # noqa: E402

FF = r"C:\ffmpeg\bin\ffmpeg.exe"
LARGO = {"OBS": 339.6, "OBS2": 139.6, "OBS3": 539.3}
EVITAR = {"OBS": [(0, 17.0), (332.6, 339.6)],              # menú/carga al empezar · negro al final
          "OBS2": [(0, 11.0), (22.5, 33.0)],                 # carga al empezar y al salir de la tienda
          "OBS3": [(368.0, 396.5), (515.0, 539.3)]}          # el «imbécil» (subtítulos del juego) · mirando un tronco
PISTA_DESFASE = 0.15                     # efectos.py: PISTA en=(última frase|fin, .15)
# escenas cuyos beats de narración van con gameplay propio, y de qué grabaciones sale el relleno (en ese orden)
RELLENO = {
    "intro": ("OBS",), "tienda": ("OBS",), "queso": ("OBS",), "grupo": ("OBS",), "grupo2": ("OBS", "OBS3"), "cr1": ("OBS", "OBS3"),
    "velocidad": ("OBS", "OBS3"), "medida": ("OBS", "OBS3"), "costo": ("OBS", "OBS3"), "saldo": ("OBS", "OBS3"), "cr2": ("OBS", "OBS3"),
    "recarga": ("OBS2",), "cambio": ("OBS2", "OBS3"), "rapido1": ("OBS3",), "rapido2": ("OBS3",), "rapido3": ("OBS3",),
    "rapido4": ("OBS3",), "rapido5": ("OBS3",), "compartir": ("OBS3",),
}
INICIO = {"OBS": 3.0, "OBS2": 3.0, "OBS3": 3.0}   # los primeros segundos de OBS = cambio de ventana


def libres(src, usados=()):
    """Tramos [a, b) de una grabación que no usan los clips de POST (con su entrada y salida) ni EVITAR."""
    ocup = sorted([(s - .5, s + d + .5) for k, s, d in usados if k == src] + EVITAR.get(src, []))
    out, t = [], INICIO[src]
    for a, b in ocup:
        if a - t > 2.0:
            out.append([t, a])
        t = max(t, b)
    if LARGO[src] - t > 2.0:
        out.append([t, LARGO[src]])
    return out


def plan():
    beats = json.load(open("beats.json", encoding="utf-8"))
    tl = json.load(open("timeline.json", encoding="utf-8"))
    esc_de = lambda b: next(e for e in tl["escenas"] if e["t0"] - .01 <= b["t0"] < e["t1"])  # noqa: E731
    GP = {e["id"]: e["gp"] for e in guion.ESCENAS if e.get("gp")}   # escena -> bloque de GAMEPLAY de su post
    post, resto = {}, []
    for b in beats:                                  # 1) beats del post, alineados con su PISTA
        e = esc_de(b)
        dur = b["t1"] - b["t0"]
        gp = GP.get(e["id"])
        p0 = e["fin_voz"] + PISTA_DESFASE
        if gp and b["t1"] > p0 + .2:
            src, a, _ = guion.bloque(gp)
            s = a - (p0 - b["t0"])
            k = next(k for k, v in guion.FUENTE.items() if v == src)
            assert 0 <= s and s + dur <= LARGO[k], (b["id"], s, dur)
            post[b["id"]] = (b["id"], e["id"] + ":" + gp, k, s, dur, "POST")
        else:
            resto.append((b, e, dur))
    usados = [(k, s, d) for _, _, k, s, d, _ in post.values()]
    pool = {k: libres(k, usados) for k in LARGO}
    for b, e, dur in resto:                          # 2) relleno: lo que no usa ningún post, en orden y sin repetir
        for k in RELLENO.get(e["id"], ()):
            segs = pool[k]
            while segs and segs[0][1] - segs[0][0] < dur + .2:
                segs.pop(0)
            if segs:
                s = segs[0][0]
                segs[0][0] = s + dur + .5
                post[b["id"]] = (b["id"], e["id"], k, s, dur, "relleno")
                break
        else:
            if e["id"] in RELLENO:
                print(f"  {b['id']} {e['id']}: SIN tramo libre (irá a YouTube)")
    return [post[k] for k in sorted(post)]


def main(escribir=True):
    os.makedirs("medios", exist_ok=True)
    for bid, e, k, s, dur, tipo in plan():
        print(f"{bid} {e:20s} {tipo:7s} {k:4s} {s:6.1f}-{s + dur:6.1f} ({dur:4.1f} s)")
        if escribir:
            subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{s:.3f}", "-i", guion.FUENTE[k], "-t", f"{dur:.3f}",
                            "-vf", "scale=1920:1080,fps=30", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
                            os.path.join("medios", bid + ".mp4")], check=True)
    json.dump({bid: dict(escena=e, grabacion=k, desde=round(s, 2), dur=round(dur, 2), tipo=tipo) for bid, e, k, s, dur, tipo in plan()},
              open("_obs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(escribir="--ver" not in sys.argv)
