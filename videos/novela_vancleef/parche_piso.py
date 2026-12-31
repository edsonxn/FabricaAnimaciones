"""parche_piso.py -> set/parche_piso.glb: el piso del camarote donde cae la moneda, con las MISMAS tablas del barco pero con veta fina,
juntas definidas y clavos (el original trae 23 píxeles por yarda y de cerca se ve borroso). Se pone solo en los planos pegados al piso. No toca camarote.glb."""
import io, json, struct, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as G, map_coordinates as MC
X0, X1, Z0, Z1, E = .9, 4.1, -4.0, -1.2, 960; W, H = int((X1 - X0) * E), int((Z1 - Z0) * E); r = np.random.default_rng(12)
def acc(j, B, i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3}[a['type']]; return np.frombuffer(B, {5123: '<u2', 5125: '<u4', 5126: '<f4'}[a['componentType']], a['count'] * c, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, c)
b = open('set/camarote.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
nd = next(q for q in j['nodes'] if q.get('name') == 'relleno_4'); p = j['meshes'][nd['mesh']]['primitives'][0]; V, U, F = (acc(j, B, k) for k in (p['attributes']['POSITION'], p['attributes']['TEXCOORD_0'], p['indices'])); F = F.reshape(-1, 3)
def en(P):
    """altura y uv del piso original en cada (x, z)"""
    y = np.full(len(P), np.nan); uv = np.zeros((len(P), 2))
    for f in F:
        a, b_, c = V[f]; nn = np.cross(b_ - a, c - a); nn = nn / (np.linalg.norm(nn) + 1e-9)
        if abs(nn[1]) < .95 or V[f][:, 1].max() > 1: continue
        D = (b_[2] - c[2]) * (a[0] - c[0]) + (c[0] - b_[0]) * (a[2] - c[2]); u = ((b_[2] - c[2]) * (P[:, 0] - c[0]) + (c[0] - b_[0]) * (P[:, 1] - c[2])) / D; v = ((c[2] - a[2]) * (P[:, 0] - c[0]) + (a[0] - c[0]) * (P[:, 1] - c[2])) / D
        m = (u >= -1e-4) & (v >= -1e-4) & (u + v <= 1.0001) & np.isnan(y); w = np.stack([u, v, 1 - u - v], -1)[m]; y[m] = w @ V[f][:, 1]; uv[m] = w @ U[f]
    return y, uv
t = j['textures'][j['materials'][p['material']]['pbrMetallicRoughness']['baseColorTexture']['index']]; s = t.get('source', t.get('extensions', {}).get('EXT_texture_webp', {}).get('source')); q = j['bufferViews'][j['images'][s]['bufferView']]
T = np.asarray(Image.open(io.BytesIO(B[q.get('byteOffset', 0):][:q['byteLength']])).convert('RGB'), float) / 255; N = len(T)
gx, gz = np.meshgrid((np.arange(W) + .5) / E + X0, (np.arange(H) + .5) / E + Z0); y, uv = en(np.stack([gx.ravel()[:], gz.ravel()], -1)); assert not np.isnan(y).any()
u, v = (uv[:, 0] * N - .5).reshape(H, W), (uv[:, 1] * N - .5).reshape(H, W)
L = T.mean(-1); osc = L < .36; cv = osc.mean(0) > .55      # las juntas a lo largo: columnas oscuras casi enteras
osc2 = np.zeros_like(osc); osc2[:, cv] = True; cs = np.r_[np.where(cv)[0], np.where(cv)[0][0] + N]
for a, c in zip(cs[:-1], cs[1:]):      # las de punta: renglón oscuro de una junta a la otra (así un nudo no se vuelve agujero)
    if c - a > 5: k = np.arange(a + 1, c) % N; osc2[np.ix_(np.where(osc[:, k].mean(1) > .75)[0], k)] = True
nudo = osc & ~osc2; osc = osc2
lim = T.copy(); w = (~osc).astype(float)
for c in range(3): lim[..., c] = np.where(osc, G(np.where(osc, 0, T[..., c]), 1.2, mode='wrap') / np.maximum(G(w, 1.2, mode='wrap'), 1e-3), T[..., c])
lee = lambda A, o=3: MC(A, [v, u], order=o, mode='grid-wrap')
base = np.stack([lee(G(lim[..., c], (.9, .5), mode='wrap')) for c in range(3)], -1)
junta = lee(G(osc.astype(float), .35, mode='wrap'), 1); d = np.clip((junta - .60) / .07, 0, 1); borde = np.clip((junta - .28) / .32, 0, 1) * (1 - d)
# veta: ruido estirado a lo largo de la tabla (z) en tres gruesos, con la línea ondulada, distinta en cada tabla
col = np.cumsum(np.r_[0, (np.diff((d[H // 3] > .5).astype(int)) > 0).astype(int)]); des = r.uniform(0, 900, col.max() + 1)[col]
on = G(r.normal(size=(H // 8, W // 8)), (26, 5)); on = np.asarray(Image.fromarray((on / on.std()).astype('f4')).resize((W, H), 3)) * 5
def ruido(sx, sz):
    A = r.normal(size=(2048, 2048)); A = G(A, (sz, sx), mode='wrap'); A /= A.std(); ii, jj = np.mgrid[0:H, 0:W]; return MC(A, [ii + des[None, :], jj + on], order=1, mode='grid-wrap')
f1, f2, f3 = ruido(1.1, 60), ruido(3.2, 130), ruido(8, 40); poro = np.clip(ruido(.8, 11) - 1.55, 0, 1.2)
k = 1 + .085 * f1 + .075 * f2 + .05 * f3 - .30 * poro; C = base * k[..., None] * (1 - .38 * borde[..., None]); C += (np.clip(f1, 0, 3) * .010)[..., None] * np.array((1, .85, .6))
C = C * (1 - d[..., None]) + np.array((.085, .052, .030)) * (1 + .15 * f3[..., None]) * d[..., None]
C = np.clip(C * (T[~osc].mean() / C[d < .1].mean()), 0, 1); im = Image.fromarray((C * 255).astype('u1'))
# clavos: dos en cada punta de tabla
fila = (d[:, 1:-1] > .6); D = ImageDraw.Draw(im, 'RGBA')
for c0 in range(col.max() + 1):
    xs = np.where(col == c0)[0]
    if len(xs) < 90: continue
    m = d[:, xs[len(xs) // 4]:xs[3 * len(xs) // 4]].mean(1) > .6; zs = np.where(np.diff(m.astype(int)) != 0)[0]
    for z in zs:
        lado = -1 if not m[z] else 1
        for fx in (.24, .76):
            x, zz = xs[0] + fx * len(xs) + r.normal(0, 3), z + lado * (34 + r.normal(0, 3)); D.ellipse((x - 8, zz - 8, x + 8, zz + 8), fill=(38, 26, 18, 210)); D.ellipse((x - 5, zz - 6, x + 3, zz + 2), fill=(120, 98, 78, 150))
o = io.BytesIO(); im.save(o, 'JPEG', quality=91); img = o.getvalue()
nx, nz = 9, 15; zz = np.unique(np.r_[np.linspace(Z0, Z1, nz), -3.29]); xx = np.linspace(X0, X1, nx); P = np.array([(x, z) for z in zz for x in xx]); Y, _ = en(P); nz = len(zz)
Pn = np.stack([P[:, 0], Y + .004, P[:, 1]], -1).astype('<f4'); Un = np.stack([(P[:, 0] - X0) / (X1 - X0), (P[:, 1] - Z0) / (Z1 - Z0)], -1).astype('<f4'); I = np.array([q for a in range(nz - 1) for c in range(nx - 1) for q in ((a * nx + c, (a + 1) * nx + c, a * nx + c + 1), (a * nx + c + 1, (a + 1) * nx + c, (a + 1) * nx + c + 1))], '<u2')
Nn = np.zeros_like(Pn); fn = np.cross(Pn[I[:, 1]] - Pn[I[:, 0]], Pn[I[:, 2]] - Pn[I[:, 0]]); [np.add.at(Nn, I[:, q], fn) for q in range(3)]; Nn /= np.linalg.norm(Nn, axis=1)[:, None]; assert Nn[:, 1].min() > .9
Z = [Pn.tobytes(), Nn.astype('<f4').tobytes(), Un.tobytes(), I.tobytes(), img]; of = 0; BV = []; R = b''
for q in Z: BV.append(dict(buffer=0, byteOffset=len(R), byteLength=len(q))); R += q + b'\0' * (-len(q) % 4)
J = dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(name='parche_piso', mesh=0)], meshes=[dict(primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, TEXCOORD_0=2), indices=3, material=0)])], materials=[dict(name='piso_fino', pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0, roughnessFactor=.95))], textures=[dict(source=0, sampler=0)], samplers=[dict(magFilter=9729, minFilter=9987)], images=[dict(bufferView=4, mimeType='image/jpeg')],
    accessors=[dict(bufferView=0, componentType=5126, count=len(Pn), type='VEC3', min=Pn.min(0).tolist(), max=Pn.max(0).tolist()), dict(bufferView=1, componentType=5126, count=len(Pn), type='VEC3'), dict(bufferView=2, componentType=5126, count=len(Pn), type='VEC2'), dict(bufferView=3, componentType=5123, count=I.size, type='SCALAR')], bufferViews=BV, buffers=[dict(byteLength=len(R))])
t = json.dumps(J, separators=(',', ':')).encode(); t += b' ' * (-len(t) % 4); open('set/parche_piso.glb', 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(t) + len(R)) + struct.pack('<I', len(t)) + b'JSON' + t + struct.pack('<I', len(R)) + b'BIN\0' + R)
v2 = im.crop((int((1.6 - X0) * E), int((-3.5 - Z0) * E), int((3.2 - X0) * E), int((-2.4 - Z0) * E))); v2.save('previews/_z18.jpg', quality=88); print(im.size, len(img) // 1024, 'KB', len(open('set/parche_piso.glb', 'rb').read()) // 1024, 'KB')
