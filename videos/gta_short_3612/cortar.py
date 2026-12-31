"""Clips 9:16 del short, por escena. (fuente, inicio, duración, centro x 0-1, y0, y1) — y0/y1 quitan HUD y subtítulos."""
import json, os, subprocess, sys
AQ = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(AQ, '..', 'gta_secretos_leonida')
M = lambda n: os.path.join(G, 'medios', f'scene-{n}.mp4'); K = lambda t: os.path.join(AQ, 'recursos', 'hd', f'K5QPdfXQjrc@{t}.mp4')
REF = os.path.join(G, 'recursos', 'ref', 'K5QPdfXQjrc.mp4')
P = {      # 14 cortes a 104 BPM; 003, 004, 005 y 010 van debajo de las tomas 3D
 '001': [(M('001'), 0.0, 2.30, .50, .06, .86), (M('001'), 4.35, None, .50, .085, .93)],
 '002': [(M('014'), 1.2, 1.75, .40, .06, .88), (M('002'), 1.4, None, .50, .06, .92)],
 '003': [(M('002'), 1.4, None, .50, .06, .92)],
 '004': [(M('001'), 4.35, None, .50, .085, .93)],
 '005': [(M('014'), 0.0, None, .40, .06, .88)],
 '006': [(K('59-67'), 1.9, None, .47, .08, .80)],
 '007': [(K('168-192'), 4.0, 2.55, .70, .12, .84), (M('020'), 0.2, None, .53, .10, .86)],
 '008': [(K('1150-1162'), 0.0, 1.85, .60, .12, .88), (K('1070-1086'), 10.0, 1.25, .56, .06, .84), (K('1150-1162'), 3.9, None, .50, .13, .88)],
 '009': [(REF, 1192.1, None, None, 0, 1)],      # despertar real en el refugio: solo hay 360p → panel 16:9 completo sobre su propio fondo
 '010': [(M('014'), 0.0, None, .30, .06, .88)],
 '011': [(M('014'), 0.0, 2.70, .30, .06, .88), (M('025'), 1.55, None, .54, .04, .84)],
 '012': [(M('025'), 2.6, 1.9, .54, .04, .84), (M('025'), 4.5, None, .48, 0, .86, .75)],
 '013': [(M('025'), 6.36, 1.70, .56, 0, .86, .56), (M('003'), 1.0, None, .45, .06, .84)],
 '014': [(M('192'), 1.5, 2.2, .47, .08, .92), (K('168-192'), 21.75, None, .42, .08, .84, .45)],
}
GAMMA = {'002': 1.3, '003': 1.3, '009': 1.2, '011': 1.3, '012': 1.35, '013': 1.25, '014': 1.3}
B = json.load(open(os.path.join(AQ, 'beats.json'), encoding='utf8')); B = B if isinstance(B, list) else B.get('beats') or B.get('escenas')
os.makedirs(os.path.join(AQ, 'medios'), exist_ok=True)
solo = sys.argv[1:]
for i, b in enumerate(B, 1):
    n = f'{i:03d}'
    if n not in P or (solo and n not in solo): continue
    t0, t1 = [float(b[k]) for k in (('t0', 't1') if 't0' in b else ('ini', 'fin') if 'ini' in b else ('start', 'end'))]
    d = t1 - t0 + .12; tr = P[n]; usado = 0; ent = []; f = []
    for j, (src, s, du, cx, y0, y1, *vel) in enumerate(tr):
        vel = vel[0] if vel else 1      # < 1 = cámara lenta
        du = du or d - usado; usado += du
        ent += ['-ss', str(s), '-i', src]
        if cx is None:
            f.append(f"[{j}:v]trim=0:{du:.3f},setpts=PTS-STARTPTS,crop=iw*.80:ih:iw*.02:0,split[a{j}][b{j}];[a{j}]scale=-2:1920,crop=1080:1920,gblur=sigma=26,eq=brightness=-.16:saturation=1.3[c{j}];"
                     f"[b{j}]scale=1040:-2:flags=lanczos,unsharp=7:7:0.8,pad=iw+12:ih+12:6:6:color=0xff3fa4[d{j}];[c{j}][d{j}]overlay=(W-w)/2:(H-h)/2-60,fps=30,tpad=stop_mode=clone:stop_duration=0.4,trim=0:{du:.3f},setsar=1[v{j}]")
            continue
        f.append(f"[{j}:v]trim=0:{du*vel:.3f},setpts=(PTS-STARTPTS)/{vel},crop=w='ih*{y1-y0}*9/16':h='ih*{y1-y0}':x='max(0,min(iw-ow,iw*{cx}-ow/2))':y='ih*{y0}',"
                 f"scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,eq=gamma={GAMMA.get(n,1)},fps=30,tpad=stop_mode=clone:stop_duration=0.4,trim=0:{du:.3f},setsar=1[v{j}]")
    f.append(''.join(f'[v{j}]' for j in range(len(tr))) + f'concat=n={len(tr)}:v=1[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ent + ['-filter_complex', ';'.join(f), '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast',
                    '-pix_fmt', 'yuv420p', os.path.join(AQ, 'medios', f'scene-{n}.mp4')], check=True)
    print(n, round(d, 2), 'usado', round(usado, 2), flush=True)
