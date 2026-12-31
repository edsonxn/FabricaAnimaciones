"""python: croquis(lugar, [(npc, x, z, giro)…], [(ojo, mira, fov)…], salida) → maqueta CPU con actores (alturas sobre el suelo)"""
import traza, os; from PIL import Image; from lugar import alto
OC = "EyeGlow|-hand|Shoulder|Shield|Head_Item"
def croquis(lug, act, cam, sal, W=746, H=420, suelo=None, extra=(), esc=.93):
    h = suelo or alto(lug); y = lambda x, z: float(h(x, z)); A = [(f"set/{g}.glb", 0, 0, 0, 0, 1, None) for g in (lug, *extra)] + [(f"npc/{n}.glb", x, y(x, z), z, g, esc, OC) for n, x, z, g in act]
    S = Image.new("RGB", ((W + 4) * min(2, len(cam)), (H + 4) * ((len(cam) + 1) // 2)))
    for k, (o, m, f) in enumerate(cam): S.paste(traza.foto(A, (o[0], y(o[0], o[2]) + o[1], o[2]), (m[0], y(m[0], m[2]) + m[1], m[2]), f, W, H, amb=.55), ((k % 2) * (W + 4), (k // 2) * (H + 4)))
    S.save(sal)
