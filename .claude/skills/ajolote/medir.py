"""Ajolote: `medir.py gasto [id_sesion]` = tokens de una sesión (con subagentes) · `medir.py color <img> …` = color de cuadros."""
import glob
import json
import os
import sys

TRANS = os.path.expanduser("~/.claude/projects/C--FabricaAnimaciones")


def gasto(sid):
    archivos = glob.glob(os.path.join(TRANS, sid + "*.jsonl")) + \
        glob.glob(os.path.join(TRANS, sid + "*", "subagents", "**", "*.jsonl"), recursive=True)
    if not archivos:
        sys.exit(f"No encuentro la sesión {sid} en {TRANS}")
    usos = {}                                   # una respuesta sale en varias líneas: se cuenta una vez, por id
    for f in archivos:
        with open(f, encoding="utf-8", errors="ignore") as h:
            for linea in h:
                if '"usage"' not in linea:
                    continue
                try:
                    m = json.loads(linea).get("message")
                except ValueError:
                    continue
                if isinstance(m, dict) and m.get("usage") and m.get("id"):
                    usos[m["id"]] = m["usage"]
    s = {k: sum(u.get(k) or 0 for u in usos.values()) for k in
         ("output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")}
    print(f"sesion {sid[:8]} · {len(archivos)} transcripciones · {len(usos)} respuestas · salida {s['output_tokens']:,} · "
          f"cache escrita {s['cache_creation_input_tokens']:,} · cache leida {s['cache_read_input_tokens']:,}")


def color(rutas):
    import numpy as np
    from PIL import Image
    for p in rutas:
        im = Image.open(p).convert("RGB").resize((480, 270))
        a = np.asarray(im.convert("HSV"), float)
        h, s, v = a[..., 0] * 360 / 255, a[..., 1] / 255, a[..., 2] / 255
        rojo = ((h < 32) | (h > 345)) & (s > .45) & (v > .25)
        print(f"{os.path.basename(p):40s} naranja-rojo {rojo.mean():4.0%} · casi negro {(v < .12).mean():4.0%} · "
              f"luz {v.mean():.2f} · saturacion {s.mean():.2f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if a[:1] == ["gasto"]:
        sid = a[1] if len(a) > 1 else os.environ.get("CLAUDE_CODE_SESSION_ID", "")
        gasto(sid) if sid else sys.exit("Falta el id de la sesión")
    elif a[:1] == ["color"] and len(a) > 1:
        color(a[1:])
    else:
        sys.exit(__doc__)
