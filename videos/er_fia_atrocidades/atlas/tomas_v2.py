# -*- coding: utf-8 -*-
"""Tomas de Fia con el KIT RUNA (Ajolote, 29-dic): lee los JSON de `tomas/` (no toca tomas.py), cambia escenario y figuras y los escribe en `tomas_v2/`.
  python -X utf8 videos/er_fia_atrocidades/atlas/tomas_v2.py [T2_pasillo …] [--muestras 32]"""
import copy, json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); RUNA = "/nucleo/atlas3d/runa/escenario_runa.js"; S = lambda x, z: (round(.5 + x / 100, 5), round(.5 + z / 66.7, 5))
ZONAS = dict(T1_recibo=["alcoba", "salon"], T2_pasillo=["alcoba", "salon"], T3_velas=["salon"], T5b_hilo=["alcoba", "salon", "cuarto_d"], T7_daga=["alcoba", "salon"], T8_porton=["cuarto_d", "salon"], T6_padre=[]); EXPO = dict(T2_pasillo=1.5, T8_porton=1.6); SALIDA = os.path.join(A, "tomas_v2")


def pasa(n, muestras=32):
    d = copy.deepcopy(json.load(open(os.path.join(A, "tomas", n + ".json"), encoding="utf-8"))); M = d["modulos"]; M.insert(len(M) - 1, RUNA); C = []
    for c in d["capas"]:
        t = c["tipo"]
        if t == "mesa_redonda_fi" and n in ZONAS: c["tipo"] = "mesa_redonda_er"; c["zonas"] = ZONAS[n]; c["luz"] = dict(velas=1.35, frio=1.5)
        if t == "iglesia_fi": c["tipo"] = "iglesia_er"; c["luz"] = dict(sol=1, velas=1, cielo=.75, frio=2.9)
        if t == "figura_fi" and not c.get("suave"): kp = .40 if n == "T8_porton" else .62; c["tipo"] = "figura_er"; c["claro"] = .78 if n == "T8_porton" else 1; c["luzPropia"] = [[a, b * kp] for a, b in c["luzPropia"]] if isinstance(c.get("luzPropia"), list) else (c.get("luzPropia") or .2) * kp
        if c.get("asiento"): c["asiento"] = [-.22, .22, .98, .56]
        if t == "yace_fi": c["charco"] = False; c["luzPropia"] = .06; c["sombra"] = .85; C.append(dict(tipo="sangre_er", u=S(-8.58, 0)[0], v=S(0, -.20)[1], ancho=2.0, fondo=1.02, giro=90, semilla=7))
        if t == "pro": c["muestras"] = muestras; c["ao"] = .90; c["aoRadio"] = .15; c["niebla"].update(**(dict(densidad=.012, color="#7c7a64", grumos=1.0) if n == "T6_padre" else dict(densidad=.004, color="#1a212c", max=30) if n == "T5b_hilo" else dict(densidad=.020 if n == "T8_porton" else .024, color="#34435a", grumos=1.0))); c["color"].update(exposicion=EXPO.get(n, 1.3), contraste=1.06, sat=1.0, vineta=.22); c["bloom"] = dict(k=.34, umbral=.85, abre=.9)
        if t == "bruma_fi": c = dict(tipo="vacio_er", t0=c.get("t0", -1))
        if n == "T5b_hilo" and c["tipo"] == "mesa_redonda_er": c["ambiente"] = .10
        C.append(c)
        if t == "rito_fi": C.append(dict(tipo="cera_er"))
    d["capas"] = C; d["ambientacion"].update(relleno=.10, ao=0); os.makedirs(SALIDA, exist_ok=True); json.dump(d, open(os.path.join(SALIDA, n + ".json"), "w", encoding="utf-8"), ensure_ascii=False); return d


if __name__ == "__main__":
    a = sys.argv[1:]; m = 32
    if "--muestras" in a: i = a.index("--muestras"); m = int(a[i + 1]); del a[i:i + 2]
    for n in a or list(ZONAS): pasa(n, m); print("v2", n)
