# -*- coding: utf-8 -*-
"""KIT RUNA · un solo turno de GPU con varios pasos (horneados y cuadros de prueba), para no volver a la fila entre uno y otro:
  python nucleo/atlas3d/turno.py --yo <video> "python -X utf8 nucleo/atlas3d/runa/lote.py hornear:alcoba cuadros:<toma.json>:<carpeta>:17.1,20 …"   """
import json, os, subprocess, sys, time
AQ = os.path.dirname(os.path.abspath(__file__)); PY = [sys.executable, "-X", "utf8"]; KIT = os.path.abspath(os.path.join(AQ, "..", "..", "..", "videos", "_kit_atlas3d", "runa"))


def al_dia(toma):
    """hornea antes de renderizar todo cuarto que se rearmó después de su última luz: nunca más geometría nueva con luz vieja"""
    Z = set()
    for c in json.load(open(toma, encoding="utf-8"))["capas"]:
        if c.get("tipo") == "iglesia_er": Z.add("iglesia")
        if c.get("tipo") == "mesa_redonda_er": Z |= set(c.get("zonas") or ["alcoba"]) | ({"armas", "sillon", "porton"} if "salon" in (c.get("zonas") or []) else set())
    for z in sorted(Z):
        if os.path.getmtime(os.path.join(KIT, z, "geo.bin")) > os.path.getmtime(os.path.join(KIT, z, "luz.json")): print("HORNEA", z, flush=True); subprocess.run(PY + [os.path.join(AQ, "hornear.py"), z, "--m", "96"], check=True)


if __name__ == "__main__":
    sys.path.append(os.path.join(AQ, "..", "..")); from avance import de  # noqa: E402  (el % real en la vista Máquina)
    for p in de(sys.argv[1:], "pasos", lambda p: p[:60]):
        q = p.split("|" if "|" in p else ":"); t = time.time()
        if q[0] == "hornear": r = subprocess.run(PY + [os.path.join(AQ, "hornear.py"), q[1]] + (["--solo", q[2]] if len(q) > 2 and q[2] else []) + (["--m", q[3]] if len(q) > 3 else ["--m", "96"]))
        else: al_dia(q[1]); r = subprocess.run(PY + [os.path.join(AQ, "..", "render.py"), q[1], q[2], "--cuadros"] + q[3].split(","))
        print("PASO", p, "código", r.returncode, round(time.time() - t), "s", flush=True)
