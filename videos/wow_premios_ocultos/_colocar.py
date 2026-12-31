# -*- coding: utf-8 -*-
"""Coloca los clips de bodega/ en medios/scene-NNN.mp4 siguiendo la voz, frase por frase (necesita timeline.json y beats.json).
  1) python fab.py wow_premios_ocultos beats
  2) python nucleo/atlas3d/carril_cpu.py --yo wow_premios_ocultos "python videos/wow_premios_ocultos/_colocar.py" "python videos/wow_premios_ocultos/_colocar.py hoja"
  python _colocar.py --seco [timeline]   solo el reparto (sirve con atlas/_tl_prov.json, sin beats.json)
  python _colocar.py hoja                previews/medios_N.jpg: 3 cuadros por beat con su frase
Cada clip entra en la palabra de ANCLAS que lo nombra; sin ancla, la frase se reparte por partes iguales. Lo que ningún clip cubre se rellena con
otro tramo del mismo puesto y sale como «TAPAR»: ahí va la toma 3D o la pegatina."""
import json, os, re, subprocess, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0, D)
from _plan_clips import ANCLAS, PLAN, REPITE
IDX = json.load(open("bodega/indice.json", encoding="utf-8"))["clips"]
POR, EXTRA = {}, {}
for x in IDX: (EXTRA if x.get("extra") else POR).setdefault(x["frase"], []).append(x)   # extra = misma zona, entra antes de repetir
MIN = 1.6


def norm(s): return re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()).split()


def ancla(fr, txt):
    """segundo en que la voz empieza a decir `txt` dentro de la frase"""
    q = norm(txt); W = [(p, w["s"]) for w in fr["words"] for p in norm(w["w"])]
    for i in range(len(W) - len(q) + 1):
        if [p for p, _ in W[i:i + len(q)]] == q: return W[i][1]
    raise SystemExit(f"ANCLA que no está en la frase {fr['key']}: «{txt}»")


def reparto(tl):
    """[(t0, t1, clip, desde, frase, tipo)] que cubre todo sin huecos. tipo: 1 = clip de su frase, 2 = clip de su frase ya visto antes, 0 = relleno del puesto"""
    F = [fr for e in tl["escenas"] for fr in e["frases"]]; tot = tl.get("total") or F[-1]["t1"] + 2; visto = {}; P = []; H = []
    esc = lambda k: k.rsplit("_", 1)[0]
    def toma(c, L):
        """primer trozo del clip que aún no se ha visto (por segundo del video de origen, aunque salga en otra frase)"""
        if c["archivo"][:-4] in REPITE: return 0.0, c["dur"]
        a = c["ini"]
        for x, y in sorted(visto.get(c["video"], [])) + [(c["fin"], c["fin"])]:
            if y <= a: continue
            if min(x, c["fin"]) - a >= min(L, MIN) - .01: return a - c["ini"], min(x, c["fin"]) - a
            a = max(a, y)
            if a >= c["fin"]: break
        return None
    def pon(t, fin, cola, key, tipo, prohibe=()):
        for c in cola:
            while fin - t >= .05 and c["archivo"] not in prohibe:
                d = toma(c, fin - t)
                if d is None or (c["archivo"][:-4] in REPITE and any(p[4] == key and p[2] is c for p in P)): break
                L = min(fin - t, d[1]); visto.setdefault(c["video"], []).append((c["ini"] + d[0], c["ini"] + d[0] + L)); P.append((t, t + L, c, d[0], key, tipo)); t += L
        return t
    for i, fr in enumerate(F):     # 1.ª vuelta: cada frase con lo suyo
        a, b = (0.0 if i == 0 else fr["t0"] - .08), (F[i + 1]["t0"] - .08 if i + 1 < len(F) else tot); C = POR.get(fr["key"], []); N = ANCLAS.get(fr["key"], [])
        if N and len(N) != len(PLAN[fr["key"]]): raise SystemExit(f"{fr['key']}: {len(N)} anclas y {len(PLAN[fr['key']])} clips en el plan")
        N = [N[c["n"] - 1] for c in C] if N else []
        if C and not N: C = C[:max(1, int((b - a) / MIN))]
        T = [a] + ([ancla(fr, x) - .08 if x else None for x in N[1:]] if N else [a + (b - a) * k / len(C) for k in range(1, len(C))]) + [b] if C else [a, b]
        for k, t in enumerate(T):
            if t is None: q = next(q for q in T[k + 1:] if q is not None); T[k] = T[k - 1] + (q - T[k - 1]) / 2
        for k in range(len(T) - 1):
            t = pon(T[k], T[k + 1], [C[k]] + [x for x in C if x is not C[k]], fr["key"], 1) if C else T[k]
            if T[k + 1] - t >= .05: H.append((t, T[k + 1], fr["key"], C[k:k + 1] + [x for x in C if x is not (C[k])] if C else []))
    for t, fin, key, C in H:       # 2.ª vuelta: huecos → lo suyo repetido; si no tiene nada, lo no visto de su puesto
        t = pon(t, fin, EXTRA.get(key, []), key, 1)
        if not C: t = pon(t, fin, [x for f in POR if esc(f) == esc(key) for x in POR[f]], key, 0)
        cola = C or [x for f in POR if esc(f) == esc(key) for x in POR[f]] or [x for f in POR for x in POR[f]]; k = 0
        while fin - t >= .05:
            c = cola[k % len(cola)]; L = min(fin - t, c["dur"]); P.append((t, t + L, c, 0.0, key, 2 if C else 0)); t += L; k += 1
    return sorted(P, key=lambda p: p[0])


def informe(P):
    print("clip*  = relleno de otra frase, hay que TAPARLO con 3D o pegatina · clip(r) = clip suyo que ya salió antes")
    for f in dict.fromkeys(p[4] for p in P):
        L = [p for p in P if p[4] == f]; z = sum(p[1] - p[0] for p in L if p[5] == 0); r = sum(p[1] - p[0] for p in L if p[5] == 2)
        print(f"{f:10s} {sum(p[1] - p[0] for p in L):5.1f}s", " + ".join(f"{p[2]['archivo'][:-4]}({p[1] - p[0]:.1f}){'*' if p[5] == 0 else 'r' if p[5] == 2 else ''}" for p in L),
              (f"  TAPAR {z:.1f}s" if z >= .3 else "") + (f"  repetido {r:.1f}s" if r >= .3 else ""))


def corta(P):
    os.makedirs("medios", exist_ok=True); B = json.load(open("beats.json", encoding="utf-8")); FU = json.load(open("fuentes.json", encoding="utf-8")) if os.path.exists("fuentes.json") else {}
    for b in B:
        a, z = b["t0"], b["t1"] + .4; T = [(c, d0 + max(0, a - t0), min(z, t1) - max(a, t0)) for t0, t1, c, d0, _, _ in P if min(z, t1) - max(a, t0) > .04]
        falta = z - a - sum(t[2] for t in T); dst = f"medios/{b['id']}.mp4"
        if not T: print("SIN NADA", b["id"]); continue
        firma = json.dumps([[c["_firma"], round(s, 2), round(L, 2)] for c, s, L in T])
        if os.path.exists(dst) and FU.get(b["id"], {}).get("_corte") == firma: continue
        ent, fil = [], []
        for i, (c, s, L) in enumerate(T):
            n = round(L * 30) + (max(0, round(falta * 30)) if i == len(T) - 1 else 0); ent += ["-ss", f"{s:.3f}", "-i", "bodega/" + c["archivo"]]
            fil.append(f"[{i}:v]fps=30,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={max(1, n)},setpts=PTS-STARTPTS,setsar=1[v{i}]")
        fil.append("".join(f"[v{i}]" for i in range(len(T))) + f"concat=n={len(T)}:v=1:a=0[v]")
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "4", *ent, "-filter_complex", ";".join(fil), "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", dst], capture_output=True, text=True)
        if r.returncode: print("MAL", b["id"], r.stderr[-200:]); continue
        c, s, _ = T[0]; FU[b["id"]] = dict(video=c["video"], desde=round(c["ini"] + s, 1), titulo=c["titulo"], canal=c["canal"], q="a mano (bodega)", _corte=firma); print("ok", b["id"], flush=True)
        json.dump(FU, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(B), "beats")


def hoja():
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15); B = [b for b in json.load(open("beats.json", encoding="utf-8")) if os.path.exists(f"medios/{b['id']}.mp4")]; W, H = 316, 178
    for p in range(0, len(B), 16):
        im = Image.new("RGB", (6 * W + 10, 8 * (H + 22))); d = ImageDraw.Draw(im)
        for q, b in enumerate(B[p:p + 16]):
            X, Y = q % 2 * (3 * W + 10), q // 2 * (H + 22); L = b["t1"] - b["t0"]; d.text((X + 3, Y + 2), f"{b['id'][-3:]} · {b['texto'][:105]}", font=F, fill="yellow")
            for c, t in enumerate((.15, L / 2, L - .15)):
                r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{t:.2f}", "-i", f"medios/{b['id']}.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
                if len(r) == W * H * 3: im.paste(Image.frombytes("RGB", (W, H), r), (X + c * W, Y + 20))
        im.save(f"previews/medios_{p // 16 + 1}.jpg", quality=85); print("hoja", p // 16 + 1)


if __name__ == "__main__":
    A = sys.argv[1:]
    if A[:1] == ["hoja"]: hoja(); sys.exit()
    seco = "--seco" in A; A = [x for x in A if x != "--seco"]; P = reparto(json.load(open(A[0] if A else "timeline.json", encoding="utf-8"))); informe(P)
    if not seco: corta(P)
