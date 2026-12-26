"""scene-052: los dos gatos de Kereika (Flow, recreación): empuje lento de cámara + nieve en tres capas."""
import subprocess, numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont
W, H, F, D = 1920, 1080, 30, 9.6
im = cv2.imread("medios/gatos_kereika_flow.jpg"); im = cv2.resize(im, (2560, 1440), interpolation=cv2.INTER_LANCZOS4)
r = np.random.default_rng(4); capas = [(170, 1.6, 95, .35), (90, 2.8, 170, .5), (26, 5.5, 330, .55)]
P = [(r.random(n) * W, r.random(n) * H, r.random(n) * 6.28, s, v, a) for n, s, v, a in capas]
et = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(et)
f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", 30); t = "RECREACIÓN"; w = d.textlength(t, font=f)
d.rounded_rectangle((W - w - 96, H - 104, W - 48, H - 54), 8, fill=(12, 12, 14, 235), outline=(205, 190, 150, 255), width=2)
d.text((W - w - 72, H - 97), t, font=f, fill=(240, 234, 214, 255)); et = np.array(et)[..., [2, 1, 0, 3]].astype(np.float32); ea = et[..., 3:] / 255
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(F), "-i", "-",
                      "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", os.environ["SAL"]], stdin=subprocess.PIPE)
for i in range(int(D * F)):
    t = i / F; k = .75 * (1 + .17 * (t / D)); cx, cy = 1500 - 40 * t / D * 0 , 800            # hacia los gatos
    fx, fy = 1180, 640                                                                       # dónde queda ese punto en pantalla
    x0 = min(0, max(W - 2560 * k, fx - cx * k)); y0 = min(0, max(H - 1440 * k, fy - cy * k))
    c = cv2.warpAffine(im, np.float32([[k, 0, x0], [0, k, y0]]), (W, H), flags=cv2.INTER_CUBIC).astype(np.float32)
    for x, y, fa, s, v, a in P:
        m = np.zeros((H, W), np.float32)
        for a1, b1, g in zip((x - v * .35 * t + 22 * np.sin(t * 1.1 + fa)) % W, (y + v * t) % H, fa):
            cv2.circle(m, (int(a1 * 16), int(b1 * 16)), int(s * 16), 1.0, -1, cv2.LINE_AA, 4)
        m = cv2.GaussianBlur(m, (0, 0), s * .55)[..., None] * a; c = c * (1 - m) + 248 * m
    c = c * (1 - ea) + et[..., :3] * ea
    p.stdin.write(c.clip(0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
