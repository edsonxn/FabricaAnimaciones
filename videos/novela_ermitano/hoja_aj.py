"""python hoja_aj.py <carpeta de previews> [ancho] → previews/<carpeta>_todo.jpg con todos sus cuadros rotulados."""
import sys, glob
from PIL import Image, ImageDraw
c = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 480; H = W * 9 // 16
F = sorted(glob.glob(f"previews/{c}/a3d_*.jpg"), key=lambda f: (f.split("a3d_")[1].replace("viejo_", "").split("_")[0], float(f.split("_")[-1][:-4]), "viejo" not in f))
S = Image.new("RGB", (4 * W, -(-len(F) // 4) * H)); d = ImageDraw.Draw(S)
for i, f in enumerate(F): S.paste(Image.open(f).convert("RGB").resize((W, H)), (i % 4 * W, i // 4 * H)); d.text((i % 4 * W + 4, i // 4 * H + 3), f.split("a3d_")[1][:-4], fill="yellow")
S.save(f"previews/{c}_todo.jpg", quality=88); print(len(F))
