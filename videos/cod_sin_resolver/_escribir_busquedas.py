# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_sin_resolver (17-dic-2026; copia de cod_mitos_zombies/_escribir_busquedas.py).
Cada beat va a la lista de SU escena; «ID@s» = url + desde (cada vuelta a la lista avanza 9 s). Segundos de investigacion.md (✔ cuadro).
TRAMOS PROHIBIDOS (investigacion.md § E): 0Ih1NmNLn7M 440-470, 540-560, 670-690, 1875, 2120-2290, 2620-2630, 2728-2740 ·
0jkwrP92018 1000-1010, 1080-1092, 1380-1440, 1690-1720, 1855-1865, 2330-2340 · HC9m-dtanZI 485-492, 535, 540-562 (gemelas) ·
2M4ZknQZYJ0 66, 78, 87-100 · WqIxO8-dzhg 60-90, 493-611 · 7zqecIZDYqs 0-130, 145, 205, 300-325, ≥ 360 · oZ9OALvmtR8 126, 144, 216-342, ≥ 450 ·
1ZhuL2aVIm0 24-40, 240-252, 288.
"""
import importlib.util
import json
import re
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

G = "Call of Duty Zombies all maps no commentary"
E = {
    "intro": ["0Ih1NmNLn7M@2608", "2M4ZknQZYJ0@69", "hPDoshMEJhE@110", "0Ih1NmNLn7M@2764"],
    "intro_b": ["The Giant Black Ops 3 zombies no commentary gameplay", "Origins giant robot walking no commentary", G],
    "p20": ["1ZhuL2aVIm0@70", "1ZhuL2aVIm0@130", "1ZhuL2aVIm0@150", "black ops 7 zombies glowing green enchanted zombie no commentary"],
    "p19": ["2M4ZknQZYJ0@69", "Five Black Ops zombies war room no commentary gameplay", "Five Black Ops zombies Pentagon no commentary gameplay"],
    "p18": ["0jkwrP92018@2590", "0jkwrP92018@2560", "0jkwrP92018@1560", "The Final Reich WWII zombies no commentary gameplay"],
    "p17": ["7zqecIZDYqs@175", "7zqecIZDYqs@190", "revelations kino der toten projector screen no commentary", "Revelations Black Ops 3 zombies no commentary gameplay"],
    "gracias1": ["Mob of the Dead no commentary gameplay", "Black Ops 3 zombies no commentary gameplay"],
    "p16": ["oZ9OALvmtR8@90", "oZ9OALvmtR8@36", "oZ9OALvmtR8@108", "Blood of the Dead Black Ops 4 zombies no commentary gameplay"],
    "p15": ["hPDoshMEJhE@50", "hPDoshMEJhE@70", "hPDoshMEJhE@110", "hPDoshMEJhE@130"],
    "p14": ["v_y8HDVbiWw@8", "v_y8HDVbiWw@18", "Black Ops Cold War zombies trials machine no commentary", "Die Maschine Cold War zombies no commentary gameplay"],
    "p13": ["0jkwrP92018@1028", "0jkwrP92018@1112", "0jkwrP92018@1168", "Rave in the Redwoods zombies no commentary gameplay"],
    "p12": ["Town Black Ops 2 zombies gameplay no commentary", "Der Riese World at War zombies gameplay no commentary", "Town Black Ops 2 zombies no commentary gameplay"],
    "p11": ["0jkwrP92018@1748", "0jkwrP92018@1776", "0jkwrP92018@1804"],
    "meta1": ["Origins Black Ops 2 zombies no commentary gameplay", "Kino der Toten no commentary gameplay"],
    "p10": ["0jkwrP92018@330", "0jkwrP92018@470", "0jkwrP92018@820", "Der Eisendrache castle no commentary gameplay"],
    "p09": ["7zqecIZDYqs@235", "Revelations Black Ops 3 zombies no commentary gameplay", "Revelations power up insta kill no commentary"],
    "gracias2": ["The Giant Black Ops 3 zombies no commentary gameplay", "Der Riese no commentary gameplay"],
    "p08": ["0jkwrP92018@1476", "0jkwrP92018@1616", "0jkwrP92018@1644"],
    "p07": ["HC9m-dtanZI@495", "HC9m-dtanZI@514", "HC9m-dtanZI@523", "HC9m-dtanZI@503"],
    "p06": ["0Ih1NmNLn7M@1080", "0Ih1NmNLn7M@990", "0Ih1NmNLn7M@1035"],
    "gracias3": ["Black Ops 3 zombies high round no commentary", "Shadows of Evil no commentary gameplay"],
    "p05": ["0Ih1NmNLn7M@270", "0Ih1NmNLn7M@360", "0Ih1NmNLn7M@585", "0Ih1NmNLn7M@45"],
    "p04": ["0Ih1NmNLn7M@1600", "0Ih1NmNLn7M@1545", "0Ih1NmNLn7M@1765", "0Ih1NmNLn7M@1380"],
    "gracias4": ["Verruckt zombies no commentary gameplay", "Verruckt World at War zombies gameplay"],
    "p03": ["WqIxO8-dzhg@430", "Kino der Toten Zombies Chronicles no commentary gameplay"],
    "p03b": ["Kino der Toten Zombies Chronicles no commentary gameplay", "Kino der Toten Black Ops zombies gameplay no commentary"],
    "p02": ["0Ih1NmNLn7M@720", "0Ih1NmNLn7M@855", "WqIxO8-dzhg@100"],
    "p02b": ["Moon Zombies Chronicles no commentary gameplay", "0Ih1NmNLn7M@740"],
    "p01": ["0Ih1NmNLn7M@2608", "0Ih1NmNLn7M@2656", "0Ih1NmNLn7M@2572", "0Ih1NmNLn7M@2764", "0Ih1NmNLn7M@2788"],
    "cierre": ["Origins Black Ops 2 zombies no commentary gameplay", "Kino der Toten no commentary gameplay", "Moon Black Ops zombies no commentary gameplay"],
}
# CITAS (escena con post → (ID, segundo en que EMPIEZA lo que se oye)): susurros de la puerta marrón de Kino y canto de la grieta
# de Moon (investigacion.md § D; se afinan con _citas.py / Whisper antes de la mezcla)
CITAS = {"p03": ("WqIxO8-dzhg", 395.0), "p02": ("WqIxO8-dzhg", 115.0)}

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
