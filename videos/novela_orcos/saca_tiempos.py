"""Segundo exacto de cada frase → tiempos_voz.json {escena: [[inicio, dura, texto]]}. Cada escena en su propio proceso. python saca_tiempos.py"""
import json, os, subprocess, sys
G = {1: dict(g1="Soy un guerrero de la Horda.", g2="Y mi nombre será leyenda.", g3="Dos.", g5="Soy un guerrero de la Horda.", g4="Tres."), 3: dict(t1="¿Es la fila del jabalí?", c1="Sí. Va después del trol.", o1="¡Siguiente!", v1="Antes hacíamos fila dos días.", t2="¿Y valía la pena?", v2="No.", v3="Eran buenos tiempos.")}
if len(sys.argv) > 1:
    n = int(sys.argv[1]); sys.argv = ["x", "-"]; T = __import__(f"toma{n}") if n in G else None
    if n in G: L = [[T.VOZ[k], (T.VDUR if n == 1 else T.DV)[k], t] for k, t in G[n].items()]
    else:      # lo que de verdad suena: se escucha a la mesa de sonido
        import re, soundfile as sf; __import__(f"toma{n}"); import son; J = {k: v["texto"] for f in ("dur", "dur_resto") for k, v in json.load(open(f"audio/lineas/{f}.json", encoding="utf-8")).items()}; L = []
        def voz(p, db=0, clave=None, t=None, eco=0): k = clave or son.S.K[p]; L.append([float(son.S.V[p] if t is None else t), sf.info(f"audio/lineas/{k}.wav").duration, re.sub(r"\[[^\]]*\]\s*", "", J[k])])
        son.voz = voz; son.cierra = lambda *a, **k: None; __import__(f"suena{n}"); L.sort()
    print("@@" + json.dumps(L, ensure_ascii=False))
else:
    W = {}
    for n in range(1, 13):
        r = subprocess.run([sys.executable, __file__, str(n)], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8")); z = [l for l in r.stdout.splitlines() if l.startswith("@@")]
        if not z: print(n, "FALLA", r.stderr[-300:]); continue
        W[n] = json.loads(z[0][2:]); print(n, W[n])
    json.dump(W, open("tiempos_voz.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
