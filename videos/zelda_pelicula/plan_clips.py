# -*- coding: utf-8 -*-
"""Plan de clips de zelda_pelicula (19-dic-2026; mecánica de navi_secretos): un clip real de YouTube por beat, elegido POR FRASE
del guion a partir de clips_catalogo.md (segundos mirados en hojas propias, 3 cuadros por clip). Cada beat toma el candidato de
su frase; si una frase se parte en varios beats, el siguiente sigue el mismo video donde terminó el anterior.
§R69: mientras la voz habla de algo, el clip es de ESO (Link que despierta y no habla, opciones de diálogo, Zelda de azul de BotW,
Ganondorf de TotK, la Trifuerza, Ganondorf con la Trifuerza del Poder, el tema de NES, la caricatura de 1989, el piloto de Imagi,
el tráiler de IGN). Lo que no tiene video (actores, Wes Ball, Imamura, fechas, taquilla de Mario, Sony, Netflix, Iwata) lleva un
clip de APOYO (tipo A) de Zelda y va con pegatina/MG encima (clips_catalogo.md).
Claves de frase = <id de escena>_<n> con n desde 0 (función frases()). El 22-dic entran escenas nuevas (intro, d1..dN) y
veredictos al final de cada fans_*: se AÑADEN claves aquí; las de abajo no cambian.

    python plan_clips.py      sin beats.json (antes de `tiempo`): comprueba las frases y escribe busquedas_frases.json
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
    # que Link hable: Link despierta sin decir nada · opciones de diálogo · Majora (Imamura) · Wes Ball
    "fans_voz_0": ("BOTW", 74), "fans_voz_1": ("BOTW", 326), "fans_voz_2": ("MMA", 2200), "fans_voz_3": ("TOTK", 140),
    # qué juego adaptan: murales · título de 1986 · rodaje (apoyo) · Zelda de azul · fotos de Nintendo (apoyo)
    "fans_juego_0": ("TOTK", 410), "fans_juego_1": ("NES", 1), "fans_juego_2": ("BOTW", 12815), "fans_juego_3": ("BOTW", 5390),
    "fans_juego_4": ("BOTW", 13170),
    # el villano: Ganondorf despierta · rótulo DEMON KING GANONDORF · la Trifuerza · Ganondorf con la Trifuerza del Poder
    "fans_ganon_0": ("TOTK", 26580), "fans_ganon_1": ("TOTK", 26660), "fans_ganon_2": ("CINE", 2908),
    "fans_ganon_3": ("CINE", 17708),
    # la música: ocarina · tema de NES de Koji Kondo · más NES
    "fans_musica_0": ("LPA", 9055), "fans_musica_1": ("NES", 118), "fans_musica_2": ("NES", 140),
    # quiénes: la pareja · Zelda (Bo Bragason) · Link (Ainsworth) · BotW 2017 · «Zelda campesina»
    "quienes_0": ("BOTW", 5590), "quienes_1": ("BOTW", 5480), "quienes_2": ("TOTK", 330), "quienes_3": ("BOTW", 288),
    "quienes_4": ("TOTK", 185),
    # equipo (apoyo)
    "equipo_0": ("CINE", 2280), "equipo_1": ("TOTK", 2040), "equipo_2": ("BOTW", 5655), "equipo_3": ("LPA", 3125),
    # fechas (apoyo)
    "fechas_0": ("MMA", 2316), "fechas_1": ("CINE", 2550), "fechas_2": ("LPA", 9145), "fechas_3": ("TOTK", 17215),
    "fechas_4": ("BOTW", 14695),
    # intentos: caricatura 1989 · piloto Imagi 2007 · tráiler de IGN 2008 (material ORIGINAL)
    "intentos_0": ("BOTW", 2795), "intentos_1": ("TOON", 677), "intentos_2": ("IMAGI", 55), "intentos_3": ("IGN", 104),
    "intentos_4": ("BOTW", 15340), "intentos_5": ("TOTK", 4013),
    "cierre_0": ("TOTK", 1240), "cierre_1": ("CINE", 8320),
    # ---- 22-dic: frases nuevas (intro, d1-d3 y veredictos al final de cada bloque) ----
    # gancho: castillo de Hyrule en el valle (BotW, desde la torre) · salto «To the Kingdom of Hyrule» · Link a caballo
    "intro_0": ("BOTW", 560), "intro_1": ("TOTK", 3036), "intro_2": ("TOTK", 4128),
    # lo que dijo Miyamoto: Zelda adulta (remake) · la Trifuerza «power, wisdom, and courage» · «it broke into three parts»
    "d1_0": ("CINE", 16815), "d1_1": ("CINE", 16700), "d1_2": ("CINE", 16748),
    # el mundo: panorámica de Hyrule · Luna de Sangre · islas del cielo · los pueblos (goron Yunobo)
    "d2_0": ("BOTW", 668), "d2_1": ("BOTW", 3535), "d2_2": ("TOTK", 1068), "d2_3": ("BOTW", 8303),
    # caras nuevas: campeones · Impa · Beedle con su mochila · el rey Rhoam vivo
    "d3_0": ("BOTW", 3884), "d3_1": ("BOTW", 2636), "d3_2": ("BEEDLE", 845), "d3_3": ("BOTW", 5703),
    # veredictos: Link callado (habla Navi) · Zelda de azul · Ganondorf gerudo · ocarina con pentagrama · la pareja · espada
    "fans_voz_4": ("CINE", 8864), "fans_juego_5": ("BOTW", 17276), "fans_ganon_4": ("TOTK", 20798),
    "fans_musica_3": ("CINE", 8074), "quienes_5": ("BOTW", 17201), "fechas_5": ("TOTK", 16948),
}
# beats que siguen una frase pero cuya continuación del clip no sirve (rellenar tras mirar previews/medios_*.jpg).
# Candidatos ya mirados en 3 cuadros:
#   fans_juego_3 2.º beat (Link de verde + silla de montar) = ("CINE", 9495): Link adulto de verde sobre Epona (9503 rótulo
#     «Kakariko Village» del juego). La silla con la Trifuerza no existe en ningún juego encontrado: foto del rodaje encima.
#   quienes_0 2.º beat (la continuación cae en el fundido blanco de 5604) = ("BOTW", 5611): Link y Zelda de azul en otro recuerdo.
#   fechas_4: si se parte, 14703 sigue Zelda (sin corte).
# 22-dic (mirados en el storyboard sb0, cuadro cada ~10 s; ver clips_catalogo.md):
#   d2_1 2.º beat («y una espada clavada en su pedestal en medio de unas ruinas») = ("CINE", 8273): la Espada Maestra en su
#     pedestal del Templo del Tiempo con el haz de luz (8275, 8285). Otra: ("BOTW", 7605) pedestal del Árbol Deku (7613).
#   d2_3 beats extra (la continuación de Yunobo cae en gameplay en 8322): rito = ("BOTW", 13064) Saki de plumas rosas y la
#     aldea Orni colgada (13077); zora = ("BOTW", 4447) rótulo «ZORA'S DOMAIN» y la ciudad azul (4456); desierto =
#     ("BOTW", 10426) desierto de Gerudo con construcciones al fondo (10430) — sin ruinas claras: tipo A.
#   d3_1 2.º beat («Y Beedle, el mercader de la mochila gigante…») = ("BEEDLE", 864): Beedle en su puesto (865 opciones de
#     diálogo del juego; 875 menú de la tienda encima).
#   d1_1 si se alarga: la Trifuerza sigue en pantalla hasta 16740 (crece).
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
