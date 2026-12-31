# -*- coding: utf-8 -*-
"""Tope contra navegadores pasmados (30-dic; un mide_choque sin CPU paró la fila 70 min). Basta `import tope` en el medidor.
Cada 5 s suma la CPU de los hijos: si en 180 s no gastan ni 1 s, cierra SU navegador (el medidor da error y sigue con lo que falte); si 60 s después sigue igual, se cierra a sí mismo con sus hijos.
Tope total: 45 min. Cuenta vueltas, no reloj: con la PC suspendida o el proceso congelado por el guardián no corre el tiempo."""
import http.server, os, sys, threading, time
import psutil
http.server.ThreadingHTTPServer.request_queue_size = 256      # con 5 (lo normal) Edge recibía «Failed to fetch» al pedir muchos modelos a la vez, y el choque de canon se quedaba esperando
QUIETO, TOTAL = float(os.environ.get("TOPE_QUIETO", 180)), float(os.environ.get("TOPE_TOTAL", 2700))
def _hijos():
    try: return psutil.Process().children(recursive=True)
    except psutil.Error: return []
def _cierra(L):
    for h in L:
        try: h.kill()
        except psutil.Error: pass
def _mira():
    cpu, quieto, total, suma, avisado = {}, 0., 0., 0., False
    while True:
        time.sleep(5); L = _hijos(); gasto, congelado = 0., False
        for h in L:
            try: c = sum(h.cpu_times()[:2]); gasto += c - cpu.get(h.pid, 0.); cpu[h.pid] = c; congelado |= h.status() == psutil.STATUS_STOPPED
            except psutil.Error: pass
        if congelado: continue
        total += 5; suma += gasto
        if not L or suma > 1: quieto, suma, avisado = 0., 0., False      # 1 s de CPU acumulado = sigue vivo (un navegador pasmado gasta migajas)
        else: quieto += 5
        if total >= TOTAL or quieto >= QUIETO + 60: print(f"TOPE: {'tiempo total' if total >= TOTAL else 'sigue pasmado'}, me cierro", file=sys.stderr, flush=True); _cierra(_hijos()); sys.stdout.flush(); os._exit(3)
        if quieto >= QUIETO and not avisado:
            avisado = True; print(f"TOPE: {quieto:.0f} s sin CPU, cierro el navegador", file=sys.stderr, flush=True)
            _cierra([h for h in L if h.is_running() and h.name().lower() in ("msedge.exe", "chrome.exe")])
threading.Thread(target=_mira, daemon=True).start()


def abre(p, url, veces=4):
    """Navegador sin tarjeta con la escena ya cargada; si la página da error, cierra y repite. Devuelve (navegador, página)."""
    for i in range(veces):
        n = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"])
        try:
            pg = n.new_page(viewport=dict(width=160, height=90)); pg.goto(url, timeout=120000); pg.wait_for_function("window.LISTO===true||!!window.ERROR", timeout=400000); er = pg.evaluate("window.ERROR||null")
        except Exception as x: er = str(x)
        if not er: return n, pg
        try: n.close()
        except Exception: pass
        print(f"carga {i + 1}/{veces} falló:", str(er)[:160].replace("\n", " "), flush=True)
    raise RuntimeError("la escena no cargó: " + str(er)[:200])
