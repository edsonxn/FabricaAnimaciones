# Mide cada sonido de efectos.py contra la voz de su momento: la mezcla sin fx (final - fx) sirve de referencia de voz.
import subprocess, re, numpy as np
SR = 16000
def au(f):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, 'f4')
db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
fx, fin = au('audio/fx.wav'), au('audio/final.wav')
o = subprocess.run(['python', '../../fab.py', 'er_gideon_atrocidades', 'fx', '--seco'], capture_output=True, text=True, encoding='utf-8').stdout
for l in o.splitlines():
    m = re.match(r'\s*([\d.]+)-\s*([\d.]+).*SONIDO\s+(\w+)\s+vol ([\d.]+)', l)
    if not m: continue
    a, b = float(m[1]), float(m[2]); s = fx[int(a * SR):int(min(b, a + 3) * SR)]
    mx = max(db(s[i:i + 3200]) for i in range(0, max(1, len(s) - 3200), 800))
    v = fin[int(max(0, a - 6) * SR):int((a - .1) * SR)]          # voz de los 6 s previos en la mezcla
    wv = np.percentile([db(v[i:i + 3200]) for i in range(0, len(v) - 3200, 800)], 80)
    d = mx - wv; print(f'{a:7.1f} {m[3]:18s} vol {m[4]:5s} fx {mx:6.1f} voz {wv:6.1f} dif {d:+5.1f}', '<<<' if d > -7 else '')
