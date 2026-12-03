# -*- coding: utf-8 -*-
"""Las 3 voces de la votación narran POR TURNOS (4 partes cada una) e INTERACTÚAN en cada relevo (el usuario, 2-dic-2026).
Parte escenas donde el corte cae a media escena (id nuevo = id + "b"), mete las escenas `relevo_N`, reescribe NARRA/VOZ_POR_FRASE,
los tramos de música, las claves de atlas/tomas.py, y acomoda voz/cands (Eleven que sigue Eleven = se renombra; Applio = toma
vieja de voz_applio_jorge/ si el texto es el mismo; Profeta = se borra para generarla). Idempotente: no corre dos veces.
Uso: python _turnos.py   (desde C:\\FabricaAnimaciones o la carpeta del video)"""
import json
import os
import re
import shutil

V = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(V, "guion.py")
s = open(G, encoding="utf-8").read()
if "relevo_1" in s:
    raise SystemExit("ya aplicado")

# 1) cortes a media escena: (escena, índice donde empieza la segunda mitad)
SPLITS = [("t_puerta", 6), ("h_rey", 6), ("o_alianza1", 2), ("o_alianza2", 9), ("o_horda", 7), ("prep2", 3)]

# 2) partes (escenas en orden) y quién narra cada una
PARTES = [
    ("Remy Eleven", ["intro", "t_donde", "t_lore"]),
    ("Remy Applio", ["t_jefes", "t_puerta"]),
    ("el Profeta", ["t_puertab", "overgear"]),
    ("Remy Eleven", ["h_donde", "h_lore"]),
    ("Remy Applio", ["h_jefes", "burla1", "h_rey"]),
    ("el Profeta", ["h_reyb", "o_guarida", "o_prestor", "o_alianza1"]),
    ("Remy Eleven", ["o_alianza1b", "o_alianza2"]),
    ("Remy Applio", ["o_alianza2b", "gracias1", "o_horda"]),
    ("el Profeta", ["o_hordab", "burla2"]),
    ("Remy Eleven", ["o_fases"]),
    ("Remy Applio", ["prep", "gracias2", "prep2"]),
    ("el Profeta", ["prep2b", "cierre"]),
]
E_, A_, P_ = "Remy Eleven", "Remy Applio", "el Profeta"
# 3) relevos: van ANTES de la primera escena de la parte i (i >= 1); (voz, frase). Applio: sin corchetes, < 200, sin inglés.
RELEVOS = {
    1: [(E_, "Y para que puedas comparar, el veterano abre con los jefes. Todo tuyo, Remy de siempre."),
        (A_, "Gracias, Remy nuevo. Yo llevo años diciendo nombres de jefes en este canal, así que esto es como volver a casa.")],
    2: [(A_, "Y ahora viene la parte de la puerta, que es la más enredada de esta banda. Profeta, ¿te animas?"),
        (P_, "Me animo a todo. Hablas como si una puerta pudiera detenerme. Sigamos.")],
    3: [(P_, "La cima del Hyjal es una montaña, y las montañas me quedan bien. Pero se la dejo al nuevo. Que aprenda."),
        (E_, "[amused] Gracias por la confianza, Profeta. Y tranquilo, que aprendo rápido.")],
    4: [(E_, "Y ahora vienen trece nombres seguidos. Veterano, esto es lo tuyo."),
        (A_, "Trece nombres, y sin acento francés. Esta vez Microsoft no me va a arruinar el momento.")],
    5: [(A_, "Un legendario merece una voz a su altura. Profeta, adelante, que tú sí suenas a bastón de dos manos."),
        (P_, "Lo tomo como un cumplido. Ese legendario, entonces.")],
    6: [(P_, "La Alianza camina mucho para esta cadena. Que la camine el nuevo. Yo no camino."),
        (E_, "[sighs] Claro, Profeta. Tú solo apareces. Bueno, seguimos con la Alianza.")],
    7: [(E_, "El final de la cadena de la Alianza se lo dejo al veterano. Él estuvo en este canal antes que yo."),
        (A_, "Y sigo aquí. Me retiraron la voz base, pero no las ganas. Vamos con el final de la cadena.")],
    8: [(A_, "Y ahora viene la prueba de los cráneos, con cuatro dragones. Profeta, esos son de tu tamaño."),
        (P_, "Los dragones me escuchan con respeto. Sus cráneos, todavía más.")],
    9: [(P_, "Las fases de Onyxia piden calma. Por eso se las doy al nuevo: así aprende a tenerle miedo a algo."),
        (E_, "[deadpan] Muy amable, Profeta. Entremos a la guarida.")],
    10: [(E_, "Y para prepararte, nadie mejor que el que ya vivió todo esto en el canal. Veterano, tuyo."),
         (A_, "Prepararse es lo mío. Yo me preparé para todo, menos para que Microsoft me cambiara el acento.")],
    11: [(A_, "Y el último punto es el botín. Profeta, cuéntales tú, que a mí me da tristeza no poder prometer nada."),
         (P_, "Yo no prometo. Yo anuncio. Y esto es lo que se sabe del botín.")],
}
FIJAS = {"voces_3": A_, "voces_4": P_, "cierre_4": E_, "cierre_5": A_, "cierre_6": P_}   # la votación conserva su voz

# --- partir escenas en el texto de guion.py (cada escena = {"id": '<id>', "frases": [ ... ]},)
def bloque(esc_id):
    m = re.search(r"    \{\"id\": '" + re.escape(esc_id) + r"',(?P<extra>[^\[\n]*?) \"frases\": \[\n(?P<cuerpo>.*?)\n    \]\},\n", s, re.S)
    assert m, esc_id
    return m

mapa = {}   # clave vieja -> clave nueva
for esc, k in SPLITS:
    m = bloque(esc)
    lineas = m.group("cuerpo").split("\n")
    # cada frase es una línea que empieza con 8 espacios y comilla
    assert all(l.startswith("        ") for l in lineas), esc
    assert len(lineas) > k, (esc, len(lineas))
    a, b = lineas[:k], lineas[k:]
    for j in range(len(b)):
        mapa[f"{esc}_{k + j}"] = f"{esc}b_{j}"
    nuevo = ("    {\"id\": '" + esc + "', \"frases\": [\n" + "\n".join(a) + "\n    ]},\n"
             + "    {\"id\": '" + esc + "b'," + m.group("extra") + " \"frases\": [\n" + "\n".join(b) + "\n    ]},\n")   # la pausa "post" va al final
    s = s[:m.start()] + nuevo + s[m.end():]

# --- insertar relevos antes de la primera escena de cada parte
def lit(t):
    return "'" + t.replace("\\", "\\\\").replace("'", "\\'") + "'"
for i, frases in RELEVOS.items():
    primera = PARTES[i][1][0]
    m = bloque(primera)
    esc = "    {\"id\": 'relevo_" + str(i) + "', \"frases\": [\n" + "\n".join("        " + lit(t) + "," for _, t in frases) + "\n    ]},\n"
    s = s[:m.start()] + esc + s[m.start():]

# --- voces_5: anunciar los turnos (y la transición a los jefes la hace relevo_1)
viejo = "'Vota en los comentarios: uno, dos o tres. La que tenga más votos narra el siguiente video. Y ahora sí, los jefes.',"
assert viejo in s
s = s.replace(viejo, "'Y para que compares, hoy las tres narramos este video por turnos. Vota en los comentarios: uno, dos o tres. La que gane narra el siguiente.',")

# --- NARRA / VOZ_POR_FRASE
viejo = re.search(r"^_POR_FRASE = \{[^\n]*\}\nNARRA = [^\n]*\n", s, re.M).group(0)
narra_esc = {}
for voz, escs in PARTES:
    for e in escs:
        narra_esc[e] = voz
lineas = ["_POR_ESCENA = {   # 4 partes por voz, por turnos (el usuario, 2-dic-2026); relevos y votación aparte"]
for voz, escs in PARTES:
    lineas.append("    " + ", ".join(f"'{e}': '{voz}'" for e in escs) + ",")
lineas.append("}")
pf = {**FIJAS}
for i, frases in RELEVOS.items():
    for j, (voz, _) in enumerate(frases):
        pf[f"relevo_{i}_{j}"] = voz
lineas.append("_POR_FRASE = " + json.dumps(pf, ensure_ascii=False))
lineas.append("NARRA = {f\"{_e['id']}_{_i}\": _POR_FRASE.get(f\"{_e['id']}_{_i}\", _POR_ESCENA.get(_e['id'], \"Remy Eleven\"))\n"
              "         for _e in ESCENAS for _i in range(len(_e[\"frases\"]))}")
s = s.replace(viejo, "\n".join(lineas) + "\n")

# --- tramos de música: cada escena nueva va en el tramo de la escena que la precede
s = s.replace("'Microsoft': ", "'Microsoft': ")   # (no-op; FONETICA abajo)
ids_orden = re.findall(r"    \{\"id\": '([^']+)',", s)
def tramo_de(e, tramos):
    for t in tramos:
        if e in t:
            return t
    return None
mt = re.search(r"tramos=\[.*?\n    \],", s, re.S)
tramos_txt = mt.group(0)
listas = [eval(x) for x in re.findall(r"\((\[[^\]]*\])", tramos_txt)]
for idx, e in enumerate(ids_orden):
    if tramo_de(e, listas) is None:
        prev = ids_orden[idx - 1]
        t = tramo_de(prev, listas)
        t.insert(t.index(prev) + 1, e)
nuevo_txt = tramos_txt
for viejo_l, nuevo_l in zip(re.findall(r"\((\[[^\]]*\])", tramos_txt), listas):
    nuevo_txt = nuevo_txt.replace("(" + viejo_l + ",", "(" + repr(nuevo_l) + ",", 1)
s = s.replace(tramos_txt, nuevo_txt)

# FONETICA_APPLIO: Microsoft con Jorge (monolingüe español)
s = s.replace('"Remy": "Rémi",', '"Remy": "Rémi", "Microsoft": "Máicrosoft",', 1)
open(G, "w", encoding="utf-8").write(s)
json.dump(mapa, open(os.path.join(V, "_mapa_claves_turnos.json"), "w"), indent=1)
print("guion listo;", len(mapa), "claves movidas")

# --- atlas/tomas.py: claves movidas
T = os.path.join(V, "atlas", "tomas.py")
t = open(T, encoding="utf-8").read()
n = 0
for a, b in sorted(mapa.items(), key=lambda x: -len(x[0])):
    t, k = re.subn(r"([\"'])" + re.escape(a) + r"([\"'])", r"\g<1>" + b + r"\g<2>", t)
    n += k
open(T, "w", encoding="utf-8").write(t)
print("tomas.py:", n, "referencias cambiadas")
