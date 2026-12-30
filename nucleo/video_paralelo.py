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

Panel (9-dic-2026): cada tramo anota su avance en salida/progreso_tramos/t<de>.json (FAB_PROGRESO) y esto los SUMA en
salida/progreso_render.json (clase Avance), con el detalle por tramo en `paralelo`: la tarjeta «Render en vivo» enseña el
video ENTERO, dónde va cada tramo y la hora de término de la cola completa. Antes los N tramos escribían el mismo archivo
y se pisaban: la tarjeta enseñaba un solo tramo de 2:14 (el último que escribió) con SU hora de término.
"""
import heapq
import json
import os
import subprocess
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = int(os.environ.get("FAB_FPS", "30"))                               # el mismo que secuencia.FPS
PREP_S = 20.0                       # arranque de un tramo (cargar efectos.py, clips…) hasta su primer cuadro, si aún no se midió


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


def _leer(ruta):
    try:
        with open(ruta, encoding="utf-8") as fh:
            d = json.load(fh)
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


def _escribir(ruta, datos):
    """Atómico, como secuencia._progreso (el panel lo lee mientras corre). Un fallo aquí no para el render."""
    try:
        with open(ruta + ".tmp", "w", encoding="utf-8") as fh:
            json.dump(datos, fh, ensure_ascii=False)
        os.replace(ruta + ".tmp", ruta)
    except OSError:
        pass


class Avance:
    """Suma el avance de los tramos en salida/progreso_render.json, con la forma que ya lee el panel (pid, inicio, f0, f1,
    frame = cuadros dibujados en TOTAL…) y el detalle por tramo en `paralelo` (nucleo/panel.py: info_render_paralelo).
    Hora de término = la cola simulada: los tramos vivos acaban a su ritmo medido y los pendientes entran en el primer
    hueco libre al ritmo medio de un proceso (más su arranque)."""

    def __init__(self, sal, tramos, n, total, hechos):
        self.sal, self.n, self.total, self.t0 = sal, n, total, time.time()
        self.dir = os.path.join(sal, "progreso_tramos")
        os.makedirs(self.dir, exist_ok=True)
        for f in os.listdir(self.dir):                                   # restos de una corrida anterior
            try:
                os.remove(os.path.join(self.dir, f))
            except OSError:
                pass
        self.ruta = os.path.join(sal, "progreso_render.json")
        self.tr = []
        for de, a_ in tramos:
            f0, f1 = int(de * FPS), int(min(total, a_) * FPS)            # como secuencia.video con --tramo
            listo = (de, a_) in hechos
            self.tr.append(dict(de=de, a=a_, f0=f0, f1=f1, frame=f1 if listo else f0, estado="listo" if listo else "pendiente",
                                salida=f"salida/tramo_{int(de)}_{int(a_)}.mp4", prog=os.path.join(self.dir, f"t{int(de)}.json"),
                                lanzado=None, ini=None, fin=None, beat=None, vel=None))

    def _t(self, de):
        return next(t for t in self.tr if t["de"] == de)

    def ruta_tramo(self, de):
        return self._t(de)["prog"]

    def arranca(self, de):
        self._t(de).update(estado="dibujando", lanzado=time.time())

    def cierra(self, de, ok):
        t = self._t(de)
        self.leer()
        t.update(estado="listo" if ok else "error", fin=t.get("fin") or time.time())
        if ok:
            t["frame"] = t["f1"]

    def leer(self):
        for t in self.tr:
            if t["estado"] not in ("dibujando", "codificando"):
                continue
            p = _leer(t["prog"])
            if not p:
                continue
            t.update(frame=min(t["f1"], max(t["f0"], int(p.get("frame") or t["f0"]))), ini=p.get("inicio") or t["ini"],
                     beat=p.get("beat"), fin=p.get("fin"))
            if p.get("estado") == "codificando":
                t["estado"] = "codificando"
            hechos, dt = t["frame"] - t["f0"], float(p.get("ahora") or 0) - float(t["ini"] or 0)
            if hechos > 0 and dt > 0:
                t["vel"] = hechos / dt                                     # cuadros por segundo de reloj, de ESTE proceso

    def _estimar(self, ahora):
        """Cuándo acaba cada tramo (ini_est + cuadros / vel_est) y la hora de término de todo; None sin ritmo medido."""
        eta = self._cola(ahora)
        if eta is None:
            for t in self.tr:
                t["ini_est"] = t["vel_est"] = t["fin_est"] = None
        return eta

    def _cola(self, ahora):
        vels = [t["vel"] for t in self.tr if t.get("vel")]
        hechos = [t for t in self.tr if t["estado"] == "listo" and t.get("ini") and t.get("fin") and t["fin"] > t["ini"]]
        vels += [(t["f1"] - t["f0"]) / (t["fin"] - t["ini"]) for t in hechos]
        vref = sum(vels) / len(vels) if vels else None
        preps = [t["ini"] - t["lanzado"] for t in self.tr if t.get("ini") and t.get("lanzado") and t["ini"] >= t["lanzado"]]
        prep = sum(preps) / len(preps) if preps else PREP_S
        huecos, eta = [], ahora
        for t in self.tr:
            t["ini_est"] = t["vel_est"] = t["fin_est"] = None
            if t["estado"] == "codificando":
                t["fin_est"] = ahora
            elif t["estado"] == "dibujando":
                v = t.get("vel") or vref
                ini = t.get("ini") or ((t["lanzado"] or ahora) + prep)
                if not v:
                    return None
                t.update(ini_est=ini, vel_est=v, fin_est=max(ahora, ini + (t["f1"] - t["f0"]) / v))
            else:
                continue
            huecos.append(t["fin_est"])
            eta = max(eta, t["fin_est"])
        if any(t["estado"] == "pendiente" for t in self.tr):
            if not vref:
                return None
            huecos += [ahora] * max(0, self.n - len(huecos))
            heapq.heapify(huecos)
            for t in self.tr:
                if t["estado"] == "pendiente":
                    ini = heapq.heappop(huecos) + prep
                    t.update(ini_est=ini, vel_est=vref, fin_est=ini + (t["f1"] - t["f0"]) / vref)
                    heapq.heappush(huecos, t["fin_est"])
                    eta = max(eta, t["fin_est"])
        return eta

    def escribe(self, estado=None, **extra):
        ahora = time.time()
        self.leer()
        eta = self._estimar(ahora)
        vivos = [t for t in self.tr if t["estado"] in ("dibujando", "codificando")]
        estado = estado or ("error" if any(t["estado"] == "error" for t in self.tr) and not vivos else "dibujando")
        campos = ("de", "a", "f0", "f1", "frame", "estado", "salida", "ini", "fin", "beat", "ini_est", "vel_est", "fin_est")
        _escribir(self.ruta, dict(
            pid=os.getpid(), inicio=self.t0, fps=FPS, f0=self.tr[0]["f0"], f1=self.tr[-1]["f1"],
            frame=self.tr[0]["f0"] + sum(t["frame"] - t["f0"] for t in self.tr), total=self.total,
            salida=vivos[0]["salida"] if vivos else self.tr[0]["salida"], tramo=None, nbeats=None, beat=None, beat_i=None,
            estado=estado, ahora=ahora, **extra,
            paralelo=dict(a_la_vez=self.n, eta_fin=eta, tramos=[{k: t.get(k) for k in campos} for t in self.tr])))

    def limpia(self):
        for t in self.tr:
            try:
                os.remove(t["prog"])
            except OSError:
                pass
        try:
            os.rmdir(self.dir)
        except OSError:
            pass


def turbo_n():
    """Modo de máxima potencia: hasta 7 a la vez (con 4 se usaba ~30 % del procesador)."""
    try:
        with open(os.path.join(RAIZ, "nucleo", "datos", "maquina", "potencia.json"), encoding="utf-8") as f:
            return 7 if json.load(f).get("on") else 0
    except (OSError, ValueError):
        return 0


def cabe_otro(vivos):
    """Del 5.º tramo en adelante: solo con ≥ 6 GB de RAM libre y 25 s después del último, para que ya se vea lo que ocupa."""
    if len(vivos) < 4:
        return True
    import psutil
    return psutil.virtual_memory().available / 2 ** 30 > 6 and time.time() - vivos[-1][4] > 25


def main(a):
    if not a:
        raise SystemExit(__doc__)
    v = a[0]
    n = int(a[a.index("--n") + 1]) if "--n" in a else 4                 # procesos A LA VEZ
    n = max(n, turbo_n())                                               # 30-dic: `fab.py potencia on` = hasta 7 si la RAM alcanza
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
    av = Avance(sal, tramos, n, total, hechos=set(tramos) - set(pend))
    av.escribe()
    t0 = time.time()
    vivos, malos, hechos = [], [], 0
    try:
        while pend or vivos:
            while pend and len(vivos) < n and cabe_otro(vivos):
                de, a_ = pend.pop(0)
                if os.path.exists(pieza(de, a_)):
                    os.remove(pieza(de, a_))                             # a medias de un intento anterior
                log = open(os.path.join(sal, f"_tramo_{int(de)}.log"), "w", encoding="utf-8")
                p = subprocess.Popen([sys.executable, os.path.join(RAIZ, "fab.py"), v, "video", "--tramo", f"{de:g}-{a_:g}"],
                                     cwd=RAIZ, stdout=log, stderr=subprocess.STDOUT,
                                     env=dict(hilos_env(n), FAB_PROGRESO=av.ruta_tramo(de)))   # su avance, no el compartido
                vivos.append((p, de, a_, log, time.time()))
                av.arranca(de)
                print(f"{time.strftime('%H:%M:%S')} tramo {de:g}-{a_:g} s (pid {p.pid})", flush=True)
            time.sleep(3)
            for t in list(vivos):
                p, de, a_, log, ti = t
                if p.poll() is not None:
                    vivos.remove(t)
                    log.close()
                    hechos += 1
                    av.cierra(de, ok=not p.returncode)
                    if p.returncode:
                        malos.append(f"{de:g}-{a_:g}")
                    print(f"{time.strftime('%H:%M:%S')} {'FALLÓ' if p.returncode else 'listo'} {de:g}-{a_:g} s en "
                          f"{(time.time() - ti) / 60:.1f} min ({hechos}/{len(tramos)})", flush=True)
            av.escribe()
        if malos:
            raise SystemExit(f"FALLARON los tramos {malos}: mira salida/_tramo_*.log; vuelve a correr y reanuda")
        av.escribe("codificando")                                        # el panel: «uniendo… cerrando el mp4»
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
    except BaseException as e:                       # Ctrl+C, tramo caído o concat fallido: el panel deja de mostrarlo «en curso»
        av.escribe("error", error=f"{type(e).__name__}: {e}"[:300], fin=time.time())
        raise
    av.escribe("listo", fin=time.time())
    av.limpia()
    json.dump(dict(tramos=tramos, a_la_vez=n, min=round((time.time() - t0) / 60, 1)),
              open(os.path.join(sal, "_tramos.json"), "w"))
    for p in piezas:                                # las piezas ya están dentro del video completo
        try:
            os.remove(p)
        except PermissionError:                     # 9-dic-2026: otro proceso la tenía abierta y tumbó `final`/`verificar` de la fila
            print(f"  aviso: no se pudo borrar {os.path.basename(p)} (en uso); el video completo está bien, bórrala luego", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
