// Muestra C · «Nivel 1-1: el mercado» — pixel art de videojuego de plataformas (30-nov-2026).
// Un zanate que cobró conciencia ve la calle como un nivel: migajas que dan puntos, un toldo que rebota, un aventón en
// el techo de un coche, un letrero que obliga a agacharse, la tortilla completa del puesto de tacos, la mano del taquero
// y la pose de victoria en el poste… durante la cual se le cae la tortilla (−500).
import * as THREE from 'three';
import { toon, elip, GEO, V3, suave, tramo, lerp, clamp, azar, salida, Resorte } from './comun.js';
import { Paloma } from './paloma.js';
import { Pixel } from './pixel.js';

export const DUR = 15.0;
const ALTO = 10;                                    // unidades visibles en vertical (cámara ortográfica)
const CARRO = { x0: 19.2, techo: 2.62, arranca: 6.55, v: 5.5, z: 2.2 };
const LETRERO_X = 25.6, MOSTR = { x0: 29.2, x1: 33.6, y: 2.0 }, TORT_X = 31.7, POSTE = { x: 37.0, y: 7.0 };

function xCarro(t) {
  if (t < CARRO.arranca) return CARRO.x0;
  const u = t - CARRO.arranca, a = 5;               // acelera hasta v y sigue
  const ta = CARRO.v / a;
  return CARRO.x0 + (u < ta ? 0.5 * a * u * u : 0.5 * a * ta * ta + CARRO.v * (u - ta));
}

export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.BasicShadowMap;
  const px = new Pixel(renderer, W, H, { div: 6, dith: 0.075, umbral: 0.9 });
  const esc = new THREE.Scene();
  const asp = W / H;
  const cam = new THREE.OrthographicCamera(-ALTO * asp / 2, ALTO * asp / 2, ALTO / 2, -ALTO / 2, 0.1, 100);
  cam.position.set(4, 4.4, 30);
  esc.add(new THREE.HemisphereLight(0xfff2dc, 0x7a6a9a, 1.25));
  const sol = new THREE.DirectionalLight(0xfff0d0, 2.2); sol.position.set(-8, 14, 12); esc.add(sol); esc.add(sol.target);
  sol.castShadow = true; sol.shadow.mapSize.set(1024, 1024);
  Object.assign(sol.shadow.camera, { left: -16, right: 16, top: 12, bottom: -6, near: 1, far: 60 }); sol.shadow.bias = -0.002;
  const r = azar(41);
  // cielo: degradado (el tramado de la paleta lo convierte en bandas de píxel)
  const cielo = new THREE.Mesh(new THREE.PlaneGeometry(400, 60), new THREE.ShaderMaterial({ depthWrite: false,
    uniforms: { a: { value: new THREE.Color('#3b78c4') }, b: { value: new THREE.Color('#bfe6ef') } },
    vertexShader: `varying float y; void main(){ y = uv.y; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform vec3 a, b; varying float y; void main(){ gl_FragColor = vec4(mix(b, a, smoothstep(0.42, 0.75, y)), 1.0); }` }));
  cielo.position.set(0, 10, -60); esc.add(cielo);
  // nubes y cerros (parallax)
  const lejos = new THREE.Group(); esc.add(lejos);
  for (let i = 0; i < 9; i++) { const n = new THREE.Group(); n.position.set(-20 + i * 14 + r() * 5, 9 + r() * 3, -50); lejos.add(n);
    for (let k = 0; k < 4; k++) { const b = new THREE.Mesh(new THREE.SphereGeometry(1.2 + r(), 10, 8), new THREE.MeshBasicMaterial({ color: 0xf4f1e6 }));
      b.position.set(k * 1.4 - 2, (k % 2) * 0.5, 0); b.scale.y = 0.6; n.add(b); } }
  const cerros = new THREE.Group(); esc.add(cerros);
  for (let i = 0; i < 10; i++) { const c = new THREE.Mesh(new THREE.SphereGeometry(9 + r() * 5, 16, 8), toon(i % 2 ? 0x2f8f6b : 0x1f4f4a));
    c.position.set(-25 + i * 13, -3, -40); c.scale.y = 0.55; cerros.add(c); }
  const igl = new THREE.Group(); igl.position.set(30, 2, -38); cerros.add(igl);
  const nave = new THREE.Mesh(new THREE.BoxGeometry(6, 5, 3), toon(0xe8c095)); nave.position.y = 2.5; igl.add(nave);
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1.8, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), toon(0xf29a3a)); cup.position.set(-0.8, 5, 0); igl.add(cup);
  const torre = new THREE.Mesh(new THREE.BoxGeometry(1.4, 8, 1.4), toon(0xe8c095)); torre.position.set(2.2, 4, 0); igl.add(torre);
  const pic = new THREE.Mesh(new THREE.ConeGeometry(1, 2, 4), toon(0xf29a3a)); pic.position.set(2.2, 9, 0); pic.rotation.y = Math.PI / 4; igl.add(pic);
  // fachadas de colores (fondo del nivel)
  const cols = [0xef6fa3, 0xf7d65a, 0x6fc3e0, 0xf29a3a, 0x7cc35a, 0x8a3f8f, 0xe0533f, 0x5a5fb0];
  let fx = -12;
  for (let i = 0; fx < 52; i++) {
    const w = 4 + r() * 4, h = 5.5 + r() * 3.5, c = cols[i % cols.length];
    const f = new THREE.Mesh(new THREE.BoxGeometry(w, h, 1), toon(c)); f.position.set(fx + w / 2, h / 2, -4.5); esc.add(f);
    const cor = new THREE.Mesh(new THREE.BoxGeometry(w + 0.2, 0.35, 1.2), toon(0xf4f1e6)); cor.position.set(fx + w / 2, h, -4.4); esc.add(cor);
    for (let k = 0; k < Math.floor(w / 2); k++) {
      const v = new THREE.Mesh(new THREE.BoxGeometry(0.9, 1.4, 0.2), toon(0x2b2350)); v.position.set(fx + 1.1 + k * 2, h - 2.2, -3.95); esc.add(v);
      const m = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.2, 0.3), toon(0xf4f1e6)); m.position.set(fx + 1.1 + k * 2, h - 3.0, -3.9); esc.add(m);
    }
    if (r() < 0.6) { const p = new THREE.Mesh(new THREE.BoxGeometry(1.3, 2.4, 0.2), toon(0x7a4a2e)); p.position.set(fx + w * 0.3, 1.2, -3.95); esc.add(p); }
    fx += w;
  }
  // banqueta y calle
  const piso = new THREE.Mesh(new THREE.BoxGeometry(140, 1, 8), toon(0xa7a0ad)); piso.position.set(20, -0.5, -0.5); piso.receiveShadow = true; esc.add(piso);
  for (let x = -12; x < 60; x += 2) { const j = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.02, 8), toon(0x6b6370)); j.position.set(x, 0.01, -0.5); esc.add(j); }
  // papel picado (dos tiras que se mecen)
  const picado = [];
  for (const [x0, x1, y] of [[-6, 14, 7.6], [14, 34, 8.2], [34, 54, 7.8]]) {
    const n = Math.floor((x1 - x0) / 1.1);
    for (let k = 0; k < n; k++) { const x = x0 + k * 1.1 + 0.5, u = (x - x0) / (x1 - x0), yy = y - Math.sin(Math.PI * u) * 1.0;
      const b = new THREE.Mesh(new THREE.PlaneGeometry(0.8, 0.9), toon(cols[(k + Math.floor(x0)) % cols.length], { side: THREE.DoubleSide }));
      b.position.set(x, yy - 0.45, -2.2); esc.add(b); picado.push({ b, f: k * 0.7, y: yy }); }
  }
  // ---- objetos del nivel ----
  const migas = [4.3, 5.7].map(x => { const m = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.12, 0.2), toon(0xe8c095)); m.position.set(x, 0.06, 0.15); m.castShadow = true; esc.add(m); return m; });
  const caja = new THREE.Mesh(new THREE.BoxGeometry(1.5, 1.2, 1.4), toon(0xb77a4c)); caja.position.set(9.2, 0.6, 0); caja.castShadow = caja.receiveShadow = true; esc.add(caja);
  for (const y of [0.3, 0.9]) { const l = new THREE.Mesh(new THREE.BoxGeometry(1.55, 0.08, 1.45), toon(0x7a4a2e)); l.position.set(9.2, y, 0); esc.add(l); }
  // puesto con toldo elástico
  const puesto = new THREE.Group(); puesto.position.set(12.8, 0, -0.4); esc.add(puesto);
  for (const dx of [-1.9, 1.9]) { const p = new THREE.Mesh(GEO.cilindro, toon(0x6b6370)); p.scale.set(0.09, 3.0, 0.09); p.position.set(dx, 1.5, 0); puesto.add(p); }
  const mesa = new THREE.Mesh(new THREE.BoxGeometry(3.6, 1.1, 1.4), toon(0x7cc35a)); mesa.position.set(0, 0.55, 0); mesa.castShadow = true; puesto.add(mesa);
  for (let k = 0; k < 6; k++) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.24, 8, 6), toon([0xe0533f, 0xf29a3a, 0xf7d65a][k % 3])); f.position.set(-1.3 + k * 0.52, 1.25, 0.1); puesto.add(f); }
  const toldo = new THREE.Group(); toldo.position.set(0, 3.0, 0); puesto.add(toldo);
  for (let k = 0; k < 7; k++) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.12, 1.8), toon(k % 2 ? 0xf4f1e6 : 0xef6fa3)); t.position.set(-1.86 + k * 0.62, 0, 0); t.castShadow = true; toldo.add(t); }
  const rToldo = new Resorte(3.5, 0.18, 0, 0);
  const papita = new THREE.Mesh(new THREE.ConeGeometry(0.32, 0.12, 3), toon(0xf7d65a)); papita.rotation.x = Math.PI / 2; papita.position.set(15.6, 6.6, 0); esc.add(papita);
  // coche
  const carro = new THREE.Group(); esc.add(carro);
  const cuerpoC = new THREE.Mesh(new THREE.BoxGeometry(4.4, 1.25, 1.9), toon(0xe0533f)); cuerpoC.position.y = 1.0; cuerpoC.castShadow = true; carro.add(cuerpoC);
  const cabina = new THREE.Mesh(new THREE.SphereGeometry(1.3, 14, 10, 0, Math.PI * 2, 0, Math.PI / 2), toon(0xe0533f)); cabina.position.set(-0.2, 1.6, 0); cabina.scale.set(1.25, 0.8, 0.75); carro.add(cabina);
  const vid = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.6, 1.95), toon(0x6fc3e0)); vid.position.set(-0.2, 2.0, 0); carro.add(vid);
  const ruedas = [-1.4, 1.4].map(dx => { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 2.0, 10), toon(0x140f1f)); w.rotation.x = Math.PI / 2; w.position.set(dx, 0.45, 0); carro.add(w);
    const rin = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.12, 2.05), toon(0xa7a0ad)); w.add(rin); rin.rotation.x = Math.PI / 2; return w; });
  const faro = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.3, 0.4), toon(0xf7d65a)); faro.position.set(2.2, 1.2, 0.5); carro.add(faro);
  // letrero colgante «TACOS >» (hay que agacharse)
  const cl = document.createElement('canvas'); cl.width = 64; cl.height = 20; const cx = cl.getContext('2d');
  cx.fillStyle = '#f7d65a'; cx.fillRect(0, 0, 64, 20); cx.fillStyle = '#c22e4e'; cx.font = 'bold 15px monospace'; cx.textBaseline = 'middle'; cx.fillText('TACOS >', 3, 11);
  const tl = new THREE.CanvasTexture(cl); tl.minFilter = tl.magFilter = THREE.NearestFilter;
  const letrero = new THREE.Group(); letrero.position.set(LETRERO_X, 5.6, CARRO.z); esc.add(letrero);
  const tabla = new THREE.Mesh(new THREE.BoxGeometry(3.0, 0.95, 0.12), [toon(0x7a4a2e), toon(0x7a4a2e), toon(0x7a4a2e), toon(0x7a4a2e), new THREE.MeshToonMaterial({ map: tl }), toon(0x7a4a2e)]);
  tabla.position.y = -1.0; letrero.add(tabla);
  for (const dx of [-1.2, 1.2]) { const c = new THREE.Mesh(GEO.cilindro, toon(0x3a2a2e)); c.scale.set(0.03, 0.6, 0.03); c.position.set(dx, -0.3, 0); letrero.add(c); }
  const viga = new THREE.Mesh(new THREE.BoxGeometry(12, 0.25, 0.25), toon(0x3a2a2e)); viga.position.set(LETRERO_X, 5.65, CARRO.z); esc.add(viga);
  const rLet = new Resorte(2.2, 0.15, 0, 0);
  // puesto de tacos
  const tacos = new THREE.Group(); esc.add(tacos);
  const mostr = new THREE.Mesh(new THREE.BoxGeometry(MOSTR.x1 - MOSTR.x0, MOSTR.y, 1.5), toon(0xf4f1e6)); mostr.position.set((MOSTR.x0 + MOSTR.x1) / 2, MOSTR.y / 2, -0.1); mostr.castShadow = mostr.receiveShadow = true; tacos.add(mostr);
  const faldon = new THREE.Mesh(new THREE.BoxGeometry(MOSTR.x1 - MOSTR.x0 + 0.05, 0.6, 1.55), toon(0x2f8f6b)); faldon.position.set((MOSTR.x0 + MOSTR.x1) / 2, 1.6, -0.1); tacos.add(faldon);
  for (const dx of [MOSTR.x0 + 0.1, MOSTR.x1 - 0.1]) { const p = new THREE.Mesh(GEO.cilindro, toon(0x6b6370)); p.scale.set(0.09, 4.6, 0.09); p.position.set(dx, 2.3, -0.6); tacos.add(p); }
  for (let k = 0; k < 8; k++) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.14, 2.0), toon(k % 2 ? 0xf7d65a : 0xc22e4e)); t.position.set(MOSTR.x0 - 0.3 + k * 0.62, 4.65, -0.3); tacos.add(t); }
  const salsas = [[30.0, 0xc22e4e], [30.35, 0x2f8f6b]].map(([x, c]) => { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.15, 0.55, 8), toon(c)); b.position.set(x, MOSTR.y + 0.28, 0.25); tacos.add(b); return b; });
  const comal = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 0.08, 16), toon(0x3a2a2e)); comal.position.set(32.9, MOSTR.y + 0.05, -0.2); tacos.add(comal);
  const pila = []; for (let k = 0; k < 5; k++) { const t = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.05, 14), toon(0xe8c095)); t.position.set(TORT_X, MOSTR.y + 0.03 + k * 0.055, 0.2); tacos.add(t); pila.push(t); }
  const tortilla = pila[4];
  // la mano del taquero (entra desde la derecha)
  const brazo = new THREE.Group(); esc.add(brazo);
  const manga = new THREE.Mesh(GEO.capsula, toon(0x3b78c4)); manga.scale.set(0.42, 6, 0.42); manga.rotation.z = Math.PI / 2; manga.position.set(6.4, 0.05, 0); brazo.add(manga);
  const puno = new THREE.Mesh(GEO.cilindro, toon(0xf4f1e6)); puno.scale.set(0.5, 0.35, 0.5); puno.rotation.z = Math.PI / 2; puno.position.set(0.75, 0.05, 0); brazo.add(puno);
  const mano = elip(brazo, toon(0xb77a4c), [0.55, 0.28, 0.5], [0, 0, 0], 0);
  for (let k = 0; k < 4; k++) elip(brazo, toon(0xb77a4c), [0.32, 0.12, 0.1], [-0.6, -0.02, -0.3 + k * 0.2], 0);
  // poste de luz (meta)
  const poste = new THREE.Group(); poste.position.set(POSTE.x, 0, -0.2); esc.add(poste);
  const fuste = new THREE.Mesh(GEO.cilindro, toon(0x2b2350)); fuste.scale.set(0.16, POSTE.y - 0.5, 0.16); fuste.position.y = (POSTE.y - 0.5) / 2; poste.add(fuste);
  const cabezaP = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.5, 0.7), toon(0x2b2350)); cabezaP.position.y = POSTE.y - 0.25; poste.add(cabezaP);
  const foco = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.15, 0.5), toon(0xf7d65a)); foco.position.y = POSTE.y - 0.55; poste.add(foco);
  // chispas de recoger
  const chispas = [];
  function chispa(p, c = 0xf7d65a, n = 7) { for (let k = 0; k < n; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.16, 0.16), new THREE.MeshBasicMaterial({ color: c }));
    m.position.copy(p); esc.add(m); const a = k / n * Math.PI * 2; chispas.push({ m, v: V3(Math.cos(a) * 3, Math.sin(a) * 3 + 1, 0), vida: 0.45 }); } }
  // ---- el zanate ----
  const Z = new Paloma(esc, { paleta: 'zanate', x: 0.5, z: 0.15, yaw: Math.PI / 2, g: 0, semilla: 9, escala: 1.15, picoL: 0.4, picoR: 0.06, cera: false, colaL: 2.1 });
  Z.parpProx = 0.9;
  const pops = [];   // textos que suben (+10…)
  let puntos = 0, mostrado = 0, banner = null, conTort = false, cayendoT = null, sacudir = 0, montado = false, vCarro = 0;
  const ev = new Set(); const una = (k, t, t0) => { if (t >= t0 && !ev.has(k)) { ev.add(k); return true; } return false; };
  const sumar = (n, p, txt, col = '#f7d65a') => { puntos += n; pops.push({ txt: txt || (n > 0 ? '+' + n : '' + n), p: p.clone(), t: 0, col }); };

  function paso(t, dt) {
    const pz = V3(Z.pos.x, Z.suelo + 1.6, 0);
    if (una('anda', t, 1.5)) Z.ir(4.05, 0.15, 1.7);
    if (una('m1', t, 2.35)) Z.picar(2.35);
    if (una('m1b', t, 2.45)) { migas[0].visible = false; chispa(migas[0].position, 0xe8c095, 5); sumar(10, V3(4.3, 1.8, 0)); }
    if (una('anda2', t, 2.65)) Z.ir(5.45, 0.15, 1.7);
    if (una('m2', t, 3.2)) Z.picar(3.2);
    if (una('m2b', t, 3.3)) { migas[1].visible = false; chispa(migas[1].position, 0xe8c095, 5); sumar(10, V3(5.7, 1.8, 0)); }
    if (una('anda3', t, 3.5)) Z.ir(8.05, 0.15, 2.0);
    if (una('s1', t, 4.65)) Z.saltar(4.65, Z.pos, V3(9.1, 0, 0.15), 1.3, 0.42, 1.2);
    if (una('s2', t, 5.2)) Z.saltar(5.2, Z.pos, V3(12.6, 0, 0.15), 1.6, 0.55, 3.06);
    if (una('rebota', t, 5.75)) { rToldo.yd = -6; Z.saltar(5.75, Z.pos, V3(19.4, 0, CARRO.z), 3.9, 1.05, CARRO.techo); banner = { txt: 'BOING!', t0: t, col: '#ef6fa3', dur: 0.7 }; }
    if (una('papita', t, 6.12)) { papita.visible = false; chispa(papita.position, 0xf7d65a, 8); sumar(50, V3(15.6, 7.2, 0)); }
    if (una('sobre_carro', t, 6.8)) { Z.volarExterno(true); Z.y = 0; Z.suelo = CARRO.techo; montado = true; Z.mirarA = V3(40, 3.5, 0); }
    if (una('aventon', t, 6.95)) banner = { txt: 'AVENTÓN! x2', t0: t, col: '#7cc35a', dur: 1.1 };
    // agacharse bajo el letrero
    const dl = LETRERO_X - Z.pos.x;
    if (montado) Z.sqMeta = dl < 2.6 && dl > -1.4 ? 0.62 : 1;
    if (montado && dl < 2.6 && una('agacha', t, 0)) { Z.parpadoBase = 0.55; banner = { txt: 'AGÁCHATE!', t0: t, col: '#f29a3a', dur: 0.7 }; }
    if (montado && dl < -1.4 && una('pasa', t, 0)) { Z.parpadoBase = 0; rLet.yd = 3.5; sumar(100, V3(LETRERO_X, 5.8, 0), '+100 AGACHADO'); }
    if (una('brinca_m', t, 8.85)) { montado = false; Z.volarExterno(false); Z.sqMeta = 1; Z.saltar(8.85, Z.pos, V3(30.4, 0, 0.15), 1.5, 0.55, MOSTR.y); }
    if (una('a_tort', t, 9.5)) Z.ir(TORT_X - 0.75, 0.15, 1.6);
    if (una('pica_t', t, 9.95)) Z.picar(9.95);
    if (una('toma_t', t, 10.04)) { conTort = true; Z.picoInf.attach(tortilla); tortilla.position.set(0, -0.06, 0.42); tortilla.rotation.set(0, 0, 0.0); sumar(500, V3(TORT_X, 3.6, 0), '+500 TORTILLA!'); chispa(V3(TORT_X, 2.4, 0.2), 0xf4f1e6, 8); }
    if (una('huye', t, 10.42)) { Z.saltar(10.42, Z.pos, V3(POSTE.x - 0.1, 0, 0.15), 2.4, 0.85, POSTE.y); Z.mirarA = null; }
    if (una('plaf', t, 10.62)) { sacudir = 0.35; pops.push({ txt: 'PLAF!', p: V3(TORT_X - 0.4, 3.4, 0), t: 0, col: '#e0533f', big: true }); salsas.forEach((s, i) => s.userData.vy = 2.5 + i); }
    if (una('meta', t, 11.3)) { banner = { txt: 'NIVEL SUPERADO!', t0: t, col: '#f7d65a', dur: 99 }; Z.yawMeta = Math.PI / 2 - 0.5; }
    if (una('pose', t, 11.55)) { Z.mirarA = V3(POSTE.x + 0.6, 30, 0.15); Z.sqMeta = 1.14; Z.colaArriba = 0.55; Z.erizo = 1; }
    if (una('canta', t, 12.15)) { Z.picoAbre = 1; Z.off.set(0, 0.08, 0.1); }
    if (una('suelta', t, 12.2)) { conTort = false; esc.attach(tortilla); cayendoT = { v: V3(0.4, 1.2, 0), w: 7 }; }
    if (una('canta_f', t, 12.95)) { Z.picoAbre = 0; Z.off.set(0, 0, 0); Z.erizo = 0; Z.sqMeta = 1; Z.colaArriba = 0; }
    if (una('menos', t, 13.0)) { sumar(-500, V3(POSTE.x + 0.4, 6.0, 0), '-500', '#e0533f'); Z.mirarA = V3(POSTE.x + 1.5, 0, 6); }
    if (una('ni_modo', t, 13.45)) { Z.mirarA = V3(POSTE.x, POSTE.y + 1.2, 30); Z.parpadoBase = 0.62; }
    // coche
    const xc = xCarro(t), dxc = xc - carro.position.x;
    if (montado) { Z.pos.x += dxc; Z.meta.x += dxc; for (const p of Z.patas) { p.pos.x += dxc; p.de.x += dxc; p.a.x += dxc; } }
    carro.position.set(xc, 0, CARRO.z); ruedas.forEach(w => w.rotation.set(Math.PI / 2, -xc / 0.45, 0));
    vCarro = dxc / dt;
    Z.paso(t, dt);
    // toldo, letrero, mano
    const tb = rToldo.paso(0, dt); toldo.position.y = 3.0 + tb * 0.08; toldo.rotation.z = tb * 0.02;
    letrero.rotation.z = rLet.paso(0, dt) * 0.12;
    const ub = tramo(t, 10.3, 10.6), ua = tramo(t, 11.2, 11.8);
    brazo.position.set(lerp(48, TORT_X + 0.1, salida(ub)) + ua * 14, MOSTR.y + 0.32 + (1 - ub) * 1.2 - (t > 10.6 && t < 10.75 ? 0.1 : 0), 0.15);
    for (const s of salsas) { if (s.userData.vy !== undefined) { s.userData.vy -= 20 * dt; s.position.y = Math.max(MOSTR.y + 0.28, s.position.y + s.userData.vy * dt); s.rotation.z += dt * 4 * Math.sign(s.userData.vy); if (s.position.y <= MOSTR.y + 0.28 && s.userData.vy < 0) { s.userData.vy = undefined; s.rotation.z = 0.15; } } }
    if (cayendoT) { cayendoT.v.y -= 14 * dt; tortilla.position.addScaledVector(cayendoT.v, dt); tortilla.rotation.x += cayendoT.w * dt; if (tortilla.position.y < 0.04) { tortilla.position.y = 0.04; tortilla.rotation.set(0, 0, 0); cayendoT = null; } }
    for (const c of chispas) { c.vida -= dt; c.m.position.addScaledVector(c.v, dt); c.m.visible = c.vida > 0; }
    for (const p of pops) { p.t += dt; }
    papita.rotation.z = t * 3; papita.position.y = 6.6 + Math.sin(t * 4) * 0.15;
    for (const p of picado) { p.b.rotation.x = Math.sin(t * 2.2 + p.f) * 0.35; }
    sacudir = Math.max(0, sacudir - dt);
    mostrado += (puntos - mostrado) * Math.min(1, dt * 9);
  }

  const PS = ALTO / px.h;                            // tamaño de un píxel en unidades
  function pintar(t, s) {
    const zx = Z.raiz.position.x, zy = Z.raiz.position.y;
    let cx = clamp(zx + 2.4, 4.6, 35.4), cy = Math.min(4.4 + Math.max(0, zy - 3.2) * 0.55, lerp(5.4, 99, tramo(t, 10.8, 10.9))) + suave(tramo(t, 10.8, 11.6)) * 1.9;
    if (t > 10.8) cy = lerp(5.4, cy, suave(tramo(t, 10.8, 11.5)));
    if (sacudir > 0) { cx += Math.sin(t * 90) * 0.25 * sacudir / 0.35; cy += Math.cos(t * 77) * 0.2 * sacudir / 0.35; }
    cam.position.set(Math.round(cx / PS) * PS, Math.round(cy / PS) * PS, 30); cam.updateMatrixWorld();
    lejos.position.x = cam.position.x * 0.85; cerros.position.x = cam.position.x * 0.6; cielo.position.x = cam.position.x;
    sol.position.set(cam.position.x - 8, 14, 12); sol.target.position.set(cam.position.x, 0, 0);
    // ---- HUD ----
    const H_ = px, c = px.ctx; px.limpiarHud();
    if (t > 1.35) {
      c.fillStyle = '#140f1f'; c.globalAlpha = 1;
      H_.texto('ZANATE', 6, 5, '#f4f1e6');
      H_.texto('♥♥♥', 6, 15, '#e0533f');
      H_.texto('PUNTOS', px.w - 6 - 6 * 6 + 1, 5, '#f4f1e6');
      H_.texto(String(Math.round(mostrado)).padStart(6, '0'), px.w - 6 - 6 * 6 + 1, 15, '#f7d65a');
      H_.texto('1-1', px.w / 2, 5, '#f4f1e6', 1, true);
    }
    if (t < 1.45) {
      const a = t < 1.2 ? 1 : 0;
      if (a) { c.fillStyle = '#140f1f'; c.fillRect(0, 58, px.w, 52);
        H_.texto('NIVEL 1-1', px.w / 2, 64, '#f7d65a', 2, true); H_.texto('EL MERCADO', px.w / 2, 88, '#f4f1e6', 1, true);
        if (Math.floor(t * 4) % 2 === 0) H_.texto('LISTO?', px.w / 2, 99, '#ef6fa3', 1, true); }
    }
    for (const p of pops) {
      if (p.t > 1.1) continue;
      const [x, y] = H_.aHud(p.p, cam);
      if (Math.floor(p.t * 12) % 2 === 1 && p.t > 0.8) continue;
      H_.texto(p.txt, x, y - p.t * 18, p.col, p.txt === '-500' || p.big ? 2 : 1, true);
    }
    if (banner && t - banner.t0 < banner.dur) {
      const u = t - banner.t0, esc_ = banner.txt.length > 12 ? 2 : 3, sal = u < 0.12 ? -20 * (1 - u / 0.12) : 0;
      if (!(banner.dur < 5 && u > banner.dur - 0.25 && Math.floor(u * 16) % 2)) H_.texto(banner.txt, px.w / 2, (banner.dur > 5 ? 27 : 40) + sal, banner.col, esc_, true);
      if (banner.dur > 5 && u > 0.5) H_.texto('PUNTOS ' + String(Math.round(mostrado)).padStart(6, '0'), px.w / 2, 46, '#f4f1e6', 1, true);
    }
    px.pintar(esc, cam);
  }
  return { paso, pintar, zanate: Z };
}
