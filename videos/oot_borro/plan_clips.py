# -*- coding: utf-8 -*-
"""Plan de clips de oot_borro (11-dic-2026; mecánica de mario64_eliminado): un clip real de YouTube por beat, elegido POR FRASE
del guion a partir de clips_catalogo.md (subagente Opus, segundos mirados en previews/_scan/). Cada beat toma el candidato de su
frase; si una frase se parte en varios beats, el siguiente sigue el mismo video donde terminó el anterior.
§R69: mientras la voz habla de un ítem borrado, el clip es de ESE ítem (texto del overdump, mod, restauración, remake). Los
ítems SIN CLIP (tienda de Ingo, rancho en llamas, hierba de Twilight Princess, triángulo de fijado, cinemática de las piedras,
cofre del Arwing) llevan aquí un clip de APOYO del mismo punto y van con pegatina/animación encima (ver clips_catalogo.md).
ARIA/ARIB son 480p: bajar con FAB_MIN_ALTO=360.

    python plan_clips.py      sin beats.json (antes de `tiempo`): comprueba las 79 frases y escribe busquedas_frases.json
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
    # gancho: el cartucho, el atlas/los dibujos, el texto de las medallas
    "intro_0": ("PEA", 160), "intro_1": ("PEA", 1396), "intro_2": ("PEA", 1300), "intro_3": ("LP", 21876),
    "intro_4": ("LAV", 2),
    "contexto_0": ("CHX", 70), "contexto_1": ("CUT", 112),
    # 12 · Aria
    "p12_0": ("ARIB", 10), "p12_1": ("CUT", 100), "p12_2": ("ARIA", 22), "p12_3": ("ARIA", 36), "p12_4": ("ARIB", 22),
    # 11 · Saria de guía + bosque viejo
    "p11_0": ("APG", 124), "p11_1": ("LP", 2490), "p11_2": ("APG", 138), "p11_3": ("ZPI", 103), "p11_4": ("H4K", 24),
    "p11_5": ("APG", 196),
    # 10 · inventario
    "p10_0": ("OBI", 562), "p10_1": ("PEA", 1266), "p10_2": ("OBI", 481), "p10_3": ("OBI", 532), "p10_4": ("OBI", 298),
    "p10_5": ("OBI", 612),
    # 9 · hierba del caballo
    "p9_0": ("OBI", 454), "p9_1": ("OBI", 465), "p9_2": ("OBI", 83), "p9_3": ("CUT", 1093), "p9_4": ("LP", 23186),
    # 8 · otro mapa
    "p8_0": ("PEA", 200), "p8_1": ("CUT", 2435), "p8_2": ("LP", 50064), "p8_3": ("CUT", 2425), "p8_4": ("CUT", 1859),
    "p8_5": ("LP", 49956),
    # 7 · Ingo posadero
    "p7_0": ("PEA", 1428), "p7_1": ("LP", 23140), "p7_2": ("PEA", 1440), "p7_3": ("LP", 23270), "p7_4": ("OBI", 547),
    "p7_5": ("LP", 23304),
    # 6 · espada de Sheik
    "p6_0": ("LOO", 197), "p6_1": ("LP", 3945), "p6_2": ("LOO", 228), "p6_3": ("LOO", 208), "p6_4": ("LOO", 258),
    "p6_5": ("LOO", 273),
    # 5 · duelo a caballo y rancho en llamas
    "p5_0": ("SW97", 110), "p5_1": ("HEL", 54), "p5_2": ("LP", 51684), "p5_3": ("LP", 23530), "p5_4": ("CUT", 256),
    "p5_5": ("LP", 23496),
    # 4 · Navi roja
    "p4_0": ("CHX", 112), "p4_1": ("SW97", 16), "p4_2": ("LAV", 24), "p4_3": ("LOO", 122), "p4_4": ("LOO", 98),
    # 3 · piedras que se apagaban
    "p3_0": ("LP", 22394), "p3_1": ("LP", 22468), "p3_2": ("LP", 22410), "p3_3": ("OBI", 403), "p3_4": ("LOO", 218),
    "p3_5": ("OBI", 391),
    # 2 · Arwing
    "p2_0": ("ZEL", 472), "p2_1": ("NIK", 14), "p2_2": ("NIK", 84), "p2_3": ("ZEL", 424), "p2_4": ("ZEL", 160),
    "p2_5": ("ZEL", 448),
    # 1 · medallas-hechizo
    "p1_0": ("OBI", 171), "p1_1": ("LP", 58167), "p1_2": ("MRC", 6), "p1_3": ("OBI", 205), "p1_4": ("OBI", 262),
    "p1_5": ("OBI", 153), "p1_6": ("LP", 35648),
    "cierre_0": ("MRC", 168), "cierre_1": ("LOO", 386),
}
# beats que siguen una frase pero cuya continuación del clip no sirve (rellenar tras mirar previews/medios_*.jpg)
POR_BEAT = {"scene-037": ("LP", 23152), "scene-042": ("LOO", 225.5), "scene-054": ("LOO", 95.5)}   # 054: el negro de 0.3 s (464.2 del MASTER) queda fuera;   # 042: antes de que salga el círculo amarillo del youtuber;   # 12-dic: el texto de PEA quedaba quieto 6 s sin FX encima; sigue Ingo en el rancho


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
