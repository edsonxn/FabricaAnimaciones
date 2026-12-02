// ATLAS 3D (nucleo/atlas3d, 2-dic-2026): el mapa 2D del juego se convierte en maqueta 3D.
// Réplica del lenguaje visual de «Azeroth Mapped Out» para Crónicas de Warcraft: el relieve SUBE desde el propio mapa,
// las zonas se recortan y se levantan como losas con canto y sombra, los árboles crecen encima, anochece, los caminos se
// encienden farol por farol, rutas punteadas que se dibujan sobre el terreno, niebla que se arrastra y modelos 3D del juego
// (glTF de wow.export) parados encima con su animación. Las etiquetas 2D las pone Python con las ANCLAS que devuelve esto.
//
// ?escena=<json> → window.cuadro(t) dibuja el instante t y devuelve PNG/JPEG (dataURL); window.anclas() devuelve
// {id: [x, y, visible]} en píxeles del último cuadro. Coordenadas: u, v = fracción del mapa (0,0 arriba-izquierda).
// Ver docs/estilo_atlas3d.md para el formato de la escena.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';

const Q = new URLSearchParams(location.search);
const MAPA = 100;
const clamp = (x, a = 0, b = 1) => Math.min(Math.max(x, a), b);
const suave = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const suave5 = x => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };

let E, W, H, renderer, scene, camera, sol, cielo, ambiente;
let D = 66.7;                       // profundidad del mapa en unidades (100 de ancho)
let alt = null, AW = 0, AH = 0;     // mapa de alturas 0..1
let escRelieve = 0;                 // escala actual del relieve (unidades)
const actualizables = [];           // fn(t) por capa
const anclasDef = {};
let ultimasAnclas = {};
let ultimoT = 0;

// ------------------------------------------------------------------ utilidades
const cargarImg = url => new Promise((ok, mal) => {
  const im = new Image(); im.crossOrigin = 'anonymous';
  im.onload = () => ok(im); im.onerror = () => mal(new Error('no carga ' + url)); im.src = url;
});
function claves(k, t, def = 0) {          // [[t, v], ...] lineal con suavizado por tramo; número suelto = constante
  if (k === undefined || k === null) return def;
  if (typeof k === 'number') return k;
  if (t <= k[0][0]) return k[0][1];
  for (let i = 0; i < k.length - 1; i++) {
    const [a, va] = k[i], [b, vb] = k[i + 1];
    if (t <= b) return va + (vb - va) * suave((t - a) / Math.max(b - a, 1e-6));
  }
  return k[k.length - 1][1];
}
function rnd(semilla) { let s = semilla >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
function alturaUV(u, v) {
  if (!alt) return 0;
  const x = clamp(u) * (AW - 1), y = clamp(v) * (AH - 1);
  const x0 = Math.floor(x), y0 = Math.floor(y), x1 = Math.min(x0 + 1, AW - 1), y1 = Math.min(y0 + 1, AH - 1);
  const fx = x - x0, fy = y - y0;
  return (alt[y0 * AW + x0] * (1 - fx) + alt[y0 * AW + x1] * fx) * (1 - fy) + (alt[y1 * AW + x0] * (1 - fx) + alt[y1 * AW + x1] * fx) * fy;
}
const suelo = (u, v) => alturaUV(u, v) * escRelieve;
const P = (u, v, dy = 0) => new THREE.Vector3((u - .5) * MAPA, suelo(u, v) + dy, (v - .5) * D);
function dentro(pol, u, v) {
  let c = false;
  for (let i = 0, j = pol.length - 1; i < pol.length; j = i++) {
    const [ui, vi] = pol[i], [uj, vj] = pol[j];
    if (((vi > v) !== (vj > v)) && (u < (uj - ui) * (v - vi) / (vj - vi) + ui)) c = !c;
  }
  return c;
}
function polilinea(pts, paso) {            // puntos (u, v) cada `paso` unidades del mundo, con distancia acumulada
  const out = []; let acum = 0;
  for (let i = 0; i < pts.length - 1; i++) {
    const a = pts[i], b = pts[i + 1];
    const dx = (b[0] - a[0]) * MAPA, dz = (b[1] - a[1]) * D, L = Math.hypot(dx, dz);
    const n = Math.max(1, Math.floor(L / paso));
    for (let k = 0; k < n; k++) { const s = k / n; out.push([a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s, acum + L * s]); }
    acum += L;
  }
  const z = pts[pts.length - 1]; out.push([z[0], z[1], acum]);
  return { pts: out, total: acum };
}
function texturaRadial(c1 = 'rgba(255,220,140,1)', c2 = 'rgba(255,160,40,0)') {
  const cv = document.createElement('canvas'); cv.width = cv.height = 128;
  const g = cv.getContext('2d'), gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, c1); gr.addColorStop(.25, c1.replace(/[\d.]+\)$/, '.55)')); gr.addColorStop(1, c2);
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function texturaNube(semilla) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 256;
  const g = cv.getContext('2d'), r = rnd(semilla);
  for (let i = 0; i < 26; i++) {
    const x = 128 + (r() - .5) * 120, y = 128 + (r() - .5) * 80, rad = 30 + r() * 60;
    const gr = g.createRadialGradient(x, y, 0, x, y, rad);
    gr.addColorStop(0, 'rgba(255,255,255,.22)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  }
  const t = new THREE.CanvasTexture(cv); return t;
}

// ------------------------------------------------------------------ material del mapa (gris / tinte / oscuro / foco)
function materialMapa(tex, op = {}) {
  const m = new THREE.MeshLambertMaterial({ map: tex, transparent: !!op.transparente });
  m.userData.u = { uGris: { value: 0 }, uOscuro: { value: 0 }, uTinte: { value: new THREE.Color(op.tinte || '#ffffff') },
                   uTinteK: { value: 0 }, uFoco: { value: op.foco || null }, uFocoK: { value: 0 }, uSat: { value: 1 } };
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, m.userData.u);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
      uniform float uGris, uOscuro, uTinteK, uFocoK, uSat; uniform vec3 uTinte; uniform sampler2D uFoco;`)
      .replace('#include <map_fragment>', `#include <map_fragment>
      {
        float l = dot(diffuseColor.rgb, vec3(.299, .587, .114));
        float fuera = 1.0;
        ${op.foco ? 'fuera = 1.0 - texture2D(uFoco, vMapUv).r * uFocoK;' : ''}
        diffuseColor.rgb = mix(vec3(l), diffuseColor.rgb, uSat);
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l) * vec3(.93, .9, .85), uGris * fuera);
        diffuseColor.rgb = mix(diffuseColor.rgb, uTinte * (.35 + l * 1.25), uTinteK);
        diffuseColor.rgb *= 1.0 - uOscuro * fuera;
      }`);
  };
  return m;
}

// ------------------------------------------------------------------ capas
async function capaMapa(c) {
  const tex = await new THREE.TextureLoader().loadAsync(c.textura);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  D = MAPA * tex.image.height / tex.image.width;
  if (c.altura) {
    const im = await cargarImg(c.altura);
    AW = Math.min(im.width, 1024); AH = Math.round(AW * im.height / im.width);
    const cv = document.createElement('canvas'); cv.width = AW; cv.height = AH;
    const g = cv.getContext('2d'); g.drawImage(im, 0, 0, AW, AH);
    const px = g.getImageData(0, 0, AW, AH).data;
    alt = new Float32Array(AW * AH);
    for (let i = 0; i < AW * AH; i++) alt[i] = px[i * 4] / 255;
  }
  let foco = null;
  if (c.foco) { foco = await new THREE.TextureLoader().loadAsync(c.foco); }
  const SX = c.segs || 400, SZ = Math.round(SX * D / MAPA);
  const geo = new THREE.PlaneGeometry(MAPA, D, SX, SZ); geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position, uvs = [];
  for (let i = 0; i < pos.count; i++) uvs.push([pos.getX(i) / MAPA + .5, pos.getZ(i) / D + .5]);
  const mat = materialMapa(tex, { foco, tinte: c.tinte });
  const malla = new THREE.Mesh(geo, mat); malla.receiveShadow = true; malla.castShadow = !!c.sombra_propia;
  scene.add(malla);
  // falda: el mapa sigue más allá de sus bordes (borroso y oscuro) para que la cámara inclinada nunca vea el vacío
  if (c.falda !== false) {
    const f = new THREE.Mesh(new THREE.PlaneGeometry(MAPA * 6, D * 6), new THREE.MeshLambertMaterial({ color: c.falda || '#3a3122' }));
    f.rotation.x = -Math.PI / 2; f.position.y = -.05; f.receiveShadow = true; scene.add(f);
  }
  let ultima = -1;
  actualizables.push(t => {
    escRelieve = claves(c.relieve, t, 0);
    if (Math.abs(escRelieve - ultima) > 1e-4) {
      for (let i = 0; i < pos.count; i++) pos.setY(i, alturaUV(uvs[i][0], uvs[i][1]) * escRelieve);
      pos.needsUpdate = true; geo.computeVertexNormals(); ultima = escRelieve;
    }
    const u = mat.userData.u;
    u.uGris.value = claves(c.gris, t); u.uOscuro.value = claves(c.oscuro, t); u.uTinteK.value = claves(c.tinteK, t);
    u.uFocoK.value = claves(c.focoK, t, 1); u.uSat.value = claves(c.sat, t, 1);
  });
}

async function capaLosa(c) {
  const tex = await new THREE.TextureLoader().loadAsync(c.textura || E._texturaMapa);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const sh = new THREE.Shape(c.poligono.map(([u, v]) => new THREE.Vector2((u - .5) * MAPA, -(v - .5) * D)));
  const grosor = c.grosor || 1.2;
  const geo = new THREE.ExtrudeGeometry(sh, { depth: grosor, bevelEnabled: true, bevelThickness: grosor * .12,
                                               bevelSize: grosor * .12, bevelSegments: 2, curveSegments: 4 });
  geo.rotateX(-Math.PI / 2);
  const p = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / MAPA + .5, 1 - (p.getZ(i) / D + .5));
  uv.needsUpdate = true; geo.computeVertexNormals();
  const top = materialMapa(tex, { tinte: c.tinte || '#ffffff' });
  const lado = new THREE.MeshLambertMaterial({ color: c.canto || '#2a2418' });
  const m = new THREE.Mesh(geo, [top, lado]); m.castShadow = true; m.receiveShadow = true;
  const g = new THREE.Group(); g.add(m); scene.add(g);
  if (c.ancla) anclasDef[c.ancla] = () => { const [u, v] = c.centro || centroide(c.poligono); return P(u, v, g.position.y + grosor + .3); };
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    g.visible = op > .01;
    const e = claves(c.elev, t, 0);
    g.position.y = e - grosor * (1 - claves(c.sale, t, 1));
    top.userData.u.uTinteK.value = claves(c.tinteK, t, .5); top.userData.u.uGris.value = claves(c.gris, t, 0);
    top.userData.u.uOscuro.value = claves(c.oscuro, t, 0);
    for (const mm of [top, lado]) { mm.transparent = op < .999; mm.opacity = op; }
  });
}
const centroide = pol => [pol.reduce((s, p) => s + p[0], 0) / pol.length, pol.reduce((s, p) => s + p[1], 0) / pol.length];

function capaArboles(c) {
  const r = rnd(c.semilla || 7), n = c.n || 900, pos = [];
  const [u0, v0, u1, v1] = c.poligono.reduce((b, [u, v]) => [Math.min(b[0], u), Math.min(b[1], v), Math.max(b[2], u), Math.max(b[3], v)], [1, 1, 0, 0]);
  let intentos = 0;
  while (pos.length < n && intentos++ < n * 40) {
    const u = u0 + r() * (u1 - u0), v = v0 + r() * (v1 - v0);
    if (!dentro(c.poligono, u, v)) continue;
    if (c.huecos && c.huecos.some(h => dentro(h, u, v))) continue;
    pos.push([u, v, r(), .7 + r() * .6, r() * 6.28]);
  }
  const copa = new THREE.IcosahedronGeometry(1, 1); copa.scale(1, 1.15, 1); copa.translate(0, 1.5, 0);
  const tronco = new THREE.CylinderGeometry(.16, .22, 1, 5); tronco.translate(0, .5, 0);
  const mc = new THREE.MeshLambertMaterial({ color: c.color || '#2f4a26', flatShading: true });
  const mt = new THREE.MeshLambertMaterial({ color: '#3b2a1a' });
  const ic = new THREE.InstancedMesh(copa, mc, pos.length), it = new THREE.InstancedMesh(tronco, mt, pos.length);
  ic.castShadow = it.castShadow = true; ic.receiveShadow = true;
  // variación de color por árbol
  const col = new THREE.Color(), base = new THREE.Color(c.color || '#2f4a26');
  pos.forEach((q, i) => { col.copy(base).offsetHSL((q[2] - .5) * .04, 0, (q[3] - 1) * .12); ic.setColorAt(i, col); });
  scene.add(ic, it);
  const M = new THREE.Matrix4(), S = new THREE.Vector3(), Qt = new THREE.Quaternion(), Y = new THREE.Vector3(0, 1, 0);
  const tam = c.tam || .9, [t0, t1] = c.crecer || [0, 0];
  actualizables.push(t => {
    const salida = claves(c.op, t, 1);
    pos.forEach((q, i) => {
      const k = t1 > t0 ? suave5((t - t0 - q[2] * (t1 - t0) * .75) / Math.max((t1 - t0) * .25, .2)) : 1;
      const s = Math.max(1e-3, k * q[3] * tam * salida);
      Qt.setFromAxisAngle(Y, q[4]); S.set(s, s, s);
      M.compose(P(q[0], q[1]), Qt, S); ic.setMatrixAt(i, M); it.setMatrixAt(i, M);
    });
    ic.instanceMatrix.needsUpdate = it.instanceMatrix.needsUpdate = true;
    ic.visible = it.visible = salida > .01;
  });
}

function capaLuces(c) {
  const { pts, total } = polilinea(c.ruta, c.paso || 1.6);
  const tex = texturaRadial(c.nucleo || 'rgba(255,236,170,1)', 'rgba(255,150,40,0)');
  const texH = texturaRadial('rgba(255,190,90,.9)', 'rgba(255,140,30,0)');
  const sprites = pts.map(([u, v, d], i) => {
    const a = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    const b = new THREE.Sprite(new THREE.SpriteMaterial({ map: texH, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .5 }));
    scene.add(a, b); return { a, b, u, v, d, f: i * 1.7 };
  });
  const tam = c.tam || 1.1, [t0, dur] = [c.t0 || 0, c.dur || 2];
  actualizables.push(t => {
    const fuera = claves(c.op, t, 1), noche = claves(E.noche, t, 0);
    for (const s of sprites) {
      const k = suave((t - t0 - dur * s.d / total) / .35) * fuera;
      const parp = 1 + .12 * Math.sin(t * 9 + s.f) + .06 * Math.sin(t * 23 + s.f * 2);
      s.a.position.copy(P(s.u, s.v, .45)); s.b.position.copy(P(s.u, s.v, .12));
      s.a.scale.setScalar(tam * k * parp); s.b.scale.setScalar(tam * 3.2 * k);
      s.a.material.opacity = k * (.55 + .45 * noche); s.b.material.opacity = k * .45 * (.35 + .65 * noche);
      s.a.visible = s.b.visible = k > .01;
    }
  });
}

function capaRuta(c) {                     // línea punteada sobre el terreno que se dibuja de t0 a t0+dur
  const guion = c.guion || 1.3, hueco = c.hueco || .8, ancho = c.ancho || .32;
  const { pts, total } = polilinea(c.ruta, .25);
  const mat = new THREE.MeshBasicMaterial({ color: c.color || '#b3261e', transparent: true, depthWrite: false });
  const borde = new THREE.MeshBasicMaterial({ color: c.borde || '#3a0d08', transparent: true, depthWrite: false });
  const segs = [];
  for (let d = 0; d < total; d += guion + hueco) {
    const a = muestra(pts, d), b = muestra(pts, Math.min(d + guion, total));
    const g = new THREE.PlaneGeometry(1, 1); g.rotateX(-Math.PI / 2);
    const m1 = new THREE.Mesh(g, mat), m0 = new THREE.Mesh(g, borde);
    m1.renderOrder = 6; m0.renderOrder = 5; scene.add(m0, m1);
    segs.push({ a, b, d, m1, m0 });
  }
  let cabeza = null;
  if (c.punta !== false) {
    cabeza = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,90,70,1)', 'rgba(255,40,20,0)'),
      blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    scene.add(cabeza);
  }
  const [t0, dur] = [c.t0 || 0, c.dur || 2];
  actualizables.push(t => {
    const op = claves(c.op, t, 1), hasta = total * suave((t - t0) / dur);
    for (const s of segs) {
      const vis = s.d < hasta && op > .01;
      s.m1.visible = s.m0.visible = vis;
      if (!vis) continue;
      const fin = Math.min(s.d + guion, hasta), b = muestra(pts, fin);
      const A = P(s.a[0], s.a[1], .35 + (c.dy || 0)), B = P(b[0], b[1], .35 + (c.dy || 0)), L = A.distanceTo(B) || .01;
      for (const [m, w, dy] of [[s.m1, ancho, .02], [s.m0, ancho * 1.8, 0]]) {
        m.position.copy(A).add(B).multiplyScalar(.5); m.position.y += dy;
        m.scale.set(w, 1, L + (dy ? 0 : ancho * .8));
        m.lookAt(B.x, m.position.y, B.z); m.rotateY(0);
        m.rotation.set(0, Math.atan2(B.x - A.x, B.z - A.z), 0);
        m.material.opacity = op;
      }
    }
    if (cabeza) {
      const k = hasta > 0 && hasta < total ? 1 : (hasta >= total ? .6 : 0);
      const h = muestra(pts, hasta); cabeza.position.copy(P(h[0], h[1], .6 + (c.dy || 0)));
      cabeza.scale.setScalar(2.2 * (1 + .15 * Math.sin(t * 8))); cabeza.material.opacity = k * op; cabeza.visible = k * op > .01;
    }
  });
}
function muestra(pts, d) {
  for (let i = 0; i < pts.length - 1; i++) if (pts[i + 1][2] >= d) {
    const s = (d - pts[i][2]) / Math.max(pts[i + 1][2] - pts[i][2], 1e-6);
    return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * s, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * s];
  }
  const z = pts[pts.length - 1]; return [z[0], z[1]];
}

function capaNiebla(c) {
  const r = rnd(c.semilla || 3), n = c.n || 40, nubes = [];
  for (let i = 0; i < n; i++) {
    let u, v, k = 0;
    do { u = r(); v = r(); k++; } while (c.poligono && !dentro(c.poligono, u, v) && k < 200);
    const m = new THREE.SpriteMaterial({ map: texturaNube(i * 13 + 1), color: c.color || '#9fb0c8', transparent: true, depthWrite: false, opacity: 0 });
    const s = new THREE.Sprite(m); scene.add(s);
    nubes.push({ s, u, v, f: r() * 6.28, tam: (c.tam || 14) * (.7 + r() * .6), dy: (c.alto || 1.5) + r() * 1.5 });
  }
  const [du, dv] = c.deriva || [.004, .001];
  actualizables.push(t => {
    const op = claves(c.op, t, .6);
    for (const q of nubes) {
      const u = q.u + du * t + .006 * Math.sin(t * .3 + q.f), v = q.v + dv * t + .004 * Math.cos(t * .25 + q.f);
      q.s.position.copy(P(u, v, q.dy)); q.s.scale.set(q.tam, q.tam * .55, 1);
      q.s.material.opacity = op * (.6 + .4 * Math.sin(t * .4 + q.f)); q.s.visible = op > .01;
    }
  });
}

const cacheGltf = {};
async function capaModelo(c) {
  if (!cacheGltf[c.gltf]) cacheGltf[c.gltf] = new GLTFLoader().loadAsync(c.gltf);
  const g = await cacheGltf[c.gltf];
  const obj = SkeletonUtils.clone(g.scene);
  // tamaño: altura del modelo normalizada a `alto` unidades (si se pide)
  const caja = new THREE.Box3().setFromObject(obj), alto0 = caja.max.y - caja.min.y || 1;
  const esc = c.alto ? c.alto / alto0 : (c.escala || 1);
  obj.traverse(o => {
    if (o.isMesh) {
      o.castShadow = true; o.frustumCulled = false;
      const ms = Array.isArray(o.material) ? o.material : [o.material];
      ms.forEach(m => { if (m.map) m.map.colorSpace = THREE.SRGBColorSpace; m.alphaTest = m.alphaTest || (m.transparent ? 0 : .5); });
      if (c.fantasma) o.material = new THREE.MeshLambertMaterial({ color: typeof c.fantasma === 'string' ? c.fantasma : '#8fd3ff',
        emissive: typeof c.fantasma === 'string' ? c.fantasma : '#2a7fd0', emissiveIntensity: typeof c.fantasma === 'string' ? .55 : .9,
        transparent: true, opacity: .62, depthWrite: false, map: ms[0].map || null, alphaTest: .3 });
      if (c.silueta) o.material = new THREE.MeshBasicMaterial({ color: c.silueta });
      if (c.brillo) ms.forEach(m => { if (m.emissive) { m.emissive = new THREE.Color(c.brillo); m.emissiveIntensity = c.brilloK || .35; } });
    }
  });
  const raiz = new THREE.Group(); raiz.add(obj); obj.scale.setScalar(esc); obj.position.y = -caja.min.y * esc;
  scene.add(raiz);
  const mixer = new THREE.AnimationMixer(obj);
  let clip = null;
  if (g.animations.length) {
    const busca = c.anim ?? 0;
    clip = typeof busca === 'number' ? g.animations[busca] :
      (g.animations.find(a => a.name.toLowerCase() === String(busca).toLowerCase()) ||
       g.animations.find(a => a.name.toLowerCase().includes(String(busca).toLowerCase())) || g.animations[0]);
    mixer.clipAction(clip).play();
  }
  // sombra de mancha bajo los pies
  const mancha = new THREE.Mesh(new THREE.CircleGeometry(.5, 24).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(0,0,0,.75)', 'rgba(0,0,0,0)'), transparent: true, depthWrite: false }));
  scene.add(mancha);
  let aro = null;
  if (c.aro) {
    aro = new THREE.Mesh(new THREE.RingGeometry(.55, .68, 48).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: c.aro, transparent: true, depthWrite: false, side: THREE.DoubleSide }));
    scene.add(aro);
  }
  if (c.ancla) anclasDef[c.ancla] = () => raiz.position.clone().add(new THREE.Vector3(0, (c.alto || alto0 * esc) * 1.08, 0));
  const t0 = c.t0 ?? -1e9, t1 = c.t1 ?? 1e9;
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1;
    raiz.visible = mancha.visible = vis; if (aro) aro.visible = vis;
    if (!vis) return;
    let [u, v] = [c.u, c.v];
    if (c.camina) {                                    // [[t, u, v], ...]
      const k = c.camina; let i = 0;
      while (i < k.length - 2 && t > k[i + 1][0]) i++;
      const s = clamp((t - k[i][0]) / Math.max(k[i + 1][0] - k[i][0], 1e-6));
      u = k[i][1] + (k[i + 1][1] - k[i][1]) * s; v = k[i][2] + (k[i + 1][2] - k[i][2]) * s;
      if (t > k[0][0] && t < k[k.length - 1][0]) raiz.rotation.y = Math.atan2((k[i + 1][1] - k[i][1]) * MAPA, (k[i + 1][2] - k[i][2]) * D);
      else raiz.rotation.y = (c.giro || 0) * Math.PI / 180;
    } else raiz.rotation.y = (c.giro || 0) * Math.PI / 180;
    const ent = c.entra === 'sube' ? suave5((t - t0) / .7) : c.entra === 'cae' ? suave5((t - t0) / .5) : 1;
    const base = c.xyz ? new THREE.Vector3(...c.xyz) : P(u, v, c.dy || 0);
    if (c.vuela) base.y += Math.sin((t - t0) * (c.vuela[1] || 2.2) + (c.fase || 0)) * c.vuela[0];
    raiz.position.copy(base);
    if (c.entra === 'sube') { raiz.position.y -= (1 - ent) * (c.alto || 2) * 1.1; }
    if (c.entra === 'cae') { raiz.position.y += (1 - ent) * 6; }
    const esE = c.entra === 'escala' ? suave5((t - t0) / .45) : 1;
    raiz.scale.setScalar(Math.max(esE, 1e-3) * claves(c.zoom, t, 1));
    mancha.position.copy(c.xyz ? new THREE.Vector3(c.xyz[0], c.suelo ?? c.xyz[1], c.xyz[2]) : P(u, v, .06));
    mancha.position.y += c.xyz ? .05 : 0; mancha.visible = vis && c.mancha !== false;
    mancha.scale.setScalar((c.alto || 2) * .9 * ent * (c.vuela ? .7 : 1));
    if (aro) { aro.position.copy(mancha.position); aro.position.y += .03; aro.scale.setScalar((c.alto || 2) * .8 * ent); }
    if (clip) mixer.setTime(((t - t0) * (c.vel || 1)) % Math.max(clip.duration, .01));
    const op = claves(c.op, t, 1);
    obj.traverse(o => { if (o.isMesh) { const ms = Array.isArray(o.material) ? o.material : [o.material];
      ms.forEach(m => { if (op < .999 || m.userData.opOrig !== undefined) { if (m.userData.opOrig === undefined) m.userData.opOrig = m.opacity;
        m.transparent = true; m.opacity = m.userData.opOrig * op; } }); } });
  });
}

function capaVela(c) {                     // vela con llama y luz cálida que titila (escena de escritorio)
  const g = new THREE.Group();
  const cera = new THREE.Mesh(new THREE.CylinderGeometry(.55, .6, 3.2, 20), new THREE.MeshLambertMaterial({ color: '#e9dcc0' }));
  cera.position.y = 1.6; cera.castShadow = true; g.add(cera);
  const plato = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.3, .2, 24), new THREE.MeshLambertMaterial({ color: '#6b5530' }));
  plato.position.y = .1; g.add(plato);
  const llama = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,240,190,1)', 'rgba(255,120,20,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  llama.position.y = 3.65; g.add(llama);
  const luz = new THREE.PointLight('#ffb35c', 60, 60, 1.6); luz.position.y = 4.2; luz.castShadow = true; g.add(luz);
  g.position.copy(c.xyz ? new THREE.Vector3(...c.xyz) : P(c.u, c.v, 0)); g.scale.setScalar(c.escala || 1); scene.add(g);
  actualizables.push(t => {
    const p = 1 + .08 * Math.sin(t * 11) + .05 * Math.sin(t * 27.3);
    llama.scale.set(.9 * p, 1.6 * p, 1); luz.intensity = claves(c.intensidad, t, 60) * p * claves(c.op, t, 1);
  });
}

// ------------------------------------------------------------------ escritorio (intro: el mapa como pergamino sobre la mesa)
function texturaMadera(semilla = 5) {
  const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 1024;
  const g = cv.getContext('2d'), r = rnd(semilla);
  g.fillStyle = '#4a2f1a'; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 520; i++) {                      // vetas largas
    const y = r() * 1024, a = .04 + r() * .1, w = 1 + r() * 4;
    g.strokeStyle = r() < .5 ? `rgba(20,10,4,${a})` : `rgba(140,90,50,${a * .8})`; g.lineWidth = w;
    g.beginPath(); g.moveTo(0, y);
    for (let x = 0; x <= 1024; x += 64) g.lineTo(x, y + Math.sin(x * .006 + i) * 6 + (r() - .5) * 3);
    g.stroke();
  }
  for (let k = 0; k < 4; k++) { g.fillStyle = 'rgba(0,0,0,.45)'; g.fillRect(0, k * 256 - 2, 1024, 4); }   // tablones
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(3, 3); t.anisotropy = 8; return t;
}
function capaEscritorio(c) {
  const mesa = new THREE.Mesh(new THREE.PlaneGeometry(MAPA * 3.2, D * 3.2), new THREE.MeshLambertMaterial({ map: texturaMadera(c.semilla || 5) }));
  mesa.rotation.x = -Math.PI / 2; mesa.position.y = -.25; mesa.receiveShadow = true; scene.add(mesa);
  // libro cerrado, tintero y pluma: volumen sencillo que da escala y sombra
  const pg = new THREE.MeshLambertMaterial({ color: '#e7d9b5' }), tapa = new THREE.MeshLambertMaterial({ color: '#5a1d14' });
  const libro = new THREE.Mesh(new THREE.BoxGeometry(26, 4, 34), [pg, pg, tapa, tapa, pg, tapa]);
  libro.position.set(MAPA * .5 + 22, 1.8, -D * .25); libro.rotation.y = .35; libro.castShadow = libro.receiveShadow = true; scene.add(libro);
  const tintero = new THREE.Mesh(new THREE.CylinderGeometry(3, 3.6, 5, 24), new THREE.MeshLambertMaterial({ color: '#141821' }));
  tintero.position.set(-MAPA * .5 - 14, 2.3, D * .3); tintero.castShadow = true; scene.add(tintero);
  const pluma = new THREE.Mesh(new THREE.ConeGeometry(.9, 26, 8), new THREE.MeshLambertMaterial({ color: '#efe6d2' }));
  pluma.position.set(-MAPA * .5 - 10, 10, D * .3 - 4); pluma.rotation.set(.5, 0, -.35); pluma.castShadow = true; scene.add(pluma);
}

// ------------------------------------------------------------------ CORTE ESQUEMÁTICO (la montaña vista de lado, como el 7:40 de la referencia)
// Montaña de roca extruida con cámaras huecas: la cara del corte es clara con estratos; dentro, pared del fondo oscura,
// vigas y faroles; los modelos 3D del juego se paran en el piso de cada cámara (modelo con `xyz`). Unidades del mundo:
// x a la derecha, y hacia arriba; z=0 es el plano del corte y las cámaras van hacia -z.
function texturaRoca(semilla, base, rayas) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 1024;
  const g = cv.getContext('2d'), r = rnd(semilla);
  g.fillStyle = base; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 1400; i++) {
    const x = r() * 1024, y = r() * 1024, rad = 6 + r() * 60, o = .05 + r() * .12;
    const gr = g.createRadialGradient(x, y, 0, x, y, rad);
    gr.addColorStop(0, r() < .5 ? `rgba(0,0,0,${o})` : `rgba(255,230,190,${o * .6})`); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(x - rad, y - rad, rad * 2, rad * 2);
  }
  if (rayas) {
    for (let y = 0; y < 1024; y += 18 + r() * 30) {
      g.strokeStyle = `rgba(40,25,12,${.12 + r() * .15})`; g.lineWidth = 1 + r() * 2; g.beginPath(); g.moveTo(0, y);
      for (let x = 0; x <= 1024; x += 32) g.lineTo(x, y + Math.sin(x * .01 + y) * 5);
      g.stroke();
    }
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
  return t;
}
function capaCorte(c) {
  const contorno = new THREE.Shape(c.montana.map(([x, y]) => new THREE.Vector2(x, y)));
  for (const cam of c.camaras) contorno.holes.push(new THREE.Path(cam.map(([x, y]) => new THREE.Vector2(x, y))));
  const prof = c.profundo || 14;
  const geo = new THREE.ExtrudeGeometry(contorno, { depth: prof, bevelEnabled: false, curveSegments: 8 });
  geo.translate(0, 0, -prof);
  const p = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / 60 + p.getZ(i) / 60, p.getY(i) / 60);
  uv.needsUpdate = true;
  const cara = new THREE.MeshLambertMaterial({ map: texturaRoca(11, c.cara || '#8a6a44', true) });
  const dentroM = new THREE.MeshLambertMaterial({ map: texturaRoca(23, c.interior || '#4a3524', false) });
  const m = new THREE.Mesh(geo, [cara, dentroM]); m.castShadow = m.receiveShadow = true; scene.add(m);
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(400, 200), new THREE.MeshLambertMaterial({ map: texturaRoca(37, c.fondoRoca || '#2e2118', true) }));
  fondo.material.map.repeat.set(6, 3); fondo.position.set(0, 50, -prof + .05); fondo.receiveShadow = true; scene.add(fondo);
  const linea = (pts) => { const q = pts.map(([x, y]) => new THREE.Vector3(x, y, .06)); q.push(q[0].clone());
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(q), new THREE.LineBasicMaterial({ color: '#1c120a' }))); };
  linea(c.montana); c.camaras.forEach(linea);
  const mv = new THREE.MeshLambertMaterial({ color: '#6b4524' });
  for (const [x, y, h] of c.vigas || []) {
    for (const z of [-2, -prof + 2]) {
      const v = new THREE.Mesh(new THREE.BoxGeometry(.8, h, .8), mv); v.position.set(x, y + h / 2, z); v.castShadow = true; scene.add(v);
    }
    const tr = new THREE.Mesh(new THREE.BoxGeometry(.9, .8, prof - 3), mv); tr.position.set(x, y + h, -prof / 2); scene.add(tr);
  }
  const texF = texturaRadial('rgba(255,225,150,1)', 'rgba(255,140,40,0)');
  const faroles = (c.faroles || []).map(([x, y], i) => {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texF, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    s.position.set(x, y, -prof + 1.2); s.scale.setScalar(2.2); scene.add(s);
    const l = new THREE.PointLight('#ffb466', 30, 26, 1.5); l.position.set(x, y, -prof + 3); scene.add(l);
    return { s, l, f: i * 2.1 };
  });
  actualizables.push(t => {
    const k = claves(c.faroles_k, t, 1);
    for (const f of faroles) { const pp = 1 + .1 * Math.sin(t * 9 + f.f); f.s.scale.setScalar(2.2 * pp * k); f.l.intensity = 30 * pp * k; }
  });
}
function capaLuz(c) {                    // luz puntual de color con intensidad animada (la luz morada del corte)
  const l = new THREE.PointLight(c.color || '#a060ff', 1, c.dist || 60, c.decae ?? 1.2);
  l.position.set(...(c.xyz || [0, 10, 5])); scene.add(l);
  let halo = null;
  if (c.halo) {
    halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(c.halo, 'rgba(120,60,255,0)'), blending: THREE.AdditiveBlending,
      depthWrite: false, transparent: true }));
    halo.position.copy(l.position); scene.add(halo);
  }
  actualizables.push(t => {
    const k = claves(c.intensidad, t, 40);
    l.intensity = k * (1 + .06 * Math.sin(t * 5));
    if (halo) { halo.scale.setScalar((c.haloTam || 18) * (1 + .05 * Math.sin(t * 3))); halo.material.opacity = clamp(k / (c.haloMax || 80)); }
  });
}

// ------------------------------------------------------------------ REGIÓN: zona teñida que se pega al relieve (con borde que brilla)
// Para mapas con relieve, donde una losa plana se enterraría: una malla que copia la altura del terreno dentro del polígono,
// color translúcido con borde suave, y la línea del contorno encima. `elev` la levanta (se despega del suelo).
function capaRegion(c) {
  const pol = c.poligono;
  const [u0, v0, u1, v1] = pol.reduce((b, [u, v]) => [Math.min(b[0], u), Math.min(b[1], v), Math.max(b[2], u), Math.max(b[3], v)], [1, 1, 0, 0]);
  const N = c.segs || 90, NV = Math.max(8, Math.round(N * (v1 - v0) * D / ((u1 - u0) * MAPA)));
  const geo = new THREE.PlaneGeometry(1, 1, N, NV);
  const pos = geo.attributes.position, uvA = geo.attributes.uv, uvs = [];
  for (let i = 0; i < pos.count; i++) { const s = uvA.getX(i), q = 1 - uvA.getY(i); uvs.push([u0 + s * (u1 - u0), v0 + q * (v1 - v0)]); }
  // máscara del polígono con borde suave
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = Math.max(64, Math.round(512 * NV / N));
  const g = cv.getContext('2d'); g.filter = 'blur(6px)'; g.fillStyle = '#fff'; g.beginPath();
  pol.forEach(([u, v], i) => { const x = (u - u0) / (u1 - u0) * cv.width, y = (v - v0) / (v1 - v0) * cv.height; i ? g.lineTo(x, y) : g.moveTo(x, y); });
  g.closePath(); g.fill();
  const mask = new THREE.CanvasTexture(cv);
  const mat = new THREE.MeshBasicMaterial({ color: c.color || '#c0302a', alphaMap: mask, transparent: true, depthWrite: false,
    polygonOffset: true, polygonOffsetFactor: -4, blending: c.suma ? THREE.AdditiveBlending : THREE.NormalBlending });
  const malla = new THREE.Mesh(geo, mat); malla.renderOrder = 4; scene.add(malla);
  const borde = polilinea(pol.concat([pol[0]]), .3).pts;
  const lgeo = new THREE.BufferGeometry().setFromPoints(borde.map(() => new THREE.Vector3()));
  const lmat = new THREE.LineBasicMaterial({ color: c.borde || '#ffd27a', transparent: true, depthWrite: false });
  const linea = new THREE.Line(lgeo, lmat); linea.renderOrder = 7; scene.add(linea);
  if (c.ancla) anclasDef[c.ancla] = () => { const [u, v] = c.centro || centroide(pol); return P(u, v, claves(c.elev, ultimoT, 0) + 1); };
  actualizables.push(t => {
    const op = claves(c.op, t, 1), e = claves(c.elev, t, 0) + .15;
    malla.visible = linea.visible = op > .01;
    if (!malla.visible) return;
    for (let i = 0; i < pos.count; i++) pos.setXYZ(i, (uvs[i][0] - .5) * MAPA, suelo(uvs[i][0], uvs[i][1]) + e, (uvs[i][1] - .5) * D);
    pos.needsUpdate = true;
    const lp = lgeo.attributes.position;
    borde.forEach(([u, v], i) => { const q = P(u, v, e + .05); lp.setXYZ(i, q.x, q.y, q.z); }); lp.needsUpdate = true;
    mat.opacity = op * (c.opMax || .45); lmat.opacity = op * (.75 + .25 * Math.sin(t * 3));
  });
}

// ------------------------------------------------------------------ BANDERA: asta que sube del suelo y paño que ondea
function texturaBandera(c) {
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 384;
  const g = cv.getContext('2d');
  g.fillStyle = c.color || '#8e1b14'; g.fillRect(0, 0, 256, 384);
  g.strokeStyle = c.orla || '#d8a63a'; g.lineWidth = 14; g.strokeRect(10, 10, 236, 364);
  // corte en cola de golondrina abajo
  g.globalCompositeOperation = 'destination-out'; g.beginPath(); g.moveTo(0, 384); g.lineTo(128, 300); g.lineTo(256, 384); g.fill();
  g.globalCompositeOperation = 'source-over';
  g.fillStyle = c.emblemaColor || '#16110c';
  if (c.emblema === 'montana') {           // emblema Roca Negra: montaña negra
    g.beginPath(); g.moveTo(48, 230); g.lineTo(110, 110); g.lineTo(140, 160); g.lineTo(160, 130); g.lineTo(208, 230); g.fill();
  } else if (c.emblema === 'leon') {       // Ventormenta: círculo dorado
    g.fillStyle = '#d8a63a'; g.beginPath(); g.arc(128, 170, 62, 0, 6.29); g.fill();
  } else if (c.emblema === 'ojo') {        // Pielsombra / brujo: ojo morado
    g.fillStyle = '#b07cff'; g.beginPath(); g.ellipse(128, 170, 70, 34, 0, 0, 6.29); g.fill();
    g.fillStyle = '#1a0d2a'; g.beginPath(); g.arc(128, 170, 22, 0, 6.29); g.fill();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function capaBandera(c) {
  const alto = c.alto || 4, ancho = alto * .42, largo = alto * .62;
  const g = new THREE.Group();
  const asta = new THREE.Mesh(new THREE.CylinderGeometry(.06, .08, alto, 8), new THREE.MeshLambertMaterial({ color: '#3a2a18' }));
  asta.position.y = alto / 2; asta.castShadow = true; g.add(asta);
  const punta = new THREE.Mesh(new THREE.ConeGeometry(.14, .35, 8), new THREE.MeshLambertMaterial({ color: '#d8a63a' }));
  punta.position.y = alto + .15; g.add(punta);
  const geo = new THREE.PlaneGeometry(ancho, largo, 12, 16);
  const paño = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map: texturaBandera(c), side: THREE.DoubleSide, transparent: true, alphaTest: .4 }));
  paño.castShadow = true; g.add(paño);
  const p = geo.attributes.position, x0 = [];
  for (let i = 0; i < p.count; i++) x0.push([p.getX(i), p.getY(i)]);
  scene.add(g);
  if (c.ancla) anclasDef[c.ancla] = () => g.position.clone().add(new THREE.Vector3(0, alto * 1.05, 0));
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9;
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1; g.visible = vis; if (!vis) return;
    const k = suave5((t - t0) / .8);
    g.position.copy(P(c.u, c.v, 0)); g.position.y -= (1 - k) * alto * 1.05;
    g.rotation.y = (c.giro || 0) * Math.PI / 180;
    for (let i = 0; i < p.count; i++) {
      const [x, y] = x0[i], s = (x + ancho / 2) / ancho;
      p.setXYZ(i, x + ancho / 2 + .06, y + alto - largo / 2 - .1, Math.sin(s * 5 - t * 6) * .22 * s + Math.sin(y * 2 - t * 4) * .05 * s);
    }
    p.needsUpdate = true; geo.computeVertexNormals();
  });
}

// ------------------------------------------------------------------ cámara
function camaraEn(t) {
  const k = E.camara;
  let i = 0;
  while (i < k.length - 2 && t > k[i + 1].t) i++;
  const a = k[i], b = k[Math.min(i + 1, k.length - 1)];
  const s = b.t > a.t ? (b.lineal ? clamp((t - a.t) / (b.t - a.t)) : suave((t - a.t) / (b.t - a.t))) : 0;
  const L = (x, y) => x + (y - x) * s;
  const u = L(a.u, b.u), v = L(a.v, b.v), dist = L(a.dist, b.dist), incl = L(a.incl, b.incl), giro = L(a.giro || 0, b.giro || 0);
  const fov = L(a.fov || 35, b.fov || 35);
  // sin `y` explícita la cámara mira al TERRENO (con relieve alto, mirar a y=0 la deja apuntando bajo el suelo)
  const ty = (a.y === undefined && b.y === undefined) ? suelo(u, v) : L(a.y || 0, b.y || 0);
  const objetivo = new THREE.Vector3((u - .5) * MAPA, ty, (v - .5) * D);
  const ri = incl * Math.PI / 180, rg = giro * Math.PI / 180;
  camera.position.set(objetivo.x + dist * Math.cos(ri) * Math.sin(rg), objetivo.y + dist * Math.sin(ri), objetivo.z + dist * Math.cos(ri) * Math.cos(rg));
  camera.fov = fov; camera.updateProjectionMatrix(); camera.lookAt(objetivo);
}

// ------------------------------------------------------------------ luz: día → noche
const DIA = { sol: new THREE.Color('#fff2dc'), cielo: new THREE.Color('#dfe8ff'), tierra: new THREE.Color('#6b5a3c') };
const NOCHE = { sol: new THREE.Color('#6f86c9'), cielo: new THREE.Color('#2a3a66'), tierra: new THREE.Color('#151320') };
function luces(t) {
  const n = claves(E.noche, t, 0), L = E.luz || 1;
  sol.color.copy(DIA.sol).lerp(NOCHE.sol, n); sol.intensity = (2.3 - 1.75 * n) * L;
  cielo.color.copy(DIA.cielo).lerp(NOCHE.cielo, n); cielo.groundColor.copy(DIA.tierra).lerp(NOCHE.tierra, n);
  cielo.intensity = (1.55 - 1.05 * n) * L;
  const fondo = new THREE.Color(E.fondo || '#1b160f').lerp(new THREE.Color('#05060c'), n);
  if (!Q.get('png')) scene.background = fondo;
}

// ------------------------------------------------------------------ arranque
window.cuadro = t => {
  ultimoT = t;
  for (const f of actualizables) f(t);
  luces(t); camaraEn(t);
  renderer.render(scene, camera);
  const a = {};
  for (const [id, fn] of Object.entries(anclasDef)) {
    const p = fn(); if (!p) continue;
    const v = p.clone().project(camera);
    a[id] = [Math.round((v.x * .5 + .5) * W), Math.round((.5 - v.y * .5) * H), v.z < 1 && Math.abs(v.x) < 1.2 && Math.abs(v.y) < 1.2 ? 1 : 0];
  }
  ultimasAnclas = a;
  return Q.get('png') ? renderer.domElement.toDataURL('image/png') : renderer.domElement.toDataURL('image/jpeg', .94);
};
window.anclas = () => ultimasAnclas;

(async () => {
  try {
    E = await (await fetch(Q.get('escena'))).json();
    W = E.ancho || 1920; H = E.alto || 1080;
    renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: !!Q.get('png') });
    renderer.setPixelRatio(1); renderer.setSize(W, H);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    if (Q.get('png')) renderer.setClearColor(0x000000, 0);
    document.body.appendChild(renderer.domElement);
    scene = new THREE.Scene();
    camera = new THREE.PerspectiveCamera(35, W / H, .1, 2000);
    cielo = new THREE.HemisphereLight('#dfe8ff', '#6b5a3c', 1.5); scene.add(cielo);
    sol = new THREE.DirectionalLight('#fff2dc', 2.3);
    const [sx, sy, sz] = E.sol || [-40, 70, -30];
    sol.position.set(sx, sy, sz); sol.castShadow = true;
    sol.shadow.mapSize.set(4096, 4096);
    Object.assign(sol.shadow.camera, { left: -70, right: 70, top: 70, bottom: -70, near: 1, far: 300 });
    sol.shadow.bias = -.0004; sol.shadow.normalBias = .03;
    scene.add(sol, sol.target);
    for (const c of E.capas) {
      if (c.tipo === 'mapa') { E._texturaMapa = c.textura; await capaMapa(c); }
      else if (c.tipo === 'losa') await capaLosa(c);
      else if (c.tipo === 'arboles') capaArboles(c);
      else if (c.tipo === 'luces') capaLuces(c);
      else if (c.tipo === 'ruta') capaRuta(c);
      else if (c.tipo === 'niebla') capaNiebla(c);
      else if (c.tipo === 'modelo') await capaModelo(c);
      else if (c.tipo === 'vela') capaVela(c);
      else if (c.tipo === 'escritorio') capaEscritorio(c);
      else if (c.tipo === 'corte') capaCorte(c);
      else if (c.tipo === 'luz') capaLuz(c);
      else if (c.tipo === 'region') capaRegion(c);
      else if (c.tipo === 'bandera') capaBandera(c);
    }
    for (const [id, [u, v, dy]] of Object.entries(E.anclas || {})) anclasDef[id] = () => P(u, v, dy || 0);
    for (const [id, xyz] of Object.entries(E.anclasXYZ || {})) anclasDef[id] = () => new THREE.Vector3(...xyz);
    window.LISTO = true;
    if (Q.get('vivo')) { const t0 = performance.now(); const bucle = () => { window.cuadro((E.de || 0) + (performance.now() - t0) / 1000); requestAnimationFrame(bucle); }; bucle(); }
    else if (Q.get('t')) window.cuadro(+Q.get('t'));
  } catch (e) { window.ERROR = String(e && e.stack || e); console.error(e); }
})();
