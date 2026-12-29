# -*- coding: utf-8 -*-
"""Clips fijados a mano por el TEXTO del beat (28-dic). Se corre tras asignar_clips.py; marca _mano."""
import json
tl = json.load(open("timeline.json", encoding="utf-8")); F = {f["key"]: f for e in tl["escenas"] for f in e["frases"]}
B = json.load(open("beats.json", encoding="utf-8")); Q = json.load(open("busquedas.json", encoding="utf-8"))
YA = 6.40 - 6.05   # respiro entre el narrador y la voz del juego
V, E, O, R, X, N, Z, P, W, D, T = ("VUTabmk_AXY", "E9RDtNC3EIU", "ocOp0QdSeos", "rqF4MwhXCaA", "XabbhPQqSu4", "nReubH6aluA", "ZZSvortbJPY",
                                   "puPuNj7pxeo", "WGfS93gnrpY", "9L65TnnUPS4", "vxTNVdTWc6I")
M = [("Y tú pulsaste que sí", V, 10), ("La mujer de negro que te esperaba", E, 18), ("El abrazo que te cobró", E, 6), 
     ("sentado en un balcón", "xzYdG6KV-wQ", 156), ("Peleó a tu lado", R, 245), ("Y tú lo mataste por unas runas", X, 143), ("Y aquí viene lo raro", R, 104),
     ("Con esas manos. Y la dejaste", O, 404), ("Que dejen en paz la muerte", O, 317), ("si quieres entrar en el Sueño", N, 9), ("Un monstruo, entonces", Z, 137),
     ("Todo apunta a que era lo último", P, 1606), ("Y tú entraste en el sueño a quitarlo", N, 85), ("una espada hecha para recordarlo", T, 54.5),
     ("Que su hermano reciba", T, 74), ("no podía salir del sueño", Z, 168), ("Y también vas perdiendo", Z, 182),
     ("Fia sigue dormida", N, 126), ("La recoges, y la guardas", N, 137), ("una pieza para desbloquear", O, 488), ("Lo único que consigue decir", W, 34.5),
     ("D murió por una daga", D, 75), ("Y cobraste las dos veces", O, 361.5), ("y se llamaba D", D, 24),
     # 28-dic 14:00, tras mirar las hojas: negros, planos fijos repetidos y videos cortos
     ("Ella sí lo sabe", V, 40.1), ("y amaneces con menos vida que anoche", V, 26), ("De ahí te llevas su armadura", "egk6EyTlreg", 45),
     ("El Vestido de la Consorte", "egk6EyTlreg", 54.3), ("El juego no explica qué pasó", "egk6EyTlreg", 51.5), ("Te deja la cama, el padre", R, 84),
     ("la respuesta honesta es que", "SaDOaZn0OQ0", 203), ("Los que querían a Godwyn", T, 82.9), ("con ella cambiaste el mundo", "S4oRav4LUR0", 57)]
def pon(b, v, d): Q[b["id"]] = {"url": "https://www.youtube.com/watch?v=" + v, "desde": round(d, 2), "_mano": True, "_frase": Q.get(b["id"], {}).get("_frase")}
for t, v, d in M:
    l = [b for b in B if t in b["texto"]]
    print("ok " if len(l) == 1 else "!! ", len(l), t)
    for b in l: pon(b, v, d)
# las dos citas con la voz del juego: el clip corre de modo que la frase empiece YA s después del narrador; los beats vecinos, contiguos
voz = {}
for key, ini, fin in (("intro_0", 58.6, 61.3), ("p1c_3", 539.5, 544.1)):
    t = F[key]["t1"] + YA; off = ini - t
    for b in B:
        if b["t0"] < t + (fin - ini) and b["t1"] > t: pon(b, "ocOp0QdSeos", b["t0"] + off); voz[b["id"]] = [round(max(t, b["t0"]) - b["t0"], 2), round(min(t + fin - ini, b["t1"]) - b["t0"], 2)]
        elif key == "p1c_3" and Q[b["id"]].get("_frase") == key: pon(b, "ocOp0QdSeos", b["t0"] + off)
    print(key, "suena en", round(t, 2), "→", round(t + fin - ini, 2))
json.dump(voz, open("_voz_juego.json", "w"), indent=1); print(voz)
json.dump(Q, open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# planos repetidos (mismo video, trozos que se pisan)
R = sorted((Q[b["id"]]["url"][-11:], float(Q[b["id"]]["desde"]), float(Q[b["id"]]["desde"]) + b["t1"] - b["t0"], b["id"]) for b in B)
for a, c in zip(R, R[1:]):
    if a[0] == c[0] and c[1] < a[2] - .3: print("PISA", a[0], a[3], round(a[1], 1), round(a[2], 1), c[3], round(c[1], 1))
