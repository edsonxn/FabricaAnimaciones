// KIT NFL v3 «ATARDECER» [Tlacuache 21-dic-2026] (Snap Theory; docs/estilo_atlas3d.md §13.v3). Todo es OPT-IN: sin sus
// interruptores, las tomas anteriores salen igual. Lo llama nfl.js; aquí viven las piezas nuevas:
//   piezaBusto     pieza de colección: casco 3D real (BlendSwap #13688, CC0), hombreras y jersey esculpidos, número plano
//                  delante y detrás, base torneada con aro LED (`jugadores_nfl.pieza = 'busto'`, `casco` = GLB)
//   PISO           pasto que REACCIONA: huellas detrás de cada pieza, hojas que se abren a su paso, onda de choque que dobla
//                  el pasto (`jugadores_nfl.ondas`) y PINTURA que crece sobre las hojas (`jugadores_nfl.pintura`)
//   hiloBalon      el recorrido real del balón queda dibujado en el aire como un hilo de luz (holo_nfl, tipo 'hilo')
//   muroAtardecer  cielo de atardecer tras cristales, entorno cálido (`estadio_nfl.tarde = true`)
//   publicoVivo    público con brazos que se levanta y brinca (`publico.vivo`, `publico.euforia` = claves 0-1)
import * as THREE from 'three';

let A = null;
export const iniciar = api => { A = api; };
const cl = (x, a = 0, b = 1) => Math.min(Math.max(x, a), b);
const sst = x => { x = cl(x); return x * x * (3 - 2 * x); };

// ======================================================================================================== PIEZA
let _casco = null;
export async function cargarCasco(url) {
  if (_casco) return _casco;
  const g = await new A.GLTFLoader().loadAsync(url); g.scene.updateMatrixWorld(true);
  const caja = new THREE.Box3(); g.scene.traverse(o => { if (o.isMesh && o.name === 'Helmet') caja.setFromObject(o); });
  const c = caja.getCenter(new THREE.Vector3()), an = caja.getSize(new THREE.Vector3()).x, partes = {};
  g.scene.traverse(o => {
    if (!o.isMesh || /Fixings/.test(o.name)) return;
    const q = o.geometry.clone(); q.applyMatrix4(o.matrixWorld); q.translate(-c.x, -c.y, -c.z); q.scale(1 / an, 1 / an, 1 / an);
    if (/Grill/.test(o.name)) { q.computeVertexNormals(); const a = q.attributes.position, n = q.attributes.normal; for (let i = 0; i < a.count; i++) a.setXYZ(i, a.getX(i) + n.getX(i) * .007, a.getY(i) + n.getY(i) * .007, a.getZ(i) + n.getZ(i) * .007); }   // barras más gruesas: a media distancia salían punteadas
    partes[/Grill/.test(o.name) ? 'reja' : /Padding/.test(o.name) ? 'forro' : /Strap/.test(o.name) ? 'correa' : 'concha'] = q;
  });
  return (_casco = partes);                       // ancho 1, centrado, mirando a +z
}
// perfil del busto: [y, medio ancho, medio fondo, exponente de la superelipse, tramo de textura 0-1]
const PERFIL = [[.15, .25, .19, 2.0], [.24, .24, .185, 2.0], [.36, .265, .19, 2.1], [.52, .315, .205, 2.2], [.68, .365, .22, 2.3], [.82, .415, .235, 2.4],
                [.92, .475, .25, 2.5], [.99, .52, .25, 2.5], [1.05, .525, .235, 2.4], [1.10, .485, .21, 2.3], [1.145, .39, .185, 2.1], [1.175, .27, .165, 2.0], [1.195, .17, .15, 2.0]];
function geoBusto() {
  const NV = 60, NU = 40, cu = f => { const ks = PERFIL.map(p => [p[0], p[f]]); return y => {      // Catmull-Rom por altura
    let i = 0; while (i < ks.length - 2 && y > ks[i + 1][0]) i++;
    const a = ks[Math.max(i - 1, 0)], b = ks[i], c = ks[i + 1], d = ks[Math.min(i + 2, ks.length - 1)], s = cl((y - b[0]) / (c[0] - b[0])), h = c[0] - b[0];
    const m1 = (c[1] - a[1]) / Math.max(c[0] - a[0], 1e-4) * h, m2 = (d[1] - b[1]) / Math.max(d[0] - b[0], 1e-4) * h;
    return (2 * s ** 3 - 3 * s * s + 1) * b[1] + (s ** 3 - 2 * s * s + s) * m1 + (-2 * s ** 3 + 3 * s * s) * c[1] + (s ** 3 - s * s) * m2; }; };
  const fa = cu(1), fb = cu(2), fe = cu(3), Y0 = PERFIL[0][0], Y1 = PERFIL[PERFIL.length - 1][0];
  const P = (y, th) => { const a = fa(y), b = fb(y), e = 2 / fe(y), c = Math.cos(th), s = Math.sin(th);
    return new THREE.Vector3(a * Math.sign(c) * Math.pow(Math.abs(c), e), y, b * Math.sign(s) * Math.pow(Math.abs(s), e)); };
  const pos = [], nor = [], uv = [], idx = [];
  for (const cara of [0, 1]) {                    // 0 = frente (z+), 1 = espalda: cada cara proyecta la textura de frente, número SIN curvar
    const base = pos.length / 3;
    for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) {
      const y = Y0 + (Y1 - Y0) * j / NV, th = (cara ? Math.PI : 0) + Math.PI * cl(i / NU, .0001, .9999), p = P(y, th), e = .004;
      const du = P(y, th + e).sub(P(y, th - e)), dv = P(Math.min(y + e, Y1), th).sub(P(Math.max(y - e, Y0), th)), n = dv.cross(du).normalize();
      if (n.x * p.x + n.z * p.z < 0) n.multiplyScalar(-1);
      pos.push(p.x, p.y, p.z); nor.push(n.x, n.y, n.z);
      const ux = p.x / 1.06 * (cara ? -1 : 1);    // -.5…+.5 a lo ancho
      uv.push((cara ? .75 : .25) + ux * .5, (y - Y0) / (Y1 - Y0));
    }
    for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const a = base + j * (NU + 1) + i, b = a + 1, c = a + NU + 1, d = c + 1; idx.push(a, c, b, b, c, d); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); return g;
}
let _gBusto = null; const _tex = {};
function texBusto(num, C) {
  const k = num + JSON.stringify(C); if (_tex[k]) return _tex[k];
  const W = 2048, H = 1024, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
  const Y = y => (1 - (y - .15) / (1.195 - .15)) * H;
  g.fillStyle = C.jersey; g.fillRect(0, 0, W, H);
  if (C.rayas) { g.fillStyle = C.rayas; for (let x = 0; x < W; x += 86) g.fillRect(x, 0, 43, H); for (const u of [0, .5, 1]) g.fillRect((u - .062) * W, 0, .124 * W, Y(.72)); }      // árbitro
  g.fillStyle = C.pantalon; g.fillRect(0, Y(.40), W, H - Y(.40));                       // cintura = pantalón
  g.fillStyle = C.franja; g.fillRect(0, Y(.425), W, Y(.40) - Y(.425));                  // cinturón
  g.fillStyle = 'rgba(0,0,0,.10)'; for (const u of [.02, .48, .52, .98]) g.fillRect(u * W - 3, 0, 6, Y(.42));    // costuras laterales
  // franjas de la manga en el borde de la hombrera (a los lados, x alto)
  for (const cx of [.25, .75]) for (const s of [-1, 1]) { g.fillStyle = C.franja; g.fillRect((cx + s * .196) * W - 13, Y(1.07), 26, Y(.80) - Y(1.07)); }
  // cuello
  g.fillStyle = C.franja; for (const cx of [.25, .75]) { g.beginPath(); g.ellipse(cx * W, Y(1.195), .115 * W, 74, 0, 0, 7); g.fill(); }
  g.fillStyle = 'rgba(0,0,0,.55)'; for (const cx of [.25, .75]) { g.beginPath(); g.ellipse(cx * W, Y(1.195), .092 * W, 50, 0, 0, 7); g.fill(); }
  const s = C.sinNumero ? '' : String(num ?? ''), alto = 470;
  for (const cx of [.25, .75]) {
    g.save(); g.translate(cx * W, Y(.735)); g.font = `700 ${alto}px Bahnschrift, "Arial Black", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
    const w = g.measureText(s).width; g.scale(Math.min(1.25, 520 / w), 1);
    if (C.contorno) { g.strokeStyle = C.contorno; g.lineWidth = 34; g.strokeText(s, 0, 0); }
    g.fillStyle = C.numero; g.fillText(s, 0, 0); g.restore();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return (_tex[k] = t);
}
export const COL_V3 = {
  PHI: { jersey: '#00616a', numero: '#ffffff', contorno: '#0b1114', franja: '#b9c3c8', pantalon: '#eceeec', casco: '#00525b', cascoMetal: .55, reja: '#10161a', luz: '#29d3ff' },
  NE: { jersey: '#eef0ee', numero: '#12305f', contorno: '#c5203a', franja: '#12305f', pantalon: '#12305f', casco: '#b9c1c8', cascoMetal: .8, reja: '#14233d', luz: '#ff7a1a' },
  CHI: { jersey: '#f1f2ef', numero: '#0b162a', contorno: '#c83803', franja: '#c83803', pantalon: '#0b162a', casco: '#0d1a33', cascoMetal: .45, reja: '#8f959b', luz: '#29d3ff' },
  MIN: { jersey: '#4b2580', numero: '#ffffff', contorno: '#ffc62f', franja: '#ffc62f', pantalon: '#f0f0ee', casco: '#43207a', cascoMetal: .5, reja: '#15151a', luz: '#ff7a1a' },
  REF: { jersey: '#f4f4f2', rayas: '#141414', numero: '#141414', franja: '#141414', pantalon: '#17181a', gorra: '#141414', luz: '#ffffff' },
};
// cabeza con gorra (árbitro, entrenadores): cara lisa de maniquí, gorra con visera y, los entrenadores, diadema con micrófono
function cabezaGorra(H, C, E, piel, diadema) {
  const add = (g, m, p = [0, 0, 0], e = [1, 1, 1], r = [0, 0, 0]) => { const o = new THREE.Mesh(g, m); o.position.set(...p); o.scale.set(...e); o.rotation.set(...r); o.castShadow = o.receiveShadow = true; H.add(o); return o; };
  const mP = new THREE.MeshPhysicalMaterial({ color: piel || '#c79a7a', roughness: .5, sheen: .3 }), mG = new THREE.MeshPhysicalMaterial({ color: C.gorra, roughness: .72, sheen: .5 }), mN = new THREE.MeshStandardMaterial({ color: '#14171b', roughness: .45, metalness: .3 });
  add(new THREE.SphereGeometry(.38, 36, 28), mP, [0, -.02 * E, 0], [E * .9, E * 1.16, E]);
  add(new THREE.SphereGeometry(.075, 18, 14), mP, [0, -.07 * E, .385 * E], [E * .8, E * 1.25, E * .95], [-.25, 0, 0]);      // nariz y mentón: se sabe hacia dónde mira
  add(new THREE.SphereGeometry(.12, 18, 14), mP, [0, -.33 * E, .235 * E], [E * 1.05, E * .75, E * .8]);
  add(new THREE.CylinderGeometry(.17, .2, .5, 24), mP, [0, -.42 * E, 0], [E, E * .8, E]);
  add(new THREE.SphereGeometry(.405, 36, 18, 0, Math.PI * 2, 0, Math.PI * .5), mG, [0, .10 * E, -.01 * E], [E * .93, E * .95, E * 1.02]);
  const vis = new THREE.CylinderGeometry(.30, .31, .035, 40, 1, false, -Math.PI / 2, Math.PI), vp = vis.attributes.position;   // visera curva que nace de la gorra (antes sobresalía por los lados)
  for (let i = 0; i < vp.count; i++) vp.setY(i, vp.getY(i) - .9 * vp.getX(i) ** 2); vis.computeVertexNormals();
  add(vis, mG, [0, .15 * E, .20 * E], [E, E, E * 1.4], [.14, 0, 0]);
  if (!diadema) return;
  add(new THREE.TorusGeometry(.44, .028, 10, 40, Math.PI), mN, [0, .06 * E, -.03 * E], [E * .9, E * 1.08, E]);
  for (const s of [-1, 1]) add(new THREE.CylinderGeometry(.13, .13, .09, 24), mN, [s * .37 * E, .02 * E, -.03 * E], [E, E, E], [0, 0, Math.PI / 2]);
  if (diadema === 'sinMicro') return;           // estatua: solo gorra y diadema
  const br = new THREE.CatmullRomCurve3([[-.38, .0, -.02], [-.39, -.10, .12], [-.33, -.18, .27], [-.19, -.22, .37]].map(p => new THREE.Vector3(...p)));
  add(new THREE.TubeGeometry(br, 20, .02, 8), mN, [0, 0, 0], [E, E, E]);
  add(new THREE.SphereGeometry(.05, 14, 12), mN, [-.19 * E, -.22 * E, .37 * E], [E, E, E]);
}
const bronceA = H => H.traverse(o => { if (o.isMesh) o.material = new THREE.MeshPhysicalMaterial({ color: '#7d5a34', roughness: .38, metalness: .9, clearcoat: .25 }); });
export function piezaBusto(F, j, malla, colores, eq = {}) {
  const C = Object.assign({}, COL_V3[String(j.eq).split('_')[0]] || COL_V3.NE, (colores || {})[j.eq] || {});
  if (eq.gorra && j.eq !== 'REF') Object.assign(C, { jersey: eq.camiseta, franja: '#d9dde0', pantalon: eq.pantalon || '#1c1f22', gorra: eq.gorra });     // cuerpo técnico
  for (const o of [...F.children]) o.visible = false;       // fuera la ficha anterior (se conserva su animación)
  if (j.bronce) Object.assign(C, { jersey: '#7d5a34', numero: '#b98d55', contorno: '#4a331c', franja: '#8f6a3f', pantalon: '#6d4d2b', casco: '#7d5a34', reja: '#5d4225' }, C.gorra ? { gorra: '#6d4d2b', sinNumero: true } : {});      // estatua: todo del mismo bronce
  const K = (j.pos === 'OL' || j.pos === 'DL') ? 1.06 : (j.pos === 'DB' || j.pos === 'WR' ? .95 : 1), sh = m => { m.castShadow = m.receiveShadow = true; F.add(m); return m; };
  _gBusto = _gBusto || geoBusto();
  const tela = new THREE.MeshPhysicalMaterial({ color: '#ffffff', map: texBusto(j.num, C), roughness: .62, sheen: .55, sheenRoughness: .45, sheenColor: new THREE.Color('#fff1dc'), bumpMap: malla, bumpScale: .2, clearcoat: .12, clearcoatRoughness: .5 });
  if (j.bronce) { tela.metalness = .88; tela.roughness = .40; tela.sheen = 0; tela.clearcoat = .25; }
  const b = sh(new THREE.Mesh(_gBusto, tela)); b.scale.set(K, 1, K);
  // base torneada de dos escalones con aro LED empotrado
  const metal = new THREE.MeshPhysicalMaterial({ color: j.bronce ? '#6d4d2b' : '#20262e', roughness: .28, metalness: .9, clearcoat: .5, clearcoatRoughness: .2 });
  sh(new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [.46, 0], [.475, .012], [.475, .055], [.46, .068], [.395, .072], [.385, .082], [.385, .118], [.37, .132], [.25, .152], [0, .156]].map(p => new THREE.Vector2(...p)), 72), metal));
  const led = new THREE.Mesh(new THREE.TorusGeometry(.43, .013, 10, 72), new THREE.MeshBasicMaterial({ color: new THREE.Color(C.luz).multiplyScalar(1.5) })); led.rotation.x = Math.PI / 2; led.position.y = .074; if (!j.bronce) F.add(led);
  // casco real
  const H = new THREE.Group(); H.position.y = 1.345; H.rotation.order = 'YXZ'; F.add(H); const E = .43 * (.5 + K / 2);
  if (C.gorra) { cabezaGorra(H, C, E, j.piel, j.eq === 'REF' ? false : j.bronce ? 'sinMicro' : true); if (j.bronce) bronceA(H); return H; }
  const mk = (g, m, sin) => { if (!g) return; const o = new THREE.Mesh(g, m); o.castShadow = true; o.receiveShadow = !sin; o.scale.setScalar(E); H.add(o); };
  mk(_casco.concha, new THREE.MeshPhysicalMaterial({ color: C.casco, roughness: .3, metalness: C.cascoMetal, clearcoat: 1, clearcoatRoughness: .16 }));
  mk(_casco.reja, new THREE.MeshPhysicalMaterial({ color: C.reja, roughness: .35, metalness: .55, clearcoat: .6 }), true);      // sin recibir sombra: tan delgada se rayaba sola
  mk(_casco.forro, new THREE.MeshStandardMaterial({ color: '#15181c', roughness: .9 }));
  mk(_casco.correa, new THREE.MeshStandardMaterial({ color: '#f1efe8', roughness: .7 }));
  const cara = new THREE.Mesh(new THREE.SphereGeometry(.33, 24, 18), new THREE.MeshStandardMaterial({ color: '#0b0d10', roughness: .8 })); cara.scale.set(E * 1.05, E * 1.25, E * 1.05); cara.position.set(0, -.02, .015); H.add(cara);
  if (j.bronce) bronceA(H);
  return H;
}

// ======================================================================================================== PASTO QUE REACCIONA
const NP = 320, RX = [26, 66], RZ = [-20, 20];
export const PISO = { on: false, u: null, datos: null, tex: null, pin: null };
export function abrePiso(reg) {
  if (reg) { [RX[0], RX[1]] = reg.x || RX; [RZ[0], RZ[1]] = reg.z || RZ; }
  PISO.on = true; PISO.datos = new Float32Array(NP * NP * 4);
  PISO.tex = new THREE.DataTexture(PISO.datos, NP, NP, THREE.RGBAFormat, THREE.FloatType); PISO.tex.magFilter = PISO.tex.minFilter = THREE.LinearFilter; PISO.tex.needsUpdate = true;
  const cv = document.createElement('canvas'); cv.width = cv.height = 2048; PISO.pin = { cv, g: cv.getContext('2d'), clave: '' };
  PISO.pin.tex = new THREE.CanvasTexture(cv); PISO.pin.tex.colorSpace = THREE.SRGBColorSpace; PISO.pin.tex.flipY = false; PISO.pin.tex.anisotropy = 16;
  PISO.u = { uPis: { value: PISO.tex }, uPin: { value: PISO.pin.tex }, uReg: { value: new THREE.Vector4(RX[0], RZ[0], RX[1] - RX[0], RZ[1] - RZ[0]) }, uSolD: { value: new THREE.Vector3(0, 1, 0) }, uContra: { value: .55 } };
}
// GLSL que comparten el campo y las hojas (uv del piso: x → u, z → v)
export const GLSL_PISO = 'uniform sampler2D uPis, uPin; uniform vec4 uReg; uniform vec3 uSolD; uniform float uContra;\n';
export function pisadas(jug, ondas) {
  const D = PISO.datos, px = NP / (RX[1] - RX[0]), pz = NP / (RZ[1] - RZ[0]), DUR = 1.7, PASO = 1 / 24;
  return (t, tj) => {
    D.fill(0);
    const sello = (x, z, r, dx, dz, f, abre) => {
      const cx = (x - RX[0]) * px, cz = (z - RZ[0]) * pz, R = r * px, i0 = Math.max(1, Math.floor(cx - R)), i1 = Math.min(NP - 2, Math.ceil(cx + R)), k0 = Math.max(1, Math.floor(cz - R)), k1 = Math.min(NP - 2, Math.ceil(cz + R));
      for (let k = k0; k <= k1; k++) for (let i = i0; i <= i1; i++) {
        const ex = (i + .5 - cx) / R, ez = (k + .5 - cz) / R, d = Math.hypot(ex, ez); if (d >= 1) continue;
        const w = f * sst((1 - d) * 1.8), o = (k * NP + i) * 4; if (w <= D[o + 2] * .98) continue;
        const u = abre / Math.max(d, .15); D[o] = (dx + ex * u) * w; D[o + 1] = (dz + ez * u) * w; D[o + 2] = w; D[o + 3] = 1;
      }
    };
    for (const J of jug) {
      if (!J.raiz.visible) continue;
      for (let s = DUR; s > 0; s -= PASO) {
        const a = J.posEn(tj - s), b = J.posEn(tj - s + PASO), v = Math.hypot(b[0] - a[0], b[1] - a[1]) / PASO; if (v < .7) continue;
        sello(a[0], a[1], .47, (b[0] - a[0]) / PASO / v * .8, (b[1] - a[1]) / PASO / v * .8, .8 * (1 - s / DUR) ** .8, .35);
      }
      const [x, z] = J.posEn(tj); sello(x, z, .74, 0, 0, 1, 1);
    }
    for (const o of ondas || []) {                 // onda de choque: anillo que tumba el pasto hacia fuera
      const q = (t - o.t0) / (o.dur || 1.1); if (q <= 0 || q >= 1) continue;
      const R = (o.radio || 9) * (1 - (1 - q) ** 2.2), an = o.ancho || 1.5, f = (o.fuerza || 1.5) * (1 - q) ** .8;
      const x0 = Math.max(1, Math.floor((o.x - R - an - RX[0]) * px)), x1 = Math.min(NP - 2, (o.x + R + an - RX[0]) * px), z0 = Math.max(1, Math.floor((o.z - R - an - RZ[0]) * pz)), z1 = Math.min(NP - 2, (o.z + R + an - RZ[0]) * pz);
      for (let k = z0; k <= z1; k++) for (let i = x0; i <= x1; i++) {
        const ex = RX[0] + (i + .5) / px - o.x, ez = RZ[0] + (k + .5) / pz - o.z, d = Math.hypot(ex, ez) || 1, w = f * sst(1 - Math.abs(d - R) / an); if (w <= 0) continue;
        const p = (k * NP + i) * 4; D[p] += ex / d * w; D[p + 1] += ez / d * w; D[p + 2] = Math.min(1, D[p + 2] + w * .22);
      }
    }
    PISO.tex.needsUpdate = true;
  };
}
// PINTURA: letras que CRECEN sobre las hojas (barrido) y se despintan. {texto, sub, x, z, giro (0 = se lee desde z+), alto (yd), color, t0, t1}
export function pintura(items) {
  const { cv, g, tex } = PISO.pin, N = cv.width, ex = N / (RX[1] - RX[0]), ez = N / (RZ[1] - RZ[0]);
  return t => {
    const st = items.map(it => [sst((t - it.t0) / (it.entra || .45)), it.t1 === undefined ? 1 : 1 - sst((t - it.t1) / .35)]), clave = st.map(q => q.map(v => v.toFixed(2)).join()).join('|');
    if (clave === PISO.pin.clave) return; PISO.pin.clave = clave;
    g.clearRect(0, 0, N, N);
    items.forEach((it, k) => {
      const [e, s] = st[k]; if (e * s < .005) return;
      g.save(); g.setTransform(ex, 0, 0, ez, (it.x - RX[0]) * ex, (it.z - RZ[0]) * ez); g.rotate(-(it.giro || 0) * Math.PI / 180); g.globalAlpha = s;
      const al = it.alto || 1.5; g.font = `700 ${al}px Bahnschrift, "Arial Black", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
      const w = Math.max(g.measureText(it.texto).width, .1) + al * .5;
      g.beginPath(); g.rect(-w / 2, -al, w * e, al * 2.4); g.clip();
      g.strokeStyle = 'rgba(4,14,10,.92)'; g.lineWidth = al * .2; g.strokeText(it.texto, 0, 0); g.fillStyle = it.color || '#ffffff'; g.fillText(it.texto, 0, 0);
      if (it.sub) { g.font = `700 ${al * .46}px Bahnschrift, sans-serif`; g.lineWidth = al * .13; g.strokeText(it.sub, 0, al * .83); g.fillStyle = it.colorSub || '#ffd24a'; g.fillText(it.sub, 0, al * .83); }
      g.restore();
    });
    tex.needsUpdate = true;
  };
}

// costura que sigue la curva del cuero (la anterior era una regla recta y sus puntas flotaban)
export function costuraBalon(bal) {
  for (const o of [...bal.g.children]) if (o.isMesh && o.geometry.type === 'BoxGeometry') o.visible = false;
  bal.b.geometry.computeBoundingBox(); const q = bal.b.geometry.boundingBox, L = q.max.z, R = q.max.y, y = z => R * Math.pow(1 - (z / L) ** 2, .72);
  const cu = new THREE.MeshStandardMaterial({ color: '#f1ece0', roughness: .6 }), Z = L * .36;
  const linea = new THREE.CatmullRomCurve3([...Array(13)].map((_, i) => { const z = -Z + 2 * Z * i / 12; return new THREE.Vector3(0, y(z) + R * .012, z); }));
  bal.g.add(new THREE.Mesh(new THREE.TubeGeometry(linea, 24, R * .035, 8), cu));
  for (let i = 0; i < 8; i++) { const z = -Z * .88 + 1.76 * Z * i / 7, a = .24, pts = [-1, -.5, 0, .5, 1].map(k => new THREE.Vector3(Math.sin(k * a) * y(z), Math.cos(k * a) * y(z) + R * .02, z));
    bal.g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 10, R * .036, 8), cu)); }
}

// ======================================================================================================== HILO DEL BALÓN
// el camino REAL del balón (lo recorre la misma función que lo mueve) queda como un hilo de luz que se consume por la cola
export function hiloBalon(it, col, enT, reloj) {
  const N = 420, T0 = it.de, T1 = it.a; let malla = null;
  const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { uC: { value: new THREE.Color(col) }, uP: { value: 0 }, uO: { value: 1 }, uCola: { value: it.cola || .55 }, uT: { value: 0 } },
    vertexShader: 'attribute vec3 tg, crudo; attribute float s, l; varying float vS, vL, vD; uniform float uP; void main(){ vec4 w = modelMatrix * vec4(mix(position, crudo, smoothstep(uP - .05, uP - .005, s)), 1.); vec3 v = normalize(cameraPosition - w.xyz); vec3 n = normalize(cross(tg, v) + 1e-5); vD = distance(cameraPosition, w.xyz); w.xyz += n * l * (.045 + .05 * smoothstep(uP - .12, uP, s)); vS = s; vL = l; gl_Position = projectionMatrix * viewMatrix * w; }',
    fragmentShader: 'uniform vec3 uC; uniform float uP, uO, uCola, uT; varying float vS, vL, vD; void main(){ if (vS > uP) discard; float e = exp(-vL * vL * 4.); float k = smoothstep(uP - uCola, uP, vS); float n = exp(-vL * vL * 40.); float a = uO * e * (.10 + .9 * k * k) * smoothstep(.8, 3., vD); a *= .8 + .2 * sin(vS * 160. - uT * 14.); gl_FragColor = vec4(mix(uC, vec3(1., .97, .88), n * k) * a * 1.5, a); }' });
  const arma = () => {
    const cr = []; for (let i = 0; i < N; i++) cr.push(enT(T0 + (T1 - T0) * i / (N - 1)));
    const V = 22, pts = cr.map((_, i) => { const m = Math.min(V, i, N - 1 - i), a = new THREE.Vector3(); let w = 0;     // curva suave (sin esquinas al cambiar de mano); la punta va pegada al balón real
      for (let k = -m; k <= m; k++) { const p = Math.exp(-((k / (V * .5)) ** 2)); a.addScaledVector(cr[i + k], p); w += p; } return a.multiplyScalar(1 / w); });
    const pos = [], crudo = [], tg = [], s = [], l = [], idx = [];
    for (let i = 0; i < N; i++) { const a = pts[Math.max(i - 2, 0)], b = pts[Math.min(i + 2, N - 1)], d = b.clone().sub(a).normalize();
      for (const L of [-1, 1]) { pos.push(pts[i].x, pts[i].y, pts[i].z); crudo.push(cr[i].x, cr[i].y, cr[i].z); tg.push(d.x, d.y, d.z); s.push(i / (N - 1)); l.push(L); } if (i) { const q = (i - 1) * 2; idx.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); } }
    const g = new THREE.BufferGeometry(); for (const [n, v, k] of [['position', pos, 3], ['crudo', crudo, 3], ['tg', tg, 3], ['s', s, 1], ['l', l, 1]]) g.setAttribute(n, new THREE.Float32BufferAttribute(v, k)); g.setIndex(idx);
    malla = new THREE.Mesh(g, mat); malla.frustumCulled = false; A.scene.add(malla);
  };
  return t => {
    const tj = reloj(t); if (!malla) { arma(); enT(tj); }      // al medir el camino movió las piezas: las regresa a su instante
    mat.uniforms.uP.value = cl((tj - T0) / (T1 - T0)); mat.uniforms.uT.value = t;
    mat.uniforms.uO.value = it.t1 === undefined ? 1 : 1 - cl((t - it.t1) / (it.sale || .8)); malla.visible = tj > T0 && mat.uniforms.uO.value > .01;
  };
}

// ======================================================================================================== ATARDECER
const CIELO = 'vec3 cielo(vec3 d, vec3 s){ float h = d.y; vec3 bajo = vec3(1., .60, .30), medio = vec3(.98, .77, .60), alto = vec3(.36, .52, .82);'
  + ' vec3 c = mix(bajo, medio, smoothstep(.0, .16, h)); c = mix(c, alto, smoothstep(.12, .62, h)); float k = max(dot(d, s), 0.); return c + vec3(1., .72, .38) * (pow(k, 7.) * .45 + pow(k, 90.) * 2.4); }';
export function muroAtardecer(c, sd) {
  const mat = new THREE.ShaderMaterial({ side: THREE.BackSide, fog: false, depthWrite: false, uniforms: { uS: { value: sd } },
    vertexShader: 'varying vec3 vP; varying vec2 vUv; void main(){ vUv = uv; vP = (modelMatrix * vec4(position, 1.)).xyz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: CIELO + ' uniform vec3 uS; varying vec3 vP; varying vec2 vUv; void main(){ vec3 col = cielo(normalize(vec3(vP.x, max(vP.y - 8., 0.), vP.z)), uS);'
      + ' float m = smoothstep(.055, .035, abs(fract(vUv.x * 64.) - .5)) + smoothstep(.05, .03, abs(fract(vUv.y * 7.) - .5)); col = mix(col, vec3(.16, .13, .14), clamp(m, 0., 1.) * .85); gl_FragColor = vec4(col, 1.); }' });
  const g = new THREE.CylinderGeometry(1, 1, 90, 160, 1, true), m = new THREE.Mesh(g, mat); m.scale.set(158, 1, 118); m.position.y = 40; m.renderOrder = -5; A.scene.add(m);
  const es = new THREE.Scene(), em = new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { uS: { value: sd } }, vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: CIELO + ' uniform vec3 uS; varying vec3 vP; void main(){ vec3 d = normalize(vP); vec3 c = d.y > 0. ? cielo(d, uS) : mix(vec3(.62, .46, .30), vec3(.16, .24, .12), clamp(-d.y * 3., 0., 1.)); float p = step(.62, d.y) * step(.5, fract(d.x * 5.)); gl_FragColor = vec4(c + p * .7, 1.); }' });
  es.add(new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24), em));
  const pm = new THREE.PMREMGenerator(A.renderer); A.scene.environment = pm.fromScene(es, .015).texture;
}
export function techoAtardecer(YT) {                // techo translúcido encendido por el sol bajo + cerchas
  const cv = document.createElement('canvas'); cv.width = 2048; cv.height = 1536; const g = cv.getContext('2d'), gr = g.createLinearGradient(2048, 0, 0, 1536);
  gr.addColorStop(0, '#ffd9a3'); gr.addColorStop(.45, '#e8b98f'); gr.addColorStop(1, '#8d8aa0'); g.fillStyle = gr; g.fillRect(0, 0, 2048, 1536);
  g.fillStyle = 'rgba(52,42,46,.9)'; for (let x = 0; x < 2048; x += 128) g.fillRect(x, 0, 12, 1536); for (let y = 0; y < 1536; y += 96) g.fillRect(0, y, 2048, 6);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshBasicMaterial({ map: t, side: THREE.DoubleSide, fog: false });
}

// ======================================================================================================== PÚBLICO VIVO
function junta(gs) {                                // une geometrías en una (con el atributo aBr: -1/+1 = brazo, 0 = cuerpo)
  const P = [], N = [], B = []; for (const [g0, br] of gs) { const g = g0.index ? g0.toNonIndexed() : g0; P.push(...g.attributes.position.array); N.push(...g.attributes.normal.array); for (let i = 0; i < g.attributes.position.count; i++) B.push(br); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('aBr', new THREE.Float32BufferAttribute(B, 1)); return g;
}
export function geoAficionado() {
  const t = new THREE.CapsuleGeometry(.2, .36, 3, 9); t.scale(1, 1, .72); t.translate(0, .38, 0);
  const br = s => { const b = new THREE.CapsuleGeometry(.055, .4, 2, 6); b.translate(s * .25, .4, .02); return b; };
  return junta([[t, 0], [br(-1), -1], [br(1), 1]]);
}
export function publicoVivo(mats, euforia) {
  const u = { uTp: { value: 0 }, uEu: { value: 0 } };
  for (const [m, brazos] of mats) m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, u);
    sh.vertexShader = 'uniform float uTp, uEu;' + (brazos ? ' attribute float aBr;' : '') + '\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      float fz = fract(sin(dot(instanceMatrix[3].xz, vec2(12.9898, 78.233))) * 43758.5453);
      float en = smoothstep(fz * .55, fz * .55 + .4, uEu);                       // no todos a la vez: la ola de gente que se levanta
      ${brazos ? `if (abs(aBr) > .5) { float an = aBr * mix(.12, 2.55 + .35 * sin(uTp * (7. + 3. * fz) + fz * 6.28), en); vec2 q = transformed.xy - vec2(aBr * .23, .62); float ca = cos(an), sa = sin(an); transformed.xy = vec2(aBr * .23, .62) + vec2(ca * q.x - sa * q.y, sa * q.x + ca * q.y); }` : ''}
      transformed.y += en * (.12 + abs(sin(uTp * (4.6 + 1.8 * fz) + fz * 6.28)) * .34) + .015 * sin(uTp * 1.6 + fz * 6.28);`);
  };
  A.actualizables.push(t => { u.uTp.value = t; u.uEu.value = A.claves(euforia, t, 0); });
}

// ======================================================================================================== CÁMARA VIVA
export function camaraViva(o) {                      // cámara en mano (muy leve) + golpe corto en los instantes `golpes` [[t, fuerza], …]
  const k = o.mano ?? .5, n = (t, s) => Math.sin(t * 1.7 + s) * .5 + Math.sin(t * 3.1 + s * 2.3) * .3 + Math.sin(t * 5.3 + s * 4.1) * .2;
  A.posCamara.push(t => {
    let g = 0; for (const [tg, f] of o.golpes || []) { const q = t - tg; if (q >= 0 && q < .7) g += f * Math.exp(-q * 7); }
    const a = .0035 * k, b = .012 * g;
    A.camera.rotateX(n(t, 1) * a + Math.sin(t * 61) * b); A.camera.rotateY(n(t, 5) * a + Math.sin(t * 53 + 1) * b); A.camera.rotateZ(n(t, 9) * a * .6 + (o.alabeo ? A.claves(o.alabeo, t, 0) * Math.PI / 180 : 0));
    A.camera.updateMatrixWorld();
  });
}
