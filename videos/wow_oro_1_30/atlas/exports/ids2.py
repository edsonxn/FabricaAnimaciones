# -*- coding: utf-8 -*-
"""displayID de los personajes de los puestos 15-6 → criaturas2.json"""
import json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor
A = os.path.dirname(os.path.abspath(__file__))
C = dict(o1_coyote=834, o1_coyote_lider=833, o1_diablo_polvo=832, o1_serpentis=3673, o1_jabali_durotar=3099, o1_jabali_durotar_mayor=3100, o1_donni=6367, o1_yarlyn=1263, o1_conejo=7560, o1_gato_naranja=7382,
  o1_gato_plata=7381, o1_gato_negro=7385, o1_gato_rex=7384, o1_gato_blanco=7386, o1_gato_siames=7380, o1_pescadora=1651, o1_tauren_pesca=5938, o1_tauren_nv1=2980, o1_tauren_hierbas=3013, o1_minero_humano=5513, o1_lenador=11328, o1_milicia=490,
  o1_granjero=233, o1_orco_nv1=3145, o1_trol_nv1=3140, o1_zarparrio_minero=1426, o1_defias_minero=598, o1_mago_humano=328, o1_gorila_no=721, o1_ecto_lamentos=3640, o1_raptor_lamentos=3636, o1_druida_colmillo=3840, o1_murcielago=3866)
def f(x):
    k, n = x
    try:
        h = urllib.request.urlopen(urllib.request.Request("https://classicdb.ch/?npc=%d" % n, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
        return k, n, re.search(r"<title>(.*?) - ", h, re.S)[1], int((re.search(r"display(?:id|ID|Id)\D{0,6}(\d+)", h) or [0, 0])[1])
    except Exception as e: return k, n, repr(e)[:80], 0
with ThreadPoolExecutor(4) as ex: R = list(ex.map(f, C.items()))
[print(*r) for r in R]; json.dump({k: [n, d] for k, n, _, d in R if d}, open(A + "/criaturas2.json", "w"), indent=0)
