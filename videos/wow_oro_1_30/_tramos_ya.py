# -*- coding: utf-8 -*-
"""Imagen por tramos (25-dic): se adelanta todo menos los tramos de las tomas 3D que faltan (P14A, P12A).
  python _tramos_ya.py a|b   dibuja su mitad (3 a la vez), sin los de ESPERAN; reanudable · uso: DENTRO de turno.py
  python _tramos_ya.py viejos   borra los tramos más viejos que una toma 3D que pisan (antes del paso 2)
  python _tramos_ya.py cortes   la lista para video_paralelo --cortes"""
import os, sys, time, subprocess
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [D, os.path.join(R, "nucleo")]
os.chdir(D)
import video_paralelo as VP
CORTES = [0, 75, 150, 174, 255, 337, 358, 445, 546, 618, 712, 800, 880, 980, 1080, 1180, 1290, 1400, 1490]
ESPERAN = set()                            # 25-dic 15:25: P14A y P12A ya instaladas con ✔
def plan():
    tot = VP.total_s(D); c = CORTES + [tot]; return [(c[i], c[i + 1]) for i in range(len(c) - 1)]
pieza = lambda a, b: os.path.join(D, "salida", f"tramo_{int(a)}_{int(b)}.mp4")
def viejos():
    import efectos as e
    for a, b in plan():
        p = pieza(a, b)
        if not os.path.exists(p): continue
        lg = os.path.join(D, "salida", f"_tramo_{int(a)}.log"); ini = os.path.getctime(lg) if os.path.exists(lg) else 0   # creación = inicio del dibujo
        for k, (t0, t1) in e.PLAN.items():
            f = os.path.join(D, "atlas", "render", k + ".mp4")
            if t0 - 1 < b and t1 + 1 > a and os.path.getmtime(f) > ini:   # la toma cambió después de empezar a dibujarlo
                print("rehacer", os.path.basename(p), "por", k); os.remove(p); break
    if os.path.exists("efectos.py"): print("efectos.py:", time.ctime(os.path.getmtime("efectos.py")))
def dibuja(mitad):
    P = [x for x in plan() if x[0] not in ESPERAN]; P = [x for x in P if (x[0] < 712) == (mitad == "a")]
    P = [x for x in P if not (VP.dura(pieza(*x)) and abs(VP.dura(pieza(*x)) - (x[1] - x[0])) < .1)]
    os.makedirs("salida/_prog", exist_ok=True); vivos, mal, t0 = [], [], time.time()
    while P or vivos:
        while P and len(vivos) < 3:
            a, b = P.pop(0); log = open(f"salida/_tramo_{int(a)}.log", "w", encoding="utf-8")
            vivos.append((subprocess.Popen([sys.executable, os.path.join(R, "fab.py"), "wow_oro_1_30", "video", "--tramo", f"{a:g}-{b:g}"], cwd=R, stdout=log,
                          stderr=subprocess.STDOUT, env=dict(VP.hilos_env(3), FAB_PROGRESO=os.path.join(D, "salida", "_prog", f"t{int(a)}.json"))), a, b, time.time()))
        time.sleep(3)
        for t in list(vivos):
            if t[0].poll() is not None:
                vivos.remove(t); d = VP.dura(pieza(t[1], t[2])); ok = t[0].returncode == 0 and d and abs(d - (t[2] - t[1])) < .1
                print(f"{'listo' if ok else 'FALLÓ'} {t[1]:g}-{t[2]:g} en {(time.time() - t[3]) / 60:.1f} min", flush=True)
                if not ok: mal.append(t[1])
    print(f"mitad {mitad}: {(time.time() - t0) / 60:.1f} min · fallos {mal}"); sys.exit(1 if mal else 0)
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "cortes": print(",".join(map(str, CORTES)))
    elif m == "viejos": viejos()
    else: dibuja(m)
