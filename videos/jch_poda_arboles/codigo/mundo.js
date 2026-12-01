// Mundo del reel «la poda de los árboles de Juchipila» (1-dic-2026): piezas reutilizables en arcilla.
//   huellas()/lienzo()/arcillaFab()  materiales de plastilina
//   crearValle(arcilla)              el valle REAL (Copernicus + OSM, datos de campana_dc_agua)
//   crearCalle(arcilla)              la banqueta del jardín con postes y cables
//   crearMajagua(esc, pos, sem, ...) majagua procedural con ESTADOS (pose): cortes, poda selectiva, tinte,
//                                    flores, rebrotes (chupones), secado, hongos, viento
// Todo es función pura del tiempo: pose() recibe el estado completo cada cuadro.
import * as THREE from 'three';
import { V3, azar, suave, salida, tramo, lerp, clamp, ruido1 } from './comun.js';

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

// =================================================================== el valle real
export function crearValle(arcilla) {
  const V = window.VALLE, N = V.n, MED = V.medio, ZC = V.zc, U = 10, EX = 1.6, Z = V.z;
  const alt = (x, y) => {
    const j = clamp((x + MED) / (2 * MED) * (N - 1), 0, N - 1.001), i = clamp((y + MED) / (2 * MED) * (N - 1), 0, N - 1.001);
    const j0 = Math.floor(j), i0 = Math.floor(i), fj = j - j0, fi = i - i0;
    const z = Z[i0 * N + j0] * (1 - fj) * (1 - fi) + Z[i0 * N + j0 + 1] * fj * (1 - fi) + Z[(i0 + 1) * N + j0] * (1 - fj) * fi + Z[(i0 + 1) * N + j0 + 1] * fj * fi;
    return (z - ZC) / U * EX;
  };
  const esc = new THREE.Scene();
  esc.background = new THREE.Color(0xcfe0ea);
  esc.fog = new THREE.Fog(0xd9e2e4, 380, 1300);
  {
    const pos = new Float32Array(N * N * 3), col = new Float32Array(N * N * 3), uv = new Float32Array(N * N * 2);
    const cBajo = new THREE.Color(0x9fb86f), cHuerta = new THREE.Color(0x7fa65a), cLadera = new THREE.Color(0xc9a46e), cCima = new THREE.Color(0xe6d2a8), tmp = new THREE.Color();
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
      const k = i * N + j, x = -MED + 2 * MED * j / (N - 1), y = -MED + 2 * MED * i / (N - 1), z = Z[k];
      pos[k * 3] = x / U; pos[k * 3 + 1] = (z - ZC) / U * EX; pos[k * 3 + 2] = -y / U;
      uv[k * 2] = j / (N - 1) * 40; uv[k * 2 + 1] = i / (N - 1) * 40;
      const rel = z - ZC;
      const zz = (a, b) => Z[clamp(i + a, 0, N - 1) * N + clamp(j + b, 0, N - 1)];
      const pend = Math.hypot(zz(0, 1) - zz(0, -1), zz(1, 0) - zz(-1, 0)) / 80;
      if (rel < 60) tmp.copy(cHuerta).lerp(cBajo, clamp(rel / 60, 0, 1)); else tmp.copy(cBajo).lerp(cLadera, clamp((rel - 60) / 260, 0, 1));
      tmp.lerp(cLadera, clamp(pend * 1.2, 0, 0.7)); if (rel > 500) tmp.lerp(cCima, clamp((rel - 500) / 400, 0, 0.8));
      col[k * 3] = tmp.r; col[k * 3 + 1] = tmp.g; col[k * 3 + 2] = tmp.b;
    }
    const idx = [];
    for (let i = 0; i < N - 1; i++) for (let j = 0; j < N - 1; j++) { const a = i * N + j, b = a + 1, c = a + N, d = c + 1; idx.push(a, b, c, b, d, c); }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    g.setIndex(idx); g.computeVertexNormals();
    const m = new THREE.Mesh(g, arcilla(0xffffff, { vc: true, huella: 0.5 })); m.receiveShadow = true; m.castShadow = true; esc.add(m);
  }
  const cinta = (pts, ancho, dz) => {
    const P = [], I = [];
    for (let k = 0; k < pts.length; k++) {
      const a = pts[Math.max(0, k - 1)], b = pts[Math.min(pts.length - 1, k + 1)];
      let dx = b[0] - a[0], dy = b[1] - a[1]; const l = Math.hypot(dx, dy) || 1; dx /= l; dy /= l;
      const [x, y] = pts[k], nx = -dy * ancho / 2, ny = dx * ancho / 2;
      for (const s of [-1, 1]) { const X = x + nx * s, Y = y + ny * s; P.push(X / U, alt(X, Y) + dz, -Y / U); }
      if (k) { const o = (k - 1) * 2; I.push(o, o + 2, o + 1, o + 1, o + 2, o + 3); }
    }
    return [P, I];
  };
  const juntar = (lista, mat) => {
    const P = [], I = []; let off = 0;
    for (const [p, i] of lista) { P.push(...p); I.push(...i.map(v => v + off)); off += p.length / 3; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals();
    const m = new THREE.Mesh(g, mat); m.receiveShadow = true; esc.add(m); return m;
  };
  juntar(V.calles.map(c => cinta(c.p, Math.max(7, c.a) * 1.2, 0.12)), arcilla(0xf3e6cf, { huella: 0.2 }));
  juntar(V.rios.map(r => cinta(r.p, r.t === 'river' ? 55 : 16, 0.1)), arcilla(0x5d9fd6, { rug: 0.35, huella: 0.25 }));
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
  const hemi = new THREE.HemisphereLight(0xdfeeff, 0x9b7b5c, 1.1); esc.add(hemi);
  const sol = new THREE.DirectionalLight(0xfff0d8, 2.6); sol.position.set(-300, 260, 160); sol.target.position.set(0, 0, 0);
  sol.castShadow = true; sol.shadow.mapSize.set(4096, 4096);
  Object.assign(sol.shadow.camera, { left: -260, right: 260, top: 260, bottom: -260, near: 10, far: 1200 }); sol.shadow.bias = -0.0008;
  esc.add(sol, sol.target);
  const cam = new THREE.PerspectiveCamera(42, 1, 0.5, 2500);
  return { esc, cam, sol, hemi, alt };
}

// =================================================================== la calle del jardín
export function crearCalle(arcilla) {
  const esc = new THREE.Scene();
  const cielo = (a, b, c) => lienzo(16, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, a); gr.addColorStop(0.65, b); gr.addColorStop(1, c); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const cielos = { dia: cielo('#8fb4dc', '#cfe2ef', '#f3e3c8'), tarde: cielo('#5b6fa8', '#e59a6b', '#f7c98a'), calor: cielo('#a9c3d8', '#efe6c8', '#f7d7a0') };
  esc.background = cielos.dia;
  esc.fog = new THREE.Fog(0xe4e6e2, 30, 95);
  const caja = (w, h, d, mat, x, y, z, p = esc) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; p.add(m); return m; };
  const LZ = 90, ZC = -18;
  const texBanq = lienzo(512, 512, (g, w, h) => {
    g.fillStyle = '#c98f80'; g.fillRect(0, 0, w, h); const r = azar(5);
    for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { g.fillStyle = `hsl(${8 + r() * 8},${32 + r() * 10}%,${60 + r() * 8}%)`; g.fillRect(x * 64 + 3, y * 64 + 3, 58, 58); }
  });
  texBanq.repeat.set(1.2, 18);
  caja(3.6, 0.16, LZ, arcilla(0xffffff, { map: texBanq, huella: 0.3 }), -0.5, 0.08, ZC);
  const texTact = lienzo(64, 64, (g, w, h) => { g.fillStyle = '#9a948c'; g.fillRect(0, 0, w, h); g.fillStyle = '#b8b2aa'; for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) g.fillRect(x * 16 + 3, y * 16 + 3, 10, 10); });
  texTact.repeat.set(1, 180);
  caja(0.4, 0.17, LZ, arcilla(0xffffff, { map: texTact, huella: 0.2 }), 0.9, 0.085, ZC);
  caja(0.22, 0.2, LZ, arcilla(0xcfcac2), 1.42, 0.1, ZC);
  const texEmp = lienzo(512, 512, (g, w, h) => {
    g.fillStyle = '#7d6a5c'; g.fillRect(0, 0, w, h); const r = azar(9);
    for (let k = 0; k < 900; k++) { const x = r() * w, y = r() * h, s = 9 + r() * 9; g.fillStyle = `hsl(${20 + r() * 15},${10 + r() * 12}%,${44 + r() * 18}%)`; g.beginPath(); g.ellipse(x, y, s, s * 0.8, r() * 3, 0, 6.3); g.fill(); }
  });
  texEmp.repeat.set(2, 24);
  caja(9, 0.05, LZ, arcilla(0xffffff, { map: texEmp, huella: 0.6 }), 6.0, 0.0, ZC);
  const texPasto = lienzo(256, 256, (g, w, h) => { g.fillStyle = '#7da34e'; g.fillRect(0, 0, w, h); const r = azar(4); for (let k = 0; k < 2500; k++) { g.fillStyle = `hsl(${80 + r() * 25},${40 + r() * 20}%,${35 + r() * 20}%)`; g.fillRect(r() * w, r() * h, 2, 5); } });
  texPasto.repeat.set(6, 30);
  caja(14, 0.1, LZ, arcilla(0xffffff, { map: texPasto, huella: 0.5 }), -9.3, 0.05, ZC);
  const fierro = arcilla(0x24483a, { rug: 0.5 }), negro = arcilla(0x1e1e22, { rug: 0.45 });
  const banca = (x, z, rot) => { const b = new THREE.Group(); b.position.set(x, 0, z); b.rotation.y = rot; esc.add(b);
    for (let k = 0; k < 4; k++) caja(1.6, 0.05, 0.09, fierro, 0, 0.45, -0.18 + k * 0.12, b);
    for (let k = 0; k < 3; k++) caja(1.6, 0.08, 0.04, fierro, 0, 0.62 + k * 0.13, -0.26, b);
    for (const sx of [-0.7, 0.7]) caja(0.06, 0.45, 0.5, negro, sx, 0.22, -0.05, b); };
  banca(-3.6, -9, Math.PI / 2); banca(-3.6, -16, Math.PI / 2); banca(-3.6, -28, Math.PI / 2);
  const farol = (x, z) => { const f = new THREE.Group(); f.position.set(x, 0, z); esc.add(f);
    const p = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.1, 3.4, 12), negro); p.position.y = 1.7; p.castShadow = true; f.add(p);
    const l = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.12, 0.45, 8), arcilla(0xfff0c4, { sheen: 0.8 })); l.position.y = 3.6; f.add(l);
    const t = new THREE.Mesh(new THREE.ConeGeometry(0.28, 0.25, 8), negro); t.position.y = 3.95; f.add(t); };
  farol(-2.6, -4); farol(-2.6, -20); farol(-2.6, -36);
  const verde = arcilla(0x4f7a3a), r0 = azar(21);
  for (let k = 0; k < 16; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.5 + r0() * 0.4, 18, 12), verde); m.position.set(-5 - r0() * 6, 0.35, 4 - r0() * 50); m.scale.y = 0.75; m.castShadow = true; esc.add(m); }
  {
    const cols = [0xe8a6a0, 0xf2ece1, 0xd98b5f, 0xf0d9a8, 0xc8d8c4, 0xe7c3c9]; let z = 20; const r = azar(8);
    while (z > -64) {
      const w = 6 + r() * 5, h = 3.4 + r() * 2.4, c = cols[Math.floor(r() * cols.length)];
      caja(5, h, w - 0.1, arcilla(c), 13.2, h / 2, z - w / 2);
      caja(5.2, 0.25, w + 0.1, arcilla(0xe9e3d8), 13.1, h + 0.1, z - w / 2);
      caja(0.1, 2.3, 1.2, arcilla(0x6e3b28), 10.68, 1.15, z - w / 2 + 1.2);
      caja(0.1, 1.1, 1.0, arcilla(0x3d4f63, { rug: 0.3 }), 10.68, 1.8, z - w / 2 - 1.3);
      z -= w;
    }
  }
  {
    const g = new THREE.Group(); g.position.set(3.0, 0, -13.5); esc.add(g);
    const bl = arcilla(0xf4f2ee, { sheen: 0.7 }), vid = arcilla(0x34485e, { rug: 0.25, sinHuella: true });
    caja(1.75, 0.7, 4.3, bl, 0, 0.6, 0, g);
    caja(1.55, 0.55, 2.1, vid, 0, 1.2, 0.2, g); caja(1.45, 0.08, 1.9, bl, 0, 1.5, 0.2, g);
    for (const [x, z] of [[-0.85, 1.35], [0.85, 1.35], [-0.85, -1.35], [0.85, -1.35]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.33, 0.33, 0.25, 18), negro); w.rotation.z = Math.PI / 2; w.position.set(x, 0.33, z); w.castShadow = true; g.add(w); }
  }
  // postes y cables (cables con material propio: brillan en la escena de los cables)
  const cableM = arcilla(0x1e1e22, { rug: 0.45 });
  const cables = [];
  {
    const pm = arcilla(0x9c9488), zs = [8, -22, -52];
    for (const z of zs) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.18, 8, 12), pm); p.position.set(-1.9, 4, z); p.castShadow = true; esc.add(p);
      caja(1.6, 0.12, 0.12, pm, -1.9, 7.4, z); }
    for (let s = 0; s < zs.length - 1; s++) for (const dx of [-0.6, 0, 0.6]) {
      const pts = []; for (let k = 0; k <= 40; k++) { const u = k / 40, z = lerp(zs[s], zs[s + 1], u); pts.push(V3(-1.9 + dx, 7.35 - Math.sin(u * Math.PI) * 0.7, z)); }
      const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 60, 0.024, 6), cableM); m.castShadow = true; esc.add(m);
      cables.push({ dx, z0: zs[s], z1: zs[s + 1] });
    }
  }
  // altura del cable en (x, z): para saber qué ramas lo tocan
  const cableY = z => { for (const c of cables) if (z <= c.z0 && z >= c.z1) { const u = (c.z0 - z) / (c.z0 - c.z1); return 7.35 - Math.sin(u * Math.PI) * 0.7; } return 7.35; };
  const hemi = new THREE.HemisphereLight(0xd6e6ff, 0x8a6a52, 1.0); esc.add(hemi);
  const sol = new THREE.DirectionalLight(0xffeccc, 2.7);
  sol.castShadow = true; sol.shadow.mapSize.set(4096, 4096);
  Object.assign(sol.shadow.camera, { left: -24, right: 24, top: 24, bottom: -24, near: 1, far: 90 }); sol.shadow.bias = -0.0006; sol.shadow.normalBias = 0.02;
  esc.add(sol, sol.target);
  const cam = new THREE.PerspectiveCamera(52, 1, 0.1, 220);
  return { esc, cam, sol, hemi, cielos, cableM, cableY, caja, negro };
}

// =================================================================== la majagua
const geoHoja = (() => {
  const s = new THREE.Shape();
  s.moveTo(0, 0); s.bezierCurveTo(-0.15, 0.12, -0.55, 0.12, -0.5, 0.5); s.bezierCurveTo(-0.45, 0.82, -0.12, 0.95, 0, 1.12);
  s.bezierCurveTo(0.12, 0.95, 0.45, 0.82, 0.5, 0.5); s.bezierCurveTo(0.55, 0.12, 0.15, 0.12, 0, 0);
  const g = new THREE.ShapeGeometry(s, 8); const p = g.attributes.position;
  for (let k = 0; k < p.count; k++) { const x = p.getX(k), y = p.getY(k); p.setZ(k, -0.18 * x * x - 0.05 * (y - 0.5) * (y - 0.5)); }
  g.computeVertexNormals(); return g;
})();
export { geoHoja };
export const COL_FLOR = [0xf5c518, 0xf29a1c, 0xe0571d, 0xc22a2a, 0x8e1b33].map(c => new THREE.Color(c));

// hongo de repisa (repisa semicircular de arcilla)
export function hongoRepisa(arcilla, r = 0.12) {
  const g = new THREE.SphereGeometry(r, 16, 8, 0, Math.PI, 0, Math.PI / 2); g.scale(1, 0.45, 1);
  const m = new THREE.Mesh(g, arcilla(0xc9925a, { huella: 0.5 }));
  const borde = new THREE.Mesh(new THREE.TorusGeometry(r * 0.98, r * 0.09, 6, 16, Math.PI), arcilla(0xf1d9a8)); borde.rotation.x = Math.PI / 2; m.add(borde);
  m.castShadow = true; return m;
}

export function crearMajagua(esc, pos, sem, arcilla, o = {}) {
  const NH = o.hojas ?? 88, NF = o.flores ?? 4;
  const corteza = arcilla(0x8a7466, { huella: 0.6 }), madera = arcilla(0xf1dcae, { huella: 0.4 });
  const hojaM = arcilla(0xffffff, { lados: THREE.DoubleSide, huella: 0.25, sheen: 0.3, rug: 0.5 });
  const R = azar(sem);
  const arbol = new THREE.Group(); arbol.position.copy(pos); arbol.rotation.y = o.giro || 0; esc.add(arbol);
  const rama = (padre, a, b, r0, r1, org) => {
    const d = new THREE.Vector3().subVectors(b, a), L = d.length();
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, L, 12, 1), corteza); m.position.addVectors(a, b).multiplyScalar(0.5).sub(org);
    m.quaternion.setFromUnitVectors(V3(0, 1, 0), d.normalize()); m.castShadow = m.receiveShadow = true; padre.add(m);
    const nudo = new THREE.Mesh(new THREE.SphereGeometry(r1 * 1.05, 10, 8), corteza); nudo.position.copy(b).sub(org); nudo.castShadow = true; padre.add(nudo);
    return m;
  };
  const tronco = V3(0.05, 1.9, 0.0);
  rama(arbol, V3(0, -0.1, 0), tronco, 0.2, 0.15, V3());
  const caj = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 0.06, 20), arcilla(0x6b4a36)); caj.position.y = 0.17; arbol.add(caj);
  const brazos = [], ramitas = [], flores = [];
  const avisoM = new THREE.MeshBasicMaterial({ color: 0xff2a1a, transparent: true, opacity: 0, depthTest: false });
  for (let k = 0; k < 4; k++) {
    const az = k * Math.PI / 2 + 1.05 + (R() - 0.5) * 0.3, el = 0.85 + R() * 0.25;
    const dir = V3(Math.cos(az) * Math.cos(el), Math.sin(el), Math.sin(az) * Math.cos(el));
    const L = 2.1 + R() * 0.4;
    const C = tronco.clone().addScaledVector(dir, L * 0.42);
    const F = tronco.clone().addScaledVector(dir, L);
    rama(arbol, tronco, C, 0.13, 0.11, V3());
    const disco = new THREE.Mesh(new THREE.CylinderGeometry(0.108, 0.108, 0.02, 16), madera);
    disco.position.copy(C); disco.quaternion.setFromUnitVectors(V3(0, 1, 0), dir); disco.visible = false; arbol.add(disco);
    const aviso = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.025, 8, 28), avisoM.clone()); aviso.position.copy(C);
    aviso.quaternion.setFromUnitVectors(V3(0, 0, 1), dir); aviso.renderOrder = 5; arbol.add(aviso);
    const g = new THREE.Group(); g.position.copy(C); arbol.add(g);
    rama(g, C, F, 0.11, 0.075, C);
    for (let b = 0; b < 3; b++) {
      const az2 = az + (b - 1) * 0.75 + (R() - 0.5) * 0.3, el2 = 0.45 + R() * 0.45;
      const d2 = V3(Math.cos(az2) * Math.cos(el2), Math.sin(el2), Math.sin(az2) * Math.cos(el2));
      const B = F.clone().addScaledVector(d2, 1.4 + R() * 0.6);
      rama(g, F, B, 0.07, 0.04, C);
      for (let t = 0; t < 3; t++) {
        const az3 = az2 + (t - 1) * 0.7 + (R() - 0.5) * 0.4, el3 = 0.2 + R() * 0.7;
        const d3 = V3(Math.cos(az3) * Math.cos(el3), Math.sin(el3), Math.sin(az3) * Math.cos(el3));
        const P = B.clone().addScaledVector(d3, 0.8 + R() * 0.5);
        const rg = new THREE.Group(); rg.position.copy(B).sub(C); g.add(rg);       // ramita = grupo propio (poda selectiva)
        rama(rg, B, P, 0.04, 0.018, B);
        const hojas = [];
        for (let h = 0; h < NH; h++) {
          const u = R(), v = R(); const th = u * 6.283, ph = Math.acos(1 - 2 * v * 0.9);
          const off = V3(Math.sin(ph) * Math.cos(th), Math.cos(ph) * 0.8, Math.sin(ph) * Math.sin(th)).multiplyScalar(0.45 + Math.sqrt(R()) * 0.85);
          const p = P.clone().add(off).addScaledVector(d3, -0.2);
          const n = off.clone().normalize().multiplyScalar(0.6).add(V3(0, 0.8, 0)).add(V3(R() - 0.5, R() - 0.5, R() - 0.5).multiplyScalar(0.9)).normalize();
          const qh = new THREE.Quaternion().setFromUnitVectors(V3(0, 0, 1), n);
          qh.multiply(new THREE.Quaternion().setFromAxisAngle(V3(0, 0, 1), R() * 6.283));
          const sc = 0.2 + R() * 0.09;
          const col = new THREE.Color().setHSL(0.27 + R() * 0.05, 0.42 + R() * 0.15, 0.22 + R() * 0.12);
          hojas.push({ p: p.clone().sub(B), q: qh, sc, col, yMundo: p.y });
        }
        const im = new THREE.InstancedMesh(geoHoja, hojaM, hojas.length);
        const m4 = new THREE.Matrix4();
        hojas.forEach((hh, i) => { m4.compose(hh.p, hh.q, V3(hh.sc, hh.sc, hh.sc)); im.setMatrixAt(i, m4); im.setColorAt(i, hh.col); });
        im.castShadow = im.receiveShadow = true; rg.add(im);
        const rm = { g: rg, brazo: k, B: B.clone(), P: P.clone(), C: C.clone(), d3, im, hojas, flores: [], base: rg.position.clone() };
        for (let f = 0; f < NF; f++) {
          const oo = V3(R() - 0.5, 0.55 + R() * 0.6, R() - 0.5).add(d3.clone().multiplyScalar(0.6)).normalize();
          const fp = P.clone().addScaledVector(oo, 0.5 + R() * 0.5);
          const fl = { g: rg, p: fp.sub(B), n: oo, fase: R(), t0: R(), rm };
          flores.push(fl); rm.flores.push(fl);
        }
        ramitas.push(rm);
      }
    }
    brazos.push({ g, C, dir, az, el, disco, aviso });
  }
  // flores: botón → flor (copa de 5 pétalos simplificada)
  const geoBoton = new THREE.SphereGeometry(0.07, 12, 10); geoBoton.scale(1, 1.6, 1);
  const geoFlor = (() => { const g = new THREE.CylinderGeometry(0.19, 0.035, 0.14, 10, 1, true); g.translate(0, 0.07, 0); return g; })();
  const matFlor = COL_FLOR.map(c => arcilla(c.getHex(), { lados: THREE.DoubleSide, huella: 0.2, sheen: 0.6 }));
  const matBoton = arcilla(0xb9d36a, { huella: 0.2 }), matCen = arcilla(0x5a1420);
  for (const f of flores) {
    f.mb = new THREE.Mesh(geoBoton, matBoton);
    f.mf = new THREE.Mesh(geoFlor, matFlor[Math.min(4, Math.floor(f.fase * 5))]);
    const cen = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.02, 0.02, 8), matCen); cen.position.y = 0.02; f.mf.add(cen);
    const est = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.016, 0.19, 6), arcilla(0xe8c25a)); est.position.y = 0.11; f.mf.add(est);
    for (const m of [f.mb, f.mf]) { m.position.copy(f.p); m.quaternion.setFromUnitVectors(V3(0, 1, 0), f.n); m.castShadow = true; f.g.add(m); }
  }
  // aserrín por brazo
  const aserrin = brazos.map((br, i) => { const g = new THREE.Group(); arbol.add(g); const r = azar(5 + i);
    for (let k = 0; k < 26; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.02 + r() * 0.02, 6, 5), madera); m.userData.v = V3(r() - 0.5, r() * 0.8 + 0.2, r() - 0.5).multiplyScalar(2.5); g.add(m); }
    g.visible = false; return g; });

  // ---------- rebrotes (chupones): 9 por muñón, delgados, casi verticales, con hojitas en la mitad de arriba
  const brotes = [], NB = 9, HB = 12;
  const broteM = arcilla(0x7d8a4a, { huella: 0.3 });
  const geoBrote = new THREE.CylinderGeometry(0.008, 0.02, 1, 6, 1); geoBrote.translate(0, 0.5, 0);
  brazos.forEach((br, k) => {
    const lado1 = new THREE.Vector3().crossVectors(br.dir, V3(0, 1, 0)).normalize(), lado2 = new THREE.Vector3().crossVectors(br.dir, lado1).normalize();
    for (let i = 0; i < NB; i++) {
      const a = i / NB * 6.283 + R() * 0.5;
      const base = br.C.clone().addScaledVector(lado1, Math.cos(a) * 0.085).addScaledVector(lado2, Math.sin(a) * 0.085).addScaledVector(br.dir, -0.02);
      const d = V3(0, 1, 0).addScaledVector(br.dir, 0.35).add(V3(R() - 0.5, 0, R() - 0.5).multiplyScalar(0.5)).normalize();
      const m = new THREE.Mesh(geoBrote, broteM); m.castShadow = true; m.visible = false; arbol.add(m);
      brotes.push({ m, base, d, L: 1.5 + R() * 1.3, ret: R() * 0.35, fase: R() * 6.28, brazo: k, hojas: Array.from({ length: HB }, () => ({ u: 0.35 + R() * 0.65, a: R() * 6.28, r: 0.06 + R() * 0.1, sc: 0.13 + R() * 0.07, gi: R() * 6.28 })) });
    }
  });
  const imBrote = new THREE.InstancedMesh(geoHoja, hojaM, brotes.length * HB); imBrote.castShadow = true; arbol.add(imBrote);
  const colBrote = new THREE.Color(0x6f9a3a), colSeca = new THREE.Color(0x9a7a4a);
  // hongos en el tronco (al morir)
  const hongos = [V3(0.16, 0.9, 0.05), V3(-0.12, 1.3, 0.12), V3(0.1, 1.6, -0.14), V3(-0.15, 0.6, -0.08)].map((p, i) => {
    const h = hongoRepisa(arcilla, 0.11 + i * 0.015); h.position.copy(p); h.rotation.y = Math.atan2(p.x, p.z); h.visible = false; arbol.add(h); return h;
  });

  const hojasTotales = ramitas.reduce((a, r) => a + r.hojas.length, 0);
  // orden de las hojas de arriba hacia abajo (para el tinte del «30 %»)
  const ordenAltura = [];
  ramitas.forEach((r, ri) => r.hojas.forEach((h, hi) => ordenAltura.push([h.yMundo, ri, hi])));
  ordenAltura.sort((a, b) => b[0] - a[0]);
  const rango = new Map(); ordenAltura.forEach(([, ri, hi], k) => rango.set(ri * 1000 + hi, k / ordenAltura.length));

  const corColor0 = corteza.color.clone(), gris = new THREE.Color(0x9a9690);
  const m4 = new THREE.Matrix4(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), tmpC = new THREE.Color(), rojo = new THREE.Color(0xd8322a), amar = new THREE.Color(0xffd23a);
  const est0 = {};
  const marcas = new Map(), quitar = new Map();
  let ultTinte = -1, ultMarca = '';

  const obj = {
    grupo: arbol, brazos, ramitas, flores, brotes, hojasTotales, corteza, hojaM,
    // ramitas que entran en la franja de los cables (las más cercanas)
    cercaDeCables(cableY, n = 3) {
      const lista = ramitas.map((r, i) => {
        const w = r.P.clone().applyMatrix4(arbol.matrixWorld);
        const dy = Math.abs(w.y + 0.7 - cableY(w.z)), dx = Math.max(0, w.x - (-1.3));
        return [dy + dx * 1.5, i];
      }).sort((a, b) => a[0] - b[0]);
      return lista.slice(0, n).map(x => x[1]);
    },
    pctHojas(ids) { return ids.reduce((a, i) => a + ramitas[i].hojas.length, 0) / hojasTotales; },
    // st: {corte:[e,e,e,e] (null = intacto), quitar:{idx:e}, marca:{idx:intensidad}, tinte:0..1, abre:0..1, colorFijo:indice|null,
    //      brotes:0..1, ciclo:k, secos:0..1, seco:0..1, hongos:0..1, viento:amp, t, roto:{i, e}, aviso:[a,a,a,a]}
    pose(st) {
      const t = st.t || 0;
      arbol.updateMatrixWorld();
      // cortes de brazos
      brazos.forEach((br, k) => {
        const e = st.corte ? st.corte[k] : null;
        br.aviso.material.opacity = st.aviso ? st.aviso[k] : 0; br.aviso.visible = br.aviso.material.opacity > 0.01;
        br.disco.visible = e != null && e > 0;
        const as = aserrin[k];
        if (e == null || e <= 0) { br.g.visible = true; br.g.position.copy(br.C); br.g.quaternion.identity(); as.visible = false; return; }
        br.g.visible = e < 3.5;
        const ee = Math.min(e, 2.2);
        const eje = new THREE.Vector3().crossVectors(br.dir, V3(0, 1, 0)).normalize();
        br.g.quaternion.setFromAxisAngle(eje, -(br.el + 0.25) * suave(tramo(ee, 0, 0.75)));
        const caida = Math.min(0.5 * 9.8 * Math.max(0, ee - 0.08) ** 2, br.C.y - 0.9);
        const fuera = V3(Math.cos(br.az), 0, Math.sin(br.az)).multiplyScalar(1.3 * suave(tramo(ee, 0, 0.7)));
        br.g.position.copy(br.C).add(fuera); br.g.position.y -= caida;
        as.visible = e < 1.2; as.position.copy(br.C);
        as.children.forEach(m => { const v = m.userData.v; m.position.set(v.x * e, v.y * e - 4.9 * e * e, v.z * e); if (m.position.y + br.C.y < 0.05) m.position.y = 0.05 - br.C.y; });
      });
      // poda selectiva (ramitas que caen solas)
      ramitas.forEach((r, i) => {
        const e = st.quitar && st.quitar[i] != null ? st.quitar[i] : null;
        let vx = 0, vz = 0;
        if (st.viento) { vx = ruido1(t * 0.9 + i * 0.37, 3) * st.viento * 0.05; vz = ruido1(t * 0.8 + i * 0.53, 4) * st.viento * 0.05; }
        if (e == null || e <= 0) { r.g.visible = true; r.g.position.copy(r.base); r.g.rotation.set(vx, 0, vz); return; }
        r.g.visible = e < 3;
        const ee = Math.min(e, 2);
        const caida = Math.min(0.5 * 9.8 * ee * ee, r.B.y + 0.6);
        r.g.position.copy(r.base); r.g.position.y -= caida; r.g.position.x += ee * 0.4 * Math.cos(brazos[r.brazo].az); r.g.position.z += ee * 0.4 * Math.sin(brazos[r.brazo].az);
        r.g.rotation.set(ee * 1.1, 0, ee * 0.7);
      });
      // tinte (de arriba abajo) y marcas por ramita
      const tinte = st.tinte || 0, mk = JSON.stringify(st.marca || {});
      if (Math.abs(tinte - ultTinte) > 1e-4 || mk !== ultMarca) {
        ramitas.forEach((r, ri) => {
          const mI = st.marca && st.marca[ri] ? st.marca[ri] : 0;
          r.hojas.forEach((h, hi) => {
            tmpC.copy(h.col);
            if (rango.get(ri * 1000 + hi) < tinte) tmpC.lerp(rojo, 0.78);
            if (mI) tmpC.lerp(mI > 0 ? rojo : amar, Math.abs(mI) * 0.8);
            r.im.setColorAt(hi, tmpC);
          });
          r.im.instanceColor.needsUpdate = true;
        });
        ultTinte = tinte; ultMarca = mk;
      }
      // flores
      const abre = st.abre ?? 1;
      for (const f of flores) {
        const a = suave(tramo(abre, f.t0 * 0.6, f.t0 * 0.6 + 0.4));
        f.mb.visible = a < 1 && abre > 0.001; f.mb.scale.setScalar(lerp(1, 0.4, a));
        f.mf.visible = a > 0; f.mf.scale.set(lerp(0.2, 1, a), lerp(0.3, 1, a), lerp(0.2, 1, a));
      }
      // rebrotes
      const gB = st.brotes || 0, secos = st.secos || 0;
      let n = 0;
      brotes.forEach((b, i) => {
        const g = clamp((gB - b.ret) / (1 - b.ret), 0, 1), L = b.L * salida(g);
        const vis = g > 0.001 && !(st.corte && st.corte[b.brazo] == null);
        b.m.visible = vis;
        const sway = (st.viento || 0) * 0.12 * Math.sin(t * 2.3 + b.fase) * (0.4 + g);
        q1.setFromUnitVectors(V3(0, 1, 0), b.d); q2.setFromAxisAngle(V3(1, 0, 0.3).normalize(), sway); q1.premultiply(q2);
        let base = b.base.clone();
        if (st.roto && st.roto.i === i && st.roto.e > 0) {      // el chupón que se troncha
          const e = st.roto.e, giro = Math.min(2.4, e * e * 5);
          q2.setFromAxisAngle(V3(0, 0, 1), giro * Math.sign(b.d.x || 1) * -1); q1.premultiply(q2);
          const cae = Math.max(0, e - 0.55); base.y -= Math.min(4.9 * cae * cae, b.base.y - 0.15 - (giro > 2 ? 0 : 0));
          base.x += Math.min(cae, 0.8) * 0.6 * Math.sign(b.d.x || 1);
        }
        m4.compose(base, q1, V3(1 + g * 0.6, Math.max(L, 0.001), 1 + g * 0.6)); b.m.matrix.copy(m4); b.m.matrixAutoUpdate = false;
        for (const h of b.hojas) {
          const hs = vis ? h.sc * suave(tramo(g, 0.25 + h.u * 0.3, 0.75 + h.u * 0.25)) * (1 - secos * 0.5) : 0;
          const p = V3(Math.cos(h.a) * h.r, L * h.u, Math.sin(h.a) * h.r).applyQuaternion(q1).add(base);
          if (secos > 0) p.y -= secos * secos * (p.y - 0.2) * (h.u > 0.6 ? 1 : 0);
          const qn = new THREE.Quaternion().setFromEuler(new THREE.Euler(-0.9 + Math.sin(h.gi) * 0.4, h.a, h.gi));
          m4.compose(p, qn, V3(hs + 1e-4, hs + 1e-4, hs + 1e-4)); imBrote.setMatrixAt(n, m4);
          imBrote.setColorAt(n, tmpC.copy(colBrote).lerp(colSeca, secos)); n++;
        }
      });
      imBrote.instanceMatrix.needsUpdate = true; if (imBrote.instanceColor) imBrote.instanceColor.needsUpdate = true;
      broteM.color.set(0x7d8a4a).lerp(gris, st.seco || 0);
      corteza.color.copy(corColor0).lerp(gris, (st.seco || 0) * 0.85);
      const hg = st.hongos || 0;
      hongos.forEach((h, i) => { const a = salida(tramo(hg, i * 0.18, i * 0.18 + 0.4)); h.visible = a > 0; h.scale.setScalar(Math.max(a, 1e-3)); });
    },
  };
  return obj;
}
