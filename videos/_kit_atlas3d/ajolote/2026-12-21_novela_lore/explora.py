# Exploración de escenarios: cuadros sin personajes para elegir dónde poner la cámara
import json, sys
WX = "/videos/_kit_atlas3d/wx/"
def toma(n, gltf, m, piso, cams, sol=[-62, 30, -46], cielo=("#5b86b8", "#d8c4a0"), **k):
    e = 100 / (m[1] - m[0]); uv = lambda x, z: ((x - m[0]) / (m[1] - m[0]), (z - m[2]) / (m[3] - m[2]))
    cam = []
    for i, (x, z, y, d, inc, g, f) in enumerate(cams):
        u, v = uv(x, z); cam += [dict(t=i, u=u, v=v, yg=y, dist=d * e, incl=inc, giro=g, fov=f), dict(t=i + .9, u=u, v=v, yg=y, dist=d * e, incl=inc, giro=g, fov=f)]
    json.dump(dict(ancho=960, alto=540, fps=30, de=0, a=len(cams), curva=False, nearAuto=True, near=.02, fondo="#101018", sol=sol, luz=1.2,
        ambientacion=dict(sol=1.3, relleno=.9), sombra=dict(min=5), capas=[dict(tipo="mundo", gltf=WX + gltf, marco=m, **k), dict(tipo="ambiente", cielo=dict(arriba=cielo[0], abajo=cielo[1], nubes=True))], camara=cam), open(f"exp_{n}.json", "w"))
    print(n, " ".join(str(i + .3) for i in range(len(cams))))
toma("villa", "mundo/crestagrana.glb", [-2320, -2080, -9400, -9160], 64, [(-2205, -9265, 64, 90, 70, 0, 45), (-2205, -9255, 65, 18, 8, 0, 45), (-2205, -9255, 65, 18, 8, 90, 45), (-2205, -9255, 65, 18, 8, 180, 45), (-2205, -9255, 65, 18, 8, 270, 45), (-2200, -9262, 66, 60, 14, 200, 40), (-2260, -9340, 72, 40, 12, 200, 40)])
toma("trono", "mundo/ventormenta_trono.glb", [-315, -195, -520, -400], 19, [(-255, -471, 45, 90, 89, 0, 45), (-256, -470, 24, 22, 8, 0, 55), (-256, -470, 24, 22, 8, 90, 55), (-256, -470, 24, 22, 8, 180, 55), (-256, -470, 24, 22, 8, 270, 55), (-228, -443, 21, 12, 5, 180, 50), (-255, -420, 15, 22, 5, 0, 50)])
toma("entrada", "mundo/ventormenta_entrada.glb", [-250, 210, -230, 230], 0, [(60, 0, 0, 260, 60, 90, 45), (30, 0, 6, 60, 8, 90, 45), (100, 0, 6, 80, 12, 90, 45), (150, 0, 4, 40, 8, 90, 45), (20, 0, 10, 90, 30, 60, 45), (-40, 0, 8, 60, 10, 90, 45)])
