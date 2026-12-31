# -*- coding: utf-8 -*-
"""Mide el foco ANTES del turno, en el carril de procesador (30-dic, pedido de Fábrica: la tarjeta esperaba parada 1-6 min por final).
  python foco_pre.py <escena> [toma.json]     mide con otro nombre (no choca con el turno), deja previews/foco/<e>.json y previews/foco/<e>.hecho = huella de la toma y del motor.
  python foco_pre.py --vale <escena> <toma.json>   sale 0 si lo medido sigue valiendo para esa toma."""
import hashlib, os, subprocess as sp, sys
A = os.path.dirname(os.path.abspath(__file__)); F = A + "/previews/foco/"
def huella(toma):
    h = hashlib.md5()
    for f in (toma, A + "/capas_vancleef.js", A + "/mide_foco.js"): h.update(open(f, "rb").read())
    return h.hexdigest()
def vale(n, toma):
    try: return os.path.exists(f"{F}{n}.json") and open(f"{F}{n}.hecho").read().strip() == huella(toma)
    except OSError: return False
if __name__ == "__main__":
    if sys.argv[1] == "--vale": v = vale(*sys.argv[2:4]); print("vale" if v else "hay que medir"); sys.exit(0 if v else 1)
    n = sys.argv[1]; toma = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else f"{A}/toma/{n}.json"
    if vale(n, toma): print(n, "ya medido"); sys.exit(0)
    h = huella(toma); r = sp.run([sys.executable, A + "/mide_foco.py", f"_p_{n}", ".3", toma], capture_output=True, text=True, encoding="utf8", errors="replace"); print(r.stdout[-300:], r.stderr[-300:])
    if r.returncode or " ok " not in r.stdout or huella(toma) != h: sys.exit(1)
    os.replace(f"{F}_p_{n}.json", f"{F}{n}.json"); open(f"{F}{n}.hecho", "w").write(h); print(n, "listo", h[:8])
