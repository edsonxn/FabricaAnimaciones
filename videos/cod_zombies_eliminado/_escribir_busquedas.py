# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_zombies_eliminado (29-nov-2026). Cada beat va a la lista de SU escena (se busca su texto en guion.py);
«ID@s» = url + desde (si la escena usa el mismo ID varias veces, cada beat avanza 9 s). CITAS: el beat que CONTIENE el fin de la voz de una escena con
«post» lleva el clip de la cita alineado: desde = s_cita − (fin de la voz − t0 del beat) (CITAS abajo, segundos de investigacion.md).
VIOLENCIA: Menéndez, No Russian y Ghost cortan ANTES del disparo (No Russian: solo el ascensor).
"""
import importlib.util
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

E = {
    "intro": ["IZRsEogv-ts@2100", "B2JaUaY6ZyU@125", "nQOTiWkOmAY@50", "H74et7hjJl4@40", "IZRsEogv-ts@1880"],
    "intro_b": ["IZRsEogv-ts@1200", "xkmCnZE5hHI@222", "EMzVlky-U-s@400", "Call of Duty Zombies gameplay no commentary"],
    "p20": ["sfi2-Egrhs8@3", "Shi No Numa World at War gameplay no commentary", "Shi No Numa zombies no commentary", "Der Riese World at War no commentary"],
    "p19": ["3VYstCbPr3M@5", "Verruckt World at War zombies no commentary", "Juggernog perk World at War"],
    "p18": ["nQOTiWkOmAY@40", "nQOTiWkOmAY@80", "Kino der Toten no commentary"],
    "p17": ["Kino der Toten fire sale", "Kino der Toten no commentary", "Kino der Toten mystery box"],
    "p16": ["tUzdoK6g1V4@5", "tUzdoK6g1V4@40", "Blackout zombies asylum", "Black Ops 4 Blackout Alcatraz zombies"],
    "crit1": ["TranZit Black Ops 2 zombies no commentary", "Black Ops zombies Ascension no commentary"],
    "p15": ["DafBOYQ2bUI@80", "DafBOYQ2bUI@140", "Revelations Black Ops 3 zombies no commentary", "Revelations summoning key"],
    "p14": ["XkMoingR1p0@216", "Five Black Ops zombies no commentary", "Black Ops zombies hellhound round"],
    "p13": ["Revelations Doctor Monty cutscene", "Revelations Shadowman boss", "Revelations zombies no commentary"],
    "p12": ["_kH1SUFoCEI@18", "_kH1SUFoCEI@40", "Call of the Dead George Romero no commentary", "Dead Ops Arcade gameplay"],
    "p11": ["XGc-_4sT9dE@2310", "XGc-_4sT9dE@2530", "Black Ops 7 Ashes of the Damned Tessie"],
    "gracias1": ["Shangri-La Black Ops zombies no commentary", "Origins zombies no commentary", "World at War zombies no commentary"],
    "p10": ["H74et7hjJl4@40", "H74et7hjJl4@70", "H74et7hjJl4@220", "H74et7hjJl4@250"],
    "p09": ["xkmCnZE5hHI@220", "B2JaUaY6ZyU@205", "TranZit Black Ops 2 no commentary"],
    "p08": ["EMzVlky-U-s@400", "EMzVlky-U-s@1210", "EMzVlky-U-s@1500", "EMzVlky-U-s@1420", "Mob of the Dead no commentary"],
    "p07": ["B2JaUaY6ZyU@66", "Modern Warfare 2019 Spec Ops no commentary", "Modern Warfare 3 zombies MWZ no commentary"],
    "p06": ["DMGEkh8KedE@15", "DMGEkh8KedE@130", "Voyage of Despair zombies no commentary", "Blood of the Dead no commentary"],
    "p05": ["o8CwdQjtSAM@60", "o8CwdQjtSAM@120", "B2JaUaY6ZyU@575", "Ancient Evil Black Ops 4 zombies no commentary"],
    "p04": ["I9ml6icJ0dM@120", "I9ml6icJ0dM@550", "zwl1vMWvlTQ@450", "zwl1vMWvlTQ@3750", "zwl1vMWvlTQ@3850"],
    "crit2": ["Mob of the Dead Blundergat", "Mob of the Dead Alcatraz no commentary"],
    "p03": ["B2JaUaY6ZyU@125", "B2JaUaY6ZyU@150", "Moon zombies Black Ops no commentary", "Der Riese no commentary"],
    "p02": ["IZRsEogv-ts@740", "IZRsEogv-ts@700", "IZRsEogv-ts@90", "IZRsEogv-ts@150", "Origins zombies no commentary"],
    "p01": ["IZRsEogv-ts@1200", "IZRsEogv-ts@1880", "B2JaUaY6ZyU@384", "IZRsEogv-ts@2250"],
    "p01b": ["IZRsEogv-ts@2100", "IZRsEogv-ts@3250", "IZRsEogv-ts@2280", "IZRsEogv-ts@2900", "IZRsEogv-ts@4400", "IZRsEogv-ts@1230"],
    "cierre": ["Origins zombies no commentary", "Buried Black Ops 2 zombies no commentary", "Der Riese no commentary"],
}
# CITAS (escena con post → (ID, segundo en que EMPIEZA lo que se oye)) — medidas con _citas.py (Whisper medium, 29-nov).
# Solo las que tienen IMAGEN útil; p17 (estática), p13 (rótulo) y p03 (cara de Blundell) llevan clips del mapa en su hueco.
CITAS = {"p20": ("sfi2-Egrhs8", 9.4), "p19": ("3VYstCbPr3M", 4.4), "p14": ("XkMoingR1p0", 216.2)}


def main():
    spec = importlib.util.spec_from_file_location("g", os.path.join(AQUI, "guion.py"))
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    beats = json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))
    tl = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
    fin_voz = {e["id"]: float(e["frases"][-1]["t1"]) for e in tl["escenas"]}   # fin real de la última frase
    textos = {e["id"]: " ".join(f.split("] ")[-1] for f in e["frases"]) for e in g.ESCENAS}

    def escena(t):
        cab = t.strip()[:40]
        for k, v in textos.items():
            if cab in v:
                return k
        return None

    out, usos, ult = {}, {}, {}
    actual = "intro"
    for b in beats:
        actual = escena(b["texto"]) or actual
        b["_esc"] = actual
        ult[actual] = b["id"]
    # el beat de la cita es el que CONTIENE el fin de la voz (el hueco «post»), no el último que empieza con su texto
    cbeat = {next(b["id"] for b in beats if float(b["t0"]) <= fin_voz[k] < float(b["t1"])): k for k in CITAS}
    for b in beats:
        k = b["_esc"]
        lista = E[k]
        n = usos.get(k, 0)
        usos[k] = n + 1
        v = lista[n % len(lista)]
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
    json.dump(out, open(os.path.join(AQUI, "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "beats")


if __name__ == "__main__":
    main()
