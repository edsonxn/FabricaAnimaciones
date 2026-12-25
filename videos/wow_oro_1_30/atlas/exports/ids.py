# -*- coding: utf-8 -*-
"""displayID de las criaturas 1-30 (classicdb.ch, NPC de Classic) → criaturas.json. python ids.py"""
import json, os, re, time, urllib.request
A = os.path.dirname(os.path.abspath(__file__))
C = dict(o1_murloc=126, o1_defias_saqueador=589, o1_defias_contrabandista=95, o1_vigia_cosecha=114, o1_jabali_colmillo=157, o1_gnoll_zarpa_rio=117, o1_kobold_minero=40,
  o1_lobo_joven=299, o1_jabali=113, o1_oso=822, o1_cria_carmesi=1069, o1_cria_perdida=1043, o1_zhevra=3242, o1_leona=3425, o1_raptor_baldios=3254, o1_jabaespin=3111,
  o1_centauro=3119, o1_arpia=3276, o1_zancudo=3244, o1_crocolisco=1693, o1_escarlata=1535, o1_acechalunas=2069, o1_gnoll_musgoso=1007, o1_sindicato=2260, o1_makrura=3103,
  o1_cangrejo=3106, o1_kobold_tunel=475, o1_trogg=724, o1_arana_bosque=30, o1_venture=3282, o1_necrofago=1522, o1_gorila=1114, o1_viento_wendigo=1135, o1_tortuga=2408, o1_kodo=3234)
R = {}
for k, n in C.items():
    try:
        h = urllib.request.urlopen(urllib.request.Request("https://classicdb.ch/?npc=%d" % n, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
        t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).split(" - ")[0].strip(); d = re.search(r"display(?:id|ID|Id)\D{0,6}(\d+)", h)
        R[k] = [n, int(d.group(1)) if d else 0]; print(k, n, t, R[k][1], flush=True)
    except Exception as e: print(k, n, repr(e)[:100], flush=True)
    time.sleep(.4)
json.dump(R, open(A + "/criaturas.json", "w"), indent=0)
