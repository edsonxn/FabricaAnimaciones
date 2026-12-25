# s/cuadro sin la carga: python mide_su.py <escena> <segundo> [prefijos a_ s_] → (105 cuadros - 15 cuadros) / 90. Dentro de turno.py
import json, os, subprocess, sys, time
if "--formada" in sys.argv: sys.argv.remove("--formada")
else: sys.exit("MIDE aplazada: va aparte, con --formada y un alias sin prioridad")
D = "videos/novela_ermitano"; n, t = sys.argv[1], float(sys.argv[2])
for p in sys.argv[3:] or ["a_", "s_"]:
    T = []
    for c in (15, 105):
        d = json.load(open(f"{D}/toma_aj/{p}{n}.json", encoding="utf-8")); d["de"], d["a"] = t, t + c / 30; f = f"{D}/toma_aj/m_{p}{n}.json"; json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False); x = time.time(); subprocess.run([sys.executable, "nucleo/atlas3d/render.py", f, f"{D}/previews/_mide.mp4"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); T.append(time.time() - x); os.remove(f)
    print("MIDE", p, n, round((T[1] - T[0]) / 90, 3), "s/cuadro", [round(q, 1) for q in T], flush=True)
