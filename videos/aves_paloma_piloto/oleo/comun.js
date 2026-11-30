// Motor común de las muestras «aves conscientes» por código (30-nov-2026).
// Contrato con render3d.py: window.LISTO, window.cuadro(t) → dataURL JPEG, window.DUR.
import * as THREE from 'three';
export { THREE };
const q = new URLSearchParams(location.search);
export const W = +(q.get('w') || 1920), H = +(q.get('h') || 1080);
export const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H);
renderer.outputColorSpace = THREE.SRGBColorSpace;
document.body.appendChild(renderer.domElement);

export const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const tramo = (t, a, b) => clamp((t - a) / (b - a), 0, 1);
export const suave = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
export const salida = x => 1 - Math.pow(1 - clamp(x, 0, 1), 3);
export const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);

export function azar(semilla = 1) {   // mulberry32
  let a = semilla >>> 0;
  return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}
// ruido 1D suave (valor) para cámara en mano y temblores
export function ruido1(x, s = 0) {
  const h = n => { const v = Math.sin(n * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
  const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f);
  return lerp(h(i), h(i + 1), u) * 2 - 1;
}

// Resorte de 2.º orden (f = frecuencia, z = amortiguamiento, r = respuesta inicial; r<0 = anticipación)
export class Resorte {
  constructor(f = 2, z = 0.5, r = 0, x0 = 0) { this.set(f, z, r); this.xp = x0; this.y = x0; this.yd = 0; }
  set(f, z, r) { this.k1 = z / (Math.PI * f); this.k2 = 1 / ((2 * Math.PI * f) ** 2); this.k3 = r * z / (2 * Math.PI * f); }
  paso(x, dt) {
    const xd = (x - this.xp) / dt; this.xp = x;
    const k2 = Math.max(this.k2, 1.1 * (dt * dt / 4 + dt * this.k1 / 2));
    this.y += dt * this.yd; this.yd += dt * (x + this.k3 * xd - this.y - this.k1 * this.yd) / k2; return this.y;
  }
  fijar(x) { this.xp = x; this.y = x; this.yd = 0; }
}
export class Resorte3 {
  constructor(f, z, r, v) { this.x = new Resorte(f, z, r, v.x); this.y = new Resorte(f, z, r, v.y); this.z = new Resorte(f, z, r, v.z); this.v = v.clone(); }
  paso(v, dt) { this.v.set(this.x.paso(v.x, dt), this.y.paso(v.y, dt), this.z.paso(v.z, dt)); return this.v; }
  fijar(v) { this.x.fijar(v.x); this.y.fijar(v.y); this.z.fijar(v.z); this.v.copy(v); }
  set(f, z, r) { this.x.set(f, z, r); this.y.set(f, z, r); this.z.set(f, z, r); }
}

// ---------- materiales toon + contorno de casco invertido ----------
export function rampa(tonos = [70, 150, 215, 255]) {
  const t = new THREE.DataTexture(new Uint8Array(tonos), tonos.length, 1, THREE.RedFormat);
  t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t;
}
const RAMPA = rampa();
export function toon(color, extra = {}) { return new THREE.MeshToonMaterial({ color, gradientMap: RAMPA, ...extra }); }
const _cont = new Map();
export function matContorno(g = 0.003, color = 0x1d1826) {
  const k = g + ':' + color;
  if (!_cont.has(k)) _cont.set(k, new THREE.ShaderMaterial({
    uniforms: { g: { value: g }, c: { value: new THREE.Color(color) } }, side: THREE.BackSide,
    vertexShader: `uniform float g; void main(){ vec4 mv = modelViewMatrix * vec4(position, 1.0);
      vec3 n = normalize(normalMatrix * normal); mv.xyz += n * min(g * -mv.z, 0.08); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform vec3 c; void main(){ gl_FragColor = vec4(c, 1.0); }` }));
  return _cont.get(k);
}
export function conContorno(mesh, g = 0.003, color) {
  const o = new THREE.Mesh(mesh.geometry, matContorno(g, color)); o.castShadow = false; o.receiveShadow = false;
  o.userData.contorno = true; mesh.add(o); return mesh;
}
export const GEO = {
  esfera: new THREE.SphereGeometry(1, 32, 22),
  capsula: new THREE.CapsuleGeometry(1, 1, 8, 16),
  cono: new THREE.ConeGeometry(1, 1, 18, 1),
  cilindro: new THREE.CylinderGeometry(1, 1, 1, 24, 1),
};
export function elip(padre, mat, esc, pos, g = 0.003, sombra = true) {
  const m = new THREE.Mesh(GEO.esfera, mat); m.scale.set(...esc); m.position.set(...pos);
  m.castShadow = sombra; m.receiveShadow = true; if (g) conContorno(m, g); padre.add(m); return m;
}
// cápsula o cilindro entre dos puntos (cuellos, patas, piernas)
const _up = V3(0, 1, 0), _d = V3();
export function entre(mesh, a, b, r, extra = 0) {
  _d.subVectors(b, a); const L = _d.length();
  mesh.position.addVectors(a, b).multiplyScalar(0.5);
  mesh.quaternion.setFromUnitVectors(_up, _d.multiplyScalar(1 / Math.max(L, 1e-6)));
  if (mesh.geometry === GEO.capsula) mesh.scale.set(r, (L + extra) / 3, r); else mesh.scale.set(r, L + extra, r);
}

export function lienzo(w, h, dib) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; dib(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

// ---------- tiempo: remapeo video → historia (cámara lenta) ----------
// tramos = [[t_video_inicio, velocidad], ...] ordenados; antes del primero velocidad 1.
export function remapeo(tramos) {
  return t => { let s = 0, tp = 0, v = 1;
    for (const [ti, vi] of tramos) { if (t <= ti) break; s += (ti - tp) * v; tp = ti; v = vi; }
    return s + (t - tp) * v; };
}

// ---------- arranque ----------
export function iniciar(mod) {
  let est = null, simS = 0;
  const DT = 1 / 120;
  const crear = () => { est = mod.crear({ THREE, renderer, W, H }); simS = 0; window.EST = est; };
  crear();
  const historia = mod.tiempo || (t => t);
  window.DUR = mod.DUR;
  window.cuadro = t => {
    const s = historia(t);
    if (s < simS - 1e-6) crear();
    while (simS + DT <= s + 1e-9) { est.paso(simS, DT); simS += DT; }
    est.pintar(t, s);
    return renderer.domElement.toDataURL('image/jpeg', 0.93);
  };
  window.LISTO = true;
  if (q.has('vivo')) {
    const t0 = performance.now();
    const bucle = () => { const t = ((performance.now() - t0) / 1000) % mod.DUR;
      const s = historia(t); if (s < simS - 1e-6) crear();
      while (simS + DT <= s + 1e-9) { est.paso(simS, DT); simS += DT; } est.pintar(t, s); requestAnimationFrame(bucle); };
    bucle();
  }
}
