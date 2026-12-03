# -*- coding: utf-8 -*-
"""Render del motor SECUENCIA (secuencia YT: Warcraft, Tamriel, Runa, CoD, Radio Yermo…) en N tramos A LA VEZ (3-dic-2026).

`fab.py <v> video` dibuja los ~52 000 cuadros de un video de 29 min en UN proceso de Python (+ un x264): la CPU (8 núcleos /
16 hilos) queda casi ociosa y tarda ~55 min. Esto lanza N `fab.py <v> video --tramo a-b` en paralelo (mismo código, mismos
cuadros, mismo x264 crf 18) y los une sin recomprimir (concat -c copy) en salida/video_sin_audio.mp4. Calidad idéntica:
cada tramo empieza en un segundo entero, así los cuadros de un tramo y el siguiente son contiguos (f0 = a·FPS).

  python nucleo/video_paralelo.py <video> [--n 4] [--tramos 12 | --cortes 0,40,435,…]
  --n = procesos a la vez (4); --tramos = en cuántos pedazos (3 por proceso: los pesados no frenan a los demás).
  Reanudable: si se corta, vuelve a correrlo y solo rehace los tramos que no quedaron completos.

Después, como siempre: `fab.py <v> ambiente` (si no se hizo) → `mezcla` → `final` → `verificar`.
Memoria: ~2-3 GB por tramo; con < 4 GB libres por tramo usa menos (--n 2). No lo corras junto a otro render (turno.py).
"""
import json
import os
import subprocess
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def total_s(carpeta):
    """Duración del video = fin del último beat (como secuencia.video)."""
    r = subprocess.run([sys.executable, "-c", "import secuencia; print(secuencia.cargar_beats()[-1]['t1'])"],
                       cwd=carpeta, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=dict(os.environ, PYTHONPATH=os.pathsep.join([carpeta, os.path.join(RAIZ, "nucleo")]),
                                PYTHONIOENCODING="utf-8"))
    if r.returncode:
        raise SystemExit(f"no pude leer los beats: {r.stderr[-400:]}")
    return float(r.stdout.strip().splitlines()[-1])


def hilos_env(n):
    """Pocos hilos por tramo (como render.py): Python/OpenCV/numba/BLAS 1 hilo y x264 el resto de los núcleos repartido.
    Medido el 3-dic: sin esto, 4 tramos iban a 2-4 cuadros/s cada uno con el 39 % del CPU en el núcleo del sistema."""
    x264 = str(max(1, (os.cpu_count() or 16) // n - 1))
    return dict(os.environ, PYTHONIOENCODING="utf-8", FAB_HILOS="1", FAB_X264_HILOS=x264, OMP_NUM_THREADS="1",
                MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", NUMBA_NUM_THREADS="1")


def dura(ruta):
    """Duración de un mp4 terminado; None si no existe o quedó a medias (sin moov: proceso matado)."""
    if not os.path.exists(ruta):
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ruta],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def main(a):
    if not a:
        raise SystemExit(__doc__)
    v = a[0]
    n = int(a[a.index("--n") + 1]) if "--n" in a else 4                 # procesos A LA VEZ
    carpeta = os.path.join(RAIZ, "videos", v)
    total = total_s(carpeta)
    if "--cortes" in a:                                                  # a mano: --cortes 0,40,435,…  (segundos enteros)
        cortes = sorted({int(x) for x in a[a.index("--cortes") + 1].split(",") if x.strip()} | {0})
    else:
        # 3-dic: los tramos NO pesan igual (intro, Overgear, tomas 3D): muchos tramos cortos en cola (3 por proceso)
        # reparten solos la carga; con 4 tramos iguales, el de Overgear iba al 28 % cuando los otros al 55 %.
        k = int(a[a.index("--tramos") + 1]) if "--tramos" in a else 3 * n
        paso = int(total / k) + 1
        cortes = list(range(0, int(total), paso))
    cortes = [c for c in cortes if c < total] + [total]
    tramos = [(cortes[i], cortes[i + 1]) for i in range(len(cortes) - 1)]
    sal = os.path.join(carpeta, "salida")
    os.makedirs(sal, exist_ok=True)
    pieza = lambda de, a_: os.path.join(sal, f"tramo_{int(de)}_{int(a_)}.mp4")
    pend = [(de, a_) for de, a_ in tramos if not (dura(pieza(de, a_)) and abs(dura(pieza(de, a_)) - (a_ - de)) < .1)]
    if len(pend) < len(tramos):
        print(f"reanudo: {len(tramos) - len(pend)} de {len(tramos)} tramos ya estaban hechos", flush=True)
    t0 = time.time()
    vivos, malos, hechos = [], [], 0
    while pend or vivos:
        while pend and len(vivos) < n:
            de, a_ = pend.pop(0)
            if os.path.exists(pieza(de, a_)):
                os.remove(pieza(de, a_))                                 # a medias de un intento anterior
            log = open(os.path.join(sal, f"_tramo_{int(de)}.log"), "w", encoding="utf-8")
            p = subprocess.Popen([sys.executable, os.path.join(RAIZ, "fab.py"), v, "video", "--tramo", f"{de:g}-{a_:g}"],
                                 cwd=RAIZ, stdout=log, stderr=subprocess.STDOUT, env=hilos_env(n))
            vivos.append((p, de, a_, log, time.time()))
            print(f"{time.strftime('%H:%M:%S')} tramo {de:g}-{a_:g} s (pid {p.pid})", flush=True)
        time.sleep(3)
        for t in list(vivos):
            p, de, a_, log, ti = t
            if p.poll() is not None:
                vivos.remove(t)
                log.close()
                hechos += 1
                if p.returncode:
                    malos.append(f"{de:g}-{a_:g}")
                print(f"{time.strftime('%H:%M:%S')} {'FALLÓ' if p.returncode else 'listo'} {de:g}-{a_:g} s en "
                      f"{(time.time() - ti) / 60:.1f} min ({hechos}/{len(tramos)})", flush=True)
    if malos:
        raise SystemExit(f"FALLARON los tramos {malos}: mira salida/_tramo_*.log; vuelve a correr y reanuda")
    piezas = [pieza(de, a_) for de, a_ in tramos]
    lista = os.path.join(sal, "_tramos.txt")
    with open(lista, "w", encoding="utf-8") as f:
        f.writelines("file '" + p.replace(os.sep, "/") + "'\n" for p in piezas)
    dest = os.path.join(sal, "video_sin_audio.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy",
                    "-movflags", "+faststart", dest], check=True)
    dur = dura(dest) or 0.0
    print(f"listo: {dest}  {os.path.getsize(dest) / 1e6:.0f} MB · {dur:.2f} s (beats {total:.2f} s) · "
          f"{(time.time() - t0) / 60:.1f} min con {len(tramos)} tramos y {n} a la vez", flush=True)
    if abs(dur - total) > 0.1:
        raise SystemExit(f"OJO: la duración no cuadra ({dur:.2f} vs {total:.2f}); las piezas se quedan")
    json.dump(dict(tramos=tramos, a_la_vez=n, min=round((time.time() - t0) / 60, 1)),
              open(os.path.join(sal, "_tramos.json"), "w"))
    for p in piezas:                                # las piezas ya están dentro del video completo
        os.remove(p)


if __name__ == "__main__":
    main(sys.argv[1:])
