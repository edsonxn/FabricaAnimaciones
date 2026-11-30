// Muestra D · «La parvada» — óleo en movimiento al atardecer (30-nov-2026).
// Una parvada de palomas (boids: separación, alineación, cohesión + corriente alrededor del kiosco) da vueltas sin fin.
// Una paloma blanca frena en pleno vuelo, mira a su alrededor («¿por qué damos vueltas?»), se sale y se posa sola en
// la punta del kiosco, en paz… y toda la parvada la sigue, la rodea y la apachurra. El líder que no quería serlo.
import * as THREE from 'three';
import { V3, suave, tramo, lerp, clamp, azar, salida, ruido1 } from './comun.js';
import { Paloma } from './paloma.js';
import { Pintura } from './pintura.js';

export const DUR = 13.8;
const N = 150, B = 0.38;                                   // aves, escala de cada una
const Y_ROOF = 6.4, DOMO = [4.2, 2.6], Y_LAN = 10.02;
const ORB = { R: 9.5, H: 12.2, w: 0.62, th0: 0.6 };
const SOLD = V3(-40, 11, -60).normalize();
const TH_C = 1.3, CD = V3(Math.sin(TH_C), 0, Math.cos(TH_C)), PERP = V3(Math.cos(TH_C), 0, -Math.sin(TH_C));   // eje de la cámara (sol a un lado)
const lam = c => new THREE.MeshLambertMaterial({ color: c });
const en = (m, p) => { m.position.copy(p); return m; };

function orbita(t, lag, h = 0, dr = 0) {
  const th = ORB.th0 + ORB.w * t - lag;
  return V3((ORB.R + dr) * Math.cos(th), ORB.H + h + 1.2 * Math.sin(t * 0.8 + lag * 2), (ORB.R + dr) * Math.sin(th));
}

export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const post = new Pintura(renderer, W, H, { radio: 5.5 });
  const esc = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(42, W / H, 0.1, 400);
  esc.fog = new THREE.Fog(0xf0b98a, 70, 220);
  // cielo con resplandor del sol
  const cielo = new THREE.Mesh(new THREE.SphereGeometry(300, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { sd: { value: SOLD }, a: { value: new THREE.Color('#5d6fa8') }, b: { value: new THREE.Color('#f39a62') }, c: { value: new THREE.Color('#ffd79a') } },
    vertexShader: `varying vec3 p; void main(){ p = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform vec3 sd, a, b, c; varying vec3 p; void main(){ float h = clamp(p.y * 2.0, 0.0, 1.0);
      vec3 col = mix(c, b, smoothstep(0.0, 0.3, h)); col = mix(col, a, smoothstep(0.3, 1.0, h));
      float s = max(dot(p, sd), 0.0); col += vec3(1.0, 0.85, 0.55) * (pow(s, 60.0) * 1.4 + pow(s, 6.0) * 0.35);
      gl_FragColor = vec4(col, 1.0); }` }));
  esc.add(cielo);
  esc.add(new THREE.HemisphereLight(0xffd9b0, 0x5a4a6a, 1.0));
  const sol = new THREE.DirectionalLight(0xffb878, 3.2); sol.position.copy(SOLD).multiplyScalar(60); esc.add(sol);
  sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 160 }); sol.shadow.bias = -0.0006; sol.shadow.normalBias = 0.04;
  const r = azar(23);
  // nubes
  for (let i = 0; i < 12; i++) { const g = new THREE.Group(); const a = -2.4 + r() * 2.2, d = 160 + r() * 60;
    g.position.set(Math.cos(a) * d, 40 + r() * 35, Math.sin(a) * d); esc.add(g);
    for (let k = 0; k < 5; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(8 + r() * 8, 12, 8), new THREE.MeshBasicMaterial({ color: k % 2 ? 0xffc79a : 0xf6a98a, fog: false }));
      m.position.set(k * 10 - 20, r() * 4, r() * 6); m.scale.y = 0.45; g.add(m); } }
  // plaza
  const suelo = new THREE.Mesh(new THREE.CircleGeometry(120, 64), lam(0xd9b48a)); suelo.rotation.x = -Math.PI / 2; suelo.receiveShadow = true; esc.add(suelo);
  for (let k = 1; k < 9; k++) { const a = new THREE.Mesh(new THREE.RingGeometry(5 + k * 3.2, 5.35 + k * 3.2, 64), lam(0xc29a72)); a.rotation.x = -Math.PI / 2; a.position.y = 0.01; a.receiveShadow = true; esc.add(a); }
  // kiosco
  const k = new THREE.Group(); esc.add(k);
  const sh = m => { m.castShadow = m.receiveShadow = true; return m; };
  k.add(sh(en(new THREE.Mesh(new THREE.CylinderGeometry(4.9, 5.2, 1.2, 8), lam(0xeadcc2)), V3(0, 0.6, 0))));
  k.add(sh(en(new THREE.Mesh(new THREE.CylinderGeometry(5.6, 5.8, 0.35, 8), lam(0xd8c5a6)), V3(0, 0.17, 0))));
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + Math.PI / 8;
    const c = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.2, 5.2, 10), lam(0x2f5d50))); c.position.set(Math.cos(a) * 4.1, 1.2 + 2.6, Math.sin(a) * 4.1); k.add(c); }
  const bar = sh(new THREE.Mesh(new THREE.TorusGeometry(4.1, 0.08, 6, 48), lam(0x2f5d50))); bar.rotation.x = Math.PI / 2; bar.position.y = 2.3; k.add(bar);
  const corn = sh(new THREE.Mesh(new THREE.CylinderGeometry(4.65, 4.55, 0.32, 48), lam(0xefe3cc))); corn.position.y = Y_ROOF; k.add(corn);
  const domo = sh(new THREE.Mesh(new THREE.SphereGeometry(1, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), lam(0x6aa38c))); domo.scale.set(DOMO[0], DOMO[1], DOMO[0]); domo.position.y = Y_ROOF + 0.12; k.add(domo);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; const n = sh(new THREE.Mesh(new THREE.TorusGeometry(1, 0.05, 6, 32, Math.PI / 2), lam(0xe6d6b8)));
    n.scale.set(DOMO[0], DOMO[1], 1); n.position.y = Y_ROOF + 0.12; n.rotation.y = -a; k.add(n); }
  const lin = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.72, 0.78, 1.0, 16), lam(0xefe3cc))); lin.position.y = Y_LAN - 0.62; k.add(lin);
  const tapa = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.86, 0.86, 0.12, 20), lam(0x6aa38c))); tapa.position.y = Y_LAN - 0.06; k.add(tapa);
  // árboles (laureles redondos), faroles, bancas
  for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2 + TH_C + Math.PI / 9, d = 16 + (i % 3) * 3;
    const tr = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.5, 4, 8), lam(0x5a3d2e))); tr.position.set(Math.sin(a) * d, 2, Math.cos(a) * d); esc.add(tr);
    const g = new THREE.IcosahedronGeometry(3.6 + r(), 4); const p = g.attributes.position, nn = g.attributes.normal;
    for (let j = 0; j < p.count; j++) { const v = V3().fromBufferAttribute(p, j); v.multiplyScalar(1 + 0.18 * Math.sin(v.x * 1.7 + i) * Math.sin(v.y * 2.1) * Math.cos(v.z * 1.9)); p.setXYZ(j, v.x, v.y, v.z); const u = v.clone().normalize(); nn.setXYZ(j, u.x, u.y, u.z); }
    const cop = sh(new THREE.Mesh(g, lam(i % 2 ? 0x3f7d47 : 0x2f6b3f))); cop.position.set(Math.sin(a) * d, 6.2, Math.cos(a) * d); cop.scale.y = 0.85; esc.add(cop); }
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; const f = new THREE.Group(); f.position.set(Math.cos(a) * 10, 0, Math.sin(a) * 10); esc.add(f);
    const p = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.14, 4.2, 8), lam(0x23302c))); p.position.y = 2.1; f.add(p);
    const l = new THREE.Mesh(new THREE.SphereGeometry(0.38, 12, 8), new THREE.MeshBasicMaterial({ color: 0xffe2a8 })); l.position.y = 4.4; f.add(l); }
  // portales, casas e iglesia alrededor
  const colC = [0xe7a77a, 0xd98f86, 0xe9c58f, 0xc7a7c9, 0xd9b58a];
  for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2, d = 42 + (i % 2) * 4, h = 7 + (i * 7 % 5);
    const b = sh(new THREE.Mesh(new THREE.BoxGeometry(14, h, 8), lam(colC[i % 5]))); b.position.set(Math.cos(a) * d, h / 2, Math.sin(a) * d); b.rotation.y = -a + Math.PI / 2; esc.add(b);
    const fr = new THREE.Mesh(new THREE.BoxGeometry(14.2, 2.4, 8.2), lam(0x8a5a4a)); fr.position.copy(b.position); fr.position.y = 1.4; fr.rotation.copy(b.rotation); esc.add(fr); }
  const ig = new THREE.Group(); ig.position.set(-14, 0, -58); ig.rotation.y = 0.25; esc.add(ig);
  ig.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(18, 20, 10), lam(0xe3b77a)), V3(0, 10, 0))));
  for (const x of [-8, 8]) { ig.add(sh(en(new THREE.Mesh(new THREE.BoxGeometry(5, 32, 5), lam(0xe8c08a)), V3(x, 16, 3))));
    ig.add(en(new THREE.Mesh(new THREE.SphereGeometry(2.6, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), lam(0xc77b4a)), V3(x, 32, 3))); }
  ig.add(en(new THREE.Mesh(new THREE.SphereGeometry(5.5, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), lam(0xc77b4a)), V3(0, 20, -2)));

  // ---- la parvada (instanciada) ----
  const geo = new THREE.SphereGeometry(1, 12, 8);
  const partes = ['cuerpo', 'cabeza', 'cola', 'alaI', 'alaD'].map(n => { const m = new THREE.InstancedMesh(geo, lam(0xffffff), N); m.castShadow = true; m.name = n; esc.add(m); return m; });
  const [mC, mH, mT, mAI, mAD] = partes;
  const tonos = [[0x8e97ad, 0x5c9b8b, 0xa3acbf], [0x7f889f, 0x4f8a7c, 0x98a2b6], [0x9b6f55, 0x7a8e5e, 0xb48466], [0x4b4f5e, 0x3f7d72, 0x5a5fb0], [0xc9c3ba, 0x8d8478, 0xd8d2ca]];
  const aves = [];
  const huecos = [];
  for (let i = 0; i < N; i++) {
    const tn = tonos[i % 7 === 0 ? 2 : i % 5 === 0 ? 3 : i % 9 === 0 ? 4 : i % 2];
    const c = new THREE.Color(tn[0]).offsetHSL(0, 0, (r() - 0.5) * 0.08);
    mC.setColorAt(i, c); mT.setColorAt(i, c); mH.setColorAt(i, new THREE.Color(tn[1])); mAI.setColorAt(i, new THREE.Color(tn[2])); mAD.setColorAt(i, new THREE.Color(tn[2]));
    const lag = r() * 1.6, h = (r() - 0.5) * 3.2, dr = (r() - 0.5) * 4.0;
    const p = orbita(0, lag, h, dr).add(V3((r() - 0.5) * 2, (r() - 0.5) * 2, (r() - 0.5) * 2));
    const th = ORB.th0 - lag;
    aves.push({ p, v: V3(-Math.sin(th), 0, Math.cos(th)).multiplyScalar(ORB.R * ORB.w), lag, h, dr, fase: r() * 6.28, frec: 7 + r() * 2,
      est: 'vuela', yaw: 0, yawPrev: 0, bank: 0, pitch: 0, abre: 1, cab: r() * 6.28, sem: r() * 100 });
  }
  // lugares de aterrizaje: 2 junto a la blanca, el resto en la cornisa y el domo
  const LUG = [];
  LUG.push(PERP.clone().multiplyScalar(0.47).setY(Y_LAN), PERP.clone().multiplyScalar(-0.45).setY(Y_LAN));
  for (let i = 0; i < 64; i++) { const a = i / 64 * Math.PI * 2 + r() * 0.04; LUG.push(V3(Math.cos(a) * 4.42, Y_ROOF + 0.16, Math.sin(a) * 4.42)); }
  while (LUG.length < N) { const ph = 0.3 + r() * 0.72, a = r() * Math.PI * 2;
    const q = V3(DOMO[0] * Math.sin(ph) * Math.cos(a), Y_ROOF + 0.12 + DOMO[1] * Math.cos(ph), DOMO[0] * Math.sin(ph) * Math.sin(a));
    if (LUG.every(o => o.distanceTo(q) > 0.55)) LUG.push(q); }
  const orden = [...Array(N).keys()].slice(2).sort(() => r() - 0.5);
  aves.forEach((a, i) => { a.lugar = LUG[i]; a.tAt = i < 2 ? 9.55 + i * 0.16 : 9.15 + orden.indexOf(i) / (N - 2) * 1.5; });

  // ---- la blanca ----
  const P = new Paloma(esc, { paleta: 'blanca', x: 0, z: 0, yaw: 0, g: 0, semilla: 4, escala: B });
  P.volarExterno(true); P.abrirMeta = 1; P.aleteo = 1; P.alaFrec = 8; P.parpProx = 99;
  const LAGH = 0.75;
  let hTh = 0, gl = null;
  const ev = new Set(); const una = (k, t, t0) => { if (t >= t0 && !ev.has(k)) { ev.add(k); return true; } return false; };
  const _m = new THREE.Matrix4(), _l = new THREE.Matrix4(), _w = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _s = V3();
  const sep = V3(), ali = V3(), coh = V3(), tmp = V3();

  const I0 = aves.reduce((m, a, i) => i > 1 && Math.abs(a.lag - 0.8) + Math.abs(a.h) * 0.2 < Math.abs(aves[m].lag - 0.8) + Math.abs(aves[m].h) * 0.2 ? i : m, 2);
  aves[I0].oculta = true;
  let hA = null, hR = ORB.R, hY = ORB.H, hYaw = 0, camP = V3(0, 50, 0);
  const cen = V3();
  function heroe(t, dt) {
    if (t < 6.3) {
      if (t < 5.0) {
        // vuela DENTRO de la parvada: toma el lugar de una paloma real (que no se dibuja) y la sigue suave
        const g = aves[I0].p, k = 1 - Math.exp(-dt * 7);
        if (hA === null) { hA = Math.atan2(g.z, g.x); hR = Math.hypot(g.x, g.z); hY = g.y; }
        let d = Math.atan2(g.z, g.x) - hA; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
        hA += d * k; hR += (Math.hypot(g.x, g.z) - hR) * k; hY += (g.y - hY) * k;
      } else {
        hA += ORB.w * Math.exp(-(t - 5.0) * 1.8) * dt; hY += 0.3 * dt;
      }
      P.pos.set(hR * Math.cos(hA), 0, hR * Math.sin(hA)); P.y = hY; P.suelo = 0; P.yaw = Math.atan2(-Math.sin(hA), Math.cos(hA));
      if (t > 5.0) { P.aleteo = lerp(1, 0.15, tramo(t, 5.0, 5.5)); P.alaFrec = lerp(8, 5, tramo(t, 5.0, 5.5)); }
      return;
    }
    if (!gl) { const p0 = V3(P.pos.x, P.y, P.pos.z), f = V3(Math.sin(P.yaw), 0, Math.cos(P.yaw));
      const L = V3(0, Y_LAN, 0), lado = V3(L.x - p0.x, 0, L.z - p0.z).normalize();
      gl = { p0, p1: p0.clone().addScaledVector(f, 3.5).add(V3(0, 0.6, 0)), p2: L.clone().addScaledVector(lado, -3.2).add(V3(0, 1.8, 0)), p3: L, t0: 6.3, d: 1.9 }; }
    const u = tramo(t, gl.t0, gl.t0 + gl.d);
    if (u < 1) {
      const e = suave(u), a = 1 - e;
      const q = gl.p0.clone().multiplyScalar(a * a * a).addScaledVector(gl.p1, 3 * a * a * e).addScaledVector(gl.p2, 3 * a * e * e).addScaledVector(gl.p3, e * e * e);
      const d = gl.p1.clone().sub(gl.p0).multiplyScalar(3 * a * a).addScaledVector(gl.p2.clone().sub(gl.p1), 6 * a * e).addScaledVector(gl.p3.clone().sub(gl.p2), 3 * e * e);
      P.pos.set(q.x, 0, q.z); P.y = q.y; P.yaw = Math.atan2(d.x, d.z);
      P.aleteo = u > 0.75 ? 1 : 0.1; P.alaFrec = u > 0.75 ? 10 : 4; P.abrirMeta = 1;
    } else if (una('posa', t, 0)) { P.pos.set(0, 0, 0); P.y = 0; P.suelo = Y_LAN; P.volarExterno(false); P.abrirMeta = 0; P.aleteo = 0; P.sq.yd = -6; P.yawMeta = TH_C + Math.PI / 2; }
  }

  function paso(t, dt) {
    // guion de la blanca
    if (una('frena', t, 5.05)) { P.pupila = 1.5; P.mirarA = V3(0, ORB.H - 3, 0); }
    if (una('mira1', t, 5.5)) P.mirarA = orbita(t + 0.5, 0.2, 1.5);
    if (una('mira2', t, 5.85)) { P.mirarA = orbita(t + 0.5, 1.2, -1.5); P.mirarLado = 0.7; }
    if (una('decide', t, 6.2)) { P.mirarA = V3(0, Y_LAN, 0); P.mirarLado = 0; P.pupila = 1; }
    if (una('paz', t, 8.55)) { P.sqMeta = 1.1; P.parpadoBase = 0.85; P.mirarA = V3(0, Y_LAN + 1.6, 0).addScaledVector(PERP, 6); }
    if (una('oye', t, 9.05)) { P.parpadoBase = 0; P.pupila = 1.5; P.sqMeta = 1; P.mirarA = V3(0, Y_LAN + 4, 0).addScaledVector(PERP, -5); P.mirarLado = 0.6; }
    if (una('apachurre1', t, 9.55 + 0.75)) { P.rBal.yd = 2.5; P.sq.yd = -3; P.off.set(-0.05, 0, 0); }
    if (una('apachurre2', t, 9.71 + 0.75)) { P.rBal.yd = -3; P.sq.yd = -3; P.sqMeta = 1.18; }
    if (una('seco', t, 10.75)) { P.mirarA = cam.position.clone(); P.mirarLado = 0; P.parpadoBase = 0.68; P.pupila = 0.8; }
    if (una('tic', t, 12.1)) { P.tic = 1; }
    if (una('tic2', t, 12.45)) { P.tic = 0; }
    heroe(t, dt);
    P.paso(t, dt);
    // boids
    const hp = V3(0, Y_LAN, 0);
    for (let i = 0; i < N; i++) {
      const a = aves[i];
      if (a.est === 'posado') continue;
      if (a.est === 'vuela' && t >= a.tAt) { a.est = 'aterriza'; a.l0 = a.p.clone(); a.lv = a.v.clone(); a.lt = t; a.ld = i < 2 ? 0.75 : 0.95; }
      if (a.est === 'aterriza') {
        const u = clamp((t - a.lt) / a.ld, 0, 1), D = a.ld, u2 = u * u, u3 = u2 * u;
        const v1 = V3(0, -0.6, 0);
        const np = a.l0.clone().multiplyScalar(2 * u3 - 3 * u2 + 1).addScaledVector(a.lv, D * (u3 - 2 * u2 + u)).addScaledVector(a.lugar, -2 * u3 + 3 * u2).addScaledVector(v1, D * (u3 - u2));
        a.v.copy(np).sub(a.p).divideScalar(dt); a.p.copy(np);
        if (u >= 1) { a.est = 'posado'; a.v.set(0, 0, 0); a.yaw = Math.atan2(hp.x - a.p.x, hp.z - a.p.z) + (i < 2 ? (i ? 1.2 : -1.2) : (r() - 0.5) * 0.6); a.abre = 0; }
        continue;
      }
      // fuerzas
      sep.set(0, 0, 0); ali.set(0, 0, 0); coh.set(0, 0, 0); let na = 0, nc = 0;
      for (let j = 0; j < N; j++) { if (j === i) continue; const b = aves[j]; if (b.est !== 'vuela') continue;
        tmp.subVectors(a.p, b.p); const d2 = tmp.lengthSq();
        if (d2 < 0.8) sep.addScaledVector(tmp, 1 / Math.max(d2, 0.05));
        if (d2 < 6) { ali.add(b.v); na++; }
        if (d2 < 9) { coh.add(b.p); nc++; } }
      const f = V3();
      f.addScaledVector(sep, 2.2);
      if (na) f.addScaledVector(ali.divideScalar(na).sub(a.v), 1.1);
      if (nc) f.addScaledVector(coh.divideScalar(nc).sub(a.p), 0.9);
      // corriente alrededor del kiosco; al final, remolino sobre la blanca
      let obj;
      if (t < 8.7) obj = orbita(t + 0.35, a.lag, a.h, a.dr);
      else { const th = t * 1.4 + a.lag * 3.9; const rr = lerp(5.5, 3.0, tramo(t, 8.7, 10)); obj = V3(rr * Math.cos(th), Y_LAN + 4.8 + a.h * 0.5, rr * Math.sin(th)); }
      tmp.subVectors(obj, a.p); f.addScaledVector(tmp, 1.6);
      // esquivar la blanca mientras vuela entre ellas
      if (t > 4.5 && t < 6.5) { tmp.set(P.pos.x - a.p.x, P.y - a.p.y, P.pos.z - a.p.z); const d2 = tmp.lengthSq(); if (d2 < 2.5) f.addScaledVector(tmp, -4 / Math.max(d2, 0.2)); }
      tmp.subVectors(a.p, camP); { const d2 = tmp.lengthSq(); if (d2 < 7) f.addScaledVector(tmp, 30 / Math.max(d2, 0.3)); }
      if (f.length() > 26) f.setLength(26);
      a.v.addScaledVector(f, dt);
      const sp = a.v.length(); if (sp > 9.5) a.v.setLength(9.5); else if (sp < 5) a.v.setLength(5);
      a.p.addScaledVector(a.v, dt);
      if (a.p.y < Y_ROOF + 3 && t < 8.7) a.p.y += (Y_ROOF + 3 - a.p.y) * dt * 2;
    }
  }

  function dibujarAves(t) {
    for (let i = 0; i < N; i++) {
      const a = aves[i];
      if (a.oculta) { _m.makeScale(0, 0, 0); for (const m of partes) m.setMatrixAt(i, _m); continue; }
      let yaw, pitch = 0, bank = 0, abre, fl;
      if (a.est === 'posado') {
        yaw = a.yaw; abre = 0; fl = 0;
      } else {
        const hz = Math.hypot(a.v.x, a.v.z);
        yaw = Math.atan2(a.v.x, a.v.z); pitch = -Math.atan2(a.v.y, hz) * 0.7;
        let dy = yaw - a.yawPrev; while (dy > Math.PI) dy -= 2 * Math.PI; while (dy < -Math.PI) dy += 2 * Math.PI;
        a.bank = lerp(a.bank, clamp(-dy * 25, -0.9, 0.9), 0.15); bank = a.bank; a.yawPrev = yaw;
        const ate = a.est === 'aterriza' ? clamp((t - a.lt) / a.ld, 0, 1) : 0;
        abre = 1; fl = (0.25 + 0.8 * Math.sin(t * a.frec * Math.PI * 2 * (ate > 0.6 ? 1.5 : 1) + a.fase)) * (a.est === 'aterriza' && ate > 0.97 ? 0.3 : 1);
        if (a.est === 'vuela' && Math.sin(t * 0.9 + a.sem) > 0.55) fl = 0.35 + 0.05 * Math.sin(t * 3 + a.fase);   // planea a ratos
        if (ate > 0.6) pitch = lerp(pitch, -0.6, (ate - 0.6) / 0.4);
      }
      _e.set(pitch, yaw, bank, 'YXZ'); _q.setFromEuler(_e);
      _m.compose(a.p, _q, _s.setScalar(B));
      const po = (m, px, py, pz, sx, sy, sz, ry = 0) => { _l.makeRotationY(ry).setPosition(px, py, pz); _l.scale(V3(sx, sy, sz)); _w.multiplyMatrices(_m, _l); m.setMatrixAt(i, _w); };
      po(mC, 0, 0.75, -0.05, 0.62, 0.55, 0.88);
      const cy = a.est === 'posado' ? 0.35 * Math.sin(t * 0.7 + a.cab) + (Math.sin(t * 1.3 + a.sem) > 0.8 ? 0.5 : 0) : 0;
      if (a.est === 'posado') po(mH, 0, 1.38, 0.5, 0.3, 0.31, 0.34, cy); else po(mH, 0, 1.05, 0.82, 0.28, 0.27, 0.34);
      po(mT, 0, 0.8, -1.12, 0.27, 0.07, 0.46);
      for (const [m, s] of [[mAI, -1], [mAD, 1]]) {
        _l.identity();
        const piv = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(0, s * 0.06 - s * abre * 1.45, s * (-0.05 + abre * fl), 'ZYX')).setPosition(0.5 * s, 1.0, 0.26);
        const inn = new THREE.Matrix4().makeRotationZ(s * abre * 1.35).scale(V3(1, 1, 1 + 0.35 * abre));
        const hij = new THREE.Matrix4().makeTranslation(0, -0.08, -0.5).scale(V3(0.14, 0.36, 0.8));
        _l.multiplyMatrices(piv, inn).multiply(hij); _w.multiplyMatrices(_m, _l); m.setMatrixAt(i, _w);
      }
    }
    for (const m of partes) { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
  }

  function plano(s) {
    const hp = P.raiz.position;
    const L = V3(0, Y_LAN + 0.42, 0);
    if (s < 3.0) { const a = TH_C - 0.12 + s * 0.04; return { p: V3(Math.sin(a) * 31, 16.5 - s * 0.6, Math.cos(a) * 31), l: V3(0, 9.5, 0), f: 42 }; }
    if (s < 6.3) { const th = Math.atan2(hp.z, hp.x) - 0.2, R = Math.hypot(hp.x, hp.z) + 3.4;
      return { p: V3(R * Math.cos(th), hp.y + 0.7, R * Math.sin(th)), l: V3(hp.x, hp.y + 0.25, hp.z), f: 36 }; }
    const cerca = CD.clone().multiplyScalar(3.3).add(V3(0, Y_LAN + 0.75, 0));
    if (s < 8.3) { const k = suave(tramo(s, 7.2, 8.3)), H = V3(hp.x, hp.y + 0.25, hp.z);
      return { p: H.clone().addScaledVector(CD, 6).add(V3(0, 1.2, 0)).lerp(cerca, k), l: H.lerp(L, k * k), f: lerp(36, 30, k) }; }
    if (s < 9.3) return { p: cerca, l: L, f: 30 };
    if (s < 11.6) { const k = suave(tramo(s, 9.3, 9.9)); return { p: cerca.clone().lerp(CD.clone().multiplyScalar(11).add(V3(0, Y_LAN + 3.4, 0)), k), l: L, f: lerp(30, 15, k) }; }
    const k = suave(tramo(s, 11.6, DUR - 0.15));
    return { p: CD.clone().multiplyScalar(lerp(11, 30, k)).add(V3(0, lerp(Y_LAN + 3.4, 23, k), 0)), l: V3(0, lerp(Y_LAN + 0.42, 7.0, k), 0), f: lerp(15, 36, k) };
  }

  function pintar(t, s) {
    dibujarAves(t);
    const c = plano(s);
    c.p.x += ruido1(s * 0.5, 3) * 0.05; c.p.y += ruido1(s * 0.5, 4) * 0.05;
    cam.position.copy(c.p); camP.copy(c.p); cam.fov = c.f; cam.updateProjectionMatrix(); cam.lookAt(c.l);
    const cerca = s > 8.3 && s < 11.5;
    post.pintar(esc, cam, Math.floor(t * 30), cerca ? 6.0 : 8.5);
  }
  return { paso, pintar, blanca: P };
}
