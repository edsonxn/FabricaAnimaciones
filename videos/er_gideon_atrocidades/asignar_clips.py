# -*- coding: utf-8 -*-
"""Clips frase por frase. El plan se escribe en _plan_clips.py (PLAN) y todo lo demás sale de aquí:
  python asignar_clips.py               plan_frases.json: por frase, cada plano con url, segundos, recorte, qué se ve, «visto»/«por mirar» y si está en disco
  python asignar_clips.py cortar        bodega/<frase>_<n>.mp4 (1920x1080, 30 fps, sin audio, con el recorte del plan) + bodega/indice.json
  python asignar_clips.py hoja [k]      previews/clips_NN.jpg: 3 cuadros por plano (principio, mitad, final) con su frase
  python asignar_clips.py seco          reparto sobre timeline.json, sin cortar: qué plano cae en qué segundo y qué queda corto
  python asignar_clips.py colocar       [todo] medios/scene-NNN.mp4 + fuentes.json (hace falta `fab.py er_gideon_atrocidades beats`; NO correr `bajar` después). Lo que tendría que repetir clips > 2 s se queda como hueco; con «todo» se acepta
«cortar» y «colocar» van dentro de:  python nucleo/atlas3d/carril_cpu.py --yo er_gideon_atrocidades "python videos/er_gideon_atrocidades/asignar_clips.py cortar"
Reparto: los planos de una frase van en orden; entran en la palabra de ANCLAS si la hay y, si no, a partes iguales (ninguno pasa de TOPE s seguidos)."""
import glob, json, os, re, subprocess, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0, D)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from _plan_clips import ANCLAS, CAJA, COM, GAMA, PLAN, RESPALDO, TAPA, RELLENO, CRUDOS
E = (0, 0, 1, 1); TOPE = 4.0; IDX = "bodega/indice.json"
TL = json.load(open("timeline.json", encoding="utf-8")); FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}
CR = ["bodega/_crudo"] + CRUDOS; META = {}       # CRUDOS = bodegas de otros videos nuestros (solo lectura)
for q in CR[::-1]:
    if os.path.exists(q + "/_meta.json"): META.update(json.load(open(q + "/_meta.json", encoding="utf-8")))


def fuente(v, a, b):
    """(archivo, segundo en que empieza, clave de meta). v = id de YouTube o «L:<video>/scene-NNN» (clip ya en disco de otro video nuestro)"""
    if v.startswith("L:"):
        q, s = v[2:].split("/", 1); p = f"../{q}/medios/{s}.mp4"
        if not os.path.exists(p): p = (glob.glob(f"X:/BancoClips/*/{q}/montado/{s}.mp4") or [p])[0]      # banco de clips (R93)
        return (p, 0, None) if os.path.exists(p) else (None, 0, None)
    for p in [p for q in CR for p in glob.glob(f"{q}/{glob.escape(v)}@*.mp4")]:
        n = os.path.basename(p)[:-4]; i, f = (float(q) for q in n.rsplit("@", 1)[1].split("-"))
        if i <= a and b <= f + .5: return p, i, n
    return None, 0, None


def planos():
    for f in [*FR, "_relleno"]:
        for n, t in enumerate(PLAN.get(f, []) if f in FR else RELLENO, 1):
            yield f, n, dict(v=t[0], a=t[1], b=t[2], ve=t[3], caja=(t[4] if len(t) > 4 and t[4] else CAJA.get(t[0], E)), mirar=t[3].startswith("POR MIRAR"))


def origen(v):
    """id de YouTube y segundo real de un clip local, para no repetir y para fuentes.json"""
    if not v.startswith("L:"): return v, 0
    q, s = v[2:].split("/", 1); y = {} if not os.path.exists(f"../{q}/fuentes.json") else json.load(open(f"../{q}/fuentes.json", encoding="utf-8")).get(s, {}); return y.get("video") or v, y.get("desde") or 0


def al_aire(a, b):
    """segundos de [a, b] que NO tapa una toma del Atlas ni una animación a pantalla completa (TAPA)"""
    return b - a - sum(max(0, min(b, z) - max(a, y)) for y, z in TAPA)


def libres(a, b):
    out, t = [], a
    for y, z in sorted(TAPA):
        if z <= a or y >= b: continue
        if y > t: out.append((t, y))
        t = max(t, z)
    return out + ([(t, b)] if t < b else [])


def plan():
    out = {f: [] for f in FR}
    for f, n, p in planos():
        if f not in FR: continue
        y, d = origen(p["v"]); src = fuente(p["v"], p["a"], p["b"])[0]
        out[f].append(dict(url=f"https://www.youtube.com/watch?v={y}", desde=round(p["a"] + d, 1), hasta=round(p["b"] + d, 1), nota=p["ve"], estado="por mirar" if p["mirar"] or not src else "visto",
                           en_disco=(src or "").replace("\\", "/"), clip=f"bodega/{f}_{n}.mp4", recorte=p["caja"]))
    malas = [r for v in RESPALDO.values() for r in v.split() if not glob.glob(r + ".*")] + [c for c in COM.values() if not os.path.exists(f"pegatinas/com_{c}.png")]
    if malas: print("RESPALDO que no existe:", malas)
    json.dump(dict(out, _comentarios={f: f"pegatinas/com_{c}.png" for f, c in COM.items()}, _respaldo={k: v.split() for k, v in RESPALDO.items()}), open("plan_frases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    vis = [f for f in out if any(x["estado"] == "visto" for x in out[f])]; tap = [f for f, x in FR.items() if f not in vis and al_aire(x["t0"], x["t1"]) < .8]; mir = [f for f in out if out[f] and f not in vis + tap]; sin = [f for f in out if f not in vis + tap + mir]
    print(f"{len(out)} frases · {len(vis)} con clip visto · {len(tap)} tapadas del todo por una animación o toma (no piden clip): {tap}\n{len(mir)} solo por mirar (esperan descarga): {mir}\n{len(sin)} sin plan: {sin}")
    for f, x in FR.items():
        s = sum(min(TOPE, p["hasta"] - p["desde"]) for p in out[f] if p["estado"] == "visto"); z = al_aire(x["t0"], x["t1"])
        if f in vis and s < z - .3: print(f"  corta {f}: {s:.1f} de {z:.1f} s")
    return out


def filtro(p):
    x0, y0, x1, y1 = p["caja"]; z = "" if tuple(p["caja"]) == E else f"crop=iw*{x1 - x0:.4f}:ih*{y1 - y0:.4f}:iw*{x0}:ih*{y0},"
    z += "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080"
    if p["v"] in GAMA: z += f",eq=gamma={GAMA[p['v']]}:contrast=1.05"
    if (p["v"], p["a"]) in LENTO: z = "setpts=2*PTS," + z      # material de 60 cuadros a media velocidad
    return z + ",fps=30,setsar=1"


def cortar():
    old = {x["archivo"]: x for x in json.load(open(IDX, encoding="utf-8"))["clips"]} if os.path.exists(IDX) else {}; out, falta = [], []
    for f, n, p in planos():
        dst = f"{f}_{n}.mp4"
        if p["mirar"]: falta.append(f"{dst} {p['v']} {p['ve']}"); continue
        src, i, nom = fuente(p["v"], p["a"], p["b"])
        if not src: falta.append(f"{dst} {p['v']}@{p['a']}-{p['b']}"); continue
        vf = filtro(p); firma = f"{p['v']}|{p['a']}|{p['b']}|{vf}"
        if not (os.path.exists("bodega/" + dst) and old.get(dst, {}).get("_firma") == firma):
            r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "4", "-ss", f"{p['a'] - i:.2f}", "-i", src, "-t", f"{p['b'] - p['a']:.2f}", "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "bodega/" + dst], capture_output=True, text=True)
            if r.returncode: print("MAL", dst, r.stderr[-200:]); continue
        m = META.get(nom, {}); y, d = origen(p["v"])
        out.append(dict(archivo=dst, frase=f, n=n, video=y, canal=m.get("canal", ""), titulo=m.get("titulo", p["v"]), ini=round(p["a"] + d, 2), fin=round(p["b"] + d, 2), dur=round(p["b"] - p["a"], 2), se_ve=p["ve"], _firma=firma))
        json.dump(dict(clips=out + [x for k, x in old.items() if k not in {o["archivo"] for o in out}], faltan=falta), open(IDX, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    vivos = {x["archivo"] for x in out}
    for q in glob.glob("bodega/*.mp4"):
        if os.path.basename(q) not in vivos: os.remove(q)
    json.dump(dict(clips=out, faltan=falta), open(IDX, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("cortados", len(out), "· sin crudo", len(falta), *falta, sep="\n  ")


def _cuadro(p, t, W, H):
    from PIL import Image
    r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.frombytes("RGB", (W, H), r) if len(r) == W * H * 3 else Image.new("RGB", (W, H), (120, 0, 0))


def hoja(k=""):
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15); L = [x for x in json.load(open(IDX, encoding="utf-8"))["clips"] if x["frase"] in FR and (not k or x["frase"].split("_")[0] in k.split(","))]; W, H, N = 312, 176, 24
    for p in range(0, len(L), N):
        im = Image.new("RGB", (6 * W + 10, 12 * (H + 36))); d = ImageDraw.Draw(im)
        for q, x in enumerate(L[p:p + N]):
            X, Y = q % 2 * (3 * W + 10), q // 2 * (H + 36); d.text((X + 3, Y + 1), f"{x['archivo'][:-4]} · {x['video']} {x['ini']:.0f}-{x['fin']:.0f} · {x['se_ve'][:72]}", font=F, fill="yellow"); d.text((X + 3, Y + 17), FR[x["frase"]]["texto"][:108], font=F, fill="white")
            for c, t in enumerate((.1, x["dur"] / 2, x["dur"] - .2)): im.paste(_cuadro("bodega/" + x["archivo"], t, W, H), (X + c * W, Y + 35))
        o = f"previews/clips_{(k.replace(',', '-') + '_') if k else ''}{p // N + 1:02d}.jpg"; im.save(o, quality=84); print(o)


def norm(s): return re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()).split()


def ancla(fr, txt):
    q = norm(txt); W = [(p, w["s"]) for w in fr["words"] for p in norm(w["w"])]
    for i in range(len(W) - len(q) + 1):
        if [p for p, _ in W[i:i + len(q)]] == q: return W[i][1]
    raise SystemExit(f"ANCLA que no está en {fr['key']}: «{txt}»")


def reparto_base():
    """[(t0, t1, clip, desde, frase, repetido)] sin huecos sobre todo el video"""
    C = json.load(open(IDX, encoding="utf-8"))["clips"]; K = list(FR); P = []
    for j, f in enumerate(K):
        fr = FR[f]; a = 0.0 if j == 0 else fr["t0"] - .08; b = FR[K[j + 1]]["t0"] - .08 if j + 1 < len(K) else TL["total"]; L = [x for x in C if x["frase"] == f]
        R = next((x for x in C if x["frase"] == "_relleno"), None); U = libres(a, b); u = max(U, key=lambda q: q[1] - q[0], default=None)
        if u and u[1] - u[0] < .8: u = None      # un pelo al aire antes o después de la toma: va relleno
        for y, z in ([(a, b)] if not u else [(a, u[0]), (u[1], b)]):      # lo tapado lleva relleno: no se ve, pero el montaje pide archivo en todos los beats
            while z - y > .04: q = min(z, y + (R["dur"] if R else 99) - .1); P.append((y, q, R, 0, f, False)); y = q
        if not u: continue
        a, b = u
        if not L: P.append((a, b, None, 0, f, True)); continue
        N = ANCLAS.get(f, {}); G = []       # grupos de clips entre anclas: [desde, [clips]]
        for x in L:
            if not G or x["n"] in N: G.append([a if not G else max(a, ancla(fr, N[x["n"]]) - .08), []])
            G[-1][1].append(x)
        for k, (t, X) in enumerate(G):
            z = G[k + 1][0] if k + 1 < len(G) else b; D = [x["dur"] - .05 for x in X]; falta = z - t; vuelta = 0
            while falta > .05:      # se reparte parejo sin pasar de lo que dura cada clip (sin retazos de décimas); si no alcanza, otra vuelta en orden
                l = [0.0] * len(X)
                if vuelta:      # segunda vuelta: planos enteros en orden, nunca retazos de medio segundo
                    for i in range(len(X)): l[i] = min(D[i], falta); falta -= l[i]
                while not vuelta and falta > .001 and any(D[i] - l[i] > .001 for i in range(len(X))):
                    lib = [i for i in range(len(X)) if D[i] - l[i] > .001]; q = falta / len(lib)
                    for i in lib: e = min(q, D[i] - l[i]); l[i] += e; falta -= e
                for x, e in zip(X, l):
                    if e > .02: P.append((t, t + e, x, 0, f, vuelta > 0)); t += e
                if falta < .4 and falta > .001: q = P.pop(); P.append((q[0], z, *q[2:])); falta = 0     # un pelo: se sostiene el último cuadro
                vuelta += 1
    return sorted(P, key=lambda p: p[0])


LENTO = getattr(__import__("_plan_clips"), "LENTO", set())
ORI = "bodega/_orillas"       # 1-ene (Edson): el relleno se asomaba ~0,5 s antes de cada toma 3D. Ahí sigue el clip vecino.
ABRE = globals().get("ABRE") or getattr(__import__("_plan_clips"), "ABRE", None)      # (video, ini, caja): primeros segundos si el video arranca con toma


def orillas():
    """recorta, para cada hueco con relleno, la cola del clip de antes y la cabeza del de después; `reparto` las pone solas"""
    os.makedirs(ORI, exist_ok=True); P = reparto_base(); R = []; out = {}
    for i, p in enumerate(P):
        if not (p[2] and p[2]["frase"] == "_relleno"): continue
        if R and abs(R[-1][1] - p[0]) < .05: R[-1][1] = p[1]; R[-1][3] = i
        else: R.append([p[0], p[1], i, i])

    def corta(nom, x, a, dur, lado):
        v, i0, f0, vf = x["_firma"].split("|", 3); a = max(0, a); src, i, _ = fuente(v, a, a + dur); dst = f"{ORI}/{nom}.mp4"
        if src and v.split("_")[0] not in ("FOTO", "BANDA"): ent = ["-ss", f"{a - i:.2f}", "-i", src, "-t", f"{dur:.2f}", "-vf", vf]
        else:       # sin más material: se sostiene el cuadro de la orilla
            t = max(0, x["dur"] - .15) if lado == "cola" else 0; ent = ["-ss", f"{t:.2f}", "-i", "bodega/" + x["archivo"], "-vf", f"trim=end_frame=1,tpad=stop_mode=clone:stop_duration={dur:.2f},fps=30,setsar=1"]
            a = float(f0) - .1 if lado == "cola" else float(i0)
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "4", *ent, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", dst], capture_output=True, text=True)
        if r.returncode: print("MAL", nom, r.stderr[-200:]); return None
        return dict(x, archivo=f"_orillas/{nom}.mp4", dur=round(dur, 2), ini=round(x["ini"] + a - float(i0), 2), _firma=f"{v}|{a:.2f}|{a + dur:.2f}|{vf}")
    for y, z, i, j in R:
        T = [(a, b) for a, b in TAPA if b > y and a < z]; n = f"{y:07.2f}"; k = {}
        if i and P[i - 1][2]:
            p = P[i - 1]; l = min(z - y, max(0, T[0][0] - y) + 1.1); k["cola"] = corta(n + "_cola", p[2], float(p[2]["_firma"].split("|")[1]) + p[3] + p[1] - p[0], l, "cola")
        elif ABRE:
            from types import SimpleNamespace
            v, a, caja = ABRE; l = T[0][0] + 1.5 if T[0][0] else 1.5; vf = filtro(dict(v=v, a=a, b=a + l, ve="", caja=caja or E, mirar=False)); k["cola"] = corta(n + "_abre", dict(P[i][2], video=v, ini=a, dur=l, _firma=f"{v}|{a}|{a + l}|{vf}"), a, l, "cola")
        if j + 1 < len(P) and P[j + 1][2]:
            p = P[j + 1]; l = min(z - y - (k["cola"]["dur"] if k.get("cola") else 0), max(0, z - T[-1][1]) + .9); k["cabeza"] = corta(n + "_cabeza", p[2], float(p[2]["_firma"].split("|")[1]) + p[3] - l, l, "cabeza")
        out[n] = dict(y=y, z=z, **{a: b for a, b in k.items() if b})
    json.dump(out, open(ORI + "/orillas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(len(out), "orillas")


def reparto():
    P = reparto_base()
    if not os.path.exists(ORI + "/orillas.json"): return P
    for o in json.load(open(ORI + "/orillas.json", encoding="utf-8")).values():
        y, z = o["y"], o["z"]; D = [p for p in P if p[2] and p[2]["frase"] == "_relleno" and p[0] >= y - .05 and p[1] <= z + .05]
        if not D or abs(D[0][0] - y) > .05 or abs(D[-1][1] - z) > .05: print("ORILLA VIEJA", y, z, "→ correr `orillas`"); continue
        a = y + (o["cola"]["dur"] if "cola" in o else 0); b = z - (o["cabeza"]["dur"] if "cabeza" in o else 0); P = [p for p in P if p not in D]
        for p in D:
            if min(p[1], b) - max(p[0], a) > .001: P.append((max(p[0], a), min(p[1], b), p[2], 0, p[4], False))
        if "cola" in o: P.append((y, a, o["cola"], 0, D[0][4], False))
        if "cabeza" in o: P.append((b, z, o["cabeza"], 0, D[-1][4], False))
    return sorted(P, key=lambda p: p[0])


def seco():
    P = reparto(); r = 0
    for f in FR:
        L = [p for p in P if p[4] == f]; m = sum(p[1] - p[0] for p in L if p[5]); r += m
        print(f"{f:10s}", " + ".join(f"{p[2]['archivo'][:-4] if p[2] else 'SIN CLIP'}({p[1] - p[0]:.1f}){'r' if p[5] else ''}" for p in L), f"  REPITE {m:.1f}s" if m > .3 else "")
    print(f"repetido o vacío: {r:.1f} s")


def colocar(k=""):
    """una frase que tendría que repetir sus clips más de 2 s (4 s si es fondo neutro bajo una tarjeta) cuenta como hueco (faltan clips); «colocar todo» la acepta con repeticiones"""
    os.makedirs("medios", exist_ok=True); P = reparto(); rep = {}
    for p in P: rep[p[4]] = rep.get(p[4], 0) + (p[1] - p[0]) * p[5]
    if k != "todo": P = [(a, z, None if f in FR and rep[f] > (4 if all(x[3].startswith("fondo") for x in PLAN.get(f, []) if not x[3].startswith("POR MIRAR")) else 2) else c, u, f, r) for a, z, c, u, f, r in P]
    B = json.load(open("beats.json", encoding="utf-8")); FU = json.load(open("fuentes.json", encoding="utf-8")) if os.path.exists("fuentes.json") else {}
    ok, parc, nada = [], [], []
    for b in B:
        a, z = b["t0"], b["t1"] + .4; T = [(c, u + max(0, a - t0), min(z, t1) - max(a, t0)) for t0, t1, c, u, _, _ in P if c and min(z, t1) - max(a, t0) > .04]; dst = f"medios/{b['id']}.mp4"
        H = [(max(a, t0), min(b["t1"], t1), f) for t0, t1, c, u, f, _ in P if not c and min(b["t1"], t1) - max(a, t0) > .15]     # huecos: frases sin clip dentro del beat
        if H:       # a medias no se coloca: los clips se correrían de su frase; se quita el que hubiera dejado este script con otro beats.json
            if "_corte" in FU.get(b["id"], {}):
                if os.path.exists(dst): os.remove(dst)
                del FU[b["id"]]
            (parc if T and sum(h[1] - h[0] for h in H) < b["t1"] - a - .15 else nada).append(b["id"] + " (" + ", ".join(f"{f} {y - x:.1f}s" for x, y, f in H) + ")"); continue
        firma = json.dumps([[c["_firma"], round(s, 2), round(l, 2)] for c, s, l in T])
        if os.path.exists(dst) and FU.get(b["id"], {}).get("_corte") == firma: ok.append(b["id"]); continue
        resto = z - a - sum(t[2] for t in T); ent, fil = [], []
        for i, (c, s, l) in enumerate(T):
            n = round(l * 30) + (max(0, round(resto * 30)) if i == len(T) - 1 else 0); ent += ["-ss", f"{s:.3f}", "-i", "bodega/" + c["archivo"]]
            fil.append(f"[{i}:v]fps=30,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={max(1, n)},setpts=PTS-STARTPTS,setsar=1[v{i}]")
        fil.append("".join(f"[v{i}]" for i in range(len(T))) + f"concat=n={len(T)}:v=1:a=0[v]")
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "4", *ent, "-filter_complex", ";".join(fil), "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", dst], capture_output=True, text=True)
        if r.returncode: print("MAL", b["id"], r.stderr[-200:]); continue
        c, s, _ = T[0]; FU[b["id"]] = dict(video=c["video"], desde=round(c["ini"] + s, 1), titulo=c["titulo"], canal=c["canal"], q="a mano (bodega)", _corte=firma); json.dump(FU, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        ok.append(b["id"])
    for k in [k for k in FU if "_corte" in FU[k] and k not in {b["id"] for b in B}]: del FU[k]
    json.dump(FU, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(B)} beats: {len(ok)} colocados · {len(parc)} a medias · {len(nada)} sin nada"); print("A MEDIAS:", *parc, sep="\n  "); print("SIN NADA:", *nada, sep="\n  ")


if __name__ == "__main__":
    A = sys.argv[1:] or ["plan"]; {"plan": plan, "cortar": cortar, "hoja": hoja, "seco": seco, "orillas": orillas, "colocar": colocar}[A[0]](*A[1:2])
