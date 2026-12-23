# -*- coding: utf-8 -*-
"""Quita de voz/palabras.json las frases con marcas aproximadas (provisional) para que `seleccionar` las alinee de verdad."""
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voz", "palabras.json")
d = json.load(open(p, encoding="utf-8"))
q = [k for k, v in d.items() if v.get("provisional")]
json.dump({k: v for k, v in d.items() if k not in q}, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("a realinear:", *q)
