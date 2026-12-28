# -*- coding: utf-8 -*-
"""mc_mobs_secretos · tiempos de las tomas Atlas amarrados a las PALABRAS de la voz (timeline.json de `fab.py tiempo`).
  w("p13_1", "phantom")          → segundo del VIDEO en que empieza esa palabra dentro de esa frase
  w("p13_1", "phantom", fin=True) → en que termina;  f("p13_1") → (t0, t1) de la frase
Todo en segundos del video; cada toma convierte a tiempo local con su inicio (tomas.py).
Sin timeline.json todavía → PROVISIONAL: duración de cada voz/final/<key>.wav (o 0,068 s por letra si falta), 0,35 s entre
frases, palabras repartidas por letras. Sirve para dirigir y sacar cuadros; se rehace todo al llegar el timeline real."""
import glob
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(AQUI, "..")
_TL = os.path.join(V, "timeline.json")
PROVISIONAL = not os.path.exists(_TL)


def _provisional():
    import ast
    import soundfile as sf
    src = open(os.path.join(V, "guion.py"), encoding="utf-8").read()
    arbol = ast.parse(src)
    ESC = next(ast.literal_eval(n.value) for n in arbol.body if isinstance(n, ast.Assign)
               and getattr(n.targets[0], "id", "") == "ESCENAS")
    t, escenas = 0.0, []
    for e in ESC:
        t += e.get("pre", 0)
        frs = []
        for i, txt in enumerate(e["frases"]):
            limpio = re.sub(r"\[[^\]]*\]", "", txt).strip()
            key = f"{e['id']}_{i}"
            wav = os.path.join(V, "voz", "final", key + ".wav")
            dur = sf.info(wav).duration if os.path.exists(wav) else len(limpio) * .068
            t0 = t + .2
            habla = dur - .35
            pal = limpio.split()
            peso = [len(p) + 1.5 for p in pal]
            tot = sum(peso)
            ws, c = [], t0
            for p, k in zip(pal, peso):
                d = habla * k / tot
                ws.append(dict(w=p, s=round(c, 3), e=round(c + d * .92, 3)))
                c += d
            frs.append(dict(key=key, texto=limpio, t0=round(t0, 3), t1=round(t0 + habla, 3), words=ws))
            t += dur + (e.get("pausas") or {}).get(i, 0)                 # `pausas`: hueco donde suena solo el sonido original
        escenas.append(dict(id=e["id"], frases=frs))
    return dict(escenas=escenas, total=round(t + 1, 3))


TL = json.load(open(_TL, encoding="utf-8")) if not PROVISIONAL else _provisional()
FR = {fr["key"]: fr for e in TL["escenas"] for fr in e["frases"]}
TOTAL = TL["total"]


def _n(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def f(clave):
    fr = FR[clave]
    return round(fr["t0"], 3), round(fr["t1"], 3)


def w(clave, palabra, n=1, fin=False):
    k = 0
    for x in FR[clave]["words"]:
        if _n(x["w"]) == _n(palabra):
            k += 1
            if k == n:
                return round(x["e"] if fin else x["s"], 3)
    raise KeyError(f"{clave}: «{palabra}» #{n} no está en {[x['w'] for x in FR[clave]['words']]}")


if __name__ == "__main__":
    print("PROVISIONAL" if PROVISIONAL else "timeline real", TOTAL)
    for k in [k for k in FR if k.startswith("p13")]:
        print(k, f(k))
