# cuadros sueltos de una o varias tomas (SIEMPRE dentro de turno.py):  python cuadros.py T1 0 2.5 6 -- T2 1 3
import os, subprocess, sys, glob
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, '../../..'))
grupos, g = [], []
for a in sys.argv[1:] + ['--']:
    if a == '--':
        if g: grupos.append(g)
        g = []
    else: g.append(a)
def auto(n):   # cada ancla (+.15 s) y nada más separado de 2 s: se recalcula solo con los tiempos vigentes
    import json; E = json.load(open(f'{A}/tomas/{n}.json', encoding='utf8')); d = E['a']; P = [.03] + sorted({round(min(t + .15, d - .05), 2) for t in E['capas'][0]['m'].values()}) + [round(d - .05, 2)]; O = [P[0]]
    for p in P[1:]:
        if p - O[-1] < .35: continue
        k = int((p - O[-1]) // 2.01); a = O[-1]; O += [round(a + (p - a) * (i + 1) / (k + 1), 2) for i in range(k)] + [p]
    return [str(x) for x in O]
for n, *ts in grupos:
    if ts == ['auto']: ts = auto(n)
    d = f'{A}/cuadros/{n}'; os.makedirs(d, exist_ok=True)
    r = subprocess.run([sys.executable, f'{R}/nucleo/atlas3d/render.py', f'{A}/tomas/{n}.json', d, '--cuadros', *ts], cwd=R, capture_output=True, text=True, encoding='utf8', errors='replace')
    print(n, r.returncode, (r.stdout + r.stderr)[-900:], flush=True)
    F = [f for t in ts for f in glob.glob(f'{d}/a3d_{n}_{float(t):05.2f}*.jpg')] or sorted(glob.glob(f'{d}/a3d_*.jpg'))
    vs = f'{A}/render/_v1/{n}.mp4'
    if os.path.exists(vs):          # hoja comparada (26-dic, v2): izquierda la v1 publicada, derecha el cuadro nuevo con sus rótulos
        import rotulos, io; P = []
        for f in F:
            t = float(os.path.basename(f)[:-4].split('_')[-1]); b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(t - 1 / 30, 0):.3f}', '-i', vs, '-frames:v', '1', '-vf', 'scale=640:360', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True).stdout
            im = Image.open(f).convert('RGB').resize((1920, 1080)); rotulos.pinta(im, n, t, None); im.save(f, quality=93); P.append((Image.open(io.BytesIO(b)).convert('RGB') if b else Image.new('RGB', (640, 360)), im.resize((640, 360), Image.LANCZOS), f'{t:.2f}'))
        for k in range(0, len(P), 8):
            L = P[k:k + 8]; H = Image.new('RGB', (2580, 360 * ((len(L) + 1) // 2)), 'white')
            for i, (a, b, t) in enumerate(L):
                x = i % 2 * 1300; y = i // 2 * 360; H.paste(a, (x, y)); H.paste(b, (x + 640, y)); d = ImageDraw.Draw(H); [d.text((x + q, y + 4), s2, fill='yellow', stroke_width=2, stroke_fill='black') for q, s2 in ((6, 'v1 ' + t), (646, 'v2 ' + t))]
            H.save(f'{A}/cuadros/{n}_vs{k // 8 + 1}.jpg', quality=88)
    for k in range(0, len(F), 9):   # hojas de 9 a 640x360
        L = F[k:k + 9]; H = Image.new('RGB', (1920, 360 * ((len(L) + 2) // 3)))
        for i, f in enumerate(L):
            im = Image.open(f).convert('RGB').resize((640, 360), Image.LANCZOS); ImageDraw.Draw(im).text((6, 4), os.path.basename(f)[4:-4], fill='yellow', stroke_width=2, stroke_fill='black'); H.paste(im, (i % 3 * 640, i // 3 * 360))
        H.save(f'{A}/cuadros/{n}_hoja{k // 9 + 1}.jpg', quality=88)
