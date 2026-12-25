# -*- coding: utf-8 -*-
"""El caballo épico de nivel 60 (palomino veloz) para P8B. python saca5.py"""
from saca import js, una
js("require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,6000));return 1", 200)
for n, (k, d) in enumerate(dict(o1_palomino_epico=14582).items()): print(k, una(k, 902100 + n, d), flush=True)
