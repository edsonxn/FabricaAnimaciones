"""Promesas visuales (§R33) del capítulo: promesas.md + previews/promesas_NN.jpg con el cuadro real de cada final de render/.
python -X utf8 promesas.py   (solo procesador; el ✔ se pone a mano en OK, mirando la hoja; escena sin final vigente = pendiente)"""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import post
from libreto import E
A = os.path.dirname(os.path.abspath(__file__)); F = post.fin; T = post.T
# línea, desfase, desde el inicio (0) o el final (1) de la voz, qué se tiene que ver
P = [("a9", .5, 1, "Hope le llena el plato hasta el borde"), ("a10", .8, 1, "el plato servido delante del aventurero"),
     ("b3", .8, 1, "Edwin de pie sobre la caja"), ("b12", 1.9, 1, "Cocinitas, el múrloc, junto al caldero"), ("b15", .3, 0, "Tomás, desde el fondo"), ("b16", .6, 1, "Nuevo baja la cuchara, con las mangas de hollín"), ("b17", .4, 0, "la niña sale de debajo de la mesa"),
     ("d10", .5, 1, "la niña toma la mano de Nuevo"), ("d11", 1.2, 1, "el reloj de bolsillo con su cadena"),
     ("c4", .6, 1, "la niña le da el martillo"), ("c5", .3, 0, "el cañón enorme encima de ellos"), ("c7", .5, 0, "el reloj de los Cejade en la mano de la niña"), ("c14", .9, 1, "Edwin le quita el reloj"), ("c15", 1.6, 1, "el reloj cae al cajón, con otros relojes"),
     ("f6", -0.3, 1, "los dos miran la litera"), ("f8", 2.25, 1, "el sobre va al cajón"), ("f9", 2.0, 1, "Nuevo en la puerta"), ("q4", 1.2, 1, "dos ojos abiertos en la litera"),
     ("g3", .4, 0, "Nuevo con el costal"), ("g7", 1.2, 1, "Nuevo le habla al oído"), ("g9", 1.0, 1, "Nuevo se va con el costal al hombro"),
     ("h1", .5, 0, "Marda lee el papel de la misión"), ("h5", .5, 1, "la paga en la mesa: calzas, jubón y bastón"), ("h16", 1.8, 1, "el guante del ratón baja a ACEPTAR"),
     ("i6", .3, 1, "el pan en la mano de Nuevo"), ("i11", .5, 1, "la flecha clavada en el marco"), ("i12", 2.0, 1, "la pelea con los de pañuelo rojo"), ("i13", .5, 1, "Nuevo se va"),
     ("j1", .3, 0, "Edwin y la niña con dos platos"), ("j4b", .5, 1, "la carta sellada en el cajón"), ("j7", .7, 1, "Edwin con la regla y los planos del cañón"), ("j10", 1.0, 1, "una moneda se cae del montón"),
     ("k1", .4, 0, "Don Mamporro da la alarma"), ("k1", 6.0, 1, "el asalto en la cubierta"),
     ("l4", .5, 1, "Edwin le acomoda el cuello del vestido"), ("l5", 1.6, 1, "la rendija, y Edwin se sube el pañuelo"), ("l7", .5, 1, "la pelea vista por la rendija"), ("l11d", 1.5, 1, "Inés saca la carta del cajón"), ("l12", .6, 1, "dados sobre la madera"), ("l14", 1.2, 1, "la cara de Marda junto a la rendija"),
     ("m1", .8, 1, "la niña deja de buscar"), ("n1", .4, 1, "la niña se detiene y no voltea"), ("n4", 1.5, 1, "el pan se deshace en luz azul"), ("n5", .8, 1, "el farol se queda atrás"),
     ("o1", .8, 1, "la niña mira la mesa y las tres sillas"), ("o4", 1.0, 1, "el plato lleno"), ("o12", 2.0, 1, "la niña lo voltea a ver y vuelve a su plato"),
     ("r2", .5, 1, "Tomás levanta la cara"), ("r6", 1.8, 1, "Tomás se baja la manga"),
     ("p4", .5, 1, "Marda deja de sonreír"), ("p6", 1.5, 1, "Hope saca el pañuelo rojo"), ("p9", 1.7, 1, "Gryan en la escalera"), ("p11", 1.6, 1, "toda la fila con el pañuelo puesto"), ("p13", 1.2, 1, "la primera antorcha encendida"), ("p15", .1, 1, "Marda cierra los ojos")]
OK = {1: "✔", 2: "✔", 8: "✔", 9: "✔", 41: "✔", 45: "✔", 46: "✔", 42: "✔", 43: "✔", 44: "✔", 47: "✔", 48: "✔", 49: "✔", 10: "✔", 11: "✔", 12: "✔", 13: "✔", 14: "✔", 3: "✔", 4: "✔", 5: "✔", 6: "✔", 7: "✔", 15: "✔", 16: "✔", 17: "✔", 18: "✔", 22: "✔", 23: "✔", 24: "✔", 29: "✔", 30: "✔", 31: "✔", 32: "✔", 33: "✔", 34: "✔", 25: "✔", 26: "✔", 27: "✔", 28: "✔", 35: "✔", 36: "✔", 37: "✔", 38: "✔", 39: "✔", 40: "✔", 19: "✔", 20: "✔", 21: "✔", 50: "✔", 51: "✔", 52: "✔", 53: "✔", 54: "✔", 55: "✔"}      # {número: "✔" o "✗ por qué"} después de mirar la hoja
def main():
    esc = {l[0]: k for k in E for l in E[k]["lineas"]}; voz = {l[0]: l[2] for k in E for l in E[k]["lineas"]}; import re
    falta = [p[0] for p in P if p[0] not in T]; assert not falta, falta
    ap = {l.split()[0] for l in open(A + "/_final.txt", encoding="utf-8") if " APROBADA" in l}; tmp = tempfile.mkdtemp(); f = []
    for i, (l, o, al, que) in enumerate(P, 1):
        e = esc[l]; x0, x1 = post.S[e]; t = min((F(l) if al else T[l]) + o, x1 - .1); f.append((i, e, t, t - x0, que, re.sub(r"\[[^\]]*\]\s*|★", "", voz[l]).strip()))
    def saca(x):
        i, e, t, r, _, _ = x; m = f"{A}/render/{e}.mp4"
        if not os.path.exists(m): return
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{r:.3f}", "-i", m, "-frames:v", "1", "-vf", f"scale=640:360,drawbox=0:0:640:26:black@.8:t=fill,drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='{i} {e} {r:.1f}':fontcolor=yellow:fontsize=20:x=6:y=3", f"{tmp}/{i:03d}.jpg"])
    with ThreadPoolExecutor(6) as ex: list(ex.map(saca, f))
    from PIL import Image
    for h in range(0, len(f), 20):
        im = Image.new("RGB", (2560, 1800), (40, 0, 0))
        for k, x in enumerate(f[h:h + 20]):
            p = f"{tmp}/{x[0]:03d}.jpg"
            if os.path.exists(p): im.paste(Image.open(p), (k % 4 * 640, k // 4 * 360))
        im.save(f"{A}/previews/promesas_{h // 20 + 1:02d}.jpg", quality=88)
    with open(A + "/promesas.md", "w", encoding="utf-8") as w:
        w.write("# Promesas visuales · La niña del barco\n\n| # | la voz | s | se ve | escena | ok |\n|---|---|---|---|---|---|\n")
        for i, e, t, r, que, v in f: w.write(f"| {i} | {v[:90]} | {t:.1f} | {que} | {e} {r:.1f} | {OK.get(i, 'por mirar' if e in ap else 'espera el final')} |\n")
    print(len(f), "promesas ·", sum(x[1] in ap for x in f), "en escenas aprobadas")
if __name__ == "__main__": main()
