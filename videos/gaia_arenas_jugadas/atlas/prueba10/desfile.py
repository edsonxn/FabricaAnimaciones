# Hoja de identidad: qué modelo sirve para cada clase, y cómo se ven las dos arenas exportadas
import json
import os

A = os.path.dirname(os.path.abspath(__file__))
W = "/videos/_kit_atlas3d/wx/"
M = ["npc_ok/bolvar", "npc_ok/solomon", "npc_ok/morganth", "npc_ok/gath", "npc_ok/grunt", "npc_ok/enano_sobrestante_yunque_colerico",
     "npc_ok/trol_ejecutor_furiarena", "npc_ok/trol_explorador_fustamusgo", "creature/druidcat/druidcatskinblack",
     "npc/ren1/scourgemale_hd", "npc/ren2/scourgemale_hd", "npc/ren3/scourgemale_hd", "npc/renf/scourgefemale_hd"]
capas = [dict(tipo="modelo", gltf=W + m + ".glb", u=.5 + (i - 6) * .022, v=.5, alto=1.4 if "cat" in m else 2.0, giro=-90,
              anim="Ready1H" if "npc_ok" in m else 0) for i, m in enumerate(M)]
cam = dict(u=.5, v=.5, y=1.0, dist=82, incl=4, giro=0, fov=20)
json.dump(dict(ancho=1920, alto=600, de=0, a=2, fondo="#59606a", capas=capas, sombra=False, curva=False,
               camara=[dict(cam, t=0), dict(cam, t=2)]), open(A + "/desfile.json", "w"))
for n, g, mc, y in [("lord", "lordaeron_ruinas", [1502, 1802, 1142, 1442], 36), ("mald", "maldraxxus_coliseo", [2179, 2329, 2757, 2907], 3262)]:
    c = [dict(t=i, u=.5, v=.5, yg=y + 4, dist=26 if n == "lord" else 45, incl=[14, 14, 14, 14, 70][i], giro=[0, 90, 180, 270, 0][i], fov=50) for i in range(5)]
    json.dump(dict(ancho=960, alto=540, de=0, a=5, fondo="#222a33", nearAuto=True, curva=False, sol=[-70, 60, -45],
                   capas=[dict(tipo="mundo", gltf=W + "mundo/" + g + ".glb", marco=mc)], camara=c), open(f"{A}/ver_{n}.json", "w"))
