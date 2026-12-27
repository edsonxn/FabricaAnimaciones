# 5 ingredientes de la miniatura (los pidió Tlacuache, 26-dic): python miniatura.py -> tomas/_mini_*.json · python miniatura.py png (tras los cuadros) -> ../miniatura/*.png
import json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); D = 66.7; SAL = os.path.abspath(A + '/../miniatura')
def cam(t, x, y, z, dist, incl, giro, fov): return dict(t=t, u=x / 100 + .5, v=z / D + .5, y=y, dist=dist, incl=incl, giro=giro, fov=fov)
def suelto(n, capa, y, dist, incl, fov=26, x=0, luz=1.55):
    json.dump(dict(ancho=1920, alto=1080, fps=30, de=0, a=2, modulos=['/nucleo/atlas3d/albion/fls_mini.js'], calidad='aaa', fondo='#8a8a8a', luz=luz, sol=[-34, 46, 52], desenfoque=0, bloom=0,
      ambientacion=dict(ao=.35, aoRadio=.8, bruma=0, tinte=[1, 1, 1], sat=1.0, contraste=1.03, vineta=0, sol=1.25, relleno=.95, solTinte=0, tonemap=True),
      capas=[dict(tipo='fls_mini', mide=True, **capa)], camara=[cam(0, x, y, 0, dist, incl, 0, fov), cam(2, x, y, 0, dist, incl, 0, fov)]), open(f'{A}/tomas/_mini_{n}.json', 'w'), indent=1)
def monta():
    suelto('ladron', dict(persona=['ladronH', 'idle_01', .4, 30], alt=['idle_01', 1.6, -34]), 1.02, 5.0, 4)
    suelto('ladron_cara', dict(persona=['ladron', 'idle_01', .4, 30], alt=['login_idle_01', 1.0, 30]), 1.02, 5.0, 4)   # la misma ropa sin embozo: se le ve la cara
    suelto('novato', dict(persona=['novA', 'emote_applaud_01', 1.15, 18], alt=['emote_applaud_01', 1.15, -24]), 1.02, 5.0, 4)
    suelto('cofre', dict(cofre=['lootchest_regular_01', 32], alt=[-32]), 1.2, 9.4, 22)
    E = json.load(open(f'{A}/tomas/T1.json', encoding='utf8')); E['capas'][0]['mini'] = True; E['desenfoque'] = 2; E.pop('obturador', None)   # el salón: misma escena, luz y materiales de T1
    E['camara'] = [cam(0, 0, 2.3, -12, 11.6, 11, 0, 60), cam(.05, 0, 2.3, -12, 11.6, 11, 0, 60), cam(.06, .3, 2.0, -12, 9.4, 8, 12, 60), cam(28, .3, 2.0, -12, 9.4, 8, 12, 60)]
    json.dump(E, open(f'{A}/tomas/_mini_salon.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
def mapa():   # 5.ª imagen (§R86): el mapa real como tablero y la losa del escondite de T2b (2344), alzada
    json.dump(dict(ancho=1920, alto=1080, fps=30, de=0, a=2, modulos=['/nucleo/atlas3d/albion/fls_mini.js'], calidad='aaa', fondo='#8fb4cf', luz=1.1, sol=[-46, 40, 30], near=.1, far=6000, nearAuto=True, desenfoque=5, focoRango=.3, bloom=.3, bloomRadio=18, bloomUmbral=.75,
      ambientacion=dict(ao=.42, aoRadio=1.6, bruma=0, tinte=[1, 1, 1], sat=1.05, contraste=1.05, vineta=.18, sol=1.35, relleno=.62, solTinte=.05, tonemap=True),
      capas=[dict(tipo='fls_mapa', id='2344', S=2, alto=5, estrella=True), dict(tipo='ambiente', cielo=dict(arriba='#3f74a6', abajo='#dcc9a6', op=1), niebla=dict(color='#dcc9a6', densidad=[[0, .0016]]))],
      camara=[cam(0, 0, 21, 0, 114, 19, 38, 38), cam(.9, 0, 21, 0, 114, 19, 38, 38), cam(1, 0, 20, 0, 114, 21, 4, 38), cam(2, 0, 20, 0, 114, 21, 4, 38)]), open(f'{A}/tomas/_mini_mapa.json', 'w'), indent=1)
def png():
    from PIL import Image
    os.makedirs(SAL, exist_ok=True)
    for n in ('salon', 'ladron', 'ladron_cara', 'cofre', 'novato', 'mapa'):
        im = Image.open(f'{A}/cuadros/_mini_{n}/a3d__mini_{n}_00.00.jpg').convert('RGB'); assert im.size == (1920, 1080), im.size; im.save(f'{SAL}/{n}.png'); print(n, im.size)
if __name__ == '__main__': png() if 'png' in sys.argv else (monta(), mapa())
