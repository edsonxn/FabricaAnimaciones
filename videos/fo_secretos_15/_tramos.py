"""Adelanta tramos del MASTER (los que no tocan una toma 3D pendiente) con los mismos nombres que video_paralelo.py, que luego los
da por hechos y solo dibuja los que falten.  python _tramos.py a-b a-b …   (dentro de turno.py)"""
import os, subprocess, sys, time
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.basename(AQ); R = os.path.dirname(os.path.dirname(AQ))
sys.path.insert(0, os.path.join(R, "nucleo"))
import video_paralelo as VP
T = VP.total_s(AQ); N = 4; S = os.path.join(AQ, "salida")
tr = [tuple(T if x == "fin" else int(x) for x in a.split("-")) for a in sys.argv[1:]]
pz = lambda a, b: os.path.join(S, f"tramo_{int(a)}_{int(b)}.mp4")
pend = [(a, b) for a, b in tr if not (VP.dura(pz(a, b)) and abs(VP.dura(pz(a, b)) - (b - a)) < .1)]
vivos, malos, t0 = [], [], time.time()
while pend or vivos:
    while pend and len(vivos) < N:
        a, b = pend.pop(0)
        if os.path.exists(pz(a, b)): os.remove(pz(a, b))
        lg = open(os.path.join(S, f"_tramo_{int(a)}.log"), "w", encoding="utf-8")
        vivos.append((subprocess.Popen([sys.executable, os.path.join(R, "fab.py"), V, "video", "--tramo", f"{a:g}-{b:g}"], cwd=R, stdout=lg, stderr=subprocess.STDOUT,
                                       env=dict(VP.hilos_env(N), FAB_PROGRESO=os.path.join(S, f"_prog_{int(a)}.json"))), a, b, lg, time.time()))
    time.sleep(3)
    for x in list(vivos):
        p, a, b, lg, ti = x
        if p.poll() is not None:
            vivos.remove(x); lg.close()
            if p.returncode: malos.append((a, b))
            print(f"{time.strftime('%H:%M:%S')} {'FALLO' if p.returncode else 'listo'} {a:g}-{b:g} en {(time.time() - ti) / 60:.1f} min", flush=True)
print("TRAMOS", "FALLARON " + str(malos) if malos else "LISTOS", f"{(time.time() - t0) / 60:.1f} min"); sys.exit(bool(malos))
