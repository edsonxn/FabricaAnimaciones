# -*- coding: utf-8 -*-
"""Plan de clips de mario64_eliminado (9-dic-2026): un clip real de YouTube por beat, elegido POR FRASE del guion a partir de
clips_catalogo.md (subagente Opus, segundos mirados en previews/_scan/). Cada beat toma el candidato de su frase; si una frase
se parte en varios beats, el siguiente sigue el mismo video donde terminó el anterior. §R28: se cambiaron los segundos que
pisaban el metraje de mario64_secretos (pastel 15960, Yoshi 16089, TTM 11540, SM3D 16680, logo 25).
Escribe busquedas.json e imprime recorte_por para SECUENCIA en guion.py.
    python plan_clips.py
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from fuentes_clips import FUENTES_ID, RECORTE, RECORTE_ESPECIAL   # noqa: E402

POR_FRASE = {
    "intro_0": ("VERDIF", 174), "intro_1": ("VERDIF", 36), "intro_2": ("MODELS", 546), "intro_3": ("SHOSHIN", 40),
    "contexto_0": ("SM64", 115), "contexto_1": ("SM64", 14005),
    "p12_0": ("SM64", 6717), "p12_1": ("SM64", 14180), "p12_2": ("GMD", 375), "p12_3": ("SM64", 14330), "p12_4": ("SM64", 14830),
    "p11_0": ("BETALV", 228), "p11_1": ("GMD", 1250), "p11_2": ("GMD", 1262), "p11_3": ("SM64", 5097), "p11_4": ("SM64", 5007),
    "p10_0": ("SM64", 8891), "p10_1": ("MZMZ", 3040), "p10_2": ("SM64", 8951), "p10_3": ("SM64", 9171), "p10_4": ("MZMZ", 3221),
    "p9_0": ("GMD", 2040), "p9_1": ("VERDIF", 188), "p9_2": ("SM64", 3422), "p9_3": ("GMD", 2068), "p9_4": ("DS4K", 1904),
    "com1_0": ("SM64", 3385), "com1_1": ("DS4K", 1825),
    "p8_0": ("SHOSHIN", 254), "p8_1": ("MZMZ", 1154), "p8_2": ("SHOSHIN", 8), "p8_3": ("SM64", 12125), "p8_4": ("DS4K", 1840),
    "p7_0": ("SM64", 49), "p7_1": ("SM64", 52), "p7_2": ("SM64", 2785), "p7_3": ("GMD", 333), "p7_4": ("SM64", 5545),
    "p7_5": ("GMD", 1990),
    "p6_0": ("SM64", 11462), "p6_1": ("SM64", 11480), "p6_2": ("SM64", 11564), "p6_3": ("GMD", 196), "p6_4": ("SM64", 11596),
    "p5_0": ("MODELS", 170), "p5_1": ("SM64", 434), "p5_2": ("SM64", 459), "p5_3": ("SM64", 4557), "p5_4": ("GMD", 172),
    "com2_0": ("SHOSHIN", 512), "com2_1": ("SM64", 6657), "com2_2": ("SM64", 6757),
    "p4_0": ("BETALV", 56), "p4_1": ("MZMZ", 3517), "p4_2": ("GMD", 1124), "p4_3": ("MODELS", 677), "p4_4": ("BETALV", 75),
    "p3_0": ("SM64", 6517), "p3_1": ("SM64", 6397), "p3_2": ("SM64", 6597), "p3_3": ("BETALV", 104), "p3_4": ("SM64", 6337),
    "p2_0": ("MODELS", 572), "p2_1": ("SM64", 3897), "p2_2": ("SM64", 3757), "p2_3": ("MODELS", 543), "p2_4": ("MODELS", 563),
    "p1_0": ("SM64", 16044), "p1_1": ("SM64", 16059), "p1_2": ("YOSHIB", 256), "p1_3": ("YOSHI", 69), "p1_4": ("MODELS", 140),
    "p1_5": ("SM64", 16104),
    "cierre_0": ("SM64", 14455), "cierre_1": ("SM64", 16134),
}
# 9-dic, tras mirar previews/medios_*.jpg: beats que siguen una frase pero cuya continuación del clip no sirve
POR_BEAT = {
    "scene-003": ("SM64", 3790),     # VERDIF 41 = título del 64DD; MODELS 546 repetía la llave del 2 → la casa embrujada
    "scene-040": ("SM64", 11596),    # GMD 195 corta a Koopa a los 8,5 s: la animación va en ventana (extra/ukiki_monky_down.mp4)
    "scene-045": ("GMD", 172),       # la voz dice «la animación de MIPS siendo lanzado» dentro de este beat
    "scene-047": ("SM64", 6457),     # la demo de 1995 se pone negra y borrosa
    "scene-037": ("SM64", 11484),    # 11480 + 3,1 s = negro de la entrada al nivel (verificar 9-dic)
    "scene-054": ("SM64", 6514),     # 6517 + 9,1 s = negro de la entrada al nivel (verificar 9-dic)
    "scene-058": ("SM64", 3890),     # «al derrotar a un Big Boo» cae aquí: la pelea y sale la estrella
    "scene-059": ("SM64", 3902),     # sigue la estrella del Big Boo (3897-3913)
    "scene-067": ("MODELS", 140),    # «un modelo más viejo de Yoshi» cae aquí: el modelo beta
    "scene-068": ("MODELS", 662),    # MODELS 149+ = el conejo; la voz dice «el huevo era del búho»
}


def _norm(s):
    s = re.sub(r"\[[^\]]*\]", " ", s).lower()
    return re.sub(r"[^a-záéíóúñü0-9]+", " ", s).strip()


def frases():
    import guion
    out = []
    for e in guion.ESCENAS:
        for i, f in enumerate(e["frases"]):
            out.append((f"{e['id']}_{i}", _norm(f)))
    return out


def sid(n):
    return f"scene-{n:03d}"


if __name__ == "__main__":
    beats = json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))
    FR = frases()
    falta = [k for k, _ in FR if k not in POR_FRASE]
    assert not falta, f"frases sin clip: {falta}"
    out, usos, recorte_por, cont = {}, {}, {}, {}
    for b in beats:
        tb = _norm(b["texto"])
        clave = next((k for k, t in FR if t[:40] and (t[:40] in tb or tb[:40] in t)), None)
        if not clave:
            sys.exit(f"{b['id']}: no encuentro su frase: {b['texto'][:60]}")
        nom, s = POR_FRASE[clave]
        s = cont.get(clave, s)
        if b["id"] in POR_BEAT:
            nom, s = POR_BEAT[b["id"]]
        cont[clave] = round(s + (b["t1"] - b["t0"]) + .2, 1)
        for s2, n2, c2 in usos.get(nom, []):
            if c2 != clave and abs(s - s2) < 10:
                print(f"AVISO {b['id']} ({clave}): {nom} {s} pisa a {n2} ({s2})")
        usos.setdefault(nom, []).append((s, b["id"], clave))
        out[b["id"]] = {"url": f"https://youtu.be/{FUENTES_ID[nom]}", "desde": s}
        r = RECORTE_ESPECIAL.get((nom, s), RECORTE.get(nom))
        if r:
            recorte_por[b["id"]] = r
    json.dump(out, open(os.path.join(AQUI, "busquedas.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"busquedas.json: {len(out)} beats, {len(usos)} fuentes")
    print("recorte_por = " + repr(recorte_por))
