# -*- coding: utf-8 -*-
"""Clips frase por frase. El plan se escribe en _plan_clips.py (PLAN) y todo lo demás sale de aquí:
  python asignar_clips.py               plan_frases.json: por frase, cada plano con url, segundos, recorte, qué se ve, «visto»/«por mirar» y si está en disco
  python asignar_clips.py cortar        bodega/<frase>_<n>.mp4 (1920x1080, 30 fps, sin audio, con el recorte del plan) + bodega/indice.json
  python asignar_clips.py hoja [k]      previews/clips_NN.jpg: 3 cuadros por plano (principio, mitad, final) con su frase
  python asignar_clips.py seco          reparto sobre timeline.json, sin cortar: qué plano cae en qué segundo y qué queda corto
  python asignar_clips.py colocar       medios/scene-NNN.mp4 + fuentes.json (hace falta `fab.py tes_desaparecidos beats`; NO correr `bajar` después)
«cortar» y «colocar» van dentro de:  python nucleo/atlas3d/carril_cpu.py --yo tes_desaparecidos "python videos/tes_desaparecidos/asignar_clips.py cortar"
Reparto: los planos de una frase van en orden; entran en la palabra de ANCLAS si la hay y, si no, a partes iguales (ninguno pasa de TOPE s seguidos)."""
import glob, json, os, re, shutil, subprocess, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0, D)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from _plan_clips import ANCLAS, CAJA, COM, GAMA, PLAN, RESPALDO
E = (0, 0, 1, 1); TOPE = 4.0; IDX = "bodega/indice.json"
TL = json.load(open("timeline.json", encoding="utf-8")); FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}
MP = "bodega/_crudo/_meta.json"; META = json.load(open(MP, encoding="utf-8")) if os.path.exists(MP) else {}


def fuente(v, a, b):
    """(archivo, segundo en que empieza, clave de meta). v = id de YouTube o «L:<video>/scene-NNN» (clip ya en disco de otro video nuestro)"""
    if v.startswith("L:"):
        q, s = v[2:].split("/", 1); p = f"../{q}/medios/{s}.mp4"
        return (p, 0, None) if os.path.exists(p) else (None, 0, None)
    for p in glob.glob(f"bodega/_crudo/{glob.escape(v)}@*.mp4"):
        n = os.path.basename(p)[:-4]; i, f = (float(q) for q in n.rsplit("@", 1)[1].split("-"))
        if i <= a and b <= f + .5: return p, i, n
    return None, 0, None


def planos():
    for f in FR:
        for n, t in enumerate(PLAN.get(f, []), 1):
            yield f, n, dict(v=t[0], a=t[1], b=t[2], ve=t[3], caja=(t[4] if len(t) > 4 and t[4] else CAJA.get(t[0], E)), mirar=t[3].startswith("POR MIRAR"))


def origen(v):
    """id de YouTube y segundo real de un clip local, para no repetir y para fuentes.json"""
    if not v.startswith("L:"): return v, 0
    q, s = v[2:].split("/", 1); y = {} if not os.path.exists(f"../{q}/medios/{s}.mp4") else json.load(open(f"../{q}/fuentes.json", encoding="utf-8")).get(s, {}); return y.get("video") or v, y.get("desde") or 0


def plan():
    out = {f: [] for f in FR}
    for f, n, p in planos():
        y, d = origen(p["v"]); src = fuente(p["v"], p["a"], p["b"])[0]
        out[f].append(dict(url=f"https://www.youtube.com/watch?v={y}", desde=round(p["a"] + d, 1), hasta=round(p["b"] + d, 1), nota=p["ve"], estado="por mirar" if p["mirar"] or not (src or os.path.exists(f"bodega/{f}_{n}.mp4")) else "visto",
                           en_disco=(src or "").replace("\\", "/"), clip=f"bodega/{f}_{n}.mp4", recorte=p["caja"]))
    malas = [r for v in RESPALDO.values() for r in v.split() if not glob.glob(r + ".*")] + [c for c in COM.values() if not os.path.exists(f"pegatinas/com_{c}.png")]
    if malas: print("RESPALDO que no existe:", malas)
    json.dump(dict(out, _comentarios={f: f"pegatinas/com_{c}.png" for f, c in COM.items()}, _respaldo={k: v.split() for k, v in RESPALDO.items()}), open("plan_frases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sin = [f for f in out if not out[f]]; vis = [f for f in out if any(x["estado"] == "visto" for x in out[f])]
    print(f"{len(vis)} de {len(out)} frases con clip visto · {sum(map(len, out.values()))} planos · sin plan: {sin} · solo por mirar: {[f for f in out if out[f] and f not in vis]}")
    for f, x in FR.items():
        s = sum(min(TOPE, p["hasta"] - p["desde"]) for p in out[f] if p["estado"] == "visto")
        if s < x["t1"] - x["t0"] - .3: print(f"  corta {f}: {s:.1f} de {x['t1'] - x['t0']:.1f} s")
    return out


def filtro(p):
    x0, y0, x1, y1 = p["caja"]; z = "" if tuple(p["caja"]) == E else f"crop=iw*{x1 - x0:.4f}:ih*{y1 - y0:.4f}:iw*{x0}:ih*{y0},"
    z += "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080"
    if p["v"] in GAMA: z += f",eq=gamma={GAMA[p['v']]}:contrast=1.05"
    return z + ",fps=30,setsar=1"


def cortar():
    old = {x["archivo"]: x for x in json.load(open(IDX, encoding="utf-8"))["clips"]} if os.path.exists(IDX) else {}; out, falta = [], []
    for f, n, p in planos():
        dst = f"{f}_{n}.mp4"
        if p["mirar"]: falta.append(f"{dst} {p['v']} {p['ve']}"); continue
        src, i, nom = fuente(p["v"], p["a"], p["b"])
        vf = filtro(p); firma = f"{p['v']}|{p['a']}|{p['b']}|{vf}"
        if not src:      # 1-ene: los descartes de tes_seguidores_nunca y tes_nivel_mal ya no están en disco; el corte ya hecho se conserva tal cual
            if os.path.exists("bodega/" + dst) and old.get(dst, {}).get("_firma") == firma: out.append(old[dst]); continue
            h = next((x for k, x in old.items() if x.get("_firma") == firma and os.path.exists("_antes_nitidez/bodega/" + k)), None)      # mismo corte con otro número
            if h: shutil.copy2("_antes_nitidez/bodega/" + h["archivo"], "bodega/" + dst); out.append(dict(h, archivo=dst, frase=f, n=n, se_ve=p["ve"])); continue
            falta.append(f"{dst} {p['v']}@{p['a']}-{p['b']}"); continue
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
    F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15); L = [x for x in json.load(open(IDX, encoding="utf-8"))["clips"] if not k or x["frase"].split("_")[0] in k.split(",")]; W, H, N = 312, 176, 24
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


def reparto():
    """[(t0, t1, clip, desde, frase, repetido)] sin huecos sobre todo el video"""
    C = json.load(open(IDX, encoding="utf-8"))["clips"]; K = list(FR); P = []
    for j, f in enumerate(K):
        fr = FR[f]; a = 0.0 if j == 0 else fr["t0"] - .08; b = FR[K[j + 1]]["t0"] - .08 if j + 1 < len(K) else TL["total"]; L = [x for x in C if x["frase"] == f]
        if not L: P.append((a, b, None, 0, f, True)); continue
        N = ANCLAS.get(f, {}); G = []       # grupos de clips entre anclas: [desde, [clips]]
        for x in L:
            if not G or x["n"] in N: G.append([a if not G else ancla(fr, N[x["n"]]) - .08, []])
            G[-1][1].append(x)
        for k, (t, X) in enumerate(G):
            z = G[k + 1][0] if k + 1 < len(G) else b; D = [x["dur"] - .05 for x in X]; falta = z - t; vuelta = 0
            while falta > .05:      # se reparte parejo sin pasar de lo que dura cada clip (sin retazos de décimas); si no alcanza, otra vuelta en orden
                l = [0.0] * len(X)
                if vuelta:      # la repetición va con planos enteros en orden, no en retazos
                    for i in range(len(X)): l[i] = min(D[i], falta); falta -= l[i]
                while not vuelta and falta > .001 and any(D[i] - l[i] > .001 for i in range(len(X))):
                    lib = [i for i in range(len(X)) if D[i] - l[i] > .001]; q = falta / len(lib)
                    for i in lib: e = min(q, D[i] - l[i]); l[i] += e; falta -= e
                for x, e in zip(X, l):
                    if e > .02: P.append((t, t + e, x, 0, f, vuelta > 0)); t += e
                if falta < .4 and falta > .001: q = P.pop(); P.append((q[0], z, *q[2:])); falta = 0     # un pelo: se sostiene el último cuadro
                vuelta += 1
    return P


def seco():
    P = reparto(); r = 0
    for f in FR:
        L = [p for p in P if p[4] == f]; m = sum(p[1] - p[0] for p in L if p[5]); r += m
        print(f"{f:10s}", " + ".join(f"{p[2]['archivo'][:-4] if p[2] else 'SIN CLIP'}({p[1] - p[0]:.1f}){'r' if p[5] else ''}" for p in L), f"  REPITE {m:.1f}s" if m > .3 else "")
    print(f"repetido o vacío: {r:.1f} s")


def colocar(k=""):
    os.makedirs("medios", exist_ok=True); P = reparto(); LARGO = {f: sum(p[1] - p[0] for p in P if p[4] == f and p[5]) for f in FR}
    if k != "todo":     # la frase que repetiría más de 2 s de clip (4 s si es fondo neutro o hay tarjeta de comentario) se deja como hueco; `colocar todo` la acepta
        P = [(*p[:2], None if LARGO[p[4]] > (4 if p[4] in COM or p[2] and all(x[3].startswith("fondo") for x in PLAN[p[4]]) else 2) else p[2], *p[3:]) for p in P]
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
    A = sys.argv[1:] or ["plan"]; {"plan": plan, "cortar": cortar, "hoja": hoja, "seco": seco, "colocar": colocar}[A[0]](*A[1:2])
