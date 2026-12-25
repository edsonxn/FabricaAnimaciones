# -*- coding: utf-8 -*-
"""Rehace SOLO los segundos que cambiaron de una toma ya renderizada y los pega en su mp4 (y en sus anclas), sin mover la duración.
   python parches.py ver T…    → qué tramos tocaría (sin GPU)
   python parches.py haz T…    → (dentro de turno.py) renderiza los tramos en render/parche/, deja render/parche/T_nuevo.mp4 (la vieja sigue en su sitio)
   python parches.py pon T…    → tras mirarla y con el ✔: guarda la vieja en render/viejas/ y pone la nueva en render/"""
import json, math, os, shutil, subprocess, sys, time
import entradas
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); D = os.path.join(A, "render"); P = os.path.join(D, "parche"); O = os.path.join(D, "viejas"); FF = r"C:\ffmpeg\bin\ffmpeg.exe"; FP = 30
lee = lambda p: json.load(open(p, encoding="utf-8"))


def tramos(T):
    a, b = lee(os.path.join(D, T + ".json")), lee(os.path.join(A, "tomas", T + ".json")); f = b["a"]
    assert a["a"] == f and len(a["capas"]) == len(b["capas"]) and a["camara"] == b["camara"], T + ": cambió algo más que las capas → render completo"
    W = []
    for x, y in zip(a["capas"], b["capas"]):
        if x == y: continue
        n = y.get("ancla") or y["tipo"]; dif = {k for k in set(x) | set(y) if x.get(k) != y.get(k)}; ok = False
        if "t0" in dif or ("op" in dif and y.get("op") and y["op"][0][1] == 0) or "entra" in dif: W.append((min(x.get("t0", 0), y.get("t0", 0)), max(x.get("t0", 0), y.get("t0", 0)) + .85, n)); ok = True
        if "t1" in dif or ("op" in dif and y.get("op") and y["op"][-1][1] == 0): W.append((min(x.get("t1", f), y.get("t1", f)) - .35, max(x.get("t1", f), y.get("t1", f)) + .1, n)); ok = True
        if x.get("camina") and y.get("camina") and x["camina"] != y["camina"]:      # hasta el último instante en que va por otro lado
            v = [q / FP for q in range(int(max(x.get("t0", 0), y.get("t0", 0)) * FP), int(min(x.get("t1", f), y.get("t1", f)) * FP)) if math.dist(entradas.pos(x, q / FP), entradas.pos(y, q / FP)) > 1e-5]
            if v: W.append((v[0], v[-1] + .1, n)); ok = True
        if "anims" in dif or not ok: W.append((min(x.get("t0", 0), y.get("t0", 0)), f, n))
    S = []
    for q, w, n in sorted(W):
        i, j = max(0, math.floor(q * FP) - 1), min(round(f * FP), math.ceil(w * FP) + 1)
        if S and i <= S[-1][1] + 20: S[-1][1] = max(S[-1][1], j); S[-1][2].add(n)
        else: S.append([i, j, {n}])
    return S, round(f * FP), b


if __name__ == "__main__":
    os.makedirs(P, exist_ok=True); os.makedirs(O, exist_ok=True); tot = 0
    if sys.argv[1] == "pon":
        for T in sys.argv[2:]:
            for x in (".mp4", ".json", ".anclas.json"):
                if not os.path.exists(os.path.join(O, T + x)): shutil.copy(os.path.join(D, T + x), os.path.join(O, T + x))
                os.replace(os.path.join(P, T + "_nuevo" + x), os.path.join(D, T + x))
            print("puesta", T)
        sys.exit()
    if sys.argv[1] == "rehaz": F_ = dict(a.split(":") for a in sys.argv[2:]); sys.argv[1:] = ["haz", *F_]      # rehaz T:a-b,c-d → tramos a mano, sobre el parche que ya había (si no hay, sobre la instalada)
    else: F_ = {}
    for T in sys.argv[2:]:
        bas = os.path.join(P, T + "_nuevo") if T in F_ and os.path.exists(os.path.join(P, T + "_nuevo.mp4")) else os.path.join(D, T)
        if bas.endswith("_nuevo"):
            for x in (".mp4", ".anclas.json"): shutil.copy(bas + x, os.path.join(P, T + "_base" + x))
            bas = os.path.join(P, T + "_base")
        if T in F_: X = lee(os.path.join(A, "tomas", T + ".json")); N = round(X["a"] * FP); S = [[max(0, math.floor(float(a) * FP)), min(N, math.ceil(float(b) * FP)), {"a mano"}] for a, b in (w.split("-") for w in F_[T].split(","))]
        else: S, N, X = tramos(T)
        tot += sum(j - i for i, j, _ in S) / FP; print(T, " + ".join(f"{i / FP:.2f}-{j / FP:.2f}" for i, j, _ in S), "de", N / FP, "s ·", *sorted(set().union(*[n for *_, n in S]) if S else []), flush=True)
        if sys.argv[1] != "haz" or not S: continue
        t0 = time.time(); viejo = bas + ".mp4"; anc = lee(bas + ".anclas.json"); trozos = []
        for n, (i, j, _) in enumerate(S):
            e = os.path.join(P, f"{T}_{n}.json"); json.dump({**X, "de": i / FP, "a": j / FP}, open(e, "w", encoding="utf-8"), ensure_ascii=False); m = e[:-5] + ".mp4"
            subprocess.run([sys.executable, os.path.join(R, "nucleo/atlas3d/render.py"), e, m], cwd=R, check=True); trozos.append(m); q = lee(m[:-4] + ".anclas.json")["anclas"]; assert len(q) == j - i; anc["anclas"][i:j] = q
        assert len(anc["anclas"]) == N; ent, fil, orden, c = ["-i", viejo], [], "", 0
        for n, (i, j, _) in enumerate(S):
            ent += ["-i", trozos[n]]
            if i > c: fil.append(f"[0:v]trim=start_frame={c}:end_frame={i},setpts=PTS-STARTPTS[v{n}]"); orden += f"[v{n}]"
            fil.append(f"[{n + 1}:v]setpts=PTS-STARTPTS[p{n}]"); orden += f"[p{n}]"; c = j
        if c < N: fil.append(f"[0:v]trim=start_frame={c},setpts=PTS-STARTPTS[z]"); orden += "[z]"
        nuevo = os.path.join(P, T + "_nuevo.mp4"); fil.append(f"{orden}concat=n={orden.count('[')}:v=1:a=0,fps={FP}[o]")
        subprocess.run([FF, "-v", "error", "-y", *ent, "-filter_complex", ";".join(fil), "-map", "[o]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", nuevo], check=True)
        k = int(subprocess.run([r"C:\ffmpeg\bin\ffprobe.exe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", nuevo], capture_output=True, text=True).stdout.strip().strip(","))
        if k != N: print("PARCHE", T, f"✘ {k} cuadros en vez de {N}: se queda la versión vieja", flush=True); continue
        json.dump(anc, open(os.path.join(P, T + "_nuevo.anclas.json"), "w")); json.dump(X, open(os.path.join(P, T + "_nuevo.json"), "w", encoding="utf-8"), ensure_ascii=False)
        print("PARCHE", T, "listo para mirar", f"{time.time() - t0:.0f} s", flush=True)
    ex = os.path.join(P, "extra.txt")                       # tramos sumados con el turno ya formado: una línea «T:a-b,c-d …»
    if os.path.exists(ex): l = open(ex, encoding="utf-8").read().split(); os.replace(ex, ex[:-4] + "_hecha.txt"); subprocess.run([sys.executable, "-X", "utf8", os.path.abspath(__file__), "rehaz", *l]) if l else None
    print("parches: listo ·", round(tot, 1), "s de toma")
