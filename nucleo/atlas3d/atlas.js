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
// LOSAS QUE SE PISAN (2-dic): lo que está encima de una losa levantada (bandera, modelo, ruta, punta de flecha) sube con
// ella. Cada losa registra su polígono y la altura de su cara; `verSuelo` cambia cuando alguna se mueve (las flechas
// recalculan su arco solo entonces). `pisa: false` en la losa = no cuenta.
const losasPisables = [];
let verSuelo = 0;
const sueloTerreno = (u, v) => alturaUV(u, v) * escRelieve;
const suelo = (u, v) => {
  let h = sueloTerreno(u, v);
  for (const L of losasPisables) if (L.op > .01 && L.cara > h && u >= L.caja[0] && u <= L.caja[2] && v >= L.caja[1] && v <= L.caja[3]
                                    && dentro(L.pol, u, v)) h = L.cara;
  return h;
};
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
                   uTinteK: { value: 0 }, uFoco: { value: op.foco || null }, uFocoK: { value: 0 }, uSat: { value: 1 },
                   uQuema: { value: 0 }, uDim: { value: new THREE.Vector2(MAPA, D) }, uOrla: { value: 0 } };
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, m.userData.u);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
      uniform float uGris, uOscuro, uTinteK, uFocoK, uSat, uQuema, uOrla; uniform vec3 uTinte; uniform sampler2D uFoco; uniform vec2 uDim;
      float hq(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float rq(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(hq(i), hq(i + vec2(1, 0)), f.x), mix(hq(i + vec2(0, 1)), hq(i + vec2(1, 1)), f.x), f.y); }`)
      .replace('#include <map_fragment>', `#include <map_fragment>
      {
        float l = dot(diffuseColor.rgb, vec3(.299, .587, .114));
        float fuera = 1.0;
        ${op.foco ? 'fuera = 1.0 - texture2D(uFoco, vMapUv).r * uFocoK;' : ''}
        diffuseColor.rgb = mix(vec3(l), diffuseColor.rgb, uSat);
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l) * vec3(.93, .9, .85), uGris * fuera);
        diffuseColor.rgb = mix(diffuseColor.rgb, uTinte * (.35 + l * 1.25), uTinteK);
        diffuseColor.rgb *= 1.0 - uOscuro * fuera;
        if (uOrla > 0.0) {                  // la orla (fuera del mapa): gris, más oscura cuanto más lejos
          vec2 q = max(-vMapUv, vMapUv - 1.); float dO = max(max(q.x, q.y), 0.);
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(dot(diffuseColor.rgb, vec3(.3, .59, .11))) * vec3(.9, .86, .8), smoothstep(0., .05, dO) * .55);
          diffuseColor.rgb *= 1. - .7 * smoothstep(0., uOrla, dO);
        }
        if (uQuema > 0.0) {                 // papel viejo: borde raído y quemado (en unidades del mundo, con ruido)
          vec2 w = vMapUv * uDim;
          float d = min(min(w.x, uDim.x - w.x), min(w.y, uDim.y - w.y));
          float n = rq(w * .55) * .65 + rq(w * 2.1) * .35;
          float e = d - n * 1.9 * uQuema;
          if (e < 0.0) discard;
          diffuseColor.rgb *= mix(vec3(1.), vec3(.66, .5, .32), (1. - smoothstep(0., 7., e)) * .55 * uQuema);
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.05, .025, .01), (1. - smoothstep(0., .8, e)) * .92 * uQuema);
          diffuseColor.rgb += vec3(.9, .32, .05) * (1. - smoothstep(0., .18, e)) * .5 * uQuema;
        }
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
    // `suavizar` (px de la rejilla de alturas, ~1024 de ancho): alturas sacadas del color del arte dan grumos/burbujas y
    // deforman ciudades y rutas; un desenfoque las vuelve colinas. Se pinta encima de la copia nítida (bordes sin caer a 0)
    if (c.suavizar) { const n = document.createElement('canvas'); n.width = AW; n.height = AH; n.getContext('2d').drawImage(cv, 0, 0);
      g.filter = `blur(${c.suavizar}px)`; g.drawImage(n, 0, 0); g.filter = 'none'; }
    const px = g.getImageData(0, 0, AW, AH).data;
    alt = new Float32Array(AW * AH);
    for (let i = 0; i < AW * AH; i++) alt[i] = px[i * 4] / 255;
    if (c.aplanar) aplanarAlt(c.aplanar);
  }
  let foco = null;
  if (c.foco) { foco = await new THREE.TextureLoader().loadAsync(c.foco); }
  // `orla` (fracción, p. ej. .3): el mapa sigue más allá de su borde con su propia textura en espejo, oscurecida y con el
  // relieve del borde que baja poco a poco: si la cámara se asoma al borde ve «más tierra en penumbra», no el vacío café
  const O = c.orla || 0, SX = Math.round((c.segs || 400) * (1 + 2 * O)), SZ = Math.round((c.segs || 400) * D / MAPA * (1 + 2 * O));
  const geo = new THREE.PlaneGeometry(MAPA * (1 + 2 * O), D * (1 + 2 * O), SX, SZ); geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position, uvs = [], caida = new Float32Array(pos.count);
  for (let i = 0; i < pos.count; i++) {
    const u = pos.getX(i) / MAPA + .5, v = pos.getZ(i) / D + .5; uvs.push([u, v]);
    const fuera = Math.max(-u, u - 1, -v, v - 1, 0); caida[i] = O ? 1 - .55 * suave(fuera / O) : 1;
  }
  if (O) {
    const uv = geo.attributes.uv; for (let i = 0; i < pos.count; i++) uv.setXY(i, uvs[i][0], 1 - uvs[i][1]);
    tex.wrapS = tex.wrapT = THREE.MirroredRepeatWrapping; tex.needsUpdate = true;
  }
  const mat = materialMapa(tex, { foco, tinte: c.tinte });
  mat.userData.u.uOrla.value = O;
  // papel sobre la mesa (lo activa la capa «escritorio» con E._papel): ondas suaves, un doblez en cruz y bordes/esquinas
  // levantados; siempre ≥ 0 para no hundirse en la mesa. `quema` (0-1) = borde raído y quemado (por defecto 1 con escritorio)
  const ond = new Float32Array(pos.count);
  for (let i = 0; i < pos.count; i++) {
    const u = clamp(uvs[i][0]), v = clamp(uvs[i][1]), bx = Math.min(u, 1 - u) * MAPA, bz = Math.min(v, 1 - v) * D;
    ond[i] = .16 + .2 * (1 + Math.sin(u * 7.3 + v * 3.1)) * (.5 + .5 * Math.sin(v * 5.7 - u * 2.3 + 1))
      + .7 * Math.exp(-bx / 3.2) + .5 * Math.exp(-bz / 3.2) + 1.1 * Math.exp(-bx / 5) * Math.exp(-bz / 5)
      - .14 * Math.exp(-Math.abs(u - .5) * MAPA / 1.4) - .1 * Math.exp(-Math.abs(v - .5) * D / 1.4);
  }
  let ultK = -1;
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
      const k = E._papel ? E._papel(t) : 0;
      if (Math.abs(escRelieve - ultima) > 1e-4 || Math.abs(k - ultK) > 1e-4) {
        for (let i = 0; i < pos.count; i++) pos.setY(i, alturaUV(uvs[i][0], uvs[i][1]) * escRelieve * caida[i] + k * ond[i]);
        pos.needsUpdate = true; geo.computeVertexNormals(); ultima = escRelieve; ultK = k;
      }
    }
    mat.userData.u.uQuema.value = E._papel ? claves(c.quema, t, 1) : claves(c.quema, t, 0);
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
  if (c.ancla) anclasDef[c.ancla] = () => { const [u, v] = c.centro || centroide(c.poligono);
    const p = P(u, v, 0); p.y = Math.max(p.y, g.position.y + grosor * 1.12) + .3; return p; };
  const reg = { pol: c.poligono, op: 0, cara: -1e9,
                caja: c.poligono.reduce((b, [u, v]) => [Math.min(b[0], u), Math.min(b[1], v), Math.max(b[2], u), Math.max(b[3], v)], [1, 1, 0, 0]) };
  if (c.pisa !== false) losasPisables.push(reg);
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    g.visible = op > .01;
    const e = claves(c.elev, t, 0);
    g.position.y = e - grosor * (1 - claves(c.sale, t, 1));
    const cara = g.position.y + grosor * 1.12;
    if (Math.abs(cara - reg.cara) > 1e-4 || (op > .01) !== (reg.op > .01)) verSuelo++;
    reg.cara = cara; reg.op = op;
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
    // `puntaColor`/`puntaColor2` (2-dic, _atlas_yermo): color de la cabeza luminosa; sin ellos, la roja de siempre
    cabeza = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(c.puntaColor || 'rgba(255,90,70,1)', c.puntaColor2 || 'rgba(255,40,20,0)'),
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

// ADJUNTOS de los personajes de wow.export (pestaña Characters): hombreras, arma, escudo y casco salen como mallas SIN
// skin colgadas de la raíz, en el origen (wow.export 0.2.21 no escribe el punto de anclaje en el glTF): se quedaban
// tiradas a los pies del personaje. Aquí se cuelgan del hueso que les toca, en el punto de anclaje del M2 estimado con
// los pivotes del esqueleto (en reposo, frente = +X, izquierda = −Z). Hombreras del hueso Shoulder (clavícula: con Arm
// subían a la cara al levantar los brazos), arma/escudo de la mano. El GLTFLoader cambia los espacios del nombre por «_».
// `adjuntos` en la capa: false = esconderlos; 'tal cual' = no tocarlos; {hombroL: [x, y, z], manoR: …} = punto propio
// (unidades del modelo, en reposo) para un modelo raro.
const ADJUNTOS = [
  { re: /^Shoulder[ _]\(L\)/i, clave: 'hombroL', hueso: 'ShoulderL' }, { re: /^Shoulder[ _]\(R\)/i, clave: 'hombroR', hueso: 'ShoulderR' },
  { re: /^Main-hand/i, clave: 'manoR', hueso: 'HandR' }, { re: /^(Off-hand|Shield)/i, clave: 'manoL', hueso: 'HandL' },
  { re: /^(Head|Helm)/i, clave: 'cabeza', hueso: 'Head' }];
function puntoAdjunto(clave, piv) {
  const v = (n, d = [0, 0, 0]) => piv(n) || new THREE.Vector3(...d);
  if (clave === 'hombroL' || clave === 'hombroR') {
    // encima de la articulación del hombro, en la piel (medido en la malla del humano y del orco HD: pivote del brazo
    // + 4,2 % de la altura de la cabeza); la hombrera cuelga hacia fuera y hacia abajo desde ahí
    const brazo = v('Arm' + (clave === 'hombroL' ? 'L' : 'R')), alto = v('Head', [0, 1.85, 0]).y;
    return new THREE.Vector3(brazo.x, brazo.y + alto * .042, brazo.z);
  }
  if (clave === 'manoR' || clave === 'manoL') {          // la palma: la mano y la base de los dedos
    const L = clave === 'manoL' ? 'L' : 'R', ps = ['Hand', 'MiddleFinger', 'IndexFinger', 'RingFinger', 'PinkyFinger'].map(n => piv(n + L)).filter(Boolean);
    const p = new THREE.Vector3(); ps.forEach(q => p.add(q)); return ps.length ? p.divideScalar(ps.length) : v('Hand' + L);
  }
  return v('Head');
}
function colgarAdjuntos(obj, c) {
  if (c.adjuntos === 'tal cual') return;
  obj.updateMatrixWorld(true);
  const sueltos = [];
  obj.traverse(o => { if (o.isMesh && !o.isSkinnedMesh) { const a = ADJUNTOS.find(x => x.re.test(o.name)); if (a) sueltos.push([o, a]); } });
  if (!sueltos.length) return;
  const huesos = {}; obj.traverse(o => { if (o.isBone || /^bone_/.test(o.name)) huesos[o.name.replace(/^bone_/, '')] = o; });
  const inv = new THREE.Matrix4().copy(obj.matrixWorld).invert();
  const piv = n => huesos[n] ? huesos[n].getWorldPosition(new THREE.Vector3()).applyMatrix4(inv) : null;
  for (const [m, a] of sueltos) {
    if (c.adjuntos === false || !huesos[a.hueso]) { m.visible = false; continue; }
    const p = c.adjuntos?.[a.clave] ? new THREE.Vector3(...c.adjuntos[a.clave]) : puntoAdjunto(a.clave, piv);
    m.position.copy(p); m.updateMatrixWorld(true);
    huesos[a.hueso].attach(m);                         // conserva el lugar en reposo y desde ahí sigue al hueso
  }
}

const cacheGltf = {};
async function capaModelo(c) {
  if (!cacheGltf[c.gltf]) cacheGltf[c.gltf] = new GLTFLoader().loadAsync(c.gltf);
  const g = await cacheGltf[c.gltf];
  const obj = SkeletonUtils.clone(g.scene);
  colgarAdjuntos(obj, c);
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
    // caras: SOLO las de fuera (con DoubleSide se veía el interior de los edificios por cualquier hueco); las dos caras
    // solo para lo recortado con alfa (hojas, rejas, banderas: son planos sueltos). El modo de mezcla del juego viene en el
    // nombre (`_B<n>`, mundo_glb.py): 3-4 = aditivo (llamas, vidrio encendido), 5-6 = multiplicar (calcas: se esconden).
    // El agua (Liquid_Type_*, cascadas) es una lámina suelta con las caras hacia abajo: esa sí lleva las dos caras
    ms.forEach(m => { if (m.map) { m.map.colorSpace = THREE.SRGBColorSpace; m.map.anisotropy = 8; }
      modoJuego(m);
      if (/liquid|water/i.test(m.name || '')) m.side = THREE.DoubleSide;
      mats.push(m); });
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
  // marco que espeja UN eje (sx·sz < 0): three.js ya invierte el sentido de las caras cuando el determinante es negativo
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

// vela DEL JUEGO (bigcandle de wow.export: vela gruesa en su candelero, llama aditiva) + halo + luz cálida que titila y
// proyecta sombras (PointLight con mapa de sombra); `gltf` cambia el modelo, `alto` (por defecto 5.2·escala), respaldo
// procedural con chorreones de cera si el GLB no carga. Campos de antes (u, v | xyz, escala, intensidad, op) iguales.
async function capaVela(c) {
  const alto = c.alto || 5.2 * (c.escala || 1);
  const g = await cargarProp({ gltf: c.gltf ?? (WXU + 'bigcandle.glb'), respaldo: 'vela', u: c.u ?? 0, v: c.v ?? 0, giro: c.giro || 0,
    alto, sombra: c.sombra }, rnd(3));
  if (c.xyz) g.position.set(...c.xyz);
  g.traverse(o => { if (o.isMesh) o.castShadow = false; });   // con la luz en la llama, su sombra tapaba media mesa
  g.updateMatrixWorld(true);
  // la llama: centro de las mallas aditivas del modelo; sin ellas (respaldo), encima de la mecha
  const cajaLl = new THREE.Box3(), cajaT = new THREE.Box3().setFromObject(g), llamas = [];
  g.traverse(o => { if (o.isMesh && o.material.blending === THREE.AdditiveBlending) llamas.push(o); });
  llamas.forEach(o => cajaLl.expandByObject(o));
  const centro = llamas.length ? cajaLl.getCenter(new THREE.Vector3()) : new THREE.Vector3(g.position.x, cajaT.max.y + alto * .05, g.position.z);
  for (const o of llamas) {                  // la llama del juego es UNA tarjeta: una copia cruzada para que se vea de lado
    const o2 = o.clone(); o2.rotation.z += Math.PI / 2; o.parent.add(o2); o.renderOrder = o2.renderOrder = 3;
  }
  const llama = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,236,180,1)', 'rgba(255,120,20,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,170,80,.35)', 'rgba(255,120,30,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .8 }));
  const base = llamas.length ? centro.y - alto * .06 : centro.y;
  llama.position.set(centro.x, base, centro.z); halo.position.copy(llama.position); scene.add(llama, halo);
  const luz = new THREE.PointLight('#ffb35c', 60, 60, 1.6); luz.position.set(centro.x, base + alto * .05, centro.z);
  luz.castShadow = true; luz.shadow.mapSize.set(1024, 1024); luz.shadow.bias = -.004; luz.shadow.radius = 4;
  luz.shadow.camera.near = .5; luz.shadow.camera.far = 120; scene.add(luz);
  actualizables.push(t => {
    const p = 1 + .08 * Math.sin(t * 11) + .05 * Math.sin(t * 27.3), op = claves(c.op, t, 1);
    llama.scale.set(alto * .07 * p, alto * .13 * p, 1); halo.scale.setScalar(alto * .9 * (1 + .04 * Math.sin(t * 7.1)));
    llama.material.opacity = halo.material.opacity = op; g.visible = op > .01;
    luz.intensity = claves(c.intensidad, t, 60) * p * op;
  });
}

// ------------------------------------------------------------------ escritorio (intro: el mapa como pergamino sobre la mesa)
// v2 (2-dic, el usuario: «se ve muy simple, ni sombras ni nada»): utilería DEL JUEGO (doodads M2 de wow.export pasados a
// GLB con `mundo_glb.py --doodads`: tomos, copa, botella, vela de iglesia), tintero y pluma procedurales con detalle (no
// hay modelo del juego exportado), mesa con normal/roughness de madera, sombras de contacto bajo el mapa y bajo cada
// objeto, el mapa como papel (ondulado, bordes quemados) mientras está sobre la mesa, viñeta y polvo en el aire.
// `utileria` en la capa: lista de {gltf | tipo: libro|vela|tintero|pluma|copa|botella, u, v, giro, alto | escala,
// respaldo (tipo procedural si el GLB no carga), luz (vela encendida)}; sin `utileria` va UTILERIA_DEF. `papel` (claves
// 0-1: ondulación del mapa; por defecto se aplana antes de que suba la primera losa), `vineta` (.5), `polvo` (true).
const MESA_Y = -.25, WXU = '/videos/_kit_atlas3d/wx/utileria/';
const UTILERIA_DEF = [
  { gltf: WXU + 'generalbookstacktall01.glb', respaldo: 'libro', u: 1.25, v: .2, giro: 200, alto: 17 },
  { gltf: WXU + 'generalbookstackshort01.glb', respaldo: 'libro', u: 1.21, v: .56, giro: 150, alto: 8 },
  { gltf: WXU + 'goblet02.glb', respaldo: 'copa', u: 1.17, v: 1.06, giro: 30, alto: 7.5 },
  { gltf: WXU + 'bottle01.glb', respaldo: 'botella', u: .16, v: -.15, alto: 14 },
  { tipo: 'tintero', u: -.09, v: .8, alto: 6 },
  { tipo: 'pluma', u: -.09, v: .8, alto: 24, giro: -70 }];

// el modo de mezcla del juego viaja en el nombre del material (`_B<n>`, mundo_glb.py): 3-4 aditivo, 5-6 calcas (fuera)
function modoJuego(m) {
  const modo = +((m.name || '').match(/_B(\d+)(\.\d+)?$/i) || [])[1];
  m.side = m.alphaTest > 0 ? THREE.DoubleSide : THREE.FrontSide;
  if (modo === 3 || modo === 4) { m.blending = THREE.AdditiveBlending; m.transparent = true; m.depthWrite = false; m.side = THREE.DoubleSide; }
  if (modo === 5 || modo === 6) m.visible = false;
  return modo;
}
function texturaMadera(semilla = 5) {
  // color + relieve (vetas y juntas de tablón) → normal map por diferencias + rugosidad (las vetas oscuras brillan menos)
  const S = 1024, cv = document.createElement('canvas'); cv.width = cv.height = S;
  const ca = document.createElement('canvas'); ca.width = ca.height = S;
  const g = cv.getContext('2d'), h = ca.getContext('2d'), r = rnd(semilla);
  g.fillStyle = '#4a2f1a'; g.fillRect(0, 0, S, S); h.fillStyle = '#808080'; h.fillRect(0, 0, S, S);
  for (let i = 0; i < 620; i++) {                      // vetas largas
    const y = r() * S, a = .04 + r() * .1, w = 1 + r() * 4, osc = r() < .5;
    g.strokeStyle = osc ? `rgba(20,10,4,${a})` : `rgba(140,90,50,${a * .8})`; g.lineWidth = w;
    h.strokeStyle = osc ? `rgba(0,0,0,${a * 1.6})` : `rgba(255,255,255,${a})`; h.lineWidth = w;
    for (const k of [g, h]) { k.beginPath(); k.moveTo(0, y);
      for (let x = 0; x <= S; x += 64) k.lineTo(x, y + Math.sin(x * .006 + i) * 6 + (r() - .5) * 3); k.stroke(); }
  }
  for (let i = 0; i < 26; i++) {                        // nudos
    const x = r() * S, y = r() * S, rx = 8 + r() * 22;
    for (const [k, col] of [[g, 'rgba(25,12,5,.28)'], [h, 'rgba(0,0,0,.35)']]) {
      k.strokeStyle = col; k.lineWidth = 1.5;
      for (let j = 1; j < 4; j++) { k.beginPath(); k.ellipse(x, y, rx * j * .6, rx * j * .12, 0, 0, Math.PI * 2); k.stroke(); }
    }
  }
  for (let k = 0; k < 4; k++) {                         // juntas de los tablones: surco oscuro y hundido
    g.fillStyle = 'rgba(0,0,0,.55)'; g.fillRect(0, k * 256 - 3, S, 6);
    const gr = h.createLinearGradient(0, k * 256 - 7, 0, k * 256 + 7);
    gr.addColorStop(0, 'rgba(128,128,128,0)'); gr.addColorStop(.5, 'rgba(0,0,0,1)'); gr.addColorStop(1, 'rgba(128,128,128,0)');
    h.fillStyle = gr; h.fillRect(0, k * 256 - 7, S, 14);
  }
  const alto = h.getImageData(0, 0, S, S).data, nor = h.createImageData(S, S), rug = h.createImageData(S, S);
  const H = (x, y) => alto[(((y + S) % S) * S + ((x + S) % S)) * 4] / 255;
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const dx = (H(x + 1, y) - H(x - 1, y)) * 3, dy = (H(x, y + 1) - H(x, y - 1)) * 3, l = Math.hypot(dx, dy, 1), k = (y * S + x) * 4;
    nor.data[k] = (-dx / l * .5 + .5) * 255; nor.data[k + 1] = (dy / l * .5 + .5) * 255; nor.data[k + 2] = (1 / l * .5 + .5) * 255; nor.data[k + 3] = 255;
    const ru = 150 + (1 - H(x, y)) * 90; rug.data[k] = rug.data[k + 1] = rug.data[k + 2] = ru; rug.data[k + 3] = 255;
  }
  const aTex = (img, srgb) => { const c2 = document.createElement('canvas'); c2.width = c2.height = S; c2.getContext('2d').putImageData(img, 0, 0);
    const t = new THREE.CanvasTexture(c2); if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; };
  const color = new THREE.CanvasTexture(cv); color.colorSpace = THREE.SRGBColorSpace;
  const out = { map: color, normalMap: aTex(nor), roughnessMap: aTex(rug) };
  for (const t of Object.values(out)) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 3); t.anisotropy = 8; }
  return out;
}
function texturaSombraRect(borde = .08) {               // rectángulo negro de bordes muy suaves (sombra de contacto)
  const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g = cv.getContext('2d');
  g.filter = 'blur(14px)'; g.fillStyle = '#000'; g.fillRect(256 * borde, 256 * borde, 256 * (1 - 2 * borde), 256 * (1 - 2 * borde));
  return new THREE.CanvasTexture(cv);
}
function manchaContacto(x, z, rx, rz, op = .55, giro = 0) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(0,0,0,1)', 'rgba(0,0,0,0)'), transparent: true, opacity: op, depthWrite: false }));
  m.scale.set(rx * 2, 1, rz * 2); m.rotation.y = giro; m.position.set(x, MESA_Y + .03, z); m.renderOrder = 1; scene.add(m); return m;
}
// --- utilería procedural (respaldo, y tintero/pluma que no hay en el juego exportado): unidad = 1 de alto
function propLibro(r) {
  const g = new THREE.Group(), cuero = new THREE.MeshStandardMaterial({ color: r() < .5 ? '#5a1d14' : '#1f3550', roughness: .7 });
  const hojas = new THREE.MeshStandardMaterial({ color: '#e9dcb6', roughness: .95 }), oro = new THREE.MeshStandardMaterial({ color: '#c9a24a', metalness: .8, roughness: .35 });
  const A = 1.5, L = 2.0, Hh = 1;                     // ancho, largo, alto (unidades del libro)
  const tapa = new THREE.BoxGeometry(A, .12, L);
  for (const y of [.06, Hh - .06]) { const t = new THREE.Mesh(tapa, cuero); t.position.y = y; g.add(t); }
  const bloque = new THREE.Mesh(new THREE.BoxGeometry(A - .1, Hh - .22, L - .14), hojas); bloque.position.set(.04, Hh / 2, 0); g.add(bloque);
  const lomo = new THREE.Mesh(new THREE.CylinderGeometry(Hh / 2, Hh / 2, L, 20, 1, false, Math.PI, Math.PI), cuero);
  lomo.rotation.x = Math.PI / 2; lomo.position.set(-A / 2, Hh / 2, 0); g.add(lomo);
  for (const [x, z] of [[A / 2 - .12, L / 2 - .12], [A / 2 - .12, -L / 2 + .12]]) for (const y of [0, Hh]) {
    const e = new THREE.Mesh(new THREE.BoxGeometry(.26, .14, .26), oro); e.position.set(x, y, z); g.add(e); }
  return g;
}
function propVela() {
  const g = new THREE.Group(), cera = new THREE.MeshStandardMaterial({ color: '#efe3c4', roughness: .55, emissive: '#3a2008', emissiveIntensity: .25 });
  const c = new THREE.Mesh(new THREE.CylinderGeometry(.17, .19, 1, 24), cera); c.position.y = .5; g.add(c);
  const r = rnd(9);
  for (let i = 0; i < 7; i++) {                         // chorreones de cera
    const a = r() * Math.PI * 2, l = .15 + r() * .45;
    const d = new THREE.Mesh(new THREE.CapsuleGeometry(.035, l, 4, 8), cera); d.position.set(Math.cos(a) * .18, 1 - l / 2 - .02, Math.sin(a) * .18); g.add(d);
  }
  const charco = new THREE.Mesh(new THREE.CylinderGeometry(.32, .36, .04, 24), cera); charco.position.y = .02; g.add(charco);
  const mecha = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, .1, 6), new THREE.MeshBasicMaterial({ color: '#1a120a' })); mecha.position.y = 1.05; g.add(mecha);
  g.userData.mecha = 1.08; return g;
}
function propTintero() {
  const g = new THREE.Group();
  const perfil = [[0, 0], [.42, 0], [.5, .06], [.5, .5], [.42, .62], [.2, .7], [.18, .86], [.24, .9], [.24, .96], [0, .96]].map(([x, y]) => new THREE.Vector2(x, y));
  const vidrio = new THREE.Mesh(new THREE.LatheGeometry(perfil, 32), new THREE.MeshStandardMaterial({ color: '#1c2438', roughness: .08, metalness: .1, transparent: true, opacity: .88 }));
  g.add(vidrio);
  const tinta = new THREE.Mesh(new THREE.CylinderGeometry(.43, .43, .5, 32), new THREE.MeshStandardMaterial({ color: '#05060a', roughness: .2 })); tinta.position.y = .28; g.add(tinta);
  const aro = new THREE.Mesh(new THREE.TorusGeometry(.23, .035, 8, 24), new THREE.MeshStandardMaterial({ color: '#b8893a', metalness: .85, roughness: .3 }));
  aro.rotation.x = Math.PI / 2; aro.position.y = .9; g.add(aro);
  g.userData.boca = .96; return g;
}
function texturaPluma() {
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 512; const g = cv.getContext('2d'), r = rnd(4);
  for (let y = 40; y < 500; y += 2) {                    // barbas a los lados del raquis, más largas en el centro
    const s = (y - 40) / 460, w = 56 * Math.sin(Math.PI * Math.min(1, s * 1.15)) * (1 - .25 * s) + r() * 3;
    const c = 225 - s * 40 - r() * 25;
    g.strokeStyle = `rgba(${c},${c - 8},${c - 22},${.85 + r() * .15})`; g.lineWidth = 1.6;
    for (const sg of [-1, 1]) { g.beginPath(); g.moveTo(64, y); g.quadraticCurveTo(64 + sg * w * .5, y - 6, 64 + sg * w, y - 18 - r() * 6); g.stroke(); }
  }
  for (let i = 0; i < 6; i++) { const y = 100 + r() * 360; g.clearRect(64 + (r() < .5 ? -60 : 8), y, 52, 3 + r() * 4); }   // cortes de la pluma
  g.strokeStyle = '#f4ead6'; g.lineWidth = 4; g.beginPath(); g.moveTo(64, 20); g.lineTo(64, 512); g.stroke();
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function propPluma() {
  const g = new THREE.Group();
  const geo = new THREE.PlaneGeometry(.22, 1, 1, 12); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const y = p.getY(i) + .5; p.setZ(i, .06 * Math.sin(y * Math.PI) + Math.abs(p.getX(i)) * .2); }   // curva y «V»
  geo.computeVertexNormals(); geo.translate(0, .5, 0);
  const tex = texturaPluma();
  const ala = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, alphaTest: .4, side: THREE.DoubleSide, roughness: .8 }));
  ala.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, alphaTest: .4 });
  ala.position.y = .12; g.add(ala);
  const canon = new THREE.Mesh(new THREE.CylinderGeometry(.006, .012, .2, 6), new THREE.MeshStandardMaterial({ color: '#d9c9a4' })); canon.position.y = .06; g.add(canon);
  return g;
}
function propTorno(perfil, mat) { return new THREE.Mesh(new THREE.LatheGeometry(perfil.map(([x, y]) => new THREE.Vector2(x, y)), 28), mat); }
const PROPS = {
  libro: r => propLibro(r), vela: () => propVela(), tintero: () => propTintero(), pluma: () => propPluma(),
  copa: () => propTorno([[0, 0], [.3, 0], [.3, .04], [.06, .1], [.05, .5], [.3, .62], [.36, 1], [.33, 1], [.27, .66], [0, .6]],
    new THREE.MeshStandardMaterial({ color: '#b8893a', metalness: .85, roughness: .3, side: THREE.DoubleSide })),
  botella: () => propTorno([[0, 0], [.4, 0], [.42, .05], [.42, .55], [.16, .75], [.12, .95], [.15, 1], [0, 1]],
    new THREE.MeshStandardMaterial({ color: '#2f4a2a', roughness: .1, transparent: true, opacity: .85 })) };

async function cargarProp(it, r) {
  let obj = null;
  if (it.gltf) {
    try {
      const g = await new GLTFLoader().loadAsync(it.gltf); obj = g.scene;
      obj.traverse(o => { if (!o.isMesh) return; const ms = Array.isArray(o.material) ? o.material : [o.material];
        ms.forEach(modoJuego);
        o.castShadow = !ms.some(m => m.blending === THREE.AdditiveBlending); o.receiveShadow = true; });
    } catch (e) { console.warn('[escritorio] sin ' + it.gltf + ' → respaldo ' + (it.respaldo || 'nada')); obj = null; }
  }
  if (!obj) {
    const tipo = it.gltf ? it.respaldo : it.tipo; if (!PROPS[tipo]) return null;
    obj = PROPS[tipo](r); obj.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  }
  const g = new THREE.Group(); g.add(obj);
  const caja = new THREE.Box3().setFromObject(obj), alto0 = caja.max.y - caja.min.y || 1;
  const esc = it.alto ? it.alto / alto0 : (it.escala || 1);
  obj.scale.setScalar(esc); obj.position.set(-(caja.min.x + caja.max.x) / 2 * esc, -caja.min.y * esc, -(caja.min.z + caja.max.z) / 2 * esc);
  g.rotation.y = (it.giro || 0) * Math.PI / 180;
  const base = new THREE.Vector3((it.u - .5) * MAPA, MESA_Y + (it.dy || 0), (it.v - .5) * D);
  g.position.copy(base);
  if (it.tipo === 'pluma') {                              // metida en el tintero, inclinada
    g.rotation.set(0, (it.giro || 0) * Math.PI / 180, .42, 'YXZ'); g.position.y += (it.boca ?? 4.6);
  }
  scene.add(g);
  const ancho = Math.max(caja.max.x - caja.min.x, caja.max.z - caja.min.z) * esc;
  if (it.sombra !== false && it.tipo !== 'pluma') manchaContacto(base.x, base.z, ancho * .62, ancho * .62, .6);
  g.userData.alto = alto0 * esc; g.userData.obj = obj;
  return g;
}
async function capaEscritorio(c) {
  const T = texturaMadera(c.semilla || 5);
  const mesa = new THREE.Mesh(new THREE.PlaneGeometry(MAPA * 3.2, D * 3.2),
    new THREE.MeshStandardMaterial({ ...T, roughness: 1, metalness: 0, normalScale: new THREE.Vector2(.9, .9) }));
  mesa.rotation.x = -Math.PI / 2; mesa.position.y = MESA_Y; mesa.receiveShadow = true; scene.add(mesa);
  // sombra de contacto bajo el mapa: el papel se apoya en la mesa (antes flotaba)
  const bajo = new THREE.Mesh(new THREE.PlaneGeometry(MAPA * 1.1, D * 1.14).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaSombraRect(.05), transparent: true, opacity: .7, depthWrite: false }));
  bajo.position.set(.6, MESA_Y + .02, .8); bajo.renderOrder = 1; scene.add(bajo);
  const r = rnd(c.semilla || 5);
  const lista = c.utileria || UTILERIA_DEF;
  for (const it of lista) await cargarProp(it, r);
  // el mapa como papel mientras está en la mesa: se aplana antes de que suba la primera losa (o según `papel`)
  let t1 = 1e9;
  for (const k of E.capas) if (k.tipo === 'losa') for (const x of [k.sale, k.elev]) if (Array.isArray(x)) t1 = Math.min(t1, x[0][0]);
  const papel = c.papel ?? (t1 < 1e9 ? [[0, 1], [t1 - .6, 1], [t1 - .1, 0]] : 1);
  E._papel = t => claves(papel, t, 1);
  // viñeta: cuadro a pantalla completa (no depende de la cámara) que oscurece las esquinas; baja cuando se va el papel
  const vin = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false,
    uniforms: { uK: { value: .55 }, uAsp: { value: W / H } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }',
    fragmentShader: 'varying vec2 vUv; uniform float uK, uAsp; void main(){ vec2 p = (vUv - .5) * vec2(uAsp, 1.); float d = length(p) / length(vec2(uAsp, 1.) * .5);' +
      ' gl_FragColor = vec4(0., 0., 0., uK * smoothstep(.42, 1.08, d)); }' }));
  vin.renderOrder = 9999; vin.frustumCulled = false; scene.add(vin);
  // la sombra del sol cubre también la utilería que queda fuera del mapa (antes ±70: los tomos no tenían sombra)
  Object.assign(sol.shadow.camera, { left: -115, right: 115, top: 115, bottom: -115 }); sol.shadow.camera.updateProjectionMatrix();
  let polvo = null;
  if (c.polvo !== false) {
    const n = 420, pos = new Float32Array(n * 3), base = [], rr = rnd(77);
    for (let i = 0; i < n; i++) base.push([(rr() - .5) * MAPA * 1.8, 2 + rr() * 50, (rr() - .5) * D * 1.8, rr() * 6.28]);
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    polvo = new THREE.Points(geo, new THREE.PointsMaterial({ map: texturaRadial('rgba(255,225,170,1)', 'rgba(255,200,120,0)'), size: .55,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .6 }));
    polvo.frustumCulled = false; scene.add(polvo);
    actualizables.push(t => {
      const k = E._papel(t); polvo.visible = k > .01; if (!polvo.visible) return;
      polvo.material.opacity = .6 * k;
      base.forEach(([x, y, z, f], i) => pos.set([x + Math.sin(t * .23 + f) * 2.5 + t * .6, y + Math.sin(t * .31 + f * 2) * 1.6, z + Math.cos(t * .19 + f) * 2.5], i * 3));
      geo.attributes.position.needsUpdate = true;
    });
  }
  actualizables.push(t => { vin.material.uniforms.uK.value = claves(c.vineta, t, .55) * (.45 + .55 * E._papel(t)); });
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

// ------------------------------------------------------------------ FLECHA 3D (v2, 2-dic): flecha heráldica con volumen
// Como la flecha de «Azeroth Mapped Out» pero con acabado de pieza del juego: cinta en arco de A a B que se dibuja de t0 a
// t0+dur, con cola afilada que se desvanece, degradado a lo largo (más clara hacia la punta), bisel (lomo claro, caídas
// oscuras), doble contorno (filete dorado + borde oscuro), canto con grosor, sombra REAL proyectada en el mapa/losas
// (shadowMap del sol), destello que viaja con la punta mientras se dibuja y luego la recorre cada `cada` s, y punta de
// lanza heráldica (púas hacia atrás, nervio central y dos facetas) pintada en un canvas.
// Campos (los de la v1 siguen igual): de, a, t0, dur, ancho, dy, arco, curva, color, borde, brillo (color claro de la
// punta), op · nuevos, opcionales: oro (filete, '#f2c862'), grosor (canto, .2·ancho), largoPunta (2·ancho), cola (true:
// cola afilada), destello (true), cada (3.2 s), sombra (true), cabeza (v1: fracción del largo para la punta).
const _col = (x, d) => new THREE.Color(x || d);
function texturaPuntaLanza(c) {
  // x ∈ [-.32, 1] a lo largo (0 = base de la punta, 1 = pico) → [0, 512]; y ∈ [-1, 1] a lo ancho → [0, 256]
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 256;
  const g = cv.getContext('2d'), X = x => (x + .32) / 1.32 * 512, Y = y => (1 - y) * 128;
  const cuello = .45;
  const medio = [[1, 0], [.55, .5], [.1, 1], [-.36, .74], [-.02, cuello + .02], [-.02, 0]];   // mitad de arriba, pico → cuello
  const silueta = sgn => { g.beginPath(); g.moveTo(X(1), Y(0));
    for (const [x, y] of medio.slice(1, 5)) g.lineTo(X(x), Y(y * sgn)); g.lineTo(X(-.02), Y(0)); g.closePath(); };
  const todo = () => { g.beginPath(); g.moveTo(X(1), Y(0));
    for (const [x, y] of medio.slice(1, 5)) g.lineTo(X(x), Y(y));
    for (const [x, y] of medio.slice(1, 5).reverse()) g.lineTo(X(x), Y(-y)); g.closePath(); };
  const base = _col(c.color, '#3f74d8'), claro = c.brillo ? _col(c.brillo) : base.clone().offsetHSL(0, .02, .13);
  const oscuro = base.clone().multiplyScalar(.55), hex = k => '#' + k.getHexString();
  // contorno oscuro grueso + filete dorado (doble contorno)
  g.lineJoin = 'miter'; g.miterLimit = 4;
  todo(); g.strokeStyle = c.borde || '#0b1020'; g.lineWidth = 22; g.stroke();
  const oro = g.createLinearGradient(0, 0, 512, 0); oro.addColorStop(0, '#8a6420'); oro.addColorStop(.6, c.oro || '#f2c862'); oro.addColorStop(1, '#fff1c0');
  todo(); g.strokeStyle = oro; g.lineWidth = 11; g.stroke();
  // dos facetas (bisel): la de arriba recibe la luz, la de abajo en sombra; degradado hacia el pico
  for (const [sgn, k] of [[1, 1], [-1, .62]]) {
    silueta(sgn);
    const gr = g.createLinearGradient(X(-.3), 0, X(1), 0);
    gr.addColorStop(0, hex(base.clone().multiplyScalar(k * .8))); gr.addColorStop(.65, hex(base.clone().multiplyScalar(k)));
    gr.addColorStop(1, hex(claro.clone().multiplyScalar(k)));
    g.fillStyle = gr; g.fill();
  }
  // grabado interior (segundo filete fino, más oscuro) y nervio central brillante
  g.save(); todo(); g.clip();
  g.beginPath(); g.moveTo(X(.86), Y(0));
  for (const [x, y] of medio.slice(1, 4)) g.lineTo(X(x * .86 + .04), Y(y * .78));
  for (const [x, y] of medio.slice(1, 4).reverse()) g.lineTo(X(x * .86 + .04), Y(-y * .78)); g.closePath();
  g.strokeStyle = hex(oscuro); g.globalAlpha = .55; g.lineWidth = 3; g.stroke(); g.globalAlpha = 1;
  const nervio = g.createLinearGradient(X(-.02), 0, X(1), 0); nervio.addColorStop(0, 'rgba(255,255,255,.15)'); nervio.addColorStop(1, 'rgba(255,255,255,.85)');
  g.beginPath(); g.moveTo(X(-.02), Y(0)); g.lineTo(X(.98), Y(0)); g.strokeStyle = nervio; g.lineWidth = 4; g.stroke();
  g.restore();
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function capaFlecha(c) {
  const [a, b] = [c.de, c.a], N = 72, M = 120;
  const nx = -(b[1] - a[1]) * D, nz = (b[0] - a[0]) * MAPA, nl = Math.hypot(nx, nz) || 1;
  const bend = c.curva ?? .18, L0 = Math.hypot((b[0] - a[0]) * MAPA, (b[1] - a[1]) * D);
  const ctrl = [(a[0] + b[0]) / 2 + nx / nl * bend * L0 / MAPA, (a[1] + b[1]) / 2 + nz / nl * bend * L0 / D];
  const bez = s => [(1 - s) ** 2 * a[0] + 2 * (1 - s) * s * ctrl[0] + s * s * b[0], (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * ctrl[1] + s * s * b[1]];
  const ancho = c.ancho || 1.4, alto = c.dy ?? 1.0, arco = c.arco ?? 1.2, grosor = c.grosor ?? ancho * .2;
  // ARCO LIMPIO (2-dic): la altura va en línea recta entre el suelo de los dos extremos + el arco, y el arco crece lo
  // justo para librar el relieve de por medio (antes sumaba el suelo de cada punto: con relieve la cinta subía y bajaba
  // con cada bache como una cinta arrugada). `sigue: true` = la de antes (pegada al terreno)
  let escA = -1, verA = -1, h0 = 0, h1 = 0, A = arco;
  const libra = () => {
    if (escA === escRelieve && verA === verSuelo) return; escA = escRelieve; verA = verSuelo; h0 = suelo(a[0], a[1]); h1 = suelo(b[0], b[1]); A = arco;
    for (let i = 1; i < 60; i++) { const s = i / 60, sn = Math.sin(Math.PI * s); if (sn < .15) continue;
      const [u, v] = bez(s); A = Math.max(A, (suelo(u, v) + (c.holgura ?? .6) - (h0 + (h1 - h0) * s)) / sn); }
  };
  const pt = (s, t) => { const [u, v] = bez(s);
    if (c.sigue) return P(u, v, claves(alto, t, 1) + arco * Math.sin(Math.PI * s));
    libra(); return new THREE.Vector3((u - .5) * MAPA, h0 + (h1 - h0) * s + claves(alto, t, 1) + A * Math.sin(Math.PI * s), (v - .5) * D); };
  const base = _col(c.color, '#3f74d8'), claro = c.brillo ? _col(c.brillo) : base.clone().offsetHSL(0, .02, .13);   // aclarar en HSL: en lineal se iba a blanco
  const U = { uCol: { value: base }, uCol2: { value: claro }, uOro: { value: _col(c.oro, '#f2c862') }, uBorde: { value: _col(c.borde, '#0b1020') },
              uOp: { value: 1 }, uGlint: { value: -1 }, uGlintK: { value: 0 }, uCola: { value: c.cola === false ? 0 : 1 } };
  // cuerpo: cara de arriba con bisel, filete dorado, borde oscuro, degradado a lo largo y destello
  const matCuerpo = new THREE.ShaderMaterial({ uniforms: U, transparent: true, side: THREE.DoubleSide,
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `varying vec2 vUv; uniform vec3 uCol, uCol2, uOro, uBorde; uniform float uOp, uGlint, uGlintK, uCola;
      void main(){
        float a = abs(vUv.y), lado = sign(vUv.y);
        vec3 col = mix(uCol * .55, mix(uCol, uCol2, .6), smoothstep(.0, 1., vUv.x));       // más oscura en la cola
        col *= .62 + .5 * (1. - smoothstep(.0, .66, a));                                   // bisel: lomo claro, caídas oscuras
        col *= 1. - .14 * lado * smoothstep(.0, .12, a);                                    // una caída recibe la luz
        col += uCol2 * .22 * (1. - smoothstep(.0, .06, a));                                // nervio central
        float oro = smoothstep(.68, .72, a) * (1. - smoothstep(.83, .86, a));
        col = mix(col, uOro * (.75 + .35 * smoothstep(.86, .64, a)), oro);                  // filete dorado
        col = mix(col, uBorde, smoothstep(.85, .89, a));                                    // borde oscuro
        float g = exp(-pow((vUv.x - uGlint) * 10., 2.)) * uGlintK;
        col += vec3(1., .96, .82) * g * .75 * (1. - .5 * a);                                // destello
        float al = uOp * mix(1., smoothstep(.0, .09, vUv.x), uCola);
        gl_FragColor = vec4(col, al);
        #include <colorspace_fragment>
      }` });
  const nCara = (N + 1) * 2, gCara = new THREE.BufferGeometry();
  gCara.setAttribute('position', new THREE.BufferAttribute(new Float32Array(nCara * 3), 3));
  gCara.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(nCara * 2), 2));
  const idx = []; for (let i = 0; i < N; i++) { const k = i * 2; idx.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); }
  gCara.setIndex(idx);
  const cara = new THREE.Mesh(gCara, matCuerpo); cara.renderOrder = 8; cara.frustumCulled = false; cara.castShadow = c.sombra !== false; scene.add(cara);
  // canto: dos paredes + tapa de la cola, con degradado vertical (filete arriba, sombra abajo)
  const gPar = new THREE.BufferGeometry(), nPar = (N + 1) * 4;
  gPar.setAttribute('position', new THREE.BufferAttribute(new Float32Array(nPar * 3), 3));
  const colP = new Float32Array(nPar * 3), arriba = base.clone().lerp(_col(c.oro, '#f2c862'), .35).multiplyScalar(.7), abajo = base.clone().multiplyScalar(.22);
  for (let i = 0; i <= N; i++) for (let j = 0; j < 4; j++) (j % 2 ? abajo : arriba).toArray(colP, (i * 4 + j) * 3);
  gPar.setAttribute('color', new THREE.BufferAttribute(colP, 3));
  const ip = [];
  for (let i = 0; i < N; i++) { const k = i * 4; ip.push(k, k + 1, k + 4, k + 1, k + 5, k + 4, k + 2, k + 6, k + 3, k + 3, k + 6, k + 7); }
  ip.push(0, 2, 1, 1, 2, 3);
  gPar.setIndex(ip);
  const matPar = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, side: THREE.DoubleSide });
  const paredes = new THREE.Mesh(gPar, matPar); paredes.renderOrder = 7; paredes.frustumCulled = false; paredes.castShadow = c.sombra !== false; scene.add(paredes);
  // punta de lanza: textura en un plano que sigue la pendiente del arco + una copia oscura debajo (el grosor)
  const texP = texturaPuntaLanza(c);
  const matP = new THREE.ShaderMaterial({ uniforms: { uMap: { value: texP }, uOp: U.uOp, uGlintK: U.uGlintK, uFlash: { value: 0 }, uOscuro: { value: 0 } },
    transparent: true, side: THREE.DoubleSide,
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `varying vec2 vUv; uniform sampler2D uMap; uniform float uOp, uFlash, uOscuro;
      void main(){ vec4 t = texture2D(uMap, vUv); if (t.a < .04) discard;
        vec3 col = t.rgb * (1. - uOscuro * .78);
        float banda = exp(-pow((vUv.x - (uFlash * 1.6 - .3)) * 7. + (vUv.y - .5) * 2.5, 2.));       // brillo que cruza la punta
        col += vec3(1., .95, .8) * banda * step(.001, uFlash) * (1. - uOscuro) * .7;
        gl_FragColor = vec4(col, t.a * uOp);
        #include <colorspace_fragment>
      }` });
  const matP2 = matP.clone(); matP2.uniforms = { ...matP.uniforms, uOscuro: { value: 1 }, uFlash: { value: 0 } };
  const gPunta = () => { const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(12), 3));
    g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array([0, 0, 0, 1, 1, 0, 1, 1]), 2)); g.setIndex([0, 2, 1, 1, 2, 3]); return g; };
  const punta = new THREE.Mesh(gPunta(), matP), puntaC = new THREE.Mesh(gPunta(), matP2);
  punta.renderOrder = 9; puntaC.renderOrder = 7.5; punta.frustumCulled = puntaC.frustumCulled = false;
  punta.castShadow = c.sombra !== false;
  punta.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: texP, alphaTest: .5 });
  scene.add(punta, puntaC);
  const todas = [cara, paredes, punta, puntaC];
  // largo de arco: tabla s → metros (para que la punta tenga tamaño fijo y la cola se afile en metros, no en fracción)
  const tabS = new Float32Array(M + 1), tabL = new Float32Array(M + 1);
  const sDe = l => { let i = 1; while (i < M && tabL[i] < l) i++;
    const k = (l - tabL[i - 1]) / Math.max(tabL[i] - tabL[i - 1], 1e-6); return tabS[i - 1] + (tabS[i] - tabS[i - 1]) * clamp(k); };
  const tg3 = (s, t) => pt(Math.min(1, s + .004), t).sub(pt(Math.max(0, s - .004), t)).normalize();
  const arriba3 = new THREE.Vector3(0, 1, 0);
  actualizables.push(t => {
    const f = suave((t - (c.t0 || 0)) / (c.dur || 1.2)), op = claves(c.op, t, 1);
    const vis = f > .01 && op > .01; todas.forEach(m => { m.visible = vis; }); if (!vis) return;
    U.uOp.value = op; todas.forEach(m => { m.castShadow = c.sombra !== false && op > .45 && m !== puntaC; });
    let prev = pt(0, t); tabS[0] = 0; tabL[0] = 0;
    for (let i = 1; i <= M; i++) { const s = i / M, p = pt(s, t); tabS[i] = s; tabL[i] = tabL[i - 1] + p.distanceTo(prev); prev = p; }
    const Ltot = tabL[M], lTip = f * Ltot;
    const hl0 = c.cabeza ? c.cabeza * Ltot : (c.largoPunta ?? ancho * 2.0), kP = clamp(lTip / (hl0 * 1.15)), hl = hl0 * kP;
    const lBase = Math.max(0, lTip - hl), lFin = Math.max(1e-3, Ltot - hl0);
    const w0 = ancho * .58, cola = c.cola === false ? 0 : 1;
    // cuerpo
    const pc = gCara.attributes.position, uc = gCara.attributes.uv, pp = gPar.attributes.position;
    for (let i = 0; i <= N; i++) {
      const l = lBase * i / N, s = sDe(l), p = pt(s, t), T = tg3(s, t);
      const n = new THREE.Vector3(-T.z, 0, T.x).normalize();
      const w = w0 * (1 - cola * .4 * (1 - suave(l / Math.max(ancho * 3, 1e-3))));
      const Lp = p.clone().addScaledVector(n, w), Rp = p.clone().addScaledVector(n, -w);
      pc.setXYZ(i * 2, Lp.x, Lp.y, Lp.z); pc.setXYZ(i * 2 + 1, Rp.x, Rp.y, Rp.z);
      uc.setXY(i * 2, l / lFin, 1); uc.setXY(i * 2 + 1, l / lFin, -1);
      pp.setXYZ(i * 4, Lp.x, Lp.y, Lp.z); pp.setXYZ(i * 4 + 1, Lp.x, Lp.y - grosor, Lp.z);
      pp.setXYZ(i * 4 + 2, Rp.x, Rp.y, Rp.z); pp.setXYZ(i * 4 + 3, Rp.x, Rp.y - grosor, Rp.z);
    }
    pc.needsUpdate = uc.needsUpdate = pp.needsUpdate = true;
    // punta: base en lBase, plano a lo largo de la tangente 3D (sube y baja con el arco), ancho para casar con el cuerpo
    const sb = sDe(lBase), B = pt(sb, t), T = tg3(Math.min(sb + .002, 1), t), n = new THREE.Vector3(-T.z, 0, T.x).normalize();
    const hw = (w0 / .45) * Math.max(kP, .35), atras = B.clone().addScaledVector(T, -.32 * hl), pico = B.clone().addScaledVector(T, hl);
    for (const [m, dy] of [[punta, .01], [puntaC, -grosor]]) {
      const q = m.geometry.attributes.position, sube = arriba3.clone().multiplyScalar(dy);
      [atras.clone().addScaledVector(n, -hw), atras.clone().addScaledVector(n, hw), pico.clone().addScaledVector(n, -hw), pico.clone().addScaledVector(n, hw)]
        .forEach((v, i) => { v.add(sube); q.setXYZ(i, v.x, v.y, v.z); });
      q.needsUpdate = true; m.geometry.computeBoundingSphere();
    }
    // destello: viaja con la punta mientras se dibuja; luego recorre la flecha cada `cada` s
    const tl = t - (c.t0 || 0) - (c.dur || 1.2), cada = c.cada ?? 3.2;
    let gp = -1, gk = 0;
    if (c.destello !== false) {
      if (f < .999) { gp = lBase / lFin - .04; gk = .85; }
      else if (tl > .25) { const k = ((tl - .25) % cada) / .95; if (k < 1) { gp = -.1 + 1.25 * k; gk = Math.sin(Math.PI * k); } }
    }
    U.uGlint.value = gp; U.uGlintK.value = gk;
    matP.uniforms.uFlash.value = gk > 0 && gp > .85 ? clamp((gp - .85) / .3) : 0;         // el destello cruza la punta al llegar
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
    const escritorios = [];
    for (const c of E.capas) {
      if (c.tipo === 'mapa') { E._texturaMapa = c.textura; await capaMapa(c); }
      else if (c.tipo === 'losa') await capaLosa(c);
      else if (c.tipo === 'arboles') capaArboles(c);
      else if (c.tipo === 'luces') capaLuces(c);
      else if (c.tipo === 'ruta') capaRuta(c);
      else if (c.tipo === 'niebla') capaNiebla(c);
      else if (c.tipo === 'modelo') await capaModelo(c);
      else if (c.tipo === 'mundo') await capaMundo(c);
      else if (c.tipo === 'vela') await capaVela(c);
      else if (c.tipo === 'escritorio') escritorios.push(c);   // al final: necesita el D del mapa y las losas
      else if (c.tipo === 'corte') capaCorte(c);
      else if (c.tipo === 'luz') capaLuz(c);
      else if (c.tipo === 'region') capaRegion(c);
      else if (c.tipo === 'bandera') capaBandera(c);
      else if (c.tipo === 'polvo') capaPolvo(c);
      else if (c.tipo === 'flecha') capaFlecha(c);
    }
    for (const c of escritorios) await capaEscritorio(c);
    for (const [id, [u, v, dy]] of Object.entries(E.anclas || {})) anclasDef[id] = () => P(u, v, dy || 0);
    for (const [id, xyz] of Object.entries(E.anclasXYZ || {})) anclasDef[id] = () => new THREE.Vector3(...xyz);
    window.LISTO = true;
    if (Q.get('vivo')) { const t0 = performance.now(); const bucle = () => { window.cuadro((E.de || 0) + (performance.now() - t0) / 1000); requestAnimationFrame(bucle); }; bucle(); }
    else if (Q.get('t')) window.cuadro(+Q.get('t'));
  } catch (e) { window.ERROR = String(e && e.stack || e); console.error(e); }
})();
