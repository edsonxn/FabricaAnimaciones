# Hoja de prueba de las MG nuevas sobre una captura del juego.  python _prueba_mg.py [nombre ...]
import sys, os, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "nucleo")); os.chdir(D)
from PIL import Image, ImageDraw
import mg_fo_misiones as X
B = os.path.join(D, "..", "fo_malvados_15", "pegatinas")
f1, f2 = os.path.join(B, "p14_alice.png"), os.path.join(B, "p14_cass.png")
C = {"etiqueta": (X.etiqueta("REY", "700"), 5, [.7, 3]), "menu": (X.menu("ULTRA\nLUXE", "LOS GUNDERSON", [("El hijo", "500"), ("El padre", "1 000"), ("Los dos", "1 500")]), 6, [.8, 2, 3, 4]),
     "palanca": (X.palanca(("COSECHA", "espiga"), ("FAMILIA", "gente")), 6, [1.6, 3.4, 4.6]), "placa": (X.placa(("PALADÍN", "DANSE"), ("PALADÍN", "TÚ"), ("SU RANGO", "SU CUARTO", "SU SERVOARMADURA")), 6, [1.5, 2.4, 3.2, 3.7, 4.2]),
     "borrado": (X.borrado("BIOCIENCIA · INICIATIVA WARWICK", [("ETAPA 2", "Capturar a Roger Warwick. Interrogarlo para aprender su vida y su familia."), ("ETAPA 6", "Recuperar al sintético. Borrar toda evidencia en la superficie.")]), 8, [.5, 3, 5.6]),
     "relicario": (X.relicario((f1, (.5, .25, 1.6), "AVERY", "LA DEL SÓTANO"), (f2, (.5, .25, 1.6), "«AVERY»", "LA DEL MUELLE")), 6, [1, 2.4, 3.6])}
T = {"etiqueta": (.25, 1.2, 3.35, 4.4), "menu": (.5, 1.1, 1.35, 4.6), "palanca": (1.2, 2.2, 3.5, 5.2), "placa": (1.2, 1.85, 2.5, 4.9), "borrado": (1.2, 4.8, 6.2, 7.2), "relicario": (.7, 1.3, 1.55, 4.6)}
fondo = Image.open(os.path.join(B, "p15_motel.png")).convert("RGBA").resize((1920, 1080)); sel = sys.argv[1:] or list(C)
S = Image.new("RGB", (640 * 4, 360 * len(sel)))
for i, n in enumerate(sel):
    fn, dur, ma = C[n]; t0 = time.time()
    for j, t in enumerate(T[n]):
        a = fn(t, dur, ma); im = Image.fromarray(a[..., [2, 1, 0, 3]]); bg = fondo.copy()
        q = Image.new("RGBA", bg.size, (0, 0, 0, 0)); q.paste(im, (960 - im.width // 2, 540 - im.height // 2)); bg.alpha_composite(q)
        S.paste(bg.convert("RGB").resize((640, 360)), (j * 640, i * 360))
    print(n, im.size, round((time.time() - t0) / 4, 3), "s/cuadro")
os.makedirs("previews", exist_ok=True); S.save("previews/_prueba_mg.jpg", quality=88)
