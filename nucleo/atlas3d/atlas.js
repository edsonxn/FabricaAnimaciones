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
const rebote = x => { x = clamp(x); return x >= 1 ? 1 : 1 - Math.cos(x * Math.PI * 1.5) * Math.exp(-x * 4.5) * (1 - x); };   // 0 → pasa de 1 → asienta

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
// APLANAR: explanadas bajo edificios para que no queden enterrados en la ladera. [[u, v, radio (unidades), altura 0-1 opcional]]
// Dentro del radio la altura es la media del disco (o la dada); de radio a 1.6·radio se funde suave con el terreno.
function aplanarAlt(lista) {
  const kx = (AW - 1) / MAPA, ky = (AH - 1) / D;
  for (const [u, v, r, h0] of lista) {
    const cx = u * (AW - 1), cy = v * (AH - 1), R = r * 1.6;
    const x0 = Math.max(0, Math.floor(cx - R * kx)), x1 = Math.min(AW - 1, Math.ceil(cx + R * kx));
    const y0 = Math.max(0, Math.floor(cy - R * ky)), y1 = Math.min(AH - 1, Math.ceil(cy + R * ky));
    const dist = (x, y) => Math.hypot((x - cx) / kx, (y - cy) / ky);
    let h = h0;
    if (h === undefined || h === null) { let s = 0, n = 0;
      for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) if (dist(x, y) <= r) { s += alt[y * AW + x]; n++; }
      h = n ? s / n : alturaUV(u, v); }
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const d = dist(x, y); if (d >= R) continue;
      const w = d <= r ? 1 : 1 - suave((d - r) / (R - r));
      alt[y * AW + x] = alt[y * AW + x] * (1 - w) + h * w;
    }
  }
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
    if (c.aplanar) aplanarAlt(c.aplanar);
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
  const falda = scene.children[scene.children.length - 1] !== malla ? scene.children[scene.children.length - 1] : null;
  actualizables.push(t => {
    // con capa «mundo» el suelo (alt y escRelieve) es del mundo real: el papel solo se ve plano y se desvanece
    if (!E._mundo) {
      escRelieve = claves(c.relieve, t, 0);
      if (Math.abs(escRelieve - ultima) > 1e-4) {
        for (let i = 0; i < pos.count; i++) pos.setY(i, alturaUV(uvs[i][0], uvs[i][1]) * escRelieve);
        pos.needsUpdate = true; geo.computeVertexNormals(); ultima = escRelieve;
      }
    }
    if (c.op !== undefined) {
      const op = claves(c.op, t, 1); malla.visible = op > .001; if (falda) falda.visible = op > .001;
      mat.transparent = op < .999; mat.opacity = op; mat.depthWrite = op > .5;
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
  // edificios (WMO): `ancho` = lado mayor de la planta en unidades del mapa, y se centran en su planta
  const ancho0 = Math.max(caja.max.x - caja.min.x, caja.max.z - caja.min.z) || 1;
  const esc = c.ancho ? c.ancho / ancho0 : c.alto ? c.alto / alto0 : (c.escala || 1);
  obj.traverse(o => {
    if (o.isMesh) {
      o.castShadow = true; o.frustumCulled = false;
      // cada copia con SU material (SkeletonUtils.clone los comparte: un brillo u opacidad se contagiaba a todos)
      o.material = Array.isArray(o.material) ? o.material.map(m => m.clone()) : o.material.clone();
      const ms = Array.isArray(o.material) ? o.material : [o.material];
      // el alfa de las texturas de piel de WoW NO es transparencia (es máscara de brillo): se respeta el modo del glTF
      ms.forEach(m => { if (m.map) m.map.colorSpace = THREE.SRGBColorSpace; m.side = THREE.FrontSide;
        if (c.opaco) { m.alphaTest = 0; m.transparent = false; }
        // WMO que sale sin texturas (big_keep): `tono` le da color de piedra en vez del gris plano
        if (c.tono && !m.map) m.color = new THREE.Color(c.tono); });
      if (c.fantasma) o.material = new THREE.MeshLambertMaterial({ color: typeof c.fantasma === 'string' ? c.fantasma : '#8fd3ff',
        emissive: typeof c.fantasma === 'string' ? c.fantasma : '#2a7fd0', emissiveIntensity: typeof c.fantasma === 'string' ? .55 : .9,
        transparent: true, opacity: .62, depthWrite: false, map: ms[0].map || null, alphaTest: .3 });
      if (c.silueta) o.material = new THREE.MeshBasicMaterial({ color: c.silueta });
      if (c.brillo) ms.forEach(m => { if (m.emissive) { m.emissive = new THREE.Color(c.brillo); m.emissiveIntensity = c.brilloK || .35; } });
    }
  });
  const raiz = new THREE.Group(); raiz.add(obj); obj.scale.setScalar(esc); obj.position.y = -caja.min.y * esc + (c.hunde ? -c.hunde : 0);
  if (c.ancho || c.centrar) { obj.position.x = -(caja.min.x + caja.max.x) / 2 * esc; obj.position.z = -(caja.min.z + caja.max.z) / 2 * esc; }
  const altoFinal = c.ancho ? alto0 * esc : (c.alto || alto0 * esc);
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
  if (c.ancla) anclasDef[c.ancla] = () => raiz.position.clone().add(new THREE.Vector3(0, altoFinal * 1.08 * claves(c.zoom, ultimoT, 1), 0));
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
      // los modelos de wow.export miran a +X: el rumbo del tramo (que apunta +Z) va menos 90° (`frente` lo cambia).
      // Antes y después de caminar se queda con el rumbo del primer/último tramo (no gira de golpe al detenerse).
      raiz.rotation.y = Math.atan2((k[i + 1][1] - k[i][1]) * MAPA, (k[i + 1][2] - k[i][2]) * D) + (c.frente ?? -90) * Math.PI / 180;
    } else raiz.rotation.y = (c.giro || 0) * Math.PI / 180;
    const ent = c.entra === 'sube' ? suave5((t - t0) / .7) : c.entra === 'cae' ? suave5((t - t0) / .5) : 1;
    const base = c.xyz ? new THREE.Vector3(...c.xyz) : P(u, v, claves(c.dy, t, 0));
    if (c.vuela) base.y += Math.sin((t - t0) * (c.vuela[1] || 2.2) + (c.fase || 0)) * c.vuela[0];
    raiz.position.copy(base);
    if (c.entra === 'sube') { raiz.position.y -= (1 - ent) * altoFinal * 1.1; }
    if (c.entra === 'cae') { raiz.position.y += (1 - ent) * 6; }
    const esE = c.entra === 'escala' ? suave5((t - t0) / .45) : c.entra === 'crece' ? rebote((t - t0) / (c.durEntra || .6)) : 1;
    raiz.scale.setScalar(Math.max(esE, 1e-3) * claves(c.zoom, t, 1));
    mancha.position.copy(c.xyz ? new THREE.Vector3(c.xyz[0], c.suelo ?? c.xyz[1], c.xyz[2]) : P(u, v, claves(c.dy, t, 0) + .06));
    mancha.position.y += c.xyz ? .05 : 0; mancha.visible = vis && c.mancha !== false;
    mancha.scale.setScalar((c.mancha > 0 ? c.mancha : c.ancho ? c.ancho * 1.3 : altoFinal * .9) * ent * (c.vuela ? .7 : 1));
    if (aro) { aro.position.copy(mancha.position); aro.position.y += .03; aro.scale.setScalar((c.alto || 2) * .8 * ent); }
    if (clip) mixer.setTime(((t - t0) * (c.vel || 1)) % Math.max(clip.duration, .01));
    const op = claves(c.op, t, 1);
    obj.traverse(o => { if (o.isMesh) { const ms = Array.isArray(o.material) ? o.material : [o.material];
      ms.forEach(m => { if (op < .999 || m.userData.opOrig !== undefined) { if (m.userData.opOrig === undefined) m.userData.opOrig = m.opacity;
        m.transparent = true; m.opacity = m.userData.opOrig * op; } }); } });
  });
}

// ------------------------------------------------------------------ MUNDO: el mapa REAL del juego (casillas de wow.export)
// GLB armado por mundo_glb.py (terreno horneado + WMO + M2 en su sitio). Se escala a MAPA de ancho y se centra; u,v
// recorren su planta como en un mapa normal. La altura (para P(), modelos y cámara) sale de lanzar rayos al terreno.
// c: gltf, giro (grados, para poner el norte arriba), exag (exagera la altura), op (claves de opacidad), luzK
async function capaMundo(c) {
  E._mundo = true;
  const g = await new GLTFLoader().loadAsync(c.gltf);
  const obj = g.scene, raiz = new THREE.Group(); raiz.add(obj); scene.add(raiz);
  obj.rotation.y = (c.giro || 0) * Math.PI / 180;
  obj.updateMatrixWorld(true);
  const terreno = [], mats = [], resto = [];
  obj.traverse(o => {
    if (!o.isMesh) return;
    o.castShadow = true; o.receiveShadow = true; o.frustumCulled = false;
    const ms = Array.isArray(o.material) ? o.material : [o.material];
    ms.forEach(m => { if (m.map) { m.map.colorSpace = THREE.SRGBColorSpace; m.map.anisotropy = 8; } m.side = THREE.DoubleSide; mats.push(m); });
    const es = /^tex_\d+/i.test(ms[0].name || '') || /^adt_\d+_\d+/i.test(o.name);   // el importador cuelga TODO del nodo adt: no subir por los padres
    (es ? terreno : resto).push(o);
  });
  // la caja sale SOLO del terreno: cuevas y WMO que se salen de la casilla (o van bajo tierra) no deben encoger el mapa
  const cajaDe = lista => { const b = new THREE.Box3(); lista.forEach(o => {     // solo la malla, sin sus hijos (los modelos cuelgan del adt)
    if (!o.geometry) { b.expandByObject(o); return; }
    o.updateWorldMatrix(true, false); if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
    b.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld)); }); return b; };
  let caja = cajaDe(terreno.length ? terreno : [obj]);
  // marco: [x0, x1, z0, z1] en coordenadas del GLB = el rectángulo que cubre el mapa de papel de la zona (WorldMapArea),
  // así u,v del mundo real y del mapa de papel coinciden (los modelos y la cámara sirven para los dos)
  const mx = c.marco || [caja.min.x, caja.max.x, caja.min.z, caja.max.z];
  const esc = MAPA / Math.abs(mx[1] - mx[0]);
  if (!E._texturaMapa) D = Math.abs(mx[3] - mx[2]) * esc;
  const escZ = c.marco ? D / Math.abs(mx[3] - mx[2]) : esc;
  const sx = mx[1] < mx[0] ? -1 : 1, sz = mx[3] < mx[2] ? -1 : 1;           // marco invertido = espejo de ese eje
  obj.scale.set(esc * sx, esc * (c.exag || 1), escZ * sz);
  obj.updateMatrixWorld(true);
  caja = cajaDe(terreno.length ? terreno : [obj]);
  obj.position.set(-((mx[0] + mx[1]) / 2) * esc * sx, -caja.min.y, -((mx[2] + mx[3]) / 2) * escZ * sz);
  obj.updateMatrixWorld(true);
  caja = cajaDe(terreno.length ? terreno : [obj]);
  if (sx * sz < 0) mats.forEach(m => { m.side = THREE.DoubleSide; });
  // lo que cae fuera de la planta del terreno (o muy bajo tierra) se esconde
  let fuera = 0;
  resto.forEach(o => { const b = cajaDe([o]), cc = b.getCenter(new THREE.Vector3());
    if (cc.x < caja.min.x || cc.x > caja.max.x || cc.z < caja.min.z || cc.z > caja.max.z || b.max.y < caja.min.y + .02 * (caja.max.y - caja.min.y)) { o.visible = false; fuera++; } });
  // rejilla de alturas con los vértices del terreno (rayos contra 70 mil triángulos sin BVH tardaban > 5 min):
  // cada vértice cae en su celda (se queda la altura máxima) y los huecos se rellenan con los vecinos
  AW = 512; AH = Math.max(2, Math.round(AW * D / MAPA)); alt = new Float32Array(AW * AH).fill(NaN);
  const v = new THREE.Vector3(); let hmax = 0;
  (terreno.length ? terreno : [obj]).forEach(raizT => raizT.traverse(o => {
    if (!o.isMesh || (terreno.length && !terreno.includes(o))) return;
    const pos = o.geometry.attributes.position;
    for (let i = 0; i < pos.count; i++) {
      v.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld);
      const x = Math.round((v.x / MAPA + .5) * (AW - 1)), y = Math.round((v.z / D + .5) * (AH - 1));
      if (x < 0 || y < 0 || x >= AW || y >= AH) continue;
      const k = y * AW + x; if (!(alt[k] >= v.y)) alt[k] = v.y; hmax = Math.max(hmax, v.y);
    }
  }));
  for (let pasada = 0, faltan = 1; faltan && pasada < 64; pasada++) {
    faltan = 0; const sig = alt.slice();
    for (let y = 0; y < AH; y++) for (let x = 0; x < AW; x++) {
      const k = y * AW + x; if (!isNaN(alt[k])) continue;
      let s = 0, n = 0;
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const xx = x + dx, yy = y + dy; if (xx < 0 || yy < 0 || xx >= AW || yy >= AH) continue;
        const h = alt[yy * AW + xx]; if (!isNaN(h)) { s += h; n++; }
      }
      if (n) sig[k] = s / n; else faltan++;
    }
    alt.set(sig);
  }
  for (let i = 0; i < alt.length; i++) if (isNaN(alt[i])) alt[i] = 0;
  for (let i = 0; i < alt.length; i++) alt[i] /= (hmax || 1);
  escRelieve = hmax;
  const escY = obj.scale.y, baseY = obj.position.y;
  if (c.relieve !== undefined) actualizables.push(t => {        // el mundo crece desde plano (paso del mapa de papel al mundo)
    const k = Math.max(claves(c.relieve, t, 1), .002);
    obj.scale.y = escY * k; obj.position.y = baseY * k; escRelieve = hmax * k;
  });
  console.log(`[mundo] ${terreno.length} mallas de terreno, ${fuera} fuera, ${mats.length} materiales, D=${D.toFixed(1)}, altura máx ${hmax.toFixed(2)}`);
  actualizables.push(t => {
    const op = claves(c.op, t, 1); raiz.visible = op > .001;
    mats.forEach(m => { if (m.userData.opOrig === undefined) { m.userData.opOrig = m.opacity; m.userData.trOrig = m.transparent; }
      m.transparent = op < .999 || m.userData.trOrig; m.opacity = m.userData.opOrig * op; });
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
    g.position.copy(P(c.u, c.v, claves(c.dy, t, 0))); g.position.y -= (1 - k) * alto * 1.05;
    g.rotation.y = (c.giro || 0) * Math.PI / 180;
    for (let i = 0; i < p.count; i++) {
      const [x, y] = x0[i], s = (x + ancho / 2) / ancho;
      p.setXYZ(i, x + ancho / 2 + .06, y + alto - largo / 2 - .1, Math.sin(s * 5 - t * 6) * .22 * s + Math.sin(y * 2 - t * 4) * .05 * s);
    }
    p.needsUpdate = true; geo.computeVertexNormals();
  });
}

// ------------------------------------------------------------------ POLVO y TIERRA: cuando una losa o el relieve SALE del mapa
// Bocanadas de polvo (sprites suaves que se abren y se desvanecen) y terrones que saltan y caen con gravedad.
// Se emiten a lo largo del borde de un polígono (losa que sube), dentro de un área (relieve que crece) o en anillo
// alrededor de un punto (algo que aterriza). Todo determinista: depende solo de t.
function capaPolvo(c) {
  const r = rnd(c.semilla || 11), n = c.n || 46, t0 = c.t0 || 0, dur = c.dur ?? .8;
  const pol = c.poligono, cen = pol ? centroide(pol) : [c.u, c.v];
  const puntoBorde = () => {                       // punto al azar sobre el perímetro del polígono
    const i = Math.floor(r() * pol.length), a = pol[i], b = pol[(i + 1) % pol.length], s = r();
    return [a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s];
  };
  const puntoArea = () => { let u, v, k = 0; do { u = c.area[0] + r() * (c.area[2] - c.area[0]); v = c.area[1] + r() * (c.area[3] - c.area[1]); k++; }
    while (c.areaPol && !dentro(c.areaPol, u, v) && k < 80); return [u, v]; };
  const puntoAnillo = () => { const a = r() * 6.283, rr = (c.radio || .02) * (.7 + r() * .5); return [cen[0] + Math.cos(a) * rr, cen[1] + Math.sin(a) * rr * MAPA / D]; };
  const lugar = pol ? puntoBorde : c.area ? puntoArea : puntoAnillo;
  const tex = texturaNube(c.semilla || 5), col = new THREE.Color(c.color || '#d9c7a3');
  const bocanadas = [];
  for (let i = 0; i < n; i++) {
    const [u, v] = lugar(), ts = t0 + r() * dur;
    const dir = new THREE.Vector3((u - cen[0]) * MAPA, 0, (v - cen[1]) * D); if (dir.lengthSq() < 1e-6) dir.set(r() - .5, 0, r() - .5);
    dir.normalize();
    const m = new THREE.SpriteMaterial({ map: tex, color: col, transparent: true, depthWrite: false, opacity: 0 });
    const sp = new THREE.Sprite(m); sp.renderOrder = 9; scene.add(sp);
    bocanadas.push({ sp, u, v, ts, dir, vel: (c.vel || 1.6) * (.5 + r()), sube: (c.sube || 1.1) * (.6 + r() * .8),
                     tam: (c.tam || 2.2) * (.6 + r() * .8), vida: (c.vida || 1.8) * (.7 + r() * .6), giro: r() * 6.28 });
  }
  const trozos = [];
  const mt = new THREE.MeshLambertMaterial({ color: c.colorTierra || '#4a3520' });
  for (let i = 0; i < (c.trozos || 0); i++) {
    const [u, v] = lugar(), ts = t0 + r() * dur * .8;
    const g = new THREE.DodecahedronGeometry((c.tamTrozo || .16) * (.5 + r()), 0);
    const me = new THREE.Mesh(g, mt); me.castShadow = true; scene.add(me);
    const dir = new THREE.Vector3((u - cen[0]) * MAPA, 0, (v - cen[1]) * D).normalize();
    trozos.push({ me, u, v, ts, dir, vh: 1.5 + r() * 2.2, vy: 3 + r() * 3.5, rx: r() * 9, rz: r() * 9 });
  }
  actualizables.push(t => {
    const dy = claves(c.dy, t, 0);
    for (const b of bocanadas) {
      const e = t - b.ts, k = e / b.vida;
      b.sp.visible = e >= 0 && k < 1; if (!b.sp.visible) continue;
      const ab = 1 - Math.exp(-e * 2.2);
      const p = P(b.u, b.v, dy + .25).addScaledVector(b.dir, b.vel * ab); p.y += b.sube * ab;
      b.sp.position.copy(p);
      const s = b.tam * (.45 + 1.1 * ab); b.sp.scale.set(s, s * .8, 1);
      b.sp.material.rotation = b.giro + e * .4;
      b.sp.material.opacity = (c.op || .85) * Math.min(1, e / .12) * (1 - k) ** 1.6;
    }
    for (const q of trozos) {
      const e = t - q.ts, vis = e >= 0 && e < 1.4; q.me.visible = vis; if (!vis) continue;
      const p = P(q.u, q.v, dy + .1).addScaledVector(q.dir, q.vh * e);
      const suelo0 = P(q.u, q.v, 0).y;
      p.y += q.vy * e - 9.8 * e * e;
      q.me.position.copy(p); if (p.y < suelo0) q.me.position.y = suelo0;
      q.me.rotation.set(q.rx * e, 0, q.rz * e);
    }
  });
}

// ------------------------------------------------------------------ FLECHA 3D: cinta gruesa con punta que se dibuja sobre el mapa
// Como la flecha azul de «Azeroth Mapped Out»: plana, ancha, con borde oscuro, en arco suave de A a B, crece de t0 a t0+dur.
function capaFlecha(c) {
  const [a, b] = [c.de, c.a], N = 64;
  const nx = -(b[1] - a[1]) * D, nz = (b[0] - a[0]) * MAPA, nl = Math.hypot(nx, nz) || 1;
  const bend = c.curva ?? .18, L0 = Math.hypot((b[0] - a[0]) * MAPA, (b[1] - a[1]) * D);
  const ctrl = [(a[0] + b[0]) / 2 + nx / nl * bend * L0 / MAPA, (a[1] + b[1]) / 2 + nz / nl * bend * L0 / D];
  const bez = s => [(1 - s) ** 2 * a[0] + 2 * (1 - s) * s * ctrl[0] + s * s * b[0], (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * ctrl[1] + s * s * b[1]];
  const ancho = c.ancho || 1.4, cab = c.cabeza || .16, alto = c.dy ?? 1.0, arco = c.arco ?? 1.2;
  const pt = (s, t) => { const [u, v] = bez(s); return P(u, v, claves(alto, t, 1) + arco * Math.sin(Math.PI * s)); };
  function hacer(color, extra, orden, y0) {
    const geo = new THREE.BufferGeometry();
    const pos = new Float32Array((N + 4) * 2 * 3 * 3 * 2);
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color, side: THREE.DoubleSide, transparent: true, depthWrite: orden > 7 }));
    m.renderOrder = orden; m.frustumCulled = false; scene.add(m);
    return { geo, pos, m, extra, y0 };
  }
  const borde = hacer(c.borde || '#0b1020', .32, 7, -.06), cara = hacer(c.color || '#3f74d8', 0, 8, 0);
  const brillo = hacer(c.brillo || '#7fb0ff', -ancho * .55, 8.5, .02);
  actualizables.push(t => {
    const f = suave(((t - (c.t0 || 0)) / (c.dur || 1.2))), op = claves(c.op, t, 1);
    for (const q of [borde, cara, brillo]) q.m.visible = f > .01 && op > .01;
    if (f <= .01 || op <= .01) return;
    for (const q of [borde, cara, brillo]) {
      const w = ancho + q.extra, sh = Math.max(0, f - cab), tris = [];
      const lado = (s) => { const p = pt(s, t), p2 = pt(Math.min(1, s + .01), t), p1 = pt(Math.max(0, s - .01), t);
        const tg = p2.clone().sub(p1); tg.y = 0; tg.normalize(); return { p, n: new THREE.Vector3(-tg.z, 0, tg.x), tg }; };
      let prev = null;
      for (let i = 0; i <= N; i++) {
        const s = sh * i / N, { p, n } = lado(s);
        const L = p.clone().addScaledVector(n, w / 2), R = p.clone().addScaledVector(n, -w / 2);
        if (prev) tris.push(prev.L, prev.R, R, prev.L, R, L);
        prev = { L, R };
      }
      const { p: ph, n: nh, tg } = lado(sh), tip = pt(f, t);
      const ext = q.extra > 0 ? q.extra * 1.6 : 0;
      tris.push(ph.clone().addScaledVector(nh, w * 1.15 + ext), ph.clone().addScaledVector(nh, -(w * 1.15 + ext)), tip.clone().addScaledVector(tg, ext));
      q.pos.fill(0);
      tris.forEach((v, i) => { q.pos[i * 3] = v.x; q.pos[i * 3 + 1] = v.y + q.y0; q.pos[i * 3 + 2] = v.z; });
      q.geo.setDrawRange(0, tris.length); q.geo.attributes.position.needsUpdate = true;
      q.m.material.opacity = op * (q === brillo ? .35 : 1);
    }
  });
}

// ------------------------------------------------------------------ cámara
// altura del objetivo: el terreno promediado en un disco grande alrededor de la clave (no el punto exacto) e interpolado
// entre claves: la cámara ya no sube y baja con cada montaña que cruza (temblaba al ir a Villa del Lago)
function sueloSuave(k) {
  if (!alt || !escRelieve) return 0;
  const r = Math.max(.02, (k.dist || 40) * .006);
  let s = 0, n = 0;
  for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) { s += suelo(clamp(k.u + i * r / 3), clamp(k.v + j * r / 3 * MAPA / D)); n++; }
  return s / n;
}
// curva monótona (Fritsch-Carlson) por parámetro: la cámara pasa por cada clave SIN frenar en ella (antes se detenía en
// cada clave: movimiento a tirones), sin pasarse de largo y frenando solo al principio y al final de la toma
function curvaMono(ts, ys, t) {
  const n = ts.length;
  if (n === 1 || t <= ts[0]) return ys[0];
  if (t >= ts[n - 1]) return ys[n - 1];
  const d = [], m = new Array(n).fill(0);
  for (let i = 0; i < n - 1; i++) d.push((ys[i + 1] - ys[i]) / Math.max(ts[i + 1] - ts[i], 1e-6));
  for (let i = 1; i < n - 1; i++) {
    if (d[i - 1] * d[i] <= 0) continue;
    const h0 = ts[i] - ts[i - 1], h1 = ts[i + 1] - ts[i], w1 = 2 * h1 + h0, w2 = h1 + 2 * h0;
    m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]);
  }
  let i = 0; while (i < n - 2 && t > ts[i + 1]) i++;
  const h = ts[i + 1] - ts[i], s = (t - ts[i]) / h, s2 = s * s, s3 = s2 * s;
  return (2 * s3 - 3 * s2 + 1) * ys[i] + (s3 - 2 * s2 + s) * h * m[i] + (-2 * s3 + 3 * s2) * ys[i + 1] + (s3 - s2) * h * m[i + 1];
}
function camaraEn(t) {
  const k = E.camara;
  if (E.curva !== false && k.length > 2) {
    const ts = k.map(q => q.t), C = (f, def) => curvaMono(ts, k.map(q => q[f] ?? def), t);
    // `sobre`: mirar a esa altura sobre el suelo EXACTO del punto (un personaje en una cima: el promedio lo deja bajo)
    const ys = k.map(q => q.y ?? (q.sobre !== undefined ? suelo(q.u, q.v) + q.sobre : sueloSuave(q)));
    const u = C('u'), v = C('v'), dist = C('dist'), incl = C('incl'), giro = C('giro', 0), fov = C('fov', 35), ty = curvaMono(ts, ys, t);
    const objetivo = new THREE.Vector3((u - .5) * MAPA, ty, (v - .5) * D);
    const ri = incl * Math.PI / 180, rg = giro * Math.PI / 180;
    camera.position.set(objetivo.x + dist * Math.cos(ri) * Math.sin(rg), objetivo.y + dist * Math.sin(ri), objetivo.z + dist * Math.cos(ri) * Math.cos(rg));
    camera.fov = fov; camera.updateProjectionMatrix(); camera.lookAt(objetivo);
    return;
  }
  let i = 0;
  while (i < k.length - 2 && t > k[i + 1].t) i++;
  const a = k[i], b = k[Math.min(i + 1, k.length - 1)];
  const s = b.t > a.t ? (b.lineal ? clamp((t - a.t) / (b.t - a.t)) : suave((t - a.t) / (b.t - a.t))) : 0;
  const L = (x, y) => x + (y - x) * s;
  const u = L(a.u, b.u), v = L(a.v, b.v), dist = L(a.dist, b.dist), incl = L(a.incl, b.incl), giro = L(a.giro || 0, b.giro || 0);
  const fov = L(a.fov || 35, b.fov || 35);
  // sin `y` explícita la cámara mira al TERRENO (con relieve alto, mirar a y=0 la deja apuntando bajo el suelo)
  const ty = (a.y === undefined && b.y === undefined) ? L(sueloSuave(a), sueloSuave(b)) : L(a.y ?? sueloSuave(a), b.y ?? sueloSuave(b));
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
      else if (c.tipo === 'mundo') await capaMundo(c);
      else if (c.tipo === 'vela') capaVela(c);
      else if (c.tipo === 'escritorio') capaEscritorio(c);
      else if (c.tipo === 'corte') capaCorte(c);
      else if (c.tipo === 'luz') capaLuz(c);
      else if (c.tipo === 'region') capaRegion(c);
      else if (c.tipo === 'bandera') capaBandera(c);
      else if (c.tipo === 'polvo') capaPolvo(c);
      else if (c.tipo === 'flecha') capaFlecha(c);
    }
    for (const [id, [u, v, dy]] of Object.entries(E.anclas || {})) anclasDef[id] = () => P(u, v, dy || 0);
    for (const [id, xyz] of Object.entries(E.anclasXYZ || {})) anclasDef[id] = () => new THREE.Vector3(...xyz);
    window.LISTO = true;
    if (Q.get('vivo')) { const t0 = performance.now(); const bucle = () => { window.cuadro((E.de || 0) + (performance.now() - t0) / 1000); requestAnimationFrame(bucle); }; bucle(); }
    else if (Q.get('t')) window.cuadro(+Q.get('t'));
  } catch (e) { window.ERROR = String(e && e.stack || e); console.error(e); }
})();
