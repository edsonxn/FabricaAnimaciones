import sys, os, traza; from PIL import Image, ImageDraw
def caras(L, sal, cols=6, oc="EyeGlow|-hand|Shoulder|Shield", oc2=None):
    S = Image.new("RGB", (cols * 330, ((len(L) + cols - 1) // cols) * 250)); d = ImageDraw.Draw(S)
    for k, (n, f) in enumerate(L):
        x, y = 330 * (k % cols), 250 * (k // cols)
        try: a = traza.cara(f, 300, 400, cuerpo=True, giro=15, oculta=oc); b = traza.cara(f, 300, 400, giro=15, oculta=oc2 or oc); S.paste(a.resize((165, 220)), (x, y)); S.paste(b.resize((165, 220)), (x + 165, y))
        except Exception as e: d.text((x + 5, y + 50), repr(e)[:50], (255, 90, 90))
        d.text((x + 4, y + 224), n, (255, 230, 120))
    S.save(sal, quality=90)
if __name__ == "__main__":
    import glob; F = sorted(glob.glob(sys.argv[1])); caras([(os.path.basename(f)[:-4], f) for f in F], sys.argv[2])
