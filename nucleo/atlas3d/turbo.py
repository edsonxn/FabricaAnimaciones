# -*- coding: utf-8 -*-
"""TURBO del render del Atlas (30-dic-2026, Edson: «que aproveche todo el poder de cpu y gpu, ram etc. para agilizar la fábrica»).

Un render del Atlas es UN navegador con UN hilo: medido en 12 días, ~7 % del procesador y ~15 % de la tarjeta. Aquí la misma toma
se reparte entre varios navegadores a la vez, por pedazos de 1-3 s, y los cuadros se juntan EN ORDEN antes de comprimir: un solo
ffmpeg con los mismos ajustes, así que el mp4 es el de siempre. Sigue siendo UN trabajo de la fila (turno.py): no choca con nadie.

Lo llama render.py solo si `fab.py potencia` está en on (o FAB_TURBO=1); FAB_TURBO=0 o "sinTurbo": true en la toma = como antes.
- Cuántos navegadores: arranca uno, mide lo que ocupa de RAM y de memoria de video y abre los que quepan (tope FAB_TURBO_N, 4).
- Prueba de continuidad en CADA unión: el que acaba un pedazo dibuja además el primer cuadro del siguiente; si no es igual al del
  otro navegador, esa escena guarda memoria entre cuadros → se avisa y se rehace entera al modo de siempre.
- Orden de dibujo fijo (`__ordenFijo`): sin él, piso y pared encimados salían distintos en cada navegador (5 de 5 iguales con él).
- Navegador que muere o se pasma: su pedazo pasa a otro.
Medido el 30-dic (novela_vancleef/cien, 1080p, 24 muestras, 600 cuadros, 4 navegadores): 132 s contra 177 s; imagen igual (PSNR 45,6 dB,
peor cuadro 43,6) y anclas idénticas. En tomas de menos de 240 cuadros no paga y se hace al modo de siempre.
"""
import io
import json
import os
import queue
import shutil
import statistics
import subprocess
import sys
import tempfile
import threading
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
MAX = int(os.environ.get("FAB_TURBO_N", "4"))
CALIENTA = 3                                               # cuadros que se dibujan y se tiran antes de cada pedazo
MINIMO = 240                                               # menos cuadros que esto: no paga abrir más navegadores
RAM_LIBRE, VRAM_LIBRE = 3.0, 0.8                           # GB que siempre quedan libres
SEMILLA = """(() => { let s = 20261230; const r = () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  Math.random = r; window.__semilla = x => { s = x | 0; };
  // Dos superficies en el mismo plano (piso y pared encimados): gana la que se dibuja primero, y three las ordena por el número que
  // les tocó AL CARGAR, distinto en cada navegador. Aquí se ordenan por nombre, así que todos dibujan igual.
  const h = t => { let x = 2166136261; for (let i = 0; i < t.length; i++) x = Math.imul(x ^ t.charCodeAt(i), 16777619); return x >>> 0; };
  const M = new WeakMap(), O = new WeakMap();
  const km = m => { let k = M.get(m); if (k === undefined) M.set(m, k = h([m.type, m.name, m.color && m.color.getHex(), m.side, m.map && m.map.name, m.map && m.map.image && m.map.image.width].join('|'))); return k; };
  const ko = o => { let k = O.get(o); if (k === undefined) { const n = []; for (let q = o; q; q = q.parent) n.push(q.name); const p = o.geometry.attributes.position; O.set(o, k = h(n.join('/') + '|' + (p ? p.count : 0))); } return k; };
  const sitio = (a, b) => { const x = a.object.matrixWorld.elements, y = b.object.matrixWorld.elements; return x[12] - y[12] || x[13] - y[13] || x[14] - y[14] || (a.group ? a.group.start : 0) - (b.group ? b.group.start : 0) || a.id - b.id; };
  window.__ordenFijo = r => {
    r.setOpaqueSort((a, b) => a.groupOrder - b.groupOrder || a.renderOrder - b.renderOrder || km(a.material) - km(b.material) || a.z - b.z || ko(a.object) - ko(b.object) || sitio(a, b));
    r.setTransparentSort((a, b) => a.groupOrder - b.groupOrder || a.renderOrder - b.renderOrder || b.z - a.z || ko(a.object) - ko(b.object) || sitio(a, b)); };
})();"""


def activo(E):
    v = os.environ.get("FAB_TURBO")
    if v is not None:
        return v != "0" and not E.get("sinTurbo")
    try:
        with open(os.path.join(os.path.dirname(AQUI), "datos", "maquina", "potencia.json"), encoding="utf-8") as f:
            d = json.load(f)
        return bool(d.get("on") and d.get("turbo")) and not E.get("sinTurbo")
    except (OSError, ValueError):
        return False


# ------------------------------------------------------------------------------------------------ el obrero (un navegador)
def obrero(toma, carpeta, fps):
    import base64
    from playwright.sync_api import sync_playwright
    sys.path.insert(0, AQUI)
    import render as R
    import servidor as S
    E = json.load(open(toma, encoding="utf-8"))
    de = E.get("de", 0)
    s = S.servidor()
    with sync_playwright() as p:
        b, pg = R.abrir(p, R.url_de(toma, s.server_address[1]), E.get("ancho", 1920), E.get("alto", 1080), SEMILLA)
        print("@LISTO", flush=True)
        va = -1
        for l in sys.stdin:
            i0, i1, n = map(int, l.split())
            if va == -1 and i0 > CALIENTA:                 # todos nacen en el cuadro 0: hay cosas que se calculan UNA vez, en el primer cuadro que
                pg.evaluate("t => { window.__semilla(1); window.cuadro(t); window.anclas(); }", de)     # se dibuja (hacia dónde voltea cada quien, 30-dic)
                print("@W", flush=True)
            if va != i0:                                   # calentamiento: hay detalles que van un cuadro atrás (near, sombras)
                for i in range(max(0, i0 - CALIENTA), i0):
                    pg.evaluate("([t, i]) => { window.__semilla(i * 7919 + 1); window.cuadro(t); window.anclas(); }", [de + i / fps, i])
                    print("@W", flush=True)
            ruta, tam, anc = os.path.join(carpeta, f"{i0:06d}"), [], []
            with open(ruta + ".mjpg", "wb") as f:
                for i in range(i0, min(i1 + 1, n)):        # uno de más: el testigo de la unión
                    d, a = pg.evaluate("([t, i]) => { window.__semilla(i * 7919 + 1); return [window.cuadro(t), window.anclas()]; }",
                                       [de + i / fps, i])
                    d = base64.b64decode(d.split(",", 1)[1])
                    f.write(d); tam.append(len(d)); anc.append(a)
                    print("@C", flush=True)
            json.dump([tam, anc], open(ruta + ".json", "w"))
            print("@HECHO", i0, flush=True)
            va = i1 + 1
        b.close()
    s.shutdown()


# ------------------------------------------------------------------------------------------------ el jefe
def _vram_gb():
    """(usada, total) de la tarjeta en GB."""
    try:
        r = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,memory.total", "--format=csv,noheader,nounits"],
                           capture_output=True, text=True, timeout=10, creationflags=0x08000000).stdout.split(",")
        return float(r[0]) / 1024, float(r[1]) / 1024
    except (OSError, ValueError, IndexError, subprocess.SubprocessError):
        return None


def _ram_de(pid):
    import psutil
    g = 0
    try:
        r = psutil.Process(pid)
        for q in [r] + r.children(recursive=True):
            try:
                g += q.memory_info().private
            except psutil.Error:
                pass
    except psutil.Error:
        pass
    return g / 2 ** 30


def _iguales(a, b):
    """¿El mismo cuadro? Tolera el ruido de redondeo; cualquier cosa que se mueva de lugar no pasa."""
    if a == b:
        return True
    import numpy as np
    from PIL import Image
    x, y = (np.asarray(Image.open(io.BytesIO(v)).convert("RGB"), dtype=np.int16) for v in (a, b))
    d = np.abs(x - y).mean(axis=2)
    h, w = d.shape[0] // 24 * 24, d.shape[1] // 24 * 24
    return float(d[:h, :w].reshape(h // 24, 24, w // 24, 24).mean(axis=(1, 3)).max()) < 5


class _Nav:
    def __init__(self, k, toma, carpeta, fps, avisos):
        self.k, self.tarea, self.quieto, self.listo, self.vivo, self.t_ini = k, None, 0.0, False, True, None
        self.pr = subprocess.Popen([sys.executable, os.path.join(AQUI, "turbo.py"), "--obrero", toma, carpeta, str(fps)],
                                   stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                   encoding="utf-8", errors="replace")
        threading.Thread(target=self._oye, args=(avisos,), daemon=True).start()

    def _oye(self, avisos):
        for l in self.pr.stdout:
            avisos.put((self, l.strip()))
        avisos.put((self, "@FIN"))

    def manda(self, t, n):
        self.tarea, self.quieto, self.t_ini = t, 0.0, time.time()
        try:
            self.pr.stdin.write(f"{t[0]} {t[1]} {n}\n"); self.pr.stdin.flush()
        except OSError:
            pass                                           # ya murió: llega su @FIN

    def mata(self):
        import psutil
        try:
            r = psutil.Process(self.pr.pid)
            for q in reversed([r] + r.children(recursive=True)):
                q.kill()
        except psutil.Error:
            pass


def renderizar(toma, destino, fps, av=None):
    """Dibuja la toma en paralelo → `destino`. Devuelve las anclas, o None si hay que hacerlo al modo de siempre."""
    import psutil
    E = json.load(open(toma, encoding="utf-8"))
    de, n = E.get("de", 0), int(round((E["a"] - E.get("de", 0)) * fps))
    if n < MINIMO or MAX < 2:
        return None
    t0, tam = time.time(), max(30, min(90, n // (MAX * 4)))
    pend = [(i, min(i + tam, n)) for i in range(0, n, tam)]
    orden = [t[0] for t in pend]
    carpeta = tempfile.mkdtemp(prefix="_turbo_", dir=os.path.dirname(os.path.abspath(destino)))
    avisos, navs, hechos, anclas, sig, testigo = queue.Queue(), [], {}, [], 0, None
    v0, dibujados, medido, tiempos, fallas = _vram_gb(), 0, False, [], 0
    ff = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           destino], stdin=subprocess.PIPE)
    bien = False
    try:
        navs.append(_Nav(0, toma, carpeta, fps, avisos))
        t_v = time.time()
        while sig < len(orden):
            try:
                nav, l = avisos.get(timeout=1)
            except queue.Empty:
                nav, l = None, ""
            dt, t_v = min(2.0, time.time() - t_v), time.time()      # la PC suspendida o el guardián congelándolo no cuentan
            if l == "@LISTO":
                nav.listo = True
            elif l == "@C":
                nav.quieto, dibujados = 0.0, dibujados + 1
                if av:
                    av.va(min(n, dibujados), f"{sum(x.vivo for x in navs)} navegadores")
            elif l == "@W":
                nav.quieto = 0.0
            elif l.startswith("@HECHO"):
                hechos[int(l.split()[1])] = nav.tarea
                tiempos.append((time.time() - nav.t_ini) / (nav.tarea[1] - nav.tarea[0])); nav.tarea = None
            elif l == "@FIN" and nav.vivo:
                nav.vivo = False
                if sig < len(orden):
                    fallas += 1
                    print(f"  turbo: el navegador {nav.k + 1} se cayó (código {nav.pr.poll()}); su pedazo pasa a otro", flush=True)
                    if nav.tarea:
                        pend.insert(0, nav.tarea); nav.tarea = None
                    if not any(x.vivo for x in navs):
                        return None
            elif l:
                print(l if len(navs) == 1 or nav.k == 0 else f"[{nav.k + 1}] {l}", flush=True)
            for x in navs:                                 # pasmado: 3 min sin entregar un cuadro
                x.quieto += dt if x.vivo and (x.tarea or not x.listo) else 0
                if x.vivo and x.quieto > (180 if x.listo else 420):
                    print(f"  turbo: el navegador {x.k + 1} se pasmó; lo cierro", flush=True)
                    x.mata(); x.quieto = 0
            # con el primero ya dibujando (2 s), se mide lo que ocupa y se abren los que quepan
            if not medido and dibujados >= 12:
                medido = True
                ram, v1 = max(.8, _ram_de(navs[0].pr.pid)), _vram_gb()
                vr = max(.35, v1[0] - v0[0]) if v0 and v1 else 1.5
                libre, vlibre = psutil.virtual_memory().available / 2 ** 30, (v1[1] - v1[0]) if v1 else 3
                caben = int(max(0, min((libre - RAM_LIBRE) / ram, (vlibre - VRAM_LIBRE) / (vr * 1.15), MAX - 1, len(pend))))
                print(f"  turbo: 1 navegador = {ram:.1f} GB de RAM y {vr:.1f} de video; libres {libre:.1f} y {vlibre:.1f} → {caben + 1} a la vez",
                      flush=True)
                navs += [_Nav(k, toma, carpeta, fps, avisos) for k in range(1, caben + 1)]
            for x in navs:
                if x.vivo and x.listo and not x.tarea and pend:
                    if x.k and psutil.virtual_memory().available / 2 ** 30 < 1.2 and sum(y.vivo for y in navs) > 1:
                        print(f"  turbo: queda poca RAM; cierro el navegador {x.k + 1}", flush=True)
                        x.vivo = False; x.mata(); continue
                    x.manda(pend.pop(0), n)
            while sig < len(orden) and orden[sig] in hechos:                     # en orden, a ffmpeg
                i0, i1 = hechos[orden[sig]]
                ruta = os.path.join(carpeta, f"{i0:06d}")
                tams, anc = json.load(open(ruta + ".json"))
                with open(ruta + ".mjpg", "rb") as f:
                    cs = [f.read(k) for k in tams]
                if testigo is not None and not _iguales(testigo, cs[0]):
                    open(destino[:-4] + "_turbo_a.jpg", "wb").write(testigo); open(destino[:-4] + "_turbo_b.jpg", "wb").write(cs[0])
                    print(f"  turbo: la unión en el cuadro {i0} no coincide: esta escena guarda memoria entre cuadros; "
                          "la rehago entera al modo de siempre", flush=True)
                    return None
                for c in cs[:i1 - i0]:
                    ff.stdin.write(c)
                anclas += anc[:i1 - i0]
                testigo = cs[i1 - i0] if len(cs) > i1 - i0 else None
                for e in (".mjpg", ".json"):
                    os.remove(ruta + e)
                sig += 1
        ff.stdin.close()
        bien = ff.wait() == 0 and len(anclas) == n
        if bien:
            print(f"{destino}: {n} cuadros en {time.time() - t0:.0f} s · turbo con {sum(x.listo for x in navs)} navegadores"
                  f" ({statistics.median(tiempos):.2f} s por cuadro cada uno)" + (f" · {fallas} caídas" if fallas else ""), flush=True)
        return anclas if bien else None
    finally:
        if not bien:
            ff.kill()
        for x in navs:
            x.vivo = False
            try:
                x.pr.stdin.close()                         # se despide solo; si no, se cierra
                x.pr.wait(8 if bien else .1)
            except (OSError, subprocess.TimeoutExpired):
                x.mata()
        for _ in range(8):                                 # el navegador recién cerrado tarda en soltar su archivo
            shutil.rmtree(carpeta, ignore_errors=True)
            if not os.path.exists(carpeta):
                break
            time.sleep(.5)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--obrero"]:
        obrero(sys.argv[2], sys.argv[3], int(sys.argv[4]))
    else:
        print(__doc__)
