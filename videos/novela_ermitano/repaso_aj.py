"""Repaso de las 22: python repaso_aj.py arma → toma_aj/r_<esc>.json (toma2/ + cuerpo_aj.aplica) y repaso_<n>.sh; python repaso_aj.py hojas → previews/repaso_<n>.jpg"""
import json, glob, os, sys, cuerpo_aj as C
from PIL import Image, ImageDraw
G = [["alcaldia", "plaza", "choza1", "choza2", "choza3"], ["cementerio", "despacho", "choza4", "taller", "lecciones"], ["choza5", "puesto", "alcaldia2", "camino", "encuentro"], ["batalla", "vela", "alcaldia3", "choza6"], ["tumba", "alcaldia4", "final"]]
def planos(d): return [c for c in d["capas"] if c["tipo"] == "planos"][0]["lista"]
if sys.argv[1] == "arma":
    for i, g in enumerate(G):
        A = []
        for e in g:
            d = json.load(open(f"toma2/{e}.json", encoding="utf8")); C.aplica(d, e); d["midePies"] = True; json.dump(d, open(f"toma_aj/r_{e}.json", "w", encoding="utf8"), ensure_ascii=False)
            L = sorted(p["de"] for p in planos(d)) + [d["a"]]; T = [round((max(a, d["de"]) + min(b, d["a"])) / 2, 2) for a, b in zip(L, L[1:]) if min(b, d["a"]) - max(a, d["de"]) > .2]; A.append(f"r_{e}:" + ",".join(map(str, T)))
        open(f"repaso_{i}.sh", "w", newline="\n").write(f"COL=8 bash corre_cu.sh rep{i} " + " ".join(A) + "\n"); print(i, sum(a.count(",") + 1 for a in A))
else:
    for i, g in enumerate(G):
        F = [f for e in g for f in sorted(glob.glob(f"previews/rep{i}/r_{e}/a3d_*.jpg"), key=lambda f: float(f.rsplit("_", 1)[1][:-4]))]
        for k in range(0, len(F), 42):
            P = F[k:k + 42]; o = Image.new("RGB", (2004, (len(P) + 5) // 6 * 190))
            for j, f in enumerate(P):
                im = Image.open(f).convert("RGB").resize((332, 187)).point(lambda v: int(255 * (v / 255) ** (1 / 1.35))); o.paste(im, (j % 6 * 334, j // 6 * 190)); ImageDraw.Draw(o).text((j % 6 * 334 + 3, j // 6 * 190 + 2), os.path.basename(f)[6:-4], fill="yellow")
            o.save(f"previews/repaso_{i}{'abcd'[k // 42]}.jpg", quality=90)
