# -*- coding: utf-8 -*-
"""Candados de entrega (9-dic-2026, RGC §R61-23): las dos comprobaciones de la REGLA DE ORO que se saltaron con prisa
en wow_oro_60 (no hubo `promesas.md` ni `previews/citas_audio.mp3` y el video se subió igual).

  promesas(carpeta) -> lista de faltas de §R33 / §R04-2: `promesas.md` (frase, segundo, cómo se ve) + `previews/promesas_NN.jpg`
  citas(carpeta)    -> lista de faltas de §R04-10: si la voz manda escuchar algo, `previews/citas_audio.mp3` sacado de la mezcla FINAL

Los usan: `fab.py <v> chequeo` (antes del render), `fab.py <v> verificar` (tras `final`) y `fab.py yt subir` (no sube sin
`--forzar`). Uso suelto: python nucleo/candados_entrega.py <video>
"""
import glob
import os
import re
import sys

# frases que piden ESCUCHAR algo concreto (no «escucha bien lo que sigue», que es muletilla: se revisa a mano si salta)
_ESCUCHAR = re.compile(r"\b(esc[uú]chal[oa]s?|esc[uú]chen(l[oa]s?)?|esc[uú]chalo|oye(l[oa])?|[oó]iganl[oa]s?|"
                       r"suena as[ií]|as[ií] suena|as[ií] se oye|se oye as[ií]|en japon[eé]s|en su idioma original|"
                       r"listen|hear (it|this|that))\b", re.I)


def _frases_guion(carpeta):
    """Texto de las frases del guion (cadenas entre comillas de guion.py; basta para buscar verbos)."""
    g = os.path.join(carpeta, "guion.py")
    if not os.path.exists(g):
        return []
    txt = open(g, encoding="utf-8").read()
    return re.findall(r'"([^"\n]{12,})"', txt)


def promesas(carpeta):
    faltas = []
    md = os.path.join(carpeta, "promesas.md")
    if not os.path.exists(md):
        faltas.append("falta promesas.md (§R33): cada frase que describe algo que se debe VER, con su segundo y cómo se ve. "
                      "Lo arma `videos/wow_bandas_9dic/_promesas.py` (cópialo al video; ~4 min de CPU, corre en paralelo)")
    elif not glob.glob(os.path.join(carpeta, "previews", "promesas_*.jpg")):
        faltas.append("promesas.md sin hoja: falta previews/promesas_NN.jpg con el cuadro real de cada promesa (§R33)")
    return faltas


def citas(carpeta):
    pide = [f for f in _frases_guion(carpeta) if _ESCUCHAR.search(f)]
    if not pide:
        return []
    if os.path.exists(os.path.join(carpeta, "previews", "citas_audio.mp3")):
        return []
    ej = "; ".join(f"«{f[:70]}»" for f in pide[:3])
    return [f"la voz manda escuchar {len(pide)} vez/veces ({ej}) y falta previews/citas_audio.mp3 sacado de la mezcla "
            f"FINAL + Whisper (§R04-10). Si es muletilla y no hay audio que oír, anótalo en promesas.md"]


def informe(carpeta, que=("promesas", "citas")):
    """Imprime las faltas; devuelve cuántas hay."""
    faltas = (promesas(carpeta) if "promesas" in que else []) + (citas(carpeta) if "citas" in que else [])
    print("\n== Candados de entrega (§R33 · §R04-10) ==")
    if not faltas:
        print("  OK promesas y citas comprobadas")
    for f in faltas:
        print(f"  ⛔ {f}")
    return len(faltas)


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    v = sys.argv[1]
    c = v if os.path.isdir(v) else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "videos", v)
    sys.exit(1 if informe(c) else 0)
