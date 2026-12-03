// Mundo del reel «los topes de la 54» (3-dic-2026), en arcilla (misma familia que jch_poda_arboles/codigo/mundo.js).
//   arcillaFab()/lienzo()             materiales de plastilina
//   crearValle(arcilla)               el valle REAL de El Remolino a El Tule (Copernicus + OSM) con la 54 y sus topes
//   crearCarretera(arcilla)           la 54 de cerca: dos carriles, banquetas, casas, postes, topes, señales, escuela
//   crearCarro(arcilla, color)        carro de plastilina con ruedas, frenos, resortes (rayos X) y suspensión
//   crearAmbulancia(arcilla)          ambulancia con torreta
//   PERFIL                            alto del piso (m) a una distancia d del centro de cada tipo de reductor
import * as THREE from 'three';
import { V3, azar, lerp, clamp } from './comun.js';

export function huellas(tam = 512, sem = 7) {
  const r = azar(sem), h = new Float32Array(tam * tam);
  const vn = (x, y, f, s) => {
    const X = x * f, Y = y * f, i = Math.floor(X), j = Math.floor(Y), fx = X - i, fy = Y - j;
    const H = (a, b) => { a = ((a % f) + f) % f; b = ((b % f) + f) % f; const v = Math.sin(a * 127.1 + b * 311.7 + s) * 43758.5453; return v - Math.floor(v); };
    const u = fx * fx * (3 - 2 * fx), w = fy * fy * (3 - 2 * fy);
    return lerp(lerp(H(i, j), H(i + 1, j), u), lerp(H(i, j + 1), H(i + 1, j + 1), u), w);
  };
  const hs = [];
  for (let k = 0; k < 18; k++) hs.push([r() * tam, r() * tam, 18 + r() * 26, r() * 6.28, 0.6 + r() * 0.9]);
  for (let y = 0; y < tam; y++) for (let x = 0; x < tam; x++) {
    const u = x / tam, v = y / tam;
    let z = vn(u, v, 6, 1) * 0.6 + vn(u, v, 23, 2) * 0.25 + vn(u, v, 61, 3) * 0.08;
    for (const [cx, cy, R, a0, arco] of hs) {
      let dx = x - cx, dy = y - cy; dx -= Math.round(dx / tam) * tam; dy -= Math.round(dy / tam) * tam;
      const d = Math.hypot(dx, dy); if (d > R) continue;
      const a = Math.atan2(dy, dx), da = Math.abs(((a - a0 + 9.42) % 6.283) - 3.14);
      if (da > arco * 1.6) continue;
      z += Math.sin(d * 1.1) * 0.05 * (1 - d / R);
    }
    h[y * tam + x] = z;
  }
  const c = document.createElement('canvas'); c.width = c.height = tam;
  const g = c.getContext('2d'), im = g.createImageData(tam, tam);
  for (let y = 0; y < tam; y++) for (let x = 0; x < tam; x++) {
    const H = (a, b) => h[((b + tam) % tam) * tam + ((a + tam) % tam)];
    const nx = (H(x - 1, y) - H(x + 1, y)) * 6, ny = (H(x, y - 1) - H(x, y + 1)) * 6, nz = 1;
    const l = Math.hypot(nx, ny, nz); const o = (y * tam + x) * 4;
    im.data[o] = (nx / l * 0.5 + 0.5) * 255; im.data[o + 1] = (ny / l * 0.5 + 0.5) * 255; im.data[o + 2] = (nz / l * 0.5 + 0.5) * 255; im.data[o + 3] = 255;
  }
  g.putImageData(im, 0, 0);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}

export function lienzo(w, h, dib, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; dib(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.userData.canvas = c; return t;
}

export function arcillaFab() {
  const NM = huellas();
  return (color, o = {}) => new THREE.MeshPhysicalMaterial({
    color, roughness: o.rug ?? 0.62, metalness: 0, sheen: o.sheen ?? 0.45, sheenRoughness: 0.55, sheenColor: new THREE.Color(0xfff4e6),
    normalMap: o.sinHuella ? null : NM, normalScale: new THREE.Vector2(o.huella ?? 0.35, o.huella ?? 0.35),
    vertexColors: !!o.vc, map: o.map || null, side: o.lados || THREE.FrontSide,
    emissive: new THREE.Color(o.emis || 0x000000), transparent: !!o.transp, opacity: o.op ?? 1 });
}

// franjas amarillo/negro de los topes pintados
export const texFranjas = (amarillo = '#f2c21b', negro = '#22201c', n = 8) => lienzo(512, 64, (g, w, h) => {
  for (let k = 0; k < n; k++) { g.fillStyle = k % 2 ? negro : amarillo; g.fillRect(k * w / n, 0, w / n + 1, h); }
});

// =================================================================== el valle real
export function crearValle(arcilla) {
  const V = window.VALLE, NX = V.nx, NY = V.ny, P = V.paso, Z = V.z, ZC = V.zc, U = 10, EX = 1.6;
  const alt = (x, y) => {
    const j = clamp((x - V.x0) / P, 0, NX - 1.001), i = clamp((y - V.y0) / P, 0, NY - 1.001);
    const j0 = Math.floor(j), i0 = Math.floor(i), fj = j - j0, fi = i - i0;
    const z = Z[i0 * NX + j0] * (1 - fj) * (1 - fi) + Z[i0 * NX + j0 + 1] * fj * (1 - fi) + Z[(i0 + 1) * NX + j0] * (1 - fj) * fi + Z[(i0 + 1) * NX + j0 + 1] * fj * fi;
    return (z - ZC) / U * EX;
  };
  const aEsc = (x, y, dz = 0) => V3(x / U, alt(x, y) + dz, -y / U);
  const esc = new THREE.Scene();
  esc.background = new THREE.Color(0xcfe0ea);
  esc.fog = new THREE.Fog(0xd9e2e4, 500, 2200);
  {
    const N = NX * NY, pos = new Float32Array(N * 3), col = new Float32Array(N * 3), uv = new Float32Array(N * 2);
    const cBajo = new THREE.Color(0x9fb86f), cHuerta = new THREE.Color(0x7fa65a), cLadera = new THREE.Color(0xc9a46e), cCima = new THREE.Color(0xe6d2a8), tmp = new THREE.Color();
    for (let i = 0; i < NY; i++) for (let j = 0; j < NX; j++) {
      const k = i * NX + j, x = V.x0 + P * j, y = V.y0 + P * i, z = Z[k];
      pos[k * 3] = x / U; pos[k * 3 + 1] = (z - ZC) / U * EX; pos[k * 3 + 2] = -y / U;
      uv[k * 2] = j / 8; uv[k * 2 + 1] = i / 8;
      const rel = z - ZC - Math.max(0, y) * 0.004;           // el valle sube un poco hacia Apozol
      const zz = (a, b) => Z[clamp(i + a, 0, NY - 1) * NX + clamp(j + b, 0, NX - 1)];
      const pend = Math.hypot(zz(0, 1) - zz(0, -1), zz(1, 0) - zz(-1, 0)) / 80;
      if (rel < 60) tmp.copy(cHuerta).lerp(cBajo, clamp(rel / 60, 0, 1)); else tmp.copy(cBajo).lerp(cLadera, clamp((rel - 60) / 260, 0, 1));
      tmp.lerp(cLadera, clamp(pend * 1.2, 0, 0.7)); if (rel > 500) tmp.lerp(cCima, clamp((rel - 500) / 400, 0, 0.8));
      col[k * 3] = tmp.r; col[k * 3 + 1] = tmp.g; col[k * 3 + 2] = tmp.b;
    }
    const idx = new Uint32Array((NX - 1) * (NY - 1) * 6); let o = 0;
    for (let i = 0; i < NY - 1; i++) for (let j = 0; j < NX - 1; j++) { const a = i * NX + j, b = a + 1, c = a + NX, d = c + 1; idx.set([a, b, c, b, d, c], o); o += 6; }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    g.setIndex(new THREE.BufferAttribute(idx, 1)); g.computeVertexNormals();
    const m = new THREE.Mesh(g, arcilla(0xffffff, { vc: true, huella: 0.5 })); m.receiveShadow = true; m.castShadow = true; esc.add(m);
  }
  const cinta = (pts, ancho, dz) => {
    const Pp = [], I = [];
    for (let k = 0; k < pts.length; k++) {
      const a = pts[Math.max(0, k - 1)], b = pts[Math.min(pts.length - 1, k + 1)];
      let dx = b[0] - a[0], dy = b[1] - a[1]; const l = Math.hypot(dx, dy) || 1; dx /= l; dy /= l;
      const [x, y] = pts[k], nx = -dy * ancho / 2, ny = dx * ancho / 2;
      for (const s of [-1, 1]) { const X = x + nx * s, Y = y + ny * s; Pp.push(X / U, alt(X, Y) + dz, -Y / U); }
      if (k) { const q = (k - 1) * 2; I.push(q, q + 2, q + 1, q + 1, q + 2, q + 3); }
    }
    return [Pp, I];
  };
  const juntar = (lista, mat) => {
    const Pp = [], I = []; let off = 0;
    for (const [p, i] of lista) { Pp.push(...p); for (const v of i) I.push(v + off); off += p.length / 3; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(Pp, 3)); g.setIndex(I); g.computeVertexNormals();
    const m = new THREE.Mesh(g, mat); m.receiveShadow = true; esc.add(m); return m;
  };
  juntar(V.calles.filter(c => c.r !== 'MEX 54').map(c => cinta(c.p, Math.max(7, c.a) * 1.2, 0.12)), arcilla(0xf3e6cf, { huella: 0.2 }));
  juntar(V.rios.map(r => cinta(r.p, r.t === 'river' ? 45 : 14, 0.1)), arcilla(0x5d9fd6, { rug: 0.35, huella: 0.25 }));
  {
    const n = V.casas.length, box = new THREE.BoxGeometry(1, 1, 1); box.translate(0, 0.5, 0);
    const im = new THREE.InstancedMesh(box, arcilla(0xffffff, { huella: 0.25 }), n);
    const pal = [0xc9694f, 0xe9d9bd, 0xd8a77d, 0xe8b3a8, 0xa8c49b, 0xf3ece0, 0xb85a43];
    const r = azar(3), m4 = new THREE.Matrix4(), qq = new THREE.Quaternion(), c = new THREE.Color();
    V.casas.forEach(([x, y, ang, fr, pr, al], k) => {
      qq.setFromAxisAngle(V3(0, 1, 0), ang);
      m4.compose(V3(x / U, alt(x, y) - 0.05, -y / U), qq, V3(fr / U * 1.1, al / U * EX + 0.05, pr / U * 1.1));
      im.setMatrixAt(k, m4); im.setColorAt(k, c.setHex(pal[Math.floor(r() * pal.length)]));
    });
    im.castShadow = im.receiveShadow = true; esc.add(im);
  }
  // ---- la 54: cinta que se «dibuja» hasta el km que se pida
  const R = V.ruta, kmFin = R[R.length - 1][2];
  const ruta = juntar([cinta(R.map(p => [p[0], p[1]]), 30, 0.32)], arcilla(0xe8562a, { emis: 0x4a1000, huella: 0.2, sheen: 0.7 }));
  ruta.castShadow = false;
  const progreso = km => { let s = 0; while (s < R.length - 1 && R[s + 1][2] <= km) s++; ruta.geometry.setDrawRange(0, s * 6); ruta.visible = s > 0; };
  const enKm = (km, dz = 0) => {
    let i = 0; while (i < R.length - 2 && R[i + 1][2] < km) i++;
    const a = R[i], b = R[i + 1], f = clamp((km - a[2]) / Math.max(1e-6, b[2] - a[2]), 0, 1);
    const x = lerp(a[0], b[0], f), y = lerp(a[1], b[1], f); return aEsc(x, y, dz);
  };
  // ---- topes (ILUSTRATIVOS): el bulto atravesado en la carretera (exagerado ×3) + un alfiler que brinca
  const T = V.topes, nT = T.length;
  const bultoG = new THREE.BoxGeometry(1, 1, 1); bultoG.translate(0, 0.5, 0);
  const bultos = new THREE.InstancedMesh(bultoG, arcilla(0xffffff, { map: texFranjas(), huella: 0.2 }), nT);
  const palito = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.12, 0.12, 1, 8).translate(0, 0.5, 0), arcilla(0x3a2a22), nT);
  const bola = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 20, 14), arcilla(0xf2c21b, { emis: 0x3a2a00, sheen: 0.8 }), nT);
  for (const m of [bultos, palito, bola]) { m.castShadow = true; m.frustumCulled = false; esc.add(m); }
  const m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), s4 = V3(), Y = V3(0, 1, 0);
  const topes = T.map(([km, x, y, h]) => ({ km, p: aEsc(x, y, 0.2), q: new THREE.Quaternion().setFromAxisAngle(Y, h) }));
  // e en [0, 1+]: 0 = escondido; la escala sigue a e (con rebote si e pasa de 1)
  const ponerTope = (k, e, alfiler = 1, alto = 9) => {
    const t = topes[k], s = Math.max(0.0001, e);
    m4.compose(t.p, t.q, s4.set(0.9 * s, 0.32 * s, 4.2 * s)); bultos.setMatrixAt(k, m4);
    const a = Math.max(0.0001, s * alfiler);
    m4.compose(t.p, q4.identity(), s4.set(a, alto * a, a)); palito.setMatrixAt(k, m4);
    m4.compose(t.p.clone().add(V3(0, alto * a, 0)), q4, s4.set(2.4 * a, 2.4 * a, 2.4 * a)); bola.setMatrixAt(k, m4);
  };
  const listoTopes = () => { bultos.instanceMatrix.needsUpdate = palito.instanceMatrix.needsUpdate = bola.instanceMatrix.needsUpdate = true; };
  for (let k = 0; k < nT; k++) ponerTope(k, 0); listoTopes();

  const hemi = new THREE.HemisphereLight(0xdfeeff, 0x9b7b5c, 1.1); esc.add(hemi);
  const sol = new THREE.DirectionalLight(0xfff0d8, 2.6); sol.castShadow = true; sol.shadow.mapSize.set(4096, 4096);
  Object.assign(sol.shadow.camera, { left: -320, right: 320, top: 320, bottom: -320, near: 10, far: 1600 }); sol.shadow.bias = -0.0008;
  esc.add(sol, sol.target);
  const apuntarSol = (mira) => { sol.target.position.copy(mira); sol.position.copy(mira).add(V3(-300, 260, 160)); };
  const cam = new THREE.PerspectiveCamera(42, 1, 0.5, 6000);
  const lugares = Object.fromEntries(Object.entries(V.lugares).map(([n, [x, y, , km]]) => [n, { p: aEsc(x, y, 0), km }]));
  return { esc, cam, sol, hemi, alt, aEsc, enKm, progreso, kmFin, topes, ponerTope, listoTopes, apuntarSol, lugares, ruta };
}

// =================================================================== perfiles de los reductores (m)
// d = distancia (m) del centro del reductor, a lo largo de la carretera; x = posición lateral de la llanta (m)
export const PERFIL = {
  tope: d => Math.abs(d) < 0.55 ? 0.14 * 0.5 * (1 + Math.cos(Math.PI * d / 0.55)) : 0,                   // tope «de pueblo»: 14 cm, 1.1 m
  gris: d => Math.abs(d) < 0.45 ? 0.17 * 0.5 * (1 + Math.cos(Math.PI * d / 0.45)) : 0,                   // sin pintar y más alto
  meseta: d => { const a = Math.abs(d); return a < 1.9 ? 0.12 : a < 3.2 ? 0.12 * (3.2 - a) / 1.3 : 0; },  // paso peatonal elevado
  // cojines (ITE 2018): uno en el centro de cada carril (±1.8 m), 1.6 m de ancho: el carro (vía 1.58 m) lo pisa, la ambulancia (1.94 m) pasa entre las llantas
  cojin: (d, x) => Math.abs(Math.abs(x) - 1.8) < 0.8 && Math.abs(d) < 1.2 ? 0.075 * 0.5 * (1 + Math.cos(Math.PI * d / 1.2)) : 0,
  cojin1: d => Math.abs(d) < 1.2 ? 0.075 * 0.5 * (1 + Math.cos(Math.PI * d / 1.2)) : 0,
};

// =================================================================== la carretera de cerca (1 unidad = 1 m; avanza hacia -z)
export function crearCarretera(arcilla, o = {}) {
  const huecos = o.huecos || [];   // [[lado, zArriba, zAbajo]] sin casas (la escuela)
  const esc = new THREE.Scene();
  const cielo = (a, b, c) => lienzo(16, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, a); gr.addColorStop(0.6, b); gr.addColorStop(1, c); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const cielos = { dia: cielo('#8fb4dc', '#cfe2ef', '#f3e3c8'), tarde: cielo('#5b6fa8', '#e59a6b', '#f7c98a'), noche: cielo('#141a33', '#2c3560', '#5a5070') };
  esc.background = cielos.dia;
  esc.fog = new THREE.Fog(0xe4e6e2, 60, 260);
  const caja = (w, h, d, mat, x, y, z, p = esc) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; p.add(m); return m; };
  const Z0 = 40, Z1 = -520, LZ = Z0 - Z1, ZC = (Z0 + Z1) / 2;
  // asfalto con grano
  const texAsf = lienzo(256, 256, (g, w, h) => { g.fillStyle = '#4b4a4f'; g.fillRect(0, 0, w, h); const r = azar(2); for (let k = 0; k < 2600; k++) { g.fillStyle = `hsl(240,4%,${22 + r() * 22}%)`; g.fillRect(r() * w, r() * h, 2, 2); } });
  texAsf.repeat.set(2, LZ / 6);
  caja(7.6, 0.1, LZ, arcilla(0xffffff, { map: texAsf, huella: 0.5, rug: 0.8 }), 0, -0.05, ZC);
  caja(60, 0.1, LZ + 120, arcilla(0xb89a6e, { huella: 0.8 }), 0, -0.16, ZC);   // tierra detrás de las casas y en los lotes vacíos
  // rayas: centro amarilla discontinua, orillas blancas
  const raya = (x, color, cont) => {
    if (cont) { caja(0.12, 0.012, LZ, arcilla(color, { huella: 0.1 }), x, 0.006, ZC); return; }
    const n = Math.floor(LZ / 10), im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.13, 0.012, 4), arcilla(color, { huella: 0.1 }), n);
    for (let k = 0; k < n; k++) im.setMatrixAt(k, new THREE.Matrix4().makeTranslation(x, 0.006, Z0 - 3 - k * 10)); im.receiveShadow = true; esc.add(im);
  };
  raya(0, 0xf2c21b, false); raya(-3.55, 0xf4f1ea, true); raya(3.55, 0xf4f1ea, true);
  // banquetas, guarniciones, casas de los dos lados
  const banq = arcilla(0xd9d2c4, { huella: 0.4 }), guar = arcilla(0xb9b2a6);
  for (const s of [-1, 1]) { caja(0.2, 0.2, LZ, guar, s * 3.9, 0.1, ZC); caja(2.2, 0.16, LZ, banq, s * 5.1, 0.08, ZC); }
  const cols = [0xe8a6a0, 0xf2ece1, 0xd98b5f, 0xf0d9a8, 0xc8d8c4, 0xe7c3c9, 0x9fc4d8, 0xf2c98a];
  const r = azar(8);
  const fachadas = [];
  for (const s of [-1, 1]) {
    let z = Z0;
    while (z > Z1) {
      const w = 6 + r() * 6, h = 3.2 + r() * 2.8;
      if (huecos.some(([hs, a, b]) => hs === s && z - w < a && z > b)) { r(); r(); r(); z -= w; continue; }
      if (r() < 0.14) {                         // hueco: barda baja y un árbol
        caja(4, 1.4, w - 0.2, arcilla(0xe3d6c1), s * 8.4, 0.7, z - w / 2);
        const copa = new THREE.Mesh(new THREE.SphereGeometry(1.8 + r(), 18, 12), arcilla(0x5f8a3e)); copa.position.set(s * 8.6, 4.2, z - w / 2); copa.scale.y = 0.8; copa.castShadow = true; esc.add(copa);
        caja(0.3, 3, 0.3, arcilla(0x7a5a3e), s * 8.6, 1.5, z - w / 2);
      } else {
        const c = cols[Math.floor(r() * cols.length)];
        const f = caja(5, h, w - 0.12, arcilla(c), s * 8.7, h / 2, z - w / 2); fachadas.push(f);
        caja(5.2, 0.25, w + 0.05, arcilla(0xe9e3d8), s * 8.6, h + 0.1, z - w / 2);
        caja(0.1, 2.3, 1.2, arcilla(0x6e3b28), s * 6.18, 1.15, z - w / 2 + 1.2);
        caja(0.1, 1.1, 1.0, arcilla(0x3d4f63, { rug: 0.3 }), s * 6.18, 1.8, z - w / 2 - 1.4);
      }
      z -= w;
    }
  }
  // postes de luz con cables (lado izquierdo)
  {
    const pm = arcilla(0x9c9488), cm = arcilla(0x1e1e22, { rug: 0.45 });
    const zs = []; for (let z = Z0 - 5; z > Z1; z -= 38) zs.push(z);
    for (const z of zs) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.17, 8, 10), pm); p.position.set(-4.9, 4, z); p.castShadow = true; esc.add(p); caja(1.4, 0.1, 0.1, pm, -4.9, 7.4, z); }
    for (let k = 0; k < zs.length - 1; k++) for (const dx of [-0.5, 0.5]) {
      const pts = []; for (let i = 0; i <= 20; i++) { const u = i / 20; pts.push(V3(-4.9 + dx, 7.35 - Math.sin(u * Math.PI) * 0.6, lerp(zs[k], zs[k + 1], u))); }
      const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, 0.02, 5), cm); esc.add(m);
    }
  }
  // cerros del cañón al fondo
  {
    const r2 = azar(31);
    for (let k = 0; k < 14; k++) {
      const m = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 14), arcilla(k % 3 ? 0xb59a6a : 0x9aa86a, { huella: 0.8 }));
      // lejos de la carretera: el borde del cerro nunca entra a menos de 25 m del eje (antes tapaban la vista alta, 3-dic)
      const s = r2() < 0.5 ? -1 : 1, dx = r2() * 120, z = Z1 - 60 + r2() * 420; m.scale.set(60 + r2() * 60, 22 + r2() * 20, 70 + r2() * 60);   // bajos: lomas del cañón, no domos
      m.position.set(s * (m.scale.x + 25 + dx * 0.5), -10, z); esc.add(m);
    }
  }
  // ---- reductores
  const franjas = texFranjas(); franjas.repeat.set(1.5, 1);
  const matPint = arcilla(0xffffff, { map: franjas, huella: 0.3 }), matGris = arcilla(0xa59e92, { huella: 0.7 }), matMeseta = arcilla(0xffffff, { map: lienzo(512, 128, (g, w, h) => { g.fillStyle = '#b9b2a6'; g.fillRect(0, 0, w, h); g.fillStyle = '#f7f4ec'; for (let k = 0; k < 9; k++) g.fillRect(14 + k * 56, 0, 30, h); }), huella: 0.3 });
  const matCojin = arcilla(0xd94a2a, { huella: 0.3 });
  const red = [];          // {z, tipo, mesh}
  const geoPerfil = (f, ancho, largo, nx = 2, nz = 40, x0 = -ancho / 2) => {
    const Pp = [], UV = [], I = [];
    for (let i = 0; i <= nz; i++) for (let j = 0; j <= nx; j++) {
      const d = -largo / 2 + largo * i / nz, x = x0 + ancho * j / nx;
      Pp.push(x, f(d, x) + 0.004, d); UV.push(j / nx, i / nz);
    }
    for (let i = 0; i < nz; i++) for (let j = 0; j < nx; j++) { const a = i * (nx + 1) + j, b = a + 1, c = a + nx + 1, e = c + 1; I.push(a, c, b, b, c, e); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(Pp, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2)); g.setIndex(I); g.computeVertexNormals(); return g;
  };
  const ponerReductor = (z, tipo) => {
    let m;
    if (tipo === 'cojin') {
      m = new THREE.Group();
      for (const xc of [-1.8, 1.8]) { const c = new THREE.Mesh(geoPerfil(PERFIL.cojin1, 1.6, 2.4, 8, 30), matCojin); c.position.x = xc; c.castShadow = c.receiveShadow = true; m.add(c); }
    } else {
      m = new THREE.Mesh(geoPerfil(PERFIL[tipo], 7.5, tipo === 'meseta' ? 6.4 : 1.2, 24, 40), tipo === 'tope' ? matPint : tipo === 'gris' ? matGris : matMeseta);
      m.castShadow = m.receiveShadow = true;
    }
    m.position.z = z; esc.add(m); const o = { z, tipo, mesh: m, h: 1 }; red.push(o); return o;
  };
  // alto del piso bajo una llanta en (x, z)
  const piso = (x, z) => { let h = 0; for (const o of red) { const d = z - o.z; if (Math.abs(d) < 3.5 && o.mesh.visible) h = Math.max(h, (o.tipo === 'cojin' ? PERFIL.cojin(d, x) : PERFIL[o.tipo](d)) * o.h); } return h; };
  // ---- señales
  const texSenal = tipo => lienzo(512, 512, (g, w, h) => {
    g.clearRect(0, 0, w, h);
    if (tipo === 'SR9') {
      g.fillStyle = '#fbfbf7'; g.beginPath(); g.arc(w / 2, h / 2, 240, 0, 6.3); g.fill(); g.lineWidth = 44; g.strokeStyle = '#d0281e'; g.beginPath(); g.arc(w / 2, h / 2, 214, 0, 6.3); g.stroke();
      g.fillStyle = '#111'; g.font = '900 230px "Arial Black", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('30', w / 2, h / 2 + 10); return;
    }
    g.save(); g.translate(w / 2, h / 2); g.rotate(Math.PI / 4); g.fillStyle = '#111'; g.fillRect(-178, -178, 356, 356); g.fillStyle = '#f6c315'; g.fillRect(-166, -166, 332, 332); g.restore();
    g.fillStyle = '#111';
    if (tipo === 'SP41') { g.beginPath(); g.moveTo(110, 330); g.lineTo(190, 330); g.quadraticCurveTo(256, 190, 322, 330); g.lineTo(402, 330); g.lineTo(402, 350); g.lineTo(110, 350); g.closePath(); g.fill(); }
    else { for (const [x, s] of [[200, 1], [300, 0.8]]) { g.beginPath(); g.arc(x, 190, 30 * s, 0, 6.3); g.fill(); g.fillRect(x - 28 * s, 228, 56 * s, 90 * s); g.fillRect(x - 24 * s, 318, 18 * s, 70 * s); g.fillRect(x + 6 * s, 318, 18 * s, 70 * s); } }
  });
  const senal = (z, tipo, lado = 1) => {
    const g = new THREE.Group(); g.position.set(lado * 4.6, 0, z); esc.add(g);
    const p = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2.6, 10), arcilla(0x9c9c9c)); p.position.y = 1.3; p.castShadow = true; g.add(p);
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 1.0), new THREE.MeshLambertMaterial({ map: texSenal(tipo), transparent: true, alphaTest: 0.05, side: THREE.DoubleSide })); pl.position.y = 2.75; g.add(pl);
    return g;
  };
  // ---- escuela (para la solución)
  const escuela = (z, lado = 1) => {
    const g = new THREE.Group(); g.position.set(lado * 9.5, 0, z); esc.add(g);
    caja(6, 4.2, 18, arcilla(0xf1e6c8), 0, 2.1, 0, g); caja(6.3, 0.3, 18.4, arcilla(0xb85a43), 0, 4.35, 0, g);
    for (let k = -3; k <= 3; k++) caja(0.08, 1.1, 1.6, arcilla(0x3d4f63, { rug: 0.3 }), -lado * 3.03, 2.5, k * 2.4, g);
    const tex = lienzo(1024, 160, (c, w, h) => { c.fillStyle = '#2f6b3a'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff6e0'; c.font = '900 92px "Arial Black", sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ESCUELA PRIMARIA', w / 2, h / 2 + 4); });
    const letrero = new THREE.Mesh(new THREE.PlaneGeometry(7.5, 1.15), new THREE.MeshLambertMaterial({ map: tex })); letrero.position.set(-lado * 3.08, 3.6, 0); letrero.rotation.y = -lado * Math.PI / 2; g.add(letrero);
    return g;
  };
  // niños (cruzan en el paso elevado)
  const nino = (color) => {
    const g = new THREE.Group(); esc.add(g); g.visible = false;
    const piel = arcilla(0xc58a62), ropa = arcilla(color, { sheen: 0.6 }), pan = arcilla(0x2f3e5c);
    const cu = new THREE.Mesh(new THREE.CapsuleGeometry(0.17, 0.35, 6, 12), ropa); cu.position.y = 0.85; g.add(cu);
    const ca = new THREE.Mesh(new THREE.SphereGeometry(0.15, 16, 12), piel); ca.position.y = 1.28; g.add(ca);
    const pi = [-0.08, 0.08].map(x => { const p = new THREE.Mesh(new THREE.CapsuleGeometry(0.06, 0.38, 4, 8), pan); p.position.set(x, 0.33, 0); g.add(p); return p; });
    const mo = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.3, 0.14), arcilla(0xd94a2a)); mo.position.set(0, 0.9, 0.17); g.add(mo);
    g.traverse(o => { if (o.isMesh) o.castShadow = true; });
    return { g, pi };
  };
  const hemi = new THREE.HemisphereLight(0xd6e6ff, 0x8a6a52, 1.0); esc.add(hemi);
  const sol = new THREE.DirectionalLight(0xffeccc, 2.7);
  sol.castShadow = true; sol.shadow.mapSize.set(4096, 4096);
  Object.assign(sol.shadow.camera, { left: -28, right: 28, top: 28, bottom: -28, near: 1, far: 120 }); sol.shadow.bias = -0.0006; sol.shadow.normalBias = 0.02;
  esc.add(sol, sol.target);
  const apuntarSol = (mira) => { sol.target.position.copy(mira); sol.position.copy(mira).add(V3(-9, 27, 12)); };   // alto: las casas no sombrean el carril
  const cam = new THREE.PerspectiveCamera(50, 1, 0.1, 900);
  return { esc, cam, sol, hemi, cielos, caja, red, ponerReductor, piso, senal, escuela, nino, apuntarSol, fachadas };
}

// =================================================================== carro de plastilina (frente hacia -z)
export function crearCarro(arcilla, color = 0xd8452e, o = {}) {
  const L = o.largo || 4.1, ANCHO = 1.68, EJE_D = -1.3, EJE_T = 1.25, VIA = 0.79, RR = 0.31;
  const g = new THREE.Group();                       // posición en la carretera (x, 0, z)
  const cuerpo = new THREE.Group(); g.add(cuerpo);   // sube/baja y cabecea con la suspensión
  const forma = new THREE.Shape();
  forma.moveTo(-2.0, 0.36); forma.lineTo(1.95, 0.36); forma.quadraticCurveTo(2.12, 0.4, 2.1, 0.62); forma.quadraticCurveTo(2.08, 0.84, 1.9, 0.88);
  forma.lineTo(0.95, 0.96); forma.quadraticCurveTo(0.6, 1.2, 0.32, 1.36); forma.quadraticCurveTo(-0.3, 1.43, -0.98, 1.38);
  forma.quadraticCurveTo(-1.45, 1.2, -1.72, 0.98); forma.lineTo(-2.02, 0.94); forma.quadraticCurveTo(-2.14, 0.7, -2.0, 0.36);
  const geo = new THREE.ExtrudeGeometry(forma, { depth: ANCHO - 0.24, bevelEnabled: true, bevelThickness: 0.12, bevelSize: 0.1, bevelSegments: 4, curveSegments: 10 });
  geo.translate(0, 0, -(ANCHO - 0.24) / 2); geo.rotateY(Math.PI / 2);
  const matCuerpo = arcilla(color, { sheen: 0.7, rug: 0.5 });
  const carro = new THREE.Mesh(geo, matCuerpo); carro.castShadow = carro.receiveShadow = true; cuerpo.add(carro);
  const vidrioM = arcilla(0x2f4256, { rug: 0.25, sinHuella: true, sheen: 0.2, lados: THREE.DoubleSide });
  const vent = new THREE.Shape(); vent.moveTo(0.88, 0.98); vent.quadraticCurveTo(0.58, 1.18, 0.33, 1.3); vent.quadraticCurveTo(-0.3, 1.36, -0.95, 1.32); vent.quadraticCurveTo(-1.38, 1.17, -1.6, 0.99); vent.closePath();
  for (const s of [-1, 1]) { const v = new THREE.Mesh(new THREE.ShapeGeometry(vent).rotateY(Math.PI / 2), vidrioM); v.position.x = s * (ANCHO / 2 + 0.012); cuerpo.add(v); }
  // parabrisas y medallón
  const pb = new THREE.Mesh(new THREE.PlaneGeometry(ANCHO - 0.3, 0.62), vidrioM); pb.position.set(0, 1.17, -0.64); pb.rotation.x = -2.2; cuerpo.add(pb);
  const md = new THREE.Mesh(new THREE.PlaneGeometry(ANCHO - 0.3, 0.6), vidrioM); md.position.set(0, 1.18, 1.34); md.rotation.x = -0.75; cuerpo.add(md);
  // faros y calaveras
  const calaveras = [];
  for (const s of [-1, 1]) {
    const f = new THREE.Mesh(new THREE.SphereGeometry(0.12, 14, 10), arcilla(0xfff6d0, { emis: 0x403a20, sheen: 0.9 })); f.scale.set(1.3, 0.8, 0.5); f.position.set(s * 0.58, 0.74, -2.16); cuerpo.add(f);
    const c = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.14, 0.06), arcilla(0xb3201a, { emis: 0x200000 })); c.position.set(s * 0.58, 0.78, 2.12); cuerpo.add(c); calaveras.push(c);
  }
  // ---- rayos X: frenos, resortes (dentro de cada llanta)
  const ruedas = [], frenos = [], resortes = [];
  const llantaM = arcilla(0x2a2a2e, { rug: 0.75, huella: 0.6 }), rinM = arcilla(0xc9c9c9, { rug: 0.35 }), discoM = arcilla(0x8a8a8f, { emis: 0x000000, rug: 0.4 }), calM = arcilla(0xd02a1e);
  const resorteM = arcilla(0x3f7fd8, { sheen: 0.8, emis: 0x000000 });
  const helice = (() => { const pts = []; for (let k = 0; k <= 120; k++) { const a = k / 120 * Math.PI * 2 * 5; pts.push(V3(Math.cos(a) * 0.09, k / 120, Math.sin(a) * 0.09)); } return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 240, 0.018, 6); })();
  for (const [zEje, del] of [[EJE_D, true], [EJE_T, false]]) for (const s of [-1, 1]) {
    const w = new THREE.Group(); w.position.set(s * VIA, RR, zEje); g.add(w);
    const giro = new THREE.Group(); w.add(giro);
    const ll = new THREE.Mesh(new THREE.CylinderGeometry(RR, RR, 0.22, 28), llantaM); ll.rotation.z = Math.PI / 2; ll.castShadow = true; giro.add(ll);
    const ri = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.235, 14), rinM); ri.rotation.z = Math.PI / 2; giro.add(ri);
    for (let k = 0; k < 4; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.03, 0.05), rinM); b.position.x = s * 0.12; b.rotation.x = k * Math.PI / 4; giro.add(b); }
    const di = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.03, 24), discoM.clone()); di.rotation.z = Math.PI / 2; di.position.x = -s * 0.16; di.visible = false; w.add(di);
    const ca = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.16, 0.12), calM); ca.position.set(-s * 0.16, 0.13, del ? 0.08 : -0.08); ca.visible = false; w.add(ca);
    const re = new THREE.Mesh(helice, resorteM.clone()); re.position.set(-s * 0.2, 0.05, 0); re.visible = false; g.add(re);
    ruedas.push({ w, giro, s, zEje, del }); frenos.push({ di, ca }); resortes.push({ re, s, zEje });
  }
  g.traverse(m => { if (m.isMesh) m.castShadow = true; });
  // estado: carga sobre cada eje (resortes) y giro de ruedas
  const est = { z: 0, giro: 0 };
  const rayosX = (on) => {
    if (matCuerpo.transparent !== on) { matCuerpo.transparent = on; vidrioM.transparent = on; matCuerpo.needsUpdate = vidrioM.needsUpdate = true; }
    matCuerpo.opacity = on ? 0.22 : 1; matCuerpo.depthWrite = !on; vidrioM.opacity = on ? 0.15 : 1; carro.castShadow = !on;
    frenos.forEach(f => { f.di.visible = f.ca.visible = on; }); resortes.forEach(r => r.re.visible = on);
  };
  // pose: zDel = z del eje delantero... usamos el centro del carro; alturas de piso por llanta; heave/pitch del cuerpo
  const pose = ({ x = 0, z, giro = 0, hLl = [0, 0, 0, 0], heave = 0, pitch = 0, roll = 0, calor = 0, aplasta = 0, freno = 0, yaw = 0 }) => {
    g.position.set(x, 0, z); g.rotation.y = yaw;
    calaveras.forEach(c => c.material.emissive.setRGB(0.12 + freno * 1.4, freno * 0.08, 0));
    ruedas.forEach((r, i) => { r.w.position.y = RR + hLl[i]; r.giro.rotation.x = -giro / RR; r.w.scale.set(1, 1 - aplasta * (hLl[i] > 0.02 ? 0.12 : 0), 1); });
    cuerpo.position.y = heave; cuerpo.rotation.x = pitch; cuerpo.rotation.z = roll;
    frenos.forEach(f => f.di.material.emissive.setRGB(calor * 1.1, calor * 0.35, 0));
    resortes.forEach((r, i) => {
      const yb = RR + hLl[i], yt = 0.92 + heave + (r.zEje) * -Math.tan(pitch) * 0;  // tope del resorte pegado al cuerpo
      const top = 0.92 + heave - r.zEje * pitch;
      r.re.position.set(r.s * (VIA - 0.2), yb + 0.05, r.zEje); r.re.scale.set(1, Math.max(0.1, top - yb - 0.05), 1);
      r.re.material.emissive.setRGB(0, 0, 0);
    });
  };
  return { g, cuerpo, ruedas, rayosX, pose, EJE_D, EJE_T, VIA, RR, matCuerpo, resortes };
}

// =================================================================== ambulancia (frente hacia -z)
export function crearAmbulancia(arcilla) {
  const g = new THREE.Group(), cuerpo = new THREE.Group(); g.add(cuerpo);
  const EJE_D = -1.75, EJE_T = 1.9, VIA = 0.97, RR = 0.36;
  const forma = new THREE.Shape();
  forma.moveTo(-2.85, 0.42); forma.lineTo(2.75, 0.42); forma.quadraticCurveTo(2.95, 0.46, 2.93, 0.75); forma.lineTo(2.85, 1.15);
  forma.quadraticCurveTo(2.55, 1.85, 1.95, 2.0); forma.lineTo(1.6, 2.6); forma.lineTo(-2.85, 2.6); forma.closePath();
  const geo = new THREE.ExtrudeGeometry(forma, { depth: 1.86, bevelEnabled: true, bevelThickness: 0.1, bevelSize: 0.08, bevelSegments: 3, curveSegments: 8 });
  geo.translate(0, 0, -0.93); geo.rotateY(Math.PI / 2);
  const blanco = arcilla(0xf6f4ee, { sheen: 0.7, rug: 0.5 });
  const m = new THREE.Mesh(geo, blanco); m.castShadow = m.receiveShadow = true; cuerpo.add(m);
  const lado = lienzo(1200, 520, (c, w, h) => {
    c.clearRect(0, 0, w, h); c.fillStyle = '#d0281e'; c.fillRect(0, 250, w, 70);
    c.fillStyle = '#d0281e'; c.font = '900 120px "Arial Black", sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('AMBULANCIA', w * 0.47, 150);
    c.save(); c.translate(w * 0.47, 420); c.fillStyle = '#2a63c8'; for (let k = 0; k < 3; k++) { c.save(); c.rotate(k * Math.PI / 3); c.fillRect(-18, -60, 36, 120); c.restore(); } c.restore();
  });
  for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 2.25), new THREE.MeshLambertMaterial({ map: lado, transparent: true })); p.position.set(s * 1.06, 1.4, 0.2); p.rotation.y = s * Math.PI / 2; cuerpo.add(p); }
  const vidrioM = arcilla(0x2f4256, { rug: 0.25, sinHuella: true, lados: THREE.DoubleSide });
  const pb = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 0.72), vidrioM); pb.position.set(0, 1.55, -2.5); pb.rotation.x = -0.95; cuerpo.add(pb);
  const luces = [];
  for (const [x, c] of [[-0.45, 0xff2a1a], [0.45, 0x2a6aff]]) { const l = new THREE.Mesh(new THREE.BoxGeometry(0.75, 0.18, 0.32), arcilla(c, { emis: 0x000000, sheen: 0.9 })); l.position.set(x, 2.78, -1.2); cuerpo.add(l); luces.push(l); }
  const ruedas = [];
  const llantaM = arcilla(0x2a2a2e, { rug: 0.75, huella: 0.6 }), rinM = arcilla(0xc9c9c9, { rug: 0.35 });
  for (const zEje of [EJE_D, EJE_T]) for (const s of [-1, 1]) {
    const w = new THREE.Group(); w.position.set(s * VIA, RR, zEje); g.add(w); const giro = new THREE.Group(); w.add(giro);
    const ll = new THREE.Mesh(new THREE.CylinderGeometry(RR, RR, 0.26, 28), llantaM); ll.rotation.z = Math.PI / 2; giro.add(ll);
    const ri = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.27, 14), rinM); ri.rotation.z = Math.PI / 2; giro.add(ri);
    ruedas.push({ w, giro, s, zEje });
  }
  g.traverse(o => { if (o.isMesh) o.castShadow = true; });
  const pose = ({ x = 0, z, giro = 0, hLl = [0, 0, 0, 0], heave = 0, pitch = 0, roll = 0, t = 0, sirena = 1 }) => {
    g.position.set(x, 0, z);
    ruedas.forEach((r, i) => { r.w.position.y = RR + hLl[i]; r.giro.rotation.x = -giro / RR; });
    cuerpo.position.y = heave; cuerpo.rotation.x = pitch; cuerpo.rotation.z = roll;
    const f = Math.floor(t * 6) % 2;
    luces[0].material.emissive.setHex(sirena && f ? 0xff2a1a : 0x220000); luces[1].material.emissive.setHex(sirena && !f ? 0x2a6aff : 0x000022);
  };
  return { g, cuerpo, ruedas, pose, EJE_D, EJE_T, VIA, RR, luces };
}

// =================================================================== suspensión (resorte por eje; función del tiempo en paso())
// ent = alturas de piso [del-izq, del-der, tras-izq, tras-der]; devuelve heave, pitch, roll suavizados
export class Suspension {
  constructor(EJE_D, EJE_T, VIA, f = 1.6, z = 0.32) {
    this.D = EJE_D; this.T = EJE_T; this.V = VIA;
    this.h = [0, 0, 0, 0].map(() => ({ y: 0, v: 0 })); this.k = (2 * Math.PI * f) ** 2; this.c = 2 * z * 2 * Math.PI * f;
  }
  paso(ent, dt) {
    this.h.forEach((s, i) => { const a = this.k * (ent[i] - s.y) - this.c * s.v; s.v += a * dt; s.y += s.v * dt; });
  }
  fijar() { this.h.forEach(s => { s.y = 0; s.v = 0; }); }
  get estado() {
    const [a, b, c, d] = this.h.map(s => s.y);
    const del = (a + b) / 2, tra = (c + d) / 2, izq = (a + c) / 2, der = (b + d) / 2;
    return { heave: (del + tra) / 2 * 0.9, pitch: (del - tra) / (this.T - this.D) * 0.9, roll: (der - izq) / (2 * this.V) * 0.6 };
  }
}
