// Muestra A · «La concha» — caricatura 3D toon con contorno (30-nov-2026).
// Historia muda en 9 planos: la paloma camina con su cabeceo real → ve una concha (pupilas que se dilatan) → corre →
// un tenis gigante cae enfrente (cámara lenta, plumas, polvo) → mirada de «ni modo» a cámara, una pluma le cae en la
// cabeza → la parvada llega y le gana la concha (tic en el ojo) → un niño pasa corriendo, todas huyen menos ella →
// se queda sola con la concha. La cámara vive a altura de banqueta.
import * as THREE from 'three';
import { toon, elip, conContorno, GEO, lienzo, V3, suave, tramo, lerp, clamp, ruido1, azar, remapeo, salida, entre } from './comun.js';
import { Paloma } from './paloma.js';

const L0 = 5.70, LV = 0.35, L1S = 6.40, L1T = L0 + (L1S - L0) / LV;
export const tiempo = remapeo([[L0, LV], [L1T, 1]]);
const HIST = 15.4;
export const DUR = HIST + (L1T - L1S);
export const CORTES = [0, 3.25, 4.25, 5.45, 6.62, 9.25, 10.85, 11.75, 13.4];   // en tiempo de historia

const CONCHA = V3(4, 0.32, 0.4);
const PISO = V3(2.25, 0, 0.55);

function pavimento() {
  const r = azar(11);
  return lienzo(1024, 1024, (c, w, h) => {
    c.fillStyle = '#a98f78'; c.fillRect(0, 0, w, h);
    const cols = ['#dcb48c', '#d2a882', '#e3c29e', '#cb9c78', '#d8b08a'];
    const bw = 256, bh = 128;
    for (let y = 0; y < 8; y++) for (let x = -1; x < 5; x++) {
      const ox = (y % 2) * bw / 2;
      c.fillStyle = cols[Math.floor(r() * cols.length)];
      c.fillRect(x * bw + ox + 5, y * bh + 5, bw - 10, bh - 10);
      c.fillStyle = 'rgba(255,255,255,0.10)'; c.fillRect(x * bw + ox + 5, y * bh + 5, bw - 10, 10);
      c.fillStyle = 'rgba(80,50,30,0.10)'; c.fillRect(x * bw + ox + 5, y * bh + bh - 15, bw - 10, 10);
    }
    for (let i = 0; i < 90; i++) { c.fillStyle = `rgba(90,60,40,${0.05 + r() * 0.08})`; c.beginPath();
      c.ellipse(r() * w, r() * h, 3 + r() * 12, 2 + r() * 8, r() * 3, 0, 7); c.fill(); }
    c.strokeStyle = 'rgba(70,45,30,0.35)'; c.lineWidth = 3;
    for (let i = 0; i < 5; i++) { c.beginPath(); let x = r() * w, y = r() * h; c.moveTo(x, y);
      for (let k = 0; k < 6; k++) { x += (r() - 0.5) * 60; y += 15 + r() * 25; c.lineTo(x, y); } c.stroke(); }
  });
}

function cielo() {
  return lienzo(8, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, '#5fa8e6'); g.addColorStop(0.55, '#a9d3f2'); g.addColorStop(0.8, '#f7e2c0'); g.addColorStop(1, '#f7d7ae');
    c.fillStyle = g; c.fillRect(0, 0, w, h); });
}

function costraConcha() {
  return lienzo(1024, 512, (c, w, h) => {
    c.fillStyle = '#f7e9cf'; c.fillRect(0, 0, w, h);
    c.strokeStyle = '#c98f55'; c.lineWidth = 10; c.lineCap = 'round';
    for (let k = 0; k < 14; k++) { c.beginPath();
      for (let y = 0; y <= h * 0.92; y += 8) { const x = (k / 14) * w + Math.sin(y / h * 2.6) * 70; y === 0 ? c.moveTo(x, h - y) : c.lineTo(x, h - y); }
      c.stroke(); }
    c.fillStyle = 'rgba(255,255,255,0.5)';
    const r = azar(4); for (let i = 0; i < 400; i++) c.fillRect(r() * w, r() * h, 3, 3);
  });
}

// Pie humano (tenis + pierna de mezclilla). Origen = centro de la suela; la punta mira a +Z.
function tenis(escena, { arriba = 0xf4f1ea, punta, acento = 0xd9453b, suela = 0xf2efe8, goma = 0x9c6b4a, jean = 0x3d5f93, esc = 1.25, g = 0.0032 } = {}) {
  const t = new THREE.Group(); escena.add(t); t.scale.setScalar(esc);
  elip(t, toon(goma), [0.86, 0.1, 1.82], [0, 0.08, 0.05], g);
  elip(t, toon(suela), [0.84, 0.15, 1.76], [0, 0.2, 0.05], g);
  elip(t, toon(arriba), [0.76, 0.56, 1.45], [0, 0.52, -0.12], g);
  elip(t, toon(punta ?? arriba), [0.7, 0.4, 0.68], [0, 0.4, 1.0], g);
  elip(t, toon(acento), [0.8, 0.2, 0.95], [0, 0.55, -0.2], g * 0.6);
  elip(t, toon(punta ?? arriba), [0.4, 0.2, 0.7], [0, 0.98, 0.35], g);
  elip(t, toon(0xffffff), [0.56, 0.36, 0.56], [0, 1.0, -0.55], g);
  const cord = toon(0x2a2a33);
  for (const z of [0.05, 0.32, 0.56]) { const l = new THREE.Mesh(GEO.capsula, cord); l.scale.set(0.05, 0.2, 0.05);
    l.rotation.z = Math.PI / 2; l.position.set(0, 1.02 - z * 0.08, z); t.add(l); }
  const pierna = new THREE.Mesh(GEO.cilindro, toon(jean)); pierna.scale.set(0.64, 18, 0.64); pierna.position.set(0, 10.1, -0.55);
  pierna.castShadow = true; conContorno(pierna, g); t.add(pierna);
  elip(t, toon(new THREE.Color(jean).multiplyScalar(0.75)), [0.68, 0.14, 0.68], [0, 1.2, -0.55], g);
  t.traverse(o => { if (o.isMesh && !o.userData.contorno) o.castShadow = true; });
  return t;
}

// caminante: dos tenis que dan pasos (X avanza a vel·dir)
function caminante(escena, op) {
  const pies = [tenis(escena, op), tenis(escena, op)];
  const { x0, z, vel, dir = -1, T = 0.9, t0 = 0, sep = 0.75, alza = 1.4, esc = 1.25 } = op;
  return t => {
    const u = t - t0, X = s => x0 + dir * vel * s;
    pies.forEach((p, i) => {
      const k = u / T + i * 0.5, n = Math.floor(k), f = k - n;
      const tn = (n - i * 0.5 + 0.3) * T, tn1 = tn + T;
      let x, y = 0, pit = 0;
      if (f < 0.6) x = X(tn);
      else { const s = (f - 0.6) / 0.4; x = lerp(X(tn), X(tn1), suave(s)); y = alza * Math.sin(Math.PI * s); pit = -0.5 * Math.sin(Math.PI * s * 1.2); }
      p.position.set(x, y, z + (i ? sep : -sep) * esc);
      p.rotation.set(pit, dir < 0 ? -Math.PI / 2 : Math.PI / 2, 0, 'YXZ');
      p.visible = u > -2;
    });
  };
}

const _plumas = new Map(), _geoPluma = new THREE.PlaneGeometry(0.17, 0.5);
function pluma(color) {
  if (!_plumas.has(color)) {
    const c = new THREE.Color(color), osc = '#' + c.clone().multiplyScalar(0.55).getHexString(), cl = '#' + c.getHexString();
    const tex = lienzo(128, 384, (x, w, h) => {
      x.clearRect(0, 0, w, h);
      x.beginPath(); x.moveTo(w / 2, 6); x.bezierCurveTo(w * 0.98, h * 0.25, w * 0.92, h * 0.72, w / 2 + 6, h - 40);
      x.lineTo(w / 2 - 6, h - 40); x.bezierCurveTo(w * 0.06, h * 0.7, w * 0.02, h * 0.28, w / 2, 6); x.closePath();
      x.fillStyle = cl; x.fill(); x.lineWidth = 9; x.strokeStyle = '#1d1826'; x.stroke();
      x.strokeStyle = osc; x.lineWidth = 3;
      for (let k = 1; k < 9; k++) { const y = h * 0.1 + k * h * 0.075; x.beginPath(); x.moveTo(w / 2, y); x.lineTo(w * 0.18, y - 26); x.moveTo(w / 2, y + 8); x.lineTo(w * 0.82, y - 18); x.stroke(); }
      x.strokeStyle = '#1d1826'; x.lineWidth = 6; x.beginPath(); x.moveTo(w / 2, 20); x.lineTo(w / 2, h - 4); x.stroke();
    });
    _plumas.set(color, toon(0xffffff, { map: tex, alphaTest: 0.5, side: THREE.DoubleSide }));
  }
  const m = new THREE.Mesh(_geoPluma, _plumas.get(color)); m.castShadow = true; return m;
}

export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const esc = new THREE.Scene();
  esc.background = cielo();
  esc.fog = new THREE.Fog(0xf5dcb8, 22, 75);
  const cam = new THREE.PerspectiveCamera(32, W / H, 0.05, 300);
  esc.add(new THREE.HemisphereLight(0xd6ebff, 0xc79d74, 1.25));
  const sol = new THREE.DirectionalLight(0xfff0d6, 2.3); sol.position.set(-9, 16, 11); esc.add(sol);
  sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -14, right: 14, top: 14, bottom: -14, near: 1, far: 60 }); sol.shadow.bias = -0.0006;
  // piso
  const tex = pavimento(); tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(400 / 4.6, 400 / 4.6);
  const piso = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), toon(0xffffff, { map: tex }));
  piso.rotation.x = -Math.PI / 2; piso.receiveShadow = true; esc.add(piso);
  // fachadas alrededor (colores de calle mexicana)
  const r = azar(21), colF = [0xe79aa5, 0x77c4bd, 0xf1c266, 0xc49ad6, 0xf0a46a, 0x9ccf7e];
  const fila = (cx, cz, rot, n) => {
    const g = new THREE.Group(); g.position.set(cx, 0, cz); g.rotation.y = rot; esc.add(g);
    let x = -n * 5;
    while (x < n * 5) {
      const w = 6 + r() * 6, h = 12 + r() * 14, c = colF[Math.floor(r() * colF.length)];
      const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, 3), toon(c)); b.position.set(x + w / 2, h / 2, 0); g.add(b);
      const vent = toon(new THREE.Color(c).multiplyScalar(0.45));
      for (let k = 0; k < Math.floor(w / 3); k++) for (let j = 0; j < 2; j++) {
        const v = new THREE.Mesh(new THREE.BoxGeometry(1.6, 2.6, 0.4), j === 0 && k === 0 ? toon(0x6b4a33) : vent);
        v.position.set(x + 1.8 + k * 3, j === 0 ? 1.8 : 6.5, 1.5); g.add(v);
      }
      const tol = new THREE.Mesh(new THREE.BoxGeometry(w * 0.9, 0.3, 2.2), toon(r() < 0.5 ? 0xffffff : 0x2f6f73));
      tol.position.set(x + w / 2, 4.6, 2.2); tol.rotation.x = 0.35; g.add(tol);
      x += w + 0.3;
    }
  };
  fila(0, -26, 0, 9); fila(36, 0, -Math.PI / 2, 9); fila(-36, 0, Math.PI / 2, 9); fila(0, 32, Math.PI, 9);
  // utilería: árbol en jardinera, poste, banca, bote
  const arbol = (x, z) => {
    const j = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, 1.6, 24), toon(0xb8a48c)); j.position.set(x, 0.8, z); j.castShadow = j.receiveShadow = true; esc.add(j);
    const tr = new THREE.Mesh(GEO.cilindro, toon(0x6e4b34)); tr.scale.set(0.45, 14, 0.45); tr.position.set(x, 7, z); tr.castShadow = true; conContorno(tr); esc.add(tr);
    for (const [dx, dy, dz, s] of [[0, 15, 0, 5], [2.5, 13, 1, 3.6], [-2.6, 13.5, -0.5, 3.8], [0.6, 12, -2.5, 3.2]])
      elip(esc, toon(0x5da64a), [s, s * 0.8, s], [x + dx, dy, z + dz], 0.002);
  };
  arbol(-4, -5.5); arbol(9, -6.5);
  const poste = new THREE.Mesh(GEO.cilindro, toon(0x2f4d3a)); poste.scale.set(0.22, 26, 0.22); poste.position.set(-9.5, 13, -2.6);
  poste.castShadow = true; conContorno(poste); esc.add(poste);
  const banca = new THREE.Group(); banca.position.set(6.4, 0, -3.2); esc.add(banca);
  for (const dx of [-2.6, 2.6]) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.4, 2.4, 1.6), toon(0x37383f)); p.position.set(dx, 1.2, 0); p.castShadow = true; banca.add(p); }
  const asiento = new THREE.Mesh(new THREE.BoxGeometry(6.4, 0.35, 2.2), toon(0xb0703f)); asiento.position.set(0, 2.5, 0); asiento.castShadow = true; banca.add(asiento);
  const bote = new THREE.Mesh(GEO.cilindro, toon(0x3f8f5a)); bote.scale.set(1.3, 4.2, 1.3); bote.position.set(-7.5, 2.1, -1.2); bote.castShadow = true; conContorno(bote); esc.add(bote);
  // basurita en el piso: hojas, corcholata, chicles
  for (let i = 0; i < 40; i++) {
    const x = -12 + r() * 24, z = -4 + r() * 7;
    if (Math.hypot(x - CONCHA.x, z - CONCHA.z) < 1.4) continue;
    const k = r();
    if (k < 0.55) { const h = elip(esc, toon([0x8fb34b, 0xc98f3c, 0xa66a35][Math.floor(r() * 3)]), [0.16, 0.015, 0.3], [x, 0.015, z], 0.0018, false); h.rotation.y = r() * 6; }
    else if (k < 0.85) { const m = new THREE.Mesh(new THREE.CircleGeometry(0.09 + r() * 0.08, 16), toon(0x8a7a6a)); m.rotation.x = -Math.PI / 2; m.position.set(x, 0.004, z); esc.add(m); }
    else { const cc = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.05, 20), toon(0xc8302b)); cc.position.set(x, 0.025, z); esc.add(cc); }
  }
  // la concha
  const concha = new THREE.Group(); concha.position.set(CONCHA.x, 0, CONCHA.z); esc.add(concha);
  elip(concha, toon(0xd9934f), [0.56, 0.24, 0.56], [0, 0.1, 0], 0.003);
  const costra = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2), toon(0xffffff, { map: costraConcha() }));
  costra.scale.set(0.53, 0.27, 0.53); costra.position.y = 0.15; costra.castShadow = true; conContorno(costra, 0.003); concha.add(costra);
  for (let i = 0; i < 9; i++) { const a = r() * 6.28, d = 0.65 + r() * 0.5; elip(esc, toon(0xf3dcb4), [0.045, 0.035, 0.05], [CONCHA.x + Math.cos(a) * d, 0.03, CONCHA.z + Math.sin(a) * d], 0.0018); }

  // personajes
  const heroe = new Paloma(esc, { paleta: 'bravia', x: -6.4, z: 0.3, yaw: Math.PI / 2, g: 0.0034, semilla: 3 });
  const pals = ['blanca', 'cafe', 'oscura', 'pinta', 'bravia', 'oscura'];
  const parvada = pals.map((p, i) => {
    const a = -1.5 + i * 0.78 + (r() - 0.5) * 0.25, d = 1.35 + r() * 0.45;
    const L = V3(CONCHA.x + Math.cos(a) * d, 0, CONCHA.z + Math.sin(a) * d);
    const b = new Paloma(esc, { paleta: p, x: L.x, z: L.z, yaw: Math.atan2(CONCHA.x - L.x, CONCHA.z - L.z), g: 0.003, semilla: 30 + i, escala: 0.92 + r() * 0.12 });
    const S = V3(L.x + (r() - 0.3) * 8, 8 + r() * 3, L.z - 4 - r() * 4);
    const sal = V3(0.35 + (r() - 0.5) * 0.5, 0, -1).normalize();
    b.volarExterno(true); b.y = 50; b.pos.set(L.x, 0, L.z);
    return { b, L, S, sal, tL: 10.05 + i * 0.09 + r() * 0.06, tS: 11.85 + i * 0.05 + r() * 0.08, pic: 10.9 + r() * 0.3, fase: r() };
  });
  const pisoton = tenis(esc, { esc: 1.3, arriba: 0x2f6fd6, acento: 0xffd23f, jean: 0x37507a });
  const fondo1 = caminante(esc, { x0: 13, z: -8.5, vel: 6, dir: -1, T: 1.0, arriba: 0x2b2b33, acento: 0xf2c94c, suela: 0xeeeeee, jean: 0x4a4a55 });
  const nino = caminante(esc, { x0: -9, z: -2.6, vel: 14, dir: 1, T: 0.42, t0: 11.2, esc: 0.8, alza: 1.1, sep: 0.6,
    arriba: 0xd8433b, acento: 0xffffff, suela: 0xf2f2f2, jean: 0x2f6fb3 });
  // pluma especial que le cae en la cabeza
  const plumaCab = pluma(0xeeeef2); plumaCab.scale.setScalar(0.9); esc.add(plumaCab);
  // partículas: plumas y polvo
  const plumas = [], polvo = [];
  const geoPolvo = GEO.esfera;
  const soltarPlumas = (c, n, sem, col = [0xf0f0f4, 0xa3acbf, 0x8e97ad]) => {
    const q = azar(sem);
    for (let i = 0; i < n; i++) {
      const m = pluma(col[i % col.length]); m.position.copy(c); esc.add(m);
      plumas.push({ m, v: V3((q() - 0.5) * 3.2, 1.2 + q() * 2.4, (q() - 0.5) * 3.2), w: V3(q() * 6, q() * 6, q() * 6), f: q() * 6 });
    }
  };
  const soltarPolvo = (c, sem) => {
    const q = azar(sem);
    for (let i = 0; i < 16; i++) {
      const a = (i / 16) * 6.28 + q() * 0.3;
      const m = new THREE.Mesh(geoPolvo, toon(0xe8d7bd, { transparent: true, opacity: 0.9 }));
      m.position.set(c.x + Math.cos(a) * 1.2, 0.2, c.z + Math.sin(a) * 1.2); esc.add(m);
      polvo.push({ m, v: V3(Math.cos(a) * (3 + q() * 2), 0.6 + q() * 1.2, Math.sin(a) * (3 + q() * 2)), s: 0.25 + q() * 0.25, edad: 0 });
    }
  };

  const ev = new Set();
  const una = (k, t, t0) => { if (t >= t0 && !ev.has(k)) { ev.add(k); return true; } return false; };
  let sacudida = 0;

  function paso(t, dt) {
    const H_ = heroe;
    // ---- guion de la heroína ----
    if (una('camina', t, 0)) { H_.ir(-2.4, 0.3, 1.25); }
    if (t > 1.25 && t < 1.95) { H_.mirarA = V3(heroe.pos.x - 3, 1.6, -7); H_.mirarLado = 0; } else if (t < 3.3) H_.mirarA = null;
    if (una('pica1', t, 2.35)) H_.picar(2.35);
    if (una('ve', t, 3.3)) { H_.mirarA = CONCHA.clone(); H_.mirarLado = -0.78; }
    if (una('ladea', t, 3.5)) H_.ladeo = 0.35;
    if (una('dilata', t, 3.62)) H_.pupila = 1.5;
    if (una('agacha', t, 4.05)) { H_.sqMeta = 0.82; H_.ladeo = 0; H_.mirarLado = 0; }
    if (una('corre', t, 4.25)) { H_.sqMeta = 1; H_.ir(1.05, 0.35, 3.3); }
    if (una('arriba', t, 5.42)) { H_.mirarA = V3(PISO.x, 4, PISO.z); H_.pupila = 0.45; }
    if (una('impacto', t, 5.7)) {
      H_.saltar(5.72, H_.pos, V3(H_.pos.x - 1.75, 0, H_.pos.z - 0.1), 1.2, 0.68); H_.erizo = 1; H_.aleteo = 0.7;
      soltarPlumas(V3(H_.pos.x, 1.0, H_.pos.z), 12, 7); soltarPolvo(PISO, 9); sacudida = 1;
    }
    if (una('aterriza', t, 6.5)) { H_.erizo = 0; H_.aleteo = 0; H_.yawMeta = 0.05; }
    if (una('mira_cam', t, 6.75)) { H_.mirarA = V3(H_.pos.x, 1.2, H_.pos.z + 5); H_.mirarOjo = V3(H_.pos.x, 0.95, H_.pos.z + 3); H_.pupila = 0.7; }
    if (t > 6.95 && t < 9.3) H_.parpadoBase = 0.7;
    if (una('parp_lento', t, 8.55)) H_.parpadear(8.55, 0.55);
    if (una('va', t, 9.4)) { H_.parpadoBase = 0; H_.mirarOjo = null; H_.mirarA = CONCHA.clone(); H_.yawMeta = null; H_.ir(1.4, 0.3, 1.0); H_.pupila = 1.2; }
    if (una('frena', t, 9.95)) { H_.ir(H_.pos.x + 0.12, H_.pos.z, 0.6); H_.mirarA = V3(CONCHA.x, 2.5, CONCHA.z); H_.pupila = 0.6; }
    if (una('hacia_cam', t, 10.75)) { H_.yawMeta = 0.15; H_.mirarA = V3(H_.pos.x + 0.3, 1.0, H_.pos.z + 5); H_.mirarOjo = V3(H_.pos.x, 1.4, H_.pos.z + 2); }
    if (t > 10.95 && t < 11.7) { H_.tic = 0.55; H_.parpadoBase = 0.45; } else if (t >= 11.7 && t < 11.8) H_.tic = 0;
    if (una('ni_se_inmuta', t, 11.8)) { H_.parpadoBase = 0.62; H_.mirarOjo = V3(H_.pos.x, 1.4, H_.pos.z + 2); }
    if (una('parp2', t, 12.45)) H_.parpadear(12.45, 0.5);
    if (una('sola', t, 12.7)) { H_.parpadoBase = 0; H_.mirarOjo = null; H_.mirarA = CONCHA.clone(); H_.yawMeta = null; H_.ir(3.3, 0.4, 1.5); H_.pupila = 1.3; }
    for (const tp of [14.05, 14.4, 14.75, 15.1]) if (una('pk' + tp, t, tp)) H_.picar(tp);
    if (una('feliz', t, 14.1)) H_.feliz = 1;
    H_.paso(t, dt);
    // ---- parvada ----
    for (const P of parvada) {
      const b = P.b;
      if (t < P.tL - 0.8) { b.y = 60; b.paso(t, dt); continue; }
      if (t < P.tL) {   // bajada en curva con aleteo
        const u = tramo(t, P.tL - 0.8, P.tL), e = salida(u);
        const c = V3().lerpVectors(P.S, P.L, e); c.y = lerp(P.S.y, 0, e) + Math.sin(Math.PI * u) * 1.2 * (1 - u);
        b.pos.set(c.x, 0, c.z); b.y = Math.max(0, c.y);
        b.yaw = Math.atan2(P.L.x - P.S.x, P.L.z - P.S.z); b.abrirMeta = 1; b.aleteo = u > 0.75 ? 0.9 : 0.55; b.alaFrec = u > 0.75 ? 12 : 8;
      } else if (t < P.tS) {
        if (b.modo === 'externo' && b.y < 0.3) { b.y = 0; b.volarExterno(false); b.abrirMeta = 0; b.sq.yd = -6; b.yawMeta = Math.atan2(CONCHA.x - b.pos.x, CONCHA.z - b.pos.z); b.mirarA = CONCHA.clone(); }
        if (t > P.pic && una('pk' + P.pic, t, P.pic)) { b.picar(t); P.pic = t + 0.35 + P.fase * 0.4; }
        if (una('shuffle' + P.tL, t, P.tL + 0.9 + P.fase)) b.ir(lerp(b.pos.x, CONCHA.x, 0.25), lerp(b.pos.z, CONCHA.z, 0.25), 0.8);
      } else {          // despegue en estampida
        if (b.modo !== 'externo') { b.volarExterno(true); b.base = b.pos.clone(); soltarPlumas(V3(b.pos.x, 0.9, b.pos.z), 3, 40 + P.tS * 10, [0xf0f0f4, 0xd8d2ca, 0x8a93a9]); }
        const u = t - P.tS;
        b.pos.copy(b.base).addScaledVector(P.sal, u * 3.5 + u * u * 2.2); b.pos.x += Math.sin(u * 2.5 + P.fase * 6) * 0.6 * u; b.y = u * 3.4 + u * u * 2.6;
        b.yaw = Math.atan2(P.sal.x, P.sal.z); b.abrirMeta = 1; b.aleteo = 0.9; b.alaFrec = 12;
      }
      b.paso(t, dt);
    }
    // ---- tenis que pisa ----
    let py = 30, px = PISO.x;
    if (t >= 5.2 && t < 5.7) py = 9 * Math.pow(1 - tramo(t, 5.2, 5.7), 2.2);
    else if (t >= 5.7 && t < 9.3) py = 0;
    else if (t >= 9.3 && t < 10.4) { const u = tramo(t, 9.3, 9.8); py = 16 * u * u; px = PISO.x + 5 * u; }
    pisoton.position.set(px, py, PISO.z); pisoton.rotation.set(t >= 9.3 && t < 10.4 ? -0.3 * tramo(t, 9.3, 9.6) : 0, -Math.PI / 2 + 0.3, 0, 'YXZ');
    pisoton.visible = py < 25;
    fondo1(t); nino(t);
    // ---- pluma sobre la cabeza ----
    if (t >= 6.9 && plumaCab.parent !== heroe.cabeza) {
      const u = tramo(t, 6.9, 8.35), top = V3(0, 0.3, 0.02).applyEuler(heroe.cabeza.rotation).add(heroe.cabezaW);
      if (u < 1) { plumaCab.position.set(top.x + Math.sin(t * 3.1) * 0.45 * (1 - u), lerp(3.6, top.y, u), top.z + Math.cos(t * 2.3) * 0.2 * (1 - u));
        plumaCab.rotation.set(Math.sin(t * 2.7) * 0.6, t * 1.3, Math.sin(t * 3.3) * 0.5); }
      else if (plumaCab.parent !== heroe.cabeza) { heroe.cabeza.add(plumaCab); plumaCab.position.set(0, 0.4, -0.05); plumaCab.rotation.set(0, Math.PI / 2, 0.4, 'YXZ'); }
    }
    // ---- plumas y polvo ----
    for (const p of plumas) {
      p.v.y -= 2.6 * dt; p.v.multiplyScalar(Math.pow(0.18, dt));
      if (p.v.y < -0.45) p.v.y = -0.45;
      p.m.position.addScaledVector(p.v, dt); p.m.position.x += Math.sin(t * 2.4 + p.f) * 0.4 * dt;
      if (p.m.position.y < 0.02) { p.m.position.y = 0.02; p.m.rotation.x = lerp(p.m.rotation.x, -Math.PI / 2, 0.2); p.v.set(0, 0, 0); p.w.multiplyScalar(0.9); }
      p.m.rotation.x += p.w.x * dt * 0.4; p.m.rotation.y += p.w.y * dt; p.m.rotation.z += p.w.z * dt * 0.3;
    }
    for (const d of polvo) {
      d.edad += dt; d.v.multiplyScalar(Math.pow(0.08, dt)); d.m.position.addScaledVector(d.v, dt);
      const s = d.s * (1 + d.edad * 2.6); d.m.scale.set(s, s * 0.7, s); d.m.material.opacity = clamp(0.9 - d.edad * 0.9, 0, 1);
      d.m.visible = d.edad < 1.1;
    }
    sacudida = Math.max(0, sacudida - dt * 2.5);
  }

  const mirar = V3();
  function plano(s) {
    const h = heroe.pos, cb = heroe.cabezaW;
    if (s < CORTES[1]) { const k = suave(s / CORTES[1]);
      return { p: V3(h.x + 0.9, lerp(1.6, 0.62, k), lerp(9.5, 6.4, k)), l: V3(h.x + 0.7, lerp(1.4, 0.95, k), 0.2), f: 34 }; }
    if (s < CORTES[2]) { const k = suave(tramo(s, 3.5, 4.2));
      const d = lerp(2.5, 1.7, k);
      return { p: V3(cb.x + d * 0.78, cb.y + 0.06, cb.z + d * 0.62), l: V3(cb.x + 0.12, cb.y - 0.05, cb.z), f: 30 }; }
    if (s < CORTES[3]) return { p: V3(h.x - 2.6, 0.45, h.z + 0.95), l: V3(h.x + 3.2, 0.75 + tramo(s, 5.2, 5.6) * 0.6, 0.4), f: 38 };
    if (s < CORTES[4]) { const k = tramo(s, CORTES[3], CORTES[4]);
      return { p: V3(0.9 - k * 0.5, 1.0, 7.6 - k * 0.6), l: V3(0.9 - k * 0.5, 1.35 - k * 0.2, 0.2), f: 38 }; }
    if (s < CORTES[5]) { const k = tramo(s, CORTES[4], CORTES[5]);
      return { p: V3(h.x, 1.5, h.z + 3.4 - k * 0.5), l: V3(h.x, 1.38, h.z), f: 26 }; }
    if (s < CORTES[6]) return { p: V3(1.4, 1.1, 7.6), l: V3(1.9, 1.3 + Math.max(0, 1 - tramo(s, 9.6, 10.2)) * 1.6, 0.2), f: 36 };
    if (s < CORTES[7]) { const k = tramo(s, CORTES[6], CORTES[7]);
      return { p: V3(cb.x + 0.05, cb.y + 0.02, cb.z + 1.45 - k * 0.25), l: V3(cb.x, cb.y, cb.z), f: 28 }; }
    if (s < CORTES[8]) { const k = suave(tramo(s, 11.95, 12.9));
      const cen = V3(); for (const P of parvada) cen.add(P.b.raiz.position); cen.multiplyScalar(1 / parvada.length);
      return { p: V3(0.9, 0.5 + k * 0.4, 7.4), l: V3().lerpVectors(V3(2.6, 0.8, 0.3), cen, k), f: 46 }; }
    const k = tramo(s, CORTES[8], HIST);
    return { p: V3(7.3 - k * 0.3, 1.05, 2.7 - k * 0.2), l: V3(lerp(2.9, 3.6, suave(k * 1.5)), 0.7, 0.35), f: 30 };
  }

  function pintar(t, s) {
    const c = plano(s);
    const n = 0.012, w = s * 0.7;
    c.p.x += ruido1(w, 1) * n; c.p.y += ruido1(w, 2) * n; c.l.x += ruido1(w, 3) * n * 2; c.l.y += ruido1(w, 4) * n * 2;
    if (sacudida > 0) { const a = sacudida * sacudida * 0.18; c.p.y += ruido1(t * 40, 5) * a; c.l.x += ruido1(t * 40, 6) * a; c.l.y += ruido1(t * 40, 7) * a; }
    cam.position.copy(c.p); cam.fov = c.f; cam.updateProjectionMatrix(); cam.lookAt(c.l);
    renderer.render(esc, cam);
  }
  return { paso, pintar, heroe, parvada };
}
