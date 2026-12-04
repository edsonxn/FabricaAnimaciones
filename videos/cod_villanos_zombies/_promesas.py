# -*- coding: utf-8 -*-
"""Hoja de PROMESAS VISUALES de cod_villanos_zombies (regla 5-nov-2026): el cuadro del clip de cada beat EN EL MOMENTO en que la voz
dice la palabra -> previews/promesas_01.jpg y _02.jpg (la tabla de promesas.md lleva el mismo número). python _promesas.py
Las que cubre el Atlas o una animación nueva no van aquí: se miran en el MASTER (promesas.md lo dice)."""
import json
import os
import subprocess
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
P = [  # (beat, palabras de la voz, rótulo) — 3-dic-2026
    ("scene-006", "Lanzó un vial", "1 Zakhaev lanza el vial"), ("scene-010", "en un faro", "2 Romero en el faro"),
    ("scene-011", "ruge", "3 Brutus ruge"), ("scene-012", "están sus gafas", "4 gafas de Romero TdT"),
    ("scene-018", "Lennox lo ejecuta", "5 Lennox ejecuta a Oz"), ("scene-018", "Lilith lo remata", "6 Lilith lanzallamas"),
    ("scene-019", "miles de cápsulas", "7 capsulas clones Oz"), ("scene-021", "la Thundergun", "8 Thundergun"),
    ("scene-024", "su propia película", "9 la pelicula se traga a Wyler"), ("scene-025", "frasco de almas", "10 frasco de almas"),
    ("scene-027", "sus hijos se sueltan", "11 Straub y sus hijos"), ("scene-028", "se va riendo", "12 Straub se levanta"),
    ("scene-031", "mató a su gemelo", "13 Takeo y Takeshi"), ("scene-033", "clavó la espada", "14 espada en el cadaver"),
    ("scene-035", "Von List confiesa", "15 Von List intel"), ("scene-037", "Krafft le disparó", "16 Krafft dispara"),
    ("scene-044", "la destruyes en la azotea", "17 SAM azotea"), ("scene-045", "Se mira las manos", "18 se mira las manos"),
    ("scene-051", "la máquina de conversión", "19 Valentina maquina"), ("scene-055", "contra la Luna", "20 cohetes a la Luna"),
    ("scene-056", "hasta el impacto", "21 impacto Groph"), ("scene-058", "abrió la escotilla", "22 Modi escotilla"),
    ("scene-059", "se tragó el submarino", "23 P13 traga submarino"), ("scene-062", "Se transformó", "24 Pernell se transforma"),
    ("scene-068", "cámara criogénica", "25 Richtofen criogenico"), ("scene-068", "un cristal", "26 cristal baston fuego"),
    ("scene-070", "en una estatua", "27 Hombre Sombra estatua"), ("scene-075", "sombrero y sus gafas", "28 sombrero y gafas"),
    ("scene-077", "operador jugable", "29 Alcaide operador"), ("scene-082", "Monty lo devoró", "30 Monty devora a Maxis"),
    ("scene-084", "En las radios", "31 radios Zykov"), ("scene-087", "robot Uber Klaus", "32 fuga Uber Klaus"),
    ("scene-088", "el Gorgofex", "33 Gorgofex"), ("scene-092", "saltan al Éter", "34 Peck y Strauss al Eter"),
    ("scene-096", "apagó el proyector", "35 proyector / monitores"), ("scene-098", "Nikolai rompe", "36 Nikolai rompe la llave"),
    ("scene-099", "Monty cae", "37 Monty cae al Eter"), ("scene-100", "una bufanda roja", "38 Samantha bufanda roja"),
    ("scene-102", "solo queda la eme", "39 ficha SAM monograma"), ("scene-102", "una bola de nieve", "40 bola de nieve"),
    ("scene-103", "la casa de Monty", "41 casa de Monty en el globo"),
    # 3-dic, 2.ª revisión (material de los buscadores B y D)
    ("scene-032", "envenenó Mitsuhime", "42 Mitsuhime (ficha)"), ("scene-045", "dos gemelas", "43 las gemelas BO7"),
    ("scene-047", "decimos Verrückt", "44 Verruckt manicomio"), ("scene-060", "empleada del mes", "45 Modi empleada del mes"),
    ("scene-063", "lo encierran otra vez", "46 Avogadro encerrado"), ("scene-064", "la radio de Shi No Numa", "47 radio Shi No Numa"),
    ("scene-065", "el guardia de Mob", "48 Brutus sale de la oficina"), ("scene-068", "un Richtofen sale", "49 Richtofen sale"),
    ("scene-071", "La llave se rompió", "50 la Llave rota"),
]


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if c.isalnum() or c == " ").split()


def _palabras():
    t = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
    out = []
    for e in t["escenas"]:
        for f in e.get("frases", []):
            for w in f.get("words", []):
                for k in _n(w["w"]):
                    out.append((k, float(w["s"])))
    return out


def _cuando(pal, frase, t0, t1):
    q = _n(frase)
    for i in range(len(pal) - len(q) + 1):
        if [p[0] for p in pal[i:i + len(q)]] == q and t0 - .5 <= pal[i][1] <= t1 + .5:
            return pal[i][1]
    raise SystemExit(f"no encuentro «{frase}» en {t0:.1f}-{t1:.1f}")


def _dur(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


if __name__ == "__main__":
    # 3-dic (revisar-antes-de-render #1): el cuadro COMPUESTO (clip con su velocidad y recorte_por + toda la capa de FX) en el
    # segundo de la palabra + 0,4 s, como cuadros_fx; antes sacaba el clip crudo y no veía los FX de video ni el recorte.
    import sys
    os.chdir(AQUI)
    sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
    sys.path.insert(0, AQUI)
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    import secuencia_fx
    capa = secuencia_fx.cargar()
    S = capa.S
    fuente_txt = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 17)
    beats = {b["id"]: b for b in json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))}
    pal = _palabras()
    tmp = os.path.join(AQUI, "previews", "_prom")
    os.makedirs(tmp, exist_ok=True)
    fs = []
    for i, (b, frase, r) in enumerate(P):
        bt = beats[b]
        t = _cuando(pal, frase, bt["t0"] - 1.5, bt["t1"] + 1.5) + .4
        k = next((j for j, x in enumerate(capa.bs) if x["t0"] <= t < x["t1"]), len(capa.bs) - 1)
        bb = capa.bs[k]
        fu = S._fuente(bb, k, True, capa)
        f = capa.aplicar(capa.envolver(fu, bb).cuadro(t), t)
        if getattr(fu, "cap", None) is not None:
            fu.cap.release()
        im = Image.fromarray(cv2.cvtColor(cv2.resize(f, (384, 216), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB))
        d = ImageDraw.Draw(im, "RGBA")
        d.rectangle([0, 186, 384, 216], fill=(0, 0, 0, 180))
        d.text((6, 191), f"{t:.1f} {r}", font=fuente_txt, fill=(255, 255, 255))
        out = os.path.join(tmp, f"{i:02d}.jpg")
        im.save(out, quality=88)
        fs.append(out)
        print(f"{i + 1:2d} {t:7.2f} {bb['id']} {r}", flush=True)
    for h, grupo in enumerate((fs[:24], fs[24:]), 1):
        if not grupo:
            continue
        while len(grupo) % 6:
            grupo = grupo + [grupo[-1]]
        args = sum([["-i", f] for f in grupo], [])
        n = len(grupo)
        dst = os.path.join(AQUI, "previews", f"promesas_{h:02d}.jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args, "-filter_complex",
                        "".join(f"[{k}]" for k in range(n)) + f"xstack=inputs={n}:grid=6x{n // 6}", dst], check=True)
        print(dst, n)
