# -*- coding: utf-8 -*-
"""Pista de sonidos ORIGINALES de Skyrim de cada toma, sacada de sus propias capas (tomas/<n>.json): lo que se ve, se oye, en su cuadro.
  python -X utf8 atlas/sfx_auto.py [toma …] → salida/<n>_sfx.json [{t local, sonido, volumen}] · nada antes de 1/30 s ni dentro de un clip real"""
import json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(A + "/sfx/picos.json")); VV = json.load(open(A + "/tomas/_ventanas.json")); LI = json.load(open(A + "/tomas/_lista.json"))
VOZ = {  # (actor, clip): (sonido, volumen)
    ("draugr", "levanta"): ("draugr_despierta", .5), ("atronach", "pelea"): ("atronach_pelea", .3), ("atronach", "muere"): ("atronach_muere", .45), ("cascarudo", "avisa"): ("cascarudo_avisa", .4), ("cascarudo", "escupe"): ("cascarudo_ataca", .6), ("cascarudo", "muerde"): ("cascarudo_ataca", .55), ("cascarudo", "atras"): ("pinzas", .45),
    ("esfera", "abre"): ("esfera_abre", .5), ("esfera", "burla"): ("esfera_burla", .4), ("esfera", "tajo"): ("esfera_ataca", .45), ("esfera", "clava"): ("esfera_ataca", .45), ("esfera", "rueda"): ("esfera_rueda", .4), ("esfera", "flojo"): ("esfera_cae", .45),
    ("gato_sable_nieve", "salta"): ("gato_ataca", .5), ("gato_sable_nieve", "derrapa"): ("gato_ruge", .45), ("spriggan", "garra"): ("spriggan_ataca_1", .4), ("spriggan", "arrodilla"): ("spriggan_ataca_2", .3), ("spriggan", "cura"): ("spriggan_cura", .5),
    ("falmer", "corre"): ("falmer_avisa", .5), ("falmer", "tajo"): ("falmer_ataca_1", .5), ("falmer", "escucha"): ("falmer_escucha", .4), ("falmer", "husmea"): ("falmer_escucha", .4), ("madre_fatua", "surge"): ("madre_sale", .55), ("madre_fatua", "lanza"): ("madre_ataca", .4),
    ("centurion", "inhala"): ("centurion_inhala", .5), ("centurion", "tajo"): ("centurion_tajo", .5), ("centurion", "corte"): ("centurion_corte", .5), ("centurion", "busca"): ("centurion_busca", .5)}
DUELE = {"draugr": ("draugrcarne", 3, "draugr_duele", 2), "atronach": ("carne", 3, "atronach_duele", 2), "esfera": ("metal", 2, "esfera_duele", 3), "centurion": ("metal", 2, "centurion_duele", 3), "gato_sable_nieve": ("carne", 3, "gato_duele", 2), "spriggan": ("carne", 3, "spriggan_duele", 3), "falmer": ("carne", 3, "falmer_duele", 0), "cascarudo": ("carne", 3, "cascarudo_duele", 2)}
NIEVE = ("at_p13", "at_p9", "at_p8", "at_p7")


def pista(n):
    D = json.load(open(A + f"/tomas/{n}.json", encoding="utf-8")); C = D["capas"]; dur = D["a"]; L = []; cu = {}
    def var(b, k):
        if not k: return b
        cu[b] = cu.get(b, -1) + 1; return f"{b}_{cu[b] % k + 1}"
    golpe = lambda t, s, v: L.append((max(0, t - P[s]), s, v, t)); largo = lambda t, s, v: L.append((max(1 / 30, t), s, v, t))
    tiros = [c["t"] + c.get("dur", .45) for c in C if c["tipo"] == "disparo"] + [c["t"] for c in C if c["tipo"] == "estallido"]
    if n != "at_gancho": largo(.05, "piedra_sube", .5)
    for c in C:
        q = c["tipo"]; m = re.search(r"a_(\w+)\.glb", c.get("gltf", "")); m = m[1] if m else None
        if q == "modelo" and "s_tapa" in c["gltf"]: largo(c["dy"][0][0], "ataud", .7); golpe(c["dy"][-1][0], "tapa", .5)
        if m and n != "at_gancho":
            an = c.get("anims", []); t0, t1 = c.get("t0", 0), min(c.get("t1", dur), dur)
            for i, a in enumerate(an):
                t, fin = max(a[0], t0), min(an[i + 1][0] if i + 1 < len(an) else t1, t1)
                if fin - t < .15 or t < 0: continue
                if m.startswith("tu"):
                    if a[1] in ("corre", "anda", "atras"):
                        paso = (.30 if a[1] == "corre" else .52) / max(.6, a[2] ** .5); x = t + .1; b = ("nieve" if a[1] == "corre" else "nievelenta") if n in NIEVE else ("pisado" if a[1] == "corre" else "piso")
                        while x < fin - .05: golpe(x, var(b, 3), .30 if a[1] == "corre" else .20); x += paso
                    elif a[1] == "tensa": largo(t + .1, "tensa", .6)
                    elif a[1] == "cae": golpe(t + .6, "golpe", .5)
                elif m == "gato_sable_nieve" and a[1].startswith("corre"):
                    x = t + .05
                    while x < fin: golpe(x, var("gato_paso", 4), .34); x += .24
                elif (m, a[1]) in VOZ and not c.get("espectral") or (m, a[1]) == ("madre_fatua", "surge"): s, v = VOZ[(m, a[1])]; largo(t, s, v)
            for g in c.get("golpes", []):
                g = g if isinstance(g, (int, float)) else g[0]
                if m.startswith("tu"): golpe(g, var("armadura", 4), .5)
                elif m == "fuego_fatuo": largo(g, var("luz_muere", 2), .55)
                elif m in DUELE:
                    b, k, d, kd = DUELE[m]
                    if not any(abs(g - x) < .2 for x in tiros): golpe(g, var(b, k), .5)
                    largo(g + .05, var(d, kd), .4)
        if q == "tajos": [golpe(x["t"] + .06, var("tajo", 4), .55) for x in c["items"]]
        if q == "rebotes":
            for z in range(4): golpe(c["t"] + .02 + .09 * z, var("flecharebota", 3), .42 - .06 * z)
        if q == "disparo":
            t, f, k = c["t"], c["t"] + c.get("dur", .45), c["clase"]
            if k == "flecha": golpe(t, var("arco", 2), .7); golpe(f, var("flecharebota" if c.get("rebota") else "flecha", 3), .6)
            elif k == "acido":
                if c.get("semilla") != 12: golpe(t, "acido_va", .8); golpe(f, "acido_da", .85)
            elif k == "rayo": golpe(t, var("rayo", 2), .5); golpe(t + .1, var("rayo_da", 2), .4)
            elif k == "fuego": golpe(t, "fuego_va", .5); golpe(f, "fuego_da" if not c.get("rebota") else "fuego_va", .4)
            elif k == "hielo": golpe(t, "hielo_va", .5); golpe(f, "hielo_rompe", .55)
            elif k == "veneno": golpe(t, "arco_1", .55); golpe(f, "veneno", .6)
            elif k == "magia" and n == "at_p8" and c.get("semilla", 0) % 3 == 0: golpe(f, var("flecharebota", 3), .4)
        if q == "estallido": largo(c["t"], "explota", .75)
        if q == "vapor":
            z = c["fuerza"]; [largo(b[0] - .1, "centurion_vapor", .6) or largo(b[0], "vapor", .45) for a, b in zip(z, z[1:]) if a[1] < .1 and b[1] > .5]
        if q == "charca": largo(c["t0"], "marea", .5); [golpe(x[0], "chapuzon", .30) for x in c.get("toca", [])[:4:2]]
        if q in ("hilos", "lazos"):
            for h in c["items"]: largo(h["t0"] + .3, "copia", .3)
        if q == "tinta" and c.get("color") == "oro" and n != "at_gancho": golpe(c["t0"] + .3, var("brillo", 4), .35)
        if q == "ondas_paso" and c["items"][0].get("color") == "rojo": pass
    if n == "at_gancho":
        Z = [c for c in C if c["tipo"] == "ola_tinta"][0]["s"]; largo(Z[0][0], "dragon_pasa_1", .6); largo(Z[0][0] + .3, "piedra_sube", .4)
        br = sorted(c["t0"] for c in C if c["tipo"] == "polvo"); [golpe(t + .2, ["golpe", "dragon_pisa", "centurion_paso_1", "golpe", "centurion_paso_2"][i % 5], .30) for i, t in enumerate(br)]
        largo(br[len(br) // 2], "trol_ruge", .35)
        for c in C:
            if c["tipo"] == "letrero" and "LÚGUBRES" in c["texto"]: largo(c["t0"], "draugr_sale", .4)
            if c["tipo"] == "letrero" and "VIGILIA" in c["texto"]: golpe(c["t0"] + .3, "metal_1", .35); golpe(c["t0"] + .75, "tajo_1", .45)
            if c["tipo"] == "letrero" and "HACES" in c["texto"]: [golpe(c["t0"] + .15 + .09 * i, f"armadura_{i % 4 + 1}", .30) for i in range(6)]
            if c["tipo"] == "letrero" and "FUNCIONA" in c["texto"]: [golpe(c["t0"] + .06 * i, f"pisado_{i % 3 + 1}", .3) for i in range(9)]; golpe(c["t0"] + .55, "brillo_1", .5); golpe(c["t0"] + .75, "tajo_2", .5)
            if c["tipo"] == "sombra": largo(c["camina"][0][0], "dragon_pasa_2", .8); largo(c["camina"][2][0] - 1.6, "dragon_ruge", .55)
        for c in C:
            if c["tipo"] == "tinta" and c["t0"] > 6 and c["t0"] < 11: golpe(c["t0"] + .2, "golpe" if c["color"] != "oro" else "brillo_2", .4)
    ve = [(a - LI[n][0], b - LI[n][0]) for a, b, _ in VV.get(n, [])]; out, ult = [], {}
    for t, s, v, g in sorted(L, key=lambda q: q[0]):
        if g < 0 or g > dur - .1 or any(a - .1 < g < b - .05 for a, b in ve): continue
        b = s.rsplit("_", 1)[0] if s[-1].isdigit() else s
        if t - ult.get(b, -9) < (.10 if b in ("tajo", "armadura", "pisado", "golpe") else .20): continue
        ult[b] = t; out.append(dict(t=round(max(t, 1 / 30), 3), sonido=f"videos/tes_desaparecidos/atlas/sfx/listo/{s}.wav", volumen=v))
    os.makedirs(A + "/salida", exist_ok=True); json.dump(out, open(A + f"/salida/{n}_sfx.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return out


if __name__ == "__main__":
    for n in sys.argv[1:] or LI: o = pista(n); print(n, len(o), "sonidos ·", " ".join(sorted({q["sonido"].split("/")[-1][:-4] for q in o}))[:420])
