# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_bo3_cortado (9-dic-2026; copia de cod_zombies_eliminado/_escribir_busquedas.py).
Cada beat va a la lista de SU escena (se busca su texto en guion.py); «ID@s» = url + desde (si la escena usa el mismo ID varias
veces, cada beat avanza 9 s). Segundos de investigacion.md (✔ cuadro). Los documentos filtrados de los videos ajenos solo como
fondo breve: la frase clave va rehecha como MG propio en efectos.py. SOLO Black Ops 3.
TRAMOS PROHIBIDOS: LEhXKgjxxHo@488 (meme con actor real) · u6-m_hezO3Q ≥ 760 · -3ryJzQ_MMw@370 y ≥ 928 · NVTylsJHHnw ≥ 749, 590, 700 ·
2Dr7ipoQMTs@85. Por eso ninguna lista de esos IDs empieza a < 15 s de un tramo prohibido ni se repite tanto como para alcanzarlo.
"""
import importlib.util
import json
import re
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

SOE = "Shadows of Evil Black Ops 3 zombies gameplay no commentary"
E = {
    "intro": ["LEhXKgjxxHo@380", "LEhXKgjxxHo@436", "LEhXKgjxxHo@1065", "u4_8ursZ_0E@700", "NVTylsJHHnw@395"],
    "intro_b": ["2Dr7ipoQMTs@1495", SOE, "Black Ops 3 zombies all maps no commentary"],
    "p20": ["LEhXKgjxxHo@1065", "LEhXKgjxxHo@1075", "Shadows of Evil mystery box no commentary", SOE],
    "p19": ["LEhXKgjxxHo@760", "LEhXKgjxxHo@700", SOE],
    "gracias1": ["Shadows of Evil Morg City no commentary", SOE],
    "p18": ["LEhXKgjxxHo@600", "LEhXKgjxxHo@590", "Shadows of Evil Li'l Arnie upgrade", SOE],
    "p17": ["Gorod Krovi GKZ-45 Mk3 no commentary", "Revelations Black Ops 3 zombies no commentary", "Revelations Ray Gun Mark 2"],
    "p16": ["NVTylsJHHnw@12", "NVTylsJHHnw@35", "75VMJ0nU5yU@500", "Black Ops 3 zombies menu"],
    "p15": ["LEhXKgjxxHo@1010", "LEhXKgjxxHo@1040", "Black Ops 3 zombies alternate ammo types", "Black Ops 3 zombies Pack a Punch"],
    "crit1": ["Black Ops 3 zombies Kino der Toten no commentary", "Revelations Black Ops 3 zombies no commentary"],
    "p14": ["a0YJk2fzUaQ@425", "a0YJk2fzUaQ@480", "Zetsubou No Shima no commentary gameplay", "Zetsubou No Shima greenhouse plants"],
    "p13": ["5JFMJUQ-m4o@300", "5JFMJUQ-m4o@320", "5JFMJUQ-m4o@350", "Der Eisendrache floating bridge"],
    "p12": ["5JFMJUQ-m4o@540", "5JFMJUQ-m4o@350", "Der Eisendrache Pack a Punch pylons", "Der Eisendrache no commentary gameplay"],
    "gracias2": ["Black Ops 3 Kino der Toten zombies no commentary", "Revelations Kino der Toten area"],
    "p11": ["lNPrvLwI2fQ@175", "lNPrvLwI2fQ@240", "lNPrvLwI2fQ@370", "lNPrvLwI2fQ@410"],
    "p10": ["u4_8ursZ_0E@965", "u4_8ursZ_0E@985", "u4_8ursZ_0E@940", "Gorod Krovi dragon no commentary"],
    "gracias3": ["Gorod Krovi no commentary gameplay", "Black Ops 3 zombies no commentary gameplay"],
    "p09": ["NVTylsJHHnw@395", "NVTylsJHHnw@410", "Revelations chicken eggs Kino portal", "Revelations Black Ops 3 zombies no commentary"],
    "p08": ["I-2VgPVKDaU@90", "I-2VgPVKDaU@120", "Guard of Fafnir shield Gorod Krovi", "Der Eisendrache rocket shield"],
    "p08b": ["Black Ops 3 Nightmares mode intro", "Black Ops 3 Nightmares no commentary"],
    "p07": ["a0YJk2fzUaQ@535", "a0YJk2fzUaQ@555", "a0YJk2fzUaQ@640", "Zetsubou No Shima spiders no commentary"],
    "p06": ["u6-m_hezO3Q@590", "Revelations bow holder Der Eisendrache", "Der Eisendrache bows no commentary"],
    "gracias4": ["Black Ops 3 zombies Origins remastered no commentary", "Black Ops 3 zombies no commentary gameplay"],
    "p05": ["u6-m_hezO3Q@320", "u6-m_hezO3Q@345", "u6-m_hezO3Q@450", "u6-m_hezO3Q@530"],
    "p04": ["2Dr7ipoQMTs@1360", "2Dr7ipoQMTs@1495", "2Dr7ipoQMTs@1545", "LEhXKgjxxHo@1090", SOE],
    "p03": ["-3ryJzQ_MMw@460", "-3ryJzQ_MMw@520", "-3ryJzQ_MMw@580", "-3ryJzQ_MMw@640", "-3ryJzQ_MMw@345"],
    "p02": ["u4_8ursZ_0E@700", "u4_8ursZ_0E@730", "u4_8ursZ_0E@770", "Gorod Krovi mech no commentary"],
    "p01": ["Shadows of Evil Apothicon Servant no commentary", "LEhXKgjxxHo@380"],
    "p01b": ["LEhXKgjxxHo@436", "LEhXKgjxxHo@446", "LEhXKgjxxHo@503", "p7ZjCmoLIbE@55", "Shadows of Evil Margwa heart easter egg"],
    "cierre": ["Black Ops 3 zombies all maps no commentary", "Revelations ending cutscene", SOE],
}
# CITAS (escena con post → (ID, segundo en que EMPIEZA lo que se oye)) — se rellenan con _citas.py (Whisper medium, 9-dic).
# Solo las que tienen IMAGEN útil; p17 (Dempsey, video de solo audio) y p09 (la gallina: imagen = icono de NVTylsJHHnw) llevan su clip normal en el hueco.
CITAS = {"p01": ("vFkADNoWASQ", 92.0)}   # voz apoticón (sin palabras para Whisper: 92-98 s, se comprueba en citas_audio.mp3)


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
        """Busca solo desde la escena actual en adelante (la intro y p01b comparten «guardaba luto»)."""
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
