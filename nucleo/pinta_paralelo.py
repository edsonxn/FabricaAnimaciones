# -*- coding: utf-8 -*-
"""Dibuja los cuadros de un video en N procesos A LA VEZ (4-dic-2026) para los `montaje.py` propios de cada video.

Los `montaje.py` (`videos/<v>/montaje.py`: demos del Kit Atlas, campaña DC…) hacen
`for i in range(n): p.stdin.write(componer(i / FPS, ...).tobytes())`: dibujan en UN proceso (≈ 1 hilo de 16, 8 % de CPU)
y x264 se queda esperando cuadros 30+ min. `pintar()` reparte el dibujo entre N procesos (multiprocessing, spawn de
Windows) con los mismos argumentos de x264. Dos modos:

  · "tramos" (por omisión): la línea de tiempo se parte en tramos seguidos (3 por proceso, ≥ 10 s) que van en cola; cada
    hijo pinta su tramo de corrido y lo codifica con su propio x264 (núcleos repartidos), y al final se unen sin
    recomprimir (concat -c copy), como nucleo/video_paralelo.py. Cuadros crudos IDÉNTICOS (md5 de todos); el MP4 no es el
    mismo bit a bit (cada tramo es otro x264: mismo crf; PSNR 48,5 dB contra el de un proceso en la demo de Poniente).
  · "cuadros": tandas de `chunksize` cuadros repartidas (`Pool.imap` ordenado) y UN solo ffmpeg → MP4 idéntico bit a
    bit. Solo gana si fn_cuadro NO lee videos de corrido: cada hijo tiene que decodificar también los cuadros de las
    tandas de los demás (medido en la demo de Poniente: 899 lecturas para 88 cuadros propios → 4 procesos = 1,3×).

Uso en un montaje.py (la función de cuadro y la de estado van a nivel de módulo: los hijos IMPORTAN el script):

    import pinta_paralelo as PP                       # nucleo/ ya está en sys.path en los montaje.py

    def _estado():                                    # una vez por proceso: abre los VideoCapture, carga lo pesado
        tomas = [Toma(n) for n in TOMAS]; pasadas()
        return tomas, [Clip(*c) for c in CLIPS]

    def _cuadro(i, tomas, clips):                     # cuadro i → ndarray BGR uint8 (H, W, 3)
        return componer(i / FPS, tomas, clips)

    def video(destino):                               # antes: Popen(ffmpeg) + for i in range(n): … (la línea que cambia)
        PP.pintar(int(TOTAL * FPS), _cuadro, destino, fps=FPS, preparar=_estado, x264=["-preset", "medium", "-crf", "17"])

Reglas para que salga IDÉNTICO al bucle de un proceso:
  · cada hijo recibe cuadros SIEMPRE hacia adelante (i crece): los lectores que leen un video de corrido (cap.read()
    hasta el cuadro k, seek solo hacia atrás o al empezar) siguen funcionando.
  · lo que dependa del cuadro ANTERIOR dibujado por el mismo proceso (acumuladores, partículas que avanzan por cuadro,
    random sin semilla) NO es seguro: debe calcularse desde i (o g = i / FPS). Pruébalo con `comparar()` sobre 10-30 s
    del video (hash de TODOS los cuadros crudos de 1 contra N procesos).
  · `procesos=1` = el bucle de siempre, en este mismo proceso (sin Pool, UN ffmpeg).
  · env FAB_PINTA_PROCESOS / FAB_PINTA_MODO mandan sobre lo que diga el montaje (p. ej. 1 para depurar).

Hilos: los hijos nacen con FAB_HILOS=1 y OpenCV/numba/BLAS/decodificador a 1 hilo (como nucleo/video_paralelo.py);
x264 de cada tramo = núcleos/procesos − 1 hilos. Memoria: un hijo ≈ lo que use el montaje en un proceso (VideoCapture,
fuentes…) × procesos; en modo cuadros, además ≈ 6 MB por cuadro 1080p en vuelo (tope `en_vuelo`). No lo corras junto a
otro render: lánzalo con `turno.py` (para una PRUEBA sobre el video de otra sesión, `--yo prueba_<algo>`, no
`--yo <v>`: así espera a su montaje real; ver `docs/produccion_rapida.md` § 3).

    python nucleo/pinta_paralelo.py --prueba     (autoprueba sintética: 1 vs 4 procesos en los dos modos)
"""
import hashlib
import os
import subprocess
import sys
import threading
import time

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe" if os.path.exists(r"C:\ffmpeg\bin\ffmpeg.exe") else "ffmpeg"
X264 = ["-preset", "medium", "-crf", "17"]
HILOS_1 = dict(FAB_HILOS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", NUMBA_NUM_THREADS="1",
               OPENCV_FFMPEG_THREADS="1")

# --------------------------------------------------------------------------------------- lado del proceso hijo
_FN = None
_ESTADO = ()


def _iniciar(fn, preparar):
    """Inicializador de cada hijo: 1 hilo para OpenCV/numba y el estado propio (VideoCapture, fuentes…) del montaje."""
    global _FN, _ESTADO
    try:
        import cv2
        cv2.setNumThreads(1)
    except Exception:
        pass
    try:
        import numba
        numba.set_num_threads(1)
    except Exception:
        pass
    _FN = fn
    est = preparar() if preparar else ()
    _ESTADO = est if isinstance(est, tuple) else (est,)


def _uno(i):
    return _FN(i, *_ESTADO)


def _tramo(a, b, dest, fps, x264, ffmpeg, muestras, cada):
    """Modo tramos: el hijo pinta los cuadros a..b-1 SEGUIDOS y los codifica él mismo (su propio x264)."""
    t0, p, hs = time.time(), None, {}
    try:
        for i in range(a, b):
            fr = _FN(i, *_ESTADO)
            if p is None:
                p = _ffmpeg(dest, fr.shape[1], fr.shape[0], fps, x264, ffmpeg)
            if i in muestras:
                hs[i] = hashlib.md5(fr.tobytes()).hexdigest()
            p.stdin.write(fr.tobytes())
            if cada and (i - a) % cada == cada - 1:
                print(f"  tramo {a}-{b}: {i + 1 - a}/{b - a}  {(i + 1 - a) / (time.time() - t0):.1f} cuadros/s", flush=True)
    finally:
        if p:
            p.stdin.close()
            p.wait()
    return a, b, hs, (p.returncode if p else -1), time.time() - t0


# --------------------------------------------------------------------------------------- lado del proceso padre
def _ffmpeg(destino, w, h, fps, x264, ffmpeg):
    return subprocess.Popen([ffmpeg, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}",
                             "-framerate", str(fps), "-i", "-", "-c:v", "libx264", *x264, "-pix_fmt", "yuv420p", destino],
                            stdin=subprocess.PIPE)


def _pool(procesos, fn, preparar):
    import multiprocessing as mp
    viejo = {k: os.environ.get(k) for k in HILOS_1}
    os.environ.update(HILOS_1)                          # los hijos (spawn) heredan el entorno al nacer
    try:
        return mp.get_context("spawn").Pool(procesos, initializer=_iniciar, initargs=(fn, preparar))
    finally:
        for k, v in viejo.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def _cuadros(n, fn, preparar, procesos, chunksize, en_vuelo):
    """Genera (i, cuadro) EN ORDEN. procesos=1 → bucle normal; si no, Pool spawn con tope de cuadros en vuelo."""
    if procesos <= 1:
        est = preparar() if preparar else ()
        est = est if isinstance(est, tuple) else (est,)
        for i in range(n):
            yield i, fn(i, *est)
        return
    tope = threading.BoundedSemaphore(en_vuelo)
    alto = threading.Event()

    def tareas():                                       # el hilo de tareas del Pool se frena aquí: memoria acotada
        for i in range(n):
            while not tope.acquire(timeout=.5):
                if alto.is_set():                       # error/Ctrl+C: soltar el hilo para que terminate() no se trabe
                    return
            yield i

    pool = _pool(procesos, fn, preparar)
    try:
        for i, fr in enumerate(pool.imap(_uno, tareas(), chunksize)):
            yield i, fr
            tope.release()
        pool.close()
    except BaseException:
        alto.set()
        pool.terminate()                                # solo los hijos de ESTE pintado
        raise
    finally:
        pool.join()


def pintar(n_cuadros, fn_cuadro, destino, fps=30, procesos=4, x264=None, preparar=None, modo=None, chunksize=8,
           en_vuelo=None, tramos=None, ffmpeg=None, cada=300, hashes=None):
    """Dibuja `n_cuadros` con `fn_cuadro(i, *preparar())` en `procesos` procesos → `destino` (mp4 libx264).

    fn_cuadro: función de NIVEL DE MÓDULO (importable; spawn la vuelve a importar en cada hijo) → ndarray BGR uint8.
    preparar:  función de nivel de módulo, una vez por proceso; su resultado (tupla o un objeto) se pasa a fn_cuadro.
    x264:      argumentos de libx264 tras `-c:v libx264` (por omisión preset medium, crf 17); -pix_fmt yuv420p va siempre.
    procesos:  4 por omisión (env FAB_PINTA_PROCESOS manda; 1 = bucle de siempre, UN ffmpeg).
    modo:      "tramos" (por omisión; env FAB_PINTA_MODO) = cada hijo pinta tramos SEGUIDOS con su propio x264 (mismos
               argumentos, hilos repartidos) y se unen con concat -c copy · "cuadros" = tandas de `chunksize` cuadros
               repartidas y UN solo ffmpeg (MP4 idéntico bit a bit; solo gana si fn_cuadro no lee videos de corrido).
    tramos:    cuántos tramos en modo tramos (por omisión 3 por proceso, de ≥ 10 s): los pesados no frenan a los demás.
    hashes:    dict opcional {i: None}; se llena con el md5 del cuadro crudo i (para comparar() y pruebas).
    Devuelve dict(cuadros, segundos, cps, procesos, modo)."""
    procesos = int(os.environ.get("FAB_PINTA_PROCESOS", procesos))
    modo = os.environ.get("FAB_PINTA_MODO") or modo or "tramos"
    for nombre, f in (("fn_cuadro", fn_cuadro), ("preparar", preparar)):
        if procesos > 1 and f is not None and (f.__name__ == "<lambda>" or "<locals>" in f.__qualname__):
            raise ValueError(f"pinta_paralelo: {nombre} debe ser una función de nivel de módulo (no lambda ni anidada)")
    x264 = list(x264 or X264)
    ffmpeg = ffmpeg or FFMPEG
    t0 = time.time()
    if procesos > 1 and modo == "tramos":
        _pintar_tramos(n_cuadros, fn_cuadro, destino, fps, procesos, x264, preparar, tramos, ffmpeg, cada, hashes)
    else:
        modo = "cuadros" if procesos > 1 else "uno"
        _pintar_cuadros(n_cuadros, fn_cuadro, destino, fps, procesos, x264, preparar, chunksize,
                        en_vuelo or procesos * chunksize * 3, ffmpeg, cada, hashes, t0)
    seg = time.time() - t0
    print(f"  listo {n_cuadros} cuadros en {seg / 60:.1f} min ({n_cuadros / seg:.1f} cuadros/s, {procesos} procesos, "
          f"modo {modo})", flush=True)
    return dict(cuadros=n_cuadros, segundos=round(seg, 1), cps=round(n_cuadros / seg, 2), procesos=procesos, modo=modo)


def _pintar_tramos(n, fn, destino, fps, procesos, x264, preparar, k, ffmpeg, cada, hashes):
    """Tramos seguidos en cola (como nucleo/video_paralelo.py): cada hijo lee sus videos de corrido una sola vez."""
    k = k or max(procesos, min(3 * procesos, n // (10 * fps)))
    cortes = [round(j * n / k) for j in range(k + 1)]
    base = os.path.splitext(destino)[0]
    piezas = [(cortes[j], cortes[j + 1], f"{base}_tramo{j:03d}.mp4") for j in range(k) if cortes[j + 1] > cortes[j]]
    hilos = max(1, (os.cpu_count() or 16) // procesos - 1)          # x264 de cada tramo: los núcleos repartidos
    x264_t = x264 + ["-threads", str(hilos)]
    muestras = set(hashes or ())
    pool = _pool(procesos, fn, preparar)
    try:
        trabajos = [pool.apply_async(_tramo, (a, b, d, fps, x264_t, ffmpeg, muestras & set(range(a, b)), cada))
                    for a, b, d in piezas]
        for j, t in enumerate(trabajos):
            a, b, hs, rc, s = t.get()
            if rc:
                raise RuntimeError(f"pinta_paralelo: ffmpeg del tramo {a}-{b} falló (código {rc})")
            if hashes is not None:
                hashes.update(hs)
            print(f"  tramo {a}-{b} listo en {s / 60:.1f} min ({j + 1}/{len(piezas)})", flush=True)
        pool.close()
    except BaseException:
        pool.terminate()                                # solo los hijos de ESTE pintado
        raise
    finally:
        pool.join()
    lista = base + "_tramos.txt"
    with open(lista, "w", encoding="utf-8") as f:
        f.writelines("file '" + d.replace(os.sep, "/").replace("'", r"'\''") + "'\n" for _, _, d in piezas)
    subprocess.run([ffmpeg, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", destino],
                   check=True)
    for _, _, d in piezas:
        os.remove(d)
    os.remove(lista)


def _pintar_cuadros(n_cuadros, fn_cuadro, destino, fps, procesos, x264, preparar, chunksize, en_vuelo, ffmpeg, cada,
                    hashes, t0):
    p = None
    try:
        for i, fr in _cuadros(n_cuadros, fn_cuadro, preparar, procesos, chunksize, en_vuelo):
            if p is None:
                h, w = fr.shape[:2]
                p = _ffmpeg(destino, w, h, fps, x264, ffmpeg)
            if hashes is not None and i in hashes:
                hashes[i] = hashlib.md5(fr.tobytes()).hexdigest()
            p.stdin.write(fr.tobytes())
            if cada and i % cada == 0:
                v = (i + 1) / max(1e-6, time.time() - t0)
                print(f"  {i}/{n_cuadros}  {v:.1f} cuadros/s  quedan {(n_cuadros - i - 1) / v / 60:.1f} min "
                      f"({procesos} procesos)", flush=True)
    finally:
        if p:
            p.stdin.close()
            p.wait()
    if p is None or p.returncode:
        raise RuntimeError(f"pinta_paralelo: ffmpeg falló (código {p and p.returncode}) → {destino}")


def comparar(n_cuadros, fn_cuadro, carpeta, preparar=None, procesos=4, muestras=None, **kw):
    """Pinta lo mismo con 1 y con `procesos` procesos y compara el md5 de los cuadros CRUDOS (antes de x264): todos si
    muestras=None, si no `muestras` repartidos. Del MP4 da el md5 (igual bit a bit solo en modo cuadros) y la PSNR del
    de N procesos contra el de 1 (modo tramos: cada tramo es otro x264 → misma calidad, no los mismos bytes).
    Devuelve dict con tiempos, `igual` (cuadros crudos), `distintos`, `mp4_igual`, `psnr` y `acelera`."""
    os.makedirs(carpeta, exist_ok=True)
    if muestras:
        idx = sorted({int(round(k * (n_cuadros - 1) / max(1, muestras - 1))) for k in range(muestras)})
    else:
        idx = list(range(n_cuadros))
    res, dests = {}, {}
    for np_ in (1, procesos):
        hs = {i: None for i in idx}
        dests[np_] = dest = os.path.join(carpeta, f"_prueba_{np_}p.mp4")
        os.environ.pop("FAB_PINTA_PROCESOS", None)
        r = pintar(n_cuadros, fn_cuadro, dest, procesos=np_, preparar=preparar, hashes=hs, **kw)
        r["hashes"] = hs
        r["mp4_md5"] = hashlib.md5(open(dest, "rb").read()).hexdigest()
        res[np_] = r
    a, b = res[1], res[procesos]
    res["distintos"] = [i for i in idx if a["hashes"][i] != b["hashes"][i]]
    res["igual"] = not res["distintos"]
    res["cuadros_comparados"] = len(idx)
    if len(idx) > 12:                                    # no llenar la salida con 900 md5
        for r in (a, b):
            r["hashes"] = {i: r["hashes"][i] for i in idx[::max(1, len(idx) // 5)]}
    res["mp4_igual"] = a["mp4_md5"] == b["mp4_md5"]
    q = subprocess.run([kw.get("ffmpeg") or FFMPEG, "-v", "info", "-i", dests[procesos], "-i", dests[1], "-lavfi", "psnr",
                        "-f", "null", "-"], capture_output=True, text=True, errors="replace")
    lin = [x for x in q.stderr.splitlines() if "PSNR" in x and "average:" in x]
    res["psnr"] = lin[-1].split("average:")[1].split()[0] if lin else None      # inf = idénticos al decodificar
    res["acelera"] = round(a["segundos"] / max(1e-6, b["segundos"]), 2)
    return res


# --------------------------------------------------------------------------------------- autoprueba sintética
def _sint_estado():
    import numpy as np
    return (np.linspace(0, 255, 1920, dtype=np.float32),)


def _sint_cuadro(i, rampa):
    import cv2
    import numpy as np
    img = np.zeros((1080, 1920, 3), np.uint8)
    img[:] = (rampa[None, :, None] * (.5 + .5 * np.sin(i / 9 + np.arange(3)))).astype(np.uint8)
    for k in range(40):                                  # algo de trabajo de verdad por cuadro
        cv2.circle(img, (int(960 + 700 * np.cos(i / 20 + k)), int(540 + 400 * np.sin(i / 13 + k))), 30 + k, (k * 6, 255 - k * 6, 128), -1)
    return cv2.GaussianBlur(img, (31, 31), 0)


if __name__ == "__main__":
    if "--prueba" in sys.argv:
        import json
        import tempfile
        ok = True
        for modo in ("cuadros", "tramos"):
            r = comparar(240, _sint_cuadro, tempfile.mkdtemp(prefix="pinta_"), preparar=_sint_estado, cada=0, modo=modo)
            print(modo, json.dumps({k: v for k, v in r.items() if k not in (1, 4)}, ensure_ascii=False))
            ok &= r["igual"]
        sys.exit(0 if ok else 1)
    print(__doc__)
