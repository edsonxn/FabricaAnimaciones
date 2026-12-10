# Uso: python nucleo/bajar_letreros_pantalla_final.py <clip_respaldo.mp4> <clip_nuevo.mp4> <px_abajo>  (cajas fijadas para Tamriel)
"""Baja los letreros RECOMENDADO / VIDEO ANTERIOR del clip de salida de Tamriel (9-dic-2026), cuadro a cuadro:
la capa de texto = cuadro - fondo limpio (el fondo es fijo), se borra donde estaba y se suma DY px más abajo."""
import subprocess, sys, numpy as np, cv2
SRC, DST, DY = sys.argv[1], sys.argv[2], int(sys.argv[3])
W, H = 1920, 1080
CAJAS = [(778, 852, 266, 810), (778, 852, 1070, 1662)]  # y0, y1, x0, x1 (letreros + margen)
TIRA = (np.s_[700:770, 266:1662])                       # fondo sin texto, para seguir los fundidos
def leer(args):
    return subprocess.Popen(["ffmpeg", "-v", "error", *args, "-i", SRC, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgb24",
                             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
p = leer(["-ss", "4.6"]); limpio = np.frombuffer(p.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).astype(np.float32); p.kill()
Lt = limpio[TIRA].mean()
ent = leer([])
sal = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "60", "-i", "-",
                        "-i", SRC, "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-colorspace", "bt709", "-c:a", "copy", "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
k = np.ones((7, 7), np.uint8); n = 0; con_texto = 0
while True:
    b = ent.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
    g = min(1.5, f[TIRA].mean() / max(Lt, 1e-3))
    capas = []
    for y0, y1, x0, x1 in CAJAS:
        sub, cb = f[y0:y1, x0:x1], limpio[y0:y1, x0:x1] * g
        d = sub - cb; dl = d.mean(2)
        w = np.clip((dl - 6) / 10, 0, 1)[..., None]
        capas.append(np.clip(d, 0, None) * w)
        mm = cv2.GaussianBlur(cv2.dilate((dl > 6).astype(np.uint8), k).astype(np.float32), (5, 5), 0)[..., None]
        f[y0:y1, x0:x1] = sub * (1 - mm) + cb * mm
        con_texto += int((dl > 40).sum() > 200)
    for (y0, y1, x0, x1), T in zip(CAJAS, capas):
        f[y0 + DY:y1 + DY, x0:x1] = np.clip(f[y0 + DY:y1 + DY, x0:x1] + T, 0, 255)
    sal.stdin.write(f.astype(np.uint8).tobytes()); n += 1
sal.stdin.close(); sal.wait()
print("cuadros", n, "cajas con texto", con_texto)
