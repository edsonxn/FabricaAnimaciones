// Prueba de estilo (10 s, vertical) del reel «la poda de los árboles de Juchipila» (1-dic-2026).
// Toma 1 (0-3.3 s): el valle REAL de Juchipila en maqueta de arcilla (Copernicus GLO-30 + calles/río/casas de OSM),
//   la cámara cae sobre el centro con el rótulo JUCHIPILA.
// Toma 2 (3.3-10 s): la majagua de la banqueta junto al jardín (como en la foto del usuario): botones que abren en flores
//   amarillas → naranjas → rojas; luego le cortan los 4 brazos uno por uno y queda pelona, con muñones.
// Acabado: ?s=1|2|3 (estilos.js). Contrato: comun.js (window.cuadro).
import * as THREE from 'three';
import { Acabado, ESTILOS } from './estilos.js';
import { V3, azar, suave, salida, tramo, lerp, clamp, ruido1 } from './comun.js';

export const DUR = 10;
const CORTE = 3.3;
const q = new URLSearchParams(location.search);
const S = +(q.get('s') || 1);

// ---------------------------------------------------------------- textura de huellas (normal map de plastilina)
function huellas(tam = 512, sem = 7) {
  const r = azar(sem), h = new Float32Array(tam * tam);
  const vn = (x, y, f, s) => { // ruido de valor periódico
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
    let nx = (H(x - 1, y) - H(x + 1, y)) * 6, ny = (H(x, y - 1) - H(x, y + 1)) * 6, nz = 1;
    const l = Math.hypot(nx, ny, nz); const o = (y * tam + x) * 4;
    im.data[o] = (nx / l * 0.5 + 0.5) * 255; im.data[o + 1] = (ny / l * 0.5 + 0.5) * 255; im.data[o + 2] = (nz / l * 0.5 + 0.5) * 255; im.data[o + 3] = 255;
  }
  g.putImageData(im, 0, 0);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}

function lienzo(w, h, dib, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; dib(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}

// ---------------------------------------------------------------- rótulos (encima de la pintura, nítidos)
function rotulo(lineas, W, H, ancho) {
  const cw = 1400, ch = 120 + lineas.reduce((a, l) => a + l.tam * 1.15, 0);
  const tex = lienzo(cw, ch, (g) => {
    let y = 60;
    for (const l of lineas) {
      g.font = `900 ${l.tam}px "Arial Black", "Segoe UI Black", sans-serif`;
      g.textAlign = 'center'; g.textBaseline = 'top'; g.lineJoin = 'round';
      const tx = l.esp ? l.txt.split('').join(String.fromCharCode(8202)) : l.txt;
      g.shadowColor = 'rgba(40,20,10,0.45)'; g.shadowOffsetY = 10; g.shadowBlur = 18;
      g.lineWidth = l.tam * 0.16; g.strokeStyle = '#3a2216'; g.strokeText(tx, cw / 2, y);
      g.shadowColor = 'transparent'; g.fillStyle = l.color || '#fff1d6'; g.fillText(tx, cw / 2, y);
      y += l.tam * 1.15;
    }
  });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false }));
  m.userData.base = [ancho, ancho * ch / cw * W / H]; m.scale.set(...m.userData.base, 1); m.frustumCulled = false; return m;
}

export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const acab = new Acabado(renderer, W, H, S);
  const NM = huellas();
  const arcilla = (color, o = {}) => new THREE.MeshPhysicalMaterial({
    color, roughness: o.rug ?? 0.62, metalness: 0, sheen: o.sheen ?? 0.45, sheenRoughness: 0.55, sheenColor: new THREE.Color(0xfff4e6),
    normalMap: o.sinHuella ? null : NM, normalScale: new THREE.Vector2(o.huella ?? 0.35, o.huella ?? 0.35),
    vertexColors: !!o.vc, map: o.map || null, side: o.lados || THREE.FrontSide });

  // ============================================================ TOMA 1: el valle
  const V = window.VALLE, N = V.n, MED = V.medio, ZC = V.zc, U = 10, EX = 1.6;
  const Z = V.z;
  const alt = (x, y) => {
    const j = clamp((x + MED) / (2 * MED) * (N - 1), 0, N - 1.001), i = clamp((y + MED) / (2 * MED) * (N - 1), 0, N - 1.001);
    const j0 = Math.floor(j), i0 = Math.floor(i), fj = j - j0, fi = i - i0;
    const z = Z[i0 * N + j0] * (1 - fj) * (1 - fi) + Z[i0 * N + j0 + 1] * fj * (1 - fi) + Z[(i0 + 1) * N + j0] * (1 - fj) * fi + Z[(i0 + 1) * N + j0 + 1] * fj * fi;
    return (z - ZC) / U * EX;
  };
  const escV = new THREE.Scene();
  escV.background = new THREE.Color(0xcfe0ea);
  escV.fog = new THREE.Fog(0xd9e2e4, 380, 1300);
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
    const m = new THREE.Mesh(g, arcilla(0xffffff, { vc: true, huella: 0.5 })); m.receiveShadow = true; m.castShadow = true; escV.add(m);
  }
  // cintas (calles y río) pegadas al relieve
  const cinta = (pts, ancho, dz, mat) => {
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
    const m = new THREE.Mesh(g, mat); m.receiveShadow = true; escV.add(m); return m;
  };
  juntar(V.calles.map(c => cinta(c.p, Math.max(7, c.a) * 1.2, 0.12, null)), arcilla(0xf3e6cf, { huella: 0.2 }));
  juntar(V.rios.map(r => cinta(r.p, r.t === 'river' ? 55 : 16, 0.1, null)), arcilla(0x5d9fd6, { rug: 0.35, huella: 0.25 }));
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
    im.castShadow = im.receiveShadow = true; escV.add(im);
  }
  escV.add(new THREE.HemisphereLight(0xdfeeff, 0x9b7b5c, 1.1));
  const solV = new THREE.DirectionalLight(0xfff0d8, 2.6); solV.position.set(-300, 260, 160); solV.target.position.set(0, 0, 0);
  solV.castShadow = true; solV.shadow.mapSize.set(4096, 4096);
  Object.assign(solV.shadow.camera, { left: -260, right: 260, top: 260, bottom: -260, near: 10, far: 1200 }); solV.shadow.bias = -0.0008;
  escV.add(solV, solV.target);
  const camV = new THREE.PerspectiveCamera(42, W / H, 0.5, 2500);

  // ============================================================ TOMA 2: la banqueta con la majagua
  const escS = new THREE.Scene();
  escS.background = lienzo(16, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#8fb4dc'); gr.addColorStop(0.65, '#cfe2ef'); gr.addColorStop(1, '#f3e3c8'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  escS.fog = new THREE.Fog(0xe4e6e2, 30, 90);
  const T = V3(1.1, 0, -7);         // pie de la majagua
  const caja = (w, h, d, mat, x, y, z, p = escS) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; p.add(m); return m; };
  // banqueta de concreto estampado rosa con franja táctil
  const texBanq = lienzo(512, 512, (g, w, h) => {
    g.fillStyle = '#c98f80'; g.fillRect(0, 0, w, h);
    const r = azar(5);
    for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { g.fillStyle = `hsl(${8 + r() * 8},${32 + r() * 10}%,${60 + r() * 8}%)`; g.fillRect(x * 64 + 3, y * 64 + 3, 58, 58); }
  });
  texBanq.repeat.set(1.2, 12);
  caja(3.6, 0.16, 60, arcilla(0xffffff, { map: texBanq, huella: 0.3 }), -0.5, 0.08, -18);
  const texTact = lienzo(64, 64, (g, w, h) => { g.fillStyle = '#9a948c'; g.fillRect(0, 0, w, h); g.fillStyle = '#b8b2aa'; for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) g.fillRect(x * 16 + 3, y * 16 + 3, 10, 10); });
  texTact.repeat.set(1, 120);
  caja(0.4, 0.17, 60, arcilla(0xffffff, { map: texTact, huella: 0.2 }), 0.9, 0.085, -18);
  caja(0.22, 0.2, 60, arcilla(0xcfcac2), 1.42, 0.1, -18);                                   // guarnición
  const texEmp = lienzo(512, 512, (g, w, h) => {                                              // calle empedrada
    g.fillStyle = '#7d6a5c'; g.fillRect(0, 0, w, h); const r = azar(9);
    for (let k = 0; k < 900; k++) { const x = r() * w, y = r() * h, s = 9 + r() * 9; g.fillStyle = `hsl(${20 + r() * 15},${10 + r() * 12}%,${44 + r() * 18}%)`; g.beginPath(); g.ellipse(x, y, s, s * 0.8, r() * 3, 0, 6.3); g.fill(); }
  });
  texEmp.repeat.set(2, 16);
  caja(9, 0.05, 60, arcilla(0xffffff, { map: texEmp, huella: 0.6 }), 6.0, 0.0, -18);
  const texPasto = lienzo(256, 256, (g, w, h) => { g.fillStyle = '#7da34e'; g.fillRect(0, 0, w, h); const r = azar(4); for (let k = 0; k < 2500; k++) { g.fillStyle = `hsl(${80 + r() * 25},${40 + r() * 20}%,${35 + r() * 20}%)`; g.fillRect(r() * w, r() * h, 2, 5); } });
  texPasto.repeat.set(6, 20);
  caja(14, 0.1, 60, arcilla(0xffffff, { map: texPasto, huella: 0.5 }), -9.3, 0.05, -18);
  // banca, farol, arbustos del jardín
  const fierro = arcilla(0x24483a, { rug: 0.5 }), negro = arcilla(0x1e1e22, { rug: 0.45 });
  const banca = (x, z, rot) => { const b = new THREE.Group(); b.position.set(x, 0, z); b.rotation.y = rot; escS.add(b);
    for (let k = 0; k < 4; k++) caja(1.6, 0.05, 0.09, fierro, 0, 0.45, -0.18 + k * 0.12, b);
    for (let k = 0; k < 3; k++) caja(1.6, 0.08, 0.04, fierro, 0, 0.62 + k * 0.13, -0.26, b);
    for (const sx of [-0.7, 0.7]) caja(0.06, 0.45, 0.5, negro, sx, 0.22, -0.05, b); };
  banca(-3.6, -9, Math.PI / 2); banca(-3.6, -16, Math.PI / 2);
  const farol = (x, z) => { const f = new THREE.Group(); f.position.set(x, 0, z); escS.add(f);
    const p = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.1, 3.4, 12), negro); p.position.y = 1.7; p.castShadow = true; f.add(p);
    const l = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.12, 0.45, 8), arcilla(0xfff0c4, { sheen: 0.8 })); l.position.y = 3.6; f.add(l);
    const t = new THREE.Mesh(new THREE.ConeGeometry(0.28, 0.25, 8), negro); t.position.y = 3.95; f.add(t); };
  farol(-2.6, -4); farol(-2.6, -20);
  const verde = arcilla(0x4f7a3a), r0 = azar(21);
  for (let k = 0; k < 9; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.5 + r0() * 0.4, 18, 12), verde); m.position.set(-5 - r0() * 6, 0.35, -6 - r0() * 22); m.scale.y = 0.75; m.castShadow = true; escS.add(m); }
  // casas de enfrente (fachadas de colores con puertas y ventanas)
  {
    const cols = [0xe8a6a0, 0xf2ece1, 0xd98b5f, 0xf0d9a8, 0xc8d8c4, 0xe7c3c9]; let z = 6; const r = azar(8);
    while (z > -50) {
      const w = 6 + r() * 5, h = 3.4 + r() * 2.4, c = cols[Math.floor(r() * cols.length)];
      caja(5, h, w - 0.1, arcilla(c), 13.2, h / 2, z - w / 2);
      caja(5.2, 0.25, w + 0.1, arcilla(0xe9e3d8), 13.1, h + 0.1, z - w / 2);
      caja(0.1, 2.3, 1.2, arcilla(0x6e3b28), 10.68, 1.15, z - w / 2 + 1.2);
      caja(0.1, 1.1, 1.0, arcilla(0x3d4f63, { rug: 0.3 }), 10.68, 1.8, z - w / 2 - 1.3);
      z -= w;
    }
  }
  // coche estacionado (de juguete de plastilina), atrás de la majagua
  {
    const g = new THREE.Group(); g.position.set(3.0, 0, -13.5); escS.add(g);
    const bl = arcilla(0xf4f2ee, { sheen: 0.7 }), vid = arcilla(0x34485e, { rug: 0.25, sinHuella: true });
    const cu = caja(1.75, 0.7, 4.3, bl, 0, 0.6, 0, g); cu.scale.set(1, 1, 1);
    caja(1.55, 0.55, 2.1, vid, 0, 1.2, 0.2, g); caja(1.45, 0.08, 1.9, bl, 0, 1.5, 0.2, g);
    for (const [x, z] of [[-0.85, 1.35], [0.85, 1.35], [-0.85, -1.35], [0.85, -1.35]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.33, 0.33, 0.25, 18), negro); w.rotation.z = Math.PI / 2; w.position.set(x, 0.33, z); w.castShadow = true; g.add(w); }
  }
  // postes y cables de luz que rozan la copa (la razón «oficial» de la poda)
  {
    const pm = arcilla(0x9c9488);
    for (const z of [8, -22]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.18, 8, 12), pm); p.position.set(-1.9, 4, z); p.castShadow = true; escS.add(p);
      caja(1.6, 0.12, 0.12, pm, -1.9, 7.4, z); }
    for (const dx of [-0.6, 0, 0.6]) {
      const pts = []; for (let k = 0; k <= 40; k++) { const u = k / 40, z = lerp(8, -22, u); pts.push(V3(-1.9 + dx, 7.35 - Math.sin(u * Math.PI) * 0.7, z)); }
      const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 60, 0.022, 6), negro); m.castShadow = true; escS.add(m);
    }
  }
  // ---------------------------------------------------- la majagua
  const corteza = arcilla(0x8a7466, { huella: 0.6 }), madera = arcilla(0xf1dcae, { huella: 0.4 });
  const hojaM = arcilla(0xffffff, { lados: THREE.DoubleSide, huella: 0.25, sheen: 0.3, rug: 0.5 });
  const geoCil = new THREE.CylinderGeometry(1, 1, 1, 12, 1);
  const rama = (padre, a, b, r0, r1, org) => {   // cilindro cónico de a a b (coords del mundo; org = origen del padre)
    const d = new THREE.Vector3().subVectors(b, a), L = d.length();
    const g = new THREE.CylinderGeometry(r1, r0, L, 12, 1);
    const m = new THREE.Mesh(g, corteza); m.position.addVectors(a, b).multiplyScalar(0.5).sub(org);
    m.quaternion.setFromUnitVectors(V3(0, 1, 0), d.normalize()); m.castShadow = m.receiveShadow = true; padre.add(m);
    const nudo = new THREE.Mesh(new THREE.SphereGeometry(r1 * 1.05, 10, 8), corteza); nudo.position.copy(b).sub(org); nudo.castShadow = true; padre.add(nudo);
    return m;
  };
  // hoja de corazón con punta corta, un poco ahuecada
  const geoHoja = (() => {
    const s = new THREE.Shape();
    s.moveTo(0, 0); s.bezierCurveTo(-0.15, 0.12, -0.55, 0.12, -0.5, 0.5); s.bezierCurveTo(-0.45, 0.82, -0.12, 0.95, 0, 1.12);
    s.bezierCurveTo(0.12, 0.95, 0.45, 0.82, 0.5, 0.5); s.bezierCurveTo(0.55, 0.12, 0.15, 0.12, 0, 0);
    const g = new THREE.ShapeGeometry(s, 8); const p = g.attributes.position;
    for (let k = 0; k < p.count; k++) { const x = p.getX(k), y = p.getY(k); p.setZ(k, -0.18 * x * x - 0.05 * (y - 0.5) * (y - 0.5)); }
    g.computeVertexNormals(); return g;
  })();
  const R = azar(42);
  const arbol = new THREE.Group(); arbol.position.copy(T); escS.add(arbol);
  const O = V3(0, 0, 0);
  const tronco = V3(0.05, 1.9, 0.0);
  rama(arbol, V3(0, -0.1, 0), tronco, 0.2, 0.15, O);
  // jardinera / cajete
  const caj = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 0.06, 20), arcilla(0x6b4a36)); caj.position.y = 0.17; arbol.add(caj);
  const brazos = [];
  const hojasTodas = [];          // [grupo, posLocal, quat, escala, color]
  const flores = [];
  for (let k = 0; k < 4; k++) {
    const az = k * Math.PI / 2 + 1.05 + (R() - 0.5) * 0.3, el = 0.85 + R() * 0.25;
    const dir = V3(Math.cos(az) * Math.cos(el), Math.sin(el), Math.sin(az) * Math.cos(el));
    const L = 2.1 + R() * 0.4;
    const C = tronco.clone().addScaledVector(dir, L * 0.42);           // punto de corte (muñón)
    const F = tronco.clone().addScaledVector(dir, L);
    rama(arbol, tronco, C, 0.13, 0.11, O);
    const disco = new THREE.Mesh(new THREE.CylinderGeometry(0.108, 0.108, 0.02, 16), madera);
    disco.position.copy(C); disco.quaternion.setFromUnitVectors(V3(0, 1, 0), dir); disco.visible = false; arbol.add(disco);
    const g = new THREE.Group(); g.position.copy(C); arbol.add(g);
    rama(g, C, F, 0.11, 0.075, C);
    const hojasG = [];
    for (let b = 0; b < 3; b++) {
      const az2 = az + (b - 1) * 0.75 + (R() - 0.5) * 0.3, el2 = 0.45 + R() * 0.45;
      const d2 = V3(Math.cos(az2) * Math.cos(el2), Math.sin(el2), Math.sin(az2) * Math.cos(el2));
      const B = F.clone().addScaledVector(d2, 1.4 + R() * 0.6);
      rama(g, F, B, 0.07, 0.04, C);
      for (let t = 0; t < 3; t++) {
        const az3 = az2 + (t - 1) * 0.7 + (R() - 0.5) * 0.4, el3 = 0.2 + R() * 0.7;
        const d3 = V3(Math.cos(az3) * Math.cos(el3), Math.sin(el3), Math.sin(az3) * Math.cos(el3));
        const P = B.clone().addScaledVector(d3, 0.8 + R() * 0.5);
        rama(g, B, P, 0.04, 0.018, C);
        // racimo de hojas alrededor de la punta (forma de domo hacia fuera y arriba)
        for (let h = 0; h < 88; h++) {
          const u = R(), v = R(); const th = u * 6.283, ph = Math.acos(1 - 2 * v * 0.9);
          const off = V3(Math.sin(ph) * Math.cos(th), Math.cos(ph) * 0.8, Math.sin(ph) * Math.sin(th)).multiplyScalar(0.45 + Math.sqrt(R()) * 0.85);
          const p = P.clone().add(off).addScaledVector(d3, -0.2);
          const n = off.clone().normalize().multiplyScalar(0.6).add(V3(0, 0.8, 0)).add(V3(R() - 0.5, R() - 0.5, R() - 0.5).multiplyScalar(0.9)).normalize();
          const qh = new THREE.Quaternion().setFromUnitVectors(V3(0, 0, 1), n);
          qh.multiply(new THREE.Quaternion().setFromAxisAngle(V3(0, 0, 1), R() * 6.283));
          const sc = 0.2 + R() * 0.09;
          const col = new THREE.Color().setHSL(0.27 + R() * 0.05, 0.42 + R() * 0.15, 0.22 + R() * 0.12);
          hojasG.push([p.sub(C), qh, sc, col]);
        }
        // botón → flor en la punta
        for (let f = 0; f < 3; f++) {
          const o = V3(R() - 0.5, 0.55 + R() * 0.6, R() - 0.5).add(d3.clone().multiplyScalar(0.6)).normalize();
          const fp = P.clone().addScaledVector(o, 0.45 + R() * 0.2);
          flores.push({ g, p: fp.sub(C), n: o, fase: R(), t0: 3.6 + R() * 1.8 });
        }
      }
    }
    const im = new THREE.InstancedMesh(geoHoja, hojaM, hojasG.length);
    const m4 = new THREE.Matrix4();
    hojasG.forEach(([p, qh, sc, col], i) => { m4.compose(p, qh, V3(sc, sc, sc)); im.setMatrixAt(i, m4); im.setColorAt(i, col); });
    im.castShadow = im.receiveShadow = true; g.add(im);
    brazos.push({ g, C, dir, az, el, disco, t: 6.05 + k * 0.42 + (k === 3 ? 0.1 : 0), hojas: hojasG });
  }
  // flores: botón verde-amarillo que abre y cambia de color según la hora (amarillo → naranja → rojo)
  const geoBoton = new THREE.SphereGeometry(0.07, 12, 10); geoBoton.scale(1, 1.6, 1);
  const geoFlor = (() => { const g = new THREE.CylinderGeometry(0.17, 0.035, 0.13, 10, 1, true); g.translate(0, 0.065, 0); return g; })();
  const colF = [0xf5c518, 0xf29a1c, 0xe0571d, 0xc22a2a, 0x8e1b33].map(c => new THREE.Color(c));
  for (const f of flores) {
    f.mb = new THREE.Mesh(geoBoton, arcilla(0xb9d36a, { huella: 0.2 }));
    f.mf = new THREE.Mesh(geoFlor, arcilla(0xffffff, { lados: THREE.DoubleSide, huella: 0.2, sheen: 0.6 }));
    const cen = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.016, 0.17, 6), arcilla(0xd8b24a)); cen.position.y = 0.1; f.mf.add(cen);
    for (const m of [f.mb, f.mf]) { m.position.copy(f.p); m.quaternion.setFromUnitVectors(V3(0, 1, 0), f.n); m.castShadow = true; f.g.add(m); }
    const k = Math.floor(f.fase * colF.length); f.mf.material.color.copy(colF[Math.min(k, colF.length - 1)]);
  }
  // hojas sueltas que caen al cortar
  const sueltas = (() => {
    const n = 160, im = new THREE.InstancedMesh(geoHoja, hojaM, n), r = azar(77), dat = [];
    for (let k = 0; k < n; k++) {
      const b = k % 4, p = V3((r() - 0.5) * 5, 3.2 + r() * 2.8, (r() - 0.5) * 5).add(T);
      dat.push({ b, p, w: 1.5 + r() * 2, f: r() * 6.28, vy: 0.9 + r() * 0.8, sc: 0.2 + r() * 0.08, c: new THREE.Color().setHSL(0.27 + r() * 0.05, 0.45, 0.25 + r() * 0.1) });
      im.setColorAt(k, dat[k].c);
    }
    im.castShadow = true; escS.add(im); return { im, dat };
  })();
  // aserrín de cada corte
  const aserrin = brazos.map(() => { const g = new THREE.Group(); escS.add(g); const r = azar(5);
    for (let k = 0; k < 26; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.02 + r() * 0.02, 6, 5), madera); m.userData.v = V3(r() - 0.5, r() * 0.8 + 0.2, r() - 0.5).multiplyScalar(2.5); g.add(m); }
    g.visible = false; return g; });

  escS.add(new THREE.HemisphereLight(0xd6e6ff, 0x8a6a52, 1.0));
  const solS = new THREE.DirectionalLight(0xffeccc, 2.7); solS.position.set(-14, 16, 6).add(T); solS.target.position.copy(T);
  solS.castShadow = true; solS.shadow.mapSize.set(4096, 4096);
  Object.assign(solS.shadow.camera, { left: -16, right: 16, top: 16, bottom: -16, near: 1, far: 70 }); solS.shadow.bias = -0.0006; solS.shadow.normalBias = 0.02;
  escS.add(solS, solS.target);
  const camS = new THREE.PerspectiveCamera(52, W / H, 0.1, 200);

  // rótulos
  const tTit = rotulo([{ txt: 'JUCHIPILA', tam: 210 }, { txt: 'ZACATECAS', tam: 70, color: '#ffd9a0', esp: true }], W, H, 1.8);
  const tFin = rotulo([{ txt: 'ASÍ LA DEJAN', tam: 150 }, { txt: 'CADA AÑO', tam: 150, color: '#ffcf8a' }], W, H, 1.6);
  const tEst = rotulo([{ txt: `PRUEBA ${S} · ${ESTILOS[S].nombre}`, tam: 44, color: '#ffffff' }], W, H, 1.1);
  tEst.position.set(0, -0.9, 0);
  acab.escT.add(tTit, tFin, tEst);

  const mm = new THREE.Matrix4(), qq = new THREE.Quaternion(), ss = new THREE.Vector3();
  return {
    paso() {},
    pintar(t) {
      const cuadro = Math.round(t * 30);
      tTit.visible = t < CORTE; tFin.visible = t > 7.75;
      if (t < CORTE) {
        // ---------- toma 1: caída sobre el valle
        const u = suave(tramo(t, 0, CORTE)), w = salida(tramo(t, 0, CORTE));
        const az = lerp(-0.35, 0.25, u), dist = lerp(520, 34, w), alto = lerp(300, 30, w);
        camV.position.set(Math.sin(az) * dist, alto, Math.cos(az) * dist);
        camV.lookAt(0, lerp(-8, 0, u), lerp(-80, -1, w));
        const a = salida(tramo(t, 0.15, 0.9)), b = tramo(t, 2.8, CORTE);
        tTit.material.opacity = a * (1 - b); const sc = lerp(1.25, 1, a) * lerp(1, 1.15, b);
        tTit.scale.set(tTit.userData.base[0] * sc, tTit.userData.base[1] * sc, 1); tTit.position.set(0, 0.45, 0);
        acab.pintar(escV, camV, cuadro, 25, 160);
        return;
      }
      // ---------- toma 2: la majagua
      const s = t - CORTE;
      const g1 = salida(tramo(t, CORTE, 5.6));
      const ojo = new THREE.Vector3().lerpVectors(V3(-4.5, 15, 9), V3(-2.8, 1.6, 11.2), g1).add(T);
      const mira = new THREE.Vector3().lerpVectors(V3(0.4, 4.0, 0), V3(0.3, 4.3, 0), g1).add(T);
      if (t > 5.6) { const d = tramo(t, 5.6, 10); ojo.add(V3(lerp(0, 0.4, d), 0, lerp(0, -1.6, suave(d)))); }
      let sacud = 0; for (const br of brazos) { const e = t - br.t; if (e > 0 && e < 0.35) sacud += (1 - e / 0.35) * 0.05; }
      ojo.add(V3(ruido1(t * 25, 1) * sacud, ruido1(t * 25, 2) * sacud, 0));
      camS.position.copy(ojo); camS.lookAt(mira);
      // flores
      for (const f of flores) {
        const a = tramo(t, f.t0, f.t0 + 0.6), ab = suave(a);
        f.mb.scale.setScalar(lerp(1, 0.4, ab)); f.mb.visible = a < 1;
        f.mf.visible = a > 0; f.mf.scale.set(lerp(0.2, 1, ab), lerp(0.3, 1, ab), lerp(0.2, 1, ab));
      }
      // cortes
      for (const br of brazos) {
        const e = t - br.t;
        br.disco.visible = e > 0;
        if (e <= 0) { br.g.position.copy(br.C); br.g.quaternion.identity(); continue; }
        const eje = new THREE.Vector3().crossVectors(br.dir, V3(0, 1, 0)).normalize();
        const ang = -(br.el + 0.25) * suave(tramo(e, 0, 0.75));
        br.g.quaternion.setFromAxisAngle(eje, ang);
        const caida = Math.min(0.5 * 9.8 * Math.max(0, e - 0.08) ** 2, br.C.y - 0.9);
        const fuera = V3(Math.cos(br.az), 0, Math.sin(br.az)).multiplyScalar(1.3 * suave(tramo(e, 0, 0.7)));
        br.g.position.copy(br.C).add(fuera); br.g.position.y -= caida;
        const as = aserrin[brazos.indexOf(br)]; as.visible = e < 1.2; as.position.copy(br.C).add(T);
        as.children.forEach(m => { const v = m.userData.v; m.position.set(v.x * e, v.y * e - 4.9 * e * e, v.z * e); if (m.position.y + br.C.y < 0.05) m.position.y = 0.05 - br.C.y; });
      }
      // hojas sueltas
      sueltas.dat.forEach((d, k) => {
        const e = t - brazos[d.b].t;
        if (e <= 0) { mm.compose(V3(0, -50, 0), qq.identity(), ss.set(0.001, 0.001, 0.001)); sueltas.im.setMatrixAt(k, mm); return; }
        const y = Math.max(0.18, d.p.y - d.vy * e);
        const p = V3(d.p.x + Math.sin(e * d.w + d.f) * 0.35 + e * 0.2, y, d.p.z + Math.cos(e * d.w * 0.8 + d.f) * 0.3);
        qq.setFromEuler(new THREE.Euler(y > 0.2 ? e * d.w + d.f : -Math.PI / 2, d.f, y > 0.2 ? Math.sin(e * 3 + d.f) : 0));
        mm.compose(p, qq, ss.set(d.sc, d.sc, d.sc)); sueltas.im.setMatrixAt(k, mm);
      });
      sueltas.im.instanceMatrix.needsUpdate = true;
      const a = salida(tramo(t, 7.8, 8.4));
      tFin.material.opacity = a; tFin.scale.set(tFin.userData.base[0] * lerp(1.2, 1, a), tFin.userData.base[1] * lerp(1.2, 1, a), 1); tFin.position.set(0, 0.55, 0);
      acab.pintar(escS, camS, cuadro, 9, 22);
    },
  };
}
