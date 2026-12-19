# -*- coding: utf-8 -*-
"""Plan de clips de navi_secretos (18-dic-2026; mecánica de oot_borro): un clip real de YouTube por beat, elegido POR FRASE
del guion a partir de clips_catalogo.md (segundos mirados en hojas propias, 3 cuadros por clip). Cada beat toma el candidato de
su frase; si una frase se parte en varios beats, el siguiente sigue el mismo video donde terminó el anterior.
§R69: mientras la voz habla de algo, el clip es de ESO (Rey Dodongo, barca del Templo de las Sombras, Ganondorf, Taya/Tael/
Skull Kid/Bombers en Majora's Mask, Tetra en Navi Trackers). Lo que no tiene video (entrevistas de Miyamoto/Aonuma, manga,
audiciones a ciegas, la frase sin lugar) lleva un clip de APOYO (tipo A) de Navi y va con animación encima (clips_catalogo.md).
Claves de frase = <id de escena>_<n> con n desde 0 (función frases()).

    python plan_clips.py      sin beats.json (antes de `tiempo`): comprueba las 63 frases y escribe busquedas_frases.json
                              con beats.json: escribe busquedas.json e imprime recorte_por para SECUENCIA en guion.py
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from fuentes_clips import FUENTES_ID, RECORTE, RECORTE_ESPECIAL   # noqa: E402

POR_FRASE = {
    # gancho: Navi grita en la casa de Link · el remake · el bosque
    "intro_0": ("LPA", 226), "intro_1": ("CINE", 318), "intro_2": ("LPA", 192),
    # 10 · hadas del Bosque Kokiri = truco; nombre; Link hylian
    "p10_0": ("LPA", 61), "p10_1": ("CINE", 418), "p10_2": ("CINE", 434), "p10_3": ("LPA", 72), "p10_4": ("LPA", 2020),
    "p10_5": ("LPA", 215), "p10_6": ("CINE", 10912), "p10_7": ("CINE", 10953),
    # 9 · colores de Navi (fijado)
    "p9_0": ("LPA", 4975), "p9_1": ("LPA", 1071), "p9_2": ("LPA", 284), "p9_3": ("LPA", 5770), "p9_4": ("KH", 14),
    # 8 · Navi Trackers
    "p8_0": ("NTD", 10), "p8_1": ("NTD", 20), "p8_2": ("NTR", 900), "p8_3": ("NTR", 1183),
    # 7 · Taya no es Navi
    "p7_0": ("MMA", 1143.5), "p7_1": ("MMA", 590), "p7_2": ("MMA", 448), "p7_3": ("MMA", 1093), "p7_4": ("MMA", 1411),
    # 6 · Ganondorf sin Navi
    "p6_0": ("GLP", 66050), "p6_1": ("LPA", 31886), "p6_2": ("GLP", 66060), "p6_3": ("LPA", 32578),
    # 5 · Miyamoto quería borrarla + comentario de Gastón
    "p5_0": ("LPA", 170), "p5_1": ("LPA", 805), "p5_2": ("LPA", 814), "p5_3": ("LPA", 526), "p5_4": ("LPA", 1960),
    "p5_5": ("LPA", 400), "p5_6": ("LPA", 1975),
    # 4 · frases de Navi sin usar
    "p4_0": ("LPA", 823), "p4_1": ("LPA", 140), "p4_2": ("GLP", 52556), "p4_3": ("GLP", 52674), "p4_4": ("GLP", 41532),
    "p4_5": ("GLP", 52040), "p4_6": ("LPA", 1205),
    # 3 · la despedida y Majora's Mask
    "p3_0": ("LPA", 33582), "p3_1": ("CINE", 19295), "p3_2": ("MMA", 188), "p3_3": ("MMA", 203), "p3_4": ("MMA", 222),
    "p3_5": ("LPA", 33596),
    # 2 · celosa de Zelda (jardín del castillo)
    "p2_0": ("CINE", 2830), "p2_1": ("CINE", 2980), "p2_2": ("CINE", 2955), "p2_3": ("CINE", 3195), "p2_4": ("CINE", 3230),
    # 1 · la voz que volvió (remake)
    "p1_0": ("CINE", 228), "p1_1": ("CINE", 245), "p1_2": ("LPA", 155), "p1_3": ("CINE", 303), "p1_4": ("CINE", 275),
    "p1_5": ("GLP", 52400), "p1_6": ("CINE", 200),
    "cierre_0": ("LPA", 541), "cierre_1": ("LPA", 33641),
}
# beats que siguen una frase pero cuya continuación del clip no sirve (rellenar tras mirar previews/medios_*.jpg).
# Candidato ya mirado: si p4_4 se parte, el 2.º beat (Templo del Fuego) = ("GLP", 36966).
POR_BEAT = {}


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
    FR = frases()
    falta = [k for k, _ in FR if k not in POR_FRASE]
    sobra = [k for k in POR_FRASE if k not in dict(FR)]
    assert not falta, f"frases sin clip: {falta}"
    assert not sobra, f"claves que no están en el guion: {sobra}"
    malas = [k for k, (n, _) in POR_FRASE.items() if n not in FUENTES_ID]
    assert not malas, f"fuente desconocida en: {malas}"
    print(f"POR_FRASE OK: {len(FR)} frases con clip, {len({n for n, _ in POR_FRASE.values()})} fuentes")
    ruta_beats = os.path.join(AQUI, "beats.json")
    if not os.path.exists(ruta_beats):
        prov = {k: {"url": f"https://youtu.be/{FUENTES_ID[n]}", "desde": s} for k, (n, s) in POR_FRASE.items()}
        json.dump(prov, open(os.path.join(AQUI, "busquedas_frases.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("Sin beats.json todavía (falta `tiempo`): escribí busquedas_frases.json (por frase). "
              "Vuelve a correr esto tras `tiempo` para busquedas.json por beat.")
        sys.exit(0)
    beats = json.load(open(ruta_beats, encoding="utf-8"))
    out, usos, recorte_por, cont = {}, {}, {}, {}
    _pos = [0]
    for b in beats:
        tb = _norm(b["texto"])
        # 12-dic: los beats empiezan a media frase; se busca, en orden desde la frase anterior, la que contiene el inicio del beat
        clave = next((k for j, (k, t) in enumerate(FR) if j >= _pos[0] and (tb[:22] in t or t[:40] in tb)), None)
        if clave:
            _pos[0] = [k for k, _ in FR].index(clave)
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
