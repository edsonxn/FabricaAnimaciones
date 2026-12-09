# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_commonwealth_despues — copiado de wow_bandas_9dic/_promesas.py y adaptado (3-dic-2026):
  - promesas.md: PROMESAS EXPLÍCITAS (cada frase donde la voz describe o manda ver algo concreto: personaje, lugar, objeto,
    suceso, número) con el segundo EXACTO del fragmento, el beat (clip scene-NNN), lo que la capa enseña en ese momento y el
    veredicto mirado a mano (VISTO) + la tabla frase por frase.
  - previews/promesas_NN.jpg: el cuadro real (clip + capa de efectos) de cada promesa explícita en su segundo (12 por hoja).
  - escenas.md + previews/escenas_NN.jpg: los SUCESOS que la voz cuenta (R35) con tres cuadros seguidos (t, t+1, t+2) para
    ver si hay movimiento, y cuánto cambia el cuadro (dif. media de píxeles).
    python _promesas.py            (desde la carpeta del video)   ·   python _promesas.py --md   (solo los .md, sin cuadros)
Ventanas de las tomas 3D T7-T11 (otro hilo): lo que cae dentro sale «pendiente toma Tn» (no se arregla aquí)."""
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)   # el efectos.py del video, no nucleo/efectos.py

import json  # noqa: E402

import secuencia_fx as SF  # noqa: E402

capa = SF.cargar()
S = capa.S
tl = json.load(open("timeline.json", encoding="utf-8"))
FRASES = [(f["key"], f["t0"], f["t1"], f["texto"]) for e in tl["escenas"] for f in e["frases"]]
WORDS = {f["key"]: f["words"] for e in tl["escenas"] for f in e["frases"]}
mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"

PENDIENTES = {}   # (Mojave) 3-dic 16:50: T7-T11 ya renderizadas e integradas; sus 8 promesas (71, 72, 79, 80, 99, 130, 131, 138) miradas a mano en el cuadro final


def pendiente(t):
    return next((n for n, (a, b) in PENDIENTES.items() if a <= t < b), None)


def t_de(key, frag):
    """Segundo GLOBAL de la primera palabra de `frag` dentro de la frase `key` (la voz ya transcrita en timeline.json)."""
    ws = WORDS[key]
    pal = [SF._norm(w["w"]) for w in ws]
    ag = [w for w in (SF._norm(x) for x in frag.split()) if w]
    for i in range(len(pal) - len(ag) + 1):
        if all(pal[i + j] == ag[j] for j in range(len(ag))):
            return ws[i]["s"]
    raise SystemExit(f"_promesas: la frase {key} no dice «{frag}»")


def que_se_ve(t0, t1, con_rango=False):
    """FX visibles durante [t0, t1) (sin el fondo de marca)."""
    out = []
    for d in capa.fx:
        if d["tipo"] in ("mg", "pantalla", "imagen", "video") and d["de"] < t1 and d["a"] > t0:
            n = d.get("nombre") or d["tipo"]
            if d["tipo"] == "imagen":
                n = "tooltip/ficha de interfaz"
            out.append((n, d) if con_rango else n)
    if not con_rango:
        out += [f"rótulo «{r['texto']}»" for r in capa.rot if r["de"] < t1 and r["a"] > t0]
    return out


# PROMESAS EXPLÍCITAS: (frase, fragmento literal de la voz, qué debe enseñarlo, clave en lo que enseña la capa).
# clave «clip» = lo enseña el clip del beat (se mira en la hoja: veredicto en VISTO). Claves con «|» = cualquiera vale.
EXPL = [
    ("intro_0", "con vista a lo que queda de Boston", "radio de la Commonwealth / Boston", "radio saludo|clip"),
    ("intro_1", "un paladín de la Hermandad le confiesa a Maximus", "Xander y Maximus con la cara", "i_xander"),
    ("intro_1", "allá en casa estamos contra las cuerdas", "la cita en holocinta", "holocinta vertibird"),
    ("intro_3", "el nombre de un dirigible pintado en su casco", "el Prydwen", "c10_prydwen"),
    ("intro_3", "un ícono escondido en un tablero", "el ícono de Acadia (la serie no da cuadro del tablero)", "c7_acadia"),
    ("intro_3", "una canción que suena donde nadie la esperaba", "radio · pista de la canción", "radio pista"),
    ("linea_0", "cuando sales del Refugio ciento once", "Refugio 111", "l_refugio111"),
    ("c1_2", "las visiones de Mamá Murphy", "Mamá Murphy con la cara", "c1_murphy"),
    ("c1_3", "A los Minutemen", "naipe Minutemen", "visiones"),
    ("c1_4", "Y al Instituto", "naipe del Instituto que se agrieta", "visiones"),
    ("c1_5", "los saqueadores que atacan Concord", "Concord", "c1_concord|clip"),
    ("c1_6", "a un niño llamado Jared", "Jared", "c1_jared"),
    ("c1_7", "la sentaron sobre un Señor Mañoso flotante", "Señor Mañoso", "c1_mr_handy"),
    ("c2_1", "hay una cápsula de más", "criocápsula del 111", "c2_criocapsula|clip"),
    ("c2_1", "su terminal dice que el ocupante no aplica", "terminal NO APLICA", "terminal"),
    ("c2_2", "el parque histórico de Concord", "foto real del parque", "c2_concord_real"),
    ("c2_3", "su vecino más famoso: Codsworth", "Codsworth", "c2_codsworth"),
    ("c2_4", "Matt Berry hace de un actor", "Matt Berry como Sebastian Leslie", "c2_bartholomew"),
    ("c2_4", "por ciento ochenta y seis mil dólares", "contador 186 000 $", "contador la voz"),
    ("c2_5", "Gil nos saludó desde Sanctuary Hills", "tarjeta de Gil", "com_ugyd06"),
    ("c3_1", "el alcalde McDonough es un synth", "McDonough con la cara", "c3_mcdonough"),
    ("c3_2", "en Diamond City ondean las banderas", "Diamond City", "c3_diamond|clip"),
    ("c3_3", "este invadía Diamond City", "contenido cortado", "contenido cortado"),
    ("c3_5", "alguien lee la Guía de supervivencia", "la guía (serie)", "c3_guia"),
    ("c3_6", "Stiven nos escribió", "tarjeta de Stiven", "com_ugyium"),
    ("c3_6", "en la Radio de Diamond City, al locutor", "Travis", "c3_travis"),
    ("c4_1", "en realidad se llama John McDonough", "Hancock = John McDonough", "c4_hancock|hermanos hancock"),
    ("c4_3", "así que el Instituto sí lo cambió por un synth", "sello SYNTH", "hermanos hancock"),
    ("c4_4", "lo más parecido es Thaddeus", "Thaddeus", "c4_thaddeus"),
    ("c4_5", "Jesús nos escribió que los chistes", "tarjeta de Jesús", "com_ugxpys"),
    ("c5_1", "Ronaldo nos pidió saber más de los synths", "tarjeta de Ronaldo", "com_ugyiir"),
    ("c5_2", "Nick es un prototipo", "Nick con la cara", "c5_nick"),
    ("c5_3", "Y hubo otro prototipo de la misma tanda", "hermanos Nick ↔ DiMA", "hermanos nick"),
    ("c5_4", "inspirado en Humphrey Bogart", "foto de Bogart", "c5_bogart"),
    ("c5_5", "la de Stephen Russell", "Stephen Russell", "c5_russell|hermanos nick"),
    ("c6_1", "Es la zona cero", "Mar Resplandeciente / rads", "rads zona cero"),
    ("c6_2", "Ahí se esconde el doctor Virgil", "Virgil con la cara", "c6_virgil"),
    ("c6_4", "hay un cartel de se busca", "cartel de se busca", "c6_se_busca"),
    ("c7_1", "Y ahí vive DiMA", "DiMA", "c5_dima"),
    ("c7_2", "mató a la capitana Avery", "Avery", "c7_avery"),
    ("c7_4", "en el tablero del vertibird", "el vertibird del paladín", "c7_vertibird|clip"),
    ("c7_4", "Y uno es el de Acadia", "Acadia", "c7_acadia"),
    ("c7_6", "Goenji se suscribió desde Cuba", "tarjeta de Goenji", "com_ugz_rt"),
    ("c8_1", "Porter Gage junta a tres bandas", "Gage con la cara", "c8_gage"),
    ("c8_3", "Y el parque es una copia de Disneylandia", "Kiddie Kingdom", "c8_kiddie"),
    ("c8_3", "la leyenda de su cabeza congelada", "la cabeza congelada", "walt disney|clip"),
    ("c8_4", "Janey juega a Whac-a-Commie", "Whac-a-Commie (serie)", "c8_whac"),
    ("c8_5", "Luc nos escribió", "tarjeta de Luc", "com_ugzeky"),
    ("c9_1", "Cuando conoces a Preston Garvey", "Preston con la cara", "c8_preston"),
    ("c9_1", "recuperas El Castillo", "El Castillo", "c9_castillo"),
    ("c9_3", "Pablo nos escribió", "tarjeta de Pablo", "com_ugwriu"),
    ("c9_4", "cuando Carl toca el violín", "Carl / Radio Libertad", "radio libertad|clip"),
    ("subs_1", "solo tres están suscritas", "rejilla 3 de 100", "rejilla subs"),
    ("c10_1", "con el nombre clave de Patriot", "Patriot", "c10_patriot"),
    ("c10_2", "tienes que matar al Maestre Maxson", "Maxson con la cara", "c10_maxson"),
    ("c10_4", "Jesús nos escribió que él no dio la orden", "tarjeta de Jesús", "com_ugxpuz"),
    ("c11_2", "Y Shaun, el hijo synth", "Shaun niño con la cara", "c11_shaun"),
    ("c11_2", "Padre lo mandó hacer por capricho", "Padre", "c11_padre"),
    ("c12_1", "un synth hackea a Liberty Prime", "Liberty Prime", "c12_liberty"),
    ("c12_2", "en dieciséis episodios de la serie", "escaneo de palabras prohibidas", "palabras prohibidas"),
    ("c12_3", "cuando Lucy despliega la bandera", "Lucy y la bandera", "c12_lucy|clip"),
    ("c12_4", "un arma igual al Criolator", "Criolator", "c12_criolator"),
    ("c12_4", "se parece a la Mark veintiocho", "Mark 28", "c12_mark28"),
    ("c12_6", "Techhudd nos dijo", "tarjeta de Techhudd", "com_ugwd3z"),
    ("c13_1", "un dirigible aterriza en la base de la Hermandad", "el dirigible aterriza", "clip"),
    ("c13_3", "llega el paladín Xander Harkness", "Xander", "i_xander"),
    ("c13_3", "le presta a Maximus una servoarmadura", "servoarmadura", "c13_servo"),
    ("c13_4", "Viene por una fuente de fusión fría", "fusión fría", "c13_fusion"),
    ("c13_5", "Maximus lo mata con su propio supermartillo", "Xander muerto", "enemigo xander|clip"),
    ("c13_6", "Jorge Antonio tiene una teoría", "tarjeta de Jorge Antonio", "com_ugz6yc"),
    ("c13_7", "solo dos finales encajan", "matriz de finales", "matriz de finales"),
    ("mundo_1", "más de siete mil quinientos por ciento", "contador 7500 %", "contador 7500"),
    ("mundo_2", "Adán nos contó", "tarjeta de Adán", "com_ugxpzx"),
    ("mundo_3", "Todd Howard dijo", "Todd Howard", "m_todd"),
    ("mundo_4", "Aaron Paul se suma al reparto", "Aaron Paul", "m_aaron"),
]
_BIEN = "3-4,6-14,16-26,29-37,39-44,46-51,54-60,64-67,69-75"   # revisión de hojas 9-dic (subagente Opus); las demás se miran tras los arreglos
_VISTO_FILA = {}


def _filas(txt):
    out = []
    for x in txt.split(","):
        a, _, b = x.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


VISTO = {EXPL[n - 1][1]: "bien" for n in _filas(_BIEN)} if _BIEN else {}
VISTO.update({EXPL[n - 1][1]: v for n, v in _VISTO_FILA.items()})

# SUCESOS que la voz cuenta (R35): (frase, fragmento, suceso, clip que debería enseñarlo)
ESCENAS = [
    ("intro_1", "le confiesa a Maximus, en pleno vuelo", "Xander y Maximus en el vertibird (serie T2)", "clip de la serie"),
    ("c1_5", "los saqueadores que atacan Concord", "los saqueadores atacan Concord", "juego"),
    ("c3_2", "su director habla por la radio", "final del Instituto en Diamond City", "juego"),
    ("c6_1", "el hongo se vio desde Sanctuary", "la bomba cae sobre Boston (intro FO4)", "juego"),
    ("c7_2", "mató a la capitana Avery", "DiMA / Avery", "juego"),
    ("c10_2", "vuela el Instituto y también el Prydwen", "el Prydwen estalla", "juego"),
    ("c12_1", "el robot gigante derriba el Prydwen", "Liberty Prime derriba el Prydwen", "juego"),
    ("c12_3", "cuando Lucy despliega la bandera", "Lucy despliega la bandera (serie T1)", "clip de la serie"),
    ("c13_1", "un dirigible aterriza en la base", "el dirigible aterriza en San Fernando (serie T1 E1)", "clip de la serie"),
    ("c13_5", "Maximus lo mata con su propio supermartillo", "Maximus mata a Xander (serie T2)", "clip de la serie"),
]
VISTO_ESC = {}


def _proms():
    out = []
    for k, frag, debe, clave in EXPL:
        t = t_de(k, frag)
        ve = que_se_ve(t - .3, t + 2.5, con_rango=True)
        nombres = list(dict.fromkeys(n for n, _ in ve))
        txt = " · ".join(nombres).lower()
        alt = [c for c in clave.lower().split("|") if c != "clip"]
        hit = next((d for n, d in ve for c in alt if c in n.lower()), None)
        pend = pendiente(t)
        if pend and clave.startswith("toma 3d"):
            ok = f"pendiente toma {pend}"
        elif hit is not None:
            ok = "sí (capa)"
        elif "clip" in clave.split("|"):
            ok = "clip: mirar hoja"
        else:
            ok = "FALTA"
        if pend and not ok.startswith("pendiente"):
            ok += f" · en ventana {pend}"
        # cuadro: con el FX que lo cumple a medio camino de su entrada; si no, 1 s después del fragmento
        tf = max(t + .4, min(hit["de"] + 1.3, (hit["de"] + hit["a"]) / 2)) if hit is not None else t + 1.0
        out.append(dict(k=k, frag=frag, debe=debe, clave=clave, t=t, tf=tf, ve=nombres, ok=ok, beat=capa.beat_en(t + .05)["id"]))
    return out


def md(ps):
    with open("promesas.md", "w", encoding="utf-8") as f:
        f.write("# Promesas visuales — fo_commonwealth_despues\n\nGenerado por `_promesas.py` (R33/R34). Segundo = el de la primera palabra "
                "del fragmento; «lo que enseña la capa» = FX visibles de −0,3 s a +2,5 s; cuadro en `previews/promesas_NN.jpg` "
                "(número = fila). «visto» = mirado a mano en la hoja. Tomas 3D = sesión Atlas aparte.\n\n"
                "## PROMESAS EXPLÍCITAS (lo que la voz manda ver)\n\n| # | la voz | s | beat | debe enseñarlo | en la capa | auto | visto |\n"
                "|---|---|---|---|---|---|---|---|\n")
        for i, p in enumerate(ps):
            v = VISTO.get(p["frag"], "")
            f.write(f"| {i + 1} | {p['k']}: «{p['frag']}» | {mmss(p['t'])} | {p['beat'][6:]} | {p['debe']} | "
                    f"{' · '.join(p['ve']) or 'solo el clip'} | {p['ok']} | {v} |\n")
        falta = [i + 1 for i, p in enumerate(ps) if p["ok"].startswith("FALTA") or VISTO.get(p["frag"], "").startswith("MAL")]
        pend = [i + 1 for i, p in enumerate(ps) if p["ok"].startswith("pendiente")]
        f.write(f"\n**Resumen:** {len(ps)} promesas · FALTA/MAL: {falta or 'ninguna'} · pendientes de toma 3D: {pend}\n\n")
        f.write("## Frase por frase\n\nUna fila por frase: qué se ve mientras la dice (clip del beat + capa de efectos).\n\n"
                "| # | frase | s | beat | lo que se ve |\n|---|---|---|---|---|\n")
        for i, (k, t0, t1, tx) in enumerate(FRASES):
            b = capa.beat_en(t0 + .3)["id"]
            ve = " · ".join(dict.fromkeys(que_se_ve(t0, t1))) or "solo el clip"
            pend = " **(ventana " + ", ".join(n for n, (a, z) in PENDIENTES.items() if a < t1 and z > t0) + ")**" \
                if any(a < t1 and z > t0 for a, z in PENDIENTES.values()) else ""
            f.write(f"| {i + 1} | {k}: {tx[:70]}… | {mmss(t0)} | {b[6:]} | {ve}{pend} |\n")
    print("promesas.md:", len(ps), "promesas ·", len(FRASES), "frases")


def md_escenas(dif):
    with open("escenas.md", "w", encoding="utf-8") as f:
        f.write("# Escenas en movimiento — fo_commonwealth_despues (R35)\n\nSucesos que cuenta la voz y que vale la pena VER pasar. "
                "Cuadros en `previews/escenas_NN.jpg` (t, t+1 s, t+2 s del fragmento; dif = cambio medio de píxeles entre "
                "cuadros, ≈ 0 = imagen quieta).\n\n| # | s | frase | suceso | clip (beat · fuente) | dif | se ve | en movimiento | nota |\n"
                "|---|---|---|---|---|---|---|---|---|\n")
        for i, (k, frag, suc, deb) in enumerate(ESCENAS):
            t = t_de(k, frag)
            b = capa.beat_en(t + .05)
            fu = json.load(open("fuentes.json", encoding="utf-8")).get(b["id"], {})
            ve, mov, nota = VISTO_ESC.get(frag, ("?", "?", "mirar hoja"))
            pend = pendiente(t)
            if pend and ve == "?":
                ve, mov, nota = "pendiente", "-", f"pendiente toma {pend}"
            f.write(f"| {i + 1} | {mmss(t)} | {k}: «{frag}» | {suc} | {b['id'][6:]} · {fu.get('video', '?')}@{fu.get('desde', '?')} | "
                    f"{dif.get(frag, '-')} | {ve} | {mov} | {nota} |\n")
    print("escenas.md:", len(ESCENAS), "escenas")


def _legible(r):   # toma a medio escribir (render en curso) = «moov atom not found»: se salta como si faltara
    if not os.path.exists(r):
        return False
    c = cv2.VideoCapture(r)
    ok = c.isOpened() and c.read()[0]
    c.release()
    return ok


def cuadro(t, mw=480, mh=270):
    kb = next((j for j, b in enumerate(capa.bs) if b["t0"] <= t < b["t1"]), len(capa.bs) - 1)
    b = capa.bs[kb]
    f = capa.aplicar(capa.envolver(S._fuente(b, kb, True, capa), b).cuadro(t), t)
    return cv2.resize(f, (mw, mh), interpolation=cv2.INTER_AREA), b


def rotulo(m, txt):
    mh, mw = m.shape[:2]
    cv2.rectangle(m, (0, mh - 24), (mw, mh), (20, 18, 18), -1)
    cv2.putText(m, txt.encode("ascii", "replace").decode(), (5, mh - 7), cv2.FONT_HERSHEY_SIMPLEX, .42, (90, 214, 255), 1,
                cv2.LINE_AA)


def hojas(minis, base, cols, n):
    for h in range(0, len(minis), n):
        g = minis[h:h + n] + [np.zeros_like(minis[0])] * (-len(minis[h:h + n]) % cols)
        ruta = f"previews/{base}_{h // n + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack([np.hstack(g[i:i + cols]) for i in range(0, len(g), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(ruta)


def main():
    ps = _proms()
    faltan = [d for d in capa.fx if d["tipo"] == "video" and not _legible(d["ruta"])]
    if faltan:
        print("sin render todavía:", ", ".join(os.path.basename(d["ruta"]) for d in faltan))
        capa.fx = [d for d in capa.fx if d not in faltan]
    if "--md" in sys.argv:
        md(ps)
        dj = "previews/_escenas_dif.json"
        md_escenas(json.load(open(dj, encoding="utf-8")) if os.path.exists(dj) else {})
        return
    md(ps)
    import glob
    for viejo in glob.glob("previews/promesas_*.jpg") + glob.glob("previews/escenas_*.jpg"):
        os.remove(viejo)
    minis = []
    for i, p in enumerate(ps):
        m, b = cuadro(p["tf"])
        rotulo(m, f"{i + 1} {mmss(p['tf'])} {b['id'][6:]} {p['debe'][:44]}")
        minis.append(m)
    hojas(minis, "promesas", 4, 12)
    # escenas: tres cuadros seguidos por suceso (una fila por suceso, cuatro filas por hoja)
    filas, dif = [], {}
    for i, (k, frag, suc, _) in enumerate(ESCENAS):
        t = t_de(k, frag)
        cs = []
        for j, dt in enumerate((0.3, 1.3, 2.3)):
            m, b = cuadro(t + dt, 426, 240)
            cs.append(m)
        dif[frag] = round(float(np.mean([np.abs(cs[j + 1].astype(int) - cs[j].astype(int)).mean() for j in range(2)])), 1)
        for j, m in enumerate(cs):
            rotulo(m, f"E{i + 1} {mmss(t + (.3, 1.3, 2.3)[j])} {b['id'][6:]} {suc[:34] if j == 0 else ''} dif {dif[frag]}")
        filas.append(np.hstack(cs))
    for h in range(0, len(filas), 4):
        ruta = f"previews/escenas_{h // 4 + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack(filas[h:h + 4]), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(ruta)
    md_escenas(dif)
    json.dump(dif, open("previews/_escenas_dif.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
