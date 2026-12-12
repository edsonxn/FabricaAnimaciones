# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_mitos_zombies (12-dic-2026; copia de cod_bo3_cortado/_escribir_busquedas.py).
Cada beat va a la lista de SU escena; «ID@s» = url + desde (cada vuelta a la lista avanza 9 s). Segundos de investigacion.md (✔ cuadro).
TRAMOS PROHIBIDOS: ICGVewBx0xU@40 y 600-720 salvo recortado (bandera), ≥ 742 · Qwv09QPEW_I 180-192 y 228 · l-39eQi0naU 105-120, 165, 195 ·
F38oDZd6DX0@75 · ItgjmNZgxjA ≥ 112 · lr-qA28Mz9Y 118-122 y 286 (Wunderwaffe pegada). Listas largas para que la vuelta no los alcance.
"""
import importlib.util
import json
import re
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

G = "Call of Duty Zombies all maps no commentary"
E = {
    "intro": ["ICGVewBx0xU@280", "ICGVewBx0xU@290", "6twqOolwhTA@30", "F38oDZd6DX0@10", "LJLXM0TQ8UQ@144"],
    "intro_b": [G, "Black Ops 1 zombies Five no commentary gameplay", "Buried Black Ops 2 zombies no commentary gameplay"],
    "p20": ["lr-qA28Mz9Y@244", "lr-qA28Mz9Y@248", "lr-qA28Mz9Y@256", "lr-qA28Mz9Y@262"],
    "p19": ["lr-qA28Mz9Y@124", "lr-qA28Mz9Y@128", "Five Black Ops zombies Pentagon no commentary gameplay"],
    "gracias1": ["Buried Black Ops 2 zombies no commentary gameplay", "Five Black Ops zombies no commentary gameplay"],
    "p18": ["lr-qA28Mz9Y@318", "lr-qA28Mz9Y@321", "Shi No Numa Black Ops zombies no commentary gameplay", "Monkey Bomb zombies Shi No Numa"],
    "p17": ["lr-qA28Mz9Y@356", "lr-qA28Mz9Y@362", "TranZit farm weapon locker fridge", "TranZit Die Rise weapon locker fridge"],
    "p16": ["lr-qA28Mz9Y@348", "TranZit bus route full loop no commentary", "lr-qA28Mz9Y@351", "TranZit bus depot no commentary"],
    "p15": ["Buried Black Ops 2 zombies no commentary gameplay", "Buried zombies game over", "TranZit zombies game over"],
    "p14": ["VLp1bWgBjEY@80", "VLp1bWgBjEY@180", "Double Tap Root Beer perk machine Black Ops zombies", "Black Ops 2 zombies Double Tap 2.0"],
    "p13": ["lr-qA28Mz9Y@196", "Deadshot Daiquiri perk machine Black Ops zombies", "Deadshot Daiquiri Black Ops 3 zombies", "lr-qA28Mz9Y@199"],
    "p12": ["lr-qA28Mz9Y@212", "lr-qA28Mz9Y@216", "Max Ammo power up zombies no commentary", "Town Black Ops 2 zombies no commentary gameplay"],
    "p11": ["lr-qA28Mz9Y@288", "lr-qA28Mz9Y@294", "Kino der Toten stage ladder", "Kino der Toten theater no commentary gameplay"],
    "meta1": ["Origins Black Ops 2 zombies no commentary gameplay", "Mob of the Dead no commentary gameplay"],
    "p10": ["OsT6urxja6c@30", "wH9SNcCwE14@110", "wH9SNcCwE14@120", "wH9SNcCwE14@130"],
    "p09": ["Qwv09QPEW_I@96", "Origins Black Ops 2 zombies no commentary gameplay", "Mob of the Dead no commentary gameplay", "Die Rise no commentary gameplay"],
    "p08": ["gqKW0Vakgbk@96", "gqKW0Vakgbk@112", "gqKW0Vakgbk@168", "Der Riese fly trap Elevate Your Senses"],
    "gracias2": ["Der Eisendrache Black Ops 3 zombies no commentary gameplay", "Black Ops 3 zombies no commentary gameplay"],
    "p07": ["ItgjmNZgxjA@64", "TranZit Olympia wall buy", "ItgjmNZgxjA@72", "ItgjmNZgxjA@80"],
    "p06": ["rjxXVBvos7E@20", "Mystery box teddy bear Black Ops zombies", "Shi No Numa mystery box ray gun", "Black Ops zombies mystery box moves"],
    "gracias3": ["Ascension Black Ops zombies no commentary gameplay", "Call of the Dead no commentary gameplay"],
    "p05": ["F38oDZd6DX0@225", "F38oDZd6DX0@245", "F38oDZd6DX0@265", "Moon Black Ops 1 zombies no commentary gameplay"],
    "p04": ["u8XudpKsy4Q@120", "Nuketown zombies bunker hatch", "l-39eQi0naU@75", "l-39eQi0naU@150", "Alpha Omega Black Ops 4 zombies bunker no commentary"],
    "p03": ["6twqOolwhTA@6", "Ascension red phone Black Ops zombies", "Vd6eEvV2vXM@240", "Vd6eEvV2vXM@180"],
    "p02": ["ICGVewBx0xU@285", "ICGVewBx0xU@676", "ICGVewBx0xU@688", "4VFugZ9kSOA@20", "4VFugZ9kSOA@80"],
    "p01": ["LJLXM0TQ8UQ@12", "LJLXM0TQ8UQ@36", "LJLXM0TQ8UQ@108", "LJLXM0TQ8UQ@144"],
    "p01b": ["Black Ops 4 zombies high round no commentary", "Black Ops 3 zombies round cap", "LJLXM0TQ8UQ@150"],
    "cierre": [G, "Kino der Toten no commentary gameplay", "Origins Black Ops 2 zombies no commentary gameplay"],
}
# CITAS (escena con post → (ID, segundo en que EMPIEZA lo que se oye)) — se rellenan con _citas.py (Whisper medium, 9-dic).
CITAS = {}   # p03 (Kennedy) y cierre: se rellenan con _citas.py (Whisper medium)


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
