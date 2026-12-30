"""Resumen por tipo del historial de la máquina, con UNIÓN de intervalos (padres e hijos no se suman dos veces) y
SIN las horas en que la PC estuvo suspendida (hueco > 150 s en uso_AAAA-MM-DD.jsonl = nadie midió = dormida).
uso: python informe_historial.py [dias=20]"""
import json, sys, time, collections, os, glob
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
D = os.path.join(R, 'nucleo', 'datos', 'maquina')
dias = 20.0
desde = time.time() - dias*86400
sys.stdout.reconfigure(encoding='utf-8')
def union(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
def cruza(A, B):
    out, i, j = [], 0, 0
    while i < len(A) and j < len(B):
        a, b = max(A[i][0], B[j][0]), min(A[i][1], B[j][1])
        if a < b: out.append([a, b])
        if A[i][1] < B[j][1]: i += 1
        else: j += 1
    return out
def largo(iv): return sum(b-a for a, b in iv)
def uso():
    U = []
    for f in sorted(glob.glob(os.path.join(D, 'uso_*.jsonl'))):
        for l in open(f, encoding='utf8'):
            try: U.append(json.loads(l))
            except Exception: pass
    return sorted(U, key=lambda r: r['t'])
def despierta(U=None):
    return union([(r['t']-75, r['t']+75) for r in (U or uso())])
def cargar():
    F = []
    for l in open(os.path.join(D, 'historial.jsonl'), encoding='utf8'):
        try: r = json.loads(l)
        except Exception: continue
        if r.get('ini', 0) >= desde: F.append(r)
    return F
if __name__ == '__main__':
    if len(sys.argv) > 1: dias = float(sys.argv[1]); desde = time.time() - dias*86400
    F = cargar(); W = despierta(); G = collections.defaultdict(list)
    print('dias', dias, 'registros', len(F), ' PC despierta %.1f h' % (largo(cruza(W, [[desde, time.time()]]))/3600))
    for r in F: G[(r['tipo'], '' if r['tipo'] != 'otro' else r['etiqueta'])].append(r)
    filas = []
    for k, L in G.items():
        crudo = union([(r['ini'], r['fin']) for r in L]); u = largo(cruza(crudo, W))
        s = sum(r['dur'] or 0 for r in L)
        c = sum((r['cpu'] or 0)*(r['dur'] or 0) for r in L)/max(s, 1); g = sum((r['gpu'] or 0)*(r['dur'] or 0) for r in L)/max(s, 1)
        filas.append((u, k, len(L), largo(crudo), c, g, max((r['ram'] or 0) for r in L)))
    for f in sorted(filas, reverse=True)[:50]:
        print('%6.2f h reales (%6.1f con suspensión) | n%5d | cpu %5.1f%% gpu %5.1f%% | ram max %6d MB | %s' % (f[0]/3600, f[3]/3600, f[2], f[4], f[5], f[6], ' '.join(f[1])))
