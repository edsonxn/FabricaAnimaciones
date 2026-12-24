# Dibuja los MG de las ventanas dadas cuadro a cuadro (sin clips): caza excepciones antes del render. python _barrido.py a-b [c-d…]
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', '..', 'nucleo')]
import secuencia_fx as F
capa = F.cargar(); malos = 0
for v in sys.argv[1:]:
    A, B = map(float, v.split('-'))
    for d in capa.fx:
        if d.get('tipo') != 'mg' or d['a'] < A or d['de'] > B: continue
        for q in range(int((d['a'] - d['de']) * 30) + 1):
            try: d['fn'](q / 30, d['a'] - d['de'], d['_marcas'])
            except Exception as e: print('✗', d.get('nombre'), round(d['de'] + q / 30, 2), repr(e)); malos += 1; break
        else: print('ok', d.get('nombre'), round(d['de'], 1), round(d['a'], 1))
print('malos', malos)
