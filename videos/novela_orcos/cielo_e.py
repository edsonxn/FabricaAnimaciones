"""python cielo_e.py <N> a b c [--cada .8]: mide el cielo de las tomas de la escena N → render/_cielo_N.log y previews/cielo_Nx.jpg (para la fila: turno.py usa cmd, ahí no hay `for`)"""
import subprocess, sys, os
O = os.path.dirname(os.path.abspath(__file__)); N, X = sys.argv[1], sys.argv[2:]; mal = 0
with open(f"{O}/render/_cielo_{N}.txt", "w", encoding="utf8") as f:
    for x in X:
        r = subprocess.run([sys.executable, "-X", "utf8", O + "/../../nucleo/atlas3d/hueco_cielo.py", f"{O}/toma/e{N}{x}_p.json", "--cada", "0.8", "--hoja", f"{O}/previews/cielo_{N}{x}.jpg"], capture_output=True, text=True, encoding="utf8", errors="replace"); f.write(f"== {x}\n{r.stdout}{r.stderr}\n"); print(x, (r.stdout.strip().splitlines() or ["sin salida"])[-1])
