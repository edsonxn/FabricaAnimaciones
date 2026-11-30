// REEL «Dengue en Juchipila» en MUNDO DE PAPEL (29-nov-2026). Escenario A = mapa real (Zacatecas → cañón → Juchipila, en km;
// origen = Juchipila, x este, z sur). Escenario B = un patio y una calle del pueblo (en metros, lejos en x = 10000).
// Todo lo que pasa está amarrado a las palabras de la voz (timeline.json). window.cuadro(t) → JPEG (lo usa render.py).
import { THREE, Capa, Post, Ruta, lienzo, grano, matPapel, azar, clamp, lerp, suave, rebote, PAPEL_BUMP } from './base.js';
import * as O from './objetos.js';

const Q = new URLSearchParams(location.search);
const W = +Q.get('w') || 1080, H = +Q.get('h') || 1920;
const RAIZ = '/videos/jchn_261129_dengue/';
const TEX = RAIZ + 'papel3d/tex/';
const B0 = new THREE.Vector3(10000, 0, 0);
const FIN = 67.33;

// ------------------------------------------------------------------ palabras de la voz
let PAL = [];
const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9ñ]/g, '');
function P(p, n = 1, d = 0) {
  let k = 0;
  for (const w of PAL) if (norm(w.w) === norm(p) && ++k === n) return w.s + d;
  console.warn('falta la palabra', p, n); return 0;
}

const uni = { uTiempo: { value: 0 } };
let LUCES = null; const CAPAS = [];
let renderer, escena, camara, post, rutaA, rutaB, rutaN, T = {};
const tick = [];        // funciones (t) que animan cosas
const enA = new THREE.Group(), enB = new THREE.Group();

async function iniciar() {
  try { await Promise.all(['bold 40px "Segoe Print"', '40px "Segoe Print"', '900 40px "Poppins Black"'].map(f => document.fonts.load(f))); } catch (e) {}
  const [mapa, tl] = await Promise.all([fetch(RAIZ + 'papel3d/mapa.json').then(r => r.json()), fetch(RAIZ + 'timeline.json').then(r => r.json())]);
  PAL = tl.escenas.flatMap(e => e.frases.flatMap(f => f.words.map(w => ({ w: w.w, s: w.s, e: w.e }))));
  const carga = new THREE.TextureLoader();
  const tx = async n => { const t = await carga.loadAsync(TEX + n); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t; };
  for (const n of ['estado_lapiz', 'estado_color', 'canon_lapiz', 'canon_color', 'pueblo_lapiz', 'pueblo_color']) T[n] = await tx(n + '.jpg');
  const masc = await new Promise(ok => { const im = new Image(); im.onload = () => ok(im); im.src = TEX + 'estado_mascara.png'; });
  const mc = document.createElement('canvas'); mc.width = masc.width; mc.height = masc.height;
  const mg = mc.getContext('2d'); mg.drawImage(masc, 0, 0); const md = mg.getImageData(0, 0, mc.width, mc.height).data;

  renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, logarithmicDepthBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W, H);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
  document.body.appendChild(renderer.domElement);
  escena = new THREE.Scene();
  camara = new THREE.PerspectiveCamera(38, W / H, .0005, 6000);
  escena.add(camara);
  post = new Post(renderer, W, H);
  escena.add(enA, enB);

  luces();
  mesa();
  escenarioA(mapa, md, mc.width, mc.height);
  escenarioB();
  pagina();
  rutas();
  window.DBG = { CAPAS, escena, sol, enA, enB, moscoA, BROTES, casasInst, PINES };
  window.LISTO = true;
  if (Q.get('vivo')) { const t0 = performance.now(); const f = () => { cuadro(((performance.now() - t0) / 1000 + (+Q.get('desde') || 0)) % FIN); requestAnimationFrame(f); }; f(); }
  else if (Q.get('t')) cuadro(+Q.get('t'));
}

// ------------------------------------------------------------------ luz, cielo y mesa
let sol, hemi, luna;
function luces() {
  sol = new THREE.DirectionalLight(0xfff1dc, 2.6);
  sol.castShadow = true; sol.shadow.mapSize.set(4096, 4096);
  sol.shadow.bias = -.0003;
  escena.add(sol, sol.target);
  hemi = new THREE.HemisphereLight(0xfff6e8, 0x9a8a70, 1.05); escena.add(hemi);
  luna = new THREE.DirectionalLight(0x8fa8ff, 0); escena.add(luna, luna.target);
}
function mesa() {
  const t = lienzo(1024, 1024, (g, w, h) => { g.fillStyle = '#e9e2d2'; g.fillRect(0, 0, w, h); grano(g, w, h, .05, 9); });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(600, 600);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(40000, 40000), matPapel(t, { bumpScale: .3 }));
  m.rotation.x = -Math.PI / 2; m.position.set(4000, -.004, 0); m.receiveShadow = true;
  escena.add(m);
}

// ------------------------------------------------------------------ ESCENARIO A: el mapa real
const PINES = [];
let letreros = [], moscoA, casasInst = [], matFachadas = [];
function escenarioA(mapa, md, mw, mh) {
  const r = azar(11);
  const C = mapa.capas;
  const dentro = (x, z) => {
    const u = (x - C.estado.x0) / (C.estado.x1 - C.estado.x0), v = (z - C.estado.z0) / (C.estado.z1 - C.estado.z0);
    if (u < 0 || v < 0 || u >= 1 || v >= 1) return false;
    return md[((v * mh | 0) * mw + (u * mw | 0)) * 4] > 127;
  };
  const radialEje = (ox, oz) => [(x, z) => -(z - oz) || 1, (x, z) => (x - ox) || 0];
  const [ex, ez] = radialEje(0, 0);
  const T_PUEBLO = 1.0, V_PUEBLO = .95, T_CANON = 1.35, V_CANON = 2.8, T_EDO = P("al", 1, 0), V_EDO = 90;
  const olaPueblo = (x, z, rr) => T_PUEBLO + Math.hypot(x, z) / V_PUEBLO + rr() * .22;
  const dC = (x, z) => { const d = Math.hypot(x, z); return d < 5 ? d / V_CANON : 5 / V_CANON + (d - 5) / 11; };
  const olaCanon = (x, z, rr) => T_CANON + dC(x, z) + rr() * .25;
  const olaEdo = (x, z, rr) => dentro(x, z) ? T_EDO + Math.hypot(x, z) / V_EDO + rr() * .3 : Infinity;
  const capa = (n, celda, y, ola, sem, extra = {}) => {
    const c = new Capa(Object.assign({ x0: C[n].x0, x1: C[n].x1, z0: C[n].z0, z1: C[n].z1, celda, y, lapiz: T[n + '_lapiz'], color: T[n + '_color'],
      ola, ejeX: ex, ejeZ: ez, sem, dur: .6 }, extra), uni);
    enA.add(c.grupo); CAPAS.push(c); return c;
  };
  capa('estado', 5.5, 0, olaEdo, 1, { dur: .7, reposo: .003, levanta: .18 });
  capa('canon', .6, .012, olaCanon, 2, { levanta: .3, reposo: .02 });
  capa('pueblo', .08, .022, olaPueblo, 3, { dur: .5, levanta: .45 });
  const tPueblo = (x, z) => T_PUEBLO + Math.hypot(x, z) / V_PUEBLO + .25;
  const tCanon = (x, z) => T_CANON + dC(x, z) + .3;

  // --- casas (fachada al frente, azotea con pretil o techo de teja)
  const texs = [...Array(8)].map((_, k) => O.texturasCasa(k));
  const teja = matPapel(O.tejaTex());
  const geoCasa = new THREE.BoxGeometry(.018, .011, .016); geoCasa.translate(0, .0055, 0);
  const geoTecho = new THREE.CylinderGeometry(.0105, .0105, .018, 3); geoTecho.rotateZ(Math.PI / 2); geoTecho.rotateX(Math.PI / 2 * 0); geoTecho.scale(1, .55, 1);
  geoTecho.rotateY(Math.PI / 2); geoTecho.translate(0, .011 + .0028, 0);
  const porK = [...Array(8)].map(() => []);
  mapa.casas.forEach(c => porK[c.k].push(c));
  porK.forEach((lista, k) => {
    const t = texs[k];
    const fach = matPapel(t.fachada, { emissive: 0xffbe6a, emissiveMap: t.luz, emissiveIntensity: 0 });
    matFachadas.push(fach);
    const muro = matPapel(t.muro), az = matPapel(t.azotea);
    const mats = [muro, muro, az, muro, fach, muro];
    const im = new THREE.InstancedMesh(geoCasa, mats, lista.length);
    im.castShadow = im.receiveShadow = true; im.frustumCulled = false;
    const conTecho = lista.filter(c => c.p);
    const it = conTecho.length ? new THREE.InstancedMesh(geoTecho, teja, conTecho.length) : null;
    if (it) { it.castShadow = true; it.frustumCulled = false; enA.add(it); }
    enA.add(im);
    const items = lista.map(c => ({ x: c.x, z: c.z, yaw: c.a, s: .9 + r() * .35, t0: tPueblo(c.x, c.z) + r() * .25, techo: c.p }));
    casasInst.push({ im, it, items });
  });

  // --- árboles, pitayas y cerros del cañón; árboles alrededor del pueblo
  const arbolesT = [0, 1, 2].map(k => O.texArbol(k));
  const pitT = O.texPitaya();
  const brote = (geo, mat, items, sombra = true) => {
    const im = new THREE.InstancedMesh(geo, mat, items.length); im.castShadow = sombra; im.receiveShadow = true; im.frustumCulled = false;
    if (mat.map && mat.alphaTest) im.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: mat.map, alphaTest: .5 });
    enA.add(im); BROTES.push({ im, items }); return im;
  };
  const geoA = O.geoCruzada(1, 1.25);
  for (let k = 0; k < 3; k++) {
    const items = mapa.arboles.filter(a => a.k === k).map(a => ({ x: a.x, z: a.z, yaw: r() * 3, s: .24 * a.s, t0: tCanon(a.x, a.z) + .15 + r() * .3 }));
    // árboles alrededor de Juchipila (huertas de guayaba): fuera de las manzanas
    for (let i = 0; i < 90; i++) {
      const a = r() * 6.283, d = .45 + r() * 1.3, x = Math.cos(a) * d * .8, z = Math.sin(a) * d * 1.1;
      if (mapa.casas.some(c => (c.x - x) ** 2 + (c.z - z) ** 2 < .045 ** 2)) continue;
      items.push({ x, z, yaw: r() * 3, s: .04 + r() * .02, t0: tPueblo(x, z) + .2 + r() * .2 });
    }
    brote(geoA, matPapel(arbolesT[k], { alphaTest: .5, side: THREE.DoubleSide }), items);
  }
  brote(geoA, matPapel(pitT, { alphaTest: .5, side: THREE.DoubleSide }),
    mapa.pitayas.map(a => ({ x: a.x, z: a.z, yaw: r() * 3, s: .18 * a.s, t0: tCanon(a.x, a.z) + .2 + r() * .3 })));
  const geoC = O.geoCerro();
  for (let k = 0; k < 4; k++) {
    const items = mapa.cerros.filter(c => c.k === k).map(c => ({ x: c.x, z: c.z, yaw: c.r, s: 1, sx: 1.9 * c.s, sy: .62 * c.s, sz: 1.3 * c.s,
      t0: tCanon(c.x, c.z) + .25 + r() * .3 }));
    brote(geoC, matPapel(O.texCerro(k), { side: THREE.DoubleSide }), items);
  }

  // --- banderitas de casos
  const L = mapa.lugares;
  const cerca = (lug, rad, n, sem) => { const rr = azar(sem); return [...Array(n)].map(() => { const a = rr() * 6.283, d = Math.sqrt(rr()) * rad; return [L[lug].x + Math.cos(a) * d, L[lug].z + Math.sin(a) * d * 1.2]; }); };
  const tLocal = P('veintitres', 1);
  const locales = [...cerca('Juchipila', .95, 19, 21), ...cerca('Apozol', .55, 2, 22), ...cerca('Fresnillo', 1.2, 2, 23)];
  locales.forEach(([x, z], i) => {
    const b = O.banderita('#d23b2f'); b.position.set(x, .02, z); enA.add(b);
    PINES.push({ o: b, t0: tLocal + .05 + i * .055, juchi: i < 19, nuevo: i === 17 || i === 18 });
  });
  const tFuera = P('cuatro', 1, -.15);
  [['Zacatecas', [430, -40]], ['Tlaltenango', [420, 60]], ['Juchipila', [-40, 150]], ['Guadalupe', [-520, -560]]].forEach(([lug, de], i) => {
    const b = O.banderita('#e8a42c'); enA.add(b);
    const fin = [L[lug].x + (lug === 'Juchipila' ? .5 : 0), L[lug].z + (lug === 'Juchipila' ? .35 : 0)];
    const rastro = new THREE.InstancedMesh(new THREE.SphereGeometry(.5, 8, 6), matPapel(null, { color: 0xe8a42c }), 40);
    rastro.count = 0; enA.add(rastro);
    PINES.push({ o: b, t0: tFuera + i * .12, vuela: { de, fin, dur: 1.25 }, rastro });
  });
  letreros = [
    { o: O.letrero('Juchipila', 19), x: .15, z: .6, t0: P('diecinueve', 1, -.1), t1: P('hay', 1, .4) },
    { o: O.letrero('Apozol', 2), x: L.Apozol.x - .4, z: L.Apozol.z + .45, t0: P('apozol', 1, -.1), t1: P('fresnillo', 1, .6) },
    { o: O.letrero('Fresnillo', 2), x: L.Fresnillo.x - 1.5, z: L.Fresnillo.z + 1.6, t0: P('fresnillo', 1, -.15), t1: 99 },
  ];
  letreros.forEach(l => { l.o.position.set(l.x, .02, l.z); l.o.visible = false; enA.add(l.o); });

  // --- el mosco llega a Juchipila y de ahí brota el color
  moscoA = O.mosco(); moscoA.scale.setScalar(.24); moscoA.traverse(o => o.castShadow = false); enA.add(moscoA);
  // luces del pueblo para el cierre de noche (puntos de tamaño fijo en pantalla)
  const pl = []; mapa.casas.forEach(c => { if (r() < .8) pl.push(c.x + (r() - .5) * .01, .035, c.z + (r() - .5) * .01); });
  const gl = new THREE.BufferGeometry(); gl.setAttribute('position', new THREE.Float32BufferAttribute(pl, 3));
  const mpunto = new THREE.PointsMaterial({ size: 12, sizeAttenuation: false, color: 0xffc46a, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending,
    map: lienzo(64, 64, (g, w, h) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.35, 'rgba(255,230,180,.8)'); gr.addColorStop(1, 'rgba(255,200,120,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }) });
  LUCES = new THREE.Points(gl, mpunto); LUCES.frustumCulled = false; enA.add(LUCES);
}

const BROTES = [];
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(0, 0, 0, 'YXZ'), _v = new THREE.Vector3(), _s = new THREE.Vector3();
function brotar(im, items, t, dur = .5, y = 0) {
  items.forEach((it, i) => {
    const k = clamp((t - it.t0) / dur);
    if (k <= 0) { _m.makeScale(0, 0, 0); im.setMatrixAt(i, _m); return; }
    const e = rebote(k);
    _e.set(-(1 - Math.min(e, 1)) * 1.15, it.yaw, 0);
    _q.setFromEuler(_e);
    const s = it.s;
    _s.set((it.sx ?? 1) * s * (.6 + .4 * Math.min(e, 1)), (it.sy ?? 1) * s * Math.max(e, .0001), (it.sz ?? 1) * s * (.6 + .4 * Math.min(e, 1)));
    _v.set(it.x, (it.y ?? y), it.z);
    _m.compose(_v, _q, _s); im.setMatrixAt(i, _m);
  });
  im.instanceMatrix.needsUpdate = true;
}

// ------------------------------------------------------------------ ESCENARIO B: patio y calle (en metros)
let B = {};
function texturasPatio() {
  const pxm = 100, X0 = -8, X1 = 8, Z0 = -4.2, Z1 = 5.4, w = (X1 - X0) * pxm, h = (Z1 - Z0) * pxm;
  const px = (x, z) => [(x - X0) * pxm, (z - Z0) * pxm];
  const lapiz = lienzo(w, h, (g) => {
    g.fillStyle = '#efe8da'; g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(60,58,66,.55)'; g.lineWidth = 2;
    for (let x = -8; x <= -.5; x += .5) { g.beginPath(); g.moveTo(...px(x, -3.4)); g.lineTo(...px(x, 5.4)); g.stroke(); }
    for (let z = -3.4; z <= 5.4; z += .5) { g.beginPath(); g.moveTo(...px(-8, z)); g.lineTo(...px(-.5, z)); g.stroke(); }
    const r = azar(4);
    g.strokeStyle = 'rgba(60,58,66,.45)';
    for (let i = 0; i < 900; i++) { const [x, y] = px(-.3 + r() * 8.3, -2.2 + r() * 7.6); g.beginPath(); g.ellipse(x, y, 9 + r() * 6, 7 + r() * 4, r() * 3, 0, 6.3); g.stroke(); }
    g.lineWidth = 4; g.strokeStyle = 'rgba(40,38,46,.8)';
    g.beginPath(); g.moveTo(...px(-8, -3.4)); g.lineTo(...px(8, -3.4)); g.stroke();
    g.beginPath(); g.moveTo(...px(-.3, -2.2)); g.lineTo(...px(8, -2.2)); g.stroke();
    g.fillStyle = 'rgba(50,48,56,.85)'; g.font = 'bold 64px "Segoe Print"';
    g.fillText('patio', ...px(-5.8, 4.0)); g.fillText('calle', ...px(3.4, 4.4));
    g.font = '40px "Segoe Print"'; g.fillText('centro de salud', ...px(2.2, -2.6));
    grano(g, w, h, .05, 12);
  });
  const color = lienzo(w, h, (g) => {
    g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, w, h);
    const r = azar(5);
    for (let x = -8; x < -.5; x += .5) for (let z = -3.4; z < 5.4; z += .5) {        // piso de barro
      const [a, b] = px(x, z); g.fillStyle = ['#c46f4c', '#cf7b55', '#bb6644'][(r() * 3) | 0]; g.fillRect(a + 2, b + 2, 46, 46);
      if (r() < .25) { g.fillStyle = 'rgba(255,220,180,.35)'; g.beginPath(); g.arc(a + 25, b + 25, 9, 0, 6.3); g.fill(); }
    }
    for (let i = 0; i < 1400; i++) {      // empedrado
      const [x, y] = px(-.3 + r() * 8.3, -2.2 + r() * 7.6);
      g.fillStyle = ['#b9ae9b', '#a89e8c', '#c8bea9', '#9d9483'][(r() * 4) | 0];
      g.beginPath(); g.ellipse(x, y, 10 + r() * 7, 8 + r() * 5, r() * 3, 0, 6.3); g.fill();
    }
    g.fillStyle = '#e6dcc6'; const [a0, b0] = px(-.3, -3.4); g.fillRect(a0, b0, w - a0, 120);     // banqueta
    g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(a0, b0 + 116, w - a0, 6);
    grano(g, w, h, .06, 13);
  });
  return { lapiz, color, X0, X1, Z0, Z1 };
}
function escenarioB() {
  enB.position.copy(B0);
  const tp = texturasPatio();
  const tCalle = P('la', 1, -.25), tPatio = P('que', 1, -.05);
  const olaB = (x, z, rr) => x > -.3 ? tCalle + Math.hypot(x - 3.9, z + 1.5) / 6 + rr() * .2 : tPatio + Math.hypot(x + 3.4, z + .5) / 5 + rr() * .2;
  const ejeX = (x, z) => -(z + 1) || 1, ejeZ = (x, z) => (x > -.3 ? x - 3.9 : x + 3.4) || 0;
  const piso = new Capa({ x0: tp.X0, x1: tp.X1, z0: tp.Z0, z1: tp.Z1, celda: .55, y: 0, lapiz: tp.lapiz, color: tp.color, ola: olaB, ejeX, ejeZ, sem: 7, dur: .55, levanta: .9 }, uni);
  enB.add(piso.grupo);
  B.tCalle = tCalle; B.tPatio = tPatio;
  // fachadas
  B.casa = O.fachada(O.texFachadaCasa(), 7.4, 3.4); B.casa.position.set(-4.15, 0, -3.6);
  B.clinica = O.fachada(O.texClinica(), 7.4, 3.8); B.clinica.position.set(3.9, 0, -3.6);
  B.barda = O.fachada(lienzo(64, 64, (g, w, h) => { g.fillStyle = '#e2c9a0'; g.fillRect(0, 0, w, h); grano(g, w, h, .08, 31); }), .26, .95, 5.4);
  B.barda.position.set(-.3, 0, -.9);
  B.vecinas = [];
  const colores = ['#9cc3d8', '#efc46a', '#b7cf8e', '#c7b0d9'];
  [[-10.6, -3.9, 5.5], [-8.4, -4.6, 3.5], [10.6, -3.9, 5.5], [8.4, -4.6, 3.5]].forEach(([x, z, an], i) => {
    const f = O.fachada(O.texturasCasa(i + 2).fachada, an, 3 + (i % 2) * .6); f.position.set(x, 0, z); enB.add(f); B.vecinas.push(f);
  });
  enB.add(B.casa, B.clinica, B.barda);
  B.fondo = [];
  const arbT = O.texArbol(0);
  [[-6.2, -6.2, 4.6], [-1.4, -6.5, 5.2], [1.9, -6.4, 4.4], [6.6, -6.2, 5]].forEach(([x, z, s]) => {
    const a = O.cartaRecortada(arbT, s * .8, s, { pie: false }); a.position.set(x, 0, z); enB.add(a); B.fondo.push(a);
  });
  // objetos del patio
  B.cubeta = O.cubeta(); B.cubeta.position.set(-4.4, 0, .1);
  B.llanta = O.llanta(); B.llanta.position.set(-2.6, 0, .35);
  B.maceta = O.maceta(); B.maceta.position.set(-4.3, 0, 1.55);
  B.bebe = O.bebedero(); B.bebe.position.set(-2.7, 0, 1.8);
  B.perro = O.cartaRecortada(O.texPerro(), .95, .8); B.perro.position.set(-1.8, 0, 1.4); B.perro.rotation.y = -.5;
  B.tapa = O.tapa(); B.tapa.visible = false;
  B.bolsa = O.bolsa(); B.bolsa.position.set(-1.25, 0, -.55);
  B.espuma = O.espuma(); B.espuma.position.copy(B.bebe.position); B.espuma.visible = false;
  for (const o of [B.cubeta, B.llanta, B.maceta, B.bebe]) o.rotation.order = 'YXZ';
  enB.add(B.cubeta, B.llanta, B.maceta, B.bebe, B.perro, B.tapa, B.bolsa, B.espuma);
  // gente
  const per = tipo => O.cartaRecortada(O.texPersona(tipo), .75, 1.5);
  B.p1 = per('vecino'); B.p1.position.set(3.0, 0, 1.5); B.p1.rotation.y = .35;
  B.p2 = per('vecina'); B.p2.position.set(4.6, 0, 1.5); B.p2.rotation.y = -.35;
  B.puntos = new THREE.Group();
  for (let i = 0; i < 9; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(.035, 8, 6), matPapel(null, { color: 0xd23b2f })); s.position.set(3.3 + i * .125, 1.15, 1.5); B.puntos.add(s); }
  B.equis = O.cartaRecortada(O.texEquis(), .5, .5, { pie: false }); B.equis.position.set(3.8, .9, 1.55);
  B.salen = ['vecina', 'abuela', 'vecino'].map((tp, i) => { const p = per(tp); p.position.set(2.9 + i * .75, 0, -1.9 + i * .08); p.scale.setScalar(.9); return p; });
  B.palomita = O.cartaRecortada(O.texPalomita(), .7, .7, { pie: false }); B.palomita.position.set(5.25, 1.75, -1.8);
  B.enfermo = per("vecino"); B.enfermo.position.set(2.4, 0, 1.5);
  B.termo = O.cartaRecortada(O.texTermometro(), .26, 1.02); B.termo.position.set(3.05, 0, 1.6);
  B.mercurio = new THREE.Mesh(new THREE.BoxGeometry(.05, 1, .01), matPapel(null, { color: 0xd92b2b })); B.mercurio.position.set(3.05, .2, 1.612);
  B.mercurio.geometry.translate(0, .5, 0);
  B.rayos = [[1.95, 1.5], [2.85, 1.35], [2.05, .75], [2.8, .55]].map(([x, y]) => { const r = O.cartaRecortada(O.texRayo(), .26, .26, { pie: false }); r.position.set(x, y, 1.6); return r; });
  B.pastillas = O.cartaRecortada(O.texPastillas(), .75, .5, { pie: false }); B.pastillas.position.set(3.3, .4, 2.3); B.pastillas.rotation.x = -.35;
  B.equis2 = O.cartaRecortada(O.texEquis(), .62, .62, { pie: false }); B.equis2.position.set(3.3, .42, 2.5); B.equis2.rotation.x = -.35;
  B.brig = [0, 1].map(i => { const g = new THREE.Group(); const p = per('brigadista'); const m = O.cartaRecortada(O.texMochila(), .32, .48, { pie: false }); m.position.set(-.12, .5, -.04); g.add(m, p); return g; });
  enB.add(B.p1, B.p2, B.puntos, B.equis, ...B.salen, B.palomita, B.enfermo, B.termo, B.mercurio, ...B.rayos, B.pastillas, B.equis2, ...B.brig);
  B.mosco = O.mosco(); B.mosco.scale.setScalar(.42); enB.add(B.mosco);
  enB.traverse(o => { if (o.isMesh) o.castShadow = o.castShadow || false; });
}

// ------------------------------------------------------------------ cambio de página (transición entre escenarios)
let hoja;
function pagina() {
  const alto = 2 * Math.tan(THREE.MathUtils.degToRad(25)) * .3 * 1.3, ancho = alto * W / H * 1.3;
  const g = new THREE.Group();
  const frente = lienzo(1024, 1820, (c, w, h) => {
    c.fillStyle = '#efe8da'; c.fillRect(0, 0, w, h);
    c.strokeStyle = 'rgba(60,58,66,.35)'; c.lineWidth = 2;
    for (let y = 120; y < h; y += 60) { c.beginPath(); c.moveTo(60, y); c.lineTo(w - 60, y); c.stroke(); }
    c.strokeStyle = 'rgba(200,70,60,.45)'; c.beginPath(); c.moveTo(130, 0); c.lineTo(130, h); c.stroke();
    grano(c, w, h, .06, 41);
  });
  const atras = lienzo(1024, 1820, (c, w, h) => {
    c.fillStyle = '#7fae4c'; c.fillRect(0, 0, w, h);
    const r = azar(42);
    for (let i = 0; i < 500; i++) { c.fillStyle = ['#f1c84d', '#e05c48', '#f8f0dc', '#2f6f4e'][i % 4]; c.beginPath(); c.arc(r() * w, r() * h, 6 + r() * 8, 0, 6.3); c.fill(); }
    grano(c, w, h, .06, 43);
  });
  const geo = new THREE.PlaneGeometry(ancho, alto); geo.translate(ancho / 2, 0, 0);
  const a = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: frente, roughness: .95, side: THREE.FrontSide }));
  const b = new THREE.Mesh(geo.clone(), new THREE.MeshStandardMaterial({ map: atras, roughness: .95, side: THREE.BackSide }));
  g.add(a, b);
  g.position.set(-ancho / 2, 0, -.3);
  hoja = g; hoja.visible = false;
  camara.add(hoja);
}
function giraHoja(t, tm) {      // tm = mitad del cambio (página cubre toda la pantalla)
  const d = .5, k = (t - (tm - d)) / (2 * d);
  if (k <= 0 || k >= 1) return;
  hoja.visible = true;
  const e = suave(k);
  hoja.rotation.y = lerp(-Math.PI / 2 * .98, Math.PI / 2 * .98, e);
}

// ------------------------------------------------------------------ cámara
function rutas() {
  const L = (t, p, m, extra = {}) => Object.assign({ t, p, m, fov: 38, foco: .5, banda: .12, maximo: 6 }, extra);
  const tCambio1 = P('la', 1, -.55), tCambio2 = P('usted', 1, -.25);
  B.tCambio1 = tCambio1; B.tCambio2 = tCambio2;
  rutaA = new Ruta([
    L(0, [.6, 1.5, 4.6], [0, 0, -.7], { banda: .1, maximo: 7 }),
    L(1.3, [.5, 1.35, 4.0], [0, 0, -.6], { banda: .1, maximo: 7 }),
    L(P('zacatecas', 1, .1), [.3, 1.4, 3.3], [0, 0, -.7], { banda: .1, maximo: 7 }),
    L(P('al', 1, .2), [.6, 8, 10], [0, 0, -6], { banda: .14, maximo: 5 }),
    L(P('estado', 1), [16, 120, 105], [18, 0, -70], { banda: .2, maximo: 3.5 }),
    L(P('casos', 1), [24, 290, 150], [24, 0, -102], { banda: .24, maximo: 3 }),
    L(P('fuera', 1, .5), [26, 300, 142], [26, 0, -108], { banda: .24, maximo: 3 }),
    L(P('veintitres', 2, -.3), [18, 110, 70], [10, 0, -35], { banda: .2, maximo: 3.5 }),
    L(P('diecinueve', 1, -.25), [4, 18, 18], [1, 0, -3], { banda: .15, maximo: 5 }),
    L(P('son', 1), [1.1, 3.6, 4.4], [0, 0, -.35], { banda: .12, maximo: 6 }),
    L(P('diecisiete', 1, .2), [.75, 2.7, 3.4], [0, 0, -.3], { banda: .12, maximo: 6.5 }),
    L(P('apozol', 1, .15), [3.7, 3.0, -1.7], [2.5, .25, -6.9], { banda: .12, maximo: 6 }),
    L(P('fresnillo', 1, -.5), [4.0, 5.0, -2.6], [3.2, 0, -8.5], { banda: .14, maximo: 5 }),
    L(P('fresnillo', 1, .6), [10, 72, -30], [25, 0, -192], { banda: .2, maximo: 3.5 }),
    L(tCambio1 + .6, [11, 78, -36], [25.5, 0, -194], { banda: .2, maximo: 3.5 }),
  ]);
  const b = (t, p, m, extra = {}) => L(t, [p[0] + B0.x, p[1], p[2]], [m[0] + B0.x, m[1], m[2]], extra);
  const bb = (t, p, m, extra = {}) => b(t, p, m, Object.assign({ fov: 50 }, extra));
  rutaB = new Ruta([
    bb(tCambio1, [3.9, 3.2, 8.6], [3.9, 1.4, -2.2], { banda: .16, maximo: 5.5 }),
    bb(P('atencion', 1), [3.9, 2.6, 7.6], [3.9, 1.5, -2.2], { banda: .16, maximo: 5.5 }),
    bb(P('hospital', 1, .3), [3.9, 2.3, 7.0], [3.8, 1.2, -.5], { banda: .15, maximo: 6 }),
    bb(P('pasa', 1), [3.8, 1.9, 6.2], [3.8, 1.0, 1.4], { banda: .14, maximo: 6 }),
    bb(P('persona', 2, .3), [3.8, 1.8, 5.8], [3.8, 1.05, 1.5], { banda: .14, maximo: 6 }),
    bb(P('mosco', 1), [3.7, 1.45, 4.1], [3.8, 1.3, 2.4], { banda: .1, maximo: 8 }),
    bb(P('aegypti', 1, .5), [3.5, 1.5, 3.8], [3.8, 1.3, 2.4], { banda: .1, maximo: 8 }),
    bb(P('huevos', 1, .1), [-3.4, 3.4, 5.4], [-3.4, .3, .9], { banda: .15, maximo: 6 }),
    bb(P('cubeta', 1, .1), [-4.3, 1.7, 2.6], [-4.4, .2, .1], { banda: .14, maximo: 6.5 }),
    bb(P('llanta', 1, .1), [-2.7, 1.6, 2.8], [-2.6, .2, .35], { banda: .14, maximo: 6.5 }),
    bb(P('maceta', 1), [-4.1, 1.5, 3.9], [-4.3, .25, 1.55], { banda: .14, maximo: 6.5 }),
    bb(P('perro', 1, .2), [-2.4, 1.6, 4.2], [-2.5, .3, 1.6], { banda: .14, maximo: 6.5 }),
    bb(P('lava', 1), [-3.1, 3.2, 5.6], [-3.1, .3, .9], { banda: .16, maximo: 6 }),
    bb(P('tira', 1, .45), [-2.6, 3.0, 5.2], [-2.3, .3, .6], { banda: .16, maximo: 6 }),
    bb(P('alta', 1), [2.6, 1.7, 5.0], [2.6, .95, 1.5], { banda: .14, maximo: 6.5 }),
    bb(P('ojos', 1), [2.5, 1.65, 4.6], [2.5, 1.0, 1.5], { banda: .14, maximo: 6.5 }),
    bb(P('salud', 1), [3.6, 2.2, 5.6], [3.8, 1.2, -1.6], { banda: .15, maximo: 6 }),
    bb(P('automedique', 1, .4), [3.3, 1.6, 4.4], [3.3, .45, 2.3], { banda: .13, maximo: 6.5 }),
    bb(P('brigadas', 1), [2.6, 2.3, 7.4], [2.6, 1.0, 1.6], { banda: .16, maximo: 5.5 }),
    bb(tCambio2, [4.8, 2.3, 7.4], [4.8, 1.0, 1.6], { banda: .16, maximo: 5.5 }),
  ]);
  rutaN = new Ruta([
    L(tCambio2, [.5, .7, 1.6], [0, 0, -.15], { banda: .12, maximo: 6 }),
    L(FIN, [1.6, 3.6, 6.0], [0, 0, -1.2], { banda: .14, maximo: 5 }),
  ]);
}

// ------------------------------------------------------------------ cuadro
function luzDel(t, enN) {
  // día → tarde dorada (B, brigadas) → noche (final en Juchipila)
  const dorada = clamp((t - P('brigadas', 1, -1.5)) / 3);
  const noche = enN ? clamp((t - B.tCambio2) / 1.2) : 0;
  const colSol = new THREE.Color(0xfff1dc).lerp(new THREE.Color(0xffb062), dorada * .8);
  sol.color.copy(colSol); sol.intensity = lerp(2.7, 2.2, dorada) * (1 - noche * .92);
  hemi.color.set(0xfff6e8).lerp(new THREE.Color(0x3a4a7a), noche); hemi.groundColor.set(0x9a8a70).lerp(new THREE.Color(0x141824), noche);
  hemi.intensity = lerp(1.05, .8, noche);
  luna.intensity = noche * .9;
  escena.background = new THREE.Color(0xe9dfcb).lerp(new THREE.Color(0xf0c48a), dorada * .5).lerp(new THREE.Color(0x141a2a), noche);
  matFachadas.forEach(m => m.emissiveIntensity = noche * 2.2);
  if (LUCES) { LUCES.visible = noche > 0; LUCES.material.opacity = noche; }
  return { dorada, noche };
}
function sombraSigue(obj, mira, dist, dorada) {
  const dir = new THREE.Vector3(-.45, 1, .55).lerp(new THREE.Vector3(-1, .45, .35), dorada).normalize();
  const tam = clamp(dist * .9, .5, 600);
  sol.target.position.copy(mira); sol.position.copy(mira).addScaledVector(dir, tam * 3);
  const c = sol.shadow.camera; c.left = -tam; c.right = tam; c.top = tam; c.bottom = -tam; c.near = tam * .5; c.far = tam * 6;
  c.updateProjectionMatrix(); sol.shadow.normalBias = tam * .0015;
  luna.position.copy(mira).add(new THREE.Vector3(1, 2, 1).multiplyScalar(tam)); luna.target.position.copy(mira);
}

function cuadro(t) {
  uni.uTiempo.value = t;
  const enB = t >= B.tCambio1 && t < B.tCambio2;
  const enN = t >= B.tCambio2;
  enA.visible = !enB; this_enB(enB);
  const k = (enB ? rutaB : enN ? rutaN : rutaA).en(t);
  camara.position.set(...k.p); camara.lookAt(new THREE.Vector3(...k.m)); camara.fov = k.fov; camara.updateProjectionMatrix();
  const mira = new THREE.Vector3(...k.m), dist = camara.position.distanceTo(mira);
  const { dorada, noche } = luzDel(t, enN);
  sombraSigue(camara, mira, dist, dorada);
  hoja.visible = false; giraHoja(t, B.tCambio1); giraHoja(t, B.tCambio2);
  if (!enB) animaA(t, enN); else animaB(t);
  post.render(escena, camara, { t, foco: k.foco, banda: k.banda, rampa: .32, maximo: k.maximo, expo: lerp(1, 1.7, noche), calido: 1 });
}
function this_enB(v) { enB.visible = v; }

// ------------------------------------------------------------------ animación del escenario A
function animaA(t, enN) {
  casasInst.forEach(({ im, it, items }) => {
    brotar(im, items, t, .5);
    if (it) brotar(it, items.filter(i => i.techo), t, .5);
  });
  BROTES.forEach(b => brotar(b.im, b.items, t, .55));
  const ojo = camara.position;
  PINES.forEach(p => {
    const o = p.o;
    let k = clamp((t - p.t0) / .4);
    if (enN) k = 0;
    o.visible = k > 0;
    if (!o.visible) { if (p.rastro) p.rastro.count = 0; return; }
    if (p.vuela) {
      const v = p.vuela, u = clamp((t - p.t0) / v.dur), e = suave(u);
      const x = lerp(v.de[0], v.fin[0], e), z = lerp(v.de[1], v.fin[1], e);
      const larg = Math.hypot(v.fin[0] - v.de[0], v.fin[1] - v.de[1]);
      o.position.set(x, Math.sin(Math.PI * e) * larg * .18 + .02, z);
      o.rotation.z = (1 - u) * .6;
      const n = Math.floor(e * 40); p.rastro.count = n;
      for (let i = 0; i < n; i++) {
        const ee = i / 40, xx = lerp(v.de[0], v.fin[0], ee), zz = lerp(v.de[1], v.fin[1], ee), yy = Math.sin(Math.PI * ee) * larg * .18;
        const sc = ojo.distanceTo(_v.set(xx, yy, zz)) * .0045;
        _m.compose(_v, _q.identity(), _s.set(sc, sc, sc)); p.rastro.setMatrixAt(i, _m);
      }
      p.rastro.instanceMatrix.needsUpdate = true;
    } else {
      o.position.y = .02;
    }
    let s = ojo.distanceTo(o.position) * .058 * rebote(k);
    if (p.nuevo) { const q = clamp((t - P('diecisiete', 1, -.3)) / .6); s *= 1 + .5 * Math.sin(Math.PI * q); }
    o.scale.setScalar(Math.max(s, 1e-5));
    o.userData.bandera.rotation.y = Math.sin(t * 3 + o.position.x * 9) * .25;
  });
  letreros.forEach(l => {
    const k = clamp((t - l.t0) / .45), sal = clamp((t - l.t1) / .3);
    l.o.visible = k > 0 && sal < 1 && !enN;
    if (!l.o.visible) return;
    const s = ojo.distanceTo(l.o.position) * .13 * rebote(k) * (1 - suave(sal));
    l.o.scale.setScalar(Math.max(s, 1e-5));
    l.o.rotation.y = Math.atan2(ojo.x - l.o.position.x, ojo.z - l.o.position.z);
    l.o.rotation.x = -(1 - Math.min(rebote(k), 1)) * 1.2;
  });
  // mosco: llega volando hasta Juchipila, se posa (ahí brota el color) y se va
  const m = moscoA;
  const t1 = .95, t2 = P('zacatecas', 1, .4), t3 = t2 + 1.3;
  m.visible = t < t3 && !enN;
  if (m.visible) {
    let p;
    if (t < t1) { const u = suave(t / t1); p = [lerp(1.2, 0, u), lerp(.85, .07, u) + Math.sin(t * 9) * .02, lerp(2.6, 0, u)]; m.rotation.set(.2, Math.atan2(0 - 1.2, 0 - 2.6) + Math.PI, 0); }
    else if (t < t2) { p = [0, .07 + Math.sin(t * 2.2) * .006, 0]; m.rotation.set(0, 2.6, 0); }
    else { const u = clamp((t - t2) / 1.3); p = [lerp(0, -1.6, u * u), lerp(.07, 1.8, u), lerp(0, 1.2, u)]; m.rotation.set(-.5 * u, 2.6, 0); }
    m.position.set(...p);
    m.userData.aleteo(t, t < t1 || t > t2 ? 1 : .15);
  }
}

// ------------------------------------------------------------------ animación del escenario B
const pop = (o, t, t0, dur = .5, desde = -1.2) => {
  const k = clamp((t - t0) / dur);
  o.visible = k > 0;
  const e = rebote(k);
  o.rotation.x = (o.userData.rx ?? 0) + (1 - Math.min(e, 1)) * desde;
  o.scale.setScalar((o.userData.s ?? 1) * Math.max(.0001, .4 + .6 * e));
  return k;
};
const ven = (o, t, t0, t1, dur = .45) => { const k = pop(o, t, t0, dur); if (t > t1) { const q = clamp((t - t1) / .3); o.scale.multiplyScalar(1 - suave(q)); o.visible = q < 1; } return k; };
function animaB(t) {
  const lb = B.tCalle, lp = B.tPatio;
  pop(B.clinica, t, lb + .35, .7, -1.4);
  B.vecinas.forEach((f, i) => pop(f, t, (i < 2 ? lp : lb) + .5 + i * .12, .7, -1.4));
  B.fondo.forEach((f, i) => pop(f, t, (i < 2 ? lp : lb) + .7 + i * .1, .6, -1.3));
  pop(B.casa, t, lp + .35, .7, -1.4);
  pop(B.barda, t, lp + .5, .5, -1.4);
  // atención en el centro de salud
  B.salen.forEach((p, i) => ven(p, t, P('todos', 1, i * .15), P('pasa', 1, -.4)));
  ven(B.palomita, t, P('atencion', 1, -.05), P('pasa', 1, -.4));
  // persona a persona
  ven(B.p1, t, P('dengue', 2, -.1), P('mosco', 1, -.4)); ven(B.p2, t, P('dengue', 2, .05), P('mosco', 1, -.4));
  const kp = clamp((t - P('persona', 1, -.1)) / .5);
  B.puntos.visible = kp > 0 && t < P('mosco', 1, -.4);
  B.puntos.children.forEach((s, i) => s.visible = i / 9 < kp);
  ven(B.equis, t, P('persona', 2, -.05), P('mosco', 1, -.2), .35);
  // mosco: entra a la calle, primer plano, se va al patio y salta de objeto en objeto
  const m = B.mosco, te = P('lo', 1, -.1), tq = P('que', 1, -.25);
  const objetos = [[B.cubeta, P('cubeta', 1)], [B.llanta, P('llanta', 1)], [B.maceta, P('plato', 1)], [B.bebe, P('bebedero', 1)]];
  m.visible = t > te && t < P('lava', 1, -.1);
  if (m.visible) {
    let p, yaw = -1.2;
    if (t < te + .9) { const u = suave((t - te) / .9); p = [lerp(1.0, 3.8, u), lerp(1.9, 1.3, u), lerp(3.4, 2.4, u)]; }
    else if (t < tq) { p = [3.8 + Math.sin(t * 1.7) * .03, 1.3 + Math.sin(t * 2.9) * .025, 2.4]; yaw = -.35 + Math.sin(t * .8) * .25; }
    else {
      // de objeto en objeto
      let de = [3.8, 1.3, 2.4], a = de, t0 = tq, t1 = tq + .9;
      const paradas = [[-3.4, 1.0, 1.0, tq + .9]].concat(objetos.map(([o, tt]) => [o.position.x + .05, .62, o.position.z + .1, tt + .35]));
      for (const [x, y, z, tt] of paradas) { if (t < tt) { a = [x, y, z]; t1 = tt; break; } de = [x, y, z]; t0 = tt; a = de; t1 = tt + 1; }
      const u = suave((t - t0) / Math.max(.3, (t1 - t0) * .7));
      p = [lerp(de[0], a[0], u), lerp(de[1], a[1], u) + Math.sin(Math.PI * u) * .35, lerp(de[2], a[2], u)];
      yaw = a[0] < de[0] ? Math.PI / 2 : -Math.PI / 2;
    }
    m.position.set(...p); m.rotation.set(0, yaw, 0); m.userData.aleteo(t);
  }
  // objetos y huevecillos
  objetos.forEach(([o, tt]) => {
    pop(o, t, tt - .1, .45, -1.3);
    const ag = o.userData.agua;
    if (ag) ag.userData.huevos.visible = t > tt + .55;
  });
  ven(B.perro, t, P('bebedero', 1, .15), 99);
  // lava (bebedero): espuma, el agua queda limpia
  const tl = P('lava', 1);
  B.espuma.visible = t > tl - .1 && t < tl + 1.1;
  if (B.espuma.visible) {
    const u = clamp((t - tl + .1) / 1.2);
    B.espuma.children.forEach(b => { b.position.y = .1 + b.userData.v[1] * u * .8; b.scale.setScalar(Math.max(.001, Math.sin(Math.PI * u) * 1.3)); });
  }
  if (t > tl + .4) B.bebe.userData.agua.userData.huevos.visible = false;
  // tapa (cubeta)
  const tt = P('tapa', 1);
  B.tapa.visible = t > tt - .35;
  if (B.tapa.visible) {
    const u = clamp((t - tt + .35) / .4);
    B.tapa.position.set(B.cubeta.position.x, lerp(1.4, .345, u * u) + (u >= 1 ? Math.max(0, Math.sin((t - tt - .05) * 14) * .04 * Math.exp(-(t - tt) * 6)) : 0), B.cubeta.position.z);
    if (u >= 1) B.cubeta.userData.agua.visible = false;
  } else B.cubeta.userData.agua.visible = true;
  // voltea (plato de la maceta)
  const tv = P('voltea', 1), pot = B.maceta.userData.pot, plato = B.maceta.userData.plato;
  const sube = clamp((t - tv + .25) / .25), baja = clamp((t - tv - .45) / .25);
  pot.position.y = Math.max(0, suave(sube) - suave(baja)) * .55;
  plato.rotation.x = suave(clamp((t - tv) / .4)) * Math.PI;
  plato.position.y = Math.sin(Math.PI * clamp((t - tv) / .4)) * .25 + (t > tv + .2 ? .05 : 0);
  // tira (llanta a la bolsa)
  const tr = P('tira', 1);
  pop(B.bolsa, t, tr - .45, .4, -1.2);
  if (t > tr) {
    const u = clamp((t - tr) / .55), o = B.llanta;
    o.position.set(lerp(-2.6, -1.25, u), Math.sin(Math.PI * u) * 1.2, lerp(.35, -.55, u));
    o.rotation.z = u * 3; o.scale.setScalar(Math.max(.0001, 1 - suave(clamp((u - .7) / .3))));
    o.visible = u < 1;
  } else { B.llanta.position.set(-2.6, 0, .35); B.llanta.rotation.z = 0; }
  // fiebre → centro de salud → no se automedique
  const tf = P('fiebre', 1);
  const kE = pop(B.enfermo, t, tf - .3, .45);
  pop(B.termo, t, tf - .1, .45);
  B.mercurio.visible = B.termo.visible;
  B.mercurio.scale.y = Math.max(.001, .1 + .62 * suave(clamp((t - tf) / .9)));
  B.rayos.forEach((r, i) => {
    const t0 = i < 2 ? P('ojos', 1, -.5 + i * .1) : P('huesos', 1, -.2 + (i - 2) * .1);
    const k = pop(r, t, t0, .3, 0);
    if (k > 0) r.scale.multiplyScalar(1 + .25 * Math.sin(t * 14 + i)); if (t > P('vaya', 1)) r.visible = false;
  });
  const tw = P('vaya', 1), tw2 = P('salud', 1, .4);
  if (t > tw) {
    const u = clamp((t - tw) / (tw2 - tw));
    B.enfermo.position.set(lerp(2.4, 3.9, u), Math.abs(Math.sin(u * 12)) * .05, lerp(1.5, -2.7, u));
    B.termo.visible = B.mercurio.visible = false;
    if (u >= 1) B.enfermo.visible = false;
  } else B.enfermo.position.set(2.4, 0, 1.5);
  B.enfermo.visible = B.enfermo.visible && t < tw2;
  pop(B.pastillas, t, P('no', 2, -.1), .4, -.4);
  const tx = P('automedique', 1, .1);
  B.equis2.visible = t > tx;
  if (B.equis2.visible) { const u = clamp((t - tx) / .18); B.equis2.scale.setScalar(lerp(2.2, 1, suave(u))); }
  if (t > P('brigadas', 1, -.8)) { B.pastillas.visible = B.equis2.visible = false; }
  // brigadas caminando por la calle
  const tb = P('brigadas', 1, -.4);
  B.brig.forEach((g, i) => {
    g.visible = t > tb;
    const u = clamp((t - tb) / (B.tCambio2 - tb));
    g.position.set(lerp(.4 - i * .9, 6.8 - i * .9, u), Math.abs(Math.sin((t - tb) * 7 + i)) * .045, 1.8 + i * .4);
    g.rotation.y = -.25;
  });
}

window.cuadro = t => { cuadro(t); return renderer.domElement.toDataURL('image/jpeg', +(Q.get('calidad') || .92)); };
iniciar().catch(e => { console.error(e); window.ERROR = String(e && e.stack || e); });
