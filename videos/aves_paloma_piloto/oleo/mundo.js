// Mundo del piloto «la paloma» (30-nov-2026): la plaza de la muestra D (kiosco, laureles, faroles, portales, iglesia)
// + lo que pide el guion a ras de suelo: reloj de la iglesia, bancas, jardinera con flores (con su dibujo ultravioleta),
// farol junto a la paloma, y los actores: personas (pasante, niño, barrendero, el señor del suéter verde), gato y halcón.
// Escala: 1 unidad ≈ 50 cm (paloma ≈ 0,65 u; persona ≈ 3,4 u).
import * as THREE from 'three';
import { V3, lienzo, azar, lerp, clamp } from './comun.js';

export const lam = c => new THREE.MeshLambertMaterial({ color: c });
const en = (m, p) => { m.position.copy(p); return m; };
const sh = m => { m.castShadow = m.receiveShadow = true; return m; };
export const SOLD = V3(-40, 11, -60).normalize();
export const Y_ROOF = 6.4, DOMO = [4.2, 2.6], Y_LAN = 10.02;

// --- lugares fijos del piloto ---
export const HP = V3(0, 0, 13);                 // donde vive la blanca
export const FAROL = V3(2.4, 0, 11.0);          // farol junto a ella
export const BANCA1 = V3(-3.4, 0, 10.6);        // banca de las paletas
export const BANCA2 = V3(-6.3, 0, 14.7);        // banca del gato (a 75° de su ojo izquierdo)
export const JARDIN = V3(5.6, 0, 16.4);

export function crearMundo(esc) {
  esc.fog = new THREE.Fog(0xf0b98a, 70, 220);
  const uCielo = { sd: { value: SOLD }, a: { value: new THREE.Color('#5d6fa8') }, b: { value: new THREE.Color('#f39a62') }, c: { value: new THREE.Color('#ffd79a') } };
  const cielo = new THREE.Mesh(new THREE.SphereGeometry(300, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: uCielo,
    vertexShader: `varying vec3 p; void main(){ p = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform vec3 sd, a, b, c; varying vec3 p; void main(){ float h = clamp(p.y * 2.0, 0.0, 1.0);
      vec3 col = mix(c, b, smoothstep(0.0, 0.3, h)); col = mix(col, a, smoothstep(0.3, 1.0, h));
      float s = max(dot(p, sd), 0.0); col += vec3(1.0, 0.85, 0.55) * (pow(s, 60.0) * 1.4 + pow(s, 6.0) * 0.35);
      gl_FragColor = vec4(col, 1.0); }` }));
  esc.add(cielo);
  const hemi = new THREE.HemisphereLight(0xffd9b0, 0x5a4a6a, 1.0); esc.add(hemi);
  const sol = new THREE.DirectionalLight(0xffb878, 3.2); sol.position.copy(SOLD).multiplyScalar(60); esc.add(sol);
  sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 160 }); sol.shadow.bias = -0.0006; sol.shadow.normalBias = 0.04;
  const r = azar(23);
  for (let i = 0; i < 12; i++) { const g = new THREE.Group(); const a = -2.4 + r() * 2.2, d = 160 + r() * 60;
    g.position.set(Math.cos(a) * d, 40 + r() * 35, Math.sin(a) * d); esc.add(g);
    for (let k = 0; k < 5; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(8 + r() * 8, 12, 8), new THREE.MeshBasicMaterial({ color: k % 2 ? 0xffc79a : 0xf6a98a, fog: false }));
      m.position.set(k * 10 - 20, r() * 4, r() * 6); m.scale.y = 0.45; g.add(m); } }
  // plaza
  const suelo = new THREE.Mesh(new THREE.CircleGeometry(120, 64), lam(0xd9b48a)); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; esc.add(suelo);
  for (let k = 1; k < 9; k++) { const a = new THREE.Mesh(new THREE.RingGeometry(5 + k * 3.2, 5.35 + k * 3.2, 64), lam(0xc29a72)); a.rotation.x = -Math.PI / 2; a.position.y = 0.01; a.receiveShadow = true; esc.add(a); }
  // kiosco
  const k = new THREE.Group(); esc.add(k);
  k.add(sh(en(new THREE.Mesh(new THREE.CylinderGeometry(4.9, 5.2, 1.2, 8), lam(0xeadcc2)), V3(0, 0.6, 0))));
  k.add(sh(en(new THREE.Mesh(new THREE.CylinderGeometry(5.6, 5.8, 0.35, 8), lam(0xd8c5a6)), V3(0, 0.17, 0))));
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + Math.PI / 8;
    const c = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.2, 5.2, 10), lam(0x2f5d50))); c.position.set(Math.cos(a) * 4.1, 3.8, Math.sin(a) * 4.1); k.add(c); }
  const bar = sh(new THREE.Mesh(new THREE.TorusGeometry(4.1, 0.08, 6, 48), lam(0x2f5d50))); bar.rotation.x = Math.PI / 2; bar.position.y = 2.3; k.add(bar);
  const corn = sh(new THREE.Mesh(new THREE.CylinderGeometry(4.65, 4.55, 0.32, 48), lam(0xefe3cc))); corn.position.y = Y_ROOF; k.add(corn);
  const domo = sh(new THREE.Mesh(new THREE.SphereGeometry(1, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), lam(0x6aa38c))); domo.scale.set(DOMO[0], DOMO[1], DOMO[0]); domo.position.y = Y_ROOF + 0.12; k.add(domo);
  const lin = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.72, 0.78, 1.0, 16), lam(0xefe3cc))); lin.position.y = Y_LAN - 0.62; k.add(lin);
  const tapa = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.86, 0.86, 0.12, 20), lam(0x6aa38c))); tapa.position.y = Y_LAN - 0.06; k.add(tapa);
  // laureles
  for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2 + 1.3 + Math.PI / 9, d = 18 + (i % 3) * 3;
    const tr = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.5, 4, 8), lam(0x5a3d2e))); tr.position.set(Math.sin(a) * d, 2, Math.cos(a) * d); esc.add(tr);
    const g = new THREE.IcosahedronGeometry(3.6 + r(), 4); const p = g.attributes.position, nn = g.attributes.normal;
    for (let j = 0; j < p.count; j++) { const v = V3().fromBufferAttribute(p, j); v.multiplyScalar(1 + 0.18 * Math.sin(v.x * 1.7 + i) * Math.sin(v.y * 2.1) * Math.cos(v.z * 1.9)); p.setXYZ(j, v.x, v.y, v.z); const u = v.clone().normalize(); nn.setXYZ(j, u.x, u.y, u.z); }
    const cop = sh(new THREE.Mesh(g, lam(i % 2 ? 0x3f7d47 : 0x2f6b3f))); cop.position.set(Math.sin(a) * d, 6.2, Math.cos(a) * d); cop.scale.y = 0.85; esc.add(cop); }
  // faroles (los de la muestra D + el de la paloma)
  const focos = [];
  const farol = (x, z) => { const f = new THREE.Group(); f.position.set(x, 0, z); esc.add(f);
    const p = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.14, 4.2, 8), lam(0x23302c))); p.position.y = 2.1; f.add(p);
    const cap = sh(new THREE.Mesh(new THREE.ConeGeometry(0.5, 0.35, 8), lam(0x23302c))); cap.position.y = 4.85; f.add(cap);
    const l = new THREE.Mesh(new THREE.SphereGeometry(0.38, 12, 8), new THREE.MeshBasicMaterial({ color: 0xffe2a8 })); l.position.y = 4.4; f.add(l);
    focos.push(l); return f; };
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; farol(Math.cos(a) * 10, Math.sin(a) * 10); }
  const farolP = farol(FAROL.x, FAROL.z); const focoP = focos[focos.length - 1];
  const luzP = new THREE.PointLight(0xffd69a, 0, 9, 1.6); luzP.position.set(FAROL.x, 4.3, FAROL.z); esc.add(luzP);
  // portales, casas e iglesia
  const colC = [0xe7a77a, 0xd98f86, 0xe9c58f, 0xc7a7c9, 0xd9b58a];
  for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2, d = 42 + (i % 2) * 4, h = 7 + (i * 7 % 5);
    const b = sh(new THREE.Mesh(new THREE.BoxGeometry(14, h, 8), lam(colC[i % 5]))); b.position.set(Math.cos(a) * d, h / 2, Math.sin(a) * d); b.rotation.y = -a + Math.PI / 2; esc.add(b);
    const fr = new THREE.Mesh(new THREE.BoxGeometry(14.2, 2.4, 8.2), lam(0x8a5a4a)); fr.position.copy(b.position); fr.position.y = 1.4; fr.rotation.copy(b.rotation); esc.add(fr); }
  const ig = new THREE.Group(); ig.position.set(-14, 0, -58); ig.rotation.y = 0.25; esc.add(ig);
  ig.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(18, 20, 10), lam(0xe3b77a)), V3(0, 10, 0))));
  for (const x of [-8, 8]) { ig.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(5, 32, 5), lam(0xe8c08a)), V3(x, 16, 3))));
    ig.add(en(new THREE.Mesh(new THREE.SphereGeometry(2.6, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), lam(0xc77b4a)), V3(x, 32, 3))); }
  ig.add(en(new THREE.Mesh(new THREE.SphereGeometry(5.5, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), lam(0xc77b4a)), V3(0, 20, -2)));
  // reloj de la torre: las 4 de la tarde
  const texR = lienzo(512, 512, (c, w, h) => {
    c.fillStyle = '#f3ead2'; c.beginPath(); c.arc(256, 256, 240, 0, 7); c.fill();
    c.lineWidth = 18; c.strokeStyle = '#3a2a20'; c.stroke();
    c.fillStyle = '#3a2a20'; c.font = 'bold 64px Georgia'; c.textAlign = 'center'; c.textBaseline = 'middle';
    ['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'].forEach((n, i) => { const a = i / 12 * Math.PI * 2;
      c.save(); c.translate(256 + Math.sin(a) * 180, 256 - Math.cos(a) * 180); c.font = `bold ${n.length > 2 ? 44 : 56}px Georgia`; c.fillText(n, 0, 0); c.restore(); });
    const mano = (a, L, g) => { c.lineCap = 'round'; c.lineWidth = g; c.beginPath(); c.moveTo(256, 256); c.lineTo(256 + Math.sin(a) * L, 256 - Math.cos(a) * L); c.stroke(); };
    mano(4 / 12 * Math.PI * 2, 105, 22); mano(0, 160, 13);
    c.beginPath(); c.arc(256, 256, 18, 0, 7); c.fill(); });
  const reloj = new THREE.Mesh(new THREE.CircleGeometry(2.0, 48), new THREE.MeshLambertMaterial({ map: texR }));
  reloj.position.set(8, 24, 5.56); ig.add(reloj);
  const marco = new THREE.Mesh(new THREE.TorusGeometry(2.05, 0.16, 8, 48), lam(0x8a5a3a)); marco.position.copy(reloj.position); ig.add(marco);
  ig.updateMatrixWorld(true);
  const relojW = reloj.getWorldPosition(V3());
  // bancas
  const banca = (p, yaw) => { const g = new THREE.Group(); g.position.copy(p); g.rotation.y = yaw; esc.add(g);
    const m = lam(0x7a4a2e), f = lam(0x2b2a2a);
    for (const z of [-0.25, 0, 0.25]) g.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(3.4, 0.08, 0.22), m), V3(0, 0.9, z))));
    for (const y of [1.35, 1.7]) g.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(3.4, 0.2, 0.07), m), V3(0, y, -0.42))));
    for (const x of [-1.4, 1.4]) { g.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.9, 0.7), f), V3(x, 0.45, 0))));
      g.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.95, 0.08), f), V3(x, 1.35, -0.42)))); }
    return g; };
  banca(BANCA1, 0); banca(BANCA2, Math.atan2(HP.x - BANCA2.x, HP.z - BANCA2.z));
  banca(V3(-9.5, 0, 6.5), 1.1); banca(V3(8.5, 0, 6.8), -1.2);
  // jardinera con flores; cada flor trae su «diana» ultravioleta (solo se ve en modo UV)
  const jar = new THREE.Group(); jar.position.copy(JARDIN); jar.rotation.y = -0.35; esc.add(jar);
  jar.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(3.2, 0.7, 1.3), lam(0xb8653e)), V3(0, 0.35, 0))));
  jar.add(en(new THREE.Mesh(new THREE.BoxGeometry(3.0, 0.08, 1.1), lam(0x4a3326)), V3(0, 0.7, 0)));
  const dianas = [];
  const mDiana = new THREE.MeshBasicMaterial({ color: 0x1a0830, transparent: true, opacity: 0, depthWrite: false });
  const mHalo = new THREE.MeshBasicMaterial({ color: 0xf2dcff, transparent: true, opacity: 0, depthWrite: false });
  for (let i = 0; i < 16; i++) {
    const x = -1.35 + (i % 8) * 0.38 + (r() - 0.5) * 0.1, z = (i < 8 ? -0.25 : 0.25) + (r() - 0.5) * 0.1, h = 0.75 + 0.35 + r() * 0.35;
    const tallo = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.025, h - 0.7, 5), lam(0x3f7d3a)); tallo.position.set(x, 0.7 + (h - 0.7) / 2, z); jar.add(tallo);
    for (let k2 = 0; k2 < 2; k2++) { const hoja = new THREE.Mesh(new THREE.SphereGeometry(0.09, 8, 6), lam(0x4f8a45)); hoja.scale.set(1, 0.25, 0.45);
      hoja.position.set(x + (k2 ? 0.08 : -0.08), 0.82 + r() * 0.15, z); jar.add(hoja); }
    const flor = new THREE.Group(); flor.position.set(x, h, z); flor.rotation.x = -1.2 + (r() - 0.5) * 0.4; flor.rotation.z = (r() - 0.5) * 0.5; jar.add(flor);
    const col = [0xf2d23c, 0xf6f0e0, 0xf2b23c][i % 3];
    for (let p = 0; p < 7; p++) { const a = p / 7 * Math.PI * 2; const pe = new THREE.Mesh(new THREE.SphereGeometry(0.1, 8, 6), lam(col));
      pe.scale.set(0.55, 0.12, 1); pe.position.set(Math.sin(a) * 0.1, 0, Math.cos(a) * 0.1); pe.rotation.y = a; flor.add(pe); }
    const c0 = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), lam(0x8a5a1a)); c0.scale.y = 0.6; flor.add(c0);
    // diana UV: halo claro en las puntas, centro oscuro (como las guías de néctar que solo se ven en ultravioleta)
    const halo = new THREE.Mesh(new THREE.RingGeometry(0.1, 0.21, 24), mHalo); halo.rotation.x = -Math.PI / 2; halo.position.y = 0.025; flor.add(halo);
    const di = new THREE.Mesh(new THREE.CircleGeometry(0.11, 24), mDiana); di.rotation.x = -Math.PI / 2; di.position.y = 0.03; flor.add(di);
  }
  dianas.push(mDiana, mHalo);
  return { cielo: uCielo, hemi, sol, focos, focoP, luzP, farolP, relojW, dianas };
}

// ---------- personas (pintadas: cuerpo de cápsulas, sombrero, bigote) ----------
const piezas = (padre, mat, geo, esc, pos) => { const m = new THREE.Mesh(geo, mat); m.scale.set(...esc); m.position.set(...pos); m.castShadow = true; m.receiveShadow = true; padre.add(m); return m; };
const ESF = new THREE.SphereGeometry(1, 20, 14), CIL = new THREE.CylinderGeometry(1, 1, 1, 14), CAP = new THREE.CapsuleGeometry(1, 1, 6, 12);

export function texCuadros(c1 = '#b0332e', c2 = '#2b2f4a') {
  const t = lienzo(256, 256, (c, w, h) => { c.fillStyle = c1; c.fillRect(0, 0, w, h);
    c.globalAlpha = 0.55; c.fillStyle = c2; for (let i = 0; i < 8; i += 2) { c.fillRect(i * 32, 0, 22, h); c.fillRect(0, i * 32, w, 22); }
    c.globalAlpha = 0.5; c.fillStyle = '#e9d9b8'; for (let i = 1; i < 8; i += 2) { c.fillRect(i * 32 + 12, 0, 4, h); c.fillRect(0, i * 32 + 12, w, 4); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 2); return t;
}

export class Persona {
  constructor(esc, { h = 3.4, piel = 0xd9a07a, torso = 0x3f6f9a, pantalon = 0x3a3f55, zapato = 0x2a2222, sombrero = null, gorra = null, bigote = false, pelo = 0x2a1e18, ancho = 1 } = {}) {
    this.h = h; this.raiz = new THREE.Group(); esc.add(this.raiz);
    this.pos = V3(); this.yaw = 0; this.vel = 0; this.fase = 0; this.pose = 'quieto'; this.t = 0; this.cabezaYaw = 0; this.cabezaPitch = 0;
    const L = 0.47 * h; this.L = L;
    const mP = lam(piel), mT = this.mT = lam(torso), mPa = lam(pantalon), mZ = lam(zapato);
    this.cadera = new THREE.Group(); this.cadera.position.y = L; this.raiz.add(this.cadera);
    this.piernas = [-1, 1].map(s => { const g = new THREE.Group(); g.position.set(0.075 * h * s, 0, 0); this.cadera.add(g);
      piezas(g, mPa, CAP, [0.05 * h, L / 3.3, 0.05 * h], [0, -L * 0.5, 0]);
      piezas(g, mZ, ESF, [0.05 * h, 0.035 * h, 0.1 * h], [0, -L + 0.03 * h, 0.04 * h]); return g; });
    this.torso = new THREE.Group(); this.cadera.add(this.torso);
    piezas(this.torso, mT, ESF, [0.14 * h * ancho, 0.18 * h, 0.09 * h * ancho], [0, 0.16 * h, 0]);
    piezas(this.torso, mPa, ESF, [0.12 * h * ancho, 0.06 * h, 0.08 * h * ancho], [0, 0.01 * h, 0]);
    this.brazos = [-1, 1].map(s => { const g = new THREE.Group(); g.position.set(0.15 * h * s * ancho, 0.29 * h, 0); this.torso.add(g);
      piezas(g, mT, CAP, [0.042 * h, 0.17 * h / 3.3 * 3 / 1.6, 0.042 * h], [0, -0.17 * h, 0]);
      piezas(g, mP, ESF, [0.035 * h, 0.04 * h, 0.035 * h], [0, -0.36 * h, 0]); return g; });
    this.cuello = piezas(this.torso, mP, CIL, [0.035 * h, 0.05 * h, 0.035 * h], [0, 0.34 * h, 0]);
    this.cabeza = new THREE.Group(); this.cabeza.position.y = 0.43 * h; this.cabeza.rotation.order = 'YXZ'; this.torso.add(this.cabeza);
    piezas(this.cabeza, mP, ESF, [0.065 * h, 0.075 * h, 0.07 * h], [0, 0, 0]);
    piezas(this.cabeza, mP, ESF, [0.014 * h, 0.018 * h, 0.02 * h], [0, -0.005 * h, 0.07 * h]);
    const mo = lam(0x1a1414);
    for (const s of [-1, 1]) piezas(this.cabeza, mo, ESF, [0.009 * h, 0.011 * h, 0.006 * h], [0.025 * h * s, 0.012 * h, 0.064 * h]);
    if (bigote) piezas(this.cabeza, lam(0x2a1a12), ESF, [0.035 * h, 0.01 * h, 0.012 * h], [0, -0.025 * h, 0.066 * h]);
    piezas(this.cabeza, lam(pelo), ESF, [0.068 * h, 0.05 * h, 0.072 * h], [0, 0.03 * h, -0.008 * h]);
    if (sombrero !== null) { const ms = lam(sombrero);
      piezas(this.cabeza, ms, CIL, [0.12 * h, 0.008 * h, 0.12 * h], [0, 0.05 * h, 0]);
      piezas(this.cabeza, ms, CIL, [0.065 * h, 0.06 * h, 0.065 * h], [0, 0.08 * h, 0]);
      piezas(this.cabeza, lam(0x6a2a20), CIL, [0.066 * h, 0.012 * h, 0.066 * h], [0, 0.058 * h, 0]); }
    if (gorra !== null) { const mg = lam(gorra);
      piezas(this.cabeza, mg, new THREE.SphereGeometry(1, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), [0.07 * h, 0.06 * h, 0.075 * h], [0, 0.02 * h, 0]);
      piezas(this.cabeza, mg, CIL, [0.06 * h, 0.006 * h, 0.06 * h], [0, 0.022 * h, 0.06 * h]); }
    this.escoba = null; this.celular = null;
  }
  conEscoba() { const g = new THREE.Group(); this.raiz.add(g); const h = this.h;
    const palo = new THREE.Mesh(CIL, lam(0xc49a5a)); palo.scale.set(0.012 * h, 0.6 * h, 0.012 * h); palo.position.y = 0.3 * h; g.add(palo);
    const cerdas = new THREE.Mesh(ESF, lam(0xd9b85a)); cerdas.scale.set(0.09 * h, 0.04 * h, 0.03 * h); cerdas.position.y = 0.02 * h; g.add(cerdas);
    g.position.set(0.05 * h, 0, 0.28 * h); g.rotation.x = 0.45; this.escoba = g; return this; }
  conCelular() { const m = new THREE.Mesh(new THREE.BoxGeometry(0.04 * this.h, 0.07 * this.h, 0.008 * this.h), lam(0x15161a));
    m.position.set(0, -0.37 * this.h, 0.02 * this.h); this.brazos[1].add(m); this.celular = m; return this; }
  mirar(p) { this.mirarA = p ? p.clone() : null; }
  paso(dt) {
    this.t += dt;
    const f = V3(Math.sin(this.yaw), 0, Math.cos(this.yaw));
    this.pos.addScaledVector(f, this.vel * dt);
    const corre = this.pose === 'corre', amp = corre ? 0.95 : this.vel > 0.05 ? 0.42 : 0;
    this.fase += dt * (this.vel / (this.h * (corre ? 0.34 : 0.26))) * Math.PI;
    const sw = Math.sin(this.fase);
    this.raiz.position.set(this.pos.x, Math.abs(Math.cos(this.fase)) * (corre ? 0.08 : 0.03) * this.h * (amp > 0 ? 1 : 0), this.pos.z);
    this.raiz.rotation.y = this.yaw;
    this.piernas[0].rotation.x = sw * amp; this.piernas[1].rotation.x = -sw * amp;
    this.torso.rotation.x = corre ? 0.25 : 0.03;
    const b0 = this.brazos[0], b1 = this.brazos[1];
    b0.rotation.set(0, 0, -0.08); b1.rotation.set(0, 0, 0.08);
    if (corre) { // corre manoteando
      b0.rotation.x = -2.6 + 0.5 * Math.sin(this.t * 14); b1.rotation.x = -2.6 + 0.5 * Math.sin(this.t * 14 + 2);
      b0.rotation.z = -0.5; b1.rotation.z = 0.5;
    } else if (this.escoba) {
      const e = Math.sin(this.t * 3.2);
      b0.rotation.x = -0.75; b1.rotation.x = -0.55; b0.rotation.z = 0.35; b1.rotation.z = -0.15;
      this.escoba.rotation.set(0.5, e * 0.35, e * 0.25); this.torso.rotation.y = e * 0.12;
    } else if (this.celular) { b1.rotation.x = -1.25; b1.rotation.z = 0.35; b0.rotation.x = -sw * amp * 0.8; this.cabezaPitch = 0.45; }
    else if (this.bostezo) { const u = this.bostezo; b0.rotation.x = -2.8 * u; b1.rotation.x = -2.8 * u; b0.rotation.z = -0.3 * u; b1.rotation.z = 0.3 * u; this.cabezaPitch = -0.35 * u; }
    else { b0.rotation.x = -sw * amp * 0.9; b1.rotation.x = sw * amp * 0.9; }
    let cy = this.cabezaYaw, cp = this.cabezaPitch;
    if (this.mirarA) { this.raiz.updateMatrixWorld(true); const l = this.raiz.worldToLocal(this.mirarA.clone());
      l.y -= this.L + 0.43 * this.h; cy = clamp(Math.atan2(l.x, l.z), -1.2, 1.2); cp = clamp(-Math.atan2(l.y, Math.hypot(l.x, l.z)), -0.6, 0.7); }
    this.cabeza.rotation.y = lerp(this.cabeza.rotation.y, cy, 1 - Math.exp(-dt * 8));
    this.cabeza.rotation.x = lerp(this.cabeza.rotation.x, cp, 1 - Math.exp(-dt * 8));
  }
  cabezaW() { this.raiz.updateMatrixWorld(true); return this.cabeza.getWorldPosition(V3()); }
}

// ---------- gato sentado (cola que se mece) ----------
export class Gato {
  constructor(esc, p, yaw = 0, color = 0xd98a3a) {
    const g = this.g = new THREE.Group(); g.position.copy(p); g.rotation.y = yaw; esc.add(g);
    const m = lam(color), mc = lam(0xf2e2c8);
    piezas(g, m, ESF, [0.26, 0.36, 0.3], [0, 0.34, 0]);
    piezas(g, mc, ESF, [0.16, 0.2, 0.12], [0, 0.32, 0.2]);
    this.cab = new THREE.Group(); this.cab.position.set(0, 0.78, 0.1); g.add(this.cab);
    piezas(this.cab, m, ESF, [0.22, 0.19, 0.2], [0, 0, 0]);
    piezas(this.cab, mc, ESF, [0.1, 0.07, 0.07], [0, -0.06, 0.16]);
    for (const s of [-1, 1]) { const o = new THREE.Mesh(new THREE.ConeGeometry(0.08, 0.16, 6), m); o.position.set(0.12 * s, 0.18, -0.01); o.rotation.z = -0.25 * s; this.cab.add(o);
      piezas(this.cab, lam(0xc8d84a), ESF, [0.035, 0.04, 0.02], [0.08 * s, 0.03, 0.18]);
      piezas(this.cab, lam(0x111111), ESF, [0.01, 0.035, 0.012], [0.08 * s, 0.03, 0.198]); }
    for (const s of [-1, 1]) piezas(g, m, ESF, [0.07, 0.07, 0.14], [0.13 * s, 0.05, 0.25]);
    this.cola = []; for (let i = 0; i < 7; i++) this.cola.push(piezas(g, m, ESF, [0.05, 0.05, 0.05], [0, 0.05, -0.3]));
    this.t = 0;
  }
  paso(dt, mirarYaw = 0) {
    this.t += dt;
    for (let i = 0; i < this.cola.length; i++) { const u = i / (this.cola.length - 1);
      const a = Math.sin(this.t * 2.2 - u * 2) * 0.5 * u;
      this.cola[i].position.set(0.25 * u * Math.sin(1.2 * u) + Math.sin(a) * 0.2 * u, 0.05 + 0.5 * u * u, -0.3 - 0.25 * Math.sin(u * 2.5)); }
    this.cab.rotation.y = lerp(this.cab.rotation.y, mirarYaw, 1 - Math.exp(-dt * 4));
  }
}

// ---------- halcón que planea en círculos ----------
export class Halcon {
  constructor(esc, centro, R = 3, alto = 12) {
    this.c = centro.clone(); this.R = R; this.alto = alto; this.t = 0;
    const g = this.g = new THREE.Group(); esc.add(g); g.rotation.order = 'YXZ'; g.scale.setScalar(1.3);
    const m = lam(0x6a4a32), mb = lam(0xc9b08a);
    piezas(g, m, ESF, [0.18, 0.16, 0.6], [0, 0, 0]);
    piezas(g, mb, ESF, [0.15, 0.12, 0.4], [0, -0.05, 0.08]);
    piezas(g, m, ESF, [0.13, 0.12, 0.14], [0, 0.04, 0.55]);
    piezas(g, lam(0xe0b030), new THREE.ConeGeometry(0.04, 0.1, 6), [1, 1, 1], [0, 0.0, 0.7]).rotation.x = Math.PI / 2;
    this.alas = [-1, 1].map(s => { const a = new THREE.Group(); a.position.set(0.12 * s, 0.02, 0.05); g.add(a);
      piezas(a, m, ESF, [0.85, 0.035, 0.3], [0.8 * s, 0, 0]); piezas(a, lam(0x3a2a1e), ESF, [0.35, 0.03, 0.22], [1.45 * s, 0, -0.05]); return { a, s }; });
    const cola = new THREE.Mesh(ESF, m); cola.scale.set(0.22, 0.03, 0.3); cola.position.set(0, 0, -0.62); g.add(cola);
  }
  paso(dt) {
    this.t += dt; const th = this.t * 0.55;
    this.g.position.set(this.c.x + this.R * Math.cos(th), this.alto + 0.4 * Math.sin(this.t * 0.9), this.c.z + this.R * Math.sin(th));
    this.g.rotation.set(0, Math.atan2(-Math.sin(th), Math.cos(th)), 0.35);
    for (const w of this.alas) w.a.rotation.z = w.s * (0.12 + 0.06 * Math.sin(this.t * 2));
  }
}
