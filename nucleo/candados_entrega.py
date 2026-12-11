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


def idiomas(carpeta, requeridos=None):
    """§R70 (el usuario, 11-dic-2026): todo video largo sube con su título, descripción Y MINIATURA en cada idioma al que se
    traduce (inglés obligatorio; en un canal en inglés, español). youtube.json → "idiomas": {"en": {titulo, descripcion,
    miniatura}} con el archivo de la miniatura ya hecho (Flow con el texto traducido; sin texto = la misma imagen).
    `requeridos` = idiomas a los que YouTube dobla/traduce ese canal (youtube.idiomas_canal: en-US, pt-BR, ar…): cada uno
    va en "idiomas" con el MISMO código, para que su fila exista en Studio antes de publicar y lleve su miniatura."""
    import json
    try:
        m = json.load(open(os.path.join(carpeta, "youtube.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return ["sin youtube.json"]
    if "#shorts" in m.get("titulo", "").lower():
        return []
    orig = (m.get("idioma") or "es").split("-")[0]
    idi = m.get("idiomas") or {}
    faltas = []
    req = [r for r in (requeridos or ["en"]) if r.split("-")[0] != orig] or (["es"] if orig == "en" else ["en"])
    for r in req:
        if not any(k.split("-")[0] == r.split("-")[0] for k in idi):
            faltas.append(f'youtube.json sin "idiomas" → "{r}" (título + descripción + miniatura; YouTube traduce este canal a '
                          f'{", ".join(req)}; §R70 11-dic)')
        elif r not in idi:
            print(f'  ⚠ idiomas: usa el código exacto "{r}" (el del doblaje de YouTube) para no duplicar la fila en Studio')
    for k, v in idi.items():
        if not v.get("titulo") or not v.get("descripcion"):
            faltas.append(f"idiomas[{k}] sin título o descripción traducidos")
        if not v.get("miniatura"):
            faltas.append(f'idiomas[{k}] sin "miniatura" (cada idioma traducido lleva la suya, §R70 11-dic)')
        elif not os.path.isfile(os.path.join(carpeta, v["miniatura"])):
            faltas.append(f"idiomas[{k}]: no existe {v['miniatura']} (hazla en Flow con el texto traducido)")
    return faltas


def informe(carpeta, que=("promesas", "citas"), requeridos=None):
    """Imprime las faltas; devuelve cuántas hay."""
    faltas = ((promesas(carpeta) if "promesas" in que else []) + (citas(carpeta) if "citas" in que else [])
              + (idiomas(carpeta, requeridos) if "idiomas" in que else []))
    print("\n== Candados de entrega (§R33 · §R04-10" + (" · §R70" if "idiomas" in que else "") + ") ==")
    if not faltas:
        print("  OK promesas y citas comprobadas" + (" + idiomas con miniatura" if "idiomas" in que else ""))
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
    req = None
    try:
        import youtube
        al = next((l.split("canal:")[1].split("·")[0].strip(" `*") for l in open(os.path.join(c, "ESTADO.md"), encoding="utf-8")
                   if l.startswith("- canal:")), "")
        req = youtube.idiomas_canal(al.split()[0] if al else "")
    except Exception:
        pass
    sys.exit(1 if informe(c, ("promesas", "citas", "idiomas"), req) else 0)
