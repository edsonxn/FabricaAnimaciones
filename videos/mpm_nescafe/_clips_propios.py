# -*- coding: utf-8 -*-
"""Clips propios para beats sin metraje (30-nov-2026):
22-23 = acercamiento al comunicado falso (captura del post de Nestlé, ya sellado FALSO);
34-37 = franja superior de la animación de archivo `_3_BwtiV1xM` (solo frascos; sin años ni texto en inglés)."""
import json, subprocess
from PIL import Image, ImageFilter, ImageEnhance

FF = r"C:\ffmpeg\bin\ffmpeg.exe"
W, H, FPS, DUR = 1920, 1080, 30, 10.0


def kenburns(png, salida, z0, z1, c0, c1):
    """c = centro (fx, fy) del documento en fracciones; z = alto del documento en pantalla / H."""
    doc = Image.open(png).convert("RGBA")
    bg = Image.new("RGB", doc.size, (235, 235, 235)); bg.paste(doc, mask=doc.split()[3])
    fondo = bg.resize((W, int(W * bg.height / bg.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(28))
    fondo = ImageEnhance.Brightness(fondo).enhance(.35)
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", salida], stdin=subprocess.PIPE)
    n = int(DUR * FPS)
    for i in range(n):
        k = i / (n - 1); k = k * k * (3 - 2 * k)
        z = z0 + (z1 - z0) * k
        cx, cy = c0[0] + (c1[0] - c0[0]) * k, c0[1] + (c1[1] - c0[1]) * k
        h = int(H * z); w = int(h * bg.width / bg.height)
        d = bg.resize((w, h), Image.LANCZOS)
        im = fondo.copy(); im.paste(d, (int(W / 2 - cx * w), int(H / 2 - cy * h)))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()


def franja(src, salida):
    """Franja superior (frascos) de la línea de tiempo de archivo → 16:9."""
    subprocess.run([FF, "-v", "error", "-y", "-i", src, "-vf", "crop=1316:740:302:0,scale=1920:1080,fps=30", "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", salida], check=True)


kenburns("pegatinas/comunicado_falso.png", "medios/scene-022.mp4", .95, 1.05, (.5, .5), (.5, .45))
kenburns("pegatinas/comunicado_falso.png", "medios/scene-023.mp4", 2.4, 2.9, (.30, .12), (.55, .20))
R = "medios/_respaldo/"
for beat, src in ((34, "scene-033_1796066845.mp4"), (35, "scene-034_1796066845.mp4"), (36, "scene-035_1796066845.mp4"),
                  (37, "scene-037_1796066845.mp4")):
    franja(R + src, f"medios/scene-{beat:03d}.mp4")

fu = json.load(open("fuentes.json", encoding="utf-8"))
for k in ("scene-022", "scene-023"):
    fu[k] = dict(video="propio", desde=0.0, titulo="Comunicado falso (captura del post de Nestlé México, 29-nov-2026)", canal="Mil por Minuto", q="")
for k, d in (("scene-034", 9.0), ("scene-035", 12.0), ("scene-036", 15.0), ("scene-037", 25.0)):
    fu[k] = dict(video="_3_BwtiV1xM", desde=d, titulo="The Evolution of Nescafé (1938-2026) · recorte", canal="BlackHeartData", q="")
json.dump(fu, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
