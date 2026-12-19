# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_cambios_zombies (18-dic-2026; plantilla de cod_sin_resolver/_escribir_busquedas.py).
Cada beat va a la lista de SU escena; «ID@s» = url + desde (cada vuelta a la lista avanza 9 s). IDs de investigacion.md § A
(los «≈» se fijan al mirar la hoja de `medios`). SIN ESVÁSTICAS: WaW/BO1 de Nacht, Verrückt, Kino y Der Riese solo con cuadros limpios.
"""
import importlib.util
import json
import re
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

E = {
    "intro": ["urNYS0dO_Jk@8", "uck5hVy4H3E@35", "qwkOpdcmJRA@25", "ispPVtlMUus@50"],
    "intro_b": ["WuBtePfkduc@40", "Die Maschine gameplay no commentary", "pYrtpmyROzA@40", "gGBqX15N_hE@90"],
    "p20": ["d6kP0E_G90s@940", "ZXEhDYLWxzQ@420", "ZXEhDYLWxzQ@500", "d6kP0E_G90s@960"],
    "p19": ["-IDla5MNlZE@25", "UGG7fgDSfSA@40", "szhGQHMCNXk@30", "-IDla5MNlZE@60"],
    "p18": ["kjN8Jdr1GJI@700", "kjN8Jdr1GJI@760", "DejBl8JiBto@1200", "r1dDhOxGI54@13"],
    "p17": ["LDc9jTMV7PM@25", "1eTxKU2gLoQ@30", "s8caQBdnBNQ@40", "LDc9jTMV7PM@60"],
    "p16": ["-IDla5MNlZE@700", "szhGQHMCNXk@400", "G1h_MiyWTPc@300", "Die Maschine gameplay no commentary"],
    "p15": ["x_bSq5mSlLY@60", "Deadshot Daiquiri black ops PC", "kZwzoTjvU8g@900"],
    "p14": ["QTKXGyO9F-M@10", "BeV3yxB9N_A@15", "ejV4Tw-C6M4@120", "QTKXGyO9F-M@40"],
    "p13": ["WuBtePfkduc@300", "szhGQHMCNXk@200", "WuBtePfkduc@600"],
    "p13b": ["WuBtePfkduc@900", "UGG7fgDSfSA@300", "12mj1R5RMWQ@200"],
    "p12": ["X8Phw0SmQ8Q@60", "y4cAsErEYQU@60", "X8Phw0SmQ8Q@300", "y4cAsErEYQU@300"],
    "p11": ["siLvHZLvTWg@300", "hxQxPV5PoMo@30", "2iFXDk_uzyA@20", "siLvHZLvTWg@900"],
    "p10": ["pkR-6AlHzSs@60", "B9Hy8fjy2TM@5", "fELZzbY6P5c@1535", "gGBqX15N_hE@200"],
    "meta1": ["QrjHN0h0w88@300", "gGBqX15N_hE@600", "zN9aBiX62DQ@900"],
    "p09": ["Y3pURqEtYHY@15", "pYrtpmyROzA@30", "nUe4V9Ee74w@60", "pYrtpmyROzA@300"],
    "p08": ["vwDeXZQQkM8@200", "_OvtxCJETXU@60", "5YQXGeJ-wOw@300", "vwDeXZQQkM8@600"],
    "p07": ["0HUfdZduM30@20", "SB2E8lIgDhw@60", "zN9aBiX62DQ@300", "oq1_YjO9iEM@1320"],
    "p06": ["kZwzoTjvU8g@30", "285kN295nwM@30", "ZdfZ51QIWSk@60", "M2b6hgU8SVY@60"],
    "p05": ["zBiqfXZL8Uw@751", "obUGHNg7I0E@10", "b4AfYfvN-Cs@20", "xWhA9pvRpYQ@20"],
    "p04": ["RwRtaIw3E2w@60", "MchTK9zA6_I@5", "V0T0zAbjmds@0", "RwRtaIw3E2w@300"],
    "p03": ["urNYS0dO_Jk@20", "uck5hVy4H3E@50", "Origins zombies intro cutscene", "ispPVtlMUus@120"],
    "p02": ["g8J13A0hCYw@20", "9zBAT8ThH6A@31", "7sw0eyaFBH4@20", "rdznB59MNAo@600"],
    "p01": ["ESCEixYoqqM@12", "Zj4rrMSvSDA@10", "4-bDqV-HGkk@40", "WuBtePfkduc@1200", "WuBtePfkduc@1500"],
    "cierre": ["QrjHN0h0w88@900", "pYrtpmyROzA@1200", "kZwzoTjvU8g@1500"],
}
# FIJO (18-dic, revisión de hojas medios_01-09 por revisor Opus): beat → «ID@s» o búsqueda; pisa la lista de la escena.
FIJO = {
    "scene-004": "sErHUkTdR6Y@60",                # era otro mapa (bosque nevado)
    "scene-009": "d6kP0E_G90s@700", "scene-023": "1eTxKU2gLoQ@120", "scene-078": "kZwzoTjvU8g@120",  # ffmpeg falló 3 veces
    "scene-018": "DejBl8JiBto@300",                                # Nacht de iPhone (el de 1200 era Shi No Numa → 019)
    "scene-019": "DejBl8JiBto@1200",                               # Shi No Numa iPhone + Wunderwaffe
    "scene-031": "kZwzoTjvU8g@900", "scene-093": "uck5hVy4H3E@136",  # 093: era el meteorito ROJO con la frase «es azul»                                 # el otro tenía infografía encima
    "scene-039": "HoajhqCQRF0@120",                                # Nacht de BO1 (era The Giant)
    "scene-042": "uKJ84pa7kbg@600",           # menú / lobby
    "scene-044": "WolRlQSsPMg@15",                  # menú de opciones
    "scene-046": "6kPoPl9xBeg@5",           # lobby
    "scene-049": "siLvHZLvTWg@1200",                                 # esvástica + rótulos
    "scene-050": "hxQxPV5PoMo@120",                                # menús
    "scene-055": "fELZzbY6P5c@1560",                               # tarjeta de texto en el primer cuadro
    "scene-061": "Y3pURqEtYHY@90",                                # esvástica (era Kino)
    "scene-062": "pYrtpmyROzA@90", "scene-066": "pYrtpmyROzA@150", # pantalla de carga fija
    "scene-073": "oq1_YjO9iEM@1320",                               # Classified (era Five) — rótulo abajo → recorte
    "scene-075": "SB2E8lIgDhw@60",                                 # Five de BO1 (era Classified)
    "scene-085": "d6kP0E_G90s@500", "scene-087": "RwRtaIw3E2w@250",  # 087: era la pantalla de carga congelada 10 s                                # WaW (era The Giant)
    "scene-088": "RwRtaIw3E2w@140", "scene-089": "RwRtaIw3E2w@100", "scene-091": "RwRtaIw3E2w@400",  # iPhone: pantalla de inicio / cámara
    "scene-095": "urNYS0dO_Jk@18",                                 # menú de pausa
    "scene-103": "WuBtePfkduc@300", "scene-105": "WuBtePfkduc@900", # cómic fijo / ffmpeg
    "scene-106": "pYrtpmyROzA@600",                                # negro
}
# CITAS (escena con post → (ID, segundo en que EMPIEZA lo que se oye)): los cuatro hablando en el Nacht de BO1
# (szhGQHMCNXk, audio del juego sin comentario); el segundo se fija con Whisper (_citas.py) antes de `bajar`.
CITAS = {"p13": ("szhGQHMCNXk", 94.0)}   # «Will rush it and take them all with me» (94,4-96,8, _citas.log)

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
