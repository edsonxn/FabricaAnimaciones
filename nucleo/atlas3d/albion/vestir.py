# KIT ATLAS 3D · ALBION «VESTIR» [Ajolote 26-dic-2026]: aplica a una toma YA HECHA los escenarios, el elenco, las cámaras y los nombres del mapa.
#   from nucleo.atlas3d.albion import vestir;  E = vestir.viste(E, 'T1')            # E = el dict de la toma, antes de guardarlo como JSON
#   python nucleo/atlas3d/albion/vestir.py entrada.json T1 salida.json               # lo mismo sobre un JSON
# Cada parte se apaga sola: viste(E, 'T1', elenco=False, cam=False, nombres=False, reposo=0, ajuste={'sat': 1.0})
import copy, json, math, sys
MOD = '/nucleo/atlas3d/albion/vestir.js'
GENTE = ('guardiaA guardiaB guardiaC ladron ladronH ladronN ladronM maestro ofA ofB ofC ofD ofE veA veB veC veD novA novB novC novD novE novF bandidoA bandidoB').split()
# papeles que NO cambian de traje en esa toma (T4b viste al novato con la armadura de guardiaA pieza por pieza: tiene que ser la misma)
FIJOS = {'T4b': ['guardiaA'], 'R': GENTE}
# (t0, t1, fundido, cambios): dist multiplica; incl/giro/y/x/z suman. Se acerca a las caras y se pone de 3/4 sin tocar tiempos ni recorrido
CAM = {
 'T1': [(9.3, 14.0, .5, dict(dist=.74, incl=-4, giro=-9)), (9.4, 9.7, .3, dict(z=-2.2)), (22.4, 99, 1.2, dict(dist=.86, incl=-9, giro=-20))],
 'T2a': [(5.6, 7.6, .8, dict(dist=.60, incl=-4, y=.55)), (8.2, 13.6, .8, dict(dist=.88, incl=-1))],
 'T3a': [(-1, 5.4, .8, dict(dist=.86, incl=-4)), (9.4, 12.4, .8, dict(dist=.95)), (14.9, 99, 1.3, dict(dist=.80, incl=-5, giro=-12))],
 'T3b': [(-1, 7.2, .9, dict(dist=.74, incl=-2)), (9.2, 14.6, .9, dict(dist=.98, incl=-2, x=-.5))],
 'T4a': [(1.5, 5.3, .9, dict(dist=.70, incl=-3, y=-.15)), (9.8, 99, 1.0, dict(dist=.90, incl=-3))],
 'T5b': [(1.0, 6.0, .8, dict(dist=.80, incl=-2))],
 'T6': [(-1, 7.6, 1.2, dict(dist=.74, incl=-5, giro=-26, y=.05)), (8.4, 99, 1.4, dict(dist=.78, incl=-4, giro=-12, y=.25))],
}
# nombres OFICIALES (datos del propio cliente: zonas_mundo.json). lado: d derecha · i izquierda · a arriba · b abajo del punto
MAPA = {
 'T2a': dict(centro=[103.0, 61.0], S=40, desde=.25, hasta=4.1, region=[['THE OUTLANDS', 88, 24, 0]], zonas=[['2344', 'b', 1], ['0347', 'i'], ['3340', 'd'], ['1358', 'd'], ['4318', 'i'], ['4300', 'd', 2], ['1012', 'i', 2], ['0008', 'd', 2]]),
 'T2b': dict(centro=[103.0, 61.0], S=2, desde=.2, hasta=7.9, region=[['THE OUTLANDS', 88, 24, .3, 4.4]], zonas=[['2344', 'b', 1, .2, 5.6], ['0347', 'd'], ['3340', 'i'], ['1358', 'd'], ['4356', 'i'], ['4300', 'd', 2, .4, 4.4], ['1012', 'i', 2, .4, 3.2], ['0008', 'd', 2, .4, 3.6]]),
}
def _s(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def camara(C, L):
    C = copy.deepcopy(C)
    for k in C:
        t = k['t']; m = 1
        for t0, t1, f, d in L:
            w = _s((t - t0 + f) / f) * _s((t1 + f - t) / f)
            if w <= 0: continue
            m *= 1 + (d.get('dist', 1) - 1) * w; k['incl'] += d.get('incl', 0) * w; k['giro'] += d.get('giro', 0) * w; k['y'] += d.get('y', 0) * w; k['u'] += d.get('x', 0) / 100 * w; k['v'] += d.get('z', 0) / 66.7 * w
        k['dist'] *= m
    return C
def viste(E, toma, elenco=True, cam=True, nombres=True, reposo=1, **o):
    E = copy.deepcopy(E); E['modulos'] = [m for m in E.get('modulos', []) if m != MOD] + [MOD]
    if elenco: E['elenco'] = {n: 'pj3/' + n for n in GENTE if n not in FIJOS.get(toma, [])} | (elenco if isinstance(elenco, dict) else {})
    if reposo: E['reposo'] = reposo                                  # brazos junto al cuerpo cuando cuelgan
    if cam and toma in CAM: E['camara'] = camara(E['camara'], CAM[toma])
    E['capas'] = E['capas'] + [dict(tipo='alb_viste', toma=toma, **o)]
    if nombres and toma in MAPA: E['capas'].append(dict(tipo='alb_nombres', **MAPA[toma]))
    return E
if __name__ == '__main__':
    a, t, b = sys.argv[1:4]; json.dump(viste(json.load(open(a, encoding='utf8')), t), open(b, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
