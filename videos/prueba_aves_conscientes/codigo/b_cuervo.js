// Muestra B · «El coleccionista» — tinta de cómic sobre papel, animada «a dos» (15 dibujos por segundo) (30-nov-2026).
// Un cuervo aterriza en un cable que se mece, ve brillar una corcholata en la azotea, baja, la estudia con un ojo, se la
// lleva al tinaco y revela su colección de cosas brillantes. Grazna orgulloso al atardecer.
import * as THREE from 'three';
import { toon, elip, conContorno, GEO, V3, suave, tramo, lerp, clamp, ruido1, azar, salida, Resorte } from './comun.js';
import { Paloma } from './paloma.js';
import { Tinta } from './tinta.js';

const FPSD = 15;
export const tiempo = t => Math.floor(t * FPSD + 1e-6) / FPSD;
export const DUR = 13.6;
const CORTES = [0, 2.7, 4.3, 5.1, 6.8, 9.0, 10.3, 12.4];

const CABLE = { a: V3(-40, 10.5, 3), b: V3(40, 11.5, 3), comba: 1.6 };
const XC = 1.5;                              // donde aterriza el cuervo
const CORCHO = V3(-1.2, 0, 7.5);
const TINACO = V3(9, 0, -3), TIN_H = 6.2, TIN_R = 2.8;

function yCable(x, dip, xc) {
  const u = (x - CABLE.a.x) / (CABLE.b.x - CABLE.a.x);
  let y = lerp(CABLE.a.y, CABLE.b.y, u) - CABLE.comba * 4 * u * (1 - u);
  const ancho = 26;
  y -= dip * Math.max(0, 1 - Math.abs(x - xc) / ancho);
  return y;
}

function estrella() {
  const s = new THREE.Shape(); const n = 4;
  for (let i = 0; i <= n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, r = i % 2 ? 0.16 : 1;
    i === 0 ? s.moveTo(Math.cos(a) * r, Math.sin(a) * r) : s.lineTo(Math.cos(a) * r, Math.sin(a) * r); }
  return new THREE.Mesh(new THREE.ShapeGeometry(s), new THREE.MeshBasicMaterial({ color: 0xffffff, side: THREE.DoubleSide }));
}

export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const post = new Tinta(renderer, W, H, { papel: '#f3e6cb', tinta: '#1d1612', grosor: 1.7, sat: 0.66 });
  const esc = new THREE.Scene();
  esc.background = new THREE.Color('#f0b77a');
  const cielo = new THREE.Mesh(new THREE.SphereGeometry(250, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false,
    uniforms: { a: { value: new THREE.Color('#6d5d93') }, b: { value: new THREE.Color('#f2a45f') }, c: { value: new THREE.Color('#ffd9a0') } },
    vertexShader: `varying vec3 p; void main(){ p = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform vec3 a, b, c; varying vec3 p; void main(){ float h = clamp(p.y * 2.2, 0.0, 1.0);
      vec3 col = mix(c, b, smoothstep(0.0, 0.25, h)); col = mix(col, a, smoothstep(0.25, 1.0, h)); gl_FragColor = vec4(col, 1.0); }` }));
  esc.add(cielo);
  esc.fog = new THREE.Fog(0xf2c89a, 60, 200);
  const cam = new THREE.PerspectiveCamera(35, W / H, 0.1, 300);
  esc.add(new THREE.HemisphereLight(0xffd2a8, 0x6a5a7a, 1.0));
  const sol = new THREE.DirectionalLight(0xffc690, 2.6); sol.position.set(-30, 14, -40); esc.add(sol);
  sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -25, right: 25, top: 25, bottom: -25, near: 1, far: 120 }); sol.shadow.bias = -0.0008; sol.shadow.normalBias = 0.05;
  const r = azar(77);
  // sol en el horizonte (detrás de la iglesia)
  const disco = new THREE.Mesh(new THREE.CircleGeometry(9, 40), new THREE.MeshBasicMaterial({ color: 0xfff1c8, fog: false }));
  disco.position.set(-60, 12, -170); disco.lookAt(0, 8, 0); esc.add(disco);
  // azotea
  const losa = new THREE.Mesh(new THREE.BoxGeometry(40, 1, 30), toon(0xcbb9a3)); losa.position.set(2, -0.5, 2); losa.receiveShadow = true; esc.add(losa);
  for (const [x, z, w, d] of [[2, -13, 40, 1], [2, 17, 40, 1], [-18, 2, 1, 30], [22, 2, 1, 30]]) {
    const p = new THREE.Mesh(new THREE.BoxGeometry(w, 2.4, d), toon(0xd9a07a)); p.position.set(x, 1.2, z); p.castShadow = p.receiveShadow = true; esc.add(p);
  }
  // manchas y grietas en la losa
  for (let i = 0; i < 14; i++) { const m = new THREE.Mesh(new THREE.CircleGeometry(0.4 + r() * 1.4, 18), toon(0xb3a089));
    m.rotation.x = -Math.PI / 2; m.position.set(-14 + r() * 32, 0.04 + i * 0.002, -9 + r() * 22); m.scale.y = 0.5 + r(); esc.add(m); }
  // tinaco
  const tin = new THREE.Group(); tin.position.copy(TINACO); esc.add(tin);
  const cuerpoT = new THREE.Mesh(new THREE.CylinderGeometry(TIN_R, TIN_R * 0.92, TIN_H, 32), toon(0x2c2d33)); cuerpoT.position.y = TIN_H / 2; cuerpoT.castShadow = true; tin.add(cuerpoT);
  for (let k = 1; k < 4; k++) { const a = new THREE.Mesh(new THREE.TorusGeometry(TIN_R * (0.94 + k * 0.01), 0.08, 8, 40), toon(0x3a3b42)); a.rotation.x = Math.PI / 2; a.position.y = k * TIN_H / 4; tin.add(a); }
  const tapa = elip(tin, toon(0x34353c), [TIN_R * 1.02, 0.5, TIN_R * 1.02], [0, TIN_H, 0], 0);
  const base = new THREE.Mesh(new THREE.BoxGeometry(TIN_R * 2.4, 0.6, TIN_R * 2.4), toon(0x9f9488)); base.position.y = -0.2; tin.add(base);
  const PILA = TIN_H + 0.42;
  // la colección: corcholatas, monedas, llaves, anillo, canica, botones, cochecito
  const coleccion = new THREE.Group(); coleccion.position.set(TINACO.x, PILA, TINACO.z); esc.add(coleccion);
  const brillos = [0xd8b13a, 0xc9c9cf, 0xc43a2f, 0x2f6fc4, 0xe0a030, 0x6ab04c, 0xb07cc6];
  for (let i = 0; i < 110; i++) {
    const a = r() * 6.28, d = Math.sqrt(r()) * 1.8, x = Math.cos(a) * d, z = Math.sin(a) * d, y = (1.8 - d) * 0.35 + r() * 0.15;
    const k = r(); let m;
    if (k < 0.35) { m = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.1, 18), toon(brillos[i % brillos.length])); }
    else if (k < 0.55) { m = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.06, 20), toon(0xe2bf4a)); }
    else if (k < 0.68) { m = new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.07, 10, 24), toon(0xe6c24c)); }
    else if (k < 0.78) { m = new THREE.Group(); const c = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.06, 8, 20), toon(0xbfc2c8));
      const v = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.05, 0.7), toon(0xbfc2c8)); v.position.z = 0.55; m.add(c, v); c.rotation.x = Math.PI / 2; }
    else if (k < 0.88) { m = new THREE.Mesh(new THREE.SphereGeometry(0.22, 16, 12), toon(0x56b6d8)); }
    else if (k < 0.95) { m = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.08, 6), toon(0xe8e0cf)); }
    else { m = new THREE.Group(); const c = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.35, 0.45), toon(0xd2402f)); c.position.y = 0.25; m.add(c);
      for (const [dx, dz] of [[-0.3, 0.24], [0.3, 0.24], [-0.3, -0.24], [0.3, -0.24]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.08, 12), toon(0x222222)); w.rotation.x = Math.PI / 2; w.position.set(dx, 0.12, dz); m.add(w); } }
    m.scale.setScalar(0.5); m.position.set(x, y, z); m.rotation.set((r() - 0.5) * 0.8, r() * 6, (r() - 0.5) * 0.8);
    m.traverse(o => { if (o.isMesh) o.castShadow = true; }); coleccion.add(m);
  }
  // tendedero con ropa que se mece
  const ropa = [];
  for (const x of [-14, -2]) { const p = new THREE.Mesh(GEO.cilindro, toon(0x8a8f96)); p.scale.set(0.12, 9, 0.12); p.position.set(x, 4.5, -9); esc.add(p); }
  const lin = new THREE.Mesh(GEO.cilindro, toon(0x3a3a3a)); lin.scale.set(0.04, 12, 0.04); lin.rotation.z = Math.PI / 2; lin.position.set(-8, 8.6, -9); esc.add(lin);
  [[-12, 0xd8473b, 2.2, 2.6], [-9.2, 0x3f7fc4, 1.8, 3.4], [-6.6, 0xf0d24a, 2.0, 2.2], [-4.2, 0xf4f1ea, 1.6, 2.0]].forEach(([x, c, w, h], i) => {
    const g = new THREE.Group(); g.position.set(x, 8.6, -9); esc.add(g);
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.12), toon(c, { side: THREE.DoubleSide })); m.position.y = -h / 2; m.castShadow = true; g.add(m);
    ropa.push({ g, f: i * 1.3 });
  });
  // antena de tele
  const ant = new THREE.Group(); ant.position.set(-12, 0, 6); esc.add(ant);
  const mastil = new THREE.Mesh(GEO.cilindro, toon(0x9aa0a8)); mastil.scale.set(0.12, 13, 0.12); mastil.position.y = 6.5; ant.add(mastil);
  for (let k = 0; k < 5; k++) { const v = new THREE.Mesh(GEO.cilindro, toon(0x9aa0a8)); v.scale.set(0.06, 4 - k * 0.55, 0.06); v.rotation.z = Math.PI / 2; v.position.y = 9 + k * 0.8; ant.add(v); }
  // azoteas vecinas, iglesia, cerros
  const colV = [0xe1a57d, 0xd98f86, 0xe7c88f, 0xb8a6c9, 0xc9b28f];
  for (let i = 0; i < 40; i++) {
    const a = r() * 6.28, d = 45 + r() * 70, w = 10 + r() * 16, h = -8 + r() * 12, dd = 10 + r() * 14;
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, 20, dd), toon(colV[i % colV.length])); b.position.set(Math.cos(a) * d, h - 10, Math.sin(a) * d - 20); esc.add(b);
    if (r() < 0.6) { const t = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.5, 3.4, 16), toon(0x2c2d33)); t.position.set(b.position.x + (r() - 0.5) * w * 0.6, h + 1.7, b.position.z); esc.add(t); }
  }
  const igl = new THREE.Group(); igl.position.set(-48, -6, -120); esc.add(igl);
  const nave = new THREE.Mesh(new THREE.BoxGeometry(26, 22, 40), toon(0xe8c49a)); nave.position.y = 11; igl.add(nave);
  const cupula = new THREE.Mesh(new THREE.SphereGeometry(9, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), toon(0xd9a35e)); cupula.position.set(0, 28, 8); igl.add(cupula);
  const tambor = new THREE.Mesh(new THREE.CylinderGeometry(9, 9, 6, 32), toon(0xe8c49a)); tambor.position.set(0, 25, 8); igl.add(tambor);
  const linterna = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 5, 12), toon(0xe8c49a)); linterna.position.set(0, 38.5, 8); igl.add(linterna);
  for (const x of [-10, 10]) { const t = new THREE.Mesh(new THREE.BoxGeometry(7, 42, 7), toon(0xe8c49a)); t.position.set(x, 21, -18); igl.add(t);
    const c = new THREE.Mesh(new THREE.ConeGeometry(4.6, 9, 4), toon(0xd9a35e)); c.position.set(x, 46.5, -18); c.rotation.y = Math.PI / 4; igl.add(c); }
  for (let i = 0; i < 6; i++) { const c = new THREE.Mesh(new THREE.SphereGeometry(60 + r() * 40, 24, 12), toon(0x8d86a8)); c.position.set(-200 + i * 80, -40, -230 - r() * 40); c.scale.y = 0.45; esc.add(c); }
  // cables (dos; el cuervo usa el primero)
  const matCable = toon(0x1b1b1f);
  let geoCable = null;
  const cable = new THREE.Mesh(new THREE.BufferGeometry(), matCable); esc.add(cable);
  const cable2 = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: 30 }, (_, i) => { const x = lerp(-40, 40, i / 29); return V3(x, yCable(x, 0, 0) + 1.6, -0.5); })), 80, 0.06, 6), matCable);
  // corcholata en el piso con destello
  const corcho = new THREE.Group(); corcho.position.copy(CORCHO); esc.add(corcho);
  const cc = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 0.05, 20), toon(0xc8302b)); cc.position.y = 0.025; cc.castShadow = true; corcho.add(cc);
  const ccTop = new THREE.Mesh(new THREE.CircleGeometry(0.08, 16), toon(0xf1d36a)); ccTop.rotation.x = -Math.PI / 2; ccTop.position.y = 0.052; corcho.add(ccTop);
  const destello = estrella(); esc.add(destello);
  // el cuervo
  const cuervo = new Paloma(esc, { paleta: 'cuervo', x: -30, z: CABLE.a.z, yaw: Math.PI / 2, g: 0.0, semilla: 5, escala: 1.35, picoL: 0.44, picoR: 0.09, cera: false, colaL: 1.4 });
  cuervo.volarExterno(true); cuervo.alaFrec = 3.75; cuervo.parpProx = 99;
  const rDip = new Resorte(1.1, 0.12, 0, 0);
  let dip = 0, enCable = false, conCorcho = false, cayendo = null;
  const ev = new Set(); const una = (k, t, t0) => { if (t >= t0 && !ev.has(k)) { ev.add(k); return true; } return false; };

  function paso(t, dt) {
    const C = cuervo;
    // ---- vuelo de llegada (0 → 2.2) ----
    if (t < 2.2) {
      const u = tramo(t, 0, 2.2), e = salida(u);
      const x = lerp(-26, XC, e), y = lerp(17, 0, e) + Math.sin(Math.PI * u) * 1.5;
      C.pos.set(x, 0, CABLE.a.z); C.suelo = yCable(XC, dip, XC); C.y = y; C.yaw = Math.PI / 2 - e * 1.4;
      C.abrirMeta = 1; C.aleteo = u > 0.8 ? 1.0 : 0.6; C.alaFrec = u > 0.8 ? 7.5 : 3.75;
    }
    if (una('posa', t, 2.2)) { C.volarExterno(false); C.y = 0; C.abrirMeta = 0.55; C.aleteo = 0.4; C.alaFrec = 7.5; rDip.yd = -9; enCable = true;
      C.balanceo = 0; C.rBal.yd = 2.6; C.sq.yd = -5; C.yawMeta = 0.12; C.mirarA = V3(XC + 3, 9, 12); }
    if (una('equil', t, 3.0)) { C.abrirMeta = 0; }
    if (una('presume', t, 3.3)) { C.mirarA = V3(XC, 10.8, 20); C.mirarOjo = V3(XC, 12, 20); C.parpadoBase = 0.35; }
    if (una('parp', t, 3.75)) C.parpadear(3.75, 0.2);
    if (una('ve', t, 4.05)) { C.mirarA = CORCHO.clone(); C.mirarLado = 0.8; C.ladeo = 0.45; C.parpadoBase = 0; C.mirarOjo = null; C.pupila = 1.4; }
    // ---- baja a la azotea ----
    if (una('baja', t, 5.1)) { C.ladeo = 0; C.mirarLado = 0; enCable = false;
      C.saltar(5.1, C.pos, V3(CORCHO.x + 1.6, 0, CORCHO.z - 0.9), 1.2, 0.9, 0); rDip.yd = 7; }
    if (una('a_pie', t, 6.05)) { C.yawMeta = Math.atan2(CORCHO.x - C.pos.x, CORCHO.z - C.pos.z); C.mirarA = CORCHO.clone(); }
    if (una('brinco1', t, 6.3)) C.saltar(6.3, C.pos, V3(CORCHO.x + 0.95, 0, CORCHO.z - 0.5), 0.35, 0.22);
    if (una('brinco2', t, 6.65)) C.saltar(6.65, C.pos, V3(CORCHO.x + 0.6, 0, CORCHO.z - 0.15), 0.3, 0.2);
    // ---- examina con un ojo y la levanta ----
    if (una('examina', t, 6.95)) { C.yawMeta = Math.atan2(CORCHO.x - C.pos.x, CORCHO.z - C.pos.z); C.mirarLado = 0.78; C.ladeo = -0.4; }
    if (una('examina2', t, 7.6)) { C.mirarLado = -0.78; C.ladeo = 0.45; }
    if (una('pica', t, 8.15)) { C.mirarLado = 0; C.ladeo = 0; C.picar(8.15); }
    if (una('agarra', t, 8.24)) { conCorcho = true; C.picoInf.add(corcho); corcho.position.set(0, -0.05, 0.36); corcho.rotation.set(-1.2, 0, 0); corcho.scale.setScalar(1 / 1.35); }
    if (una('cam', t, 8.45)) { C.mirarA = cam.position.clone(); C.mirarOjo = cam.position.clone(); C.parpadoBase = 0.25; }
    // ---- al tinaco ----
    if (una('vuela', t, 9.1)) { C.mirarOjo = null; C.parpadoBase = 0; C.mirarA = V3(TINACO.x, PILA + 2, TINACO.z);
      C.saltar(9.1, C.pos, V3(TINACO.x - 0.9, 0, TINACO.z + 1.3), 4.2, 1.05, PILA + 0.1); C.aleteo = 1; C.alaFrec = 3.75; C.abrirMeta = 1; }
    if (una('llega', t, 10.2)) { C.abrirMeta = 0.4; C.aleteo = 0.3; C.alaFrec = 7.5; }
    if (una('pliega', t, 10.5)) { C.abrirMeta = 0; C.aleteo = 0; }
    if (una('suelta', t, 10.55)) { C.yawMeta = -0.7; C.picoAbre = 0.8;
      const wp = corcho.getWorldPosition(V3()); esc.attach(corcho); cayendo = { v: V3(0.3, 0.6, -0.4), y0: PILA + 0.45 }; conCorcho = false; corcho.position.copy(wp); }
    if (una('cierra', t, 10.75)) C.picoAbre = 0;
    if (una('pecho', t, 11.0)) { C.sqMeta = 1.12; C.mirarA = V3(TINACO.x - 6, PILA + 4, TINACO.z + 14); C.parpadoBase = 0.3; }
    for (const [tc, k] of [[11.35, 'gr1'], [11.85, 'gr2'], [12.6, 'gr3']]) {
      if (una(k, t, tc)) { C.picoAbre = 1; C.sq.yd = -4; C.off.set(0, 0.06, 0.16); }
      if (una(k + 'c', t, tc + 0.22)) { C.picoAbre = 0; C.off.set(0, 0, 0); }
    }
    // ---- cable: comba con resorte; el cuervo encima ----
    dip = rDip.paso(enCable ? 0.9 : 0, dt);
    if (enCable) { C.suelo = yCable(XC, dip, XC); C.balanceo = 0; }
    C.paso(t, dt);
    // ---- corcholata que cae a la pila ----
    if (cayendo) { cayendo.v.y -= 9 * dt; corcho.position.addScaledVector(cayendo.v, dt); corcho.rotation.x += dt * 6;
      if (corcho.position.y < cayendo.y0) { corcho.position.y = cayendo.y0; cayendo.v.multiplyScalar(-0.3); cayendo.v.x *= 0.5; cayendo.v.z *= 0.5;
        if (Math.abs(cayendo.v.y) < 0.4) { cayendo = null; corcho.rotation.set(0.15, 0.4, 0.1); } } }
    for (const p of ropa) p.g.rotation.x = Math.sin(t * 1.7 + p.f) * 0.18 + Math.sin(t * 3.1 + p.f) * 0.05;
  }

  function actualizarCable() {
    const pts = Array.from({ length: 64 }, (_, i) => { const x = lerp(-40, 40, i / 63); return V3(x, yCable(x, dip, XC) - 0.06, CABLE.a.z); });
    if (geoCable) geoCable.dispose();
    geoCable = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 160, 0.07, 6); cable.geometry = geoCable;
  }

  function plano(s) {
    const C = cuervo, cb = C.cabezaW, p = C.raiz.position;
    if (s < CORTES[1]) { const k = suave(s / CORTES[1]);
      return { p: V3(lerp(-6, -2, k), lerp(6.5, 8.6, k), 22), l: V3(lerp(-6, XC, k), lerp(11, 10.2, k), 3), f: 38 }; }
    if (s < CORTES[2]) { const k = tramo(s, CORTES[1], CORTES[2]);
      return { p: V3(XC + 1.2, p.y + 1.6, 9.5 - k * 1.2), l: V3(XC, p.y + 1.4, 3), f: 30 }; }
    if (s < CORTES[3]) { const k = suave(tramo(s, CORTES[2], CORTES[3]));
      return { p: V3(lerp(1.0, 0.2, k), lerp(9.5, 4.5, k), lerp(5.5, 7.4, k)), l: CORCHO.clone(), f: lerp(40, 24, k) }; }
    if (s < CORTES[4]) { const k = tramo(s, CORTES[3], CORTES[4]);
      return { p: V3(7.5 - k * 1.5, 2.6, 15), l: V3(lerp(XC, CORCHO.x + 0.6, suave(k * 1.3)), lerp(8, 1.0, suave(k * 1.6)), lerp(3, CORCHO.z, suave(k))), f: 36 }; }
    if (s < CORTES[5]) { const k = tramo(s, CORTES[4], CORTES[5]);
      const foco = V3((cb.x + CORCHO.x) / 2, cb.y * 0.62, (cb.z + CORCHO.z) / 2);
      const f = C.adelante(V3()), lado = V3(f.z, 0, -f.x);
      return { p: foco.clone().addScaledVector(f, 1.6).addScaledVector(lado, -5.4 + k * 0.7).add(V3(0, 0.45, 0)), l: foco, f: 32 }; }
    if (s < CORTES[6]) { const k = tramo(s, CORTES[5], CORTES[6]);
      return { p: V3(-2, 4 + k * 3, 17), l: V3(lerp(CORCHO.x, TINACO.x, suave(k * 1.2)), lerp(1.5, PILA + 1.2, suave(k * 1.2)), 1), f: 40 }; }
    if (s < CORTES[7]) { const k = suave(tramo(s, CORTES[6] + 0.3, CORTES[7]));
      return { p: V3(TINACO.x - 5.2 - k * 2.4, PILA + 1.6 + k * 1.4, TINACO.z + 4.6 + k * 0.8), l: V3(TINACO.x - 0.4, PILA + 1.0, TINACO.z), f: 34 }; }
    const k = suave(tramo(s, CORTES[7], DUR));
    return { p: V3(TINACO.x - 8 - k * 4, PILA + 0.2 + k * 1.2, TINACO.z + 10 + k * 4), l: V3(TINACO.x - 1.5, PILA + 0.6, TINACO.z - 2), f: 38 };
  }

  function pintar(t, s) {
    actualizarCable();
    const c = plano(s);
    c.p.x += ruido1(s * 0.6, 1) * 0.04; c.p.y += ruido1(s * 0.6, 2) * 0.04;
    cam.position.copy(c.p); cam.fov = c.f; cam.updateProjectionMatrix(); cam.lookAt(c.l);
    // destello de la corcholata (de cara a la cámara)
    const brilla = !conCorcho && !cayendo && s > 3.9 && s < 6.9;
    destello.visible = brilla || (s > 10.9 && s < 11.6);
    if (destello.visible) {
      const pos = brilla ? V3(CORCHO.x + 0.05, 0.35, CORCHO.z) : V3(TINACO.x + 0.2, PILA + 0.9, TINACO.z + 0.6);
      destello.position.copy(pos); destello.quaternion.copy(cam.quaternion);
      const pul = 0.35 + 0.35 * Math.abs(Math.sin(s * 6)); destello.scale.setScalar(pul * (s > 4.3 && s < 5.1 ? 1.4 : 1)); destello.rotateZ(s * 1.5);
    }
    post.pintar(esc, cam, Math.floor(t * FPSD));
  }
  return { paso, pintar, cuervo };
}
