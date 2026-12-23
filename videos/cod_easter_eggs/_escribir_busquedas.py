# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_easter_eggs (22-dic-2026; plantilla de cod_cambios_zombies/_escribir_busquedas.py).
Cada beat va a la lista de SU escena; «ID@s» = url + desde (cada vuelta a la lista avanza 9 s). IDs de investigacion.md § A
(los «≈» se fijan al mirar la hoja de `medios`). SIN ESVÁSTICAS: Der Riese WaW y Final Reich solo con cuadros limpios; sin Samantha/Eddie niños.
"""
import importlib.util
import json
import re
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

E = {
    "intro": ["BP9atYj4vTM@900", "BP9atYj4vTM@1100", "BP9atYj4vTM@1600", "BP9atYj4vTM@300"],
    "intro_b": ["JQyMUkZlYHM@3000", "meXCXexHWHc@3000", "X1GnzdEfgNs@120", "P20KkcWnoF8@30"],
    "p20": ["P20KkcWnoF8@130", "P20KkcWnoF8@210", "P20KkcWnoF8@60", "P20KkcWnoF8@170"],
    "p19": ["vLQGuWOsGqE@100", "eUIgxy0jV2Q@5", "vLQGuWOsGqE@500", "vLQGuWOsGqE@300", "x_bSq5mSlLY@60"],
    "p18": ["8jY5BJjvBoY@120", "Y_pgwP0cvyw@18", "Y_pgwP0cvyw@24", "8jY5BJjvBoY@30", "8jY5BJjvBoY@90"],
    "p17": ["EbIt2QvGAZE@4000", "EbIt2QvGAZE@600", "Call of the Dead lighthouse dials 2746 no commentary", "EbIt2QvGAZE@2000"],
    "p16": ["urYd4l0u4MU@2800", "urYd4l0u4MU@3500", "urYd4l0u4MU@800", "urYd4l0u4MU@1500"],
    "p15": ["l8ibUf-PfAc@2200", "l8ibUf-PfAc@1400", "l8ibUf-PfAc@3000", "l8ibUf-PfAc@2600"],
    "p14": ["clrQXIgwTVE@30", "clrQXIgwTVE@220", "clrQXIgwTVE@330", "clrQXIgwTVE@60"],
    "p13": ["nX7m47AjzmQ@3400", "Gorod Krovi cylinder step no commentary", "nX7m47AjzmQ@4600", "nX7m47AjzmQ@2200"],
    "p12": ["gu7Ou74qbZQ@1100", "Shangri-La dials step four players no commentary", "gu7Ou74qbZQ@600", "gu7Ou74qbZQ@200"],
    "p11": ["Q_7uJ7uq0VY@110", "Q_7uJ7uq0VY@50", "Q_7uJ7uq0VY@80", "Q_7uJ7uq0VY@140"],
    "meta1": ["LqsPElwy8TA@2500", "d1EYWdOU7nk@4400", "JQyMUkZlYHM@2500"],
    "p10": ["d1EYWdOU7nk@3800", "d1EYWdOU7nk@1000", "d1EYWdOU7nk@5000", "d1EYWdOU7nk@4700"],
    "p09": ["0Vg25MkeFNY@3500", "Final Reich gramophone red talon step no commentary", "0Vg25MkeFNY@5500", "0Vg25MkeFNY@7500"],
    "p08": ["LqsPElwy8TA@600", "LqsPElwy8TA@1200", "LqsPElwy8TA@3600", "LqsPElwy8TA@3000"],
    "p07": ["DIr7kZIXWrU@60", "Ascension Casimir Mechanism four switches space monkey round no commentary", "ODwS6NDTuWU@60", "DIr7kZIXWrU@300"],
    "p06": ["X1GnzdEfgNs@300", "ezevICetkOw@300", "Ashes of the Damned main quest no commentary", "X1GnzdEfgNs@900"],
    "p05": ["r288VblaThw@300", "Buried mined games tunnel signs no commentary", "r288VblaThw@1200", "r288VblaThw@700"],
    "p04": ["YEnHAOLvHZY@3500", "Blood of the Dead spectral bird step no commentary", "YEnHAOLvHZY@5500", "YEnHAOLvHZY@7500"],
    "p03": ["JQyMUkZlYHM@4500", "Shadows of Evil lawyer pen crane beast no commentary", "JQyMUkZlYHM@1000", "JQyMUkZlYHM@6300"],
    "p02": ["tecyU0TNQLs@50", "tecyU0TNQLs@110", "meXCXexHWHc@2500", "Revelations tombstones step no commentary", "meXCXexHWHc@4000"],
    "p01": ["BP9atYj4vTM@200", "BP9atYj4vTM@600", "BP9atYj4vTM@1400", "lrIexgM6XqU@30", "BP9atYj4vTM@1800"],
    "cierre": ["meXCXexHWHc@1000", "JQyMUkZlYHM@6300"],
}
# FIJO: beat → «ID@s» o búsqueda; pisa la lista de la escena (se rellena tras mirar las hojas de medios).
FIJO = {  # 23-dic: los 9 que no bajaron (not a bot repetido / sin resultados / tramo fuera de la fuente)
    "scene-011": "P20KkcWnoF8@100", "scene-014": "vLQGuWOsGqE@200", "scene-019": "8jY5BJjvBoY@10",
    "scene-022": "8jY5BJjvBoY@150", "scene-057": "Q_7uJ7uq0VY@95", "scene-076": "DIr7kZIXWrU@120",
    "scene-080": "X1GnzdEfgNs@500", "scene-098": "JQyMUkZlYHM@2000", "scene-112": "BP9atYj4vTM@1000",
    # 23-dic, revisor Opus de las hojas: cinemáticas, texto del creador, infografía, recuadros pixelados → otra fuente
    "scene-005": "P20KkcWnoF8@30", "scene-077": "DIr7kZIXWrU@400", "scene-088": "r288VblaThw@1500",
    "scene-093": "YEnHAOLvHZY@4500", "scene-102": "tecyU0TNQLs@15", "scene-021": "Y_pgwP0cvyw@21", "scene-044": "clrQXIgwTVE@50", "scene-111": "BP9atYj4vTM@1250",
}
# CITAS: ninguna (la voz no manda escuchar nada en este video).
CITAS = {}

def main():
    spec = importlib.util.spec_from_file_location("g", os.path.join(AQUI, "guion.py"))
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    beats = json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))
    tl = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
    fin_voz = {e["id"]: float(e["frases"][-1]["t1"]) for e in tl["escenas"]}   # fin real de la última frase
    textos = {e["id"]: " ".join(re.sub(r"\[[^]]*\]\s*", "", f) for f in e["frases"]) for e in g.ESCENAS}
    orden = list(textos)

    def escena(t, desde):
        """Busca solo desde la escena actual en adelante ."""
        cab = re.sub(r"\s+", " ", t.strip())[:40]
        for k in orden[orden.index(desde):]:
            if cab in re.sub(r"\s+", " ", textos[k]):
                return k
        return None

    out, usos = {}, {}
    actual = "intro"
    for b in beats:
        actual = escena(b["texto"], actual) or actual
        b["_esc"] = actual
    cbeat = {next(b["id"] for b in beats if float(b["t0"]) <= fin_voz[k] < float(b["t1"])): k for k in CITAS}
    for b in beats:
        k = b["_esc"]
        lista = E[k]
        n = usos.get(k, 0)
        usos[k] = n + 1
        v = lista[n % len(lista)]
        if b["id"] in FIJO:
            v = FIJO[b["id"]]
        if b["id"] in cbeat:
            k = cbeat[b["id"]]
            vid, s = CITAS[k]
            desde = max(0.0, s - (fin_voz[k] - float(b["t0"])))
            out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": round(desde, 2)}
            print(f"cita {k}: {b['id']} t0={b['t0']:.2f} fin_voz={fin_voz[k]:.2f} -> {vid}@{desde:.2f}")
        elif "@" in v:
            vid, s = v.split("@")
            out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": float(s) + 9 * (n // len(lista))}
        else:
            out[b["id"]] = [v] + [x for x in lista if "@" not in x and x != v][:2]
        print(f"{b['id']} {b['_esc']:9s} {out[b['id']] if isinstance(out[b['id']], dict) else out[b['id']][0]}")
    json.dump(out, open(os.path.join(AQUI, "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "beats")


if __name__ == "__main__":
    main()
