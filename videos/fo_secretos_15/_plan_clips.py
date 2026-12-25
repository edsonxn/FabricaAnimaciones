# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE (no por beat): cada plano entra en la palabra que lo nombra. Escribe cortes.json para _cortar.py.
  python _plan_clips.py            valida y escribe cortes.json (necesita timeline.json y beats.json)
  python _plan_clips.py --prov     solo valida con atlas/_tl_prov.json
PLAN[frase] = [(ancla o "", archivo de bodega sin ia_, segundo, fin útil), …]   · «=» al final de la nota: repetición a propósito"""
import json, os, re, subprocess, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
PLAN = {
 "intro_0": [("", "yermo_fo3_2", 1, 34)],
 "intro_1": [("", "metro_vagon_1", 5.8, 9), ("Se cierran", "metro_vagon_1", 17.6, 20.8), ("arranca", "metro_viaje_1", 2, 17)],
 "intro_2": [("", "metro_estacion_1", 25, 30), ("Y el que la lleva", "metro_vagon_2", 30, 34)],
 "intro_3": [("", "nv_strip_cine_1", 2, 20), ("El tren es", "metro_viaje_1", 8, 17), ("Empezamos con", "nv_strip_e3_1", 32, 44)],
 "p15_0": [("", "nv_strip_2", 0.5, 5), ("de Mister", "nv_house_1", 0, 3)],
 "p15_1": [('', '_mdvSD8pMPI', 20, 58)],
 "p15_2": [("", "nv_strip_e3_2", 5, 34)],
 "p15_3": [("", "nv_strip_e3_2", 17, 34)],
 "p15_4": [('', 'nv_dm_intro_2', 13.3, 22), ('Insurgent, tú', '_mdvSD8pMPI', 471, 481)],
 "p15_5": [('', '_mdvSD8pMPI', 558.9, 566), ('Y Robert House', 'nv_strip_e3_1', 4, 30)],
 "p15_6": [("", "_mdvSD8pMPI", 440.5, 450)],
 "p14_0": [("", "nv_goodsprings_cine_1", 7.4, 13)],
 "p14_1": [("", "nv_benny_1", 41, 48), ("Junto a Benny", "nv_benny_1", 11, 38), ("Pero del grupo", "nv_benny_khans_1", 9.5, 20)],
 "p14_2": [("", "nv_mojave_e3_3", 0, 46)],
 "p14_3": [("", "nv_khans_escudo_1", 0, 15)],
 "p14_4": [("", "nv_mojave_e3_1", 0, 44)],
 "p14_5": [("", "nv_benny_1", 24, 38)],
 "p13_0": [("", "nv_goodsprings_1", 26, 35)],
 "p13_1": [("", "nv_mojave_e3_3", 14, 46)],
 "p13_2": [("", "nv_mojave_e3_2", 24, 42)],
 "p13_3": [("", "nv_mojave_e3_3", 2, 46), ("El director", "nv_mojave_e3_2", 1, 18)],
 "p13_4": [("", "nv_mojave_e3_2", 24, 42), ("que cada sábado", "nv_mojave_e3_2", 31, 42), ("a contar", "nv_mojave_e3_1", 12, 44)],
 "p13_5": [("", "nv_goodsprings_1", 5, 20), ("Si oyes a alguien", "nv_goodsprings_1", 31, 35.2)],
 "p13_6": [("", "nv_mojave_e3_3", 12, 46)],
 "p12_0": [("", "nv_mojave_e3_3", 20, 46)],
 "p12_1": [("", "nv_mojave_e3_1", 20, 44), ("Casi todos", "nv_tops_e3_2", 0, 15)],
 "p12_2": [("", "nv_tops_1", 0, 25)],
 "p12_3": [("", "nv_tops_1", 11, 25)],
 "p12_4": [("", "nv_tops_e3_1", 0, 18)],
 "p12_5": [("", "nv_strip_1", 8.6, 10, 1.2), ("", "nv_tops_e3_1", 5, 13)],
 "p12_6": [("", "nv_mojave_e3_3", 25, 46)],
 "p11_0": [("", "nv_ulises_2", 16, 22)],
 "p11_1": [("", "nv_mojave_e3_1", 26, 44)],
 "p11_2": [("", "nv_ulises_2", 0, 16)],
 "p11_3": [("", "nv_divide_1", 0, 28)],
 "p11_4": [("", "nv_divide_2", 0, 28)],
 "p11_5": [("", "nv_ulises_3", 1, 42)],
 "p10_0": [("", "nv_dm_villa_1", 24.6, 45)],
 "p10_1": [("", "nv_dm_intro_1", 18.3, 33), ("al final bajas", "nv_dm_boveda_2", 12, 35), ("y el Padre Elijah", "nv_dm_elijah_1", 2, 40),
           ("Casi todos", "nv_dm_boveda_1", 2, 18), ("Pero hay una", "nv_dm_elijah_2", 2, 40)],
 "p10_2": [("", "nv_dm_boveda_elijah", 8.0, 11), ("la partida", "nv_dm_boveda_2", 17.2, 22)],   # 25-dic: los rayos sellan la boveda (era un plano quieto de 3.9 s)
 "p10_3": [("", "nv_dm_villa_1", 28, 45)],
 "p10_4": [("", "nv_presa_1", 17, 35)],
 "p10_5": [("", "nv_dm_elijah_2", 12, 40)],
 "p10_6": [("", "nv_presa_1", 24, 35)],
 "p9_0": [("", "gnr_fachada_1", 10.3, 15)],
 "p9_1": [("", "threedog_1", 27, 42), ("Y el juego", "threedog_2", 9.5, 20)],
 "p9_2": [("", "gnr_estudio_2", 23.3, 28), ("Alguien más", "gnr_estudio_2", 4, 18)],
 "p9_3": [("", "gnr_plaza_1", 1, 30), ("El imbécil eres", "gnr_combate_1", 5, 35)],
 "p9_4": [("", "gnr_estudio_2", 10, 18)],
 "p9_5": [("", "piper_alcalde_1", 29.8, 40), ("Margaret nunca", "threedog_1", 1, 12)],
 "p9_6": [("", "threedog_2", 27, 40)],
 "p8_0": [("", "yermo_fo3_2", 8, 34)],
 "p8_1": [('', 'threedog_1', 32.5, 42), ('las aventuras de', 'yermo_fo3_1', 2.5, 8), ('Y hablan de', 'R2CVHCSn2ik', 62, 72)],
 "p8_2": [('', 'tenpenny_fuera_1', 1.2, 12), ('la Torre Tenpenny', 'tenpenny_dentro_1', 0, 7), ('Al oeste', 'R2CVHCSn2ik', 72, 81), ('hay una pared', 'R2CVHCSn2ik', 84.9, 89.3), ('La roca es', 'R2CVHCSn2ik', 81.4, 85)],
 "p8_3": [('', 'R2CVHCSn2ik', 113.2, 118.5), ('Los esclavistas', 'paradise_esclavos_1', 8, 45), ('Solo queda', 'R2CVHCSn2ik', 138.7, 145), ('Nunca salió', 'R2CVHCSn2ik', 135.6, 138.6)],
 "p8_4": [("", "tenpenny_dentro_1", 8, 15.5)],
 "p8_5": [("", "tenpenny_fuera_1", 6.5, 12), ("Es la recompensa", "yermo_fo3_2", 26, 34)],
 "p7_0": [("", "megaton_bomba_3", 3, 12)],
 "p7_1": [("", "burke_4", 1, 21), ("volar Megatón", "megaton_explosion_1", 12, 29), ("Puedes aceptar", "burke_1", 2, 34)],
 "p7_2": [("", "burke_2", 4, 44), ("Burke se va", "megaton_pueblo_1", 5, 16), ("a la cantina", "moriarty_letrero_1", 0, 3.2)],
 "p7_3": [("", "moriarty_1", 13, 30), ("En la tercera", "burke_tenpenny_1", 12, 32), ("Y en la cuarta", "burke_2", 20, 44)],
 "p7_4": [("", "lamplight_biwwy_1", 1, 20)],
 "p7_5": [("", "burke_4", 9, 21), ("terminó contigo", "burke_1", 14, 34)],
 "p6_0": [("", "mar_resplandeciente_3", 2, 37)],
 "p6_1": [('', 'mar_resplandeciente_2', 2, 40), ('asoma un techo', 'fakFWfaFkx0', 24, 28), ('Debajo hay', 'fakFWfaFkx0', 30.7, 35)],
 "p6_2": [('', 'fakFWfaFkx0', 55.6, 62), ('Adentro te', 'fakFWfaFkx0', 44, 48), ('Necrófagos', 'necrofagos_fo4_2', 25.4, 28.6)],
 "p6_3": [('', 'fakFWfaFkx0', 48, 55), ('el juego hace', 'fakFWfaFkx0', 65.5, 74)],
 "p6_4": [('', 'mar_resplandeciente_1', 32.9, 37.2), ('Philip, para esta', 'fakFWfaFkx0', 79.8, 86)],
 "p6_5": [('', 'fakFWfaFkx0', 84.9, 89.6)],
 "subs_0": [("", "boston_vuelo_1", 2, 45), ("quiere patrullar", "gnr_plaza_1", 12, 30), ("Styr, este mensaje", "gnr_plaza_1", 19.5, 30)],
 "subs_1": [("", "boston_vuelo_1", 33, 45), ("Ese es el secreto", "boston_vuelo_1", 26, 45)],
 "p5_0": [("", "saqueadores_1", 4.3, 5.9), ("La hermana", "saqueadores_1", 5.95, 9)],   # 25-dic: encuadre cerrado desde 5.9: fuera el HUD en ruso
 "p5_1": [('', 'saqueadores_1', 8.4, 19), ('La de Red', 'industrial_terminal_fo4_1', 0.5, 4.5), ('Y la de Tower', '_Wi7ns5botw', 41.8, 46.2)],
 "p5_2": [("", "industrial_terminal_fo4_1", 25, 31), ("Tom secuestró", "saqueadores_1", 12.5, 19)],
 "p5_3": [('', '_Wi7ns5botw', 311, 317), ('Y siguió escribiendo', '_Wi7ns5botw', 179.6, 187)],
 "p5_4": [('', '_Wi7ns5botw', 51.3, 54.4), ('Anotó', '_Wi7ns5botw', 174.4, 180)],
 "p5_5": [("", "industrial_terminal_fo4_1", 19, 24), ("verás que cree", "industrial_terminal_fo4_1", 43.7, 48)],
 "p5_6": [('', 'bunker_hill_2', 25.2, 40), ('Y no pedir', '_Wi7ns5botw', 58.4, 62.5)],
 "p4_0": [("", "fens_2", 1, 10)],
 "p4_1": [('', 'fens_2', 4, 10), ('Abajo, antes', 'cvKpgDQ-6bk', 42.4, 48), ('un asesino', 'cvKpgDQ-6bk', 389.8, 395)],
 "p4_2": [('', 'cvKpgDQ-6bk', 37.5, 42.4), ('otro con cabeza', 'cvKpgDQ-6bk', 374.2, 379.8), ('En la pared', 'cvKpgDQ-6bk', 379.8, 385.6)],
 "p4_3": [('', 'cvKpgDQ-6bk', 436.4, 446)],
 "p4_4": [('', 'cvKpgDQ-6bk', 505.2, 511.5), ('Ahora estás', 'cvKpgDQ-6bk', 511.2, 518.5)],
 "p4_5": [('', 'cvKpgDQ-6bk', 518.5, 525.5)],
 "p3_0": [("", "deacon_2", 2, 22)],
 "p3_1": [("", "ferrocarril_1", 3, 40), ("Pero tú ya", "deacon_2", 8, 22)],
 "p3_2": [("", "piper_alcalde_3", 29, 45), ("Era un vagabundo", "hancock_1", 37.7, 42), ("Era un cliente", "guarida_recuerdos_1", 15.2, 20), ("Y era un", "bunker_hill_1", 1, 12)],
 "p3_3": [("", "deacon_disfraz_1", 4, 42), ("Lo que nunca", "deacon_2", 35.4, 42)],
 "p3_4": [("", "deacon_disfraz_1", 19, 42), ("Que se lo dio", "hancock_2", 3.7, 6), ("Claro que sí", "deacon_2", 28.5, 42)],
 "p3_5": [("", "deacon_1", 31, 42)],
 "p2_0": [('', 'xmrShjp57rM', 17.4, 20.6)],
 "p2_1": [('', 'xmrShjp57rM', 20.8, 28), ('No salen', 'xmrShjp57rM', 28.8, 34.2)],
 "p2_2": [("", "instituto_1", 1, 22), ("pájaros fabricados", "instituto_2", 5, 40)],
 "p2_3": [("", "deacon_3", 15.4, 19.4), ("Pero en los", "instituto_2", 13, 40), ("Cuatro en", "diamond_puerta_2", 5, 7), ("Tres en", "hancock_2", 32, 42), ("Y uno en", "covenant_1", 3, 44)],
 "p2_4": [('', 'xmrShjp57rM', 8.6, 16)],
 "p2_5": [("", "instituto_padre_1", 3, 35), ("El Instituto te vio", "boston_vuelo_1", 40.3, 45)],
 "p1_0": [("", "metro_llegada_1", 0.5, 4.4)],
 "p1_1": [("", "metro_entrada_1", 1.1, 10), ("reparas", "metro_margot_1", 8, 32), ("Te subes al", "metro_vagon_1", 9, 14.5), ("y el tren te", "metro_viaje_1", 13, 17), ("hasta la base", "base_adams_1", 17, 35)],
 "p1_2": [("", "metro_anden_2", 1, 20), ("Es una historia", "metro_estacion_2", 1, 12)],
 "p1_3": [("", "metro_estacion_2", 27.5, 42), ("Es una pieza", "metro_anden_2", 25, 40)],
 "p1_4": [("", "metro_vagon_2", 18, 28), ("Cuando le das", "metro_vagon_1", 10.8, 14.5), ("y te mueve a ti", "metro_viaje_1", 2, 17)],
 "p1_5": [("", "metro_salida_adams", 7, 18)],
 "p1_6": [("", "metro_vagon_2", 36, 45)],
 "cierre_0": [("", "concord_1", 17, 31), ("Pues ya tienes", "nv_strip_e3_1", 9, 30), ("Dime en", "nv_strip_e3_2", 24, 34)],
 "cierre_1": [("", "nv_mojave_e3_1", 2, 44), ("Te lo dejo", "nv_goodsprings_1", 21.2, 25.5)],
 "cierre_2": [("", "nv_mojave_e3_3", 36, 46), ("se te queda", "xmrShjp57rM", 3.2, 8.8)],
}
CONT = {"metro_viaje_1"}   # el viaje se vuelve a ver cuando se explica el truco
prov = "--prov" in sys.argv
TL = json.load(open("atlas/_tl_prov.json" if prov else "timeline.json", encoding="utf-8"))
ATL = json.load(open("atlas/tomas/_lista.json", encoding="utf-8")).values()


def nz(s):
    s = unicodedata.normalize("NFD", s.lower()); return re.sub(r"[^a-z0-9 ]+", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


NOM = lambda n: n if os.path.exists(f"bodega/{n}.mp4") else "ia_" + n   # YouTube va con su id; archive.org con ia_
pista, malas = [], []
fr = [(f"{e['id']}_{i}", f) for e in TL["escenas"] for i, f in enumerate(e["frases"])]
for n, (k, f) in enumerate(fr):
    a = 0.0 if n == 0 else pista_fin
    fin = fr[n + 1][1]["t0"] - .12 if n + 1 < len(fr) else TL.get("total") or f["t1"] + 1.2
    W = [(nz(w["w"]), w["s"]) for w in f["words"]]; W = [w for w in W if w[0]]
    ts = []
    for j, p in enumerate(PLAN[k]):
        if j == 0: ts.append(a); continue
        prev = PLAN[k][j - 1]
        if p[0] == "": ts.append(ts[-1] + prev[4]); continue
        q = nz(p[0]).split(); t = next((W[i][1] for i in range(len(W)) if [w[0] for w in W[i:i + len(q)]] == q), None)
        if t is None: malas.append(f"{k}: no encuentro «{p[0]}»"); t = ts[-1] + 2
        ts.append(t - .1)
    for j, p in enumerate(PLAN[k]):
        b = ts[j + 1] if j + 1 < len(ts) else fin
        pista.append((ts[j], b, NOM(p[1]), p[2], p[3], k))
    pista_fin = fin
tapado = lambda a, b: any(x - .05 <= a and b <= y + .05 for x, y in ATL)
vis = [s for s in pista if not tapado(s[0], s[1])]
for a, b, f, s, e, k in vis:
    if not os.path.exists(f"bodega/{f}.mp4"): malas.append(f"{k}: falta {f}")
    if s + b - a > e + .15: malas.append(f"{k}: {f} se pasa: {s}+{b - a:.1f}={s + b - a:.1f} > {e}")
    if b - a > 8.5: malas.append(f"{k}: plano largo {b - a:.1f} s ({f})")
    if b - a < 1.0: malas.append(f"{k}: plano de {b - a:.1f} s ({f})")
for i, x in enumerate(vis):
    for y in vis[i + 1:]:
        if x[2] == y[2] and x[2][3:] not in CONT:
            o = min(x[3] + x[1] - x[0], y[3] + y[1] - y[0]) - max(x[3], y[3])
            if o > .6: malas.append(f"repetido {o:.1f} s de {x[2]}: {x[5]} y {y[5]}")
print(f"{len(pista)} planos, {len(vis)} a la vista · {len(malas)} avisos"); print("\n".join(malas))
if "hoja" in sys.argv:
    from PIL import Image, ImageDraw, ImageFont
    from concurrent.futures import ThreadPoolExecutor
    from _cortar import FIL
    fo = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15)
    def cu(s):
        a, b, f, i, e, k = s; o = []
        for q in (.12, .5, .88):
            p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{i + (b - a) * q:.2f}", "-i", f"bodega/{f}.mp4", "-frames:v", "1", "-vf", FIL(f, i) + ",scale=304:171", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            o.append(Image.frombytes("RGB", (304, 171), p) if len(p) == 304 * 171 * 3 else Image.new("RGB", (304, 171), "red"))
        return o
    with ThreadPoolExecutor(3) as ex: CU = list(ex.map(cu, vis))
    tx = dict((k, f["texto"]) for k, f in fr)
    for n in range(0, len(vis), 20):
        H = Image.new("RGB", (1836, 10 * 193)); d = ImageDraw.Draw(H)
        for j, (s, o) in enumerate(zip(vis[n:n + 20], CU[n:n + 20])):
            x, y = (j % 2) * 920, (j // 2) * 193
            anc = next((p[0] for p in PLAN[s[5]] if NOM(p[1]) == s[2] and p[2] == s[3]), "")
            d.text((x + 2, y + 2), f"{s[5]} {s[2][3:]}@{s[3]} {s[1] - s[0]:.1f}s · {anc or tx[s[5]][:60]}", font=fo, fill="yellow")
            for c, im in enumerate(o): H.paste(im, (x + c * 305, y + 21))
        H.save(f"previews/plan_{n // 20 + 1}.jpg", quality=84); print("plan", n // 20 + 1)
if not prov:
    BE = json.load(open("beats.json", encoding="utf-8")); C = {}
    for b in BE:
        t1 = b["t1"] + (.4 if b is not BE[-1] else 0); tr = []
        for a, z, f, s, e, k in pista:
            x, y = max(a, b["t0"]), min(z, t1)
            if y - x > .04: tr.append([f, round(s + x - a, 2), round(y - x, 2)])
        C[int(b["id"][-3:])] = tr
    json.dump(C, open("cortes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print("cortes.json:", len(C), "beats")
