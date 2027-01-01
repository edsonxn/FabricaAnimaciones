# -*- coding: utf-8 -*-
"""Nombres oficiales de Skyrim inglés ⇄ español, leídos de los archivos del juego instalado (solo lectura).
   python nucleo/atlas3d/bethesda/nombres_es.py "Bandit Leader" "Mistwatch"      → nombre exacto
   python nucleo/atlas3d/bethesda/nombres_es.py --parte "wedding band" "alianza"  → todo lo que contenga eso, en cualquiera de los dos idiomas"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bsa import BSA
RUTA = r"D:\SteamLibrary\steamapps\common\Skyrim Special Edition\Data\Skyrim - Interface.bsa"


def tabla(idioma, _b={}):
    b = _b.setdefault("b", None) or _b.update(b=BSA(RUTA)) or _b["b"]
    d = b.lee(f"strings/skyrim_{idioma}.strings"); n = struct.unpack_from("<I", d)[0]; base = 8 + 8 * n; r = {}
    for i in range(n):
        k, o = struct.unpack_from("<II", d, 8 + 8 * i); t = d[base + o:d.index(b"\0", base + o)]
        try: r[k] = t.decode("utf8")
        except UnicodeDecodeError: r[k] = t.decode("cp1252", "replace")
    return r


def pares():
    en, es = tabla("english"), tabla("spanish")
    return sorted({(v, es[k]) for k, v in en.items() if v.strip() and es.get(k, "").strip()})


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8"); a = sys.argv[1:]; parte = "--parte" in a; P = pares()
    for q in [x for x in a if x != "--parte"]:
        R = [p for p in P if (q.lower() in p[0].lower() or q.lower() in p[1].lower()) if parte or q.lower() in (p[0].lower(), p[1].lower())]
        print(f"{q}:", "; ".join(f"{x} → {y}" for x, y in R[:25]) or "no está")
