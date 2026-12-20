"""«Buenos días»: datos mínimos para que Claude proponga el plan del día sin explorar el proyecto.

  python fab.py buenosdias [--actualizar]                      tablero del día (canales, tramos pendientes, feedback, uso, comentarios de Facebook, disco)
  python fab.py buenosdias --uso <cuenta> <semanal%> <5h%> <resetsAt ISO>   anota el uso de tokens de una cuenta (get_usage)
  python fab.py buenosdias --feedback <video> <aprobado|ajustes|rehacer> "<nota>"   anota el veredicto del usuario

Protocolo completo: docs/buenos_dias.md. Archivos: canales/uso_tokens.csv y docs/feedback_videos.md.
"""
import csv
import datetime as dt
import json
import os
import shutil
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USO = os.path.join(RAIZ, "canales", "uso_tokens.csv")
FEED = os.path.join(RAIZ, "docs", "feedback_videos.md")
CABECERA_FEED = "# Feedback del usuario sobre videos (lo escribe Claude tras la encuesta)\n\n| fecha | video | veredicto | nota |\n|---|---|---|---|\n"


def correr(*args):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, *args], cwd=RAIZ, env=env, capture_output=True, text=True, encoding="utf-8")
    return (r.stdout or "") + (r.stderr if r.returncode else "")


def anotar_uso(cuenta, semanal, cinco, resets):
    fin = dt.datetime.fromisoformat(resets.replace("Z", "+00:00"))
    if fin.tzinfo is None:  # fecha sola (p. ej. 2026-10-20): se toma como UTC
        fin = fin.replace(tzinfo=dt.timezone.utc)
    ahora = dt.datetime.now(dt.timezone.utc)
    transcurrida = max(0.0, min(100.0, (1 - (fin - ahora).total_seconds() / (7 * 86400)) * 100))
    nuevo = not os.path.exists(USO)
    with open(USO, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nuevo:
            w.writerow(["fecha", "cuenta", "semanal_pct", "semana_transcurrida_pct", "cinco_h_pct", "reinicio_semanal"])
        w.writerow([dt.date.today().isoformat(), cuenta, semanal, round(transcurrida), cinco, fin.date().isoformat()])
    try:                                                 # la tarjeta «Tokens» de la Máquina se recalibra con esta lectura
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import limites_claude
        limites_claude.guardar({"pct": float(cinco), "reinicio": None}, {"pct": float(semanal), "reinicio": fin.timestamp()}, "buenosdias")
    except Exception as e:                               # noqa: BLE001
        print("(no se anotó en la Máquina:", e, ")")
    ritmo = float(semanal) / max(transcurrida, 1)
    print(f"{cuenta}: {semanal}% usado con {transcurrida:.0f}% de la semana → ritmo ×{ritmo:.1f} del sostenible")


def anotar_feedback(video, veredicto, nota):
    if not os.path.exists(FEED):
        with open(FEED, "w", encoding="utf-8") as f:
            f.write(CABECERA_FEED)
    with open(FEED, "a", encoding="utf-8") as f:
        f.write(f"| {dt.date.today().isoformat()} | {video} | {veredicto} | {nota.replace('|', '/')} |\n")
    print("Anotado en docs/feedback_videos.md")


def _suspendido(alias):
    """El canal lleva `"suspendido"` en canales/<alias>.json (el usuario lo pausó): no entra en el tablero."""
    try:
        return bool(json.load(open(os.path.join(RAIZ, "canales", alias + ".json"), encoding="utf-8")).get("suspendido"))
    except (OSError, ValueError):
        return False


def tablero(extra):
    print(f"=== BUENOS DÍAS · {dt.date.today():%A %d-%m-%Y} ===\n")
    print(correr(os.path.join(RAIZ, "nucleo", "estadisticas.py"), "calendario", *extra).strip())
    print("\n--- Videos con tramos pendientes ---")
    for linea in correr(os.path.join(RAIZ, "nucleo", "estado.py"), "continuar").splitlines()[1:]:
        if not linea.strip().startswith("_plantilla"):
            print(linea.split("  (alias")[0])
    print("\n--- Informe de ideas (edad) ---")
    carpeta = os.path.join(RAIZ, "canales", "metricas", "ideas")
    if os.path.isdir(carpeta):
        for n in sorted(os.listdir(carpeta)):
            if n.endswith(".md") and not _suspendido(n[:-3]):
                dias = (dt.datetime.now() - dt.datetime.fromtimestamp(os.path.getmtime(os.path.join(carpeta, n)))).days
                print(f"  {n[:-3]:<18} hace {dias} d" + ("  ← refrescar (--actualizar)" if dias > 7 else ""))
    if os.path.exists(FEED):
        print("\n--- Últimos veredictos del usuario ---")
        print("".join(open(FEED, encoding="utf-8").readlines()[4:][-6:]).rstrip() or "  (ninguno)")
    if os.path.exists(USO):
        print("\n--- Uso de tokens (últimas filas) ---")
        print("".join(open(USO, encoding="utf-8").readlines()[-6:]).rstrip())
    comentarios_facebook()
    disco()


# 4-dic-2026 (el usuario): comentarios nuevos de las páginas de Facebook por la Graph API (E:\PaginaFace\pagina.py).
# Noticias de Juchipila NO va aquí: es anónima y tiene su propio tablero (`buenosdias juchipila`).
PAGINAS_FB = ("historias_mx", "novelas_ia")


def comentarios_facebook():
    print("\n--- Comentarios sin contestar en las páginas de Facebook (publicaciones de 30 días) ---")
    raiz = r"E:\PaginaFace"
    if not os.path.isdir(raiz):
        print("  E: no está conectado: comentarios omitidos")
        return
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    procs = {p: subprocess.Popen([sys.executable, "pagina.py", "--pagina", p, "comentarios", "--dias", "30", "--resumen", "4"],
                                 cwd=raiz, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
             for p in PAGINAS_FB}
    for p, pr in procs.items():
        try:
            salida, _ = pr.communicate(timeout=120)
        except subprocess.TimeoutExpired:
            pr.kill()
            print(f"  {p}: Facebook no respondió en 2 min")
            continue
        print(salida.rstrip() if pr.returncode == 0 else f"  {p}: " + (salida.strip().splitlines() or ["sin salida"])[-1][:200])
    print("  Contestar: Claude propone las respuestas (dato con fuente, firma la página, nunca discutir) y salen con"
          " «pagina.py --pagina <p> responder <id> --archivo … --si» SOLO tras el OK del usuario; «visto <id>» = no se contesta.")


def disco():
    """25-nov-2026 (el usuario): cada «buenos días» borra solo los pesados de los videos públicos hace ≥ 2 días
    (renders y mezclas; conserva MASTER, voz, guion e imágenes) para que E: no se vuelva a llenar."""
    print("\n--- Disco ---")
    if os.path.isdir("E:\\"):
        salida = correr(os.path.join(RAIZ, "nucleo", "limpiar_publicados.py"), "--borrar", "--conservar-master", "--dias", "2")
        total = [l for l in salida.splitlines() if l.startswith("TOTAL") or "Traceback" in l or "Error" in l]
        print("  Limpieza de publicados: " + (total[-1] if total else salida.strip()[-300:]))
    else:
        print("  E: no está conectado: limpieza de publicados omitida")
    for u in "CDE":
        try:
            libre = shutil.disk_usage(u + ":\\").free / 2**30
        except OSError:
            continue
        print(f"  {u}: {libre:6.1f} GB libres" + ("  ← poco espacio" if libre < 20 else ""))


def carrusel():
    """9-dic-2026 (el usuario): el carrusel de la tele es parte de los buenos días. Se abre solo si la tele está prendida y
    no está reproduciendo nada (no se le tapa lo que ve); si no, queda la línea con el comando."""
    print("\n--- Carrusel de la tele ---")
    try:
        sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
        import tele
        t = tele.tele(obligatoria=False)
        if not t or t[1].get("pantalla") is False:
            print("  La tele está apagada: «activa el carrusel» cuando la prendas (python fab.py carrusel tele)")
            return
        diag = t[1].get("diag") or {}
        if diag.get("sesiones") or diag.get("audio") or t[1].get("mostrando"):
            print("  La tele está ocupada (algo se reproduce): no lo abro encima → python fab.py carrusel tele")
            return
        tele._post_json("/abrir", {"paquete": "com.puente.carrusel"})
        print("  Abierto en la tele (Atrás para salir; ▲ ajustes; los avisos se guardan ahí mientras se vea)")
    except (Exception, SystemExit) as e:
        print(f"  No se pudo abrir ({str(e)[:120]}) → python fab.py carrusel tele")


PRINCIPALES = ["cronicas_warcraft", "radio_yermo", "cronicas_tamriel", "runa_caida", "cronicas_cod", "cronicas_gaming", "kuriox"]


def analisis_semanal():
    """16-dic-2026 (el usuario, RGC §R77): cada canal principal lleva un análisis de retención + mejoras al menos cada 7 días.
    Avisa qué canal está vencido mirando el último canales/analisis/<alias>/AAAA-MM-DD.md."""
    print("\n--- Análisis semanal (RGC §R77) ---")
    hoy = dt.date.today()
    for alias in PRINCIPALES:
        d = os.path.join(RAIZ, "canales", "analisis", alias)
        fechas = sorted(f[:10] for f in (os.listdir(d) if os.path.isdir(d) else []) if f[:4].isdigit() and f.endswith(".md"))
        if not fechas:
            print(f"  {alias:18} NUNCA  ← toca análisis")
            continue
        dias = (hoy - dt.date.fromisoformat(fechas[-1])).days
        print(f"  {alias:18} hace {dias} d ({fechas[-1]})" + ("  ← toca análisis" if dias >= 7 else ""))


def radar():
    """19-dic-2026 (el usuario): radar de noticias por canal para aprovechar los picos de audiencia (docs/radar_noticias.md).
    Aquí solo la recolección sin tokens; el agente (Opus) y el reporte por Rayo los lanza el hilo de «buenos días»."""
    print("\n--- Radar de noticias (docs/radar_noticias.md) ---")
    d = os.path.join(RAIZ, "canales", "metricas", "radar", dt.date.today().isoformat())
    if os.path.exists(os.path.join(d, "radar.json")):
        print("  Ya recolectado hoy:", d)
    else:
        try:
            r = subprocess.run([sys.executable, os.path.join(RAIZ, "nucleo", "radar_noticias.py"), "recolectar"], cwd=RAIZ,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600,
                               env={**os.environ, "PYTHONIOENCODING": "utf-8"})
            print("\n".join("  " + x for x in r.stdout.strip().splitlines()[-12:]))
        except Exception as e:
            print("  ⚠ radar no corrió:", e)
            return
    hecho = os.path.exists(os.path.join(d, "veredicto.json"))
    print("  " + ("Veredicto listo → python nucleo/radar_noticias.py reporte --rayo" if hecho else
                  "PASO 2: lanza UN agente Opus en segundo plano con el prompt de docs/radar_noticias.md (escribe veredicto.json);"
                  " al terminar: python nucleo/radar_noticias.py reporte --rayo  (el reporte con gráficas le llega por Rayo)"))


def main():
    a = sys.argv[1:]
    if a[:1] == ["juchipila"]:  # 19-nov-2026: «buenos días Juchipila» = tablero de la página Noticias de Juchipila
        raiz = r"E:\PaginaFace"
        if not os.path.isdir(raiz):
            sys.exit("E: no está conectado: no hay PaginaFace (E:\\PaginaFace).")
        sys.exit(subprocess.run([sys.executable, "buenosdias_jch.py", *a[1:]], cwd=raiz).returncode)
    if a[:1] == ["--uso"] and len(a) == 5:
        anotar_uso(*a[1:])
    elif a[:1] == ["--feedback"] and len(a) >= 4:
        anotar_feedback(a[1], a[2], " ".join(a[3:]))
    else:
        tablero([x for x in a if x == "--actualizar"])
        analisis_semanal()
        if "--sin-radar" not in a:
            radar()
        if "--sin-carrusel" not in a:
            carrusel()


if __name__ == "__main__":
    main()
