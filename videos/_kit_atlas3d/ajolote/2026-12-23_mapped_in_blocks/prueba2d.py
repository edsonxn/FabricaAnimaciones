import sys, time; sys.path.insert(0, "nucleo")
import cv2, numpy as np, mg_mc as MC
bg = [cv2.resize(cv2.imread(f"C:/Users/jaire/AppData/Local/Temp/claude/s/360068697997/scratchpad/a_{n}.png"), (1920, 1080)) for n in (118, 189)]
def pinta(b, o):
    a = o[..., 3:] / 255.; return (b * (1 - a) + o[..., :3] * a).astype(np.uint8)
P = [(MC.rotulo("NOBODY WILL REACH IT", "Notch - 2011", "item/writable_book.png"), (.2, .5, 2.)),
     (MC.cifra(12550821, "blocks from spawn"), (.6, 1.1, 2.4)),
     (MC.escala([("Far Lands", 12550821, "stone"), ("World border today", 29999984, "obsidian")], "DISTANCE FROM SPAWN", "blocks"), (.7, 1.4, 3.)),
     (MC.corte(), (.16, .4, .62))]
fil = []
for i, (f, ts) in enumerate(P):
    r = []
    for t in ts:
        t0 = time.time(); o = f(t, .8 if i == 3 else 4., []); r.append(cv2.resize(pinta(bg[i % 2], o), (640, 360), interpolation=cv2.INTER_AREA)); print(i, t, round(time.time() - t0, 3), o[..., 3].min())
    fil.append(np.hstack(r))
cv2.imwrite(sys.argv[1], np.vstack(fil))
