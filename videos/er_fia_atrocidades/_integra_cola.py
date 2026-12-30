# -*- coding: utf-8 -*-
"""Integra las tomas del kit nuevo en cuanto le toque turno (detras de T8 y T3 repetidas). SIEMPRE dentro de turno.py.  (--revisa = solo dice que entraria)
Candados: una toma solo entra si existe y mide lo mismo que la vieja (ancho, alto, fps y cuadros contados); cortada o ausente = se queda la vieja.
_T8_OK = marca que pone Tlacuache cuando el Ajolote avisa que la T8 esta bien y ya la miro; sin ella el turno suelta la maquina sin integrar (--sin-t8 = integrar con la vieja).
T8: ademas, escrita despues de las 22:31 del 29-dic (la de las 21:27 trae parches blancos). T3: si la repetida falta o esta cortada, vuelve la de final_v2/_anterior/ (valida)."""
import datetime as dt, os, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(A, "atlas", "final_v2"); T = "T1_recibo T2_pasillo T3_velas T5b_hilo T6_padre T7_daga T8_porton".split()
def ficha(r):
    if not os.path.isfile(r): return None
    s = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "csv=p=0", r], capture_output=True, text=True)
    return s.stdout.strip() if s.returncode == 0 and s.stdout.strip() else None
def vieja(n):
    v = os.path.join(A, "atlas", "final_v1", n + ".mp4"); return ficha(v if os.path.exists(v) else os.path.join(A, "atlas", "final", n + ".mp4"))
def sirve(r, n): f = ficha(r); return f is not None and f == vieja(n)
def nueva(n):
    r = os.path.join(F, n + ".mp4"); return os.path.isfile(r) and dt.datetime.fromtimestamp(os.path.getmtime(r)) > dt.datetime(2026, 12, 29, 22, 31)
def main(revisa):
    entran = []
    for n in T:
        r = os.path.join(F, n + ".mp4"); ok = sirve(r, n) and (n != "T8_porton" or nueva(n)); nota = ""
        ant = os.path.join(F, "_anterior", n + ".mp4")
        if not ok and n == "T3_velas" and sirve(ant, n):
            ok, nota = True, " (la anterior, de _anterior/)"
            if not revisa: shutil.copy2(ant, r)
        print(n, "ENTRA" + nota if ok else "NO entra: falta, esta cortada o es la mala; se queda la VIEJA", flush=True)
        if ok: entran.append(n)
    if not entran: raise SystemExit("ninguna toma sirve")
    listo = "T8_porton" in entran and os.path.exists(os.path.join(A, "_T8_OK"))
    if not listo and "--sin-t8" not in sys.argv:
        print("SE ESPERA: falta la T8 aprobada (_T8_OK). No se integro nada; volver a formar el turno al llegar el aviso, o --sin-t8", flush=True); return
    if revisa: return
    for extra in (["--seco"], []):
        c = subprocess.run([sys.executable, os.path.join(A, "_integra_v2.py"), *entran, *extra]).returncode
        if c: raise SystemExit(f"FALLO _integra_v2 {extra}: {c}")
if __name__ == "__main__": main("--revisa" in sys.argv)
