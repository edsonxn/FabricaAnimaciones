# -*- coding: utf-8 -*-
"""cuadros §R78 de varias tomas (cada `paso` s) + su hoja: python _cuadros.py T1 T2 … [--paso 2.5]"""
import json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
args = [a for a in sys.argv[1:] if not a.startswith("--")]; paso = 2.5
if "--paso" in sys.argv: paso = float(sys.argv[sys.argv.index("--paso") + 1]); args = [a for a in args if a != str(paso) and a != sys.argv[sys.argv.index("--paso") + 1]]
L = json.load(open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), "_lista.json")))
for T in args:
    dur = L[T][1] - L[T][0]; ts = [round(i * paso, 2) for i in range(int(dur / paso) + 1)]
    SU = os.path.join(AQUI, '_sueltos.json'); SU = json.load(open(SU)) if '--sueltos' in sys.argv else {}          # {T: [t local, …]} = solo esos cuadros
    MAS = '--mas' in sys.argv                                            # juego completo + los sueltos
    if SU.get(T): ts = sorted(set(SU[T]) | (set(ts) if MAS else set()))
    if "--anclas" in sys.argv and (MAS or not SU.get(T)):          # y en cada ancla: dato 2D que entra + golpe de cámara, si no hay ya un cuadro a menos de .45 s
        H = json.load(open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), "_hud.json"), encoding="utf-8")).get(T, []); J = json.load(open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), T + ".json"), encoding="utf-8"))
        ex = [h["t0"] - L[T][0] + .7 for h in H if h.get("t0")] + [x - L[T][0] + .06 for h in H for x in h.get("tiros", [])] + [k["t"] for k in J["camara"]]
        for x in sorted(ex):
            if 0 <= x < dur and all(abs(x - y) > .45 for y in ts): ts.append(round(x, 2))
        ts.sort()
    if '--sinven' in sys.argv:                                           # fuera los que tapa un clip real
        VE = json.load(open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), '_ventanas.json'), encoding='utf-8')).get(T, [])
        ts = [t for t in ts if not any(a + .3 < t + L[T][0] < b - .3 for a, b, _ in VE)]
    print(T, len(ts), 'cuadros')
    dest = os.path.join(AQUI, "..", "previews", "_camara", T); os.makedirs(dest, exist_ok=True)
    for f in os.listdir(dest):
        if f.endswith(".jpg"): os.remove(os.path.join(dest, f))
    subprocess.run([sys.executable, "-X", "utf8", os.path.join(RAIZ, "nucleo", "atlas3d", "render.py"), os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), T + ".json"), dest,
                    "--cuadros", *map(str, ts)], check=True, cwd=RAIZ)
    subprocess.run([sys.executable, os.path.join(AQUI, "_hoja.py"), T], check=True)
_IP = os.path.join(AQUI, "_ing_pendiente")                                 # 28-dic: ingredientes de miniatura en la MISMA tanda (se borra la marca al terminar)
if os.path.exists(_IP):
    if subprocess.run([sys.executable, "-X", "utf8", os.path.join(AQUI, "_ing.py"), "render"], cwd=RAIZ).returncode == 0 and os.path.exists(_IP): os.remove(_IP)
