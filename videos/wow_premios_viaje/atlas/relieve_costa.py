# -*- coding: utf-8 -*-
"""Relieve de P5A: el de Tuercespina con la costa OESTE trazada a mano (el mar rayado del mapa salía como tierra).
→ mapas/tuercespina_costa.png y .npy   (P5B y P5C siguen con el suyo: aquí no se toca)"""
import os
A = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(A, "relieve_tuercespina.py"), encoding="utf-8").read()
extra = '''
cv2.rectangle(m, tuple(px([(.0, .0)])[0].tolist()), tuple(px([(.30, .741)])[0].tolist()), 0, -1)
cv2.rectangle(m, (0, 0), tuple(px([(.2395, .999)])[0].tolist()), 0, -1)
norte = [(.225, .05), (.225, .50), (.229, .53), (.223, .545), (.222, .558), (.235, .563), (.25, .558), (.268, .557), (.28, .562), (.287, .572), (.289, .585), (.291, .60), (.289, .62), (.290, .64), (.289, .655), (.286, .668),
         (.280, .668), (.275, .676), (.273, .688), (.265, .690), (.2565, .698), (.260, .708), (.2585, .716), (.262, .727), (.275, .729), (.2905, .741), (.302, .745), (.302, .05)]
yojamba = [(.240, .60), (.245, .585), (.255, .578), (.267, .579), (.274, .59), (.278, .605), (.281, .625), (.2865, .634), (.284, .645), (.283, .66), (.275, .670), (.265, .676), (.254, .668), (.249, .660), (.240, .655), (.2365, .64), (.237, .62)]
for q in (norte, yojamba, islote): cv2.fillPoly(m, [px(q)], 1)
'''
k = "u = 100 / W "
assert s.count(k) == 1 and s.count("tuercespina_relieve.") >= 3
s = s.replace(k, extra + k).replace("tuercespina_relieve.png", "tuercespina_costa.png").replace("tuercespina_relieve.npy", "tuercespina_costa.npy").replace("relieve_tuercespina.jpg", "relieve_costa.jpg")
exec(compile(s, "costa", "exec"), {"__file__": os.path.join(A, "relieve_tuercespina.py"), "__name__": "__main__"})
