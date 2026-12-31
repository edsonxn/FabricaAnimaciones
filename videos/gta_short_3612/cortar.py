"""Clips 9:16 del short, por escena. (fuente, inicio, duración, centro x 0-1, y0, y1) — y0/y1 quitan HUD y subtítulos."""
import json, os, subprocess, sys
AQ = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(AQ, '..', 'gta_secretos_leonida')
M = lambda n: os.path.join(G, 'medios', f'scene-{n}.mp4'); K = lambda t: os.path.join(AQ, 'recursos', 'hd', f'K5QPdfXQjrc@{t}.mp4')
REF = os.path.join(G, 'recursos', 'ref', 'K5QPdfXQjrc.mp4')
P = {
 '001': [(M('001'), 0.0, 2.30, .50, .06, .86), (M('001'), 4.35, None, .50, .085, .93)],
 '002': [(M('014'), 1.2, 1.75, .40, .06, .88), (M('002'), 1.4, None, .50, .06, .92)],
 '007': [(K('59-67'), 2.0, 2.90, .47, .08, .80), (K('168-192'), 4.0, None, .70, .12, .84)],
 '008': [(M('020'), 0.2, 1.35, .53, .10, .86), (K('1150-1162'), 0.0, None, .60, .12, .88)],
 '009': [(K('1070-1086'), 10.0, 1.30, .56, .06, .84), (K('1150-1162'), 3.9, None, .50, .13, .88)],
 '010': [(K('1188-1200'), 3.2, 2.30, .36, .16, .94), (M('014'), 0.0, None, .30, .06, .88)],
 '013': [(M('025'), 2.1, 2.30, .54, .04, .84), (M('025'), 4.6, None, .53, .04, .84)],
 '014': [(M('003'), 1.0, None, .36, .06, .84)],
 '015': [(K('168-192'), 21.75, 1.55, .42, .08, .84), (K('1188-1200'), 6.8, None, .32, .14, .94)],
}
GAMMA = {'002': 1.3, '010': 1.2, '013': 1.35, '014': 1.2}     # escenas oscuras: se tiene que ver en el celular
B = json.load(open(os.path.join(AQ, 'beats.json'), encoding='utf8')); B = B if isinstance(B, list) else B.get('beats') or B.get('escenas')
os.makedirs(os.path.join(AQ, 'medios'), exist_ok=True)
solo = sys.argv[1:]
for i, b in enumerate(B, 1):
    n = f'{i:03d}'
    if n not in P or (solo and n not in solo): continue
    t0, t1 = [float(b[k]) for k in (('t0', 't1') if 't0' in b else ('ini', 'fin') if 'ini' in b else ('start', 'end'))]
    d = t1 - t0 + .12; tr = P[n]; usado = 0; ent = []; f = []
    for j, (src, s, du, cx, y0, y1) in enumerate(tr):
        du = du or d - usado; usado += du
        ent += ['-ss', str(s), '-i', src]
        f.append(f"[{j}:v]trim=0:{du:.3f},setpts=PTS-STARTPTS,crop=w='ih*{y1-y0}*9/16':h='ih*{y1-y0}':x='max(0,min(iw-ow,iw*{cx}-ow/2))':y='ih*{y0}',"
                 f"scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,eq=gamma={GAMMA.get(n,1)},fps=30,tpad=stop_mode=clone:stop_duration=0.4,trim=0:{du:.3f},setsar=1[v{j}]")
    f.append(''.join(f'[v{j}]' for j in range(len(tr))) + f'concat=n={len(tr)}:v=1[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ent + ['-filter_complex', ';'.join(f), '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast',
                    '-pix_fmt', 'yuv420p', os.path.join(AQ, 'medios', f'scene-{n}.mp4')], check=True)
    print(n, round(d, 2), 'usado', round(usado, 2), flush=True)
