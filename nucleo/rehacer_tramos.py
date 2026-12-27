# -*- coding: utf-8 -*-
"""Arreglos DESPUÉS del MASTER en el motor SECUENCIA sin re-renderizar todo (4-dic-2026, wow_bandas_9dic).

`fab.py <v> video --rehacer` solo existe en el motor viejo (render.py con segmentos/). En SECUENCIA, cambiar 3 rótulos tras el
MASTER obligaba a rehacer los 29 min (33 min con video_paralelo). Esto:
  1. toma la pista de video que ya existe (salida/video_sin_audio.mp4 o, si `final` ya la borró, la del MASTER);
  2. estira cada rango pedido hasta los keyframes de esa pista (IDR: x264 corta ahí con GOP cerrado) y une los que se tocan;
  3. dibuja SOLO esos rangos con `fab.py <v> video --tramo a-b` (cuadro exacto: el tramo empieza en el keyframe), N a la vez;
  4. parte la pista vieja en esos keyframes SIN recomprimir (segment -c copy) y la vuelve a unir (concat -c copy) con las piezas
     nuevas en salida/video_sin_audio.mp4. Lo de fuera de los rangos queda bit a bit igual.
Después, como siempre: `fab.py <v> final` (toma video_sin_audio.mp4 + audio/final.wav y vuelve a anexar la pantalla final).

  python nucleo/rehacer_tramos.py <video> 44-46 107.8-123 462.8-520.6 [--n 4] [--seco]
  --seco = solo dice qué rangos (ya estirados a keyframes) rehará y cuántos segundos son, sin dibujar nada.
Va dentro de turno.py como cualquier render: python nucleo/atlas3d/turno.py --yo <v> "python nucleo/rehacer_tramos.py <v> …"
"""
import bisect
import os
import shutil
import subprocess
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import video_paralelo as VP  # noqa: E402

FPS = 30


def probe(args, ruta):
    r = subprocess.run(["ffprobe", "-v", "error", *args, "-of", "csv=p=0", ruta], capture_output=True, text=True, check=True)
    return [x.split(",")[0].strip() for x in r.stdout.splitlines() if x.split(",")[0].strip()]


def cuadros(ruta):
    return int(probe(["-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets"], ruta)[0])


def main(a):
    if len(a) < 2:
        raise SystemExit(__doc__)
    v = a[0]
    n = int(a[a.index("--n") + 1]) if "--n" in a else 4
    pedidos = [tuple(float(x) for x in s.split("-")) for s in a[1:] if "-" in s and s[0].isdigit()]
    carpeta = os.path.join(RAIZ, "videos", v)
    sal = os.path.join(carpeta, "salida")
    total = VP.total_s(carpeta)
    ntot = int(round(total * FPS))                                    # cuadros del render completo (secuencia.video)
    fuente = os.path.join(sal, "video_sin_audio.mp4")
    if not os.path.exists(fuente):
        m = [x for x in os.listdir(sal) if x.endswith("_MASTER.mp4")]
        if not m:
            raise SystemExit("no hay salida/video_sin_audio.mp4 ni MASTER de donde partir")
        fuente = os.path.join(sal, m[0])
    t_ini = float(probe(["-select_streams", "v:0", "-show_entries", "stream=start_time"], fuente)[0])
    claves = sorted({round((float(t) - t_ini) * FPS) for t in
                     probe(["-select_streams", "v:0", "-skip_frame", "nokey", "-show_entries", "frame=pts_time"], fuente)})
    # 9-dic-2026 (tes_tesoros_escondidos): video_paralelo corta el último tramo con int() y deja int(total·30) cuadros, uno
    # menos que round(total·30) cuando total·30 termina en ≥ ,5 (1145,625 s → 34 368, no 34 369) y la unión fallaba por 1 cuadro.
    # Manda la pista real: video_sin_audio = sus cuadros; MASTER = el IDR de la pantalla final que caiga en int() o round().
    if fuente.endswith("video_sin_audio.mp4"):
        ntot = cuadros(fuente)
    else:                                                             # el IDR de la pantalla final puede venir con un hueco
        fin = next((c for c in (int(round(total * FPS)), int(total * FPS)) if c in claves), None)   # de ¾ de cuadro en
        if fin is not None:                                           # los pts (34 368,75 → «34 369»): cuento los paquetes
            pts = [float(x) for x in probe(["-select_streams", "v:0", "-show_entries", "packet=pts_time"], fuente)]
            ntot = sum(1 for p in pts if (p - t_ini) * FPS < fin - .5)
        else:                                                         # 26-dic (fls_fricks): MASTER SIN pantalla final:
            ntot = min(ntot, cuadros(fuente))                         # mandan sus cuadros (15 085, no round() = 15 086)
    claves = [k for k in claves if k < ntot] + [ntot]                 # el MASTER trae la pantalla final: su IDR = ntot
    rangos = []
    for de, hasta in sorted(pedidos):
        i = max(0, bisect.bisect_right(claves, int(de * FPS)) - 1)
        j = min(len(claves) - 1, bisect.bisect_left(claves, int(hasta * FPS + .999)))
        r = [claves[i], claves[j]]
        if rangos and r[0] <= rangos[-1][1]:
            rangos[-1][1] = max(rangos[-1][1], r[1])
        else:
            rangos.append(r)
    seg = sum(b - a_ for a_, b in rangos) / FPS
    print(f"fuente: {os.path.basename(fuente)} ({len(claves)} keyframes) · {len(rangos)} rangos, {seg:.1f} s de {total:.0f} s:")
    for a_, b in rangos:
        print(f"  {a_ / FPS:8.3f}-{b / FPS:8.3f} s  (cuadros {a_}-{b})")
    if "--seco" in a:
        return
    tr = lambda r: (f"{(r[0] + .01) / FPS:.5f}", f"{(r[1] + .01) / FPS:.5f}")     # +0,01 cuadro: int() cae justo en el cuadro
    pieza = lambda r: os.path.join(sal, f"tramo_{int(float(tr(r)[0]))}_{int(float(tr(r)[1]))}.mp4")
    t0, pend, vivos, malos = time.time(), [r for r in rangos if not (os.path.exists(pieza(r)) and cuadros(pieza(r)) == r[1] - r[0])], [], []
    while pend or vivos:
        while pend and len(vivos) < n:
            r = pend.pop(0)
            log = open(os.path.join(sal, f"_rehacer_{r[0]}.log"), "w", encoding="utf-8")
            p = subprocess.Popen([sys.executable, os.path.join(RAIZ, "fab.py"), v, "video", "--tramo", "-".join(tr(r))],
                                 cwd=RAIZ, stdout=log, stderr=subprocess.STDOUT, env=VP.hilos_env(n))
            vivos.append((p, r, log, time.time()))
            print(f"{time.strftime('%H:%M:%S')} dibujo {r[0] / FPS:.2f}-{r[1] / FPS:.2f} s (pid {p.pid})", flush=True)
        time.sleep(2)
        for t in list(vivos):
            p, r, log, ti = t
            if p.poll() is not None:
                vivos.remove(t)
                log.close()
                ok = p.returncode == 0 and cuadros(pieza(r)) == r[1] - r[0]
                if not ok:
                    malos.append(r)
                print(f"{time.strftime('%H:%M:%S')} {'listo' if ok else 'FALLÓ'} {r[0] / FPS:.2f}-{r[1] / FPS:.2f} s en "
                      f"{(time.time() - ti) / 60:.1f} min", flush=True)
    if malos:
        raise SystemExit(f"FALLARON {malos}: mira salida/_rehacer_*.log (vuelve a correrlo: reanuda)")
    # partir la pista vieja en los bordes de los rangos (solo video, sin recomprimir) y unir viejo/nuevo alternados
    tmpd = os.path.join(sal, "_rehacer_partes")
    shutil.rmtree(tmpd, ignore_errors=True)
    os.makedirs(tmpd)
    bordes = sorted({k for r in rangos for k in r if 0 < k < ntot} | {ntot})
    # medio cuadro ANTES del keyframe: el muxer segment ve la pista ya corrida a 0 (sin el start_time de 0,021 s del
    # MASTER), y con t_ini + k/30 caía 17 ms después del IDR y cortaba en el SIGUIENTE (4-dic, falló así la 1.ª vez)
    tiempos = ",".join(f"{(k - .5) / FPS:.4f}" for k in bordes)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", fuente, "-map", "0:v:0", "-c", "copy", "-f", "segment",
                    "-segment_times", tiempos, "-reset_timestamps", "1", os.path.join(tmpd, "v%03d.mp4")], check=True)
    viejas = sorted(os.listdir(tmpd))
    cortes = [0] + bordes                                              # la parte i va de cortes[i] a cortes[i+1]
    nuevas = {r[0]: pieza(r) for r in rangos}
    lista, armado = os.path.join(tmpd, "_lista.txt"), 0
    with open(lista, "w", encoding="utf-8") as f:
        for i in range(len(cortes) - 1):
            ruta = nuevas.get(cortes[i]) or os.path.join(tmpd, viejas[i])
            esperado = cortes[i + 1] - cortes[i]
            if cuadros(ruta) != esperado:
                raise SystemExit(f"la parte {i} ({ruta}) trae {cuadros(ruta)} cuadros y esperaba {esperado}: no uno nada")
            f.write("file '" + ruta.replace(os.sep, "/") + "'\n")
            armado += esperado
    dest = os.path.join(sal, "video_sin_audio.mp4")
    tmp = dest + ".nuevo.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy",
                    "-movflags", "+faststart", tmp], check=True)
    if cuadros(tmp) != ntot:
        raise SystemExit(f"OJO: el armado trae {cuadros(tmp)} cuadros y el video {ntot}: queda en {tmp}")
    os.replace(tmp, dest)
    shutil.rmtree(tmpd, ignore_errors=True)
    for r in rangos:
        os.remove(pieza(r))
    print(f"listo: {dest} · {ntot} cuadros · {seg:.1f} s redibujados en {(time.time() - t0) / 60:.1f} min. "
          f"Sigue: fab.py {v} final", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
