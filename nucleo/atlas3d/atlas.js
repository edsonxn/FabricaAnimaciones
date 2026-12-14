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
const dioramas = [];                 // capa «diorama»: fn(u, v) → altura de su relieve (0 fuera de su caja)
const sueloTerreno = (u, v) => { let h = alturaUV(u, v) * escRelieve; for (const f of dioramas) h = Math.max(h, f(u, v)); return h; };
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
                   uQuema: { value: 0 }, uDim: { value: new THREE.Vector2(MAPA, D) }, uOrla: { value: 0 }, uOrlaR: { value: 0 } };
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, m.userData.u);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
      uniform float uGris, uOscuro, uTinteK, uFocoK, uSat, uQuema, uOrla, uOrlaR; uniform vec3 uTinte; uniform sampler2D uFoco; uniform vec2 uDim;
      float hq(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float rq(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(hq(i), hq(i + vec2(1, 0)), f.x), mix(hq(i + vec2(0, 1)), hq(i + vec2(1, 1)), f.x), f.y); }`)
      .replace('#include <map_fragment>', `#include <map_fragment>
      {
        float l = dot(diffuseColor.rgb, vec3(.299, .587, .114));
        float fuera = 1.0;
        vec2 uvR = vMapUv * (1. + 2. * uOrlaR) - uOrlaR;   // u,v del mapa (con orlaReal la textura trae la orla dentro)
        ${op.foco ? 'fuera = 1.0 - texture2D(uFoco, uvR).r * uFocoK;' : ''}
        diffuseColor.rgb = mix(vec3(l), diffuseColor.rgb, uSat);
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l) * vec3(.93, .9, .85), uGris * fuera);
        diffuseColor.rgb = mix(diffuseColor.rgb, uTinte * (.35 + l * 1.25), uTinteK);
        diffuseColor.rgb *= 1.0 - uOscuro * fuera;
        if (uOrla > 0.0) {                  // la orla (fuera del mapa): gris, más oscura cuanto más lejos
          vec2 q = max(-uvR, uvR - 1.); float dO = max(max(q.x, q.y), 0.);
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(dot(diffuseColor.rgb, vec3(.3, .59, .11))) * vec3(.9, .86, .8), smoothstep(0., .05, dO) * .55);
          diffuseColor.rgb *= 1. - .7 * smoothstep(0., uOrla, dO);
        }
        if (uQuema > 0.0) {                 // papel viejo: borde raído y quemado (en unidades del mundo, con ruido)
          vec2 w = uvR * uDim;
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
  // relieve del borde que baja poco a poco: si la cámara se asoma al borde ve «más tierra en penumbra», no el vacío café.
  // `orlaReal: true` (3-dic): la textura YA TRAE la orla (cubre el rect ampliado `orla` por lado, misma proporción): fuera del
  // borde se ve la continuación de verdad del mapa, no el espejo (con el mapa M del continente el espejo dejaba letras al revés)
  const O = c.orla || 0, SX = Math.round((c.segs || 400) * (1 + 2 * O)), SZ = Math.round((c.segs || 400) * D / MAPA * (1 + 2 * O));
  const geo = new THREE.PlaneGeometry(MAPA * (1 + 2 * O), D * (1 + 2 * O), SX, SZ); geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position, uvs = [], caida = new Float32Array(pos.count);
  for (let i = 0; i < pos.count; i++) {
    const u = pos.getX(i) / MAPA + .5, v = pos.getZ(i) / D + .5; uvs.push([u, v]);
    const fuera = Math.max(-u, u - 1, -v, v - 1, 0); caida[i] = O ? 1 - .55 * suave(fuera / O) : 1;
  }
  if (O && c.orlaReal) {
    const uv = geo.attributes.uv, k = 1 + 2 * O;
    for (let i = 0; i < pos.count; i++) uv.setXY(i, (uvs[i][0] + O) / k, 1 - (uvs[i][1] + O) / k);
    tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping; tex.needsUpdate = true;
  } else if (O) {
    const uv = geo.attributes.uv; for (let i = 0; i < pos.count; i++) uv.setXY(i, uvs[i][0], 1 - uvs[i][1]);
    tex.wrapS = tex.wrapT = THREE.MirroredRepeatWrapping; tex.needsUpdate = true;
  }
  const mat = materialMapa(tex, { foco, tinte: c.tinte });
  mat.userData.u.uOrla.value = O; mat.userData.u.uOrlaR.value = c.orlaReal ? O : 0;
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
  const aura = c.brillo === false ? null : auraLosa(c.poligono, c.brillo || '#ffc65a', c.brilloAncho || 2.2);
  const eMax = Array.isArray(c.elev) ? Math.max(...c.elev.map(x => x[1]), 1e-3) : Math.max(c.elev || 0, 1e-3);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), sale = claves(c.sale, t, 1);
    g.visible = op > .01 && sale > .002;          // hundida del todo: oculta (si no, el bisel asoma como línea negra)
    const e = claves(c.elev, t, 0);
    g.position.y = e - grosor * (1 - sale);
    if (aura) {                                   // GLOW (2-dic, el usuario: «que el espectador sepa a qué zona ver»)
      const k = op * clamp(e / eMax) * claves(c.brilloK, t, 1);
      aura.visible = k > .01;
      aura.userData.u.uK.value = k * (.85 + .15 * Math.sin(t * 2.4));
      aura.userData.u.uY.value = g.position.y + grosor * 1.12;
      lado.emissive.set(c.brillo || '#ffc65a'); lado.emissiveIntensity = .22 * k;
    }
    const cara = g.position.y + grosor * 1.12;
    if (Math.abs(cara - reg.cara) > 1e-4 || (op > .01) !== (reg.op > .01)) verSuelo++;
    reg.cara = cara; reg.op = op;
    top.userData.u.uTinteK.value = claves(c.tinteK, t, .5); top.userData.u.uGris.value = claves(c.gris, t, 0);
    top.userData.u.uOscuro.value = claves(c.oscuro, t, 0);
    for (const mm of [top, lado]) { mm.transparent = op < .999; mm.opacity = op; }
  });
}
// AURA de una losa con foco: una cinta en el papel alrededor de su borde (luz que se difumina hacia fuera, aditiva) y un
// filete de luz en el borde de su cara de arriba. Se enciende con la elevación de la losa (uK) y la sigue (uY).
function auraLosa(pol, color, ancho) {
  const pts = pol.map(([u, v]) => [(u - .5) * MAPA, (v - .5) * D]);
  let area = 0;
  for (let i = 0; i < pts.length; i++) { const [x0, z0] = pts[i], [x1, z1] = pts[(i + 1) % pts.length]; area += x0 * z1 - x1 * z0; }
  const sg = area > 0 ? -1 : 1, n = pts.length, normales = [];
  for (let i = 0; i < n; i++) {                   // normal hacia fuera en cada vértice (promedio de sus dos aristas)
    const a = pts[(i - 1 + n) % n], b = pts[i], c = pts[(i + 1) % n];
    const e1 = [b[0] - a[0], b[1] - a[1]], e2 = [c[0] - b[0], c[1] - b[1]];
    const l1 = Math.hypot(...e1) || 1, l2 = Math.hypot(...e2) || 1;
    let nx = sg * (e1[1] / l1 + e2[1] / l2), nz = -sg * (e1[0] / l1 + e2[0] / l2);
    const l = Math.hypot(nx, nz) || 1; normales.push([nx / l, nz / l]);
  }
  const pos = [], att = [], idx = [];
  // tres anillos: filete arriba (lado interior de la cara), base de la losa y el borde exterior del halo en el papel
  for (let i = 0; i < n; i++) {
    const [x, z] = pts[i], [nx, nz] = normales[i];
    pos.push(x - nx * .35, 1, z - nz * .35);  att.push(2);      // filete: se mueve con la cara (y = uY)
    pos.push(x + nx * .1, 1, z + nz * .1);    att.push(1.01);   // borde de la cara
    pos.push(x + nx * .1, 0, z + nz * .1);    att.push(0);      // base en el papel
    pos.push(x + nx * ancho, 0, z + nz * ancho); att.push(1);   // fuera del halo
  }
  for (let i = 0; i < n; i++) {
    const j = (i + 1) % n, a = i * 4, b = j * 4;
    idx.push(a, a + 1, b, a + 1, b + 1, b);        // filete
    idx.push(a + 2, a + 3, b + 2, a + 3, b + 3, b + 2);   // halo en el papel
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('aT', new THREE.Float32BufferAttribute(att, 1));
  geo.setIndex(idx);
  const u = { uK: { value: 0 }, uY: { value: 0 }, uCol: { value: new THREE.Color(color) } };
  const mat = new THREE.ShaderMaterial({
    uniforms: u, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    vertexShader: `attribute float aT; varying float vT; uniform float uY;
      void main() { vT = aT; vec3 p = position; p.y = position.y > .5 ? uY + .06 : .9;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.); }`,
    fragmentShader: `varying float vT; uniform float uK; uniform vec3 uCol;
      void main() { float a;
        if (vT > 1.005) a = 1.25 * (1. - smoothstep(1.01, 2., vT));                       // filete: brillante en el borde
        else a = .75 * pow(1. - vT, 2.2);                                                    // halo: se apaga hacia fuera
        gl_FragColor = vec4(uCol * a * uK, 1.); }`,
  });
  mat.userData.u = u;
  const m = new THREE.Mesh(geo, mat); m.renderOrder = 5; m.frustumCulled = false; m.visible = false; scene.add(m);
  m.userData.u = u;
  return m;
}
const centroide = pol => [pol.reduce((s, p) => s + p[0], 0) / pol.length, pol.reduce((s, p) => s + p[1], 0) / pol.length];

// DIORAMA (2-dic-2026, como Riverglades en «Azeroth Mapped Out»): la zona de la que se habla SUBE del mapa de papel como
// maqueta pintada y, al alejarse, vuelve a ser el mapa original. Una malla propia sobre `caja` (u0, v0, u1, v1) del mapa,
// con la MISMA textura del papel en el mismo sitio: con relieve 0 es idéntica al mapa (no se nota la costura). Al subir
// `relieve` (claves 0-1): el suelo crece desde las alturas del dibujo (`altura`, preparar.py diorama) dentro de la forma
// de la zona (`poligono`, o la caja con borde suave), la zona entera sube un `zocalo` como bloque con paredes de
// estratos, y la textura se funde con la `pintura` (colores del mapa sin letras ni íconos; el agua en `<base>_agua.png`): laderas → roca
// a franjas, agua → azul con brillo, prados y bosques → color del mapa con luz. Árboles: `arboles` {n, tam, semilla,
// coniferas (0-1), color, color2} brotan en lo verde y llano, y se encogen al volver al papel.
async function capaDiorama(c) {
  const ld = new THREE.TextureLoader();
  const tex = await ld.loadAsync(c.textura || E._texturaMapa); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const texP = await ld.loadAsync(c.pintura); texP.colorSpace = THREE.SRGBColorSpace; texP.anisotropy = 8;
  const rutaAgua = c.aguaMapa || c.pintura.replace(/_pin\.png$/, '_agua.png');
  const texA = await ld.loadAsync(rutaAgua).catch(() => null);
  const [u0, v0, u1, v1] = c.caja;
  // alturas y pintura a un lienzo (también la usan los árboles)
  const imA = await cargarImg(c.altura), DW = Math.min(imA.width, 768), DH = Math.max(2, Math.round(DW * imA.height / imA.width));
  const cv = document.createElement('canvas'); cv.width = DW; cv.height = DH;
  const g = cv.getContext('2d'); g.filter = `blur(${c.suavizar || 1.2}px)`; g.drawImage(imA, 0, 0, DW, DH); g.filter = 'none';
  const pa = g.getImageData(0, 0, DW, DH).data, hD = new Float32Array(DW * DH);
  for (let i = 0; i < DW * DH; i++) hD[i] = pa[i * 4] / 255;
  // máscara de la zona: polígono relleno y apenas difuminado (borde casi vertical = pared del bloque)
  g.clearRect(0, 0, DW, DH); g.fillStyle = '#000'; g.fillRect(0, 0, DW, DH);
  g.filter = `blur(${c.borde || 2.2}px)`; g.fillStyle = '#fff'; g.beginPath();
  const pol = c.poligono || [[u0 + .01, v0 + .01], [u1 - .01, v0 + .01], [u1 - .01, v1 - .01], [u0 + .01, v1 - .01]];
  pol.forEach(([u, v], i) => { const x = (u - u0) / (u1 - u0) * DW, y = (v - v0) / (v1 - v0) * DH; i ? g.lineTo(x, y) : g.moveTo(x, y); });
  g.closePath(); g.fill(); g.filter = 'none';
  const pm = g.getImageData(0, 0, DW, DH).data, mD = new Float32Array(DW * DH);
  for (let i = 0; i < DW * DH; i++) mD[i] = pm[i * 4] / 255;
  const imP = texP.image, PW = 512, PH = Math.max(2, Math.round(PW * imP.height / imP.width));
  const cp = document.createElement('canvas'); cp.width = PW; cp.height = PH;
  const gp = cp.getContext('2d'); gp.drawImage(imP, 0, 0, PW, PH); const pp = gp.getImageData(0, 0, PW, PH).data;
  let pAg = null;
  if (texA) { gp.clearRect(0, 0, PW, PH); gp.drawImage(texA.image, 0, 0, PW, PH); pAg = gp.getImageData(0, 0, PW, PH).data; }
  const muestra = (arr, w, h, s, q) => { const x = clamp(s) * (w - 1), y = clamp(q) * (h - 1), x0 = Math.floor(x), y0 = Math.floor(y),
    x1 = Math.min(x0 + 1, w - 1), y1 = Math.min(y0 + 1, h - 1), fx = x - x0, fy = y - y0;
    return (arr[y0 * w + x0] * (1 - fx) + arr[y0 * w + x1] * fx) * (1 - fy) + (arr[y1 * w + x0] * (1 - fx) + arr[y1 * w + x1] * fx) * fy; };
  const alto = c.alto || 7, zoc = c.zocalo === undefined ? .9 : c.zocalo, pot = c.exagera || 1.15;
  const hLocal = (s, q) => { const m = muestra(mD, DW, DH, s, q); return m * (zoc + alto * Math.pow(muestra(hD, DW, DH, s, q), pot)); };
  let kRel = 0;
  dioramas.push((u, v) => (u < u0 || u > u1 || v < v0 || v > v1) ? 0 : hLocal((u - u0) / (u1 - u0), (v - v0) / (v1 - v0)) * kRel);
  // malla
  const ancho = (u1 - u0) * MAPA, fondo = (v1 - v0) * D, SX = c.segs || 420, SZ = Math.max(2, Math.round(SX * fondo / ancho));
  const geo = new THREE.PlaneGeometry(ancho, fondo, SX, SZ); geo.rotateX(-Math.PI / 2);
  geo.translate(((u0 + u1) / 2 - .5) * MAPA, 0, ((v0 + v1) / 2 - .5) * D);
  const pos = geo.attributes.position, uv = geo.attributes.uv, hv = new Float32Array(pos.count), mk = new Float32Array(pos.count);
  for (let i = 0; i < pos.count; i++) {
    const u = pos.getX(i) / MAPA + .5, v = pos.getZ(i) / D + .5, s = (u - u0) / (u1 - u0), q = (v - v0) / (v1 - v0);
    uv.setXY(i, u, 1 - v); hv[i] = hLocal(s, q); mk[i] = muestra(mD, DW, DH, s, q);
  }
  geo.setAttribute('aMask', new THREE.Float32BufferAttribute(mk, 1));
  const mat = materialMapa(tex, { tinte: c.tinte });
  const u = Object.assign(mat.userData.u, { uK: { value: 0 }, uPin: { value: texP }, uAg: { value: texA || texP }, uHayAg: { value: texA ? 1 : 0 }, uCaja: { value: new THREE.Vector4(u0, v0, u1, v1) },
    uRoca: { value: new THREE.Color(c.roca || '#7a5234') }, uAgua: { value: new THREE.Color(c.agua || '#3f7fb4') },
    uFreq: { value: c.estratos || 1.6 }, uTiempo: { value: 0 }, uParedK: { value: 0 } });
  const prev = mat.onBeforeCompile;
  mat.onBeforeCompile = sh => {
    prev(sh); Object.assign(sh.uniforms, u);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>
      attribute float aMask; varying float vMask; varying vec3 vWP; varying vec3 vWN;`)
      .replace('#include <project_vertex>', `#include <project_vertex>
      vMask = aMask; vWP = (modelMatrix * vec4(transformed, 1.)).xyz; vWN = normalize(mat3(modelMatrix) * objectNormal);`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
      uniform float uK, uFreq, uTiempo, uHayAg, uParedK; uniform sampler2D uPin, uAg; uniform vec4 uCaja; uniform vec3 uRoca, uAgua;
      varying float vMask; varying vec3 vWP; varying vec3 vWN;`)
      .replace('#include <map_fragment>', `#include <map_fragment>
      if (vMask < .004) discard;
      if (uK > .001 || uParedK > .001) {
        vec2 pq = vec2((vMapUv.x - uCaja.x) / (uCaja.z - uCaja.x), 1. - ((1. - vMapUv.y) - uCaja.y) / (uCaja.w - uCaja.y));
        vec4 pin = texture2D(uPin, pq); pin.a = uHayAg * texture2D(uAg, pq).r;
        vec3 nn = normalize(vWN); float pend = 1. - nn.y;
        float ru = rq(vWP.xz * 1.9) * .7 + rq(vWP.xz * 5.3) * .3;
        float b = fract(vWP.y * uFreq + ru * .45);                       // ESTRATOS: franjas horizontales con ruido
        float franja = smoothstep(.0, .1, b) * (1. - smoothstep(.45, .6, b));
        vec3 roca = mix(pin.rgb, uRoca, mix(.55, .9, uParedK)) * (.8 + .2 * franja) * (.88 + .24 * rq(vWP.xz * 7. + vWP.y * 4.));
        roca *= mix(1., .82, smoothstep(.55, .9, pend));                 // las paredes más empinadas, más oscuras
        roca = mix(roca, roca * vec3(1.18, 1.05, .82), smoothstep(.75, 1., fract(vWP.y * uFreq * .5)));   // vetas ocre
        float kR = smoothstep(mix(.34, .14, uParedK), mix(.62, .36, uParedK), pend);
        vec3 col = mix(pin.rgb * (.94 + .12 * rq(vWP.xz * 3.)), roca, kR);
        float ag = smoothstep(.3, .75, pin.a) * (1. - kR);
        vec3 agua = uAgua * (.85 + .3 * rq(vWP.xz * 2.5 + vec2(uTiempo * .25, 0.))) + vec3(.06, .08, .1) * smoothstep(.55, .95, rq(vWP.xz * 9. + uTiempo * .4));
        col = mix(col, agua, ag);
        // paredK (13-dic): las paredes empinadas se vuelven ROCA aunque el resto siga siendo el mapa (acantilado café de la ref.)
        diffuseColor.rgb = mix(diffuseColor.rgb, col, max(uK, kR * uParedK) * smoothstep(.0, .3, vMask));
      }`);
  };
  const malla = new THREE.Mesh(geo, mat); malla.castShadow = true; malla.receiveShadow = true; malla.renderOrder = 1;
  mat.polygonOffset = true; mat.polygonOffsetFactor = -2; mat.polygonOffsetUnits = -2;
  scene.add(malla);
  // árboles: coníferas (dos conos) y copas redondas, solo en lo verde, llano, seco y dentro de la zona
  let arb = null;
  if (c.arboles) {
    const A = c.arboles, r = rnd(A.semilla || 11), n = A.n || 500, pts = [];
    let intentos = 0;
    while (pts.length < n && intentos++ < n * 60) {
      const s = r(), q = r(), uu = u0 + s * (u1 - u0), vv = v0 + q * (v1 - v0);
      if (muestra(mD, DW, DH, s, q) < .95) continue;
      const x = Math.round(s * (PW - 1)), y = Math.round(q * (PH - 1)), k = (y * PW + x) * 4;
      const R = pp[k] / 255, G = pp[k + 1] / 255, B = pp[k + 2] / 255, Aa = pAg ? pAg[k] : 0;
      const mx = Math.max(R, G, B), mn = Math.min(R, G, B), sat = mx > 0 ? (mx - mn) / mx : 0;
      let hue = 0; if (mx > mn) hue = mx === R ? ((G - B) / (mx - mn)) * 60 : mx === G ? (2 + (B - R) / (mx - mn)) * 60 : (4 + (R - G) / (mx - mn)) * 60;
      if (hue < 0) hue += 360;
      if (Aa > 60 || !(hue > 52 && hue < 170 && sat > .2)) continue;       // verde (prado/bosque) y sin agua
      // BOSQUECILLOS (como en la referencia): los árboles se juntan en manchas, no regados parejo
      const bos = .5 + .5 * Math.sin(uu * 61 + Math.sin(vv * 37) * 2.1) * Math.sin(vv * 53 + Math.cos(uu * 29) * 1.7);
      if (r() > Math.pow(bos, A.manchas === undefined ? 2.2 : A.manchas)) continue;
      const e = 1.5 / DW, pd = Math.abs(hLocal(s + e, q) - hLocal(s - e, q)) + Math.abs(hLocal(s, q + e) - hLocal(s, q - e));
      if (pd > (A.pendiente || .5)) continue;
      pts.push([uu, vv, r(), .65 + r() * .7, r() * 6.28, r() < (A.coniferas === undefined ? .8 : A.coniferas)]);
    }
    const cono = new THREE.ConeGeometry(.55, 1.5, 7); cono.translate(0, 1.15, 0);
    const cono2 = new THREE.ConeGeometry(.42, 1.1, 7); cono2.translate(0, 1.85, 0);
    const pino = mergeGeos([cono, cono2]);
    const copa = new THREE.IcosahedronGeometry(.7, 1); copa.scale(1, .9, 1); copa.translate(0, 1.2, 0);
    const tronco = new THREE.CylinderGeometry(.09, .13, .6, 5); tronco.translate(0, .3, 0);
    const conif = pts.filter(p => p[5]), redon = pts.filter(p => !p[5]);
    const mk1 = (geo1, color, lista) => { const m = new THREE.InstancedMesh(geo1, new THREE.MeshLambertMaterial({ color, flatShading: true }), Math.max(lista.length, 1));
      m.castShadow = true; m.receiveShadow = true; m.count = lista.length; scene.add(m); return m; };
    const iP = mk1(pino, A.color || '#35582c', conif), iR = mk1(copa, A.color2 || '#7d7a2e', redon), iT = mk1(tronco, '#3b2a1a', pts);
    const col = new THREE.Color();
    conif.forEach((q, i) => { col.set(A.color || '#35582c').offsetHSL((q[2] - .5) * .05, 0, (q[3] - 1) * .1); iP.setColorAt(i, col); });
    redon.forEach((q, i) => { col.set(A.color2 || '#7d7a2e').offsetHSL((q[2] - .5) * .12, 0, (q[3] - 1) * .12); iR.setColorAt(i, col); });
    arb = { pts, conif, redon, iP, iR, iT, tam: A.tam || .5 };
  }
  const M = new THREE.Matrix4(), S = new THREE.Vector3(), Qt = new THREE.Quaternion(), Y = new THREE.Vector3(0, 1, 0);
  let ultimo = -1;
  actualizables.push(t => {
    const k = clamp(claves(c.relieve, t, 0));
    u.uK.value = clamp(claves(c.pinturaK, t, k)); u.uParedK.value = clamp(claves(c.paredK, t, 0) * k); u.uTiempo.value = t;
    if (Math.abs(k - ultimo) > 1e-4) {
      kRel = c.sueloSuave ? suave(k) : k; verSuelo++;   // sueloSuave (3-dic, K7 wow_bandas_9dic): lo de encima sigue a la malla al subir
      for (let i = 0; i < pos.count; i++) pos.setY(i, hv[i] * suave(k) + .002);
      pos.needsUpdate = true; geo.computeVertexNormals(); ultimo = k;
    }
    const op = claves(c.op, t, 1); malla.visible = op > .001;
    if (arb) {
      const hecha = (A0 => (inst, lista) => { lista.forEach((q, i) => {
        const kk = suave5((k - .55 - q[2] * .3) / .15), s = Math.max(1e-3, kk * q[3] * A0 * op);
        Qt.setFromAxisAngle(Y, q[4]); S.set(s, s * (inst === arb.iP ? 1.1 : 1), s);
        M.compose(P(q[0], q[1], -.05), Qt, S); inst.setMatrixAt(i, M); });
        inst.instanceMatrix.needsUpdate = true; inst.visible = k > .55 && op > .01; })(arb.tam);
      hecha(arb.iP, arb.conif); hecha(arb.iR, arb.redon); hecha(arb.iT, arb.pts);
    }
  });
}
function mergeGeos(lista) {           // une geometrías no indexadas de igual formato (sin addons)
  const gs = lista.map(x => x.index ? x.toNonIndexed() : x), out = new THREE.BufferGeometry();
  for (const nom of ['position', 'normal', 'uv']) {
    const arrs = gs.map(x => x.attributes[nom].array), tot = arrs.reduce((s, a) => s + a.length, 0), buf = new Float32Array(tot);
    let o = 0; for (const a of arrs) { buf.set(a, o); o += a.length; }
    out.setAttribute(nom, new THREE.BufferAttribute(buf, gs[0].attributes[nom].itemSize));
  }
  return out;
}

// ------------------------------------------------------------------ piezas del 2-dic (wow_bandas_9dic, dirigidas por la voz)
function texturaRunas(semilla, color = '#7dffb0') {      // anillo de runas (canvas): dos coronas con glifos de trazos
  const cv = document.createElement('canvas'); cv.width = cv.height = 1024;
  const g = cv.getContext('2d'), r = rnd(semilla || 3);
  g.translate(512, 512); g.strokeStyle = color; g.lineCap = 'round'; g.shadowColor = color; g.shadowBlur = 18;
  for (const [R, w] of [[492, 9], [456, 4], [330, 6], [304, 3], [120, 5]]) { g.lineWidth = w; g.beginPath(); g.arc(0, 0, R, 0, 6.2832); g.stroke(); }
  const glifo = (n, rad, tam) => { for (let i = 0; i < n; i++) {
    g.save(); g.rotate(i / n * 6.2832); g.translate(0, -rad); g.lineWidth = 6; g.beginPath();
    for (let k = 0; k < 4; k++) { const x = (r() - .5) * tam, y = (r() - .5) * tam * 1.3; k ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.stroke(); if (r() < .5) { g.beginPath(); g.arc((r() - .5) * tam * .6, (r() - .5) * tam * .6, tam * .14, 0, 6.2832); g.stroke(); }
    g.restore(); } };
  glifo(28, 474, 34); glifo(14, 392, 60);
  g.lineWidth = 4; for (let i = 0; i < 6; i++) { const a = i / 6 * 6.2832, b = (i + 2) / 6 * 6.2832;      // estrella del centro
    g.beginPath(); g.moveTo(Math.cos(a) * 300, Math.sin(a) * 300); g.lineTo(Math.cos(b) * 300, Math.sin(b) * 300); g.stroke(); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
// SELLO: círculo de runas que se enciende sobre el suelo y gira (una prisión, un portal, un sello de acceso).
// u, v, radio (unidades), color, t0, dur (encendido), gira (vueltas/min), haz (alto de la columna de luz hacia arriba;
// negativo = hacia ABAJO, a lo enterrado), op (claves), dy
function capaSello(c) {
  const R = c.radio || 4, col = new THREE.Color(c.color || '#7dffb0');
  const tex = texturaRunas(c.semilla, c.color || '#7dffb0');
  const m = new THREE.Mesh(new THREE.CircleGeometry(R, 96), new THREE.MeshBasicMaterial({ map: tex, transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false, color: col }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = 6; scene.add(m);
  const halo = new THREE.Mesh(new THREE.CircleGeometry(R * 1.9, 64), new THREE.MeshBasicMaterial({ map: texturaRadial(), transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false, color: col }));
  halo.rotation.x = -Math.PI / 2; halo.renderOrder = 5; scene.add(halo);
  let haz = null;
  if (c.haz) {
    const H = Math.abs(c.haz), geo = new THREE.CylinderGeometry(R * .5, R * .9, H, 48, 1, true);
    geo.translate(0, (c.haz > 0 ? 1 : -1) * H / 2, 0);
    const mat = new THREE.ShaderMaterial({ uniforms: { uK: { value: 0 }, uC: { value: col }, uT: { value: 0 }, uAb: { value: c.haz > 0 ? 0 : 1 } },
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
      vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
      fragmentShader: `varying vec2 vU; uniform float uK, uT, uAb; uniform vec3 uC;
        void main(){ float y = mix(vU.y, 1. - vU.y, uAb); float a = pow(1. - y, 1.6) * (.55 + .45 * sin(vU.x * 40. + uT * 3. - y * 9.));
          gl_FragColor = vec4(uC * a * uK * .9, 1.); }` });
    haz = new THREE.Mesh(geo, mat); haz.renderOrder = 7; scene.add(haz);
  }
  const t0 = c.t0 || 0, dur = c.dur || 1.2, gira = (c.gira === undefined ? 4 : c.gira) * 6.2832 / 60;
  actualizables.push(t => {
    const k = suave5((t - t0) / dur) * claves(c.op, t, 1), p = P(c.u, c.v, c.dy || .12);
    m.position.copy(p); halo.position.copy(p).y -= .02;
    m.rotation.z = (t - t0) * gira; m.scale.setScalar(.6 + .4 * suave((t - t0) / dur));
    m.material.opacity = k * (.85 + .15 * Math.sin(t * 3.1)); halo.material.opacity = k * .55;
    m.visible = halo.visible = k > .01;
    if (haz) { haz.position.copy(p); haz.material.uniforms.uK.value = k; haz.material.uniforms.uT.value = t; haz.visible = k > .01; }
  });
}
// POZO: agua encendida (el Pozo de la Eternidad, un pozo lunar): disco con remolino de luz que late + halo.
// u, v, radio, color, color2, t0, dur, dy
function capaPozo(c) {
  const R = c.radio || 2.5, u = { uK: { value: 0 }, uT: { value: 0 }, uA: { value: new THREE.Color(c.color || '#7f5cff') },
                                  uB: { value: new THREE.Color(c.color2 || '#7fe8ff') } };
  const m = new THREE.Mesh(new THREE.CircleGeometry(R, 96), new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false,
    vertexShader: 'varying vec2 vU; void main(){ vU = uv * 2. - 1.; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `varying vec2 vU; uniform float uK, uT; uniform vec3 uA, uB;
      void main(){ float r = length(vU), a = atan(vU.y, vU.x);
        float rem = .5 + .5 * sin(a * 3. + r * 9. - uT * 2.2) * sin(a * 5. - r * 14. + uT * 1.3);
        vec3 col = mix(uA, uB, rem * (1. - r)) * (1.25 - r * .55) + vec3(1.) * pow(max(0., 1. - r * 1.6), 3.) * .6;
        float borde = smoothstep(1., .9, r);
        gl_FragColor = vec4(col * uK, borde * uK); }` }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = 6; scene.add(m);
  const halo = new THREE.Mesh(new THREE.CircleGeometry(R * 3, 64), new THREE.MeshBasicMaterial({ map: texturaRadial(), transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false, color: new THREE.Color(c.color2 || '#7fe8ff') }));
  halo.rotation.x = -Math.PI / 2; halo.renderOrder = 5; scene.add(halo);
  const luz = new THREE.PointLight(c.color2 || '#7fe8ff', 0, R * 9, 1.6); scene.add(luz);
  actualizables.push(t => {
    const k = suave5((t - (c.t0 || 0)) / (c.dur || 1.2)) * claves(c.op, t, 1), p = P(c.u, c.v, c.dy || .15);
    u.uK.value = k; u.uT.value = t; m.position.copy(p); halo.position.copy(p).y -= .03; halo.material.opacity = k * (.5 + .1 * Math.sin(t * 2));
    luz.position.copy(p).y += R * .8; luz.intensity = k * (c.intensidad || 60);
    m.visible = halo.visible = k > .01;
  });
}
// ====== wow_bandas_9dic K2 (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// JAULA (2-dic, K2 de wow_bandas_9dic: «estuvo encerrado Illidan»): jaula de barrotes de plata lunar de los elfos de la
// noche. Los barrotes SALEN del suelo uno tras otro, en abanico (lo que aún está bajo el papel lo tapa el mapa), suben
// rectos y se curvan hacia dentro en cúpula; luego se cierran el aro del medio y el de arriba. El filo brilla con el
// color de lo que encierra. u, v, radio, alto, barras, color (metal), brillo (color del filo), intensidad (claves del
// filo), t0, dur, op (claves), dy
function capaJaula(c) {
  const R = c.radio || 1.5, A = c.alto || 2.6, N = c.barras || 14, g = new THREE.Group(); scene.add(g);
  // transparent desde el principio: three r160 compila el shader con «#define OPAQUE» (alfa = 1) si el material se dibuja
  // opaco la primera vez, y cambiar `transparent` después no recompila → el desvanecido por `op` no se vería (saltaría)
  const mat = new THREE.MeshStandardMaterial({ color: c.color || '#b4bad6', metalness: .35, roughness: .42, transparent: true,
    emissive: new THREE.Color(c.brillo || '#5dff8a'), emissiveIntensity: .3 });
  const barras = [];
  for (let i = 0; i < N; i++) {
    const a = i / N * 6.2832, cx = Math.cos(a), cz = Math.sin(a);
    const curva = new THREE.CatmullRomCurve3([new THREE.Vector3(cx * R, -.05, cz * R), new THREE.Vector3(cx * R * 1.05, A * .5, cz * R * 1.05),
      new THREE.Vector3(cx * R * .82, A * .86, cz * R * .82), new THREE.Vector3(cx * R * .2, A, cz * R * .2)]);
    const m = new THREE.Mesh(new THREE.TubeGeometry(curva, 28, R * .05, 6), mat); m.castShadow = true; g.add(m); barras.push(m);
  }
  const aro = (r, grueso, y) => { const m = new THREE.Mesh(new THREE.TorusGeometry(r, grueso, 8, 56), mat);
    m.rotation.x = Math.PI / 2; m.position.y = y; m.castShadow = true; g.add(m); return m; };
  const aroB = aro(R * 1.04, R * .08, .04), aroM = aro(R * 1.06, R * .04, A * .5), aroA = aro(R * .22, R * .07, A);
  actualizables.push(t => {
    const t0 = c.t0 || 0, dur = c.dur || 1, op = claves(c.op, t, 1);
    g.visible = t >= t0 && op > .01; if (!g.visible) return;
    g.position.copy(P(c.u, c.v, claves(c.dy, t, 0)));
    barras.forEach((m, i) => {
      const k = suave5((t - t0 - i / N * dur * .55) / (dur * .45));
      m.visible = k > .01; m.position.y = -(1 - k) * A * 1.08;
    });
    const kB = suave((t - t0) / (dur * .3)), kM = suave5((t - t0 - dur * .6) / (dur * .3)), kA = suave5((t - t0 - dur * .8) / (dur * .3));
    [[aroB, kB], [aroM, kM], [aroA, kA]].forEach(([m, k]) => { m.visible = k > .01; m.scale.setScalar(Math.max(k, .01)); });
    mat.emissiveIntensity = claves(c.intensidad, t, .3) * (.88 + .12 * Math.sin(t * 3.3));
    mat.opacity = op; mat.depthWrite = op > .5;
  });
}
// GOTA (2-dic, K2: «por crear un nuevo Pozo de la Eternidad»): una gota de luz cae del cielo sobre u, v, acelerando, con
// una estela que se alarga, y se apaga al tocar el suelo (el agua del Pozo antiguo vertida en el lago de la cima; el
// chapoteo es una capa «nova» en t0 + dur). u, v, alto (de dónde cae), t0, dur, color, tam
function capaGota(c) {
  const col = new THREE.Color(c.color || '#a8f2ff'), tam = c.tam || .9, A = c.alto || 9;
  const nucleo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,255,255,1)', 'rgba(150,235,255,0)'), color: col,
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  const geo = new THREE.CylinderGeometry(.03, .22, 1, 12, 1, true); geo.translate(0, .5, 0);      // ancha en la gota, fina arriba
  const estela = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, transparent: true, blending: THREE.AdditiveBlending,
    depthWrite: false, side: THREE.DoubleSide }));
  nucleo.renderOrder = estela.renderOrder = 9; scene.add(nucleo, estela);
  actualizables.push(t => {
    const t0 = c.t0 || 0, dur = c.dur || .65, x = (t - t0) / dur, vis = x >= 0 && x <= 1;
    nucleo.visible = estela.visible = vis; if (!vis) return;
    const base = P(c.u, c.v, 0), y = base.y + .25 + A * (1 - x * x), entra = Math.min(1, x * 5);
    nucleo.position.set(base.x, y, base.z); nucleo.scale.setScalar(tam * (1.6 + .25 * Math.sin(t * 40)));
    nucleo.material.opacity = entra;
    estela.position.set(base.x, y, base.z); estela.scale.set(tam, .4 + A * .45 * x, tam); estela.material.opacity = .5 * entra;
  });
}

// ÁRBOL DEL MUNDO (Nordrassil): tronco retorcido que sube y copa enorme en capas; crece entre `crecer` [t0, t1].
// u, v, alto (unidades), color, colorTronco, semilla, brillo (halo dorado en la copa)
function capaArbolMundo(c) {
  const r = rnd(c.semilla || 5), A = c.alto || 22, g = new THREE.Group(); scene.add(g);
  const mt = new THREE.MeshLambertMaterial({ color: c.colorTronco || '#5b4330', flatShading: true });
  const mc = new THREE.MeshLambertMaterial({ color: c.color || '#4f7d3a', flatShading: true });
  // tronco: tubo por una curva que se retuerce; raíces = tubos cortos que bajan en abanico
  const curva = new THREE.CatmullRomCurve3([0, .25, .5, .75, 1].map(k => new THREE.Vector3(Math.sin(k * 4.5) * A * .04, k * A * .72, Math.cos(k * 3.7) * A * .03)));
  const tronco = new THREE.Mesh(new THREE.TubeGeometry(curva, 40, A * .07, 10), mt); tronco.castShadow = true; g.add(tronco);
  const ensan = new THREE.Mesh(new THREE.CylinderGeometry(A * .07, A * .16, A * .14, 12), mt); ensan.position.y = A * .07; ensan.castShadow = true; g.add(ensan);
  for (let i = 0; i < 7; i++) {
    const a = i / 7 * 6.28 + r(), L = A * (.18 + r() * .1);
    const raiz = new THREE.CatmullRomCurve3([new THREE.Vector3(0, A * .06, 0), new THREE.Vector3(Math.cos(a) * L * .5, A * .03, Math.sin(a) * L * .5),
                                              new THREE.Vector3(Math.cos(a) * L, -A * .01, Math.sin(a) * L)]);
    const m = new THREE.Mesh(new THREE.TubeGeometry(raiz, 12, A * .025, 6), mt); m.castShadow = true; g.add(m);
  }
  const copas = [];
  for (let i = 0; i < 26; i++) {                      // copa: racimos de esferas en tres pisos, la de arriba más ancha
    const piso = i % 3, a = r() * 6.28, rad = A * (.12 + piso * .07) * (.4 + r() * .6), y = A * (.62 + piso * .1 + r() * .06);
    const s = A * (.09 + r() * .07) * (1.2 - piso * .15);
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), mc); m.castShadow = true; m.receiveShadow = true;
    m.position.set(Math.cos(a) * rad, y, Math.sin(a) * rad); m.userData.s0 = [s * 1.3, s * .8, s * 1.3]; g.add(m); copas.push([m, r()]);
  }
  let halo = null;
  if (c.brillo !== false) { halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(), color: c.brillo || '#ffe9a8',
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); halo.scale.setScalar(A * 1.4); halo.position.y = A * .8; g.add(halo); }
  const [t0, t1] = c.crecer || [0, 1];
  actualizables.push(t => {
    const k = suave((t - t0) / Math.max(t1 - t0, .1)), op = claves(c.op, t, 1);
    g.position.copy(P(c.u, c.v, -.2)); g.visible = k > .002 && op > .01;
    tronco.scale.set(.5 + .5 * k, Math.max(k, .01), .5 + .5 * k); ensan.scale.setScalar(Math.max(k, .01));
    copas.forEach(([m, q]) => { const kk = suave5((k - .45 - q * .3) / .25); m.visible = kk > .01;
      const s0 = m.userData.s0; m.scale.set(s0[0] * kk, s0[1] * kk, s0[2] * kk); });
    if (halo) halo.material.opacity = suave((k - .7) / .3) * .45 * op;
  });
}
// ALIENTO: cono de fuego desde `de` [u, v] hacia `a` [u, v] (lo que tiene enfrente), con `barrido` (grados a cada lado que
// recorre), t0, dur, largo (unidades; por defecto la distancia), ancho (grados), dy, color
function capaAliento(c) {
  const u = { uK: { value: 0 }, uT: { value: 0 }, uC: { value: new THREE.Color(c.color || '#ff7a1a') } };
  const L = 1, geo = new THREE.ConeGeometry(1, L, 48, 24, true); geo.translate(0, -L / 2, 0); geo.rotateX(-Math.PI / 2);   // punta en el origen, abre hacia +Z
  const m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `varying vec2 vU; uniform float uK, uT; uniform vec3 uC;
      float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
      float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      void main(){ float d = vU.y;                                   // 0 = punta (boca), 1 = lejos
        float f = n(vec2(vU.x * 18., d * 6. - uT * 7.)) * .6 + n(vec2(vU.x * 41., d * 13. - uT * 11.)) * .4;
        float a = smoothstep(0., .08, d) * (1. - smoothstep(.75, 1., d)) * (.35 + f * .9);
        vec3 col = mix(vec3(1., .95, .7), uC, smoothstep(.0, .5, d)) * mix(1., .4, d);
        gl_FragColor = vec4(col * a * uK * 1.4, 1.); }` }));
  m.renderOrder = 8; scene.add(m);
  const luz = new THREE.PointLight(c.color || '#ff7a1a', 0, 40, 1.5); scene.add(luz);
  actualizables.push(t => {
    const t0 = c.t0 || 0, dur = c.dur || 2.5, x = (t - t0) / dur, k = suave(x / .15) * (1 - suave((x - .82) / .18));
    m.visible = k > .01 && x < 1.05; u.uK.value = Math.max(k, 0); u.uT.value = t;
    const A = P(c.de[0], c.de[1], c.dy || 1.2), B = P(c.a[0], c.a[1], (c.dy || 1.2) * .3);
    const largo = c.largo || A.distanceTo(B), ang = Math.atan2(B.x - A.x, B.z - A.z) + ((c.barrido || 0) * Math.PI / 180) * Math.sin(clamp(x) * Math.PI * 2 - Math.PI / 2);
    const ab = Math.tan(((c.ancho || 22) / 2) * Math.PI / 180) * largo;
    m.position.copy(A); m.rotation.set(0, ang, 0); m.scale.set(ab, ab * .6, largo * suave(x / .2));
    luz.position.copy(A).add(new THREE.Vector3(Math.sin(ang), 0, Math.cos(ang)).multiplyScalar(largo * .4)); luz.intensity = k * (c.intensidad || 90);
  });
}

// HUEVOS: nidada de huevos de dragón (negros con vetas) que tiemblan y se ABREN en `abre` (s), cada uno un poco después
// del anterior: las dos mitades caen hacia los lados y suelta un destello. puntos [[u, v], …], tam, color, vetas, abre, cada
function capaHuevos(c) {
  const r = rnd(c.semilla || 9), tam = c.tam || .8, huevos = [];
  const mat = new THREE.MeshStandardMaterial({ color: c.color || '#2a1f2e', roughness: .35, metalness: .1, emissive: new THREE.Color(c.vetas || '#ff5a1a'), emissiveIntensity: 0 });
  const mitad = (arriba) => { const g = new THREE.SphereGeometry(1, 20, 12, 0, 6.2832, arriba ? 0 : Math.PI / 2, Math.PI / 2); g.scale(.72, 1, .72); return g; };
  for (const [u, v] of c.puntos) {
    const a = new THREE.Mesh(mitad(true), mat.clone()), b = new THREE.Mesh(mitad(false), a.material);
    a.castShadow = b.castShadow = true; const g = new THREE.Group(); g.add(a, b); scene.add(g);
    const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(), color: c.vetas || '#ff9a4a', transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    scene.add(fl); huevos.push({ u, v, g, a, b, fl, s: tam * (.8 + r() * .4), gi: r() * 6.28, d: r() });
  }
  actualizables.push(t => {
    huevos.forEach((h, i) => {
      const te = (c.abre ?? 1e9) + i * (c.cada ?? .12) + h.d * .1, x = t - te, op = claves(c.op, t, 1);
      h.g.position.copy(P(h.u, h.v, h.s * .95)); h.g.scale.setScalar(h.s); h.g.visible = op > .01;
      const tiembla = x > -1.2 && x < 0 ? Math.sin(t * 60 + i) * .12 * (1 + x / 1.2) : 0;
      h.g.rotation.set(tiembla, h.gi, tiembla * .7);
      h.a.material.emissiveIntensity = clamp(1 + x / 1.2) * 1.4 * (x < .4 ? 1 : 0);
      const k = suave(x / .5);
      h.a.position.set(0, k * .5, 0); h.a.rotation.set(0, 0, k * 1.1); h.b.rotation.set(0, 0, -k * .5); h.b.position.set(-k * .25, 0, 0);
      h.fl.position.copy(h.g.position); h.fl.scale.setScalar(h.s * 4); h.fl.material.opacity = x > 0 && x < .6 ? Math.sin(x / .6 * Math.PI) * .9 : 0;
      h.fl.visible = h.fl.material.opacity > .01;
    });
  });
}
// NOVA: anillo de fuego que sale de un punto y se abre (la «nova de fuego» de un guardia); se repite cada `cada` s.
// u, v, radio, t0, t1, cada, color, dy
function capaNova(c) {
  const u = { uK: { value: 0 }, uX: { value: 0 }, uC: { value: new THREE.Color(c.color || '#ff6a1a') } };
  const R = c.radio || 4;
  const m = new THREE.Mesh(new THREE.CircleGeometry(R, 72), new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending,
    vertexShader: 'varying vec2 vU; void main(){ vU = uv * 2. - 1.; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `varying vec2 vU; uniform float uK, uX; uniform vec3 uC;
      void main(){ float r = length(vU), a = atan(vU.y, vU.x);
        float anillo = exp(-pow((r - uX) / (.07 + .06 * uX), 2.)) * (.7 + .3 * sin(a * 23. + uX * 20.));
        float centro = exp(-r * r * 30.) * (1. - uX);
        gl_FragColor = vec4(mix(vec3(1., .9, .6), uC, uX) * (anillo + centro) * uK * (1. - uX * .6), 1.); }` }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = 7; scene.add(m);
  const luz = new THREE.PointLight(c.color || '#ff6a1a', 0, R * 4, 1.6); scene.add(luz);
  actualizables.push(t => {
    const t0 = c.t0 || 0, t1 = c.t1 ?? 1e9, cada = c.cada || 1.6, x = ((t - t0) % cada) / Math.min(cada, 1.1);
    const vivo = t >= t0 && t <= t1 && x <= 1;
    m.visible = vivo; u.uX.value = clamp(x); u.uK.value = vivo ? 1 - suave((x - .7) / .3) : 0;
    m.position.copy(P(c.u, c.v, c.dy || .15)); luz.position.copy(m.position).y += 1.5; luz.intensity = vivo ? (1 - x) * (c.intensidad || 50) : 0;
  });
}

// HUELLAS (2-dic-2026, videos/_atlas_tamriel: «si caminas siete mil pasos desde Alto Hrothgar… terminas en Carrera
// Blanca»): pisadas de bota, izquierda y derecha, que aparecen por la ruta a paso CONSTANTE de t0 a t0 + dur (así un
// contador 2D puede ir con ellas). ruta [[u, v]], t0, dur (2), paso (.9 unidades entre pisadas), tam (.55), lado (.22:
// separación de los pies), color ('#2a1a0e'), op (claves), dy (.06), fresca (.5 s: la pisada nueva entra grande y oscura).
function capaHuellas(c) {
  const paso = c.paso || .9, tam = c.tam || .55, lado = c.lado ?? .22;
  const { pts, total } = polilinea(c.ruta, .2);
  const cv = document.createElement('canvas'); cv.width = 64; cv.height = 128;
  const g = cv.getContext('2d'); g.fillStyle = '#fff';
  g.beginPath(); g.ellipse(32, 44, 19, 36, 0, 0, Math.PI * 2); g.fill();          // planta
  g.beginPath(); g.ellipse(32, 106, 14, 17, 0, 0, Math.PI * 2); g.fill();         // tacón
  const tex = new THREE.CanvasTexture(cv);
  const geo = new THREE.PlaneGeometry(tam * .5, tam); geo.rotateX(-Math.PI / 2);  // la punta mira a −Z
  const huellas = [];
  let i = 0;
  for (let d = paso * .5; d < total; d += paso, i++) {
    const a = muestra(pts, d), b = muestra(pts, Math.min(d + .3, total));
    const ang = Math.atan2((b[0] - a[0]) * MAPA, (b[1] - a[1]) * D), s = i % 2 ? 1 : -1;
    const mat = new THREE.MeshBasicMaterial({ color: c.color || '#2a1a0e', alphaMap: tex, transparent: true, depthWrite: false });
    const m = new THREE.Mesh(geo, mat); m.renderOrder = 6; m.visible = false; scene.add(m);
    huellas.push({ m, d, u: a[0] + Math.cos(ang) * lado * s / MAPA, v: a[1] - Math.sin(ang) * lado * s / D, ang });
  }
  const t0 = c.t0 || 0, dur = c.dur || 2, fresca = c.fresca || .5, vel = total / dur;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), hasta = total * clamp((t - t0) / dur);
    for (const h of huellas) {
      const vis = h.d <= hasta && t >= t0 && op > .01;
      h.m.visible = vis; if (!vis) continue;
      const k = suave((hasta - h.d) / vel / fresca);
      h.m.position.copy(P(h.u, h.v, c.dy ?? .06)); h.m.rotation.set(0, h.ang + Math.PI, 0);
      h.m.scale.setScalar(1.25 - .25 * k); h.m.material.opacity = op * (.95 - .3 * k);
    }
  });
}
// MIRADA (2-dic-2026, videos/_atlas_tamriel: «desde su cumbre se alcanzan a ver Soledad, Ventalia…»): rayo de luz recto y
// fino que sale de un punto alto y llega a otro, con un destello donde toca. de [u, v], a [u, v], dyDe (6), dyA (.6), t0,
// dur (.8), t1 (se apaga desde ahí en .4 s), color ('#fff2c8'), ancho (.12), op (claves).
function capaMirada(c) {
  const geo = new THREE.CylinderGeometry(1, 1, 1, 6, 1, true); geo.translate(0, .5, 0); geo.rotateX(Math.PI / 2);   // a lo largo de +Z
  const mk = o => { const q = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: c.color || '#fff2c8', transparent: true,
    depthWrite: false, blending: THREE.AdditiveBlending, opacity: o })); scene.add(q); return q; };
  const m = mk(.9), hal = mk(.25); m.renderOrder = 8; hal.renderOrder = 7;
  // `chispa`: false = sin destello donde toca; [interior, borde] = sus colores (13-dic: el rayo verde de la necrópolis)
  const ch = Array.isArray(c.chispa) ? c.chispa : ['rgba(255,244,210,1)', 'rgba(255,220,150,0)'];
  const chispa = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(ch[0], ch[1]),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  chispa.renderOrder = 9; scene.add(chispa);
  const t0 = c.t0 || 0, dur = c.dur || .8, an = c.ancho || .12;
  // 13-dic (_ref_forsaken, 4.ª ronda): `nucleo` (color del hilo caliente del centro), `particulas` (n chispas que bajan
  // girando pegadas al rayo; número o {n, color, radio, vel, tam}) y `anillos` (n ondas que bajan por el rayo).
  let nuc = null;
  if (c.nucleo) { nuc = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: c.nucleo, transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending })); nuc.renderOrder = 9; scene.add(nuc); }
  const PC = typeof c.particulas === 'number' ? { n: c.particulas } : (c.particulas || null), parts = [], rr = rnd(c.semilla || 77);
  if (PC) {
    const mp = texturaRadial(PC.color || 'rgba(215,255,190,1)', 'rgba(110,255,70,0)');
    for (let i = 0; i < (PC.n || 90); i++) {
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: mp, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
      sp.renderOrder = 10; scene.add(sp);
      parts.push({ sp, s0: rr(), a: rr() * 6.28, r: (.35 + rr() * 1.1) * (PC.radio || 1), v: (.18 + rr() * .3) * (PC.vel || 1),
        w: (rr() < .5 ? -1 : 1) * (1.5 + rr() * 2.5), f: rr() * 6.28, z: (.5 + rr() * .9) * (PC.tam || 1), sube: rr() < .3 });
    }
  }
  const ans = [];
  for (let i = 0; i < (c.anillos || 0); i++) {
    const q = new THREE.Mesh(new THREE.RingGeometry(.7, 1, 48), new THREE.MeshBasicMaterial({ color: c.color || '#fff2c8', transparent: true,
      depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide })); q.renderOrder = 8; scene.add(q); ans.push(q);
  }
  const _d = new THREE.Vector3(), _u = new THREE.Vector3(), _w = new THREE.Vector3(), _p = new THREE.Vector3();
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (c.t1 !== undefined ? 1 - suave((t - c.t1) / .4) : 1), k = suave((t - t0) / dur);
    const vis = k > .001 && op > .01;
    m.visible = hal.visible = vis; chispa.visible = vis && c.chispa !== false;
    if (!vis) { if (nuc) nuc.visible = false; parts.forEach(x => { x.sp.visible = false; }); ans.forEach(q => { q.visible = false; }); return; }
    const A = P(c.de[0], c.de[1], c.dyDe ?? 6), B = A.clone().lerp(P(c.a[0], c.a[1], c.dyA ?? .6), k), L = A.distanceTo(B) || .01;
    for (const [q, w, o] of [[m, an, .9], [hal, an * 3.5, .25]]) { q.position.copy(A); q.lookAt(B); q.scale.set(w, w, L); q.material.opacity = op * o; }
    chispa.position.copy(B); chispa.scale.setScalar((c.chispaTam || 1.6) * (1 + .19 * Math.sin(t * 9)) * (k > .98 ? 1.4 : 1)); chispa.material.opacity = op;
    if (nuc) { nuc.visible = true; nuc.position.copy(A); nuc.lookAt(B); nuc.scale.set(an * .3, an * .3, L); nuc.material.opacity = op * (.85 + .15 * Math.sin(t * 13)); }
    if (!parts.length && !ans.length) return;
    _d.subVectors(B, A).normalize(); _u.set(1, 0, 0).cross(_d); if (_u.lengthSq() < .01) _u.set(0, 0, 1).cross(_d); _u.normalize(); _w.crossVectors(_d, _u);
    const b0 = t - t0;
    for (const x of parts) {
      let s1 = (x.s0 + b0 * x.v) % 1; if (x.sube) s1 = 1 - s1;
      const vis1 = s1 < k; x.sp.visible = vis1; if (!vis1) continue;
      const a = x.a + b0 * x.w, r = an * x.r * (1 + .7 * s1 * s1);                 // se abren al llegar abajo
      _p.copy(A).lerp(B, s1).addScaledVector(_u, Math.cos(a) * r).addScaledVector(_w, Math.sin(a) * r);
      x.sp.position.copy(_p); const tw = .55 + .45 * Math.sin(t * 7 + x.f);
      x.sp.scale.setScalar(an * .42 * x.z * (.6 + .4 * tw)); x.sp.material.opacity = op * tw * Math.min(1, s1 * 8, (1 - s1) * 6 + .2);
    }
    ans.forEach((q, i) => { const s1 = ((b0 * .55 + i / ans.length) % 1); q.visible = s1 < k;
      q.position.copy(A).lerp(B, s1); q.lookAt(_p.copy(q.position).add(_d)); q.scale.setScalar(an * (1.6 + 1.4 * s1));
      q.material.opacity = op * .45 * Math.sin(Math.PI * s1); });
  });
}
// VENTISCA (2-dic-2026, videos/_atlas_tamriel: «tras una ventisca que solo se abre con la Voz»): remolino de copos que gira
// alrededor de un punto y, en `abre`, se aparta hacia afuera y se aclara (Cielo Despejado). u, v, radio (5), alto (6),
// n (900), tam (.28), t0, abre, vel (1.4), color ('#eef4ff'), op (claves), semilla.
function capaVentisca(c) {
  const r = rnd(c.semilla || 9), n = c.n || 900, R = c.radio || 5, Hh = c.alto || 6, pos = new Float32Array(n * 3), dat = [];
  for (let i = 0; i < n; i++) dat.push([r() * 6.283, Math.sqrt(.15 + .85 * r()), r(), .6 + r() * .8]);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({ color: c.color || '#eef4ff', size: c.tam || .28, map: texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)'),
    transparent: true, depthWrite: false, sizeAttenuation: true });
  const nube = new THREE.Points(g, mat); nube.renderOrder = 9; nube.frustumCulled = false; scene.add(nube);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), ent = suave((t - (c.t0 || 0)) / .8), ka = c.abre !== undefined ? suave((t - c.abre) / 1.2) : 0;
    nube.visible = op * ent * (1 - ka * .9) > .01; if (!nube.visible) return;
    const C = P(c.u, c.v, 0);
    for (let i = 0; i < n; i++) {
      const [a0, rr, hh, vv] = dat[i], a = a0 + t * (c.vel || 1.4) * vv / (.4 + rr), rad = R * rr * (1 + ka * 1.8);
      pos[i * 3] = C.x + Math.cos(a) * rad; pos[i * 3 + 1] = C.y + .3 + hh * Hh * (1 - ka * .3) + Math.sin(a * 3 + i) * .15; pos[i * 3 + 2] = C.z + Math.sin(a) * rad;
    }
    g.attributes.position.needsUpdate = true; mat.opacity = op * ent * (1 - ka * .9);
  });
}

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

// ÁRBOLES Y UTILERÍA DEL JUEGO (8-dic-2026, regla del usuario: «los árboles y objetos de las escenas 3D tienen que ser del
// mismo juego»). Igual que `arboles` (poligono, huecos, n, crecer, op, semilla) pero cada ejemplar es un modelo REAL de
// wow.export: `modelos` = lista de GLB (la arma `biblioteca.py` por bioma: python nucleo/atlas3d/biblioteca.py bioma ungoro);
// cada uno se instancia (InstancedMesh por malla) y se normaliza a `alto` unidades (± 30 %); `pesos` reparte cuántos de cada uno;
// `puntos` = [[u, v, alto?, giro?]…] los pone a mano en vez de sembrarlos. Sombra de cada ejemplar; respeta el alfa del juego.
async function capaArbolesJuego(c) {
  const r = rnd(c.semilla || 7), pos = [];
  if (c.puntos) c.puntos.forEach(([u, v, a, g]) => pos.push([u, v, r(), a ? a / (c.alto || 2.6) : .8 + r() * .5, g !== undefined ? g * Math.PI / 180 : r() * 6.28]));
  else {
    const n = c.n || 120;
    const [u0, v0, u1, v1] = c.poligono.reduce((b, [u, v]) => [Math.min(b[0], u), Math.min(b[1], v), Math.max(b[2], u), Math.max(b[3], v)], [1, 1, 0, 0]);
    let intentos = 0;
    while (pos.length < n && intentos++ < n * 40) {
      const u = u0 + r() * (u1 - u0), v = v0 + r() * (v1 - v0);
      if (!dentro(c.poligono, u, v)) continue;
      if (c.huecos && c.huecos.some(h => dentro(h, u, v))) continue;
      pos.push([u, v, r(), .7 + r() * .6, r() * 6.28]);
    }
  }
  const lista = c.modelos, pesos = c.pesos || lista.map(() => 1), suma = pesos.reduce((a, b) => a + b, 0);
  const elige = x => { let acc = 0; for (let i = 0; i < lista.length; i++) { acc += pesos[i] / suma; if (x < acc) return i; } return lista.length - 1; };
  const quien = pos.map(() => elige(r()));
  const altoU = c.alto || 2.6, M4 = new THREE.Matrix4(), S = new THREE.Vector3(), Qt = new THREE.Quaternion(), Y = new THREE.Vector3(0, 1, 0);
  const grupos = [];                                  // [{im (InstancedMesh), base (matriz de la malla normalizada), idx[]}]
  for (let k = 0; k < lista.length; k++) {
    const idx = quien.map((q, i) => q === k ? i : -1).filter(i => i >= 0);
    if (!idx.length) continue;
    if (!cacheGltf[lista[k]]) cacheGltf[lista[k]] = new GLTFLoader().loadAsync(lista[k]);
    const g = await cacheGltf[lista[k]];
    g.scene.updateMatrixWorld(true);
    const caja = new THREE.Box3().setFromObject(g.scene), tam = new THREE.Vector3(); caja.getSize(tam);
    // medida 'alto' (por defecto: árboles, rocas) o 'mayor' (lo plano: huellas, charcos, tablones; si no, sale gigante)
    const alto0 = (c.medida === 'mayor' ? Math.max(tam.x, tam.y, tam.z) : tam.y) || 1;
    const cx = (caja.min.x + caja.max.x) / 2, cz = (caja.min.z + caja.max.z) / 2;
    // normaliza: centro de la planta en 0, pie en y=0, medida 1
    const norm = new THREE.Matrix4().makeScale(1 / alto0, 1 / alto0, 1 / alto0).multiply(new THREE.Matrix4().makeTranslation(-cx, -caja.min.y, -cz));
    g.scene.traverse(o => {
      if (!o.isMesh) return;
      const ms = (Array.isArray(o.material) ? o.material : [o.material]).map(m => { const x = m.clone(); if (x.map) x.map.colorSpace = THREE.SRGBColorSpace; modoJuego(x);
        if (x.map && x.alphaTest === 0 && x.transparent) { x.alphaTest = .5; x.transparent = false; x.side = THREE.DoubleSide; } return x; });
      const im = new THREE.InstancedMesh(o.geometry, Array.isArray(o.material) ? ms : ms[0], idx.length);
      im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false;
      const mm = ms.find(m => m.map && m.alphaTest > 0);
      if (mm) im.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: mm.map, alphaTest: mm.alphaTest });
      scene.add(im);
      grupos.push({ im, base: norm.clone().multiply(o.matrixWorld), idx });
    });
  }
  const [t0, t1] = c.crecer || [0, 0], T = new THREE.Matrix4();
  actualizables.push(t => {
    const salida = claves(c.op, t, 1);
    for (const gr of grupos) {
      gr.idx.forEach((i, j) => {
        const q = pos[i];
        const k = t1 > t0 ? suave5((t - t0 - q[2] * (t1 - t0) * .75) / Math.max((t1 - t0) * .25, .2)) : 1;
        const s = Math.max(1e-3, k * q[3] * altoU * salida);
        Qt.setFromAxisAngle(Y, q[4]); S.set(s, s, s);
        M4.compose(P(q[0], q[1]), Qt, S); T.multiplyMatrices(M4, gr.base); gr.im.setMatrixAt(j, T);
      });
      gr.im.instanceMatrix.needsUpdate = true; gr.im.visible = salida > .01;
    }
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
  // `sinSotano` (unidades del modelo): quita las mallas que quedan ENTERAS por debajo de esa altura (el WMO de Lordaeron trae
  // Entrañas debajo: sin esto la ciudad se apoya en su sótano y flota ~2 u sobre el suelo). `nivel` = la altura del modelo
  // que va al ras del suelo (por defecto, su punto más bajo). 13-dic-2026, estudio _ref_forsaken.
  if (c.sinSotano != null) {
    const fuera = [];
    obj.updateMatrixWorld(true);
    obj.traverse(o => { if (o.isMesh && new THREE.Box3().setFromObject(o).max.y < c.sinSotano) fuera.push(o); });
    for (const o of fuera) o.parent && o.parent.remove(o);
  }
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
      // SOLO SOMBRA (2-dic): el modelo no se ve, pero su sombra cruza el mapa (un dragón que pasa por encima de la cámara)
      if (c.soloSombra) (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => { m.colorWrite = false; m.depthWrite = false; });
      if (c.brillo) ms.forEach(m => { if (m.emissive) { m.emissive = new THREE.Color(c.brillo); m.emissiveIntensity = c.brilloK || .35; } });
    }
  });
  const raiz = new THREE.Group(); raiz.add(obj); obj.scale.setScalar(esc); if (c.estiraY) obj.scale.y *= c.estiraY; /* estiraY (13-dic): exagera la altura de un WMO chato */ obj.position.y = -(c.nivel ?? caja.min.y) * esc * (c.estiraY || 1) + (c.hunde ? -c.hunde : 0);
  if (c.ancho || c.centrar) { obj.position.x = -(caja.min.x + caja.max.x) / 2 * esc; obj.position.z = -(caja.min.z + caja.max.z) / 2 * esc; }
  const altoFinal = c.ancho ? alto0 * esc : (c.alto || alto0 * esc);
  scene.add(raiz);
  const mixer = new THREE.AnimationMixer(obj);
  let clip = null;
  const buscaClip = busca => typeof busca === 'number' ? g.animations[busca] :
    (g.animations.find(a => a.name.toLowerCase() === String(busca).toLowerCase()) ||
     g.animations.find(a => a.name.toLowerCase().includes(String(busca).toLowerCase())) || g.animations[0]);
  // SECUENCIA DE ANIMACIONES (8-dic, peleas): `anims: [[t, 'Attack1H', vel?, bucle?], …]` (t absoluto de la toma).
  // Cada tramo arranca su clip desde 0 en su t; bucle=false se queda en el último cuadro (Death). Cruce de `fundido` s.
  let sec = null;
  if (g.animations.length && c.anims) {
    sec = c.anims.map(([ta, nom, vel, bucle]) => { const cl = buscaClip(nom);
      return { ta, cl, ac: null, vel: vel || 1, bucle: bucle ?? !/death|dead|muer/i.test(cl.name) }; });
    // la misma animación en dos tramos comparte acción: se usa una acción por tramo con clips clonados
    sec.forEach((s, i) => { s.ac = mixer.clipAction(s.cl.clone()); s.ac.play(); s.ac.setEffectiveWeight(0); });
  } else if (g.animations.length) {
    clip = buscaClip(c.anim ?? 0);
    mixer.clipAction(clip).play();
  }
  // GOLPES (8-dic): `golpes: [t, …]` = el modelo recibe un golpe: destello rojo-blanco y retroceso corto
  const golpeK = t => { if (!c.golpes) return 0; let k = 0;
    for (const tg of c.golpes) { const d = t - tg; if (d >= 0 && d < .35) k = Math.max(k, 1 - d / .35); } return k; };
  if (c.golpes) obj.traverse(o => { if (o.isMesh) (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => {
    if (!m.emissive) m.emissive = new THREE.Color(0); m.userData.emi0 = m.emissive.clone(); m.userData.emiK0 = m.emissiveIntensity ?? 1; }); });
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
    if (sec) {
      let i = -1; sec.forEach((s, j) => { if (t >= s.ta) i = j; });
      if (i < 0) i = 0;
      const fundido = c.fundido ?? .18, w = i > 0 ? clamp((t - sec[i].ta) / fundido) : 1;
      sec.forEach((s, j) => {
        const peso = j === i ? w : j === i - 1 ? 1 - w : 0;
        s.ac.setEffectiveWeight(peso);
        const dur = Math.max(s.cl.duration, .01), lt = Math.max(0, t - s.ta) * s.vel;
        s.ac.time = s.bucle ? lt % dur : Math.min(lt, dur - .001);
      });
      mixer.update(0);
    }
    const gk = golpeK(t);
    if (c.golpes) {
      obj.traverse(o => { if (o.isMesh) (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => {
        if (!m.userData.emi0) return;
        m.emissive.copy(m.userData.emi0).lerp(new THREE.Color(c.golpeColor || '#ff5a3c'), gk);
        m.emissiveIntensity = m.userData.emiK0 + gk * 1.2; }); });
      // retroceso: se empuja hacia atrás de su frente (el modelo mira a +X local)
      const atras = new THREE.Vector3(-1, 0, 0).applyAxisAngle(new THREE.Vector3(0, 1, 0), raiz.rotation.y);
      raiz.position.addScaledVector(atras, gk * gk * altoFinal * .12);
    }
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
  E._mundoObj = obj; E._mundoTerreno = terreno;                                          // para anclar fuego a los tejados (raycast)
  if (c.relieve !== undefined) actualizables.push(t => {        // el mundo crece desde plano (paso del mapa de papel al mundo)
    const k = Math.max(claves(c.relieve, t, 1), .002);
    obj.scale.y = escY * k; obj.position.y = baseY * k + (c.revela ? .03 : 0); escRelieve = hmax * k;
  });
  // REVELA (INMERSIÓN, 7-dic-2026; docs/atlas3d_capas.md §«inmersion»): `revela:{centro:[u,v], radio:[[t,r],…] (en fracciones de
  // ancho de mapa), borde:.04, brillo:[[t,k]]}` → el mundo SOLO existe dentro del círculo (el resto se descarta y se ve el papel) y
  // el borde del círculo es una brasa que se quema hacia afuera (anillo emisivo naranja con ruido). Sin `revela`, nada cambia.
  if (c.revela) {
    const R = c.revela, uR = { c: { value: new THREE.Vector2((R.centro[0] - .5) * MAPA, (R.centro[1] - .5) * D) }, r: { value: 0 },
      b: { value: (R.borde ?? .04) * MAPA }, k: { value: 1 } };
    E._revela = R;
    const vs = 'varying vec3 vRevW;\n', fs = ['varying vec3 vRevW; uniform vec2 uRevC; uniform float uRevR, uRevB, uRevK;',
      'float rvH(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }',
      'float rvN(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);',
      '  return mix(mix(rvH(i), rvH(i + vec2(1., 0.)), f.x), mix(rvH(i + vec2(0., 1.)), rvH(i + vec2(1., 1.)), f.x), f.y); }', ''].join('\n');
    mats.forEach(m => {
      m.onBeforeCompile = sh => {
        sh.uniforms.uRevC = uR.c; sh.uniforms.uRevR = uR.r; sh.uniforms.uRevB = uR.b; sh.uniforms.uRevK = uR.k;
        sh.vertexShader = vs + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n  vRevW = (modelMatrix * vec4(transformed, 1.0)).xyz;');
        sh.fragmentShader = fs + sh.fragmentShader
          .replace('void main() {', 'void main() {\n  float rvD = length(vRevW.xz - uRevC);\n  float rvL = uRevR * (1. + .10 * (rvN(vRevW.xz * .9) - .5) + .05 * (rvN(vRevW.xz * 3.1) - .5));\n  if (rvD > rvL) discard;')
          .replace('#include <dithering_fragment>', ['#include <dithering_fragment>',
            '  { float rv = smoothstep(rvL - uRevB, rvL, rvD) * step(rvD, rvL); float asc = rv * (.55 + .45 * rvN(vRevW.xz * 5.));',
            '    gl_FragColor.rgb = mix(gl_FragColor.rgb, gl_FragColor.rgb * vec3(.25, .12, .07), smoothstep(.0, .7, rv));',
            '    gl_FragColor.rgb += mix(vec3(1., .22, .02), vec3(1., .85, .45), pow(rv, 4.)) * asc * asc * 1.5 * uRevK; }'].join('\n'));
      };
      m.customProgramCacheKey = () => 'revela';
      m.needsUpdate = true;
    });
    actualizables.push(t => { uR.r.value = claves(R.radio, t, 0) * MAPA; uR.k.value = claves(R.brillo, t, 1); obj.visible = uR.r.value > .001; });  // radio 0 = mundo OCULTO de verdad
  }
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
  E._escritorio = true;   // ajustarSol() no la toca: la utilería vive fuera del mapa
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
  // 13-dic: `u, v, dy` (claves) = la luz va pegada al mapa en vez de `xyz` (p. ej. bajo la necrópolis que flota); `halo2` = color del borde
  if (halo && c.halo2) halo.material.map = texturaRadial(c.halo, c.halo2);
  actualizables.push(t => {
    const k = claves(c.intensidad, t, 40);
    if (c.u != null) { l.position.copy(P(c.u, c.v, claves(c.dy, t, 2))); if (halo) halo.position.copy(l.position); }
    l.visible = k > .01; if (halo) halo.visible = l.visible;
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

// ====== wow_bandas_9dic K6b (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ PEONES: el GRUPO como fichas de la mesa de guerra
// (2-dic-2026, wow_bandas_9dic K6b: «alguien del grupo necesita el Sello de ascensión… con que lo tenga uno, basta»).
// Peones con peana dorada que brotan del papel en fila (el primero en ruta[0]; los demás detrás, en la prolongación del
// primer tramo) y marchan por `ruta` siguiendo al primero. El `lider` lleva el objeto de la misión: un ANILLO de plata con
// engaste de oro que gira sobre su cabeza desde `anillo` (s) y un aro dorado que late a sus pies. La altura mira un poco
// por delante: al llegar a una losa levantada suben de un saltito, sin atravesar su canto.
// ruta [[u, v], …], n (5), sep (1.3 unidades), alto (1.5), color, oro, t0 (brotan, escalonados), marcha [[t, 0-1], …]
// (avance del primero; claves), lider (0), anillo (t; sin él no hay anillo), colorAnillo, op, ancla (encima del líder)
function capaPeones(c) {
  const n = c.n || 5, alto = c.alto || 1.5, sep = c.sep || 1.3, lider = c.lider ?? 0, t0 = c.t0 || 0;
  const R = c.ruta.map(([u, v]) => [(u - .5) * MAPA, (v - .5) * D]);
  const acum = [0];
  for (let i = 1; i < R.length; i++) acum.push(acum[i - 1] + Math.hypot(R[i][0] - R[i - 1][0], R[i][1] - R[i - 1][1]));
  const total = acum[acum.length - 1];
  const en = s => {                       // (x, z) a `s` unidades del inicio de la ruta; s < 0 = detrás del inicio
    let i = 0;
    while (s > 0 && i < R.length - 2 && acum[i + 1] < s) i++;
    const L = Math.max(acum[i + 1] - acum[i], 1e-6), k = s <= 0 ? s / L : Math.min((s - acum[i]) / L, 1);
    return [R[i][0] + (R[i + 1][0] - R[i][0]) * k, R[i][1] + (R[i + 1][1] - R[i][1]) * k];
  };
  const sueloXZ = (x, z) => suelo(x / MAPA + .5, z / D + .5);
  const perfil = [[0, 0], [.3, 0], [.3, .055], [.27, .085], [.21, .12], [.15, .36], [.115, .56], [.18, .6], [.18, .635],
                  [.11, .66], [.155, .73], [.165, .81], [.14, .9], [.08, .975], [0, 1]].map(([r, y]) => new THREE.Vector2(r, y));
  const geoP = new THREE.LatheGeometry(perfil, 28);
  const geoB = new THREE.TorusGeometry(.29, .032, 8, 36); geoB.rotateX(Math.PI / 2); geoB.translate(0, .07, 0);
  const matP = new THREE.MeshStandardMaterial({ color: c.color || '#2f5fd0', roughness: .42, metalness: .12 });
  const matO = new THREE.MeshStandardMaterial({ color: c.oro || '#d8a23f', roughness: .32, metalness: .45 });
  const fichas = [];
  for (let i = 0; i < n; i++) {
    const g = new THREE.Group(), m = i === lider ? matP.clone() : matP;
    const cuerpo = new THREE.Mesh(geoP, m), banda = new THREE.Mesh(geoB, matO);
    cuerpo.castShadow = banda.castShadow = true; cuerpo.receiveShadow = true;
    g.add(cuerpo, banda); g.scale.setScalar(alto); g.visible = false; scene.add(g); fichas.push({ g, m });
  }
  let anillo = null, halo = null, aro = null;
  if (typeof c.anillo === 'number') {
    anillo = new THREE.Group();
    const plata = new THREE.MeshStandardMaterial({ color: c.colorAnillo || '#d6dbe4', roughness: .22, metalness: .55,
                                                   emissive: new THREE.Color('#3a3f4a'), emissiveIntensity: .6 });
    const a = new THREE.Mesh(new THREE.TorusGeometry(.34, .075, 12, 44), plata); a.castShadow = true;
    const engaste = new THREE.Mesh(new THREE.OctahedronGeometry(.13, 0), matO); engaste.position.y = .42;
    anillo.add(a, engaste); anillo.visible = false; scene.add(anillo);
    halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,228,160,1)', 'rgba(255,190,80,0)'),
      transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    halo.visible = false; scene.add(halo);
    aro = new THREE.Mesh(new THREE.RingGeometry(.5, .64, 48).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({
      color: c.oro || '#ffcf6a', transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending }));
    aro.renderOrder = 6; aro.visible = false; scene.add(aro);
  }
  if (c.ancla) anclasDef[c.ancla] = () => fichas[lider].g.position.clone().add(new THREE.Vector3(0, alto * 1.9, 0));
  const avance = t => claves(c.marcha, t, 0) * total;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), sL = avance(t), mov = clamp((avance(t + .05) - avance(t - .05)) / .1 / 2);
    fichas.forEach((f, i) => {
      const k = suave5((t - t0 - i * .12) / .55);
      f.g.visible = k > .01 && op > .01;
      const s = sL - i * sep, [x, z] = en(s);
      let h = 0;
      for (let j = 0; j < 6; j++) { const [a, b] = en(s + .45 + j * .15); h += sueloXZ(a, b); }
      h /= 6;
      const fase = Math.max(s, 0) * 2.6 + i, salto = Math.abs(Math.sin(fase)) * .12 * mov;
      f.g.position.set(x, h + salto - (1 - k) * alto * 1.15, z);           // brota desde debajo del papel
      f.g.rotation.set(Math.cos(fase) * .05 * mov, 0, Math.sin(fase) * .06 * mov);   // se bambolea al andar
      if (i !== lider || !anillo) return;
      const ka = suave5((t - c.anillo) / .6) * op * k;
      f.m.emissive.set(c.oro || '#d8a23f'); f.m.emissiveIntensity = .3 * ka;
      anillo.visible = halo.visible = aro.visible = ka > .01;
      if (!anillo.visible) return;
      const p = f.g.position;
      anillo.position.set(p.x, p.y + alto * 1.3 + .1 * Math.sin(t * 2.3), p.z); anillo.rotation.y = (t - c.anillo) * 2.6;
      anillo.scale.setScalar(.2 + .8 * ka);
      halo.position.copy(anillo.position); halo.scale.setScalar(1.9 * ka * (1 + .12 * Math.sin(t * 5))); halo.material.opacity = .75 * ka;
      aro.position.set(p.x, h + .05, p.z); aro.scale.setScalar(alto * (1 + .1 * Math.sin(t * 4)));
      aro.material.opacity = ka * (.55 + .35 * Math.sin(t * 4));
    });
  });
}

// ------------------------------------------------------------------ ESTANDARTE: paño de guerra colgado de un travesaño
// (2-dic-2026, K6b «el General Drakkisath»). No es la bandera de asta que marca lugares: el poste sube del suelo y el paño
// se DESENROLLA hacia abajo (la textura se descubre desde arriba, con el rollo que baja y adelgaza) y luego se mece.
// `textura` = la del paño del juego (p. ej. blackrockclanbanner01.png de wow.export, con el alfa de su borde raído); sin
// ella se pinta uno: color, orla, emblema ('dragon' | 'montana' | 'ninguno'), emblemaColor.
// u, v, dy, giro (grados; 0 = el paño mira a +v), alto (poste), ancho, largo (paño), colorRollo, t0, dur (desenrollar), op,
// ancla (arriba del poste)
function texturaEstandarte(c) {
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 512;
  const g = cv.getContext('2d');
  g.fillStyle = c.color || '#17100e'; g.fillRect(0, 0, 256, 512);
  g.globalCompositeOperation = 'destination-out';            // bajo en punta
  g.beginPath(); g.moveTo(0, 512); g.lineTo(0, 430); g.lineTo(128, 500); g.lineTo(256, 430); g.lineTo(256, 512); g.closePath(); g.fill();
  g.globalCompositeOperation = 'source-over';
  const orla = c.orla || '#b3261e';
  g.fillStyle = orla; g.fillRect(0, 0, 256, 26);            // franja que abraza el travesaño
  g.strokeStyle = orla; g.lineWidth = 12;
  g.beginPath(); g.moveTo(14, 26); g.lineTo(14, 424); g.lineTo(128, 488); g.lineTo(242, 424); g.lineTo(242, 26); g.stroke();
  const E1 = c.emblemaColor || '#e0401c', em = c.emblema || 'dragon';
  if (em === 'dragon') {                                       // ojo de dragón: almendra encendida con pupila de rendija
    g.save(); g.translate(128, 220);
    const gr = g.createRadialGradient(0, 0, 4, 0, 0, 80); gr.addColorStop(0, '#ffd27a'); gr.addColorStop(.45, E1); gr.addColorStop(1, '#5a0a04');
    const almendra = () => { g.beginPath(); g.moveTo(-86, 0); g.quadraticCurveTo(0, -80, 86, 0); g.quadraticCurveTo(0, 80, -86, 0); };
    g.fillStyle = gr; almendra(); g.fill();
    g.fillStyle = '#0b0605'; g.beginPath(); g.ellipse(0, 0, 11, 60, 0, 0, 6.29); g.fill();
    g.strokeStyle = '#d8a63a'; g.lineWidth = 5; almendra(); g.stroke();
    g.restore();
  } else if (em === 'montana') {
    g.fillStyle = E1; g.beginPath(); g.moveTo(48, 300); g.lineTo(110, 150); g.lineTo(140, 210); g.lineTo(160, 175); g.lineTo(208, 300); g.fill();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
async function capaEstandarte(c) {
  let tex;
  if (c.textura) { tex = await new THREE.TextureLoader().loadAsync(c.textura); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; }
  else tex = texturaEstandarte(c);
  const alto = c.alto || 4.5, ancho = c.ancho || 2.0, largo = c.largo || 3.4;
  const g = new THREE.Group(); g.visible = false; scene.add(g);
  const madera = new THREE.MeshLambertMaterial({ color: '#3a2a18' }), oro = new THREE.MeshLambertMaterial({ color: '#d8a63a' });
  const poste = new THREE.Mesh(new THREE.CylinderGeometry(.07, .09, alto, 8), madera); poste.position.y = alto / 2;
  const barra = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, ancho * 1.2, 8), madera);
  barra.rotation.z = Math.PI / 2; barra.position.set(0, alto - .12, .1);
  const punta = new THREE.Mesh(new THREE.ConeGeometry(.11, .34, 8), oro); punta.position.y = alto + .17;
  g.add(poste, barra, punta);
  for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.SphereGeometry(.09, 10, 8), oro); b.position.set(s * ancho * .6, alto - .12, .1); g.add(b); }
  const geo = new THREE.PlaneGeometry(ancho, 1, 10, 20);
  const pano = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map: tex, side: THREE.DoubleSide, transparent: true, alphaTest: .4 }));
  const rollo = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, ancho * 1.02, 12),
                               new THREE.MeshLambertMaterial({ color: c.colorRollo || c.color || '#3a1a10' }));
  rollo.rotation.z = Math.PI / 2;
  g.add(pano, rollo);
  g.traverse(o => { if (o.isMesh) o.castShadow = true; });
  const p = geo.attributes.position, uv = geo.attributes.uv, base = [];
  for (let i = 0; i < p.count; i++) base.push([p.getX(i), .5 - p.getY(i)]);      // x, f (0 = arriba … 1 = abajo)
  if (c.ancla) anclasDef[c.ancla] = () => g.position.clone().add(new THREE.Vector3(0, alto * 1.08, 0));
  const t0 = c.t0 ?? 0, dur = c.dur || 1.1, mats = [madera, oro, pano.material, rollo.material];
  actualizables.push(t => {
    const op = claves(c.op, t, 1), ks = suave5((t - t0) / .6), kd = suave((t - t0 - .45) / dur);
    g.visible = ks > .01 && op > .01; if (!g.visible) return;
    g.position.copy(P(c.u, c.v, claves(c.dy, t, 0))); g.position.y -= (1 - ks) * alto * 1.05;   // el poste sube del suelo
    g.rotation.y = (c.giro || 0) * Math.PI / 180;
    const L = Math.max(kd, .003) * largo, y0 = alto - .2;
    const mece = y => (Math.sin(t * 1.6 + y * 1.3) * .14 + Math.sin(t * 3.4 + y * 2.7) * .035) * (y / largo) * kd;
    for (let i = 0; i < p.count; i++) {
      const [x, f] = base[i], y = f * L;
      p.setXYZ(i, x * (1 - .04 * f * kd), y0 - y, .14 + mece(y) + Math.sin(x * 3 + t * 2.2) * .02 * f * kd);
      uv.setXY(i, x / ancho + .5, 1 - f * kd);                   // se descubre desde arriba
    }
    p.needsUpdate = uv.needsUpdate = true; geo.computeVertexNormals(); geo.computeBoundingSphere();
    const r = 1 + 1.6 * (1 - kd);                                 // el rollo baja y adelgaza
    rollo.position.set(0, y0 - L, .14 + mece(L)); rollo.scale.set(r, 1, r); rollo.visible = kd < .98;
    if (c.op !== undefined) for (const m of mats) { m.transparent = true; m.opacity = op; }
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

// ====== wow_bandas_9dic K1 (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ PUERTA (2-dic, K1 de wow_bandas_9dic): portón de piedra con su número
// Arco de piedra (escalón, pilares con capitel, medio toro y clave), dos hojas de madera con flejes que se abren HACIA la
// cámara (bisagras en los pilares), portal de remolino detrás (aditivo) que se enciende al abrir, rendija de luz mientras
// está cerrado, medallón con el número romano (sprite: se lee desde cualquier ángulo), luz de color y halo. Brota del suelo
// en t0 y sigue al suelo (sube con su losa) en cada cuadro. Extras: `pulsos` (latidos de luz), `jefe` (escudo con calavera
// delante del portón que cae de cara al suelo) y `candado` (aparece, salta el arco y cae: «no piden sintonización»).
// c: u, v, alto (3), giro (grados; 0 = mira al sur, a la cámara por defecto), t0, abre, color, numero, piedra, madera,
//    intensidad (10), op (claves), dy, semilla, pulsos [t, ...], jefe {t0, cae, dist, color, borde}, candado [t_aparece, t_abre],
//    ancla — TODOS los tiempos en local (tomas.py: abre/pulsos/jefe/candado van con _l()).
function _rgba(col, a) { const h = col.getHex(); return `rgba(${(h >> 16) & 255},${(h >> 8) & 255},${h & 255},${a})`; }
function texturaNumero(txt) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 256;
  const g = cv.getContext('2d');
  g.fillStyle = '#2a1d10'; g.beginPath(); g.arc(128, 128, 122, 0, 6.2832); g.fill();
  const gr = g.createRadialGradient(108, 96, 10, 128, 128, 112);
  gr.addColorStop(0, '#ffe7a6'); gr.addColorStop(.6, '#d8a23f'); gr.addColorStop(1, '#8a5a1c');
  g.fillStyle = gr; g.beginPath(); g.arc(128, 128, 110, 0, 6.2832); g.fill();
  g.strokeStyle = '#5a3a12'; g.lineWidth = 6; g.beginPath(); g.arc(128, 128, 94, 0, 6.2832); g.stroke();
  g.fillStyle = '#2a1608'; g.font = `bold ${txt.length > 2 ? 92 : 118}px Georgia, "Times New Roman", serif`;
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 128, 138);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function texturaHoja(semilla = 7) {             // tablones verticales con vetas + 3 flejes de hierro con remaches
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 512;
  const g = cv.getContext('2d'), r = rnd(semilla);
  for (let i = 0; i < 4; i++) {
    g.fillStyle = `hsl(26, 40%, ${17 + r() * 9}%)`; g.fillRect(i * 64, 0, 64, 512);
    g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = 1.2;
    for (let k = 0; k < 9; k++) {
      const x = i * 64 + 6 + r() * 52; g.beginPath(); g.moveTo(x, 0);
      g.bezierCurveTo(x + r() * 8 - 4, 170, x + r() * 8 - 4, 340, x, 512); g.stroke();
    }
    g.fillStyle = 'rgba(0,0,0,.65)'; g.fillRect(i * 64, 0, 3, 512);
  }
  for (const y of [64, 246, 428]) {
    g.fillStyle = '#26262a'; g.fillRect(0, y, 256, 34); g.fillStyle = 'rgba(255,255,255,.14)'; g.fillRect(0, y + 3, 256, 4);
    g.fillStyle = '#8f8f96'; for (let x = 16; x < 256; x += 40) { g.beginPath(); g.arc(x, y + 17, 5, 0, 6.2832); g.fill(); }
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}
function texturaCalavera(fondo) {               // escudo del jefe: calavera de hueso sobre rojo oscuro con filo de oro
  const cv = document.createElement('canvas'); cv.width = cv.height = 256;
  const g = cv.getContext('2d');
  const gr = g.createRadialGradient(128, 110, 20, 128, 128, 128);
  gr.addColorStop(0, fondo || '#8a1c14'); gr.addColorStop(1, '#2a0806');
  g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  g.fillStyle = '#efe4c8';
  g.beginPath(); g.ellipse(128, 106, 64, 60, 0, 0, 6.2832); g.fill();          // cráneo
  g.fillRect(88, 136, 80, 50);                                                 // mandíbula
  g.fillStyle = '#1a0605';
  for (const x of [102, 154]) { g.beginPath(); g.ellipse(x, 110, 19, 22, 0, 0, 6.2832); g.fill(); }   // cuencas
  g.beginPath(); g.moveTo(128, 128); g.lineTo(118, 150); g.lineTo(138, 150); g.closePath(); g.fill();  // nariz
  g.lineWidth = 4; g.strokeStyle = '#1a0605';
  for (let x = 98; x <= 158; x += 12) { g.beginPath(); g.moveTo(x, 162); g.lineTo(x, 186); g.stroke(); }  // dientes
  g.strokeStyle = '#d8a23f'; g.lineWidth = 12; g.beginPath(); g.arc(128, 128, 120, 0, 6.2832); g.stroke();
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function capaPuerta(c) {
  const A = c.alto || 3, w = A * .6, r = w / 2, pw = A * .17, ph = A * .68, pd = A * .22, Rk = r + pw / 2, tubo = pw * .58;
  const Htot = ph + Rk + tubo, colP = new THREE.Color(c.color || '#7dff8a');
  const g = new THREE.Group(); scene.add(g);
  const mats = [], matsJ = [];
  const M = (m, lista = mats) => { m.userData.op0 = m.opacity; m.userData.tr0 = m.transparent; lista.push(m); return m; };
  const add = (padre, geo, mat, x, y, z) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z);
    m.castShadow = m.receiveShadow = true; padre.add(m); return m; };
  const piedra = M(new THREE.MeshStandardMaterial({ color: c.piedra || '#6f6a5c', roughness: .95, metalness: 0, flatShading: true }));
  add(g, new THREE.BoxGeometry(w + pw * 2 + .4, A * .07, pd + .5), piedra, 0, A * .035, 0);                 // escalón
  for (const s of [-1, 1]) {
    add(g, new THREE.BoxGeometry(pw, ph, pd), piedra, s * (r + pw / 2), ph / 2, 0);                         // pilares
    add(g, new THREE.BoxGeometry(pw * 1.25, A * .06, pd * 1.2), piedra, s * (r + pw / 2), ph, 0);           // capiteles
  }
  add(g, new THREE.TorusGeometry(Rk, tubo, 6, 28, Math.PI), piedra, 0, ph, 0);                              // arco
  add(g, new THREE.BoxGeometry(pw * .8, pw * .95, pd * 1.15), piedra, 0, ph + Rk, 0);                       // clave
  // portal (detrás de las hojas): remolino aditivo del color de la zona
  const sh = new THREE.Shape(); sh.moveTo(-r, 0); sh.lineTo(r, 0); sh.lineTo(r, ph); sh.absarc(0, ph, r, 0, Math.PI, false); sh.lineTo(-r, 0);
  const uP = { uK: { value: 0 }, uT: { value: 0 }, uC: { value: colP }, uR: { value: r }, uH: { value: ph } };
  const portal = new THREE.Mesh(new THREE.ShapeGeometry(sh, 24), new THREE.ShaderMaterial({ uniforms: uP, transparent: true,
    depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    vertexShader: 'varying vec2 vP; void main(){ vP = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `varying vec2 vP; uniform float uK, uT, uR, uH; uniform vec3 uC;
      void main(){ vec2 q = vec2(vP.x, vP.y - uH * .62) / uR; float rr = length(q), a = atan(q.y, q.x);
        float remo = sin(a * 3. - rr * 7. + uT * 3.2) * .5 + .5, nucleo = exp(-rr * rr * 1.4);
        float borde = smoothstep(0., .35, uR - abs(vP.x)) * smoothstep(0., .25, vP.y);
        vec3 col = mix(uC, vec3(1.), nucleo * nucleo * .7);
        gl_FragColor = vec4(col * (.3 + .7 * remo) * (.35 + .9 * nucleo) * borde * uK, 1.); }` }));
  portal.position.z = -pd * .2; portal.renderOrder = 6; g.add(portal);
  // hojas: forma con el medio arco arriba; pivote en la bisagra (pilar); se abren hacia +Z (la cara del portón)
  const tex = texturaHoja(c.semilla || 7); tex.repeat.set(1 / (2 * r), 1 / (ph + r));
  const madera = M(new THREE.MeshStandardMaterial({ color: c.madera || '#ffffff', map: tex, roughness: .8, metalness: .15 }));
  const hojas = [];
  for (const s of [-1, 1]) {
    const f = new THREE.Shape();
    if (s < 0) { f.moveTo(0, 0); f.lineTo(r, 0); f.lineTo(r, ph + r); f.absarc(r, ph, r, Math.PI / 2, Math.PI, false); f.lineTo(0, 0); }
    else { f.moveTo(0, 0); f.lineTo(0, ph); f.absarc(-r, ph, r, 0, Math.PI / 2, false); f.lineTo(-r, 0); f.lineTo(0, 0); }
    const geo = new THREE.ExtrudeGeometry(f, { depth: A * .035, bevelEnabled: false, curveSegments: 10 }); geo.translate(0, 0, -A * .0175);
    const piv = new THREE.Group(); piv.position.set(s * r, 0, pd * .12); g.add(piv);
    add(piv, geo, madera, 0, 0, 0); hojas.push([piv, s]);
  }
  const rendija = new THREE.Mesh(new THREE.PlaneGeometry(A * .03, ph + r * .9), new THREE.MeshBasicMaterial({ color: colP,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  rendija.position.set(0, (ph + r * .9) / 2, pd * .12 + A * .02); rendija.renderOrder = 7; g.add(rendija);
  const medalla = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaNumero(String(c.numero || 'I')), transparent: true,
    alphaTest: .1 }));   // alphaTest: las esquinas vacías del sprite no tapan (en profundidad) la nieve ni el halo de detrás
  medalla.position.set(0, Htot + A * .2, pd * .4); medalla.scale.setScalar(A * .45); g.add(medalla);
  const luz = new THREE.PointLight(colP, 0, A * 8, 1.5); luz.position.set(0, ph * .55, pd * 1.2); g.add(luz);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(_rgba(colP, 1), _rgba(colP, 0)),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true }));   // depthTest: el suelo cortaba el halo en raya (K1, 3-dic)
  halo.position.set(0, ph * .55, pd * .9); halo.renderOrder = 8; g.add(halo);
  // JEFE: escudo con calavera en un poste, delante del portón (`dist`); cae de cara hacia la cámara y se desvanece
  let jefe = null;
  if (c.jefe) {
    const J = c.jefe, jg = new THREE.Group(), rd = A * .21, hp = A * .5;
    const poste = add(jg, new THREE.CylinderGeometry(A * .017, A * .02, hp, 8), M(new THREE.MeshStandardMaterial({ color: '#3a2a18', roughness: .9 }), matsJ), 0, hp / 2, 0);
    const disco = add(jg, new THREE.CylinderGeometry(rd, rd, A * .05, 36), M(new THREE.MeshStandardMaterial({ color: J.borde || '#b07a2a', roughness: .45, metalness: .6 }), matsJ), 0, hp + rd * .7, 0);
    disco.rotation.x = Math.PI / 2;
    add(jg, new THREE.CircleGeometry(rd * .86, 36), M(new THREE.MeshStandardMaterial({ map: texturaCalavera(J.color), roughness: .7 }), matsJ), 0, hp + rd * .7, A * .027);
    const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,210,150,1)', 'rgba(255,120,40,0)'),
      blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    fl.position.set(0, .4, 0); fl.renderOrder = 9; jg.add(fl);
    jg.position.z = J.dist ?? A * .9; g.add(jg); jefe = { J, jg, fl, poste };
  }
  // CANDADO: cuerpo de oro + arco; aparece con rebote, el arco salta y gira, y el candado cae al suelo
  let cand = null;
  if (c.candado) {
    const cg = new THREE.Group(), cm = [];
    const oro = M(new THREE.MeshStandardMaterial({ color: '#d4a43c', roughness: .35, metalness: .85 }), cm);
    add(cg, new THREE.BoxGeometry(A * .2, A * .16, A * .07), oro, 0, 0, 0);
    add(cg, new THREE.CircleGeometry(A * .022, 16), M(new THREE.MeshBasicMaterial({ color: '#1a1206' }), cm), 0, A * .01, A * .036);
    const piv = new THREE.Group(), Ra = A * .06; piv.position.set(Ra, A * .08, 0); cg.add(piv);
    add(piv, new THREE.TorusGeometry(Ra, A * .017, 8, 20, Math.PI), oro, -Ra, 0, 0);
    const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,236,170,1)', 'rgba(255,190,60,0)'),
      blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    fl.scale.setScalar(A * .8); fl.renderOrder = 9; cg.add(fl);
    const yb = ph * .48; cg.position.set(0, yb, pd * .12 + A * .14); g.add(cg);
    cand = { cg, piv, fl, cm, yb, y0: A * .08 };
  }
  if (c.ancla) anclasDef[c.ancla] = () => g.position.clone().add(new THREE.Vector3(0, Htot + A * .45, 0));
  const t0 = c.t0 ?? 0;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), vis = t >= t0 && op > .01;
    g.visible = vis; luz.intensity = 0; if (!vis) return;
    const k = suave5((t - t0) / .7);
    g.position.copy(P(c.u, c.v, claves(c.dy, t, 0))); g.position.y -= (1 - k) * Htot * 1.12;
    g.rotation.y = (c.giro || 0) * Math.PI / 180;
    const ka = suave5((t - (c.abre ?? 1e9)) / 1.1);
    let pul = 0; for (const p of (c.pulsos || [])) if (t >= p && t - p < 1.6) pul = Math.max(pul, Math.exp(-(t - p) * 3));
    for (const [piv, s] of hojas) piv.rotation.y = s * ka * 1.72;
    uP.uK.value = (.12 + ka + pul * .7) * op * k; uP.uT.value = t;
    rendija.material.opacity = (1 - ka) * k * op * (.75 + .25 * Math.sin(t * 7)); rendija.visible = ka < .98;
    luz.intensity = ((c.intensidad ?? 10) * (ka + .12) + pul * 18) * op * k;
    halo.scale.setScalar(A * (1.4 + 1.6 * ka + pul * 1.2)); halo.material.opacity = clamp((ka * .65 + pul * .5) * op);
    halo.visible = halo.material.opacity > .01;
    medalla.material.opacity = op * k; medalla.scale.setScalar(A * .45 * (.6 + .4 * rebote((t - t0 - .35) / .6)) * (1 + pul * .25));
    for (const m of mats) { m.transparent = m.userData.tr0 || op < .999; m.opacity = m.userData.op0 * op; }
    if (jefe) {
      const { J, jg, fl } = jefe, ta = J.t0 ?? 1e9, tc = J.cae ?? 1e9;
      const e = clamp((t - tc) / .45), fade = 1 - suave((t - tc - .7) / .5);
      jg.visible = t >= ta && fade > .01;
      jg.scale.setScalar(Math.max(rebote((t - ta) / .6), 1e-3));
      jg.rotation.x = e * e * 1.45;                                    // cae acelerando, de cara hacia la cámara
      for (const m of matsJ) { m.transparent = fade * op < .999; m.opacity = fade * op; }
      fl.material.opacity = t > tc + .4 && t < tc + .9 ? Math.sin((t - tc - .4) / .5 * Math.PI) * .9 * op : 0;
      fl.scale.setScalar(A * 1.6); fl.visible = fl.material.opacity > .01;
    }
    if (cand) {
      const [ta, tb] = c.candado, e = Math.max(t - tb - .38, 0);
      cand.cg.visible = t >= ta && t < tb + 1.3;
      if (cand.cg.visible) {
        const golpe = t >= tb ? .25 * Math.exp(-(t - tb) * 8) : 0;
        cand.cg.scale.setScalar(Math.max(rebote((t - ta) / .5), 1e-3) * (1 + golpe));
        cand.piv.position.y = cand.y0 + suave((t - tb) / .18) * A * .05;
        cand.piv.rotation.y = suave((t - tb - .1) / .25) * 1.9;
        cand.cg.position.y = cand.yb + (t < tb ? Math.sin(t * 2.2) * A * .015 : 0) - Math.min(4.9 * e * e, cand.yb - A * .06);
        cand.cg.rotation.z = e * 2.6;
        const fo = (1 - suave((t - tb - .73) / .45)) * op;
        for (const m of cand.cm) { m.transparent = fo < .999; m.opacity = fo; }
        cand.fl.material.opacity = t >= tb && t < tb + .5 ? Math.sin((t - tb) / .5 * Math.PI) * .9 * op : 0;
        cand.fl.visible = cand.fl.material.opacity > .01;
      }
    }
  });
}

// ------------------------------------------------------------------ NIEVE (2-dic): copos que caen sobre un polígono (sobre su losa)
// THREE.Points con textura radial; cada copo cae en bucle desde `alto` hasta el suelo EXACTO de su punto (sigue la losa) con
// deriva lateral. Entra y sale con fundido de .6 s. c: poligono, n (400), tam (.6, unidades del mundo), alto (8), vel (2),
// deriva (.5), color, t0, t1, op (claves), opMax (.9), semilla
function capaNieve(c) {
  const r = rnd(c.semilla || 21), n = c.n || 400, pol = c.poligono, alto = c.alto || 8;
  const [u0, v0, u1, v1] = pol.reduce((b, [u, v]) => [Math.min(b[0], u), Math.min(b[1], v), Math.max(b[2], u), Math.max(b[3], v)], [1, 1, 0, 0]);
  const copos = [];
  for (let i = 0; i < n; i++) {
    let u, v, k = 0;
    do { u = u0 + r() * (u1 - u0); v = v0 + r() * (v1 - v0); k++; } while (!dentro(pol, u, v) && k < 60);
    copos.push({ u, v, f: r(), s: .7 + r() * .6, fa: r() * 6.283 });
  }
  const pos = new Float32Array(n * 3), geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({ color: c.color || '#ffffff', size: c.tam || .6, sizeAttenuation: true, transparent: true,
    depthWrite: false, opacity: 0, map: texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)') });
  const pts = new THREE.Points(geo, mat); pts.frustumCulled = false; pts.renderOrder = 8; scene.add(pts);
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, vel = c.vel || 2, der = c.deriva ?? .5;
  actualizables.push(t => {
    const k = suave((t - t0) / .6) * (1 - suave((t - t1 + .6) / .6)) * claves(c.op, t, 1);
    pts.visible = k > .01; if (!pts.visible) return;
    copos.forEach((q, i) => {
      const caida = ((t - t0) * vel * q.s / alto + q.f) % 1, b = P(q.u, q.v, 0);
      pos[i * 3] = b.x + Math.sin(t * 1.3 + q.fa) * der;
      pos[i * 3 + 1] = b.y + .05 + alto * (1 - caida);
      pos[i * 3 + 2] = b.z + Math.cos(t * .9 + q.fa) * der * .5;
    });
    geo.attributes.position.needsUpdate = true; mat.opacity = k * (c.opMax || .9);
  });
}

// ------------------------------------------------------------------ ZARPAS (2-dic, K1 de wow_bandas_9dic): huellas de OSO (furbolg) por una ruta
// OJO: «huellas» ya existe (pisadas de BOTA de videos/_atlas_tamriel); esta capa es otra y se llama «zarpas».
// Huella de oso de 5 dedos con garras (canvas), alternando izquierda/derecha a los lados de la ruta, orientada al avance;
// cada una se «estampa» (escala 1,35 → 1) cuando la recorre el caminante (de t0 a t0 + dur). Se pega al suelo/losa.
// c: ruta [[u, v], ...], t0, dur (2), paso (.9), tam (.9), color, opMax (.85), op (claves), dy (.06)
function texturaZarpa() {
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 160;
  const g = cv.getContext('2d'); g.fillStyle = '#ffffff';
  g.beginPath(); g.ellipse(64, 112, 32, 34, 0, 0, 6.2832); g.fill();                                   // almohadilla
  for (const [x, y, a] of [[24, 70, -.6], [42, 50, -.3], [64, 42, 0], [86, 50, .3], [104, 70, .6]]) {  // 5 dedos con garra
    g.beginPath(); g.ellipse(x, y, 10, 14, a, 0, 6.2832); g.fill();
    g.beginPath(); g.moveTo(x - 5 + a * 6, y - 11); g.lineTo(x + a * 16, y - 30); g.lineTo(x + 5 + a * 6, y - 11); g.closePath(); g.fill();
  }
  return new THREE.CanvasTexture(cv);
}
function capaZarpas(c) {
  const tam = c.tam || .9, { pts, total } = polilinea(c.ruta, c.paso || .9);
  const tex = texturaZarpa(), geo = new THREE.PlaneGeometry(tam * .8, tam); geo.rotateX(-Math.PI / 2);   // dedos hacia -Z
  const huellas = [], t0 = c.t0 || 0, dur = c.dur || 2;
  for (let i = 0; i < pts.length; i++) {
    const a = pts[Math.max(i - 1, 0)], b = pts[Math.min(i + 1, pts.length - 1)];
    const ang = Math.atan2((b[0] - a[0]) * MAPA, (b[1] - a[1]) * D), lado = i % 2 ? 1 : -1, off = tam * .38 * lado;
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex, color: c.color || '#2a1a0e', transparent: true, depthWrite: false,
      polygonOffset: true, polygonOffsetFactor: -2, opacity: 0, side: THREE.DoubleSide }));
    m.renderOrder = 6; m.visible = false; scene.add(m);
    huellas.push({ m, lado, ang, u: pts[i][0] + Math.cos(ang) * off / MAPA, v: pts[i][1] - Math.sin(ang) * off / D,
                   td: t0 + dur * pts[i][2] / Math.max(total, 1e-6) });
  }
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (c.opMax || .85);
    for (const h of huellas) {
      const e = t - h.td; h.m.visible = e >= 0 && op > .01; if (!h.m.visible) continue;
      h.m.position.copy(P(h.u, h.v, c.dy ?? .06)); h.m.rotation.y = h.ang + Math.PI;
      const s = 1 + .35 * (1 - suave(e / .18)); h.m.scale.set(h.lado * s, 1, s);
      h.m.material.opacity = op * suave(e / .12);
    }
  });
}

// ------------------------------------------------------------------ LÁMINA (2-dic): una imagen (mapa de mazmorra) que CAE y se posa en el mapa
// Plano con la imagen sobre un marco con canto (sombra real), que cae desde `alto` girando y ladeado, se asienta con un bote
// y queda tumbado con su borde de arriba hacia el norte (giro 0 = de frente a la cámara por defecto). Para comparar tamaños.
// c: imagen, u, v, ancho (6; el largo sale de la proporción), giro, t0, dur (.9), alto (8), dy (.3), borde, grueso (.08), op, ancla
// 8-dic-2026 (el usuario: «cuando apilas varios íconos de cuero, telas… a la misma altura la textura se rompe, uno quiere
// ponerse arriba del otro»): z-fighting entre láminas con el mismo dy. Cada lámina nueva sube un escalón (ESCALON_LAMINA)
// sobre la anterior → la que se crea después queda ENCIMA, como una pila de cartas; la cara lleva polygonOffset y renderOrder.
// Solo sube si se TOCA con otra ya puesta (círculos que se cruzan en el mapa): las sueltas se quedan en su dy.
let _nLamina = 0;
const _laminas = [], ESCALON_LAMINA = .05;
async function capaLamina(c) {
  const tex = await new THREE.TextureLoader().loadAsync(c.imagen);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const ancho = c.ancho || 6, largo = ancho * tex.image.height / tex.image.width, gros = c.grueso || .08;
  const kL = _nLamina++, xL = (c.u - .5) * MAPA, zL = (c.v - .5) * D, rL = Math.hypot(ancho, largo) * .55;
  const piso = _laminas.filter(q => Math.hypot(q.x - xL, q.z - zL) < q.r + rL).reduce((m, q) => Math.max(m, q.nivel + 1), 0);
  _laminas.push({ x: xL, z: zL, r: rL, nivel: piso });
  const extra = piso * ESCALON_LAMINA;
  const g = new THREE.Group(); scene.add(g);
  const cara = new THREE.Mesh(new THREE.PlaneGeometry(ancho, largo).rotateX(-Math.PI / 2),
    new THREE.MeshStandardMaterial({ map: tex, roughness: .85, metalness: 0, polygonOffset: true,
      polygonOffsetFactor: -2, polygonOffsetUnits: -4 }));
  cara.position.y = gros + .02; cara.receiveShadow = true; cara.renderOrder = 2 + kL;
  const marco = new THREE.Mesh(new THREE.BoxGeometry(ancho * 1.05, gros, largo + ancho * .05),
    new THREE.MeshStandardMaterial({ color: c.borde || '#c9a24a', roughness: .5, metalness: .5 }));
  marco.position.y = gros / 2; marco.castShadow = true; marco.receiveShadow = true; marco.renderOrder = 1 + kL;
  g.add(marco, cara);
  if (c.ancla) anclasDef[c.ancla] = () => g.position.clone().add(new THREE.Vector3(0, 1, 0));
  const t0 = c.t0 ?? 0, dur = c.dur || .9, alto = c.alto ?? 8, giro = (c.giro || 0) * Math.PI / 180;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), vis = t >= t0 && op > .01; g.visible = vis; if (!vis) return;
    const s = clamp((t - t0) / dur), e = clamp((t - t0 - dur) / .35);
    const bote = t > t0 + dur ? Math.sin(e * Math.PI) * .25 * (1 - e) : 0;
    g.position.copy(P(c.u, c.v, (c.dy ?? .3) + extra + alto * (1 - s * s) + bote));   // cae acelerando (+ escalón de la pila)
    g.rotation.set((1 - s) * .55, giro + (1 - s) * 1.3, (1 - s) * -.25);
    for (const m of [cara.material, marco.material]) { m.transparent = op < .999; m.opacity = op; }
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

// ====== wow_bandas_9dic K4 (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ HILOS de titiritero (K4 wow_bandas_9dic, 2-dic-2026)
// «…mientras manipula a las razas mortales»: una CRUCETA de madera cuelga bajo un modelo que vuela (la dragona) y de sus
// puntas bajan hilos que se tienden, con comba, hasta lo que manipula (la punta de una bandera, la cabeza de un PNJ).
// Cada hilo se dibuja desde la cruceta hacia su destino (t0 + i·cada, `dur`) con una chispa en la punta, se mece, y en
// cada instante de `tirones` da un TIRÓN: la cruceta sube de golpe y se ladea, el hilo se tensa (pierde la comba y
// engorda) y el nudo del extremo destella. Determinista (solo depende de t); no usa la cámara.
// c: de {u, v, dy, vuela: [amp, vel], fase, t0v, baja} = el MISMO u, v, dy, vuela, fase y t0 (local) del modelo del que
//    cuelga (la cruceta va `baja` unidades por debajo de él) · a [[u, v, dy], …] destinos (dy sobre el suelo del instante:
//    si hay losa pisable, sube con ella) · t0, t1, dur (1.0), cada (.3), color, grosor (.06), comba (.08 del largo),
//    tirones [t, …] (tiempo local), cruceta (true), largoCruz (2.6), giroCruz (grados), op (claves)
function capaHilos(c) {
  const de = c.de || {}, destinos = c.a || [], col = new THREE.Color(c.color || '#d9b8ff');
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, dur = c.dur || 1.0, cada = c.cada ?? .3, gros = c.grosor || .06;
  const largo = c.largoCruz || 2.6, giroC = (c.giroCruz || 0) * Math.PI / 180, tirones = c.tirones || [];
  const grupo = new THREE.Group(); grupo.visible = false; scene.add(grupo);
  // cruceta: barra larga + travesaño (madera) y el cordel que la une a las garras
  const madera = new THREE.MeshLambertMaterial({ color: '#6b4626', transparent: true });
  const cruz = new THREE.Group();
  const barra = new THREE.Mesh(new THREE.BoxGeometry(largo, .16, .2), madera);
  const trav = new THREE.Mesh(new THREE.BoxGeometry(.2, .16, largo * .7), madera);
  barra.castShadow = trav.castShadow = true; cruz.add(barra, trav);
  const cordel = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 1, 6),
    new THREE.MeshLambertMaterial({ color: '#2b1a10', transparent: true }));
  if (c.cruceta !== false) grupo.add(cruz, cordel);
  const puntas = [[largo * .48, 0, 0], [-largo * .48, 0, 0], [0, 0, largo * .34], [0, 0, -largo * .34]];
  const matH = new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false });
  const matA = new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
  const texC = texturaRadial('rgba(255,245,255,1)', 'rgba(190,140,255,0)');
  const hilos = destinos.map((p, i) => {
    const hilo = new THREE.Mesh(new THREE.BufferGeometry(), matH), halo = new THREE.Mesh(new THREE.BufferGeometry(), matA);
    const chispa = new THREE.Sprite(new THREE.SpriteMaterial({ map: texC, blending: THREE.AdditiveBlending, depthWrite: false,
      transparent: true }));
    const nudo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texC, color: col, blending: THREE.AdditiveBlending,
      depthWrite: false, transparent: true }));
    hilo.frustumCulled = halo.frustumCulled = false; hilo.renderOrder = halo.renderOrder = 6;
    grupo.add(hilo, halo, chispa, nudo);
    return { p, hilo, halo, chispa, nudo, ti: t0 + i * cada, punta: new THREE.Vector3(...puntas[i % puntas.length]) };
  });
  // tirón: sube en .12 s y se suelta amortiguado (0..1)
  const golpe = x => (x < 0 || x > .7) ? 0 : Math.min(1, 2 * Math.sin(Math.PI * .5 * Math.min(x / .12, 1)) * Math.exp(-x * 6));
  const S = new THREE.Vector3(), T = new THREE.Vector3(), lat = new THREE.Vector3(), abajo = new THREE.Vector3();
  actualizables.push(t => {
    const op = claves(c.op, t, 1), vis = t >= t0 - .1 && t <= t1 && op > .01;
    grupo.visible = vis; if (!vis) return;
    let k = 0; for (const q of tirones) k = Math.max(k, golpe(t - q));
    // de dónde cuelga: la misma cuenta que capaModelo (P + vaivén de `vuela`)
    const O = P(de.u, de.v, claves(de.dy, t, 0));
    if (de.vuela) O.y += Math.sin((t - (de.t0v ?? t0)) * (de.vuela[1] || 2.2) + (de.fase || 0)) * de.vuela[0];
    const baja = Math.max((de.baja ?? 1.2) - .55 * k, .05), ent = suave5((t - t0 + .1) / .4);       // la cruceta se abre en .4 s
    cruz.position.set(O.x, O.y - baja, O.z);
    cruz.rotation.set(.08 * Math.sin(t * 1.3 + 1) + .22 * k, giroC, .12 * Math.sin(t * 1.7) - .3 * k);
    cruz.scale.setScalar(Math.max(ent, 1e-3));
    cordel.position.set(O.x, O.y - baja / 2, O.z); cordel.scale.set(1, baja, 1);
    madera.opacity = cordel.material.opacity = op;
    grupo.updateMatrixWorld(true); if (!cruz.parent) cruz.updateMatrixWorld(true);   // cruceta: false → sigue colgando de ahí
    matH.opacity = .95 * op; matA.opacity = clamp((.22 + .4 * k) * op);
    for (const h of hilos) {
      const f = suave((t - h.ti) / dur);
      if (f < .02) { h.hilo.visible = h.halo.visible = h.chispa.visible = h.nudo.visible = false; continue; }
      h.hilo.visible = h.halo.visible = true;
      S.copy(h.punta).applyMatrix4(cruz.matrixWorld);
      T.copy(P(h.p[0], h.p[1], h.p[2] || 0));
      const L = S.distanceTo(T), comba = (c.comba ?? .08) * L * (1 - .85 * k);
      lat.set(-(T.z - S.z), 0, T.x - S.x); if (lat.lengthSq() > 1e-9) lat.normalize(); else lat.set(1, 0, 0);
      const pts = [];
      for (let j = 0; j <= 24; j++) {
        const s = f * j / 24, b = 4 * s * (1 - s);
        abajo.set(0, -comba * b, 0);
        pts.push(new THREE.Vector3().lerpVectors(S, T, s).addScaledVector(lat, .25 * Math.sin(t * 2.1 + h.ti * 3) * b * (1 - k)).add(abajo));
      }
      const curva = new THREE.CatmullRomCurve3(pts);
      h.hilo.geometry.dispose(); h.halo.geometry.dispose();
      h.hilo.geometry = new THREE.TubeGeometry(curva, 48, gros * (1 + .6 * k), 6, false);
      h.halo.geometry = new THREE.TubeGeometry(curva, 48, gros * 3.4 * (1 + .5 * k), 6, false);
      const fin = pts[pts.length - 1];
      h.chispa.visible = f < .995; h.chispa.position.copy(fin); h.chispa.scale.setScalar(1.1); h.chispa.material.opacity = op;
      const llego = clamp((t - h.ti - dur * .9) / .3);
      h.nudo.visible = llego > 0; h.nudo.position.copy(T); h.nudo.scale.setScalar(Math.max((1.0 + 2.2 * k) * llego, 1e-3));
      h.nudo.material.opacity = (.55 + .45 * k) * op;
    }
  });
}

// ====== wow_bandas_9dic K5 (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ FUENTES DEL JUEGO: FRIZQT (cuerpo) y MORPHEUS (títulos) de
// wx/fonts; respaldo Georgia si no cargan. Se cargan una vez y las comparten todas las capas que escriben.
let _fuentesJuego = null;
async function fuentesDelJuego(c) {
  if (_fuentesJuego) return _fuentesJuego;
  const res = { cuerpo: 'Georgia, serif', titulo: 'Georgia, serif' };
  for (const [clave, nombre, url] of [['cuerpo', 'FabFriz', c.fuente || '/videos/_kit_atlas3d/wx/fonts/frizqt__.ttf'],
                                       ['titulo', 'FabMorpheus', c.fuenteTitulo || '/videos/_kit_atlas3d/wx/fonts/morpheus.ttf']]) {
    try { const ff = new FontFace(nombre, `url(${url})`); await ff.load(); document.fonts.add(ff); res[clave] = `"${nombre}", Georgia, serif`; }
    catch (e) { console.warn('[fuentes] sin ' + url); }
  }
  _fuentesJuego = res; return res;
}

// ------------------------------------------------------------------ AVISO DE MISIÓN: el «!» / «?» del juego, el globo de charla o
// la PLACA DE NOMBRE de un PNJ (nombre en la letra del juego —verde = amistoso— con su barrita de vida), de pie sobre el mapa
// y mirando siempre a la cámara (Sprite). Entra con rebote, flota y late; al irse se encoge. Escribe profundidad (alphaTest):
// queda nítido con el desenfoque. u, v, dy (altura del PIE sobre el suelo: sube con la losa), alto (unidades),
// glifo '!' | '?' | 'charla' | 'placa', texto (placa), color (relleno / color del nombre), t0, t1, op (claves), ancla
const _texAviso = {};
async function texturaAvisoMision(c) {
  const glifo = c.glifo || '!', color = c.color || (glifo === 'charla' ? '#efe2c2' : glifo === 'placa' ? '#40ff40' : '#ffc928');
  const clave = glifo + color + (c.texto || '');
  if (_texAviso[clave]) return _texAviso[clave];
  const placa = glifo === 'placa', FT = placa ? await fuentesDelJuego(c) : null;
  const cv = document.createElement('canvas'); cv.width = placa ? 1024 : 256; cv.height = placa ? 224 : 384;
  const g = cv.getContext('2d');
  g.lineJoin = 'round';
  if (placa) {
    const txt = c.texto || '???';
    let tam = 96; g.font = `${tam}px ${FT.cuerpo}`;
    while (g.measureText(txt).width > 960 && tam > 30) { tam -= 4; g.font = `${tam}px ${FT.cuerpo}`; }
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 14; g.strokeStyle = 'rgba(0,0,0,.95)'; g.strokeText(txt, 512, 84);
    g.fillStyle = color; g.fillText(txt, 512, 84);
    g.fillStyle = 'rgba(0,0,0,.88)'; g.fillRect(256, 156, 512, 44);                       // barrita de vida: marco
    g.fillStyle = color; g.fillRect(262, 162, 500, 32);                                  // relleno del color del nombre
    const luz = g.createLinearGradient(0, 162, 0, 194);
    luz.addColorStop(0, 'rgba(255,255,255,.45)'); luz.addColorStop(.35, 'rgba(255,255,255,0)'); luz.addColorStop(1, 'rgba(0,0,0,.45)');
    g.fillStyle = luz; g.fillRect(262, 162, 500, 32);
  } else {
    const hal = g.createRadialGradient(128, 200, 8, 128, 200, 128);
    hal.addColorStop(0, 'rgba(255,214,110,.42)'); hal.addColorStop(1, 'rgba(255,190,60,0)');
    g.fillStyle = hal; g.fillRect(0, 0, 256, 384);
    const relleno = g.createLinearGradient(0, 50, 0, 340);
    relleno.addColorStop(0, '#fff6c4'); relleno.addColorStop(.42, color); relleno.addColorStop(1, '#8a4e08');
    g.strokeStyle = '#2a1606';
    if (glifo === '!') {
      const barra = () => { g.beginPath(); g.moveTo(94, 54); g.quadraticCurveTo(128, 34, 162, 54); g.lineTo(145, 250);
        g.quadraticCurveTo(128, 264, 111, 250); g.closePath(); };
      const punto = () => { g.beginPath(); g.arc(128, 306, 31, 0, Math.PI * 2); };
      for (const f of [barra, punto]) { f(); g.lineWidth = 20; g.stroke(); g.fillStyle = relleno; g.fill(); }
      g.beginPath(); g.moveTo(111, 70); g.lineTo(121, 68); g.lineTo(122, 232); g.lineTo(117, 232); g.closePath();   // brillo del lomo
      g.fillStyle = 'rgba(255,255,235,.55)'; g.fill();
    } else if (glifo === '?') {
      g.font = 'bold 330px Georgia, "Times New Roman", serif'; g.textAlign = 'center'; g.textBaseline = 'alphabetic';
      g.lineWidth = 20; g.strokeText('?', 128, 334); g.fillStyle = relleno; g.fillText('?', 128, 334);
    } else {                                                 // 'charla': globo de diálogo con tres puntos
      const x0 = 28, y0 = 96, x1 = 228, y1 = 260, r = 46;
      g.beginPath(); g.moveTo(x0 + r, y0); g.lineTo(x1 - r, y0); g.quadraticCurveTo(x1, y0, x1, y0 + r); g.lineTo(x1, y1 - r);
      g.quadraticCurveTo(x1, y1, x1 - r, y1); g.lineTo(120, y1); g.lineTo(82, 326); g.lineTo(90, y1); g.lineTo(x0 + r, y1);
      g.quadraticCurveTo(x0, y1, x0, y1 - r); g.lineTo(x0, y0 + r); g.quadraticCurveTo(x0, y0, x0 + r, y0); g.closePath();
      const papel = g.createLinearGradient(0, y0, 0, y1); papel.addColorStop(0, '#fffaf0'); papel.addColorStop(1, color);
      g.lineWidth = 14; g.stroke(); g.fillStyle = papel; g.fill();
      g.fillStyle = '#3a2410';
      for (const x of [84, 128, 172]) { g.beginPath(); g.arc(x, 178, 15, 0, Math.PI * 2); g.fill(); }
    }
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  _texAviso[clave] = { tex: t, asp: cv.width / cv.height };
  return _texAviso[clave];
}
async function capaAvisoMision(c) {
  const alto = c.alto || 2, placa = c.glifo === 'placa';
  const { tex, asp } = await texturaAvisoMision(c);
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: true, alphaTest: placa ? .2 : .12 });
  const sp = new THREE.Sprite(mat); sp.center.set(.5, 0); sp.renderOrder = 10; scene.add(sp);
  if (c.ancla) anclasDef[c.ancla] = () => sp.position.clone().add(new THREE.Vector3(0, alto * 1.05, 0));
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9;
  actualizables.push(t => {
    const sal = 1 - suave((t - (t1 - .35)) / .35), k = claves(c.op, t, 1) * sal;
    sp.visible = t >= t0 && t <= t1 && k > .01; if (!sp.visible) return;
    const late = placa ? 1 : 1 + .04 * Math.sin(t * 4.2);                    // la placa no late: solo flota
    const s = alto * Math.max(rebote((t - t0) / .55), .001) * late * (.6 + .4 * sal);
    sp.scale.set(s * asp, s, 1);
    sp.position.copy(P(c.u, c.v, (c.dy ?? 2) + Math.sin((t - t0) * 2.3) * (placa ? .05 : .12) * alto));
    mat.opacity = k * clamp((t - t0) / .15);
  });
}

// ------------------------------------------------------------------ RASTREADOR de misión: el seguimiento de objetivos del juego
// puesto EN el mapa, junto al lugar de la misión (Sprite que mira a la cámara): título dorado, una línea pequeña y los
// objetivos, que entran uno a uno en SU tiempo (cada `t` ya en tiempo local) deslizándose con un destello dorado.
// u, v, dy (pie del cartel sobre el suelo), ancho (unidades), titulo, sub, lineas [{t, texto, color}], t0, t1, op (claves),
// fuente / fuenteTitulo (url .ttf), ancla. Solo se redibuja cuando cambia lo que muestra.
async function capaRastreador(c) {
  const FT = await fuentesDelJuego(c);
  const lineas = c.lineas || [], CW = 1024, PAD = 40, H_TIT = 84, H_SUB = c.sub ? 50 : 0, H_LIN = 60;
  const CH = PAD * 2 + H_TIT + H_SUB + lineas.length * H_LIN + (lineas.length ? 14 : 0);
  const cv = document.createElement('canvas'); cv.width = CW; cv.height = CH;
  const g = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: true, alphaTest: .03 });
  const sp = new THREE.Sprite(mat); sp.center.set(.5, 0); sp.renderOrder = 11; scene.add(sp);
  const ancho = c.ancho || 8, alto = ancho * CH / CW; sp.scale.set(ancho, alto, 1);
  if (c.ancla) anclasDef[c.ancla] = () => sp.position.clone().add(new THREE.Vector3(0, alto, 0));
  const ajusta = (txt, fam, tam, max) => { g.font = `${tam}px ${fam}`;
    while (g.measureText(txt).width > max && tam > 18) { tam -= 2; g.font = `${tam}px ${fam}`; } };
  const caja = (x0, y0, x1, y1, r) => { g.beginPath(); g.moveTo(x0 + r, y0); g.arcTo(x1, y0, x1, y1, r); g.arcTo(x1, y1, x0, y1, r);
    g.arcTo(x0, y1, x0, y0, r); g.arcTo(x0, y0, x1, y0, r); g.closePath(); };
  const mezcla = (a, b, s) => '#' + new THREE.Color(a).lerp(new THREE.Color(b), s).getHexString();
  const sombraTxt = on => { g.shadowColor = 'rgba(0,0,0,.95)'; g.shadowBlur = on ? 8 : 0; g.shadowOffsetY = on ? 3 : 0; };
  const dibuja = (n, entra, flash) => {                     // n líneas visibles; la última entra (0..1) y destella (0..1)
    g.clearRect(0, 0, CW, CH); sombraTxt(false);
    caja(6, 6, CW - 6, CH - 6, 22);
    const fondo = g.createLinearGradient(0, 0, 0, CH); fondo.addColorStop(0, 'rgba(24,17,10,.88)'); fondo.addColorStop(1, 'rgba(8,6,4,.82)');
    g.fillStyle = fondo; g.fill(); g.lineWidth = 5; g.strokeStyle = 'rgba(216,162,63,.95)'; g.stroke();
    caja(18, 18, CW - 18, CH - 18, 14); g.lineWidth = 1.5; g.strokeStyle = 'rgba(246,214,140,.35)'; g.stroke();
    g.textBaseline = 'middle'; g.textAlign = 'left'; sombraTxt(true);
    let y = PAD;
    ajusta(c.titulo || '', FT.titulo, 64, CW - PAD * 2); g.fillStyle = '#ffd100'; g.fillText(c.titulo || '', PAD, y + H_TIT / 2);
    y += H_TIT;
    if (c.sub) { ajusta(c.sub, FT.cuerpo, 36, CW - PAD * 2); g.fillStyle = '#e9dcb8'; g.fillText(c.sub, PAD + 4, y + H_SUB / 2 - 6); y += H_SUB; }
    if (lineas.length) { sombraTxt(false); g.fillStyle = 'rgba(216,162,63,.55)'; g.fillRect(PAD, y + 4, CW - PAD * 2, 2); sombraTxt(true); y += 14; }
    for (let i = 0; i < n; i++) {
      const L = lineas[i], ult = i === n - 1, a = ult ? entra : 1, base = L.color || '#f2efe6';
      g.globalAlpha = a;
      g.fillStyle = ult ? mezcla(base, '#ffd100', flash) : base;
      ajusta('- ' + L.texto, FT.cuerpo, 44, CW - PAD * 2 - 20);
      g.fillText('- ' + L.texto, PAD + 14 - (1 - a) * 60, y + i * H_LIN + H_LIN / 2);
      g.globalAlpha = 1;
    }
    tex.needsUpdate = true;
  };
  let firma = '';
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9;
  actualizables.push(t => {
    const ent = suave5((t - t0) / .45), k = ent * (1 - suave((t - (t1 - .4)) / .4)) * claves(c.op, t, 1);
    sp.visible = t >= t0 && t <= t1 && k > .01; if (!sp.visible) return;
    let n = 0; while (n < lineas.length && t >= lineas[n].t) n++;
    const tu = n ? lineas[n - 1].t : -1e9, entra = clamp((t - tu) / .3), flash = clamp(1 - (t - tu) / .7);
    const f = n + ':' + Math.round(entra * 12) + ':' + Math.round(flash * 12);
    if (f !== firma) { firma = f; dibuja(n, suave(entra), flash); }
    sp.position.copy(P(c.u, c.v, (c.dy ?? 3) - (1 - ent) * .8));
    mat.opacity = k;
  });
}

// ------------------------------------------------------------------ PERGAMINO: la carta / petición que viaja por el mapa: rollo de
// papel con los bordes enrollados, cinta roja y lacre. APARECE en `de` en t0 con un saltito y espera latiendo (halo) hasta
// `parte`; vuela en arco hasta `a` en `dur` rodando sobre sí mismo (con estela de luz) y al llegar rebota y se queda tumbado
// con el lacre arriba (`queda`, por defecto) o se desvanece. de, a ([u, v]), t0, parte (s LOCAL; por defecto t0 + .3), dur,
// dy (altura de salida sobre el suelo), arco (altura extra a medio camino), tam (largo, unidades), t1 (lo quita), op (claves)
function capaPergamino(c) {
  const L = c.tam || .7, r = L * .15, queda = c.queda !== false;
  const raiz = new THREE.Group(), rollo = new THREE.Group(); raiz.add(rollo);
  const lam = col => new THREE.MeshLambertMaterial({ color: col, transparent: true });
  const mPapel = lam('#efe1bb'), mBorde = lam('#d4bd8a'), mCinta = lam('#9a1d16');
  const mLacre = new THREE.MeshLambertMaterial({ color: '#b3261e', emissive: '#3a0805', emissiveIntensity: .5, transparent: true });
  const cil = (rr, largo, mat) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(rr, rr, largo, 24), mat);
    m.rotation.z = Math.PI / 2; m.castShadow = true; return m; };              // eje largo = x local
  rollo.add(cil(r, L, mPapel));
  for (const s of [-1, 1]) { const b = cil(r * 1.22, L * .09, mBorde); b.position.x = s * L * .46; rollo.add(b); }
  rollo.add(cil(r * 1.07, L * .1, mCinta));
  const lacre = new THREE.Mesh(new THREE.CylinderGeometry(r * .5, r * .56, r * .3, 18), mLacre);
  lacre.position.y = r * 1.12; lacre.castShadow = true; rollo.add(lacre);              // arriba en reposo
  const mats = [mPapel, mBorde, mCinta, mLacre];
  const mapaHalo = texturaRadial('rgba(255,238,180,1)', 'rgba(255,210,120,0)');
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: mapaHalo, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  const estela = [];
  for (let i = 0; i < 10; i++) {
    const e = new THREE.Sprite(new THREE.SpriteMaterial({ map: mapaHalo, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    scene.add(e); estela.push(e);
  }
  scene.add(raiz, halo);
  const t0 = c.t0 || 0, parte = c.parte ?? t0 + .3, dur = c.dur || 1.6, dy = c.dy ?? 1.2, arco = c.arco ?? 3, t1 = c.t1 ?? 1e9;
  const vueltas = Math.max(1, Math.round(dur * 1.4));
  const rumbo = Math.atan2((c.a[0] - c.de[0]) * MAPA, (c.a[1] - c.de[1]) * D);   // con rotation.y = rumbo el eje largo va de través
  const enS = s => { const u = c.de[0] + (c.a[0] - c.de[0]) * s, v = c.de[1] + (c.a[1] - c.de[1]) * s;
    const h0 = suelo(c.de[0], c.de[1]) + dy, h1 = suelo(c.a[0], c.a[1]) + (queda ? r * 1.25 : dy);
    return new THREE.Vector3((u - .5) * MAPA, h0 + (h1 - h0) * s + arco * Math.sin(Math.PI * s), (v - .5) * D); };
  actualizables.push(t => {
    const s = clamp((t - parte) / dur), e = suave(s);
    const ap = suave5((t - t0) / .3), fuera = !queda && s >= 1 ? 1 - clamp((t - parte - dur) / .4) : 1;
    const quita = 1 - clamp((t - (t1 - .2)) / .2);
    const k = claves(c.op, t, 1) * fuera * ap * quita, vuela = s > 0 && s < 1;
    const vis = t >= t0 && t <= t1 && k > .01;
    raiz.visible = halo.visible = vis; estela.forEach(x => { x.visible = vis && vuela; });
    if (!vis) return;
    const p = enS(e);
    if (s <= 0) {                                                                 // espera: saltito al aparecer, luego flota
      const b = t - t0;
      p.y += Math.abs(Math.sin(b * 9)) * Math.exp(-b * 3) * .45 * L + (1 + Math.sin(b * 2.6)) * .06 * L;
    }
    if (queda && s >= 1) { const b = t - parte - dur; p.y += Math.abs(Math.sin(b * 10)) * Math.exp(-b * 6) * .3 * L; }   // rebota al caer
    raiz.position.copy(p); raiz.rotation.set(0, rumbo, 0);
    rollo.rotation.x = -e * vueltas * 2 * Math.PI;                                  // rueda; al llegar queda con el lacre arriba
    raiz.scale.setScalar(Math.max(ap, .001));
    mats.forEach(m => { m.opacity = k; m.transparent = k < .999; });
    const espera = s <= 0 ? .35 + .25 * Math.sin((t - t0) * 5) : .22;             // mientras espera, el halo late («ayuda»)
    halo.position.copy(p); halo.scale.setScalar(L * (vuela ? 2.6 : 1.6)); halo.material.opacity = k * (vuela ? .7 : espera);
    estela.forEach((x, i) => { x.position.copy(enS(suave(clamp(s - (i + 1) * .025)))); x.scale.setScalar(L * (1.6 - i * .12));
      x.material.opacity = k * .5 * (1 - i / 10); });
  });
}

// ------------------------------------------------------------------ DECRETO: la carta se DESENROLLA en su sitio y queda de pie
// (inclinada hacia atrás, de cara a `giro`): dos varillas de madera con remates de oro, el papel que sale entre ellas, título
// (MORPHEUS), líneas y firma (FRIZQT). En `sello.t` le cae de golpe el sello de tinta (`sello.texto`, p. ej. «DENEGADA») y la
// hoja da un respingo; desde `lacre.t`, un LACRE (cera oscura con el ícono del juego `lacre.icono` hundido) baja DESPACIO en
// `lacre.dur` s y se aplasta contra la hoja con su chorreón. En t1 ya se ha vuelto a enrollar (empieza .8 s antes).
// u, v, dy, ancho, alto (unidades), inclina (grados sobre el suelo; 90 = de pie), giro (grados: hacia dónde mira, como el
// `giro` de la cámara), titulo, lineas [texto], firma, sello {t, texto, color}, lacre {t, dur, icono, color}, t0, t1,
// op (claves). Tiempos de sello y lacre en segundos LOCALES (tomas.py los convierte).
async function capaDecreto(c) {
  const FT = await fuentesDelJuego(c);
  const A = c.ancho || 3, H = c.alto || 3.8, inc = (c.inclina ?? 58) * Math.PI / 180;
  const CW = 768, CH = Math.round(768 * H / A);
  // --- la hoja
  const cv = document.createElement('canvas'); cv.width = CW; cv.height = CH;
  const g = cv.getContext('2d');
  const papel = g.createLinearGradient(0, 0, CW, CH); papel.addColorStop(0, '#f1e3bd'); papel.addColorStop(.6, '#e6d09c'); papel.addColorStop(1, '#cdb078');
  g.fillStyle = papel; g.fillRect(0, 0, CW, CH);
  const r0 = rnd(17);
  for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(110,70,25,${.03 + r0() * .05})`; g.beginPath();
    g.arc(r0() * CW, r0() * CH, 2 + r0() * 14, 0, Math.PI * 2); g.fill(); }              // manchas del papel viejo
  const vin = g.createRadialGradient(CW / 2, CH / 2, CW * .25, CW / 2, CH / 2, CW * .8);
  vin.addColorStop(0, 'rgba(90,50,10,0)'); vin.addColorStop(1, 'rgba(90,50,10,.35)'); g.fillStyle = vin; g.fillRect(0, 0, CW, CH);
  g.strokeStyle = 'rgba(120,70,20,.75)'; g.lineWidth = 4; g.strokeRect(34, 34, CW - 68, CH - 68);
  g.strokeStyle = 'rgba(120,70,20,.4)'; g.lineWidth = 1.5; g.strokeRect(46, 46, CW - 92, CH - 92);
  g.textAlign = 'center'; g.textBaseline = 'middle';
  const ajusta = (txt, fam, tam, max) => { g.font = `${tam}px ${fam}`;
    while (g.measureText(txt).width > max && tam > 18) { tam -= 2; g.font = `${tam}px ${fam}`; } };
  ajusta(c.titulo || '', FT.titulo, 64, CW - 140); g.fillStyle = '#4a2208'; g.fillText(c.titulo || '', CW / 2, CH * .13);
  g.fillStyle = 'rgba(120,70,20,.6)'; g.fillRect(CW * .2, CH * .19, CW * .6, 3);
  (c.lineas || []).forEach((x, i) => { ajusta(x, FT.cuerpo, 38, CW - 150); g.fillStyle = '#2b1a0c'; g.fillText(x, CW / 2, CH * (.29 + i * .085)); });
  if (c.firma) { g.textAlign = 'left'; ajusta('— ' + c.firma, FT.cuerpo, 34, CW * .55); g.fillStyle = '#3a2410';
    g.fillText('— ' + c.firma, 70, CH * .84); }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const geo = new THREE.PlaneGeometry(A, H); geo.translate(0, H / 2, 0);           // el borde de abajo en el origen
  const mHoja = new THREE.MeshLambertMaterial({ map: tex, transparent: true, side: THREE.DoubleSide });
  const hoja = new THREE.Mesh(geo, mHoja); hoja.castShadow = true;
  const raiz = new THREE.Group(), bisagra = new THREE.Group(); raiz.add(bisagra); bisagra.add(hoja); scene.add(raiz);
  bisagra.rotation.x = -(Math.PI / 2 - inc);                                       // la parte de arriba se va hacia atrás
  // --- varillas de madera con remates de oro (la de abajo fija; la de arriba sube al desenrollarse)
  const mMadera = new THREE.MeshLambertMaterial({ color: '#4a2a12', transparent: true });
  const mOro = new THREE.MeshLambertMaterial({ color: '#d8a23f', emissive: '#3a2400', emissiveIntensity: .4, transparent: true });
  const rV = Math.max(A * .035, .07);
  const varilla = () => { const v = new THREE.Group();
    const m = new THREE.Mesh(new THREE.CylinderGeometry(rV, rV, A * 1.1, 14), mMadera); m.rotation.z = Math.PI / 2; m.castShadow = true; v.add(m);
    for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.SphereGeometry(rV * 1.6, 12, 8), mOro); b.position.x = s * A * .57; v.add(b); }
    return v; };
  const abajo = varilla(), arriba = varilla(); bisagra.add(abajo, arriba);
  // --- el sello de tinta
  let sello = null;
  if (c.sello) {
    const sc = document.createElement('canvas'); sc.width = 640; sc.height = 220;
    const s = sc.getContext('2d'), col = c.sello.color || '#b3141b', rs = rnd(23);
    s.strokeStyle = col; s.fillStyle = col; s.lineWidth = 16; s.lineJoin = 'round';
    s.strokeRect(18, 18, 604, 184); s.lineWidth = 5; s.strokeRect(40, 40, 560, 140);
    s.font = `bold 108px ${FT.titulo}`; s.textAlign = 'center'; s.textBaseline = 'middle';
    let tamS = 108; while (s.measureText(c.sello.texto || '').width > 520 && tamS > 40) { tamS -= 4; s.font = `bold ${tamS}px ${FT.titulo}`; }
    s.fillText(c.sello.texto || '', 320, 116);
    s.globalCompositeOperation = 'destination-out';                                  // tinta gastada: huecos al azar
    for (let i = 0; i < 160; i++) { s.globalAlpha = .25 + rs() * .6; s.beginPath(); s.arc(rs() * 640, rs() * 220, 1 + rs() * 6, 0, Math.PI * 2); s.fill(); }
    s.globalAlpha = 1; s.globalCompositeOperation = 'source-over';
    const st = new THREE.CanvasTexture(sc); st.colorSpace = THREE.SRGBColorSpace;
    const mS = new THREE.MeshBasicMaterial({ map: st, transparent: true, depthWrite: false, opacity: 0 });
    sello = new THREE.Mesh(new THREE.PlaneGeometry(A * .82, A * .82 * 220 / 640), mS);
    sello.position.set(0, H * .5, .02); sello.renderOrder = 8; bisagra.add(sello);
  }
  // --- el lacre: cera oscura con el ícono hundido + el chorreón que se abre al aplastarse
  let lacre = null, chorro = null;
  if (c.lacre) {
    const ic = c.lacre.icono ? await cargarImg(c.lacre.icono).catch(() => null) : null;
    const lc = document.createElement('canvas'); lc.width = lc.height = 512;
    const l = lc.getContext('2d'), colL = c.lacre.color || '#1d0f14', rl = rnd(31);
    l.beginPath();                                                                    // borde irregular de cera
    for (let i = 0; i <= 40; i++) { const a = i / 40 * Math.PI * 2, rr = 228 + (rl() - .5) * 22;
      i ? l.lineTo(256 + Math.cos(a) * rr, 256 + Math.sin(a) * rr) : l.moveTo(256 + Math.cos(a) * rr, 256 + Math.sin(a) * rr); }
    l.closePath();
    const cera = l.createRadialGradient(200, 190, 20, 256, 256, 250);
    cera.addColorStop(0, '#5a3040'); cera.addColorStop(.5, colL); cera.addColorStop(1, '#060305');
    l.fillStyle = cera; l.fill();
    l.lineWidth = 14; l.strokeStyle = 'rgba(0,0,0,.55)'; l.beginPath(); l.arc(256, 256, 176, 0, Math.PI * 2); l.stroke();
    l.lineWidth = 5; l.strokeStyle = 'rgba(255,190,200,.22)'; l.beginPath(); l.arc(256, 256, 186, Math.PI * 1.1, Math.PI * 1.7); l.stroke();
    if (ic) { l.save(); l.beginPath(); l.arc(256, 256, 160, 0, Math.PI * 2); l.clip(); l.globalAlpha = .9; l.drawImage(ic, 96, 96, 320, 320);
      l.globalAlpha = 1; l.globalCompositeOperation = 'multiply'; l.fillStyle = 'rgba(120,40,60,.75)'; l.fillRect(96, 96, 320, 320); l.restore(); }
    const bri = l.createRadialGradient(190, 170, 4, 190, 170, 120);                    // brillo de la cera
    bri.addColorStop(0, 'rgba(255,255,255,.35)'); bri.addColorStop(1, 'rgba(255,255,255,0)'); l.fillStyle = bri; l.fillRect(0, 0, 512, 512);
    const lt = new THREE.CanvasTexture(lc); lt.colorSpace = THREE.SRGBColorSpace;
    const R = A * .15;
    lacre = new THREE.Group();
    const canto = new THREE.Mesh(new THREE.CylinderGeometry(R * .97, R, R * .22, 32), new THREE.MeshLambertMaterial({ color: colL, transparent: true }));
    canto.rotation.x = Math.PI / 2; canto.castShadow = true;
    const cara = new THREE.Mesh(new THREE.CircleGeometry(R, 40), new THREE.MeshLambertMaterial({ map: lt, transparent: true, alphaTest: .05 }));
    cara.position.z = R * .115; lacre.add(canto, cara); lacre.position.set(A * .27, H * .17, 0); bisagra.add(lacre);
    chorro = new THREE.Mesh(new THREE.CircleGeometry(R * 1.35, 9), new THREE.MeshLambertMaterial({ color: colL, transparent: true }));
    chorro.position.set(A * .27, H * .17 - R * .25, .012); chorro.scale.set(1, 1.25, 1); bisagra.add(chorro);
  }
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, cierra = t1 - .8, todos = [mHoja, mMadera, mOro];
  if (c.ancla) anclasDef[c.ancla] = () => raiz.position.clone().add(new THREE.Vector3(0, H * Math.sin(inc) + .3, 0));
  actualizables.push(t => {
    const ap = suave5((t - t0) / .75) * (1 - suave5((t - cierra) / .7)), k = claves(c.op, t, 1);
    const vis = t >= t0 && t <= t1 && k > .01 && ap > .005;
    raiz.visible = vis; if (!vis) return;
    const p = P(c.u, c.v, (c.dy ?? 0) + rV);
    let salto = 0;
    if (c.sello && t >= c.sello.t) { const b = t - c.sello.t; salto = Math.sin(b * 28) * Math.exp(-b * 9) * .12; }   // el respingo del golpe
    raiz.position.copy(p); raiz.rotation.set(0, (c.giro || 0) * Math.PI / 180, 0);
    bisagra.rotation.x = -(Math.PI / 2 - inc) + salto;
    const h = Math.max(ap, .02);
    hoja.scale.set(1, h, 1); tex.repeat.set(1, h); tex.offset.set(0, 0);              // asoma la parte de abajo de la hoja
    arriba.position.y = H * h; arriba.rotation.x = -ap * 9;                            // la varilla de arriba sube rodando
    todos.forEach(m => { m.opacity = k; m.transparent = k < .999; });
    if (sello) {
      const b = t - c.sello.t, e = suave5(b / .16);
      sello.visible = b >= 0 && h > .55; sello.scale.setScalar(1.9 - .9 * e); sello.rotation.z = -.2 + (1 - e) * .12;
      sello.material.opacity = k * .9 * e;
    }
    if (lacre) {
      const L = c.lacre, d = Math.max(L.dur || 1.6, .2), s = clamp((t - L.t) / d), e = suave(s), b = t - L.t - d;
      lacre.visible = t >= L.t - .05 && h > .3;
      lacre.position.z = .02 + (1 - e) * A * .9;                                       // baja despacio hacia la hoja
      lacre.position.y = H * .17 + (1 - e) * A * .25;
      const aplasta = b > 0 ? Math.sin(Math.min(b, .35) / .35 * Math.PI) * .18 : 0;
      lacre.scale.set((1 + (1 - e) * .25) * (1 + aplasta), (1 + (1 - e) * .25) * (1 + aplasta), 1 - aplasta * 2.2);
      lacre.rotation.z = (1 - e) * .9;                                                 // gira despacio mientras baja
      lacre.children.forEach(m => { m.material.opacity = k * suave((t - L.t + .05) / .3); });
      chorro.visible = b > 0 && h > .3; chorro.scale.set(suave(b / .3), suave(b / .3) * 1.25, 1); chorro.material.opacity = k;
    }
  });
}

// ------------------------------------------------------------------ LANZAMIENTO: la BARRA DE LANZAMIENTO del juego puesta en el
// mapa (Sprite que mira a la cámara): marco oscuro con borde plateado, el ícono a la izquierda, el relleno AMARILLO avanza de t0
// a t0+dur con el nombre del hechizo encima y, al completarse, destella en VERDE (como en el juego) y se va en .6 s.
// modo 'llegada': el destello de la Piedra de hogar donde apareces (resplandor, onda que se abre por el suelo y chispas que
// suben girando) en t0. u, v, dy, ancho, texto, icono (url), t0, dur, t1, color (llegada), op (claves), ancla
async function capaLanzamiento(c) {
  const t0 = c.t0 ?? 0, op = t => claves(c.op, t, 1);
  if (c.modo === 'llegada') {
    const col = c.color || '#9fdcff', rr = rnd(c.semilla || 41);
    const mapa = texturaRadial('rgba(235,248,255,1)', 'rgba(120,190,255,0)');
    const nucleo = new THREE.Sprite(new THREE.SpriteMaterial({ map: mapa, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    const onda = new THREE.Mesh(new THREE.RingGeometry(.82, 1, 64).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: col, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, side: THREE.DoubleSide }));
    onda.renderOrder = 6; scene.add(nucleo, onda);
    const chispas = [];
    for (let i = 0; i < 26; i++) {
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: mapa, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, color: col }));
      scene.add(sp); chispas.push({ sp, a: rr() * 6.28, r: .3 + rr() * .9, h: 1.2 + rr() * 2.2, d: rr() * .35, f: .6 + rr() * .6 });
    }
    if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, 2);
    actualizables.push(t => {
      const b = t - t0, k = op(t), vis = b >= 0 && b < 2.2 && k > .01;
      nucleo.visible = onda.visible = vis; chispas.forEach(x => { x.sp.visible = vis; }); if (!vis) return;
      const p = P(c.u, c.v, 0);
      nucleo.position.copy(p).y += 1.2; nucleo.scale.setScalar(1 + 5 * suave5(b / .25) - 2.5 * suave(b / 1.2));
      nucleo.material.opacity = k * (1 - suave((b - .15) / 1.1));
      onda.position.copy(p).y += .08; onda.scale.setScalar(.3 + 4.2 * suave(b / .9)); onda.material.opacity = k * .9 * (1 - suave(b / .9));
      chispas.forEach(x => { const s = clamp((b - x.d) / (1.4 * x.f)); x.sp.visible = s > 0 && s < 1;
        const a = x.a + s * 5, rad = x.r * (1 - s * .6);
        x.sp.position.set(p.x + Math.cos(a) * rad, p.y + .2 + x.h * suave(s), p.z + Math.sin(a) * rad);
        x.sp.scale.setScalar(.35 * (1 - s) + .05); x.sp.material.opacity = k * (1 - s); });
    });
    return;
  }
  const FT = await fuentesDelJuego(c);
  const ic = c.icono ? await cargarImg(c.icono).catch(() => null) : null;
  const CW = 1024, CH = 176, cv = document.createElement('canvas'); cv.width = CW; cv.height = CH;
  const g = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: true, alphaTest: .03 });
  const sp = new THREE.Sprite(mat); sp.center.set(.5, 0); sp.renderOrder = 11; scene.add(sp);
  const ancho = c.ancho || 5, alto = ancho * CH / CW; sp.scale.set(ancho, alto, 1);
  if (c.ancla) anclasDef[c.ancla] = () => sp.position.clone().add(new THREE.Vector3(0, alto, 0));
  const X0 = 196, X1 = CW - 16, Y0 = 52, Y1 = 128;
  const dibuja = (f, fin) => {                                     // f: 0..1 lleno · fin: 0..1 destello verde
    g.clearRect(0, 0, CW, CH);
    if (ic) { g.fillStyle = '#000'; g.fillRect(8, 8, 160, 160); g.drawImage(ic, 14, 14, 148, 148);
      g.lineWidth = 6; g.strokeStyle = '#c9c9c9'; g.strokeRect(11, 11, 154, 154); }
    g.fillStyle = 'rgba(0,0,0,.78)'; g.fillRect(X0, Y0, X1 - X0, Y1 - Y0);
    const w = (X1 - X0 - 8) * f;
    const gr = g.createLinearGradient(0, Y0, 0, Y1);
    if (fin > 0) { gr.addColorStop(0, '#9dff9d'); gr.addColorStop(.5, '#00e000'); gr.addColorStop(1, '#007a00'); }
    else { gr.addColorStop(0, '#ffe680'); gr.addColorStop(.5, '#ffb300'); gr.addColorStop(1, '#a86a00'); }
    g.fillStyle = gr; g.fillRect(X0 + 4, Y0 + 4, w, Y1 - Y0 - 8);
    if (f > 0 && f < 1) { const ch = g.createRadialGradient(X0 + 4 + w, (Y0 + Y1) / 2, 2, X0 + 4 + w, (Y0 + Y1) / 2, 40);
      ch.addColorStop(0, 'rgba(255,255,220,.95)'); ch.addColorStop(1, 'rgba(255,220,120,0)'); g.fillStyle = ch;
      g.fillRect(X0 + w - 40, Y0 - 10, 88, Y1 - Y0 + 20); }                       // la chispa del borde que avanza
    if (fin > 0) { g.fillStyle = `rgba(255,255,255,${.6 * fin})`; g.fillRect(X0, Y0, X1 - X0, Y1 - Y0); }
    g.lineWidth = 7; g.strokeStyle = '#d6d6d6'; g.strokeRect(X0 - 2, Y0 - 2, X1 - X0 + 4, Y1 - Y0 + 4);
    g.lineWidth = 2; g.strokeStyle = 'rgba(0,0,0,.8)'; g.strokeRect(X0 + 3, Y0 + 3, X1 - X0 - 6, Y1 - Y0 - 6);
    g.textAlign = 'center'; g.textBaseline = 'middle'; let tam = 52; g.font = `${tam}px ${FT.cuerpo}`;
    while (g.measureText(c.texto || '').width > X1 - X0 - 40 && tam > 20) { tam -= 2; g.font = `${tam}px ${FT.cuerpo}`; }
    g.lineJoin = 'round'; g.lineWidth = 8; g.strokeStyle = 'rgba(0,0,0,.95)'; g.strokeText(c.texto || '', (X0 + X1) / 2, (Y0 + Y1) / 2 + 2);
    g.fillStyle = '#ffffff'; g.fillText(c.texto || '', (X0 + X1) / 2, (Y0 + Y1) / 2 + 2);
    tex.needsUpdate = true;
  };
  const dur = c.dur || 3, t1 = c.t1 ?? t0 + dur + .6;
  let firma = '';
  actualizables.push(t => {
    const ent = suave5((t - t0) / .35), k = ent * (1 - suave((t - (t1 - .45)) / .45)) * op(t);
    sp.visible = t >= t0 && t <= t1 && k > .01; if (!sp.visible) return;
    const f = clamp((t - t0) / dur), fin = t >= t0 + dur ? clamp(1 - (t - t0 - dur) / .5) * .8 + .2 : 0;
    const q = Math.round(f * 240) + ':' + Math.round(fin * 10);
    if (q !== firma) { firma = q; dibuja(f, fin); }
    const pulso = t >= t0 + dur ? 1 + .12 * Math.sin(Math.min(t - t0 - dur, .3) / .3 * Math.PI) : 1;
    sp.scale.set(ancho * pulso, alto * pulso, 1);
    sp.position.copy(P(c.u, c.v, (c.dy ?? 2) - (1 - ent) * .5));
    mat.opacity = k;
  });
}

// ------------------------------------------------------------------ EMPALIZADA: estacas afiladas que BROTAN una tras otra a lo largo
// de una línea (el cerco de un asedio), inclinadas hacia `centro` (hacia fuera con inclina < 0), de alturas algo distintas;
// cada `cadaFuego` estacas una lleva antorcha, que se enciende en `fuego` (s LOCAL) y titila. Siguen a suelo(): suben y bajan
// con la losa. ruta [[u, v]…], paso (unidades entre estacas), alto, grosor, t0, dur (en dur han brotado todas), centro [u, v],
// inclina (grados), fuego, cadaFuego, color (madera), punta (color), semilla, op (claves), ancla
function capaEmpalizada(c) {
  const { pts, total } = polilinea(c.ruta, .1);
  const paso = c.paso || .35, alto = c.alto || 1.1, gros = c.grosor || .09, r = rnd(c.semilla || 9);
  const mMadera = new THREE.MeshLambertMaterial({ color: c.color || '#4a2e18', transparent: true });
  const mPunta = new THREE.MeshLambertMaterial({ color: c.punta || '#c9a578', transparent: true });
  const geoT = new THREE.CylinderGeometry(gros, gros * 1.15, alto * .82, 7); geoT.translate(0, alto * .41, 0);
  const geoP = new THREE.ConeGeometry(gros, alto * .2, 7); geoP.translate(0, alto * .92, 0);
  const mapaFuego = texturaRadial('rgba(255,210,110,1)', 'rgba(255,90,0,0)');
  const est = [];
  let i = 0;
  for (let d = paso * .5; d < total; d += paso, i++) {
    const a = muestra(pts, d), gr = new THREE.Group();
    const tr = new THREE.Mesh(geoT, mMadera), pu = new THREE.Mesh(geoP, mPunta);
    tr.castShadow = pu.castShadow = true; gr.add(tr, pu); gr.rotation.order = 'YXZ'; scene.add(gr);
    const cen = c.centro || a, ang = Math.atan2((cen[0] - a[0]) * MAPA, (cen[1] - a[1]) * D);
    let fuego = null;
    if (c.fuego != null && i % (c.cadaFuego || 4) === 1) {
      fuego = new THREE.Sprite(new THREE.SpriteMaterial({ map: mapaFuego, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
      scene.add(fuego);
    }
    est.push({ gr, u: a[0], v: a[1], ang, alt: .8 + r() * .4, gir: (r() - .5) * .3, fuego, f: r() * 6.28 });
  }
  const t0 = c.t0 || 0, dur = c.dur || 1.5, n = est.length, inc = (c.inclina ?? 22) * Math.PI / 180;
  if (c.ancla) anclasDef[c.ancla] = () => { const q = c.centro || c.ruta[0]; return P(q[0], q[1], alto * 1.6); };
  actualizables.push(t => {
    const k = claves(c.op, t, 1);
    [mMadera, mPunta].forEach(m => { m.opacity = k; m.transparent = k < .999; });
    est.forEach((e, j) => {
      const ts = t0 + dur * (n > 1 ? j / (n - 1) : 0), b = t - ts;
      const vis = b >= 0 && k > .01; e.gr.visible = vis; if (e.fuego) e.fuego.visible = false; if (!vis) return;
      const h = alto * e.alt * Math.max(rebote(b / .45), .001);
      e.gr.position.copy(P(e.u, e.v, 0)); e.gr.position.y -= (1 - suave(b / .25)) * alto * .3;   // sale de la tierra
      e.gr.scale.set(1, e.alt * Math.max(rebote(b / .45), .001), 1);
      e.gr.rotation.set(inc + e.gir * .4, e.ang + e.gir, 0);
      if (e.fuego && c.fuego != null && t >= c.fuego) {
        const fk = suave((t - c.fuego - j * .015) / .3) * k;
        const top = h * .98, s = Math.sin(inc);
        e.fuego.visible = fk > .01;
        e.fuego.position.set(e.gr.position.x + Math.sin(e.ang) * s * top, e.gr.position.y + Math.cos(inc) * top + .18,
                             e.gr.position.z + Math.cos(e.ang) * s * top);
        e.fuego.scale.setScalar(.55 + .12 * Math.sin(t * 17 + e.f) + .06 * Math.sin(t * 29 + e.f * 2));
        e.fuego.material.opacity = fk * (.85 + .15 * Math.sin(t * 23 + e.f));
      }
    });
  });
}

// ====== wow_bandas_9dic K6c (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ PENDÓN DE GUERRA (2-dic, K6c wow_bandas_9dic)
// «La orden del Señor de la Guerra»: un pendón de guerra con travesaño CAE del cielo y se CLAVA en el papel como una lanza
// (el asta entra un palmo, cimbrea y el paño da un latigazo) y luego ondea. No es la banderola de `bandera` (marca lugares)
// ni el `estandarte` que se desenrolla (K6b). Emblema = PNG con su color (escudo de la Horda) o 'montana'. `intensidad`
// (claves 0-1) enciende el emblema (emissive) y un halo delante de él: «la capital de la Horda» se ilumina.
// Campos: u, v, alto (5), t0 (empieza a caer), cae (s hasta clavarse, .45), t1, dy, giro, inclina (grados del asta ya
// clavada, 5), color (paño), orla (oro), emblema (url | 'montana'), emblemaColor, brilloColor, haloColor, intensidad, ancla
async function capaPendon(c) {
  const alto = c.alto || 5, k = alto / 5, ancho = alto * .36, largo = alto * .56, yBar = alto - .3 * k, yTop = yBar - .05 * k;
  const cv = document.createElement('canvas'), ce = document.createElement('canvas');
  cv.width = ce.width = 256; cv.height = ce.height = 384;
  const g = cv.getContext('2d'), ge = ce.getContext('2d');
  const forma = q => { q.beginPath(); q.moveTo(0, 0); q.lineTo(256, 0); q.lineTo(256, 300); q.lineTo(128, 384); q.lineTo(0, 300); q.closePath(); };
  const base = new THREE.Color(c.color || '#3a0f0c'), tono = m => '#' + base.clone().multiplyScalar(m).getHexString();
  forma(g); g.save(); g.clip();
  const gr = g.createLinearGradient(0, 0, 256, 0);
  gr.addColorStop(0, tono(.55)); gr.addColorStop(.5, tono(1)); gr.addColorStop(1, tono(.65));
  g.fillStyle = gr; g.fillRect(0, 0, 256, 384);
  g.fillStyle = 'rgba(0,0,0,.09)'; for (let y = 0; y < 384; y += 5) g.fillRect(0, y, 256, 2);        // trama del tejido
  ge.fillStyle = '#000'; ge.fillRect(0, 0, 256, 384);
  if (c.emblema === 'montana') {
    const monte = q => { q.beginPath(); q.moveTo(46, 236); q.lineTo(108, 92); q.lineTo(140, 150); q.lineTo(162, 118); q.lineTo(212, 236);
      q.closePath(); q.fill(); };
    g.fillStyle = c.emblemaColor || '#100b08'; monte(g); ge.fillStyle = c.brilloColor || '#ff6a3a'; monte(ge);
  } else if (c.emblema) {
    try {
      const im = await cargarImg(c.emblema), h = 196, w = h * im.width / im.height;
      g.drawImage(im, 128 - w / 2, 150 - h / 2, w, h); ge.drawImage(im, 128 - w / 2, 150 - h / 2, w, h);
    } catch (e) { console.warn('pendon: ' + e.message); }
  }
  g.strokeStyle = c.orla || '#d8a63a'; g.lineWidth = 16; forma(g); g.stroke(); g.restore();
  const tex = new THREE.CanvasTexture(cv), texE = new THREE.CanvasTexture(ce);
  tex.colorSpace = texE.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const grupo = new THREE.Group();
  const madera = new THREE.MeshLambertMaterial({ color: '#3a2716' });
  const oro = new THREE.MeshLambertMaterial({ color: c.orla || '#d8a63a', emissive: '#2a1a00' });
  const asta = new THREE.Mesh(new THREE.CylinderGeometry(.07 * k, .1 * k, alto, 8), madera); asta.position.y = alto / 2;
  const punta = new THREE.Mesh(new THREE.ConeGeometry(.16 * k, .55 * k, 8), oro); punta.position.y = alto + .27 * k;
  const barra = new THREE.Mesh(new THREE.CylinderGeometry(.055 * k, .055 * k, ancho + .5 * k, 8), madera);
  barra.rotation.z = Math.PI / 2; barra.position.set(0, yBar, .12 * k);
  grupo.add(asta, punta, barra);
  for (const s of [-1, 1]) {                       // remates dorados del travesaño
    const b = new THREE.Mesh(new THREE.ConeGeometry(.09 * k, .28 * k, 8), oro);
    b.rotation.z = -s * Math.PI / 2; b.position.set(s * (ancho / 2 + .36 * k), yBar, .12 * k); grupo.add(b);
  }
  const geo = new THREE.PlaneGeometry(ancho, largo, 10, 16), p = geo.attributes.position, x0 = [];
  for (let i = 0; i < p.count; i++) x0.push([p.getX(i), .5 - p.getY(i) / largo]);   // x y fracción s (0 arriba → 1 punta)
  const paño = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map: tex, emissiveMap: texE, emissive: '#ffffff', emissiveIntensity: 0,
    side: THREE.DoubleSide, transparent: true, alphaTest: .5 }));
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(c.haloColor || 'rgba(255,90,50,1)', 'rgba(255,60,20,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  halo.renderOrder = 8;
  for (const m of [asta, barra, paño]) m.castShadow = true;
  grupo.add(paño, halo); scene.add(grupo);
  if (c.ancla) anclasDef[c.ancla] = () => grupo.position.clone().add(new THREE.Vector3(0, alto * 1.08, 0));
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, cae = c.cae || .45, giro = (c.giro || 0) * Math.PI / 180;
  const inc = (c.inclina ?? 5) * Math.PI / 180;
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1; grupo.visible = vis; if (!vis) return;
    const fc = clamp((t - t0) / cae), e = t - t0 - cae;                       // fc: caída 0 → 1 · e ≥ 0: ya clavado
    grupo.position.copy(P(c.u, c.v, claves(c.dy, t, 0) - .35 * k));            // clavado: un palmo del asta dentro del papel
    grupo.position.y += (1 - fc * fc) * alto * 2.4;                            // cae acelerando
    const cim = e > 0 ? Math.exp(-e * 4.5) * Math.sin(e * 24) * .14 : 0;       // cimbreo del asta al clavarse
    grupo.rotation.set(0, giro, inc * clamp(e / .15) + cim);
    const lat = e < 0 ? 1.3 : 1 + 1.8 * Math.exp(-e * 3);                       // latigazo del paño al clavarse
    for (let i = 0; i < p.count; i++) {
      const [x, s] = x0[i], amp = .16 * k * s * lat;
      p.setXYZ(i, x, yTop - s * largo, .14 * k + Math.sin(x * 2.2 / k + s * 5.5 - t * 3.1) * amp + Math.sin(s * 9 - t * 4.3) * .03 * k * s);
    }
    p.needsUpdate = true; geo.computeVertexNormals();
    const ki = claves(c.intensidad, t, 0);
    paño.material.emissiveIntensity = 1.4 * ki;
    halo.visible = ki > .01; halo.material.opacity = .6 * ki * (.85 + .15 * Math.sin(t * 3));
    halo.position.set(0, yTop - .39 * largo, .4 * k); halo.scale.setScalar(ancho * 2.2);
  });
}

// ------------------------------------------------------------------ RULETA (2-dic, K6c wow_bandas_9dic)
// «Aparece en uno de N lugares al azar»: aros numerados (I, II…) brotan en los puntos del mapa y una ficha (pergamino
// enrollado con cinta y lacre de Roca Negra) salta de uno a otro como bola de ruleta hasta caer en uno; el aro donde cae
// late y destella. La ficha y los aros van sobre el suelo REAL (suben con las losas).
// Campos: puntos [[u,v],…], numeros (por defecto romanos), offs [[du,dv]|null,…] (dónde va el número; por defecto al sur),
// radio, color, t0 (brotan los aros, uno cada `cada` s), op (claves: aros), tam (ficha), camina [[t,u,v],…] (dos claves
// seguidas en el mismo punto = quieta y flotando; distintas = salto en arco con un giro), dy (claves, altura de la ficha,
// 1.1), zoom (claves, escala de la ficha), giro (grados de la ficha), t1 (se va la ficha), seVa (true), ancla
function capaRuleta(c) {
  const R = c.radio || 1.5, col = new THREE.Color(c.color || '#ffd27a'), t0 = c.t0 || 0, t1 = c.t1 ?? 1e9, cada = c.cada ?? .15;
  const tam = c.tam || 1, ROM = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  const aros = c.puntos.map(([u, v], i) => {
    const aro = new THREE.Mesh(new THREE.RingGeometry(R * .8, R, 64), new THREE.MeshBasicMaterial({ color: col, transparent: true,
      depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    aro.rotation.x = -Math.PI / 2; aro.renderOrder = 7;
    const halo = new THREE.Mesh(new THREE.CircleGeometry(R * 1.7, 48), new THREE.MeshBasicMaterial({ map: texturaRadial(), color: col,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
    halo.rotation.x = -Math.PI / 2; halo.renderOrder = 6;
    const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128;
    const g = cv.getContext('2d'), txt = (c.numeros || ROM)[i];
    g.font = 'bold 96px Georgia, serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 14; g.lineJoin = 'round'; g.strokeStyle = '#1a0f06'; g.strokeText(txt, 128, 68);
    g.fillStyle = '#' + col.getHexString(); g.fillText(txt, 128, 68);
    const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
    const num = new THREE.Mesh(new THREE.PlaneGeometry(R * 2, R), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false }));
    num.rotation.x = -Math.PI / 2; num.renderOrder = 8;
    scene.add(aro, halo, num);
    return { u, v, aro, halo, num, off: (c.offs && c.offs[i]) || [0, R * 1.55 / D], ts: t0 + i * cada };
  });
  // la ficha: pergamino enrollado, pomos de madera, cinta roja y lacre con la montaña de Roca Negra
  const ficha = new THREE.Group(), mats = [];
  const mat = o => { const m = new THREE.MeshLambertMaterial(o); mats.push(m); return m; };
  const papel = mat({ color: '#efe0b8' }), madera = mat({ color: '#5a3a1e' }), cinta = mat({ color: '#8e1b14' });
  const rollo = new THREE.Mesh(new THREE.CylinderGeometry(.24, .24, 1.3, 20), papel); rollo.rotation.z = Math.PI / 2; rollo.castShadow = true;
  const labio = new THREE.Mesh(new THREE.BoxGeometry(1.26, .02, .3), papel); labio.position.set(0, -.12, .3); labio.rotation.x = .5;
  ficha.add(rollo, labio);
  for (const s of [-1, 1]) {
    const pm = new THREE.Mesh(new THREE.CylinderGeometry(.12, .12, .14, 12), madera); pm.rotation.z = Math.PI / 2; pm.position.x = s * .72;
    const bo = new THREE.Mesh(new THREE.SphereGeometry(.09, 10, 8), madera); bo.position.x = s * .84;
    ficha.add(pm, bo);
  }
  const lazo = new THREE.Mesh(new THREE.TorusGeometry(.25, .035, 8, 24), cinta); lazo.rotation.y = Math.PI / 2; ficha.add(lazo);
  const cs = document.createElement('canvas'); cs.width = cs.height = 128; const gs = cs.getContext('2d');
  gs.fillStyle = '#8e1410'; gs.beginPath(); gs.arc(64, 64, 62, 0, 6.29); gs.fill();
  gs.strokeStyle = '#5a0a08'; gs.lineWidth = 8; gs.beginPath(); gs.arc(64, 64, 50, 0, 6.29); gs.stroke();
  gs.fillStyle = '#4a0806'; gs.beginPath(); gs.moveTo(30, 88); gs.lineTo(56, 36); gs.lineTo(70, 58); gs.lineTo(80, 46); gs.lineTo(100, 88);
  gs.closePath(); gs.fill();
  const tl = new THREE.CanvasTexture(cs); tl.colorSpace = THREE.SRGBColorSpace;
  const lacreLado = mat({ color: '#7a120e' });
  const lacre = new THREE.Mesh(new THREE.CylinderGeometry(.17, .19, .06, 24), [lacreLado, mat({ map: tl }), lacreLado]);
  lacre.position.y = .27; ficha.add(lacre);
  const destello = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(), color: col, blending: THREE.AdditiveBlending,
    depthWrite: false, transparent: true }));
  destello.renderOrder = 9;
  scene.add(ficha, destello);
  if (c.ancla) anclasDef[c.ancla] = () => ficha.position.clone().add(new THREE.Vector3(0, .8 * tam, 0));
  const K = c.camina || [[t0, c.puntos[0][0], c.puntos[0][1]]];
  const mismo = (a, b) => a[1] === b[1] && a[2] === b[2];
  const caidas = [];                               // [t, aro, u, v]: cada salto que termina
  for (let i = 1; i < K.length; i++) {
    if (mismo(K[i - 1], K[i])) continue;
    let mejor = -1, dm = 1e9;
    aros.forEach((a, j) => { const d = Math.hypot((a.u - K[i][1]) * MAPA, (a.v - K[i][2]) * D); if (d < dm) { dm = d; mejor = j; } });
    caidas.push([K[i][0], dm < R * 2 ? mejor : -1, K[i][1], K[i][2]]);
  }
  const donde = t => {                             // u, v, suelo, arco y giro de la ficha en t
    const quieta = (u, v) => ({ u, v, base: suelo(u, v), h: 0, gira: 0, salta: false });
    if (t <= K[0][0]) return quieta(K[0][1], K[0][2]);
    for (let i = 0; i < K.length - 1; i++) {
      const [ta, ua, va] = K[i], [tb, ub, vb] = K[i + 1];
      if (t > tb) continue;
      if (mismo(K[i], K[i + 1])) return quieta(ua, va);
      const s = suave((t - ta) / Math.max(tb - ta, 1e-3)), L = Math.hypot((ub - ua) * MAPA, (vb - va) * D);
      const h0 = suelo(ua, va), h1 = suelo(ub, vb);  // suelo en línea recta entre los extremos: sin saltos al cruzar una losa
      return { u: ua + (ub - ua) * s, v: va + (vb - va) * s, base: h0 + (h1 - h0) * s, h: (.6 + L * .12) * tam * Math.sin(Math.PI * s),
               gira: s * 6.2832, salta: true };
    }
    const z = K[K.length - 1]; return quieta(z[1], z[2]);
  };
  actualizables.push(t => {
    const q = donde(t), opA = claves(c.op, t, 1);
    aros.forEach((a, j) => {
      const e = t - a.ts, k = e <= 0 ? 0 : rebote(e / .5), fa = clamp(e / .25) * opA, vis = fa > .01;
      a.aro.visible = a.halo.visible = a.num.visible = vis; if (!vis) return;
      let pulso = 0;
      for (const [tm, jm] of caidas) if (jm === j && t >= tm) pulso = Math.max(pulso, 1 - clamp((t - tm) / .5));
      const aqui = !q.salta && t >= K[0][0] && t <= t1 && Math.hypot((q.u - a.u) * MAPA, (q.v - a.v) * D) < R * .6 ? .8 : 0;
      const b = Math.max(pulso, aqui), pos = P(a.u, a.v, .14);
      a.aro.position.copy(pos); a.halo.position.copy(pos); a.halo.position.y -= .02;
      a.aro.scale.setScalar(Math.max(k, 1e-3) * (1 + .14 * pulso));
      a.aro.material.opacity = fa * (.55 + .45 * b); a.halo.material.opacity = fa * (.25 + .5 * b);
      a.num.position.set(pos.x + a.off[0] * MAPA, pos.y + .04, pos.z + a.off[1] * D);
      a.num.scale.setScalar(Math.max(k, 1e-3)); a.num.material.opacity = fa;
    });
    const tA = K[0][0], vis = t >= tA && t <= t1;
    ficha.visible = vis;
    if (vis) {
      const ent = suave5((t - tA) / .5), sale = c.seVa === false ? 1 : clamp((t1 - t) / .45);
      const bob = q.salta ? 0 : .12 * tam * Math.sin(t * 2.6);
      ficha.position.set((q.u - .5) * MAPA, q.base + claves(c.dy, t, 1.1) + q.h + bob, (q.v - .5) * D);
      ficha.rotation.set(0, (c.giro ?? 20) * Math.PI / 180 + q.gira, Math.sin(t * 1.7) * .08);
      ficha.scale.setScalar(Math.max(ent * claves(c.zoom, t, 1) * tam, 1e-3));
      // three r160: `transparent` entra en el programa (OPAQUE fuerza alfa 1); sin needsUpdate la ficha, compilada opaca en
      // «documentos», no se desvanecería al irse (desaparecería de golpe)
      for (const m of mats) { const tr = sale < .999; if (m.transparent !== tr) { m.transparent = tr; m.needsUpdate = true; } m.opacity = sale; }
    }
    destello.visible = false;
    for (const [tm, , u, v] of caidas) {
      const e = t - tm;
      if (e >= 0 && e < .45 && t <= t1) {
        destello.visible = true; destello.position.copy(P(u, v, .5));
        destello.scale.setScalar(R * 3 * (.5 + e / .45)); destello.material.opacity = .9 * (1 - e / .45);
      }
    }
  });
}

// ====== wow_bandas_9dic K7 (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// AURA (2-dic; UNA sola para K7 y K8): el glow de una losa (auraLosa) suelto, para lo que sube sin ser losa (un DIORAMA):
// cinta de luz alrededor de `poligono` y filete en el borde de arriba. Dos modos:
//  · DIORAMA (K7): `relieve` = las MISMAS claves 0-1 del diorama (toma() las pasa a local) + `zocalo` (el del diorama): se
//    enciende y su filete sube con el bloque (k = suave(relieve), como la malla; y = zocalo · k · .85).
//  · A MANO (K8): `k` (claves 0-1, la enciende) e `y` (claves, altura del filete), en segundos LOCALES (toma() no los
//    convierte). Si la capa trae `relieve`, manda el modo DIORAMA.
// Comunes: poligono, color ('#ffc65a'), ancho (2.2), op (claves, intensidad), base (altura del halo de fuera; sin `base`
// queda a .9, como el de las losas; con el diorama sobre un mapa plano, .06 = a ras del papel, no flota).
function capaAura(c) {
  const m = auraLosa(c.poligono, c.color || '#ffc65a', c.ancho || 2.2), u = m.userData.u;
  if (c.base !== undefined) {
    u.uB = { value: c.base };
    m.material.vertexShader = m.material.vertexShader.replace('uniform float uY;', 'uniform float uY, uB;').replace(': .9;', ': uB;');
    m.material.needsUpdate = true;
  }
  actualizables.push(t => {
    let k, y;
    if (c.relieve !== undefined) { k = suave(clamp(claves(c.relieve, t, 0))); y = (c.zocalo ?? .9) * k * .85; }
    else { k = clamp(claves(c.k, t, 0)); y = claves(c.y, t, 0); }
    k *= clamp(claves(c.op, t, 1));
    m.visible = k > .01;
    u.uK.value = k * (.85 + .15 * Math.sin(t * 2.4));
    u.uY.value = y;
  });
}

// CUEVA con RAYOS X: la boca de una cueva brota al pie de un diorama y su recorrido se ve A TRAVÉS de la roca (luz sin prueba
// de profundidad) hasta una runa del fondo que sube en columna a la superficie (la runa de Mazthoril que te sube con Haleh).
// t0 · color · op (claves, apaga todo) ·
//   boca  {u, v, dt, dur, ancho, giro (hacia dónde mira el hueco: 0 = sur, 90 = este), roca, nieve (gorros, true), semilla}
//   tunel {ruta [[u, v]…], dt, dur, hondo (fracción del alto del suelo: .3 = muy por debajo de la cima), ancho}
//   runa  {u, v, dt, dur, radio, pulsos [dt…] (onda que se abre), semilla}
//   sube  {dt, dur, alto (sobre la superficie)}: columna de anillos que suben + orbe que asciende + luz
// Todos los dt van desde t0.
function capaCueva(c) {
  const col = new THREE.Color(c.color || '#8fd0ff'), t0 = c.t0 || 0, hondo = c.tunel?.hondo ?? .3;
  const yH = (u, v) => suelo(u, v) * hondo + .15;                   // altura del túnel y de la runa: dentro de la montaña
  const aditivo = (o = {}) => Object.assign({ transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false }, o);
  // --- boca: arco de rocas con gorros de nieve, hueco negro y resplandor azul (se ilumina cuando el túnel se enciende)
  let boca = null;
  if (c.boca) {
    const B = c.boca, r = rnd(B.semilla || 9), an = B.ancho || 1.5, Rr = an * .75, g = new THREE.Group();
    const mR = new THREE.MeshLambertMaterial({ color: B.roca || '#5f6b7c', flatShading: true });
    const mN = new THREE.MeshLambertMaterial({ color: '#eef4fb', flatShading: true });
    const roca = (x, y, z, rad, nieve) => {
      const m = new THREE.Mesh(new THREE.DodecahedronGeometry(rad, 0), mR);   // forma con escala (mover vértices abre grietas)
      m.position.set(x, y, z); m.scale.set(1 + r() * .45, .75 + r() * .4, .85 + r() * .35); m.rotation.set(r() * 6.28, r() * 6.28, r() * 6.28);
      m.castShadow = m.receiveShadow = true; g.add(m);
      if (nieve && B.nieve !== false) { const s = new THREE.Mesh(new THREE.IcosahedronGeometry(rad * .8, 1), mN);
        s.position.set(x, y + rad * .55, z); s.scale.set(1.15, .32, 1.1); s.castShadow = true; g.add(s); }
    };
    for (let i = 0; i <= 8; i++) { const a = i / 8 * Math.PI;
      roca(Math.cos(a) * Rr, Math.sin(a) * Rr * 1.15 + .1, (r() - .5) * .2, an * (.3 + r() * .1), Math.sin(a) > .45); }
    for (let i = 0; i < 6; i++) roca((r() - .5) * an * 2.6, an * (.5 + r() * .9), -.5 - r() * .9, an * (.45 + r() * .2), true);
    const hueco = new THREE.Mesh(new THREE.CircleGeometry(Rr * .92, 24, 0, Math.PI), new THREE.MeshBasicMaterial({ color: '#04060b' }));
    hueco.position.set(0, .1, -.12); g.add(hueco);
    const brillo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(150,215,255,1)', 'rgba(80,160,255,0)'),
      blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, color: col }));
    brillo.position.set(0, Rr * .45, .05); brillo.scale.setScalar(Rr * 1.8); g.add(brillo);
    g.visible = false; scene.add(g);
    boca = { g, brillo, B };
  }
  // --- túnel: tubo de luz que se dibuja de la boca al fondo, con pulsos que corren hacia dentro y la cabeza brillante
  let tun = null;
  if (c.tunel) {
    const T = c.tunel, { pts } = polilinea(T.ruta, .4);
    const U = { uC: { value: col }, uK: { value: 0 }, uHasta: { value: 0 }, uT: { value: 0 } };
    const vs = `varying vec2 vU; varying float vF;
      void main(){ vU = uv; vec4 mv = modelViewMatrix * vec4(position, 1.); vec3 n = normalize(normalMatrix * normal);
        vF = abs(dot(n, normalize(-mv.xyz))); gl_Position = projectionMatrix * mv; }`;
    const fs = halo => `varying vec2 vU; varying float vF; uniform vec3 uC; uniform float uK, uHasta, uT;
      void main(){ if (vU.x > uHasta) discard;
        float guion = .55 + .45 * smoothstep(.35, .65, fract(vU.x * 16. - uT * 1.4));
        float cabeza = exp(-pow((uHasta - vU.x) * 28., 2.)) * 1.6;
        float a = (${halo ? '.22' : '.9'} * guion + cabeza) * pow(vF, ${halo ? '2.' : '.8'});
        gl_FragColor = vec4(uC * a * uK, 1.); }`;
    const mk = halo => new THREE.ShaderMaterial(aditivo({ uniforms: U, vertexShader: vs, fragmentShader: fs(halo) }));
    const m1 = new THREE.Mesh(new THREE.BufferGeometry(), mk(false)), m2 = new THREE.Mesh(new THREE.BufferGeometry(), mk(true));
    m1.renderOrder = 13; m2.renderOrder = 12; m1.frustumCulled = m2.frustumCulled = false; m1.visible = m2.visible = false;
    scene.add(m2, m1);
    tun = { T, pts, U, m1, m2, ver: -1 };
  }
  const rehaz = () => {                                   // el suelo cambia mientras el diorama sube: el túnel lo sigue
    const curva = new THREE.CatmullRomCurve3(tun.pts.map(([u, v]) => new THREE.Vector3((u - .5) * MAPA, yH(u, v), (v - .5) * D)));
    const segs = Math.max(32, tun.pts.length * 3), w = tun.T.ancho || .24;
    tun.m1.geometry.dispose(); tun.m2.geometry.dispose();
    tun.m1.geometry = new THREE.TubeGeometry(curva, segs, w, 8, false);
    tun.m2.geometry = new THREE.TubeGeometry(curva, segs, w * 2.8, 8, false);
    tun.ver = verSuelo;
  };
  // --- runa: anillo de runas que gira, halo y onda que se abre en cada pulso
  let runa = null;
  if (c.runa) {
    const Rn = c.runa, R = Rn.radio || 1.1;
    const disco = new THREE.Mesh(new THREE.CircleGeometry(R, 64), new THREE.MeshBasicMaterial(aditivo({ map: texturaRunas(Rn.semilla || 7, '#bfe8ff'), color: col })));
    const halo = new THREE.Mesh(new THREE.CircleGeometry(R * 2.6, 48), new THREE.MeshBasicMaterial(aditivo({
      map: texturaRadial('rgba(150,215,255,1)', 'rgba(80,160,255,0)'), color: col })));
    const onda = new THREE.Mesh(new THREE.RingGeometry(R * .9, R, 64), new THREE.MeshBasicMaterial(aditivo({ color: col, side: THREE.DoubleSide })));
    for (const [m, o] of [[halo, 13], [disco, 14], [onda, 14]]) { m.rotation.x = -Math.PI / 2; m.renderOrder = o; m.visible = false; scene.add(m); }
    runa = { Rn, R, disco, halo, onda, sup: 0 };
  }
  // --- sube: columna de luz de la runa a la superficie y más arriba, orbe que asciende y luz que ilumina la roca
  let sube = null;
  if (c.sube && runa) {
    const S = c.sube, R = runa.R, geo = new THREE.CylinderGeometry(R * .45, R * .7, 1, 32, 1, true); geo.translate(0, .5, 0);
    const U = { uC: { value: col }, uK: { value: 0 }, uT: { value: 0 } };
    const mat = new THREE.ShaderMaterial(aditivo({ uniforms: U, side: THREE.DoubleSide,
      vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `varying vec2 vU; uniform vec3 uC; uniform float uK, uT;
        void main(){ float franja = .45 + .55 * smoothstep(.3, .7, fract(vU.y * 5. - uT * 1.8));      // anillos que SUBEN
          float a = pow(1. - vU.y, 1.3) * franja * (.75 + .25 * sin(vU.x * 37. + uT * 4.));
          gl_FragColor = vec4(uC * a * uK * 1.1, 1.); }` }));
    const columna = new THREE.Mesh(geo, mat); columna.renderOrder = 14; columna.frustumCulled = false; columna.visible = false; scene.add(columna);
    const orbe = new THREE.Sprite(new THREE.SpriteMaterial(aditivo({ map: texturaRadial('rgba(235,248,255,1)', 'rgba(120,190,255,0)') })));
    orbe.renderOrder = 15; orbe.visible = false; scene.add(orbe);
    const luz = new THREE.PointLight(col, 0, 14, 1.6); scene.add(luz);
    sube = { S, columna, U, orbe, luz };
  }
  actualizables.push(t => {
    const op = clamp(claves(c.op, t, 1)), e = t - t0;
    if (boca) {
      const { g, brillo, B } = boca, k = rebote((e - (B.dt || 0)) / (B.dur || .6)) * op;
      g.visible = k > .002;
      if (g.visible) {
        g.position.copy(P(B.u, B.v, 0)); g.position.y -= .05; g.rotation.y = (B.giro ?? 90) * Math.PI / 180; g.scale.setScalar(Math.max(k, .001));
        const lit = tun ? suave((e - (c.tunel.dt || 0)) / .4) : 0;
        brillo.material.opacity = (.25 + .75 * lit) * (.8 + .2 * Math.sin(t * 5)) * op;
      }
    }
    if (tun) {
      const T = tun.T, f = suave((e - (T.dt || 0)) / (T.dur || 1.2)), vis = f > .001 && op > .01;
      tun.m1.visible = tun.m2.visible = vis;
      if (vis) { if (tun.ver !== verSuelo) rehaz(); tun.U.uHasta.value = f * 1.0001; tun.U.uK.value = op; tun.U.uT.value = t; }
    }
    let pR = null;
    if (runa) {
      const { Rn, disco, halo, onda } = runa, x = (e - (Rn.dt || 0)) / (Rn.dur || .6), k = suave5(x) * op;
      pR = P(Rn.u, Rn.v, 0); runa.sup = pR.y; pR.y = yH(Rn.u, Rn.v) + .02;
      disco.visible = halo.visible = k > .01;
      if (disco.visible) {
        disco.position.copy(pR); halo.position.copy(pR); halo.position.y -= .01;
        disco.rotation.z = e * .9; disco.scale.setScalar(.55 + .45 * rebote(x));
        disco.material.opacity = k * (.85 + .15 * Math.sin(t * 6)); halo.material.opacity = k * .6;
      }
      let ko = 0, so = 1;
      for (const p of (Rn.pulsos || [])) { const xp = (e - p) / .7; if (xp >= 0 && xp < 1) { ko = (1 - xp) * op; so = 1 + xp * 2.6; } }
      onda.visible = ko > .01 && k > .01;
      if (onda.visible) { onda.position.copy(pR); onda.scale.setScalar(so); onda.material.opacity = ko; }
    }
    if (sube && pR) {
      const { S, columna, U, orbe, luz } = sube, x = (e - (S.dt || 0)) / (S.dur || .9), k = suave(x) * op;
      const H = Math.max(.5, runa.sup - pR.y + (S.alto || 5));
      columna.visible = k > .01;
      if (columna.visible) { columna.position.copy(pR); columna.scale.set(1, Math.max(H * suave(x * 1.6), .01), 1); U.uK.value = k; U.uT.value = t; }
      const ko = (x > 0 ? 1 : 0) * (1 - suave((x - 1) / .6)) * op;      // el orbe sube con la columna y se apaga arriba
      orbe.visible = ko > .01;
      if (orbe.visible) {
        orbe.position.copy(pR); orbe.position.y += (runa.sup - pR.y + .8) * suave(x / .8);
        orbe.scale.setScalar(1.4 * (1 + .15 * Math.sin(t * 9))); orbe.material.opacity = ko;
      }
      luz.position.copy(orbe.position); luz.intensity = 40 * Math.max(ko, k * .5);
    }
  });
}

// CADENA: «cerrar la cadena de misiones», literal. Eslabones de metal que se forjan uno a uno, alternados a 90°, en arco
// entre los puntos de la cadena (tramos encadenados que siguen a las losas), y al cerrarse un destello la recorre de punta a
// punta y estalla en el último eslabón. t0 · tramos [{de, a, dt, dur, arco (altura del medio), curva (desvío lateral)}] ·
// color · eslabon (largo, unidades) · dy · op (claves) · cierre (dt del destello; por defecto al terminar el último tramo)
function capaCadena(c) {
  const t0 = c.t0 || 0, e = c.eslabon || 1.3, dy = c.dy ?? .5, base = new THREE.Color(c.color || '#d9a441');
  const geo = new THREE.TorusGeometry(e * .3, e * .085, 6, 16); geo.scale(1.5, 1, 1);          // eslabón ovalado, largo en X
  const mat = new THREE.MeshPhongMaterial({ color: '#ffffff', specular: '#fff1c2', shininess: 70, emissive: base.clone().multiplyScalar(.18) });
  const tramos = (c.tramos || []).map(T => {
    const [a, b] = [T.de, T.a], L0 = Math.hypot((b[0] - a[0]) * MAPA, (b[1] - a[1]) * D) || 1, ar = T.arco ?? 2;
    const n = Math.max(2, Math.round((L0 + 8 / 3 * ar * ar / L0) / (e * .65)));      // largo del arco / paso de eslabón
    const m = new THREE.InstancedMesh(geo, mat, n); m.castShadow = true; m.frustumCulled = false; m.renderOrder = 6; m.visible = false;
    for (let i = 0; i < n; i++) m.setColorAt(i, base);
    scene.add(m);
    return { T, a, b, n, m };
  });
  const fin = tramos.length ? Math.max(...tramos.map(q => (q.T.dt || 0) + (q.T.dur || 1))) : 0, cierre = c.cierre ?? fin;
  const total = tramos.reduce((s, q) => s + q.n, 0) || 1;
  const chispa = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,240,190,1)', 'rgba(255,190,80,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  chispa.renderOrder = 9; chispa.visible = false; scene.add(chispa);
  const Mx = new THREE.Matrix4(), Q = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), S = new THREE.Vector3(),
        X = new THREE.Vector3(1, 0, 0), cl = new THREE.Color(), blanco = new THREE.Color('#fff4cf');
  actualizables.push(t => {
    const op = clamp(claves(c.op, t, 1)), et = t - t0;
    let idx = 0, ultimo = null;
    for (const q of tramos) {
      const A = P(q.a[0], q.a[1], dy), B = P(q.b[0], q.b[1], dy), Mm = A.clone().add(B).multiplyScalar(.5), ln = A.distanceTo(B);
      const lat = new THREE.Vector3(-(B.z - A.z), 0, B.x - A.x).normalize();
      Mm.y += 2 * (q.T.arco ?? 2); Mm.addScaledVector(lat, (q.T.curva || 0) * ln);
      const curva = new THREE.QuadraticBezierCurve3(A, Mm, B), dur = q.T.dur || 1, x0 = (et - (q.T.dt || 0)) / dur;
      let vivos = 0;
      for (let i = 0; i < q.n; i++) {
        const s = i / (q.n - 1), k = rebote((x0 - s) * dur / .22) * op;               // cada eslabón cae en su sitio (.22 s)
        if (k <= .002) { Mx.makeScale(1e-4, 1e-4, 1e-4); q.m.setMatrixAt(i, Mx); continue; }
        vivos++;
        const p = curva.getPointAt(s), tg = curva.getTangentAt(s).normalize();
        Q.setFromUnitVectors(X, tg); Q2.setFromAxisAngle(X, i % 2 ? Math.PI / 2 : 0); Q.multiply(Q2);
        p.y += (1 - Math.min(k, 1)) * .8;
        S.setScalar(Math.max(k, 1e-3)); Mx.compose(p, Q, S); q.m.setMatrixAt(i, Mx);
        const pulso = Math.exp(-Math.pow((et - cierre) * 3.2 - (idx + i) / total * 2.2, 2) * 4);   // destello que la recorre
        cl.copy(base).lerp(blanco, clamp(pulso)); q.m.setColorAt(i, cl);
        if (i === q.n - 1 && k > .5) ultimo = p;
      }
      q.m.instanceMatrix.needsUpdate = true; if (q.m.instanceColor) q.m.instanceColor.needsUpdate = true;
      q.m.visible = vivos > 0;
      idx += q.n;
    }
    const xf = (et - fin) / .7;
    chispa.visible = !!ultimo && xf >= 0 && xf < 1 && op > .01;
    if (chispa.visible) { chispa.position.copy(ultimo); chispa.scale.setScalar(2.5 + 5 * suave(xf)); chispa.material.opacity = (1 - xf) * op; }
  });
}

// ====== wow_bandas_9dic K3 (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ FICHA, TOOLTIP y GUARDIÁN (2-dic-2026, K3 de wow_bandas_9dic)
// Tres piezas nuevas para «dirigir» una toma sobre el mapa de papel. Sus marcas de tiempo van en t0 / t / t1 para que
// tomas.py (toma()) las pase solas a tiempo local; op = claves de salida. (Las HUELLAS de K3 usan capaHuellas, que ya existe.)
//
// giro de la cámara en el instante t, sacado de E.camara con la MISMA curva que camaraEn (las capas se actualizan ANTES
// que la cámara: leer camera.rotation daría el cuadro anterior). Sirve para que una pieza mire siempre a cámara.
function giroCamara(t) {
  const k = E.camara || []; if (!k.length) return 0;
  if (E.curva !== false && k.length > 2) return curvaMono(k.map(q => q.t), k.map(q => q.giro ?? 0), t);
  let i = 0;
  while (i < k.length - 2 && t > k[i + 1].t) i++;
  const a = k[i], b = k[Math.min(i + 1, k.length - 1)];
  const s = b.t > a.t ? (b.lineal ? clamp((t - a.t) / (b.t - a.t)) : suave((t - a.t) / (b.t - a.t))) : 0;
  return (a.giro || 0) + ((b.giro || 0) - (a.giro || 0)) * s;
}
function rectRedondo(g, x, y, w, h, r) {
  g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r);
  g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath();
}

// FICHA: pieza de tablero que SUBE del mapa en un punto (un maestro de vuelo): pedestal de piedra, asta y un medallón
// esmaltado con aro dorado y las ALAS del maestro de vuelo pintadas en canvas, que mira siempre a cámara y flota apenas.
// u, v, t0 (sube con rebote; el polvo va aparte), t (destella y da un saltito: «llegaste»), t1 (se encoge y se hunde),
// color (esmalte), oro (aro y adornos), emblemaColor (alas), piedra (pedestal), alto (3), op (claves), dy, ancla.
function texturaFicha(c) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 512;
  const g = cv.getContext('2d'), base = new THREE.Color(c.color || '#2f5fd0'), hex = k => '#' + k.getHexString();
  const crema = c.emblemaColor || '#f6e7c1', tinta = '#1a1006';
  const fo = g.createRadialGradient(200, 170, 20, 256, 256, 256);                // esmalte con brillo arriba y viñeta
  fo.addColorStop(0, hex(base.clone().offsetHSL(0, 0, .16))); fo.addColorStop(.7, hex(base)); fo.addColorStop(1, hex(base.clone().multiplyScalar(.45)));
  g.fillStyle = fo; g.beginPath(); g.arc(256, 256, 256, 0, 6.2832); g.fill();
  g.strokeStyle = c.oro || '#f2c862'; g.lineWidth = 12; g.beginPath(); g.arc(256, 256, 222, 0, 6.2832); g.stroke();
  g.strokeStyle = 'rgba(20,12,4,.55)'; g.lineWidth = 3; g.beginPath(); g.arc(256, 256, 208, 0, 6.2832); g.stroke();
  g.lineJoin = 'round'; g.lineCap = 'round';
  const pinta = () => { g.strokeStyle = tinta; g.lineWidth = 16; g.stroke(); g.fillStyle = crema; g.fill(); };
  const ala = s => {
    g.save(); g.translate(256, 250); g.scale(s, 1); g.beginPath(); g.moveTo(16, 8);
    g.bezierCurveTo(60, -86, 150, -112, 204, -72);
    g.lineTo(180, -42); g.lineTo(200, -28); g.lineTo(168, 0); g.lineTo(188, 16); g.lineTo(148, 42); g.lineTo(162, 60); g.lineTo(110, 72);
    g.bezierCurveTo(70, 72, 32, 50, 16, 8); g.closePath(); g.restore();
  };
  for (const s of [1, -1]) {
    ala(s); pinta();
    g.save(); ala(s); g.clip(); g.strokeStyle = 'rgba(26,16,6,.45)'; g.lineWidth = 5;        // vetas de las plumas
    for (const [x, y] of [[172, -52], [160, -14], [150, 26], [118, 60]]) {
      g.beginPath(); g.moveTo(256 + s * 40, 258); g.lineTo(256 + s * x, 250 + y); g.stroke(); }
    g.restore();
  }
  g.beginPath(); g.moveTo(256, 176); g.lineTo(288, 252); g.lineTo(256, 366); g.lineTo(224, 252); g.closePath(); pinta();
  g.fillStyle = c.oro || '#f2c862'; g.beginPath(); g.arc(256, 238, 14, 0, 6.2832); g.fill();
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function capaFicha(c) {
  const alto = c.alto || 3, R = alto * .3, col = new THREE.Color(c.color || '#2f5fd0'), tr = c.op !== undefined;
  const tex = texturaFicha(c);
  const g = new THREE.Group(), cab = new THREE.Group(), mats = [];
  const malla = (geo, mat) => { const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; mats.push(mat); return m; };
  const piedra = new THREE.MeshStandardMaterial({ color: c.piedra || '#4a4036', roughness: .95, flatShading: true, transparent: tr });
  const base = malla(new THREE.CylinderGeometry(R * .55, R * .72, .32, 12), piedra); base.position.y = .16; g.add(base);
  const hAsta = Math.max(.3, alto - 2 * R);
  const asta = malla(new THREE.CylinderGeometry(.07, .09, hAsta, 8), new THREE.MeshStandardMaterial({ color: '#3a2a18', roughness: .8, transparent: tr }));
  asta.position.y = .3 + hAsta / 2; g.add(asta);
  const frente = malla(new THREE.CircleGeometry(R, 48), new THREE.MeshStandardMaterial({ map: tex, emissive: '#ffffff', emissiveMap: tex,
    emissiveIntensity: 0, roughness: .5, metalness: .15, transparent: tr }));
  frente.position.z = R * .06; cab.add(frente);
  const dorso = malla(new THREE.CircleGeometry(R, 48), new THREE.MeshStandardMaterial({ color: '#4a3416', roughness: .6, metalness: .4, transparent: tr }));
  dorso.rotation.y = Math.PI; dorso.position.z = -R * .06; cab.add(dorso);
  const aro = malla(new THREE.TorusGeometry(R, R * .1, 10, 56), new THREE.MeshStandardMaterial({ color: c.oro || '#d8a63a', roughness: .3,
    metalness: .75, transparent: tr }));
  cab.add(aro);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,244,210,1)', 'rgba(255,200,120,0)'), color: col,
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0 }));
  halo.position.z = -R * .3; halo.renderOrder = 6; cab.add(halo);
  g.add(cab); scene.add(g);
  if (c.ancla) anclasDef[c.ancla] = () => g.position.clone().add(new THREE.Vector3(0, alto + .4, 0));
  const t0 = c.t0 ?? 0, tk = c.t ?? 1e9, t1 = c.t1 ?? 1e9, fase = (c.u * 37 + c.v * 91) % 6.28;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), sube = suave5((t - t0) / .7), sale = suave((t - t1) / .6);
    g.visible = t >= t0 && op > .01 && sale < .995; if (!g.visible) return;
    g.position.copy(P(c.u, c.v, c.dy || 0)); g.position.y -= (1 - sube) * alto * 1.1 + sale * alto * .5;
    g.scale.setScalar(Math.max(1e-3, (.25 + .75 * rebote((t - t0) / .7)) * (1 - sale)));
    const e = t - tk, salto = e > 0 && e < .5 ? Math.sin(e / .5 * Math.PI) * R * .5 : 0;
    cab.position.y = alto - R + Math.sin(t * 2.2 + fase) * .07 + salto;
    cab.rotation.set(0, giroCamara(t) * Math.PI / 180, 0);
    const fl = e > 0 && e < .9 ? Math.sin(e / .9 * Math.PI) : 0;
    frente.material.emissiveIntensity = fl * .8;
    halo.material.opacity = (fl * .9 + .15) * op; halo.scale.setScalar(R * (3 + fl * 3.5));
    if (tr) mats.forEach(m => { m.opacity = op; });
  });
}

// TOOLTIP: el recuadro de información DEL PROPIO JUEGO (azul marino, borde plateado, título blanco y líneas de color) que
// flota sobre un punto del mapa, unido al suelo por un hilo plateado con un punto de luz. En `t` la línea `tacha` (índice
// en `lineas`) se TACHA con un trazo dorado de izquierda a derecha (.45 s) y se apaga a gris: «no pide X». Siempre nítido:
// escribe profundidad (alphaTest) para que el desenfoque no lo lave.
// u, v, dy (3: altura de su borde inferior), alto (3.6), titulo, lineas [[texto, color]…], tacha (índice; -1 = ninguna),
// t0 (salta de un punto), t, t1 (se encoge en .3 s), op (claves).
function capaTooltip(c) {
  const lineas = c.lineas || [], PAD = 38, TT = 62, TL = 46, SEP = 16;
  const fuente = (px, b) => `${b ? 'bold ' : ''}${px}px "Friz Quadrata TT", Georgia, "Times New Roman", serif`;
  const cv = document.createElement('canvas'), g = cv.getContext('2d');
  g.font = fuente(TT, true); let ancho = g.measureText(c.titulo || '').width;
  g.font = fuente(TL, false); for (const [tx] of lineas) ancho = Math.max(ancho, g.measureText(tx).width);
  cv.width = Math.ceil(ancho + PAD * 2 + 16); cv.height = Math.ceil(PAD * 2 + TT + lineas.length * (TL + SEP));
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const gris = new THREE.Color('#8a8a8a');
  const pinta = k => {                                       // k = avance del tachado (0-1)
    const Wc = cv.width, Hc = cv.height;
    g.clearRect(0, 0, Wc, Hc);
    rectRedondo(g, 4, 4, Wc - 8, Hc - 8, 18);
    const fo = g.createLinearGradient(0, 0, 0, Hc); fo.addColorStop(0, 'rgba(12,16,44,.95)'); fo.addColorStop(1, 'rgba(4,6,22,.95)');
    g.fillStyle = fo; g.fill(); g.lineWidth = 5; g.strokeStyle = '#b9bdc9'; g.stroke();
    rectRedondo(g, 12, 12, Wc - 24, Hc - 24, 12); g.lineWidth = 2; g.strokeStyle = 'rgba(255,255,255,.16)'; g.stroke();
    g.textBaseline = 'middle'; g.textAlign = 'left'; g.lineJoin = 'round';
    const texto = (tx, x, y, col) => { g.lineWidth = 7; g.strokeStyle = 'rgba(0,0,0,.85)'; g.strokeText(tx, x, y); g.fillStyle = col; g.fillText(tx, x, y); };
    g.font = fuente(TT, true); texto(c.titulo || '', PAD, PAD + TT * .5, '#ffffff');
    g.font = fuente(TL, false);
    lineas.forEach(([tx, col], i) => {
      const y = PAD + TT + SEP + i * (TL + SEP) + TL * .5, tachada = i === c.tacha && k > 0;
      texto(tx, PAD, y, tachada ? new THREE.Color(col || '#ffffff').lerp(gris, k).getStyle() : (col || '#ffffff'));
      if (!tachada) return;
      const x0 = PAD - 10, x1 = x0 + (g.measureText(tx).width + 20) * k;
      g.lineCap = 'round';
      g.beginPath(); g.moveTo(x0, y + 2); g.lineTo(x1, y - 2); g.lineWidth = 13; g.strokeStyle = '#1a1006'; g.stroke();
      g.beginPath(); g.moveTo(x0, y + 2); g.lineTo(x1, y - 2); g.lineWidth = 6; g.strokeStyle = '#ffd100'; g.stroke();
    });
    tex.needsUpdate = true;
  };
  pinta(0);
  const asp = cv.width / cv.height, alto = c.alto || 3.6, dy = c.dy ?? 3;
  const spr = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: true, alphaTest: .02, fog: false }));
  spr.center.set(.5, 0); spr.renderOrder = 10; scene.add(spr);
  const hgeo = new THREE.CylinderGeometry(.035, .035, 1, 6, 1, true); hgeo.translate(0, .5, 0);
  const hilo = new THREE.Mesh(hgeo, new THREE.MeshBasicMaterial({ color: '#c8ccd8', transparent: true, depthWrite: false }));
  hilo.renderOrder = 9; scene.add(hilo);
  const punto = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,255,255,1)', 'rgba(190,205,255,0)'),
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
  punto.renderOrder = 9; scene.add(punto);
  const t0 = c.t0 ?? 0, tk = c.t ?? 1e9, t1 = c.t1 ?? 1e9;
  let ultimo = 0;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), ent = clamp((t - t0) / .4), sal = suave((t - t1) / .3);
    const vis = t >= t0 && sal < .995 && op > .01;
    spr.visible = hilo.visible = punto.visible = vis; if (!vis) return;
    const q = c.tacha >= 0 ? Math.round(suave((t - tk) / .45) * 30) : 0;
    if (q !== ultimo) { ultimo = q; pinta(q / 30); }
    const s = Math.max(1e-3, (.3 + .7 * rebote(ent)) * (1 - sal)), base = P(c.u, c.v, 0), h = dy * suave(ent / .7) * (1 - sal);
    spr.position.copy(base); spr.position.y += h + Math.sin(t * 1.6) * .05;
    spr.scale.set(alto * asp * s, alto * s, 1); spr.material.opacity = op * Math.min(1, ent * 3);
    hilo.position.copy(base); hilo.scale.set(1, Math.max(1e-3, h), 1); hilo.material.opacity = .8 * op;
    punto.position.copy(base); punto.position.y += .12; punto.scale.setScalar(1.1 * (1 - sal)); punto.material.opacity = op;
  });
}

// GUARDIÁN: dos OJOS encendidos que se abren en la oscuridad de un punto del mapa (la boca de una cueva o de una puerta
// DIBUJADA en el papel), sin modelo: el guardián sigue escondido. Se abren de una rendija en t0, suben apenas, laten,
// parpadean una vez en `t` y se cierran en t1; un halo y una luz de su color tiñen el papel alrededor.
// u, v, dy (.6), ancho (1.8: de un rabillo al otro; alto = ancho·.375), t0, t, t1, color ('#ffc04a'), luz (30), op (claves).
function texturaOjosGuardian(color) {
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 192;
  const g = cv.getContext('2d'), col = new THREE.Color(color), hex = '#' + col.getHexString();
  const centro = '#' + col.clone().lerp(new THREE.Color('#ffffff'), .75).getHexString();
  // ojo derecho en +x: el rabillo INTERIOR (hacia la nariz, -x) va más bajo que el exterior = mirada de enojo; el izquierdo, en espejo
  const ojo = () => { g.beginPath(); g.moveTo(-80, 12); g.quadraticCurveTo(-4, -46, 80, -26); g.quadraticCurveTo(14, 30, -80, 12); g.closePath(); };
  for (const [cx, s] of [[150, -1], [362, 1]]) {
    g.save(); g.translate(cx, 104); g.scale(s, 1);
    g.shadowColor = hex; g.shadowBlur = 30; g.fillStyle = hex; ojo(); g.fill(); g.fill();
    g.shadowBlur = 0; g.save(); g.scale(.6, .45); g.translate(4, -4); ojo(); g.fillStyle = centro; g.fill(); g.restore();
    g.restore();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function capaGuardian(c) {
  const color = c.color || '#ffc04a', ancho = c.ancho || 1.8, alto = ancho * .375;
  const ojos = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaOjosGuardian(color), transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false }));
  ojos.renderOrder = 9; scene.add(ojos);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,236,190,1)', 'rgba(255,170,60,0)'),
    color: new THREE.Color(color), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0 }));
  halo.renderOrder = 8; scene.add(halo);
  const luz = new THREE.PointLight(color, 0, 16, 1.6); scene.add(luz);
  const t0 = c.t0 ?? 0, tk = c.t ?? 1e9, t1 = c.t1 ?? 1e9;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), abre = suave5((t - t0) / .35), cierra = suave((t - t1) / .25);
    const vis = t >= t0 && op > .01 && cierra < .995;
    ojos.visible = halo.visible = vis; if (!vis) { luz.intensity = 0; return; }
    const e = t - tk, parpadeo = e > 0 && e < .28 ? Math.abs(Math.cos(e / .28 * Math.PI)) : 1;
    const late = .85 + .15 * Math.sin((t - t0) * 5.2), k = abre * (1 - cierra) * op;
    const pos = P(c.u, c.v, (c.dy ?? .6) * (.5 + .5 * suave((t - t0) / .8)));
    ojos.position.copy(pos);
    ojos.scale.set(ancho * (.9 + .1 * abre), Math.max(1e-3, alto * abre * (1 - cierra) * Math.max(.04, parpadeo)), 1);
    ojos.material.opacity = Math.min(1, late * op * 1.1);
    halo.position.copy(pos); halo.scale.setScalar(ancho * 2.6 * (.6 + .4 * abre));
    halo.material.opacity = .55 * k * late;
    luz.position.copy(pos); luz.position.y += .5; luz.intensity = (c.luz ?? 30) * k * late;
  });
}

// ====== wow_bandas_9dic K6a (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ SIGNO de misión: UNA sola capa para K5, K6a y K9 de
// wow_bandas_9dic (3-dic; sustituye la `capaSigno` de K5 y el «!» de `objeto` forma='exclamacion' de K9). El «!» / «?» del
// juego o el globo de charla, de pie sobre el mapa y mirando siempre a la cámara (Sprite). Dorado en degradado con contorno
// café y halo; entra con rebote, flota y late; al irse se encoge. Escribe profundidad (alphaTest): nítido con el desenfoque.
// u, v, dy (altura del PIE sobre el suelo, número o claves: sube con la losa o el diorama), alto (unidades),
// glifo '!' | '?' | 'charla', color (relleno), t0, t1, op (claves), ancla, fase (desfase del flote y del latido; 0 = K5)
// camina [[t, u, v], …]: el pie va de un punto al siguiente (suave por tramo; antes de la 1.ª clave, en la 1.ª)
// zoom (claves: escala extra, p. ej. el «?» late con un nombre)
// texto: placa del juego bajo el signo (letra FRIZQT, amarillo de título de misión) que entra tras el rebote y se recoge
// cuando el signo echa a andar · fuente (url .ttf de la placa)
// Con los parámetros de K5 (u, v, dy número, alto, glifo, color, t0, t1, op, ancla) da EXACTAMENTE lo mismo que la de K5.
const _texSigno = {};
function texturaSigno(glifo, color) {
  const clave = glifo + color; if (_texSigno[clave]) return _texSigno[clave];
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 384;
  const g = cv.getContext('2d');
  const hal = g.createRadialGradient(128, 200, 8, 128, 200, 128);
  hal.addColorStop(0, 'rgba(255,214,110,.42)'); hal.addColorStop(1, 'rgba(255,190,60,0)');
  g.fillStyle = hal; g.fillRect(0, 0, 256, 384);
  const relleno = g.createLinearGradient(0, 50, 0, 340);
  relleno.addColorStop(0, '#fff6c4'); relleno.addColorStop(.42, color); relleno.addColorStop(1, '#8a4e08');
  g.lineJoin = 'round'; g.strokeStyle = '#2a1606';
  if (glifo === '!') {
    const barra = () => { g.beginPath(); g.moveTo(94, 54); g.quadraticCurveTo(128, 34, 162, 54); g.lineTo(145, 250);
      g.quadraticCurveTo(128, 264, 111, 250); g.closePath(); };
    const punto = () => { g.beginPath(); g.arc(128, 306, 31, 0, Math.PI * 2); };
    for (const f of [barra, punto]) { f(); g.lineWidth = 20; g.stroke(); g.fillStyle = relleno; g.fill(); }
    g.beginPath(); g.moveTo(111, 70); g.lineTo(121, 68); g.lineTo(122, 232); g.lineTo(117, 232); g.closePath();   // brillo del lomo
    g.fillStyle = 'rgba(255,255,235,.55)'; g.fill();
  } else if (glifo === '?') {
    g.font = 'bold 330px Georgia, "Times New Roman", serif'; g.textAlign = 'center'; g.textBaseline = 'alphabetic';
    g.lineWidth = 20; g.strokeText('?', 128, 334); g.fillStyle = relleno; g.fillText('?', 128, 334);
  } else {                                                   // 'charla': globo de diálogo con tres puntos
    const x0 = 28, y0 = 96, x1 = 228, y1 = 260, r = 46;
    g.beginPath(); g.moveTo(x0 + r, y0); g.lineTo(x1 - r, y0); g.quadraticCurveTo(x1, y0, x1, y0 + r); g.lineTo(x1, y1 - r);
    g.quadraticCurveTo(x1, y1, x1 - r, y1); g.lineTo(120, y1); g.lineTo(82, 326); g.lineTo(90, y1); g.lineTo(x0 + r, y1);
    g.quadraticCurveTo(x0, y1, x0, y1 - r); g.lineTo(x0, y0 + r); g.quadraticCurveTo(x0, y0, x0 + r, y0); g.closePath();
    const papel = g.createLinearGradient(0, y0, 0, y1); papel.addColorStop(0, '#fffaf0'); papel.addColorStop(1, color);
    g.lineWidth = 14; g.stroke(); g.fillStyle = papel; g.fill();
    g.fillStyle = '#3a2410';
    for (const x of [84, 128, 172]) { g.beginPath(); g.arc(x, 178, 15, 0, Math.PI * 2); g.fill(); }
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  _texSigno[clave] = t; return t;
}
let _fuenteSigno = null;
async function fuenteSigno(url) {
  if (_fuenteSigno) return _fuenteSigno;
  _fuenteSigno = 'Georgia, "Times New Roman", serif';
  try {
    const ff = new FontFace('FabFrizSigno', `url(${url})`); await ff.load(); document.fonts.add(ff);
    _fuenteSigno = '"FabFrizSigno", Georgia, serif';
  } catch (e) { console.warn('[signo] sin fuente ' + url); }
  return _fuenteSigno;
}
function texturaPlacaSigno(texto, familia) {
  const tam = 64, pad = 30, cv = document.createElement('canvas');
  let g = cv.getContext('2d'); g.font = `${tam}px ${familia}`;
  cv.width = Math.ceil(g.measureText(texto).width) + pad * 2; cv.height = Math.round(tam + pad * 1.6);
  g = cv.getContext('2d');                                   // cambiar el tamaño borra el estado del lienzo
  const x0 = 4, y0 = 4, x1 = cv.width - 4, y1 = cv.height - 4, r = 18;
  g.beginPath(); g.moveTo(x0 + r, y0); g.arcTo(x1, y0, x1, y1, r); g.arcTo(x1, y1, x0, y1, r); g.arcTo(x0, y1, x0, y0, r);
  g.arcTo(x0, y0, x1, y0, r); g.closePath();
  const fondo = g.createLinearGradient(0, 0, 0, cv.height);
  fondo.addColorStop(0, 'rgba(26,18,10,.92)'); fondo.addColorStop(1, 'rgba(8,6,4,.88)');
  g.fillStyle = fondo; g.fill(); g.lineWidth = 4; g.strokeStyle = '#b8892e'; g.stroke();
  g.font = `${tam}px ${familia}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.shadowColor = 'rgba(0,0,0,.95)'; g.shadowBlur = 6; g.shadowOffsetY = 3;
  g.fillStyle = '#ffd200'; g.fillText(texto, cv.width / 2, cv.height / 2 + 2);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return { t, asp: cv.width / cv.height };
}
async function capaSigno(c) {
  const alto = c.alto || 2, glifo = c.glifo || '!', fase = c.fase || 0;
  const mat = new THREE.SpriteMaterial({ map: texturaSigno(glifo, c.color || (glifo === 'charla' ? '#efe2c2' : '#ffc928')),
    transparent: true, depthWrite: true, alphaTest: .12 });
  const sp = new THREE.Sprite(mat); sp.center.set(.5, 0); sp.renderOrder = 10; scene.add(sp);
  if (c.ancla) anclasDef[c.ancla] = () => sp.position.clone().add(new THREE.Vector3(0, alto * 1.05, 0));
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9;
  const cam = Array.isArray(c.camina) && c.camina.length ? c.camina : null, tAnda = cam && cam.length > 1 ? cam[0][0] : 1e9;
  const pie = t => {
    if (!cam) return P(c.u, c.v);
    let i = 0; while (i < cam.length - 1 && t > cam[i + 1][0]) i++;
    const a = cam[i], b = cam[Math.min(i + 1, cam.length - 1)], s = b[0] > a[0] ? suave((t - a[0]) / (b[0] - a[0])) : 0;
    return P(a[1] + (b[1] - a[1]) * s, a[2] + (b[2] - a[2]) * s);
  };
  let placa = null, pmat = null, asp = 1;
  const ph = alto * .24;
  if (c.texto) {
    const fam = await fuenteSigno(c.fuente || '/videos/_kit_atlas3d/wx/fonts/frizqt__.ttf');
    const tp = texturaPlacaSigno(String(c.texto), fam); asp = tp.asp;
    pmat = new THREE.SpriteMaterial({ map: tp.t, transparent: true, depthWrite: true, alphaTest: .1 });
    placa = new THREE.Sprite(pmat); placa.center.set(.5, 1); placa.renderOrder = 11; placa.visible = false; scene.add(placa);
  }
  actualizables.push(t => {
    const sal = 1 - suave((t - (t1 - .35)) / .35), k = claves(c.op, t, 1) * sal;
    sp.visible = t >= t0 && t <= t1 && k > .01;
    if (placa) placa.visible = false;
    if (!sp.visible) return;
    const s = alto * Math.max(rebote((t - t0) / .55), .001) * (1 + .04 * Math.sin(t * 4.2 + fase)) * (.6 + .4 * sal) * claves(c.zoom, t, 1);
    sp.scale.set(s * 256 / 384, s, 1);
    const p = pie(t); p.y += claves(c.dy, t, 2) + Math.sin((t - t0) * 2.3 + fase) * .12 * alto;
    sp.position.copy(p);
    mat.opacity = k * clamp((t - t0) / .15);
    if (placa) {                                           // la placa entra tras el rebote y se recoge al echar a andar
      const kp = suave((t - t0 - .25) / .35) * (1 - suave((t - tAnda) / .25)) * k;
      placa.visible = kp > .01;
      if (placa.visible) {
        const h = ph * (.7 + .3 * kp); placa.scale.set(h * asp, h, 1);
        placa.position.copy(p); placa.position.y -= .06 * alto; pmat.opacity = kp;
      }
    }
  });
}

// ------------------------------------------------------------------ HAZ de búsqueda (K6a de wow_bandas_9dic, 3-dic):
// «averiguar qué le pasó… lo encuentras preso, en una celda» → un foco cae desde lo alto sobre el mapa a oscuras, barre los
// pasillos parándose en cada punto (suave por tramo) y se CLAVA en la celda: destello y el charco se cierra. Luz de verdad
// (SpotLight con sombra: las paredes del diorama la proyectan) + cono visible aditivo. Pide `noche` en la escena.
// desde [u, v, altura ABSOLUTA] (el foco), camina [[t, u, v], …] (adonde apunta; la última clave = se clava), t0 (se enciende
// en .4 s), t1 (se apaga en .5 s), radio (charco al barrer, unidades), radioFin (charco al clavarse), color,
// intensidad (número o claves; 150), op (claves). La luz se queda siempre en la escena (intensidad 0 apagada: no recompila).
function capaHaz(c) {
  const col = new THREE.Color(c.color || '#ffe2a8'), R0 = c.radio || 1.6, R1 = c.radioFin || R0 * .5;
  const cam = c.camina, tFija = cam[cam.length - 1][0];
  const t0 = c.t0 ?? cam[0][0], t1 = c.t1 ?? 1e9;
  const luz = new THREE.SpotLight(col, 0, 0, .1, .55, 1.2);
  luz.castShadow = true; luz.shadow.mapSize.set(1024, 1024); luz.shadow.bias = -.0006; luz.shadow.normalBias = .02;
  luz.shadow.camera.near = 1;
  scene.add(luz, luz.target);
  const geo = new THREE.CylinderGeometry(.06, 1, 1, 40, 1, true); geo.translate(0, -.5, 0);   // punta en 0, boca en y = -1
  const pos = geo.attributes.position, cols = [];
  for (let i = 0; i < pos.count; i++) { const k = .35 + .65 * -pos.getY(i); cols.push(k, k, k); }
  geo.setAttribute('color', new THREE.Float32BufferAttribute(cols, 3));
  const opBase = [.12, .1];
  const conos = [THREE.FrontSide, THREE.BackSide].map((lado, j) => {
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, vertexColors: true, transparent: true, opacity: opBase[j],
      blending: THREE.AdditiveBlending, depthWrite: false, side: lado }));
    m.renderOrder = 8; m.frustumCulled = false; m.visible = false; scene.add(m); return m;
  });
  const blanco = t => {
    let i = 0; while (i < cam.length - 1 && t > cam[i + 1][0]) i++;
    const a = cam[i], b = cam[Math.min(i + 1, cam.length - 1)], s = b[0] > a[0] ? suave((t - a[0]) / (b[0] - a[0])) : 0;
    return P(a[1] + (b[1] - a[1]) * s, a[2] + (b[2] - a[2]) * s);
  };
  const dir = new THREE.Vector3(), abajo = new THREE.Vector3(0, -1, 0);
  actualizables.push(t => {
    const k = suave((t - t0) / .4) * (1 - suave((t - (t1 - .5)) / .5)) * claves(c.op, t, 1);
    const vivo = t >= t0 && t <= t1 && k > .002;
    conos.forEach(m => { m.visible = vivo; });
    if (!vivo) { luz.intensity = 0; return; }
    const de = new THREE.Vector3((c.desde[0] - .5) * MAPA, c.desde[2], (c.desde[1] - .5) * D), p = blanco(t);
    const fl = t >= tFija ? Math.exp(-3 * (t - tFija)) : 0, R = R0 + (R1 - R0) * suave((t - tFija) / .4);
    dir.subVectors(p, de); const L = dir.length(); dir.normalize();
    luz.position.copy(de); luz.target.position.copy(p); luz.target.updateMatrixWorld();
    luz.angle = Math.atan(R * 1.15 / L); luz.intensity = k * claves(c.intensidad, t, 150) * (1 + .9 * fl);
    conos.forEach((m, j) => {
      m.position.copy(de); m.quaternion.setFromUnitVectors(abajo, dir); m.scale.set(R * 1.05, L, R * 1.05);
      m.material.opacity = opBase[j] * k * (1 + 1.5 * fl);
    });
  });
}

// ------------------------------------------------------------------ PUERTA DE CELDA (K6a2 de wow_bandas_9dic, 3-dic):
// «La fuga de la prisión» → la puerta de hierro enana de la celda de Windsor, de pie en su sitio del mapa (mini de mesa, no
// 3D grande): da dos golpes desde dentro, el PASADOR salta con una chispa, la cerradura (placa real del juego) da un tirón y
// la hoja se abre de golpe hacia el pasillo, rebota en su tope y de la celda sale luz. Marco de piedra, hoja con flejes,
// remaches y ventanuco con barrotes. u, v (centro del vano), giro (grados; la cara de fuera = +Z local girado: -111 mira al
// pasillo del ONO), ancho, alto (unidades), t0 (sube del suelo en .45 s), t1 (se hunde), abre (t: golpes de -.75 a -.4,
// el pasador corre de -.35 a -.15 y la hoja gira ~105° hacia fuera), op (claves: se funde con su piso), color (hierro),
// brillo (luz de la celda), candado (url de la placa con cerradura), ancla
async function capaPuertaCelda(c) {
  const A = c.ancho || .7, H = c.alto || 1.25, G = A * .12, ESP = .07, AH = A * .97, HH = H * .97;
  const raiz = new THREE.Group(), hoja = new THREE.Group(), pasador = new THREE.Group();
  const lam = (col, emi) => new THREE.MeshLambertMaterial({ color: col, emissive: emi || '#000000', transparent: true });
  const mHierro = lam(c.color || '#4a4f57'), mFleje = lam('#24272c'), mRemache = lam('#a7adb5'), mPiedra = lam('#6b5a48');
  const mLaton = lam('#b08a3a', '#2a1a04'), mVano = new THREE.MeshBasicMaterial({ color: '#0b0806', transparent: true });
  let mPlaca = lam('#8a7a62');
  if (c.candado) {
    try {
      const tx = await new THREE.TextureLoader().loadAsync(c.candado); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
      mPlaca = new THREE.MeshLambertMaterial({ map: tx, transparent: true });
    } catch (e) { console.warn('[puerta_celda] sin ' + c.candado); }
  }
  const mats = [mHierro, mFleje, mRemache, mPiedra, mLaton, mVano, mPlaca];
  const caja = (w, h, d, m, x, y, z, padre) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z);
    b.castShadow = true; b.receiveShadow = true; padre.add(b); return b;
  };
  // marco de piedra (dos jambas y el dintel) y el vano oscuro de la celda detrás
  caja(G, H + G, G * 1.3, mPiedra, -A / 2 - G / 2, (H + G) / 2, 0, raiz);
  caja(G, H + G, G * 1.3, mPiedra, A / 2 + G / 2, (H + G) / 2, 0, raiz);
  caja(A + G * 2, G, G * 1.3, mPiedra, 0, H + G / 2, 0, raiz);
  const vano = new THREE.Mesh(new THREE.PlaneGeometry(A, H), mVano); vano.position.set(0, H / 2, -G * .6); raiz.add(vano);
  // la hoja gira sobre la jamba de -X (bisagras); flejes, remaches, ventanuco con barrotes y la cerradura en la cara de fuera
  hoja.position.set(-A / 2, 0, 0); raiz.add(hoja);
  caja(AH, HH, ESP, mHierro, AH / 2, HH / 2 + H * .015, 0, hoja);
  const geoR = new THREE.SphereGeometry(ESP * .32, 8, 6);
  for (const f of [.16, .5, .86]) {
    caja(AH * 1.01, HH * .07, ESP * 1.5, mFleje, AH / 2, HH * f, 0, hoja);
    for (const x of [.1, .37, .63, .9]) { const r = new THREE.Mesh(geoR, mRemache); r.position.set(AH * x, HH * f, ESP * .78); hoja.add(r); }
  }
  for (const f of [.16, .86]) caja(G * .5, HH * .1, ESP * 2, mFleje, 0, HH * f, 0, hoja);           // bisagras
  caja(AH * .44, HH * .17, ESP * 1.15, mVano, AH * .5, HH * .68, 0, hoja);                            // ventanuco
  const geoB = new THREE.CylinderGeometry(ESP * .16, ESP * .16, HH * .19, 8);
  for (const x of [.38, .5, .62]) for (const z of [1, -1]) { const b = new THREE.Mesh(geoB, mFleje);
    b.position.set(AH * x, HH * .68, z * ESP * .62); b.castShadow = true; hoja.add(b); }
  const LP = AH * .22, placa = new THREE.Mesh(new THREE.BoxGeometry(LP, LP, ESP * .7), [mFleje, mFleje, mFleje, mFleje, mPlaca, mFleje]);
  placa.position.set(AH * .84, HH * .33, ESP * .5 + ESP * .35); placa.castShadow = true; hoja.add(placa);
  // el pasador: barra de latón en dos grapas, por encima de la cerradura; cerrado entra en la jamba de +X
  const geoP = new THREE.CylinderGeometry(ESP * .3, ESP * .3, A * .34, 12); geoP.rotateZ(Math.PI / 2);
  const barra = new THREE.Mesh(geoP, mLaton); barra.castShadow = true; pasador.add(barra);
  const pomo = new THREE.Mesh(new THREE.SphereGeometry(ESP * .5, 10, 8), mLaton); pomo.position.set(-A * .1, 0, ESP * .3); pasador.add(pomo);
  pasador.position.set(AH * .86 + A * .08, HH * .52 - HH * .08, ESP * 1.3); hoja.add(pasador);
  const xCerrado = pasador.position.x;
  for (const x of [.74, .97]) caja(ESP * .8, ESP * 1.4, ESP * 1.6, mFleje, AH * x, pasador.position.y, ESP * .9, hoja);
  const chispa = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,236,170,1)', 'rgba(255,150,40,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  chispa.visible = false; scene.add(chispa);
  // la luz de la celda va suelta en la escena y nunca se oculta (intensidad 0): ocultar luces obliga a recompilar
  const luz = new THREE.PointLight(c.brillo || '#ffcf7a', 0, H * 7, 1.6); scene.add(luz, raiz);
  if (c.ancla) anclasDef[c.ancla] = () => raiz.position.clone().add(new THREE.Vector3(0, H + G + .3, 0));
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, abre = c.abre ?? 1e9, giro = (c.giro || 0) * Math.PI / 180;
  const negro = new THREE.Color('#0b0806'), claro = new THREE.Color(c.brillo || '#ffcf7a'), pc = new THREE.Vector3();
  actualizables.push(t => {
    const k = claves(c.op, t, 1) * (1 - suave((t - t1) / .4)), sube = suave5((t - t0) / .45);
    raiz.visible = t >= t0 && t <= t1 + .4 && k > .01;
    chispa.visible = false; luz.intensity = 0;
    if (!raiz.visible) return;
    raiz.position.copy(P(c.u, c.v)); raiz.position.y -= (H + G) * 1.05 * (1 - sube); raiz.rotation.set(0, giro, 0);
    // dos golpes desde dentro, el pasador corre (y salta un poco), la hoja se abre de golpe y rebota en su tope
    const golpe = t > abre - .75 && t < abre - .4 ? Math.abs(Math.sin((t - abre + .75) / .35 * Math.PI * 2)) : 0;
    const sb = suave5((t - (abre - .35)) / .2);
    pasador.position.x = xCerrado - A * .2 * sb; pasador.position.y = HH * .44 + Math.sin(Math.PI * sb) * ESP * .8;
    placa.rotation.z = golpe * .08 + (t > abre - .2 ? Math.sin((t - abre + .2) * 40) * Math.exp(-(t - abre + .2) * 9) * .25 : 0);
    hoja.rotation.y = -(105 * Math.PI / 180) * rebote(clamp((t - abre) / .6)) - golpe * .05;
    const kl = suave((t - abre) / .3), fl = t >= abre ? Math.exp(-4 * (t - abre)) : 0;
    mVano.color.copy(negro).lerp(claro, kl * .55);
    raiz.updateMatrixWorld(); luz.position.set(0, H * .55, -G * .2); raiz.localToWorld(luz.position);
    luz.intensity = k * kl * 8 * (1 + 1.2 * fl);
    const tc = t - (abre - .17);
    if (tc >= 0 && tc < .6) {                               // chispa en la punta del pasador al soltarse
      pc.set(AH * .97, pasador.position.y, ESP * 1.3); hoja.localToWorld(pc);
      chispa.position.copy(pc); chispa.scale.setScalar(H * .7 * (1 + tc * 2)); chispa.material.opacity = k * Math.exp(-8 * tc);
      chispa.visible = true;
    }
    for (const m of mats) m.opacity = k;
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
// INMERSIÓN: `sobreSuelo` (E, en unidades; ej. .07 ≈ 1,3 m): si la cámara quedaría bajo el terreno del mundo real, sube a esa altura
// sobre él (un rayo hacia abajo contra las mallas de terreno; el objetivo no cambia, así el encuadre solo se inclina).
function camaraSobreSuelo() {
  const T = E._mundoTerreno; if (!T || !T.length) return;
  const rc = new THREE.Raycaster(new THREE.Vector3(camera.position.x, camera.position.y + 60, camera.position.z), new THREE.Vector3(0, -1, 0), 0, 400);
  const h = rc.intersectObjects(T, false);
  if (h.length) camera.position.y = Math.max(camera.position.y, h[0].point.y + E.sobreSuelo);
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
    if (E.sobreSuelo !== undefined) camaraSobreSuelo();       // INMERSIÓN: la cámara rasante nunca queda bajo el terreno
    camera.fov = fov; if (E.nearAuto) camera.near = Math.max(E.near ?? .1, dist * .004);   // near sube con la distancia: sin z-fighting del papel de lejos
    camera.updateProjectionMatrix(); camera.lookAt(objetivo); distFoco = dist;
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
  camera.fov = fov; camera.updateProjectionMatrix(); camera.lookAt(objetivo); distFoco = dist;
}

// PROFUNDIDAD DE CAMPO (2-dic-2026, como «Azeroth Mapped Out»: la cámara rasante enfoca la zona y lo de atrás y lo de
// delante se desenfoca: parece una maqueta de verdad). `E.desenfoque` = radio máximo en px a 1080p (número o claves;
// 0 = apagado); el foco es el punto al que mira la cámara; `E.focoRango` (fracción de la distancia, 0.18) = lo nítido.
// `E.dofSano` (opcional, 3-dic, wow_bandas_9dic): descarta las muestras NaN/Inf (pow de base negativa en un halo aditivo,
// p. ej. el filo de auraLosa) que el desenfoque esparcía como puntos negros; sin él, todo igual que antes.
// AMBIENTACIÓN (8-dic-2026, el usuario con un cuadro de itdCdQPT9ug: «tienen sombra y más ambientación»): `E.ambientacion`
// = true u objeto → oclusión en rincones (curvatura de la profundidad: pies de árboles, muros, grietas), bruma cálida por
// distancia desde el foco, color (saturación, contraste, tinte) y viñeta, en la misma pasada del desenfoque. Con el sol
// bajo (`E.sol` ≈ [-70, 34, -45]) las sombras se alargan como en la maqueta de la referencia.
let distFoco = 50, dofRT = null, dofQuad = null;
function renderDOF(t) {
  const radio = claves(E.desenfoque, t, 0);
  const AM = E.ambientacion === true ? {} : E.ambientacion;            // AMBIENTACIÓN (8-dic): ver abajo
  if (!(radio > .05) && !AM) { renderer.render(scene, camera); return; }
  if (!dofRT) {
    dofRT = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
    dofRT.depthTexture = new THREE.DepthTexture(W, H); dofRT.depthTexture.type = THREE.FloatType;
    const mat = new THREE.ShaderMaterial({
      uniforms: { tC: { value: null }, tZ: { value: null }, uRes: { value: new THREE.Vector2(W, H) }, uR: { value: 0 },
                  uF: { value: 50 }, uRango: { value: .18 }, uN: { value: .1 }, uL: { value: 2000 }, uSano: { value: 0 },
                  uAO: { value: 0 }, uAOr: { value: .6 }, uBru: { value: 0 }, uBruC: { value: new THREE.Color() }, uTin: { value: new THREE.Vector3(1, 1, 1) },
                  uSat: { value: 1 }, uCon: { value: 1 }, uVin: { value: 0 }, uTan: { value: new THREE.Vector2(1, 1) }, uFoc: { value: 1000 } },
      vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }',
      fragmentShader: `varying vec2 vUv; uniform sampler2D tC, tZ; uniform vec2 uRes; uniform float uR, uF, uRango, uN, uL, uSano;
        uniform float uAO, uAOr, uBru, uSat, uCon, uVin, uFoc; uniform vec3 uBruC, uTin; uniform vec2 uTan;
        bool malo(vec3 s) { return uSano > .5 && (any(isnan(s)) || any(isinf(s)) || !(s.r + s.g + s.b < 1e4)); }
        float zv(vec2 p) { float d = texture2D(tZ, p).x; return uN * uL / (uL - d * (uL - uN)); }
        vec3 pv(vec2 p) { float z = zv(p); return vec3((p * 2. - 1.) * uTan * z, -z); }
        float coc(float z) { return clamp((abs(z - uF) / uF - uRango) / (1. - uRango) * 2.2, 0., 1.); }
        void main() {
          float c0 = coc(zv(vUv)); vec3 acc = texture2D(tC, vUv).rgb; float w = 1.;
          if (malo(acc)) { acc = vec3(0.); w = 0.; }
          if (uR > .05) for (int i = 0; i < 48; i++) {
            float a = float(i) * 2.39996, r = sqrt((float(i) + .5) / 48.);
            vec2 o = vec2(cos(a), sin(a)) * r * uR / uRes * (uRes.y / 1080.);
            vec2 q = vUv + o * c0; float cq = coc(zv(q));
            float wq = cq >= c0 * r - .02 ? 1. : cq / max(c0 * r, .01);        // lo nítido de delante no se corre encima
            vec3 s = texture2D(tC, q).rgb; if (malo(s)) continue;
            acc += s * wq; w += wq;
          }
          vec3 col = acc / max(w, 1e-4);
          float zc = zv(vUv);
          if (uAO > 0. && zc < uL * .9) {     // SSAO (8-dic, el usuario: «el SSAO que usaste creo que no va»): hemisferio de la
            // normal (reconstruida del depth) + prueba de rango: lo que está MUCHO más cerca (silueta contra el suelo) no
            // oscurece = sin halos negros; solo rincones, pies de árboles y bajo los modelos. Ruido IGN por píxel, 16 muestras.
            vec2 px = 1. / uRes; vec3 Pc = pv(vUv);
            vec3 Pr = pv(vUv + vec2(px.x, 0.)), Pl = pv(vUv - vec2(px.x, 0.)), Pu = pv(vUv + vec2(0., px.y)), Pd = pv(vUv - vec2(0., px.y));
            vec3 dx = abs(Pr.z - Pc.z) < abs(Pc.z - Pl.z) ? Pr - Pc : Pc - Pl;
            vec3 dy = abs(Pu.z - Pc.z) < abs(Pc.z - Pd.z) ? Pu - Pc : Pc - Pd;
            vec3 nrm = normalize(cross(dx, dy));
            float rp = clamp(uAOr * uFoc / max(zc, .1), 2., 90.);
            float ign = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715))));
            float occ = 0.;
            for (int i = 0; i < 16; i++) {
              float a = (float(i) + ign) * 2.39996, r = (float(i) + ign + .5) / 16.;
              vec2 q = vUv + vec2(cos(a), sin(a)) * r * rp * px;
              vec3 v = pv(q) - Pc; float d = length(v);
              float rango = 1. - smoothstep(uAOr * .6, uAOr * 1.6, d);
              occ += max(dot(nrm, v / max(d, 1e-4)) - .12, 0.) * rango;
            }
            occ = clamp(occ / 16. * 2.2, 0., 1.);
            col *= 1. - uAO * occ * mix(1., .35, c0);          // en lo desenfocado, la mitad (no dibuja detalle nítido encima)
          }
          if (uBru > 0.) col = mix(col, uBruC, clamp(1. - exp(-uBru * max(zc / uF - .75, 0.)), 0., .8));
          if (uSat != 1. || uCon != 1.) {
            float l = dot(col, vec3(.2126, .7152, .0722)); col = max(mix(vec3(l), col, uSat), 0.);
            col = pow(col / .18, vec3(uCon)) * .18;
          }
          col *= uTin;
          if (uVin > 0.) { vec2 d = (vUv - .5) * vec2(uRes.x / uRes.y, 1.); col *= mix(1. - uVin, 1., smoothstep(1.02, .38, length(d))); }
          gl_FragColor = vec4(col, 1.);
          #include <colorspace_fragment>
        }`,
      depthTest: false, depthWrite: false });
    dofQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat); dofQuad.frustumCulled = false;
    dofQuad.userData.esc = new THREE.Scene(); dofQuad.userData.esc.add(dofQuad);
    dofQuad.userData.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  }
  renderer.setRenderTarget(dofRT); renderer.render(scene, camera); renderer.setRenderTarget(null);
  const u = dofQuad.material.uniforms;
  u.tC.value = dofRT.texture; u.tZ.value = dofRT.depthTexture; u.uR.value = radio; u.uF.value = distFoco;
  u.uTan.value.set(Math.tan(camera.fov * Math.PI / 360) * camera.aspect, Math.tan(camera.fov * Math.PI / 360)); u.uFoc.value = H * .5 / Math.tan(camera.fov * Math.PI / 360);
  u.uRango.value = E.focoRango ?? .18; u.uN.value = camera.near; u.uL.value = camera.far; u.uSano.value = E.dofSano ? 1 : 0;
  if (AM) {   // E.ambientacion: true o {ao, aoRadio, bruma, brumaColor, tinte:[r,g,b], sat, contraste, vineta}; cada valor admite claves
    u.uAO.value = claves(AM.ao, t, .6); u.uAOr.value = AM.aoRadio ?? 1.1; u.uBru.value = claves(AM.bruma, t, .3);
    u.uBruC.value.set(AM.brumaColor || '#6e5a44'); const ti = AM.tinte || [1.05, .98, .87]; u.uTin.value.set(ti[0], ti[1], ti[2]);
    u.uSat.value = claves(AM.sat, t, 1.12); u.uCon.value = claves(AM.contraste, t, 1.16); u.uVin.value = claves(AM.vineta, t, .55);
  } else { u.uAO.value = 0; u.uBru.value = 0; u.uSat.value = 1; u.uCon.value = 1; u.uTin.value.set(1, 1, 1); u.uVin.value = 0; }
  renderer.render(dofQuad.userData.esc, dofQuad.userData.cam);
}

// ------------------------------------------------------------------ luz: día → noche
const DIA = { sol: new THREE.Color('#fff2dc'), cielo: new THREE.Color('#dfe8ff'), tierra: new THREE.Color('#6b5a3c') };
const NOCHE = { sol: new THREE.Color('#6f86c9'), cielo: new THREE.Color('#2a3a66'), tierra: new THREE.Color('#151320') };
function luces(t) {
  const n = claves(E.noche, t, 0), L = E.luz || 1;
  const AMl = E.ambientacion === true ? {} : (E.ambientacion || null);   // ambientación: menos relleno, sol más fuerte y cálido
  const kS = AMl ? (AMl.sol ?? 1.5) : 1, kC = AMl ? (AMl.relleno ?? .36) : 1;
  sol.color.copy(DIA.sol).lerp(NOCHE.sol, n); if (AMl) sol.color.lerp(new THREE.Color('#ffc98a'), .35 * (1 - n));
  sol.intensity = (2.3 - 1.75 * n) * L * kS;
  cielo.color.copy(DIA.cielo).lerp(NOCHE.cielo, n); cielo.groundColor.copy(DIA.tierra).lerp(NOCHE.tierra, n);
  cielo.intensity = (1.55 - 1.05 * n) * L * kC;
  const fondo = new THREE.Color(E.fondo || '#1b160f').lerp(new THREE.Color('#05060c'), n);
  if (!Q.get('png')) scene.background = fondo;
}

// ====== wow_bandas_9dic K8 (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ capas nuevas de K8 (wow_bandas_9dic, 2-dic-2026)
// Las dos miran la cámara del MISMO cuadro: window.cuadro corre las capas ANTES de camaraEn(t), así que la piden aquí
// (camaraEn es pura: llamarla otra vez en el cuadro no cambia nada).
function camaraAhora(t) { camaraEn(t); camera.updateMatrixWorld(); }

// LETRERO: rótulo clavado a un punto del mapa con una línea fina al suelo, a TAMAÑO DE PANTALLA fijo (se lee igual de cerca
// que en la vista general). c: u, v, dy (altura sobre el suelo, 3), texto, sub, t0, t1, px (alto de la letra a 1080p, 28), op.
// ESTILOS (8-dic-2026, el usuario: «nunca debes repetir nada en el mismo video… lo mismo aplica a la forma de presentar los
// textos y tarjetas»): `estilo` = cómo se ve y `entrada` = cómo llega (cada estilo trae la suya; se pueden cruzar):
//   placa (café, filete oro; rebote) · pergamino (rollo; se desenrolla desde el centro) · mision (amarillo del rastreador de
//   misiones; se escribe letra a letra) · piedra (tablilla cincelada; sube del suelo) · runa (pizarra con letras que brillan;
//   se encienden en desorden) · cinta (banderola heráldica; gira) · cartel (flecha de madera, `apunta` 'der'|'izq'; cae y se
//   clava tambaleándose) · tinta (tira de papel escrita a mano; barrido de izquierda a derecha) · oro (placa dorada; zoom y
//   destello que la recorre). repetidos.py firma estilo+entrada: dos letreros del video con la misma pareja = reciclaje.
const ENTRADA_LETRERO = { placa: 'rebote', pergamino: 'desenrolla', mision: 'escribe', piedra: 'sube', runa: 'runas',
  cinta: 'gira', cartel: 'clavo', tinta: 'barrido', oro: 'zoom', planta: 'sube' };   // planta = rótulo de plano técnico (Mil por Minuto, 10-dic)
const DUR_ENTRADA = { rebote: .45, desenrolla: .7, escribe: 1.0, sube: .6, runas: 1.0, gira: .55, clavo: .5, barrido: .65, zoom: .5 };
// márgenes extra de cada estilo (px del lienzo a letra 64): [izq, der, arriba, abajo] — chequeo.py los replica
const MARGEN_LETRERO = { placa: [0, 0, 0, 22], pergamino: [34, 34, 0, 0], mision: [10, 10, 0, 0], piedra: [8, 8, 6, 6],
  runa: [6, 6, 0, 0], cinta: [64, 64, 0, 16], cartel: [10, 54, 0, 0], tinta: [6, 6, 8, 18], oro: [0, 0, 0, 0], planta: [0, 0, 0, 0] };
let _fuenteLetrero = null;
function _letras(g, s, cx, y, alfa, pinta) {   // s centrado en cx, letra por letra con su alfa (máquina de escribir, runas)
  const w = g.measureText(s).width, a0 = g.globalAlpha; g.textAlign = 'left';
  for (let i = 0; i < s.length; i++) {
    const a = alfa(i), x = cx - w / 2 + g.measureText(s.slice(0, i)).width;
    if (a > 0) { g.globalAlpha = a0 * a; pinta(s[i], x, y); }
  }
  g.globalAlpha = a0; g.textAlign = 'center';
}
function _caminoRedondo(g, x, y, w, h, r) {
  g.beginPath(); g.moveTo(x + r, y); g.lineTo(x + w - r, y); g.quadraticCurveTo(x + w, y, x + w, y + r); g.lineTo(x + w, y + h - r);
  g.quadraticCurveTo(x + w, y + h, x + w - r, y + h); g.lineTo(x + r, y + h); g.quadraticCurveTo(x, y + h, x, y + h - r);
  g.lineTo(x, y + r); g.quadraticCurveTo(x, y, x + r, y); g.closePath();
}
function _dibujaLetrero(L, frac, brillo) {
  const { g, cv, est, fam, PX, SUB, pad, pw, ph, m, c } = L, x0 = 4 + m[0], y0 = 4 + m[2], cx = x0 + pw / 2;
  const yT = y0 + pad / 2 + PX * .6, yS = y0 + pad / 2 + PX * 1.15 + SUB * .6, r = rnd(c.semilla || 11);
  g.clearRect(0, 0, cv.width, cv.height); g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowBlur = 0;
  let colT = '#f6d68c', colS = '#e8d3a8', trazo = null, sombra = null;
  if (est === 'placa') {
    const pico = 22, rr = 10;
    g.beginPath(); g.moveTo(x0 + rr, y0); g.lineTo(x0 + pw - rr, y0); g.quadraticCurveTo(x0 + pw, y0, x0 + pw, y0 + rr);
    g.lineTo(x0 + pw, y0 + ph - rr); g.quadraticCurveTo(x0 + pw, y0 + ph, x0 + pw - rr, y0 + ph);
    g.lineTo(cx + pico * .8, y0 + ph); g.lineTo(cx, y0 + ph + pico); g.lineTo(cx - pico * .8, y0 + ph);
    g.lineTo(x0 + rr, y0 + ph); g.quadraticCurveTo(x0, y0 + ph, x0, y0 + ph - rr); g.lineTo(x0, y0 + rr); g.quadraticCurveTo(x0, y0, x0 + rr, y0);
    g.closePath(); g.fillStyle = 'rgba(46,31,19,.92)'; g.fill(); g.lineWidth = 5; g.strokeStyle = '#d6ac54'; g.stroke();
    g.lineWidth = 1.5; g.strokeStyle = 'rgba(246,214,140,.5)'; g.strokeRect(x0 + 10, y0 + 10, pw - 20, ph - 20);
  } else if (est === 'pergamino') {
    const gr = g.createLinearGradient(0, y0, 0, y0 + ph); gr.addColorStop(0, '#efdcae'); gr.addColorStop(.5, '#e4cc95'); gr.addColorStop(1, '#cfb178');
    g.fillStyle = gr; g.fillRect(x0, y0 + 4, pw, ph - 8);
    for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(120,80,30,${.04 + r() * .06})`; g.beginPath(); g.arc(x0 + r() * pw, y0 + 4 + r() * (ph - 8), 2 + r() * 9, 0, 6.3); g.fill(); }
    for (const lado of [0, 1]) {
      const xr = lado ? x0 + pw - 6 : x0 - m[0] + 2, gr2 = g.createLinearGradient(xr, 0, xr + m[0] + 4, 0);
      gr2.addColorStop(0, '#6e4a26'); gr2.addColorStop(.45, '#c49a5e'); gr2.addColorStop(1, '#5a3a1c');
      g.fillStyle = gr2; _caminoRedondo(g, xr, y0 - 2, m[0] + 4, ph + 4, 12); g.fill();
      g.strokeStyle = 'rgba(40,25,10,.6)'; g.lineWidth = 2; g.stroke();
    }
    colT = '#3b2412'; colS = '#5e3d1d';
  } else if (est === 'mision') {
    const gr = g.createLinearGradient(x0 - m[0], 0, x0 + pw + m[1], 0);
    gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.18, 'rgba(0,0,0,.62)'); gr.addColorStop(.82, 'rgba(0,0,0,.62)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(x0 - m[0], y0, pw + m[0] + m[1], ph);
    colT = '#ffd100'; colS = '#ffffff'; trazo = ['#000', 8];
  } else if (est === 'piedra') {
    g.beginPath(); const n = 26, pts = [];
    for (let i = 0; i < n; i++) { const a = i / n; let x, y;
      if (a < .25) { x = x0 + a * 4 * pw; y = y0; } else if (a < .5) { x = x0 + pw; y = y0 + (a - .25) * 4 * ph; }
      else if (a < .75) { x = x0 + pw - (a - .5) * 4 * pw; y = y0 + ph; } else { x = x0; y = y0 + ph - (a - .75) * 4 * ph; }
      pts.push([x + (r() - .5) * 10, y + (r() - .5) * 10]); }
    pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath();
    const gr = g.createLinearGradient(0, y0, 0, y0 + ph); gr.addColorStop(0, '#b3afa5'); gr.addColorStop(1, '#77736b');
    g.fillStyle = gr; g.fill(); g.lineWidth = 4; g.strokeStyle = '#3a3833'; g.stroke();
    g.save(); g.clip(); for (let i = 0; i < 140; i++) { g.fillStyle = r() < .5 ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.12)'; g.fillRect(x0 + r() * pw, y0 + r() * ph, 2 + r() * 4, 2 + r() * 4); }
    g.strokeStyle = 'rgba(40,38,34,.5)'; g.lineWidth = 2; for (let i = 0; i < 3; i++) { g.beginPath(); let x = x0 + r() * pw, y = y0; g.moveTo(x, y); for (let k = 0; k < 4; k++) { x += (r() - .5) * 40; y += ph / 4; g.lineTo(x, y); } g.stroke(); }
    g.restore();
    colT = '#1c1a17'; colS = '#26231f'; sombra = ['rgba(236,232,222,.85)', 2, 3];
  } else if (est === 'runa') {
    _caminoRedondo(g, x0, y0, pw, ph, 18); g.fillStyle = 'rgba(14,18,32,.88)'; g.fill();
    g.shadowColor = '#4fc3ff'; g.shadowBlur = 22; g.lineWidth = 3; g.strokeStyle = '#7fd8ff'; g.stroke(); g.shadowBlur = 0;
    g.fillStyle = 'rgba(127,216,255,.45)';     // rombos grabados arriba y abajo (Cinzel no trae runas: nada de cuadritos)
    for (const yy of [y0 + 9, y0 + ph - 9]) for (let k = -3; k <= 3; k++) { const xx = cx + k * 26, q = k ? 4 : 6;
      g.beginPath(); g.moveTo(xx, yy - q); g.lineTo(xx + q, yy); g.lineTo(xx, yy + q); g.lineTo(xx - q, yy); g.closePath(); g.fill(); }
    colT = '#c8f2ff'; colS = '#8fd9f5';
  } else if (est === 'cinta') {
    const yb = y0, hb = ph, cola = m[0];
    for (const lado of [-1, 1]) {
      const xa = lado < 0 ? x0 : x0 + pw, xe = xa + lado * cola;
      g.beginPath(); g.moveTo(xa, yb + 14); g.lineTo(xe, yb + 14); g.lineTo(xe - lado * cola * .35, yb + 14 + (hb + 6) / 2); g.lineTo(xe, yb + hb + 20);
      g.lineTo(xa, yb + hb + 20); g.closePath(); g.fillStyle = '#5e130d'; g.fill(); g.strokeStyle = '#c9a046'; g.lineWidth = 3; g.stroke();
    }
    const gr = g.createLinearGradient(0, yb, 0, yb + hb); gr.addColorStop(0, '#b02a1c'); gr.addColorStop(.55, '#8a1d13'); gr.addColorStop(1, '#6b150e');
    g.fillStyle = gr; g.fillRect(x0, yb, pw, hb); g.strokeStyle = '#e2b74f'; g.lineWidth = 4; g.strokeRect(x0 + 6, yb + 6, pw - 12, hb - 12);
    colT = '#ffe9a8'; colS = '#f3d58c'; sombra = ['rgba(30,5,0,.8)', 3, 3];
  } else if (est === 'cartel') {
    const der = (c.apunta || 'der') !== 'izq', punta = m[1], xa = der ? x0 - m[0] : x0 - punta + m[0], xb = xa + pw + m[0] + m[1] - punta;
    g.beginPath();
    if (der) { g.moveTo(xa, y0); g.lineTo(xb, y0); g.lineTo(xb + punta, y0 + ph / 2); g.lineTo(xb, y0 + ph); g.lineTo(xa, y0 + ph); }
    else { g.moveTo(xb + punta, y0); g.lineTo(xa + punta, y0); g.lineTo(xa, y0 + ph / 2); g.lineTo(xa + punta, y0 + ph); g.lineTo(xb + punta, y0 + ph); }
    g.closePath(); const gr = g.createLinearGradient(0, y0, 0, y0 + ph); gr.addColorStop(0, '#8d6139'); gr.addColorStop(1, '#5f3f22');
    g.fillStyle = gr; g.fill(); g.lineWidth = 5; g.strokeStyle = '#2e1d0e'; g.stroke();
    g.save(); g.clip(); g.strokeStyle = 'rgba(40,24,10,.35)'; g.lineWidth = 2;
    for (let i = 0; i < 9; i++) { const y = y0 + 6 + i * ph / 9 + r() * 4; g.beginPath(); g.moveTo(x0 - 80, y); g.bezierCurveTo(x0 + pw * .3, y + (r() - .5) * 10, x0 + pw * .7, y + (r() - .5) * 10, x0 + pw + 80, y); g.stroke(); }
    g.restore(); g.fillStyle = '#c9c3b6'; for (const xx of [x0 + 14, x0 + pw - 14]) { g.beginPath(); g.arc(xx, y0 + ph / 2, 6, 0, 6.3); g.fill(); }
    colT = '#f6e6c4'; colS = '#e9d3a6'; trazo = ['#2a190a', 6];
  } else if (est === 'tinta') {
    g.beginPath(); g.moveTo(x0, y0 + 6);
    for (let x = x0; x <= x0 + pw; x += 14) g.lineTo(x, y0 + (r() * 10));
    for (let x = x0 + pw; x >= x0; x -= 14) g.lineTo(x, y0 + ph + (r() * 10));
    g.closePath(); g.fillStyle = '#f2e9d2'; g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 12; g.shadowOffsetY = 4; g.fill(); g.shadowBlur = 0; g.shadowOffsetY = 0;
    colT = '#1d1712'; colS = '#3a2e22';
  } else if (est === 'oro') {
    _caminoRedondo(g, x0, y0, pw, ph, 14);
    const gr = g.createLinearGradient(0, y0, 0, y0 + ph); gr.addColorStop(0, '#fbe7a1'); gr.addColorStop(.35, '#e0b54a'); gr.addColorStop(.7, '#a8761f'); gr.addColorStop(1, '#e6c36a');
    g.fillStyle = gr; g.fill(); g.lineWidth = 5; g.strokeStyle = '#5c3b0c'; g.stroke();
    g.lineWidth = 2; g.strokeStyle = 'rgba(255,246,210,.7)'; _caminoRedondo(g, x0 + 8, y0 + 8, pw - 16, ph - 16, 9); g.stroke();
    colT = '#3a2405'; colS = '#4e330a'; sombra = ['rgba(255,240,190,.7)', 0, 2];
  } else if (est === 'planta') {   // panel azul marino de plano técnico, borde cian y esquinas de cota
    g.fillStyle = 'rgba(9,20,32,.9)'; g.fillRect(x0, y0, pw, ph);
    g.lineWidth = 3; g.strokeStyle = 'rgba(120,200,240,.95)'; g.strokeRect(x0 + 1.5, y0 + 1.5, pw - 3, ph - 3);
    g.lineWidth = 6; g.strokeStyle = '#78c8f0';
    for (const [xx, yy, sx, sy] of [[x0, y0, 1, 1], [x0 + pw, y0, -1, 1], [x0, y0 + ph, 1, -1], [x0 + pw, y0 + ph, -1, -1]]) {
      g.beginPath(); g.moveTo(xx, yy + sy * 22); g.lineTo(xx, yy); g.lineTo(xx + sx * 22, yy); g.stroke(); }
    colT = '#eaf6ff'; colS = '#78c8f0';
  }
  const total = c.texto.length + (c.sub ? c.sub.length : 0), rango = L.rango;
  const alfa = j => L.ent === 'escribe' ? clamp(frac * total * 1.0001 - j) : L.ent === 'runas' ? clamp(frac * total * 1.25 - rango[j]) : 1;
  const pinta = (col, s, x, y) => {
    if (trazo) { g.lineJoin = 'round'; g.lineWidth = trazo[1]; g.strokeStyle = trazo[0]; g.strokeText(s, x, y); }
    if (sombra) { g.fillStyle = sombra[0]; g.fillText(s, x + sombra[1], y + sombra[2]); }
    if (est === 'runa') { g.shadowColor = '#4fc3ff'; g.shadowBlur = 24; }
    g.fillStyle = col; g.fillText(s, x, y); g.shadowBlur = 0;
  };
  g.font = `700 ${PX}px ${fam}`; _letras(g, c.texto, cx, yT, alfa, (s, x, y) => pinta(colT, s, x, y));
  if (c.sub) { g.font = `400 ${SUB}px ${fam}`; const n0 = c.texto.length; _letras(g, c.sub, cx, yS, j => alfa(n0 + j), (s, x, y) => pinta(colS, s, x, y)); }
  if (est === 'tinta') {     // subrayado a mano que se traza con el barrido
    g.strokeStyle = '#7a1b12'; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath();
    const w = Math.min(pw - 30, g.measureText(c.texto).width + 30) * clamp(frac * 1.2), xa = cx - Math.min(pw - 30, g.measureText(c.texto).width + 30) / 2;
    g.moveTo(xa, y0 + ph - 8); g.quadraticCurveTo(xa + w / 2, y0 + ph + 2, xa + w, y0 + ph - 10); g.stroke();
  }
  if (est === 'oro' && brillo >= 0 && brillo <= 1) {   // destello que la recorre
    g.save(); _caminoRedondo(g, x0, y0, pw, ph, 14); g.clip(); g.globalCompositeOperation = 'lighter';
    const xs = x0 - 120 + brillo * (pw + 240), gr = g.createLinearGradient(xs - 60, 0, xs + 60, 0);
    gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(.5, 'rgba(255,250,220,.75)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr; g.setTransform(1, 0, -.35, 1, 0, 0); g.fillRect(xs - 60 + .35 * y0, y0, 120 + .35 * ph, ph); g.restore();
  }
  L.tex.needsUpdate = true;
}
async function capaLetrero(c) {
  if (!_fuenteLetrero) _fuenteLetrero = new FontFace('CinzelAtlas', 'url(/nucleo/datos/fuentes_atlas/Cinzel.ttf)').load()
    .then(f => { document.fonts.add(f); return 'CinzelAtlas'; }).catch(() => 'Georgia');
  const est = ENTRADA_LETRERO[c.estilo] ? c.estilo : 'placa', ent = DUR_ENTRADA[c.entrada] ? c.entrada : ENTRADA_LETRERO[est];
  const fam = est === 'planta' ? 'Bahnschrift, "Segoe UI", Arial' : await _fuenteLetrero, PX = 64, SUB = 36, pad = 30, m = MARGEN_LETRERO[est];
  const cv = document.createElement('canvas'), g = cv.getContext('2d');
  g.font = `700 ${PX}px ${fam}`; const w1 = g.measureText(c.texto).width;
  g.font = `400 ${SUB}px ${fam}`; const w2 = c.sub ? g.measureText(c.sub).width : 0;
  const pw = Math.ceil(Math.max(w1, w2) + pad * 2), ph = Math.ceil(PX * 1.15 + (c.sub ? SUB * 1.3 : 0) + pad);
  cv.width = pw + 8 + m[0] + m[1]; cv.height = ph + 8 + m[2] + m[3];
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const total = c.texto.length + (c.sub ? c.sub.length : 0), r = rnd((c.semilla || 3) + total);
  const rango = Array.from({ length: total }, (_, i) => i).sort(() => r() - .5);   // runas: orden en que se encienden
  const L = { g, cv, est, ent, fam, PX, SUB, pad, pw, ph, m, c, tex, rango };
  let ultimo = null; const dibuja = (f, b) => { const k = `${f.toFixed(3)}|${b.toFixed(3)}`; if (k !== ultimo) { ultimo = k; _dibujaLetrero(L, f, b); } };
  dibuja(1, -1);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false, sizeAttenuation: false }));
  sp.center.set(.5, 0); sp.renderOrder = 20; sp.frustumCulled = false; scene.add(sp);
  const colLinea = { placa: '#f6d68c', pergamino: '#e7cf98', mision: '#ffd100', piedra: '#b9b4aa', runa: '#7fd8ff', cinta: '#e2b74f',
    cartel: '#5a3d22', tinta: '#7a1b12', oro: '#ffe08a', planta: '#78c8f0' }[est];
  const lg = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3()]);
  const ln = new THREE.Line(lg, new THREE.LineBasicMaterial({ color: colLinea, transparent: true, depthWrite: false }));
  ln.renderOrder = 19; ln.frustumCulled = false; scene.add(ln);
  const pt = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(est === 'runa' ? 'rgba(160,230,255,1)' : 'rgba(255,230,160,1)',
    est === 'runa' ? 'rgba(80,190,255,0)' : 'rgba(255,200,90,0)'), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  pt.renderOrder = 19; scene.add(pt);
  const t0 = c.t0 ?? -1e9, t1 = c.t1 ?? 1e9, hf = (c.px || 28) / 1080 * (cv.height / PX), dIn = DUR_ENTRADA[ent] * (ent === 'escribe' ? clamp(total / 22, .6, 1.8) : 1);
  const GEOM = { desenrolla: 1, barrido: 1, gira: 1, sube: 1 };
  actualizables.push(t => {
    const pIn = t < t0 ? 0 : (t - t0) / dIn, kOut = 1 - suave((t - t1) / .35), op = claves(c.op, t, 1);
    const vis = pIn > 0 && kOut > .01 && op > .01;
    sp.visible = ln.visible = pt.visible = vis; if (!vis) return;
    camaraAhora(t);
    const kin = clamp(pIn), kg = Math.min(kin, kOut);
    let esc = 1, alfa = 1, alzar = 1, rot = 0, cae = 0, sx = 1, wipe = null, frac = 1;
    if (ent === 'rebote') { esc = rebote(pIn); alfa = clamp(pIn * 3); }
    else if (ent === 'desenrolla') { wipe = ['centro', Math.max(suave(kg), .02)]; alfa = clamp(pIn * 4); }
    else if (ent === 'barrido') { wipe = ['izq', Math.max(suave(kg), .02)]; frac = suave(kin); }
    else if (ent === 'escribe') { alfa = clamp(pIn * 6); frac = kin; }
    else if (ent === 'sube') { alzar = suave(kg); alfa = clamp(alzar * 2.2); }
    else if (ent === 'runas') { alfa = clamp(pIn * 3); frac = kin; }
    else if (ent === 'gira') { sx = Math.max(Math.sin(kg * Math.PI / 2), .02); }
    else if (ent === 'clavo') { cae = (1 - suave(Math.min(pIn, 1))) * ((c.dy ?? 3) * .8 + 1.5); const tau = t - t0 - dIn;
      rot = tau > 0 ? .2 * Math.exp(-4.5 * tau) * Math.sin(15 * tau) : 0; alfa = clamp(pIn * 3); }
    else if (ent === 'zoom') { esc = 1 + .7 * (1 - suave(kin)); alfa = suave(kin); }
    if (!GEOM[ent]) esc *= kOut;
    alfa *= kOut * op;
    const brillo = est === 'oro' ? ((t - t0 - dIn * .6) % 3.4) / 1.0 : -1;
    dibuja(frac, brillo >= 0 && brillo <= 1 ? brillo : -1);
    const base = P(c.u, c.v, .05), top = P(c.u, c.v, c.dy ?? 3), arriba = P(c.u, c.v, (c.dy ?? 3) + cae);
    sp.position.copy(arriba); if (alzar < 1) sp.position.lerpVectors(base, top, alzar);
    // sprite sin atenuación: alto en pantalla = escala × proyección[5] / 2 → escala = fracción × 2 / proyección[5]
    const h = hf * 2 / camera.projectionMatrix.elements[5] * Math.max(esc, .001);
    let ancho = h * cv.width / cv.height * sx;
    if (wipe) { const kw = wipe[1]; ancho *= kw; tex.repeat.x = kw; tex.offset.x = wipe[0] === 'centro' ? (1 - kw) / 2 : 0;
      sp.center.set(wipe[0] === 'centro' ? .5 : Math.min(.5 / kw, 50), 0); }
    sp.scale.set(ancho, h, 1); sp.material.opacity = clamp(alfa); sp.material.rotation = rot;
    const lp = lg.attributes.position; lp.setXYZ(0, base.x, base.y, base.z); lp.setXYZ(1, sp.position.x, sp.position.y, sp.position.z); lp.needsUpdate = true;
    ln.material.opacity = clamp(alfa) * .8;
    pt.position.copy(base); pt.scale.setScalar(.9 * clamp(alfa)); pt.material.opacity = clamp(alfa) * .9;
  });
}

// OJOS: ojos que flotan en corro alrededor de un punto y ACTÚAN con la voz. «Veinte ojos de dragauro negro» = el CONTADOR
// de la misión hecho objeto: brotan uno a uno (`t0` + i·`cada`) con la línea de misión del juego encima («Ojo de dragauro
// negro: k/20», amarilla; blanca y con latido al completarse).
// `forma`: 'globo' (globo ocular como el ícono del objeto: blanco con venas; iris `color` y pupila en un sprite que mira),
// 'dragon' (almendra con iris y pupila rasgada; `colores` = un iris por ojo, si no `color`) o 'icono' (medallón redondo
// con la imagen `imagen`, p. ej. el ícono real de un objeto). `mira` = las pupilas dejan de vagar y se clavan en la
// cámara · `crece` (claves; también número) escala ojos, radio y altura del corro · `reverencia` [t…] = el corro baja y
// se aplasta · `parpadeo` [t…] = parpadean todos a la vez · `caen` = giran en espiral y se hunden en el centro ·
// `t0giro` = fase del giro del corro: dos capas con la misma semilla, n, radio, alto, crece, mira y t0giro ocupan los
// MISMOS sitios, así que un ojo puede volverse otra cosa en su sitio (una capa sale con `op`, la otra entra en su t0).
// `caldero` (radio) = olla de hierro con patas que crece en `t0caldero`, con burbujas (`burbujas` = color) que hierven más
// fuerte tras `caen`; el brebaje encendido es una capa `pozo` con dy ≈ caldero. Tiempos (salvo t0) en segundos LOCALES.
// c: u, v, n, radio, alto, tam, t0, cada, forma, color, colores, imagen, crece, t0giro, mira, reverencia, parpadeo, caen,
//    contador, contadorT0, contadorT1, contadorPx, caldero, t0caldero, burbujas, op, semilla
function _texOjo(forma, col) {
  const cv = document.createElement('canvas'), g = cv.getContext('2d');
  if (forma === 'dragon') {                       // almendra oscura, iris de color con venas, brillo
    cv.width = 160; cv.height = 112;
    const almendra = () => { g.beginPath(); g.moveTo(10, 56); g.quadraticCurveTo(80, -6, 150, 56); g.quadraticCurveTo(80, 118, 10, 56); g.closePath(); };
    almendra(); g.fillStyle = '#12060a'; g.fill();
    g.save(); almendra(); g.clip();
    const gr = g.createRadialGradient(80, 56, 4, 80, 56, 46);
    gr.addColorStop(0, '#fff6c8'); gr.addColorStop(.35, col); gr.addColorStop(.8, 'rgba(20,8,6,.9)'); gr.addColorStop(1, '#0a0304');
    g.fillStyle = gr; g.beginPath(); g.arc(80, 56, 46, 0, 6.2832); g.fill();
    g.strokeStyle = 'rgba(0,0,0,.4)'; g.lineWidth = 2;
    for (let k = 0; k < 18; k++) { const a = k / 18 * 6.2832; g.beginPath(); g.moveTo(80 + Math.cos(a) * 14, 56 + Math.sin(a) * 14);
      g.lineTo(80 + Math.cos(a + .2) * 44, 56 + Math.sin(a + .2) * 44); g.stroke(); }
    g.restore();
    almendra(); g.lineWidth = 6; g.strokeStyle = '#08020a'; g.stroke();
    g.fillStyle = 'rgba(255,255,255,.75)'; g.beginPath(); g.ellipse(62, 40, 7, 4, -.5, 0, 6.2832); g.fill();
  } else {                                        // globo ocular (ícono «Ojo de dragauro negro»): blanco, venas, sombra roja abajo
    cv.width = cv.height = 128;
    const gr = g.createRadialGradient(54, 50, 6, 64, 64, 62);
    gr.addColorStop(0, '#ffffff'); gr.addColorStop(.6, '#f1e4da'); gr.addColorStop(.88, '#c99083'); gr.addColorStop(1, '#5a1a12');
    g.fillStyle = gr; g.beginPath(); g.arc(64, 64, 61, 0, 6.2832); g.fill();
    g.save(); g.beginPath(); g.arc(64, 64, 61, 0, 6.2832); g.clip();
    g.strokeStyle = 'rgba(170,20,16,.55)'; g.lineCap = 'round';
    const r = rnd(7);
    for (let k = 0; k < 14; k++) {                // venas desde el borde hacia el iris
      const a = r() * 6.2832, l = 18 + r() * 16; g.lineWidth = 1 + r() * 1.6;
      g.beginPath(); g.moveTo(64 + Math.cos(a) * 62, 64 + Math.sin(a) * 62);
      g.quadraticCurveTo(64 + Math.cos(a + .25) * (62 - l * .6), 64 + Math.sin(a + .25) * (62 - l * .6), 64 + Math.cos(a - .1) * (62 - l), 64 + Math.sin(a - .1) * (62 - l));
      g.stroke();
    }
    const sombra = g.createLinearGradient(0, 70, 0, 128);
    sombra.addColorStop(0, 'rgba(120,10,8,0)'); sombra.addColorStop(1, 'rgba(110,8,6,.65)');
    g.fillStyle = sombra; g.fillRect(0, 70, 128, 58);
    g.restore();
    g.lineWidth = 3; g.strokeStyle = 'rgba(60,12,8,.8)'; g.beginPath(); g.arc(64, 64, 61, 0, 6.2832); g.stroke();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function _texPupila(forma, col) {
  const cv = document.createElement('canvas'), h = cv.getContext('2d');
  if (forma === 'dragon') {                       // pupila rasgada con filo encendido
    cv.width = 32; cv.height = 96;
    h.fillStyle = 'rgba(255,190,90,.55)'; h.beginPath(); h.ellipse(16, 48, 9, 44, 0, 0, 6.2832); h.fill();
    h.fillStyle = '#050101'; h.beginPath(); h.ellipse(16, 48, 6, 42, 0, 0, 6.2832); h.fill();
  } else {                                        // globo: iris de color con aro oscuro + pupila redonda + brillo
    cv.width = cv.height = 64;
    const gr = h.createRadialGradient(32, 32, 4, 32, 32, 30);
    gr.addColorStop(0, '#f6b25a'); gr.addColorStop(.45, col); gr.addColorStop(.9, '#4a1a06'); gr.addColorStop(1, '#2a0c04');
    h.fillStyle = gr; h.beginPath(); h.arc(32, 32, 30, 0, 6.2832); h.fill();
    h.fillStyle = '#050101'; h.beginPath(); h.arc(32, 32, 11, 0, 6.2832); h.fill();
    h.fillStyle = 'rgba(255,255,255,.85)'; h.beginPath(); h.ellipse(24, 22, 5, 3.5, -.6, 0, 6.2832); h.fill();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
async function _texIcono(url) {                   // medallón: el ícono recortado en círculo con aro oro
  const im = await cargarImg(url);
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d');
  g.save(); g.beginPath(); g.arc(64, 64, 58, 0, 6.2832); g.clip(); g.drawImage(im, 0, 0, 128, 128); g.restore();
  g.lineWidth = 7; g.strokeStyle = '#1a0e06'; g.beginPath(); g.arc(64, 64, 59, 0, 6.2832); g.stroke();
  g.lineWidth = 4; g.strokeStyle = '#d6ac54'; g.beginPath(); g.arc(64, 64, 58, 0, 6.2832); g.stroke();
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
async function capaOjos(c) {
  const r = rnd(c.semilla || 5), n = c.n || 20, R = c.radio || 2, tam = c.tam || .45, A = c.alto ?? 1.6;
  const forma = c.forma || 'globo', col = c.color || '#ffb21a', cols = c.colores || [col];
  const asp = forma === 'dragon' ? 1.43 : 1;      // ancho / alto del sprite del ojo
  const ojos = [];
  for (let i = 0; i < n; i++)                     // primero el azar del sitio de cada ojo (dos capas iguales = mismos sitios)
    ojos.push({ a: i / n * 6.2832 + r() * .12, h: (i % 2 ? .26 : -.16) + r() * .1, f: r() * 6.28, d: r() * .05, col: cols[i % cols.length] });
  const texIco = forma === 'icono' && c.imagen ? await _texIcono(c.imagen) : null;
  const cache = {}, tex = (k, f) => cache[k] || (cache[k] = f());
  for (const o of ojos) {
    const tO = texIco || tex('o' + o.col, () => _texOjo(forma, o.col));
    const glow = forma === 'dragon' ? o.col : forma === 'icono' ? '#ff6a2a' : '#ff9a3a';
    o.so = new THREE.Sprite(new THREE.SpriteMaterial({ map: tO, transparent: true, depthWrite: false }));
    o.sg = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex('g' + glow, () => texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)')),
      color: glow, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
    o.sg.renderOrder = 7; o.so.renderOrder = 8; scene.add(o.sg, o.so);
    if (!texIco) {
      o.sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex('p' + o.col, () => _texPupila(forma, o.col)), transparent: true, depthWrite: false }));
      o.sp.renderOrder = 9; scene.add(o.sp);
    }
  }
  // la línea de misión
  let cont = null;
  if (c.contador) {
    const cc = document.createElement('canvas'); cc.width = 1024; cc.height = 96;
    const tx = new THREE.CanvasTexture(cc); tx.colorSpace = THREE.SRGBColorSpace;
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, transparent: true, depthTest: false, depthWrite: false, sizeAttenuation: false }));
    sp.center.set(.5, 0); sp.renderOrder = 21; sp.frustumCulled = false; scene.add(sp);
    cont = { cc, gc: cc.getContext('2d'), tex: tx, sp, k: -1 };
  }
  const dibujaCont = k => {
    const { cc, gc } = cont, txt = `${c.contador}: ${k}/${n}`;
    gc.clearRect(0, 0, cc.width, cc.height);
    gc.font = `bold 58px 'Friz Quadrata TT', Georgia, serif`; gc.textAlign = 'center'; gc.textBaseline = 'middle'; gc.lineJoin = 'round';
    gc.lineWidth = 9; gc.strokeStyle = 'rgba(0,0,0,.9)'; gc.strokeText(txt, cc.width / 2, cc.height / 2, cc.width - 24);
    gc.fillStyle = k >= n ? '#ffffff' : '#ffd100'; gc.fillText(txt, cc.width / 2, cc.height / 2, cc.width - 24);
    cont.tex.needsUpdate = true; cont.k = k;
  };
  // el caldero
  let olla = null; const burb = [];
  if (c.caldero) {
    const Rc = c.caldero;
    const perfil = [[0, .2], [.5, .21], [.84, .32], [1, .55], [.97, .8], [.84, .98], [.88, 1.04], [.95, 1.08], [.86, 1.1]]
      .map(([x, y]) => new THREE.Vector2(x * Rc, y * Rc));
    const hierro = new THREE.MeshStandardMaterial({ color: '#2b2724', roughness: .5, metalness: .6, side: THREE.DoubleSide });
    const cuerpo = new THREE.Mesh(new THREE.LatheGeometry(perfil, 40), hierro); cuerpo.castShadow = true;
    olla = new THREE.Group(); olla.add(cuerpo);
    for (let k = 0; k < 3; k++) {
      const pata = new THREE.Mesh(new THREE.CylinderGeometry(.07 * Rc, .11 * Rc, .3 * Rc, 6), hierro);
      pata.position.set(Math.cos(k * 2.094) * .6 * Rc, .15 * Rc, Math.sin(k * 2.094) * .6 * Rc); pata.castShadow = true; olla.add(pata);
    }
    scene.add(olla);
    const tb = texturaRadial('rgba(220,255,170,1)', 'rgba(120,255,90,0)');
    for (let k = 0; k < 16; k++) {
      const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tb, color: c.burbujas || '#a8ff7a', transparent: true, depthWrite: false,
        blending: THREE.AdditiveBlending }));
      s.renderOrder = 8; scene.add(s); burb.push({ s, i: k, a: r() * 6.28, rr: r() * .6, f: r(), v: .45 + r() * .5 });
    }
  }
  const t0 = c.t0 ?? 0, cada = c.cada ?? .08, tc = c.t0caldero ?? -1e9, tg = c.t0giro ?? t0, revs = [].concat(c.reverencia ?? []);
  const der = new THREE.Vector3(), arr = new THREE.Vector3(), haciaCam = new THREE.Vector3(), p = new THREE.Vector3();
  actualizables.push(t => {
    camaraAhora(t);
    const op = claves(c.op, t, 1), centro = P(c.u, c.v, 0), cr = claves(c.crece, t, 1);
    der.setFromMatrixColumn(camera.matrixWorld, 0); arr.setFromMatrixColumn(camera.matrixWorld, 1);
    const caen = c.caen ?? 1e9, kc = clamp((t - caen) / 1.0);
    const hervor = 1 + 2 * clamp((t - caen - .8) / .3) * (1 - clamp((t - caen - 2.6) / 1.2));
    if (olla) {
      const k = (t < tc ? 0 : rebote((t - tc) / .6)) * op, Rc = c.caldero, bk = clamp((t - tc - .7) / .6) * op;
      olla.visible = k > .01; olla.position.copy(centro); olla.scale.setScalar(Math.max(k, 1e-3));
      burb.forEach(b => {
        const x = (t * b.v + b.f) % 1;
        b.s.position.set(centro.x + Math.cos(b.a + t * .7) * b.rr * Rc, centro.y + Rc * (1 + x * (1.2 + .6 * (hervor - 1))),
                         centro.z + Math.sin(b.a + t * .7) * b.rr * Rc);
        b.s.scale.setScalar(Math.max(Rc * (.16 + .14 * (1 - x)) * (1 + .3 * (hervor - 1)) * k, 1e-3));
        b.s.material.opacity = bk * (1 - x) * .85 * (b.i < 8 || hervor > 1.5 ? 1 : 0); b.s.visible = b.s.material.opacity > .01;
      });
    }
    const km = suave((t - (c.mira ?? 1e9)) / .45);
    let krv = 0;
    for (const tr of revs) krv = Math.max(krv, Math.sin(clamp((t - tr) / 1.0) * Math.PI));
    let parp = 1;
    for (const tp of (c.parpadeo || [])) { const x = (t - tp) / .24; if (x > 0 && x < 1) parp = Math.min(parp, .06 + .94 * Math.abs(Math.cos(x * Math.PI))); }
    const boca = olla ? c.caldero : .3, sc = suave(kc), fin = 1 - suave((kc - .55) / .45);
    const tm = c.mira ?? 1e9, vuelta = .3 * (Math.min(t, tm) - tg) + .045 * Math.max(0, t - tm);   // al mirar, casi se detiene (sin salto)
    const T = tam * cr, Rr = R * (1 + .7 * (cr - 1)), Ar = A * (1 + .5 * (cr - 1));
    let vivos = 0;
    ojos.forEach((o, i) => {
      const x = t - (t0 + i * cada + o.d); if (x >= 0) vivos++;
      const s = rebote(x / .35) * fin * op * (1 + km * .15);
      const vis = s > .01; o.so.visible = o.sg.visible = vis; if (o.sp) o.sp.visible = vis; if (!vis) return;
      const ang = o.a + vuelta + sc * sc * 9;                                     // gira despacio; al caer, en espiral
      const rad = Rr * (1 - sc) * (1 + .04 * Math.sin(t * 1.3 + o.f));
      const alt = (Ar + o.h + Math.sin(t * 1.7 + o.f) * .1 - krv * .4) * (1 - sc) + boca * sc;
      p.set(centro.x + Math.cos(ang) * rad, centro.y + alt, centro.z + Math.sin(ang) * rad);
      const sy = parp * (1 - .45 * krv), nace = clamp(1 - x / .5);
      o.so.position.copy(p); o.so.scale.set(T * asp * s, Math.max(T * s * sy, 1e-3), 1);
      o.sg.position.copy(p); o.sg.scale.setScalar(T * (2.4 + 1.6 * nace) * s);
      o.sg.material.opacity = Math.min(1, (.3 + .6 * nace + .25 * km) * clamp(s)) * (forma === 'globo' ? .6 : 1);
      if (!o.sp) return;
      haciaCam.copy(camera.position).sub(p).normalize().multiplyScalar(.03);
      const vaga = forma === 'dragon' ? [.17, .07] : [.15, .1];
      const ox = (1 - km) * Math.sin(t * .9 + o.f) * vaga[0] * T, oy = (1 - km) * Math.cos(t * .7 + o.f * 1.3) * vaga[1] * T;
      o.sp.position.copy(p).add(haciaCam).addScaledVector(der, ox * s).addScaledVector(arr, oy * s);
      if (forma === 'dragon') o.sp.scale.set(T * .21 * s * (1 - .45 * km), Math.max(T * .62 * s * sy, 1e-3), 1);
      else o.sp.scale.set(T * .5 * s, Math.max(T * .5 * s * sy, 1e-3), 1);
    });
    if (cont) {
      const ct0 = c.contadorT0 ?? t0 - .4, ct1 = c.contadorT1 ?? 1e9;
      const k = clamp((t - ct0) / .3) * (1 - clamp((t - ct1) / .4)) * op;
      cont.sp.visible = k > .01;
      if (cont.sp.visible) {
        const cuenta = Math.min(vivos, n); if (cuenta !== cont.k) dibujaCont(cuenta);
        const lleno = cuenta >= n ? clamp((t - (t0 + (n - 1) * cada + .1)) / .5) : 0;      // latido al completarse
        cont.sp.position.copy(centro); cont.sp.position.y += A + .9;
        const hh = (c.contadorPx || 32) / 1080 * (96 / 58) * 2 / camera.projectionMatrix.elements[5] * (1 + .18 * Math.sin(lleno * Math.PI));
        cont.sp.scale.set(hh * cont.cc.width / cont.cc.height, hh, 1); cont.sp.material.opacity = k;
      }
    }
  });
}

// ------------------------------------------------------------------ arranque
// ====== INMERSIÓN (7-dic-2026; spec estilo_atlas3d.md §3.6 + referencia_plaguelands §1; doc atlas3d_capas.md «inmersion») ======
// Capas nuevas, todas deterministas (rnd(semilla) y senos de fase fija: ni Math.random ni reloj):
//   brasa    {u,v,dy,tam,int:[[t,k]],op}  brasa naranja sobre el papel: sprite aditivo + PointLight; k=1 es el estallido.
//   fuego    {puntos:[[u,v,esc,dy]],op,semilla,luz,chispas,humo} llamas (billboards aditivos), chispas que suben y humo,
//            ancladas al TECHO del mundo real (raycast contra E._mundoObj en u,v) + luz cálida que parpadea.
//   ambiente {cielo:{arriba,abajo,op}, niebla:{color,densidad:[[t,k]]}, relleno:{arriba,abajo,int:[[t,k]]}}
//            cielo en degradado (esfera que sigue a la cámara), FogExp2 de color y luz de relleno cálida.
// La cámara rasante usa las claves normales de `camara` (con `sobre`) y, en la toma, `near`/`far` (E.near, E.far).
function techoMundo(u, v, def = 0) {
  const obj = E._mundoObj; if (!obj) return P(u, v, def).y;
  if (!E._mundoMallas) { E._mundoMallas = []; obj.traverse(o => { if (o.isMesh && o.material && o.material.blending !== THREE.AdditiveBlending && o.visible) E._mundoMallas.push(o); }); }
  obj.updateMatrixWorld(true);
  const rc = new THREE.Raycaster(new THREE.Vector3((u - .5) * MAPA, 500, (v - .5) * D), new THREE.Vector3(0, -1, 0), 0, 2000);
  const h = rc.intersectObjects(E._mundoMallas, false);
  return h.length ? h[0].point.y : P(u, v, def).y;
}
const ruidoDet = (t, f, ph) => .5 + .5 * (Math.sin(t * f + ph) * .55 + Math.sin(t * f * 2.37 + ph * 1.7) * .3 + Math.sin(t * f * 5.11 + ph * 2.9) * .15);   // parpadeo 0..1 sin azar
let _texLlama = null;
function texturaLlama() {
  if (_texLlama) return _texLlama;
  const cv = document.createElement('canvas'); cv.width = 64; cv.height = 128;
  const g = cv.getContext('2d'); g.translate(32, 100); g.scale(1, 1.9);
  const gr = g.createRadialGradient(0, 0, 0, 0, 0, 30);
  gr.addColorStop(0, 'rgba(255,250,200,1)'); gr.addColorStop(.25, 'rgba(255,200,70,.95)'); gr.addColorStop(.6, 'rgba(255,90,10,.55)'); gr.addColorStop(1, 'rgba(160,20,0,0)');
  g.fillStyle = gr; g.beginPath(); g.moveTo(0, -50); g.bezierCurveTo(26, -10, 30, 14, 0, 30); g.bezierCurveTo(-30, 14, -26, -10, 0, -50); g.fill();
  _texLlama = new THREE.CanvasTexture(cv); _texLlama.colorSpace = THREE.SRGBColorSpace; return _texLlama;
}

function capaBrasa(c) {
  const tex = texturaRadial('rgba(255,240,190,1)', 'rgba(255,100,10,0)'), tex2 = texturaRadial('rgba(255,150,40,.5)', 'rgba(255,80,0,0)');
  const nucleo = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false }));
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex2, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false }));
  nucleo.renderOrder = halo.renderOrder = 30; scene.add(halo, nucleo);
  const luz = new THREE.PointLight('#ff7a22', 0, c.luzDist ?? 60, 1.3); scene.add(luz);
  const tam = c.tam ?? 5, ph = (c.semilla ?? 3) * 1.7;
  actualizables.push(t => {
    const k = claves(c.int, t, 0), op = claves(c.op, t, 1), p = P(c.u, c.v, c.dy ?? .6);
    const f = .88 + .12 * ruidoDet(t, 9, ph), vis = k * op > .002;
    nucleo.visible = halo.visible = vis; luz.visible = vis; if (!vis) return;
    nucleo.position.copy(p); halo.position.copy(p); luz.position.copy(p).y += 1.2;
    nucleo.scale.setScalar(tam * (.12 + .5 * Math.min(k, 2)) * f); halo.scale.setScalar(tam * (.35 + 1.9 * Math.min(k, 2)) * f);
    nucleo.material.opacity = Math.min(1, .35 + k) * op; halo.material.opacity = Math.min(1, .25 + k * .8) * op;
    luz.intensity = (c.luz ?? 900) * k * op * f;
  });
}

function capaFuego(c) {
  const r = rnd(c.semilla || 41), pts = c.puntos || [], nL = c.llamas ?? 6, nS = c.chispas ?? 28, nH = c.humo === false ? 0 : (c.humo ?? 4);
  const tl = texturaLlama(), th = texturaNube(c.semilla || 9);
  const fu = pts.map(([u, v, esc = .5, dy = 0]) => {
    const y = techoMundo(u, v) + dy * esc, x = (u - .5) * MAPA, z = (v - .5) * D;
    const o = { x, y, z, esc, ph: r() * 40, ll: [], hu: [] };
    for (let i = 0; i < nL; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tl, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false }));
      s.renderOrder = 20; scene.add(s); o.ll.push({ s, off: r(), dx: (r() - .5) * esc * .7, dz: (r() - .5) * esc * .7, va: .75 + r() * .6 }); }
    for (let i = 0; i < nH; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: th, color: '#2a211b', transparent: true, depthWrite: false, opacity: 0, fog: false }));
      s.renderOrder = 8; scene.add(s); o.hu.push({ s, off: r(), vd: .7 + r() * .6, giro: r() * 6.28 }); }
    o.halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,170,70,.55)', 'rgba(255,90,10,0)'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false }));
    o.halo.renderOrder = 19; if (c.haloEncima) o.halo.material.depthTest = false; scene.add(o.halo);   // haloEncima (fo_nv): el halo no se corta contra la losa
    if ((c.luz ?? 1) > 0) { o.l = new THREE.PointLight('#ff8a32', 0, (c.luzDist ?? 2.8) * esc * 4, 1.6); scene.add(o.l); }
    o.ch = []; for (let i = 0; i < nS; i++) o.ch.push({ off: r(), vel: .35 + r() * .7, dx: (r() - .5) * 2, dz: (r() - .5) * 2, alt: .8 + r() * 1.6, fase: r() * 6.28 });
    return o;
  });
  const N = fu.length * nS, pos = new Float32Array(N * 3), col = new Float32Array(N * 3), geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const puntos = new THREE.Points(geo, new THREE.PointsMaterial({ size: c.chispaTam ?? .05, vertexColors: true, map: texturaRadial('rgba(255,230,160,1)', 'rgba(255,100,10,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false, sizeAttenuation: true }));
  puntos.frustumCulled = false; puntos.renderOrder = 25; scene.add(puntos);
  const viento = c.viento ?? [.5, 0];
  actualizables.push(t => {
    const op = claves(c.op, t, 1); let n = 0;
    for (const o of fu) {
      const e = o.esc, ap = Math.min(1, Math.max(0, op));
      const fl = ruidoDet(t, 7, o.ph);
      for (const q of o.ll) {
        const s = (t * q.va / .9 + q.off) % 1, a = ap * Math.pow(1 - s, .8) * (.7 + .3 * fl);
        q.s.visible = a > .01; if (!q.s.visible) continue;
        q.s.position.set(o.x + q.dx * (1 - s) + Math.sin(t * 5 + q.off * 20) * e * .08 * s, o.y + s * e * 1.1, o.z + q.dz * (1 - s));
        q.s.scale.set(e * .55 * (1 - .65 * s), e * 1.25 * (1 - .4 * s), 1); q.s.material.opacity = a;
      }
      o.halo.visible = ap > .01; o.halo.position.set(o.x, o.y + e * .3, o.z); o.halo.scale.setScalar(e * (2.2 + .8 * fl)); o.halo.material.opacity = ap * (.55 + .45 * fl);
      for (const q of o.hu) {
        const s = (t / (6 * q.vd) + q.off) % 1; q.s.visible = ap > .01;
        q.s.position.set(o.x + viento[0] * e * 2 * s, o.y + e * (.8 + 6 * s), o.z + viento[1] * e * 2 * s);
        const z = e * (1.2 + 4.5 * s); q.s.scale.set(z, z * .85, 1); q.s.material.rotation = q.giro + s * 1.2;
        q.s.material.opacity = ap * .5 * Math.sin(Math.PI * Math.pow(s, .7)) ;
      }
      if (o.l) o.l.intensity = ap * (c.luz ?? 1) * (c.luzInt ?? 6) * (.6 + .4 * fl) * (.5 + .5 * ruidoDet(t, 3.1, o.ph * 1.3)), o.l.position.set(o.x, o.y + e * .9, o.z);
      for (const q of o.ch) {
        const s = (t * q.vel + q.off) % 1, h = e * (.4 + q.alt * 3 * s), brillo = ap * (1 - s) * (.6 + .4 * Math.sin(t * 40 + q.fase));
        pos[n * 3] = o.x + (q.dx * e * .8 + viento[0] * e * 1.5) * s + Math.sin(t * 3 + q.fase) * e * .15 * s;
        pos[n * 3 + 1] = o.y + h; pos[n * 3 + 2] = o.z + (q.dz * e * .8 + viento[1] * e * 1.5) * s;
        col[n * 3] = brillo; col[n * 3 + 1] = brillo * (.75 - .45 * s); col[n * 3 + 2] = brillo * (.35 - .3 * s); n++;
      }
    }
    geo.attributes.position.needsUpdate = geo.attributes.color.needsUpdate = true;
  });
}

function capaAmbiente(c) {
  let dom = null, mat = null;
  if (c.cielo) {
    mat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false, transparent: false,
      uniforms: { uA: { value: new THREE.Color(c.cielo.arriba || '#1a1020') }, uB: { value: new THREE.Color(c.cielo.abajo || '#ff7a2a') }, uO: { value: 1 } },
      vertexShader: 'varying vec3 vD; void main() { vD = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: 'uniform vec3 uA, uB; uniform float uO; varying vec3 vD; void main() { float h = normalize(vD).y; vec3 c = mix(uB, uA, smoothstep(-.02, .55, h));\n'
        + ' gl_FragColor = vec4(c, uO);\n #include <colorspace_fragment>\n }' });
    dom = new THREE.Mesh(new THREE.SphereGeometry((E.far ?? 2000) * .45, 24, 16), mat); dom.renderOrder = -100; dom.frustumCulled = false; scene.add(dom);
  }
  let niebla = null;
  if (c.niebla) { niebla = new THREE.FogExp2(c.niebla.color || '#5a3a22', 0); scene.fog = niebla; }
  let rel = null;
  if (c.relleno) { rel = new THREE.HemisphereLight(c.relleno.arriba || '#ff8a40', c.relleno.abajo || '#0c1a0e', 0); scene.add(rel); }
  actualizables.push(t => {
    if (dom) { const op = claves(c.cielo.op, t, 1); dom.visible = op > .01; mat.uniforms.uO.value = op; camaraAhora(t); dom.position.copy(camera.position); }
    if (niebla) { niebla.density = claves(c.niebla.densidad, t, 0); if (c.niebla.color2) niebla.color.set(c.niebla.color).lerp(new THREE.Color(c.niebla.color2), claves(c.niebla.mezcla, t, 0)); }
    if (rel) rel.intensity = claves(c.relleno.int, t, 0);
  });
}

// SOMBRA AJUSTADA (8-dic, el usuario: «no tienes sombras en el tuyo»): la cámara de sombra cubría ±70-115 u fijos = cada
// texel de 3-6 cm de mapa → sombras borrosas y pálidas. Ahora se centra cada cuadro en lo que mira la cámara y su tamaño sigue
// a la distancia (±0,95 × dist, entre 14 y 115): a dist 30 la sombra es 4-8 veces más nítida. Con ambientación o E.sombra
// ({min, max, k}); sin ellas, como antes (las tomas viejas no cambian si se re-renderiza un tramo).
const _rcSol = new THREE.Raycaster(), _plSol = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), _fcSol = new THREE.Vector3(), _dSol = new THREE.Vector3();
function ajustarSol() {
  if (!(E.ambientacion || E.sombra) || E.sombra === false || E._escritorio) return;
  camera.updateMatrixWorld(); _rcSol.setFromCamera({ x: 0, y: 0 }, camera);
  if (!_rcSol.ray.intersectPlane(_plSol, _fcSol)) _fcSol.set(camera.position.x, 0, camera.position.z);
  const S = typeof E.sombra === 'object' ? E.sombra : {};
  const r = Math.min(S.max ?? 115, Math.max(S.min ?? 14, distFoco * (S.k ?? .95)));
  const [sx, sy, sz] = E.sol || [-40, 70, -30]; _dSol.set(sx, sy, sz).normalize();
  sol.position.copy(_fcSol).addScaledVector(_dSol, 160); sol.target.position.copy(_fcSol); sol.target.updateMatrixWorld();
  Object.assign(sol.shadow.camera, { left: -r, right: r, top: r, bottom: -r, near: 1, far: 340 }); sol.shadow.camera.updateProjectionMatrix();
}

window.cuadro = t => {
  ultimoT = t;
  for (const f of actualizables) f(t);
  luces(t); camaraEn(t); for (const f of posCamara) f(t); ajustarSol();
  renderDOF(t);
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

// ====== wow_bandas_9dic K9 (diseñado el 2-dic, integrado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ VUELO y OBJETO (K9 de wow_bandas_9dic, 2-dic-2026)
// VUELO: el dragón de wow.export teñido al color de OTRO vuelo. En wx/ solo está la piel NEGRA; en el juego los campeones
// azul, verde, bronce y rojo usan el MISMO modelo con otra piel, así que aquí se gira el matiz de SU textura en el shader
// (conserva escamas, vientre y membranas del arte original). vuelo = 'azul' | 'verde' | 'bronce' | 'rojo', o a mano:
// matiz (vueltas de color, -1..1), sat (×), valor (× del brillo), gamma (<1 aclara las sombras). Lo demás = capa «modelo».
const VUELOS = { azul: [.57, 1.1, 2.0, .8], verde: [.27, 1.0, 2.0, .8], bronce: [.04, 1.15, 2.3, .8], rojo: [-.06, 1.3, 2.3, .8] };
async function capaVuelo(c) {
  const antes = scene.children.length;
  await capaModelo(c);
  const p = VUELOS[c.vuelo] || [0, 1, 1, 1];
  const matiz = c.matiz ?? p[0], sat = c.sat ?? p[1], valor = c.valor ?? p[2], gamma = c.gamma ?? p[3];
  const f = x => Number(x).toFixed(4), clave = 'vuelo_' + [matiz, sat, valor, gamma].map(f).join('_');
  const glsl = [
    'vec3 vueloHSV(vec3 c) { vec4 K = vec4(0., -1. / 3., 2. / 3., -1.);',
    '  vec4 p = mix(vec4(c.bg, K.wz), vec4(c.gb, K.xy), step(c.b, c.g)); vec4 q = mix(vec4(p.xyw, c.r), vec4(c.r, p.yzx), step(p.x, c.r));',
    '  float d = q.x - min(q.w, q.y); return vec3(abs(q.z + (q.w - q.y) / (6. * d + 1e-10)), d / (q.x + 1e-10), q.x); }',
    'vec3 vueloRGB(vec3 c) { vec4 K = vec4(1., 2. / 3., 1. / 3., 3.); vec3 p = abs(fract(c.xxx + K.xyz) * 6. - K.www);',
    '  return c.z * mix(K.xxx, clamp(p - K.xxx, 0., 1.), c.y); }',
    `vec3 vueloTinte(vec3 c) { vec3 h = vueloHSV(c); h.x = fract(h.x + ${f(matiz)} + 1.); h.y = clamp(h.y * ${f(sat)}, 0., 1.);`,
    `  h.z = clamp(pow(h.z, ${f(gamma)}) * ${f(valor)}, 0., 1.); return vueloRGB(h); }`, ''].join('\n');
  for (const o of scene.children.slice(antes)) o.traverse(m => {
    if (!m.isMesh) return;
    for (const mat of (Array.isArray(m.material) ? m.material : [m.material])) {
      if (!mat.isMeshStandardMaterial || !mat.map) continue;          // la mancha de sombra y el aro no se tiñen
      mat.onBeforeCompile = sh => {
        sh.fragmentShader = glsl + sh.fragmentShader.replace('#include <map_fragment>',
          '#include <map_fragment>\n  diffuseColor.rgb = vueloTinte(diffuseColor.rgb);');
      };
      mat.customProgramCacheKey = () => clave;
      mat.needsUpdate = true;
    }
  });
}

// OBJETO: utilería del juego que no existe en wx/, hecha con piezas (forma):
//   'craneo'      cráneo de dragón (hueso, cuernos, colmillos) cuyos OJOS se encienden del color del vuelo; mira a +X
//   'pica'        asta de trofeo con argolla y trapo del color del vuelo (la argolla brilla con la intensidad)
//   'amuleto'     colgante dorado con volutas y GEMA apagada → encendida (el Amuleto Pirodraco)
//   'exclamacion' «!» dorado de misión de WoW con contorno oscuro (brilla un poco aunque no se pida)
//   'reloj'       reloj de arena de bronce: la arena baja en `ciclo` s y en `t` da una vuelta completa (el tiempo)
//   'estandarte'  estandarte de un general: asta, travesaño con remates dorados, paño RÍGIDO de llamas con punta y, de
//                 cimera, un cráneo de dragón con cuernos (forma 'craneo', sus ojos se encienden). Es el que lleva a la
//                 espalda el General Drakkisath en su modelo (displayId 10115). Mira a +X (como el cráneo); en `t` se vence
//                 hacia atrás, gira sobre su pie y cae con el paño boca arriba (sin modelo equivocado del jefe)
// Campos: forma, u, v, dy (número o claves), alto, giro (grados; +X = frente), t0, t1 (encoge al salir), entra ('sube' |
// 'escala' | 'crece'), camina [[t, u, v], …] (viaja en ARCO: `arco` = altura extra a medio tramo; a medio vuelo mira a
// donde va y crece ×(1 + viaje)), color (ojos/argolla/gema/luz), colorHalo, intensidad (claves 0..2), halo (tamaño del
// halo aditivo en múltiplos de `alto`: brilla al viajar y con la intensidad), estela (fantasmas del halo al viajar), luz
// (intensidad máx. de una luz puntual), gira (vueltas/min), flota [amp, vel], fase, zoom (claves), op (claves), ciclo, t,
// ancla
function texturaLlamas() {             // paño del estandarte: lenguas de fuego sobre naranja y rojo, gota roja y punta abajo
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 224;
  const g = cv.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 224);
  gr.addColorStop(0, '#ffb43a'); gr.addColorStop(.55, '#e2531c'); gr.addColorStop(1, '#7a140c');
  g.fillStyle = gr; g.fillRect(0, 0, 128, 224);
  g.fillStyle = 'rgba(255,214,90,.85)';
  for (let i = 0; i < 7; i++) {                                     // lenguas de fuego que suben
    const x = 10 + i * 18, h = 70 + (i * 37) % 60;
    g.beginPath(); g.moveTo(x - 9, 200); g.quadraticCurveTo(x - 12, 200 - h * .6, x + (i % 2 ? 6 : -6), 200 - h);
    g.quadraticCurveTo(x + 10, 200 - h * .5, x + 9, 200); g.closePath(); g.fill();
  }
  g.fillStyle = '#b3121a'; g.beginPath(); g.moveTo(64, 70); g.quadraticCurveTo(92, 120, 64, 150); g.quadraticCurveTo(36, 120, 64, 70); g.fill();
  g.strokeStyle = '#2a0c06'; g.lineWidth = 6; g.strokeRect(3, 3, 122, 218);
  g.globalCompositeOperation = 'destination-out';                  // punta abajo, como el paño de su espalda
  g.beginPath(); g.moveTo(0, 150); g.lineTo(64, 224); g.lineTo(0, 224); g.closePath(); g.fill();
  g.beginPath(); g.moveTo(128, 150); g.lineTo(64, 224); g.lineTo(128, 224); g.closePath(); g.fill();
  g.globalCompositeOperation = 'source-over';
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function objetoForma(c) {
  const g = new THREE.Group(), glow = [], f = c.forma || 'craneo';
  const std = (color, op = {}) => new THREE.MeshStandardMaterial(Object.assign({ color, roughness: .7, metalness: 0 }, op));
  const brilla = (m, k = 1.5) => { m.emissive = new THREE.Color(c.color || '#ffcf6a'); m.emissiveIntensity = 0;
    m.userData.k = k; m.userData.c0 = m.color.clone(); glow.push(m); return m; };
  const pon = (geo, mat, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z);
    m.castShadow = true; g.add(m); return m; };
  let arena = null;
  if (f === 'craneo') {
    const hueso = std('#d9cdb2', { roughness: .85 }), cuenca = std('#160f0a'), asta = std('#3a2a1c', { roughness: .6 });
    const boveda = new THREE.SphereGeometry(.5, 20, 14); boveda.scale(1.05, .8, .85); pon(boveda, hueso, 0, .5, 0);
    const hocico = new THREE.CylinderGeometry(.18, .36, 1.1, 10); hocico.rotateZ(-Math.PI / 2); hocico.scale(1, .75, 1);
    pon(hocico, hueso, .78, .38, 0);
    pon(new THREE.BoxGeometry(1.05, .1, .4), hueso, .62, .1, 0).rotation.z = .12;
    for (const s of [-1, 1]) {
      const cuerno = new THREE.ConeGeometry(.09, .9, 8); cuerno.translate(0, .45, 0);
      pon(cuerno, asta, -.25, .78, s * .26).rotation.set(s * .35, 0, 1.05);
      pon(new THREE.SphereGeometry(.12, 10, 8), cuenca, .32, .58, s * .3);
      pon(new THREE.SphereGeometry(.075, 10, 8), brilla(std('#000000', { roughness: .4 }), 3.2), .37, .58, s * .33);
      for (let k = 0; k < 4; k++) pon(new THREE.ConeGeometry(.035, .14, 5), hueso, .5 + k * .16, .2, s * .17).rotation.x = Math.PI;
    }
  } else if (f === 'pica') {
    const madera = std('#4a3020', { roughness: .9 }), hierro = std('#5b5b60', { roughness: .4, metalness: .7 });
    pon(new THREE.CylinderGeometry(.045, .06, 1.6, 8), madera, 0, .8, 0);
    pon(new THREE.ConeGeometry(.07, .3, 8), hierro, 0, 1.75, 0);
    const tela = brilla(std(c.color || '#c62a1e', { roughness: .8, side: THREE.DoubleSide }), 1.2);
    pon(new THREE.TorusGeometry(.1, .035, 8, 20), tela, 0, 1.3, 0).rotation.x = Math.PI / 2;
    const trapo = new THREE.PlaneGeometry(.24, .5, 1, 4); trapo.translate(.12, -.25, 0);
    const pa = trapo.attributes.position;                       // un poco ondulado
    for (let i = 0; i < pa.count; i++) pa.setZ(i, Math.sin(pa.getY(i) * 9) * .025);
    trapo.computeVertexNormals(); pon(trapo, tela, .06, 1.3, 0);
  } else if (f === 'amuleto') {
    const oro = std('#d8a23f', { roughness: .3, metalness: .9 });
    pon(new THREE.TorusGeometry(.42, .07, 10, 36), oro, 0, .5, 0);
    for (const s of [-1, 1]) pon(new THREE.TorusGeometry(.2, .045, 8, 20, Math.PI * 1.3), oro, s * .52, .64, 0).rotation.z = s > 0 ? -.5 : Math.PI + .5;
    pon(new THREE.TorusGeometry(.1, .03, 8, 16), oro, 0, 1.0, 0);
    for (let k = 0; k < 3; k++) pon(new THREE.SphereGeometry(.06, 8, 6), oro, Math.cos(k * 2.094 - 1.571) * .42, .5 + Math.sin(k * 2.094 - 1.571) * .42, .05);
    const gema = pon(new THREE.OctahedronGeometry(.27, 0), brilla(std('#3a1410', { roughness: .25, metalness: .2 }), 3.5), 0, .5, 0);
    gema.scale.set(.8, 1.15, .55);
  } else if (f === 'exclamacion') {
    const oro = brilla(std('#ffd23a', { roughness: .35, metalness: .3 }), 1.0);
    const negro = new THREE.MeshBasicMaterial({ color: '#1a0f00', side: THREE.BackSide });
    const barra = new THREE.CylinderGeometry(.24, .13, 1.15, 6), punto = new THREE.SphereGeometry(.17, 12, 10);
    pon(barra, oro, 0, 1.02, 0); pon(barra, negro, 0, 1.02, 0).scale.setScalar(1.13);
    pon(punto, oro, 0, .2, 0); pon(punto, negro, 0, .2, 0).scale.setScalar(1.2);
  } else if (f === 'reloj') {
    const bronce = std('#b07a2a', { roughness: .35, metalness: .85 });
    const vidrio = new THREE.MeshStandardMaterial({ color: '#d8ecff', roughness: .05, transparent: true, opacity: .3, depthWrite: false });
    const perfil = [];
    for (let i = 0; i <= 16; i++) { const y = i / 16; perfil.push(new THREE.Vector2(.08 + .34 * Math.pow(Math.abs(y * 2 - 1), .8), y * 1.4)); }
    pon(new THREE.LatheGeometry(perfil, 24), vidrio, 0, .12, 0);
    for (const y of [.06, 1.58]) pon(new THREE.CylinderGeometry(.52, .52, .1, 24), bronce, 0, y, 0);
    for (let k = 0; k < 3; k++) pon(new THREE.CylinderGeometry(.035, .035, 1.52, 6), bronce, Math.cos(k * 2.094) * .46, .82, Math.sin(k * 2.094) * .46);
    const polvoOro = brilla(std('#e8c070', { roughness: .9 }), .6);
    const arr = new THREE.ConeGeometry(.3, .5, 18); arr.rotateX(Math.PI); arr.translate(0, .25, 0);   // punta en el cuello
    const aba = new THREE.ConeGeometry(.34, .45, 18); aba.translate(0, .225, 0);                    // base en el fondo
    arena = { arriba: pon(arr, polvoOro, 0, .82, 0), abajo: pon(aba, polvoOro, 0, .12, 0),
              chorro: pon(new THREE.CylinderGeometry(.015, .015, .5, 5), polvoOro, 0, .57, 0) };
  } else if (f === 'estandarte') {
    const madera = std('#2a1a12', { roughness: .85 }), oro = std('#d8a23f', { roughness: .35, metalness: .85 });
    pon(new THREE.CylinderGeometry(.05, .07, 3.0, 8), madera, 0, 1.5, 0);
    pon(new THREE.CylinderGeometry(.04, .04, 1.5, 8), oro, 0, 2.86, 0).rotation.x = Math.PI / 2;      // travesaño (eje Z)
    for (const s of [-1, 1]) pon(new THREE.ConeGeometry(.07, .26, 8), oro, 0, 2.86, s * .82).rotation.x = s * Math.PI / 2;
    const paño = new THREE.PlaneGeometry(1.15, 1.85); paño.rotateY(Math.PI / 2);                     // de cara a +X
    pon(paño, brilla(std('#ffffff', { map: texturaLlamas(), roughness: .8, side: THREE.DoubleSide, transparent: true,
      alphaTest: .4 }), .35), .09, 1.92, 0);                       // delante del asta
    const cimera = objetoForma({ forma: 'craneo', color: c.color });
    cimera.g.scale.setScalar(.48); cimera.g.position.set(0, 2.9, 0); g.add(cimera.g); glow.push(...cimera.glow);
  }
  return { g, glow, arena };
}
function capaObjeto(c) {
  const { g, glow, arena } = objetoForma(c);
  const caja = new THREE.Box3().setFromObject(g), alto0 = (caja.max.y - caja.min.y) || 1, A = c.alto || 1;
  // el pivote va al CENTRO del objeto (el reloj da su vuelta en el sitio; con el pivote en la base giraba como rueda
  // alrededor de su pie y bajaba hasta la cabeza de Chronalis); la raíz sigue en la base: con giro 0 nada cambia
  const piv = new THREE.Group(); g.scale.setScalar(A / alto0); g.position.y = -caja.min.y * A / alto0 - A / 2;
  piv.position.y = A / 2; piv.add(g);
  const raiz = new THREE.Group(); raiz.add(piv); scene.add(raiz);
  const mats = []; g.traverse(o => { if (o.isMesh) { o.frustumCulled = false; mats.push(o.material); } });
  mats.forEach(m => { m.userData.op0 = m.opacity; m.userData.tr0 = m.transparent; });
  const col = new THREE.Color(c.color || '#ffcf6a'), colH = new THREE.Color(c.colorHalo || c.color || '#ffcf6a');
  const blanco = texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)');
  const sprite = () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: blanco, color: colH, transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0 })); s.renderOrder = 9; s.visible = false; scene.add(s); return s; };
  const halo = c.halo ? sprite() : null, estela = [];
  for (let i = 0; i < (c.halo ? (c.estela || 0) : 0); i++) estela.push(sprite());
  const luz = c.luz ? new THREE.PointLight(c.color || '#ffcf6a', 0, A * 14, 1.6) : null;
  if (luz) scene.add(luz);
  const t0 = c.t0 ?? -1e9, t1 = c.t1 ?? 1e9, gira = (c.gira || 0) * 6.2832 / 60, giro = (c.giro || 0) * Math.PI / 180;
  const k = Array.isArray(c.camina) && c.camina.length > 1 ? c.camina : null, arco = c.arco || 0;
  const donde = t => {                       // base (suelo + dy + arco), cuánto va viajando (0..1) y el rumbo
    let base, mov = 0, rumbo = null;
    if (k) {
      let i = 0;
      while (i < k.length - 2 && t > k[i + 1][0]) i++;
      const s = clamp((t - k[i][0]) / Math.max(k[i + 1][0] - k[i][0], 1e-6)), e = suave(s);
      const a = P(k[i][1], k[i][2]), b = P(k[i + 1][1], k[i + 1][2]);
      base = a.clone().lerp(b, e);                                 // altura interpolada: sin saltos al cruzar losas
      base.y += arco * 4 * e * (1 - e);
      if (s > 0 && s < 1) { mov = Math.sin(s * Math.PI); rumbo = Math.atan2(-(b.z - a.z), b.x - a.x); }
    } else base = P(c.u, c.v);
    base.y += claves(c.dy, t, 0);
    return { base, mov, rumbo };
  };
  if (c.ancla) anclasDef[c.ancla] = () => raiz.position.clone().add(new THREE.Vector3(0, A * 1.2, 0));
  actualizables.push(t => {
    const op = claves(c.op, t, 1), vis = t >= t0 && t <= t1 && op > .01;
    raiz.visible = vis;
    if (halo) halo.visible = false;
    for (const s of estela) s.visible = false;
    if (luz) luz.intensity = 0;
    if (!vis) return;
    const { base, mov, rumbo } = donde(t);
    if (c.flota) base.y += Math.sin((t - t0) * (c.flota[1] || 2) + (c.fase || 0)) * c.flota[0];
    if (c.entra === 'sube') base.y -= (1 - suave5((t - t0) / .7)) * A * 1.1;
    raiz.position.copy(base);
    let esE = c.entra === 'escala' ? suave5((t - t0) / .45) : c.entra === 'crece' ? rebote((t - t0) / .6) : 1;
    if (c.t1 !== undefined && c.t1 !== null) esE *= 1 - suave((t - (t1 - .3)) / .3);
    const esc = Math.max(esE, 1e-3) * claves(c.zoom, t, 1) * (1 + (c.viaje || 0) * mov);
    raiz.scale.setScalar(esc);
    let r = giro + (t - t0) * gira;
    if (rumbo !== null) { const d = Math.atan2(Math.sin(rumbo - r), Math.cos(rumbo - r)); r += d * clamp(mov * 2); }
    raiz.rotation.y = r;
    if (c.forma === 'estandarte')                                   // se vence en `t`: acelera como al caer (≈ 85° en .85 s)
      raiz.rotation.z = c.t !== undefined && c.t !== null ? 1.48 * Math.pow(clamp((t - c.t) / .85), 2) : 0;
    if (arena) {                                                    // reloj: la arena baja y en `t` da una vuelta
      const s = clamp((t - t0) / (c.ciclo || 8));
      arena.arriba.scale.setScalar(Math.max(.04, Math.sqrt(1 - s))); arena.abajo.scale.setScalar(Math.max(.04, Math.sqrt(s)));
      arena.chorro.visible = s < .98;
      piv.rotation.z = c.t !== undefined && c.t !== null ? 6.2832 * suave5((t - c.t) / .9) : 0;
    }
    const kk = claves(c.intensidad, t, c.forma === 'exclamacion' ? .7 : 0);
    for (const m of glow) { m.emissiveIntensity = kk * m.userData.k; m.color.lerpColors(m.userData.c0, col, clamp(kk) * .7); }
    for (const m of mats) { if (op < .999) { m.transparent = true; m.opacity = m.userData.op0 * op; }
      else { m.transparent = m.userData.tr0; m.opacity = m.userData.op0; } }
    const kh = Math.max(mov, clamp(kk) * .8) * op * Math.max(esE, 0);
    if (halo && kh > .01) {
      halo.visible = true; halo.position.copy(base); halo.position.y += A * esc * .5;
      halo.scale.setScalar(A * c.halo * esc * (.55 + .45 * Math.max(mov, clamp(kk)))); halo.material.opacity = kh * .9;
      estela.forEach((s, j) => {
        if (mov < .05) return;
        const q = donde(t - (j + 1) * .07);
        s.visible = true; s.position.copy(q.base); s.position.y += A * esc * .5;
        s.scale.setScalar(A * c.halo * esc * .6 * (1 - (j + 1) / (estela.length + 1))); s.material.opacity = mov * op * .5 * (1 - (j + 1) / (estela.length + 1));
      });
    }
    if (luz) { luz.position.copy(base); luz.position.y += A * esc * .6; luz.intensity = (c.luz || 0) * clamp(Math.max(kk, mov * .4)) * op; }
  });
}

// ======================================================================= fo_mojave_despues (Radio Yermo, 3-dic-2026)
// Capas nuevas del lote 1 del Kit Atlas (T1-T6, Pip-Boy). Solo se añadieron: no cambian nada de lo de arriba.
// niebla_guerra_t1 · valla_fosforo_t2 · cursor_pip_t2 · anillos_puesto_t3 · zarpazo_t4 · radcucarachas_t5 · latido_t6
// ====== fo_mojave_despues T1 (diseñado el 3-dic): capa nueva del kit
// NIEBLA DE GUERRA (3-dic, T1_mojave_cuatro de fo_mojave_despues: «cada facción puede creer que ganó», la «fog of war»
// con la que Jonathan Nolan explicó el final de la serie). El velo de los juegos de estrategia cae sobre el mapa ORIGINAL
// (se sigue viendo debajo: el velo de abajo nunca pasa de `densidad` y el de arriba de .3 × `densidad`; con .45, el
// máximo combinado ≈ .52, el tope de U2/§6). Con `op` se disipa al final: la toma termina en el mapa original limpio.
// Entra como un IRIS que se cierra hacia `centro` (radio de `radio0` unidades a 0 en `entra` s desde t0). Desde
// t1 − `aviso` laten bajo el velo, uno tras otro (cada `escalonAviso` s), los «contactos» de cada ojo en su color; en t1
// se abre un CLARO alrededor de cada ojo (radio `r` en unidades, en `abre` s con un rebote; `escalon` s entre uno y otro)
// con el filo encendido en su color: cada bando ve solo su claro.
// Dos velos (a `alto` y a `alto` + 1.1) con ruido que deriva = volumen sin sprites. Para papel PLANO (relieve 0).
// t0, t1, op (claves), centro [u, v], radio0, entra, abre, escalon, aviso, escalonAviso, ojos [{u, v, r, color}] (≤ 8),
// color (fondo del velo), color2 (jirones claros), densidad, alto, escala (del ruido), deriva [x, z], filo, semilla.
function capaNieblaGuerraT1(c) {
  const ojos = (c.ojos || []).slice(0, 8), N = ojos.length;
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, entra = c.entra || 1.6, abre = c.abre || .7, esc = c.escalon || 0;
  const aviso = c.aviso ?? 1.8, escA = c.escalonAviso ?? .38, R0 = c.radio0 || 60, [cu, cv] = c.centro || [.5, .5];
  const vO = [], vC = [], vB = [];
  for (let i = 0; i < 8; i++) {
    const o = ojos[i];
    vO.push(new THREE.Vector4(o ? (o.u - .5) * MAPA : 0, o ? (o.v - .5) * D : 0, 0, 0));
    vC.push(_col(o && o.color, '#7dff8a')); vB.push(0);
  }
  const comunes = { uT: { value: 0 }, uOp: { value: 0 }, uR: { value: R0 }, uC: { value: new THREE.Vector2((cu - .5) * MAPA, (cv - .5) * D) },
                    uO: { value: vO }, uOC: { value: vC }, uB: { value: vB }, uN: { value: N },
                    uCol: { value: _col(c.color, '#020a05') }, uCol2: { value: _col(c.color2, '#1f4a2c') },
                    uDer: { value: new THREE.Vector2(...(c.deriva || [.35, .12])) }, uFilo: { value: c.filo ?? .6 } };
  const fs = `varying vec3 vW;
    uniform float uT, uOp, uR, uDens, uEsc, uSem, uFilo, uCapa; uniform vec2 uC, uDer;
    uniform vec4 uO[8]; uniform vec3 uOC[8]; uniform float uB[8]; uniform int uN; uniform vec3 uCol, uCol2;
    float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    float ruido(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
      return mix(mix(h21(i), h21(i + vec2(1., 0.)), f.x), mix(h21(i + vec2(0., 1.)), h21(i + vec2(1., 1.)), f.x), f.y); }
    float fbm(vec2 p){ float s = 0., a = .5; for (int i = 0; i < 5; i++){ s += a * ruido(p); p = p * 2.03 + 17.1; a *= .5; } return s; }
    void main(){
      vec2 p = vW.xz;
      float n = fbm(p * uEsc + uDer * uT * (1. + uCapa) + uSem);
      float n2 = fbm(p * uEsc * 2.7 - uDer.yx * uT * 1.6 + uSem * 2.);
      float cubre = smoothstep(uR - 2.5, uR + 2.5, length(p - uC) + (n - .5) * 9.);     // el iris que se cierra
      float claro = 1., filo = 0., blip = 0.; vec3 cf = vec3(0.), cb = vec3(0.);
      for (int i = 0; i < 8; i++){
        if (i >= uN) break;
        float d = length(p - uO[i].xy) + (n2 - .5) * 1.2, r = uO[i].z;
        if (r > .01) claro *= smoothstep(r - .9, r + .5, d);                             // 0 dentro del claro (sin abrir: ni un poro)
        float q = (d - r) / .45, qb = d / 2.4;                                            // x*x, nunca pow() de base negativa (NaN)
        float f = exp(-q * q) * uO[i].w;
        if (f > filo) { filo = f; cf = uOC[i]; }
        float b = exp(-qb * qb) * uB[i];
        if (b > blip) { blip = b; cb = uOC[i]; }
      }
      float a = uDens * cubre * claro * (.55 + .45 * n) * uOp;
      vec3 col = mix(uCol, uCol2, smoothstep(.35, .85, n2) * .8);
      col = mix(col, cb * 1.3, blip * .85);  a = max(a, blip * .6 * cubre * uOp);       // contacto bajo el velo
      float fk = filo * uFilo * (1. - step(.5, uCapa));                                  // el filo, solo en el velo de abajo
      col = mix(col, cf * 1.6, fk);  a = max(a, fk * uOp);
      gl_FragColor = vec4(col, a);
      #include <colorspace_fragment>
    }`;
  const velos = [];
  for (const [k, dy, dens, escR] of [[0, 0, 1, 1], [1, 1.1, .3, 1.9]]) {
    const U = Object.assign({}, comunes, { uDens: { value: (c.densidad ?? .45) * dens }, uEsc: { value: (c.escala || .06) * escR },
                                           uSem: { value: (c.semilla || 7) * 1.37 + k * 11.3 }, uCapa: { value: k } });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(MAPA * 1.7, D * 1.7), new THREE.ShaderMaterial({ uniforms: U, transparent: true,
      depthWrite: false, vertexShader: 'varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
      fragmentShader: fs }));
    m.rotation.x = -Math.PI / 2; m.position.y = (c.alto ?? .35) + dy; m.renderOrder = 6 + k; m.frustumCulled = false; scene.add(m);
    velos.push([m, U]);
  }
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * suave((t - t0) / .3);
    for (const [m, U] of velos) { m.visible = op > .01; U.uT.value = t; U.uOp.value = op; }
    if (op <= .01) return;
    comunes.uR.value = R0 - (R0 + 8) * suave5((t - t0) / entra);       // acaba en −8: ni un poro en el centro
    ojos.forEach((o, i) => {
      const x = (t - t1 - i * esc) / abre, ta = t1 - aviso + i * escA;
      vO[i].z = (o.r || 4) * (x > 0 ? rebote(x) : 0);
      vO[i].w = clamp(x * 2) * (.8 + .2 * Math.sin(t * 3 + i * 1.7));
      vB[i] = suave((t - ta) / .2) * (1 - suave((t - t1) / .5)) * (.6 + .4 * Math.cos((t - ta) * 6.5));
    });
  });
}

// ====== fo_mojave_despues T2_shady_oeste (3-dic-2026): ★ «Nunca la pisas» = el cursor del jugador choca con el borde jugable
// ------------------------------------------------------------------ VALLA DE FÓSFORO (3-dic, T2_shady_oeste de fo_mojave_despues)
// «Nunca la pisas»: el borde del mapa jugable, que en el juego es un muro INVISIBLE, se enciende cuando algo choca con él:
// una cortina vertical de fósforo (líneas de barrido que suben, barrotes finos, filo brillante arriba y resplandor en la
// base) que nace en el punto del golpe y se extiende a los dos lados; en `t` el golpe la recorre como una onda con
// destello. Las puntas se desvanecen (solo se afirma lo medido). No es la `empalizada` (estacas de madera que brotan) ni el
// aura de una losa. Campos: ruta [[u, v]] (el borde, 2+ puntos), golpe [u, v] (de dónde nace y dónde pega; por defecto el
// centro de la ruta), t0 (se enciende), dur (.35 s en cubrir la ruta y subir), t (golpe: onda + destello; opcional), t1
// (se apaga en .4 s), alto (2.2), color ('#8dffa0'), barrotes (1.1 unidades entre barrotes), dy (0), op (claves), ancla
function capaVallaFosforoT2(c) {
  const { pts, total } = polilinea(c.ruta, .25);
  const gp = c.golpe || muestra(pts, total / 2);
  let dG = 0, mejor = 1e9;
  for (const [u, v, d] of pts) { const e = Math.hypot((u - gp[0]) * MAPA, (v - gp[1]) * D); if (e < mejor) { mejor = e; dG = d; } }
  const n = pts.length, pos = new Float32Array(n * 6), aD = [], aH = [], idx = [];
  for (let i = 0; i < n; i++) { aD.push(pts[i][2], pts[i][2]); aH.push(0, 1); }
  for (let i = 0; i < n - 1; i++) { const a = i * 2, b = a + 2; idx.push(a, a + 1, b, a + 1, b + 1, b); }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setAttribute('aD', new THREE.Float32BufferAttribute(aD, 1));
  geo.setAttribute('aH', new THREE.Float32BufferAttribute(aH, 1));
  geo.setIndex(idx);
  const u = { uT: { value: 0 }, uK: { value: 0 }, uFr: { value: 0 }, uG: { value: dG }, uTot: { value: total },
              uOnda: { value: -1 }, uPaso: { value: c.barrotes || 1.1 }, uC: { value: new THREE.Color(c.color || '#8dffa0') } };
  const mat = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    vertexShader: `attribute float aD; attribute float aH; varying float vD; varying float vH;
      void main(){ vD = aD; vH = aH; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
    fragmentShader: `varying float vD; varying float vH; uniform float uT, uK, uFr, uG, uTot, uOnda, uPaso; uniform vec3 uC;
      void main(){
        float s = abs(vD - uG);
        float vivo = 1. - smoothstep(uFr - .8, uFr, s);                          // lo que ya cubrió desde el golpe
        float puntas = smoothstep(0., uTot * .22, min(vD, uTot - vD));          // las puntas se desvanecen
        float base = exp(-vH * 4.) * .6;                                         // resplandor sobre el papel
        float e = (vH - .97) / .05, filo = exp(-e * e);                         // filo brillante arriba (x*x: pow(<0) no vale)
        float barrido = .16 + .16 * smoothstep(.35, .65, fract(vH * 7. - uT * 1.8));   // líneas de barrido que suben
        float q = fract(vD / uPaso + .5) - .5;
        float w = q * uPaso / .07, barrote = exp(-w * w) * .55;                 // barrotes finos
        float onda = 0.;
        if (uOnda >= 0.) {                                                       // el golpe: onda a los lados + destello
          float r = uOnda * 9., amp = exp(-uOnda * 2.2), z = (s - r) / .9;
          onda = amp * (1.6 * exp(-z * z) + 2.2 * exp(-s * s / .8) * exp(-uOnda * 6.));
        }
        float a = (base + filo + barrido * (1. - vH * .35) + barrote + onda) * vivo * puntas * uK;
        vec3 col = mix(uC, vec3(.92, 1., .94), clamp(filo * .45 + onda * .4, 0., 1.));
        gl_FragColor = vec4(col * a, 1.); }`,
  });
  const m = new THREE.Mesh(geo, mat); m.renderOrder = 8; m.frustumCulled = false; m.visible = false; scene.add(m);
  const alto = c.alto || 2.2, t0 = c.t0 ?? 0, dur = c.dur || .35, dy = c.dy ?? 0;
  if (c.ancla) anclasDef[c.ancla] = () => P(gp[0], gp[1], alto * 1.2 + dy);
  actualizables.push(t => {
    const k = suave((t - t0) / dur);
    const op = claves(c.op, t, 1) * (c.t1 != null ? 1 - suave((t - c.t1) / .4) : 1) * (.93 + .07 * Math.sin(t * 13));
    m.visible = t >= t0 && k > .001 && op > .01; if (!m.visible) return;
    const h = alto * suave((t - t0) / (dur * .8));
    for (let i = 0; i < n; i++) {                                 // P() en cada cuadro: sigue al papel (y a losas, si las hay)
      const b = P(pts[i][0], pts[i][1], dy);
      pos[i * 6] = b.x; pos[i * 6 + 1] = b.y; pos[i * 6 + 2] = b.z;
      pos[i * 6 + 3] = b.x; pos[i * 6 + 4] = b.y + h; pos[i * 6 + 5] = b.z;
    }
    geo.attributes.position.needsUpdate = true;
    u.uT.value = t; u.uK.value = op; u.uFr.value = (Math.max(dG, total - dG) + 1) * k;
    u.uOnda.value = c.t != null && t >= c.t ? t - c.t : -1;
  });
}
// ------------------------------------------------------------------ CURSOR DEL PIP-BOY (3-dic, T2_shady_oeste de fo_mojave_despues)
// «Nunca la pisas»: el marcador del jugador del mapa del Pip-Boy (flecha plana de fósforo con muesca atrás, filo oscuro y
// halo; Bahnschrift no trae ▲, por eso es geometría) aparece al principio de `ruta` con un pop, corre por ella mirando a
// donde va (acelera: llega con impulso), en `t` CHOCA con el final (la PUNTA toca el último punto), rebota hacia atrás,
// cabecea un «no» que se apaga y se queda arrimado parpadeando. No deja rastro (no son `huellas` ni `ruta`).
// Campos: ruta [[u, v]] (del arranque al punto del choque), t0 (aparece; echa a andar a los .1 s), t (choca), t1 (se apaga
// en .35 s), tam (2.4: largo de la flecha en unidades), color ('#dcffe0'), filo ('#02140a'), halo ('rgba(150,255,170,1)'),
// retro (1.2 unidades que rebota), parpadeo (2.4 Hz ya pegado), dy (.45), op (claves), ancla
function capaCursorPipT2(c) {
  const { pts, total } = polilinea(c.ruta, .2);
  const tam = c.tam || 2.4, sc = tam / 1.7;
  const flecha = k => {                       // punta en +X (como los modelos), muesca atrás; tendida sobre el papel
    const s = new THREE.Shape();
    s.moveTo(1 * k, 0); s.lineTo(-.7 * k, .62 * k); s.lineTo(-.38 * k, 0); s.lineTo(-.7 * k, -.62 * k); s.closePath();
    const g = new THREE.ShapeGeometry(s); g.rotateX(-Math.PI / 2); return g;
  };
  const cuerpo = new THREE.Mesh(flecha(sc), new THREE.MeshBasicMaterial({ color: c.color || '#dcffe0', transparent: true,
    depthWrite: false, side: THREE.DoubleSide }));
  const borde = new THREE.Mesh(flecha(sc * 1.22), new THREE.MeshBasicMaterial({ color: c.filo || '#02140a', transparent: true,
    depthWrite: false, side: THREE.DoubleSide }));
  borde.position.x = -.08 * sc;               // el filo no asoma por delante de la punta (choca la punta, no el filo)
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(c.halo || 'rgba(150,255,170,1)', 'rgba(60,255,110,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true }));   // sin depthTest: el suelo cortaba el halo
  borde.renderOrder = 9; halo.renderOrder = 9; cuerpo.renderOrder = 10;
  const raiz = new THREE.Group(); raiz.add(borde, cuerpo); scene.add(raiz, halo);
  raiz.visible = halo.visible = false;
  const t0 = c.t0 ?? 0, tc = c.t ?? (t0 + 1), arr = t0 + .1, retro = c.retro ?? 1.2, hz = c.parpadeo || 2.4;
  const recorre = Math.max(total - sc * 1.02, .01);           // hasta que la PUNTA toca el final de la ruta
  const rumbo = d => {
    const a = muestra(pts, Math.max(d - .3, 0)), b = muestra(pts, Math.min(d + .3, total));
    return Math.atan2(-(b[1] - a[1]) * D, (b[0] - a[0]) * MAPA);
  };
  if (c.ancla) anclasDef[c.ancla] = () => raiz.position.clone().add(new THREE.Vector3(0, 1.5, 0));
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (c.t1 != null ? 1 - suave((t - c.t1) / .35) : 1);
    const vis = t >= t0 && op > .01; raiz.visible = halo.visible = vis; if (!vis) return;
    let d, cabeceo = 0, golpe = 0, parp = 1;
    if (t < tc) { const x = clamp((t - arr) / Math.max(tc - arr, .01)); d = recorre * .5 * (x + x * x); }
    else {
      const b = t - tc;
      d = recorre - retro * (suave(b / .16) - .45 * suave((b - .16) / .35));    // rebota y se queda arrimado
      cabeceo = .3 * Math.exp(-b * 4) * Math.sin(b * 38);                      // «no»: cabecea y se apaga
      golpe = Math.exp(-b * 6);
      if (b > .6) parp = .62 + .38 * (.5 + .5 * Math.cos((b - .6) * hz * 6.2832));
    }
    const q = muestra(pts, Math.max(d, 0)), pop = Math.max(rebote((t - t0) / .3), .001);
    raiz.position.copy(P(q[0], q[1], c.dy ?? .45));
    raiz.rotation.set(0, rumbo(Math.max(d, 0)) + cabeceo, 0);
    raiz.scale.setScalar(pop);
    cuerpo.material.opacity = op * parp; borde.material.opacity = op * .85;
    halo.position.copy(raiz.position); halo.position.y += .1;
    halo.scale.setScalar(tam * (1.9 + 1.6 * golpe) * (1 + .08 * Math.sin(t * 7)) * pop);
    halo.material.opacity = op * (.55 + .45 * golpe) * parp;
  });
}

// ====== fo_mojave_despues T3_rnc_tres (diseñado el 3-dic): capa nueva del kit
// ------------------------------------------------------------------ ANILLOS DEL PUESTO → DIANA (3-dic, T3_rnc_tres)
// «Biff, que lleva VEINTICINCO AÑOS en el mismo puesto»: anillos de crecimiento de un tronco que brotan UNO POR AÑO en el
// mismo punto del papel (del centro hacia fuera; cada uno nace grueso y brillante, un poco por dentro, y se asienta fino;
// los de cada 5 años, más marcados) y luego «respiran» con una onda lenta. «El Necrófago VENDE SU POSICIÓN»: en `diana`
// los mismos anillos se vuelven `colorDiana`, se cierran (escala → `cierra`), los que no son múltiplo de 5 se apagan, un
// anillo barre de fuera hacia dentro y aparece una cruz de mira con un punto que late: el puesto de 25 años hecho blanco.
// Plano pegado al suelo, mezcla normal (el rojo se lee rojo sobre el fósforo); solo depende de t (determinista).
// u, v, n (25, máx. 40), r0 (.3), paso (.075), ancho (.035), color, t0, dur (los n anillos en dur s), t1, op (claves),
// dy (.08), diana (t; sin ella no hay diana), colorDiana ('#c0302a'), cierra (.8), cruz (true), ancla,
// ritmo ('lineal' | 'eo': el anillo i nace cuando 1-(1-s)³ = i/(n-1), la curva del contador de mg_fo, para que cada
// anillo brote con su número en el HUD; 3-dic, ajuste del crítico)
function capaAnillosPuestoT3(c) {
  const n = Math.min(c.n || 25, 40), r0 = c.r0 ?? .3, paso = c.paso ?? .075, ancho = c.ancho ?? .035;
  const R = (r0 + (n - 1) * paso) * 1.2 + .3;
  const U = { uT: { value: 0 }, uT0: { value: c.t0 || 0 }, uDur: { value: c.dur || 2 }, uN: { value: n }, uR0: { value: r0 },
              uPaso: { value: paso }, uAncho: { value: ancho }, uR: { value: R }, uCol: { value: _col(c.color, '#ffc04a') },
              uColD: { value: _col(c.colorDiana, '#c0302a') }, uD: { value: c.diana ?? 1e9 }, uCierra: { value: c.cierra ?? .8 },
              uCruz: { value: c.cruz === false ? 0 : 1 }, uOp: { value: 1 },
              uEo: { value: c.ritmo === 'eo' ? 1 : 0 } };
  const m = new THREE.Mesh(new THREE.PlaneGeometry(R * 2, R * 2), new THREE.ShaderMaterial({ uniforms: U, transparent: true,
    depthWrite: false,
    vertexShader: 'varying vec2 vP; uniform float uR; void main(){ vP = (uv * 2. - 1.) * uR; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `varying vec2 vP; uniform float uT, uT0, uDur, uN, uR0, uPaso, uAncho, uD, uCierra, uCruz, uOp, uEo; uniform vec3 uCol, uColD;
      void main(){
        float dd = uT - uD, kD = smoothstep(0., .5, dd);                          // de 0 a 1 al volverse diana
        float esc = mix(1., uCierra, smoothstep(0., .6, dd));                     // la diana se cierra
        float r = length(vP) / esc, luz = 0.;
        for (int i = 0; i < 40; i++) {
          float fi = float(i);
          if (fi >= uN) break;
          float k = fi / max(uN - 1., 1.);
          k = mix(k, 1. - pow(max(1. - k, 0.), 1. / 3.), uEo);                            // 'eo': mismo ritmo que el contador
          float a = uT - (uT0 + uDur * k);                                         // edad del anillo i (el año i + 1)
          if (a < 0.) continue;
          float cinco = mod(fi + 1., 5.) < .5 ? 1. : 0.;
          float rr = (uR0 + uPaso * fi) * (1. - .3 * exp(-a * 9.));               // brota un poco por dentro y se asienta
          float w = uAncho * (1. + 2.5 * exp(-a * 4.)) * (1. + .6 * cinco);
          float b = (.55 + 1.3 * exp(-a * 3.)) * (1. + .45 * cinco);
          b *= .82 + .18 * sin(uT * 2.4 - fi * .45);                              // la madera respira: onda lenta hacia fuera
          b *= mix(1., mix(.15, 1.35, cinco), kD);                                // diana: quedan los de cada 5 años
          float q = (r - rr) / w;
          luz += exp(-q * q) * b;
        }
        float rMax = uR0 + uPaso * (uN - 1.);
        float barre = mix(rMax * 1.15, 0., smoothstep(0., .7, dd));               // anillo que barre de fuera hacia dentro
        float qb = (r - barre) / .06;
        luz += step(0., dd) * (1. - step(.75, dd)) * exp(-qb * qb) * 1.8;
        float kC = uCruz * smoothstep(.25, .55, dd), largo = rMax * 1.08 * smoothstep(.25, .6, dd);
        float lx = abs(vP.x) / esc, ly = abs(vP.y) / esc;
        float qx = lx / .03, qy = ly / .03;
        float brazo = exp(-qy * qy) * step(rMax * .22, lx) * (1. - step(largo, lx))
                    + exp(-qx * qx) * step(rMax * .22, ly) * (1. - step(largo, ly));
        luz += brazo * kC * 1.2;                                                  // cruz de mira con el centro libre
        luz += kC * exp(-r * r * 60.) * (1.1 + .7 * sin(uT * 12.));               // punto que late en el centro
        vec3 col = mix(uCol, uColD, kD);
        col = mix(col, vec3(1., .97, .88), clamp(luz - 1.2, 0., .45));            // núcleo blanco donde más brilla
        gl_FragColor = vec4(col, clamp(luz, 0., 1.) * uOp);
        #include <colorspace_fragment>
      }` }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = 7; m.frustumCulled = false; m.visible = false; scene.add(m);
  if (c.ancla) anclasDef[c.ancla] = () => m.position.clone().add(new THREE.Vector3(0, .6, 0));
  actualizables.push(t => {
    const t0 = c.t0 || 0, t1 = c.t1 ?? 1e9, op = claves(c.op, t, 1);
    m.visible = t >= t0 && t <= t1 && op > .01; if (!m.visible) return;
    U.uT.value = t; U.uOp.value = op; m.position.copy(P(c.u, c.v, c.dy ?? .08));
  });
}

// ZARPAZO (3-dic-2026, fo_mojave_despues T4 «Hay cuatro … garras mortales»): n tajos de garra que RASGAN el papel o la
// cara de una losa en `dur` s (núcleo oscuro = la herida, filo claro y halo del color) con una chispa en la punta mientras
// corta; luego se queda hasta que `op` lo apaga. Pisa lo que haya debajo (suelo: papel o losa), sin mentir sobre el mapa.
// c: u, v (centro), largo (2.2 u), ancho (.9 u, lo que ocupan los n tajos), n (3), giro (grados; 0 = el corte avanza al
//    este, 90 = al norte), t0, dur (.22), color ('#9dff3a'), nucleo ('#020a04'), op (claves), dy (.07), semilla (7)
function capaZarpazoT4(c) {
  const largo = c.largo || 2.2, ancho = c.ancho || .9, n = Math.max(1, c.n || 3), r = rnd(c.semilla || 7);
  const col = c.color || '#9dff3a', hx = parseInt(col.slice(1), 16);
  const rgba = a => `rgba(${(hx >> 16) & 255},${(hx >> 8) & 255},${hx & 255},${a})`;
  const claro = k => Math.round(((hx >> k) & 255) * .4 + 255 * .6);
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 288;
  const g = cv.getContext('2d');
  const tajo = (y0, curva, inc, w, esc) => {             // contorno: entra grueso y se afila al salir
    const arr = [], abj = [];
    for (let i = 0; i <= 40; i++) {
      const s = i / 40, x = 18 + 476 * s, y = y0 + curva * Math.sin(Math.PI * s) + inc * (s - .5);
      const a = w * esc * Math.pow(Math.sin(Math.PI * (.04 + s * .94)), .6) * (1 - .45 * s);
      arr.push([x, y - a]); abj.push([x, y + a]);
    }
    g.beginPath(); arr.concat(abj.reverse()).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill();
  };
  const formas = [];
  for (let i = 0; i < n; i++) {
    const y0 = 144 + (n > 1 ? (i / (n - 1) - .5) * 150 : 0);
    formas.push([y0 + (r() - .5) * 10, (r() - .5) * 22, (r() - .5) * 26, 13 + r() * 5]);
  }
  g.save(); g.shadowColor = rgba(1); g.shadowBlur = 26; g.fillStyle = rgba(.55);
  for (const f of formas) tajo(f[0], f[1], f[2], f[3], 1.9);
  g.restore();
  g.fillStyle = `rgba(${claro(16)},${claro(8)},${claro(0)},.95)`; for (const f of formas) tajo(f[0], f[1], f[2], f[3], 1.2);
  g.fillStyle = c.nucleo || '#020a04'; for (const f of formas) tajo(f[0], f[1], f[2], f[3], .78);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const geo = new THREE.PlaneGeometry(largo, ancho * 1.4); geo.translate(largo / 2, 0, 0); geo.rotateX(-Math.PI / 2);
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3,
    polygonOffsetUnits: -3, side: THREE.DoubleSide, toneMapped: false, opacity: 0 });
  const m = new THREE.Mesh(geo, mat); m.renderOrder = 7; m.visible = false; scene.add(m);
  const chispa = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(240,255,225,1)', rgba(0)), transparent: true,
    depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 }));
  chispa.scale.setScalar(ancho * 1.6); chispa.renderOrder = 8; chispa.visible = false; scene.add(chispa);
  const gr = (c.giro || 0) * Math.PI / 180, dx = Math.cos(gr), dz = -Math.sin(gr);
  const t0 = c.t0 || 0, dur = c.dur || .22, dy = c.dy ?? .07;
  const u0 = c.u - dx * largo / 2 / MAPA, v0 = c.v - dz * largo / 2 / D;
  m.rotation.y = gr;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), p = suave((t - t0) / dur);
    m.visible = t >= t0 && op > .01 && p > .001;
    if (m.visible) {
      const a = P(u0, v0, 0), y = Math.max(a.y, P(c.u, c.v, 0).y) + dy;
      m.position.set(a.x, y, a.z); m.scale.set(Math.max(p, 1e-3), 1, 1); tex.repeat.set(Math.max(p, 1e-3), 1);
      mat.opacity = op;
    }
    const e = t - t0 - dur, kc = t >= t0 ? (e < 0 ? 1 : 1 - suave(e / .3)) : 0;
    chispa.visible = kc * op > .01;
    if (chispa.visible) {
      chispa.position.copy(P(u0 + dx * largo * p / MAPA, v0 + dz * largo * p / D, dy + .12));
      chispa.material.opacity = kc * op;
    }
  });
}

// ------------------------------------------------------------------ RADCUCARACHAS (3-dic-2026, T5_khan_novac de
// fo_mojave_despues: «como las cucarachas, siempre sobreviven»)
// Radcucarachas de Fallout hechas con código (en Fallout no hay wow.export): caparazón de segmentos con la costura de los
// élitros, escudo sobre la cabeza, panza clara, 6 patas que andan en trípode y 2 antenas largas que se mecen. Miran a +X
// (como los modelos), corren sobre el PAPEL (sueloTerreno: pasan POR DEBAJO de una losa levantada, no se suben a ella)
// y echan sombra (cuerpo y escudo). Todo depende solo de t (determinista con `semilla`). Dos modos:
//  · NIDO (`poligono`, o `centro` + `radio`): asoman del papel bajo la losa entre t0 y t0 + .6 y escapan por el lado
//    corto de la forma (`vel`, con arrancones y zigzag). `vuelca` [da, db] = segundos DESDE t0 (así toma() no tiene que
//    convertirlos): en da el golpe las empuja y las tumba patas arriba (saltito + media vuelta; patalean) y en db se
//    enderezan y huyen hacia `rumbo` [du, dv] a `velHuye`.
//  · PLAGA (`ruta` [[u, v], …]): una cada `paso` unidades de la ruta (± `lado` a los lados); brotan en ola desde el
//    inicio (la ola tarda `dur` s en llegar al final), corren por la ruta `vida` s y se entierran; las de los últimos
//    `quedan` unidades no se entierran: frenan y deambulan (más abiertas a los lados).
// Campos: poligono | centro + radio | ruta, n (nido), paso, lado, t0, dur, vida, quedan, vuelca, rumbo, vel, velHuye,
// tam (largo del cuerpo, unidades), color (caparazón), panza, op (claves), semilla, ancla (sobre la primera)
function capaRadcucarachasT5(c) {
  const r = rnd(c.semilla || 23), tam = c.tam || 1.2, t0 = c.t0 ?? 0;
  const col = new THREE.Color(c.color || '#7a3c18'), tono = k => '#' + col.clone().multiplyScalar(k).getHexString();
  // --- textura del caparazón: u 0-.5 = panza, u .5-1 = lomo (u .75 = arriba); v = de la cola (0) a la cabeza (1)
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 256;
  const g = cv.getContext('2d');
  g.fillStyle = c.panza || '#d4a96e'; g.fillRect(0, 0, 64, 256);
  const gr = g.createLinearGradient(64, 0, 128, 0);
  gr.addColorStop(0, tono(.4)); gr.addColorStop(.5, tono(1.2)); gr.addColorStop(1, tono(.4));
  g.fillStyle = gr; g.fillRect(64, 0, 64, 256);
  for (let y = 22; y < 250; y += 21) {                                   // segmentos
    g.fillStyle = 'rgba(22,8,2,.6)'; g.fillRect(64, y, 64, 3);
    g.fillStyle = 'rgba(105,66,30,.5)'; g.fillRect(0, y, 64, 2);
  }
  g.fillStyle = 'rgba(12,4,1,.85)'; g.fillRect(94, 64, 4, 192);          // costura de los élitros (de la cola a 3/4)
  g.fillStyle = 'rgba(255,214,160,.16)'; g.fillRect(78, 0, 7, 256); g.fillRect(107, 0, 7, 256);   // brillo de la quitina
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  // --- piezas compartidas (cuerpo de largo 1, mirando a +X, patas en el suelo y = 0)
  const perfil = [];
  for (let i = 0; i <= 18; i++) {
    const a = -Math.PI / 2 + Math.PI * i / 18;
    perfil.push(new THREE.Vector2(Math.max(.25 * Math.cos(a) * (1 - .16 * Math.sin(a)) * (1 + .03 * Math.sin(a * 16)), .001), .5 * Math.sin(a)));
  }
  const geoC = new THREE.LatheGeometry(perfil, 24);                      // eje Y → X: cola en -X, cabeza en +X
  geoC.rotateZ(-Math.PI / 2); geoC.scale(1, .44, 1); geoC.translate(0, .17, 0);
  const geoE = new THREE.SphereGeometry(1, 18, 10); geoE.scale(.17, .07, .22); geoE.translate(.38, .215, 0);   // escudo
  const geoH = new THREE.SphereGeometry(.075, 12, 8); geoH.scale(1, .8, 1.1); geoH.translate(.56, .14, 0);     // cabeza
  const CAD = [[.24, .34, .28], [.05, .02, .44], [-.12, -.34, .42]];     // x de la cadera, pie adelante/atrás, pie afuera
  const geoP = [];
  for (const s of [1, -1]) for (let j = 0; j < 3; j++) {                  // 0-2 lado +z, 3-5 lado -z
    const [, fx, fz] = CAD[j];
    geoP.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0),
      new THREE.Vector3(fx * .4, .11, s * fz * .5), new THREE.Vector3(fx, -.13, s * fz)]), 10, .02, 5, false));
  }
  const geoAnt = [1, -1].map(s => new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0),
    new THREE.Vector3(.25, .09, s * .1), new THREE.Vector3(.55, .08, s * .28), new THREE.Vector3(.82, -.02, s * .44)]), 16, .01, 4, false));
  const matC = new THREE.MeshStandardMaterial({ map: tex, roughness: .3, metalness: .15 });
  const matO = new THREE.MeshStandardMaterial({ color: tono(.5), roughness: .28, metalness: .15 });
  const matP = new THREE.MeshStandardMaterial({ color: tono(.75), roughness: .55, side: THREE.DoubleSide });
  const mats = [matC, matO, matP];
  const bichos = [];
  const nuevo = () => {
    const raiz = new THREE.Group(), piv = new THREE.Group(); raiz.add(piv);
    const cuerpo = new THREE.Mesh(geoC, matC), escudo = new THREE.Mesh(geoE, matO), cabeza = new THREE.Mesh(geoH, matO);
    cuerpo.castShadow = escudo.castShadow = true;
    piv.add(cuerpo, escudo, cabeza);
    const patas = [], antenas = [];
    for (let k = 0; k < 6; k++) {
      const q = new THREE.Group(); q.position.set(CAD[k % 3][0], .13, (k < 3 ? 1 : -1) * .075);
      q.add(new THREE.Mesh(geoP[k], matP)); piv.add(q); patas.push(q);
    }
    for (let k = 0; k < 2; k++) {
      const q = new THREE.Group(); q.position.set(.6, .16, (k ? -1 : 1) * .03);
      q.add(new THREE.Mesh(geoAnt[k], matP)); piv.add(q); antenas.push(q);
    }
    raiz.visible = false; scene.add(raiz);
    return { raiz, piv, patas, antenas };
  };
  // pose: x, z del mundo, rumbo (rad), altura extra, escala 0-1, fase de la marcha, patas arriba 0-1, pataleo 0-1
  const pon = (b, x, z, rumbo, extra, esc, fase, vuelco, patalea, t) => {
    b.raiz.visible = esc > .01;
    if (!b.raiz.visible) return;
    b.raiz.position.set(x, sueloTerreno(x / MAPA + .5, z / D + .5) + extra, z);
    b.raiz.rotation.set(0, rumbo, 0);
    b.raiz.scale.setScalar(tam * esc);
    b.piv.rotation.set(Math.PI * vuelco, 0, Math.sin(fase * 2) * .035 * (1 - patalea));
    b.piv.position.y = .3 * vuelco;                                       // boca arriba: el lomo queda sobre el suelo
    b.patas.forEach((q, k) => {
      const lado = k < 3 ? 1 : -1, tri = ((k % 3) + (k < 3 ? 0 : 1)) % 2 ? Math.PI : 0;   // trípode: 0-4-2 contra 3-1-5
      const sw = Math.sin(fase + tri), lev = Math.max(0, Math.cos(fase + tri));
      const fl = Math.sin(t * 27 + k * 1.9), fl2 = Math.sin(t * 19 + k * 2.7);
      q.rotation.set(-lado * (lev * .28 * (1 - patalea) + fl2 * .45 * patalea), sw * .38 * (1 - patalea) + fl * .6 * patalea, 0);
    });
    b.antenas.forEach((q, k) => q.rotation.set(0, (k ? -1 : 1) * .12 * Math.sin(t * 5.3 + k + b.fase0),
                                                .1 * Math.sin(t * 3.7 + k * 2 + b.fase0)));
  };
  const opacidad = op => { for (const m of mats) { m.transparent = op < .999; m.opacity = op; } };
  if (Array.isArray(c.ruta)) {
    // ------------------------------------------------ PLAGA: brotan en ola a lo largo de la ruta
    const R = c.ruta.map(([u, v]) => [(u - .5) * MAPA, (v - .5) * D]), acum = [0];
    for (let i = 1; i < R.length; i++) acum.push(acum[i - 1] + Math.hypot(R[i][0] - R[i - 1][0], R[i][1] - R[i - 1][1]));
    const total = acum[acum.length - 1];
    const en = s => {                       // [x, z, tx, tz] a `s` unidades del inicio (más allá del final sigue recto)
      let i = 0; while (i < R.length - 2 && acum[i + 1] < s) i++;
      const L = Math.max(acum[i + 1] - acum[i], 1e-6), tx = (R[i + 1][0] - R[i][0]) / L, tz = (R[i + 1][1] - R[i][1]) / L;
      const k = Math.max(s, 0) - acum[i];
      return [R[i][0] + tx * k, R[i][1] + tz * k, tx, tz];
    };
    const paso = c.paso || 2.2, lado = c.lado ?? 1.2, dur = c.dur || 2, vida = c.vida || 1.5, quedan = c.quedan || 0;
    for (let s0 = paso * .3; s0 < total; s0 += paso) {
      const s = Math.min(s0 + (r() - .5) * paso * .6, total), queda = s > total - quedan;
      bichos.push(Object.assign(nuevo(), { s0: s, l: (r() * 2 - 1) * lado * (queda ? 2.2 : 1), te: t0 + dur * s / total, queda,
        fase0: r() * 6.28, vel: (c.vel || 3) * (.8 + r() * .4), vida: vida * (.8 + r() * .4) }));
    }
    const donde = (b, T) => {               // [x, z, tx, tz] del bicho T s después de brotar
      let s, l = b.l;
      if (b.queda) {                        // frena y deambula
        const kq = clamp(T / 1.2);
        s = b.s0 + b.vel * .6 * (1 - Math.exp(-T / .6)) + .5 * tam * Math.sin(T * 1.1 + b.fase0) * kq;
        l += .45 * tam * Math.sin(T * 1.4 + b.fase0 * 1.7) * kq;
      } else {
        s = b.s0 + b.vel * (T + .08 * (Math.sin(T * 8 + b.fase0) - Math.sin(b.fase0)));
        l += .15 * Math.sin(T * 6 + b.fase0);
      }
      const [x, z, tx, tz] = en(s);
      return [x - tz * l, z + tx * l, tx, tz];
    };
    if (c.ancla) anclasDef[c.ancla] = () => bichos[0].raiz.position.clone().add(new THREE.Vector3(0, tam * .8, 0));
    actualizables.push(t => {
      const op = claves(c.op, t, 1);
      opacidad(op);
      for (const b of bichos) {
        const T = t - b.te;
        if (T < 0 || op < .01 || (!b.queda && T > b.vida + .4)) { b.raiz.visible = false; continue; }
        const ke = suave5(T / .3), kb = b.queda ? 0 : suave((T - b.vida) / .4);      // brota · se entierra
        const [x, z, tx, tz] = donde(b, T), [x2, z2] = donde(b, T + .05);
        const dx = x2 - x, dz = z2 - z, rumbo = Math.hypot(dx, dz) > 1e-4 ? Math.atan2(-dz, dx) : Math.atan2(-tz, tx);
        pon(b, x, z, rumbo, -(1 - ke) * .35 * tam - kb * .45 * tam, (.35 + .65 * ke) * (1 - .5 * kb), T * (b.queda ? 13 : 17), 0, 0, t);
      }
    });
    return;
  }
  // ------------------------------------------------ NIDO: salen de debajo de la losa, el golpe las tumba, huyen
  const pol = c.poligono, cen = c.centro || (pol ? centroide(pol) : [.5, .5]);
  const [da, db] = c.vuelca || [1e9, 1e9];
  const ru = c.rumbo || [-1, 0], rl = Math.hypot(ru[0] * MAPA, ru[1] * D) || 1, hx = ru[0] * MAPA / rl, hz = ru[1] * D / rl;
  const caja = pol ? pol.reduce((b, [u, v]) => [Math.min(b[0], u), Math.min(b[1], v), Math.max(b[2], u), Math.max(b[3], v)], [1e9, 1e9, -1e9, -1e9]) : null;
  const ax = caja ? Math.min(1, (caja[3] - caja[1]) * D / ((caja[2] - caja[0]) * MAPA)) : 1;   // escapan por el lado corto
  const az = caja ? Math.min(1, (caja[2] - caja[0]) * MAPA / ((caja[3] - caja[1]) * D)) : 1;
  for (let i = 0; i < (c.n || 12); i++) {
    let u, v, k = 0;
    if (pol) do { u = caja[0] + r() * (caja[2] - caja[0]); v = caja[1] + r() * (caja[3] - caja[1]); k++; } while (!dentro(pol, u, v) && k < 200);
    else { const a = r() * 6.283, rr = (c.radio || .02) * Math.sqrt(r()); u = cen[0] + Math.cos(a) * rr; v = cen[1] + Math.sin(a) * rr * MAPA / D; }
    const x0 = (u - .5) * MAPA, z0 = (v - .5) * D;
    let dx = (x0 - (cen[0] - .5) * MAPA) * ax, dz = (z0 - (cen[1] - .5) * D) * az;
    if (Math.hypot(dx, dz) < .05) { dx = r() - .5; dz = (r() - .5) * az; }
    const a = Math.atan2(dz, dx) + (r() - .5) * .7;
    bichos.push(Object.assign(nuevo(), { x0, z0, dx: Math.cos(a), dz: Math.sin(a), te: t0 + r() * .6, fase0: r() * 6.28,
      vel: (c.vel || 2) * (.75 + r() * .5), velH: (c.velHuye || 3.2) * (.8 + r() * .4), tv: t0 + da + r() * .05, tb: t0 + db + r() * .12 }));
  }
  if (c.ancla) anclasDef[c.ancla] = () => bichos[0].raiz.position.clone().add(new THREE.Vector3(0, tam * .8, 0));
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    opacidad(op);
    for (const b of bichos) {
      if (t < b.te || op < .01) { b.raiz.visible = false; continue; }
      const ke = suave5((t - b.te) / .3);                                  // asoman del papel
      const T1 = Math.min(t, b.tv) - b.te;                                 // carrera hasta el golpe
      const s1 = b.vel * (T1 + .1 * (Math.sin(T1 * 7 + b.fase0) - Math.sin(b.fase0)));
      const zz = .22 * tam * Math.sin(T1 * 5 + b.fase0) * Math.min(T1, 1);  // zigzag
      let x = b.x0 + b.dx * s1 - b.dz * zz, z = b.z0 + b.dz * s1 + b.dx * zz;
      let rumbo = Math.atan2(-b.dz, b.dx), extra = 0, vuelco = 0, patalea = 0, fase = T1 * 17;
      if (t > b.tv) {                                                      // el golpe: empujón, saltito, media vuelta, pataleo
        const kv = clamp((t - b.tv) / .32);
        extra = Math.sin(Math.PI * kv) * .55 * tam;
        vuelco = suave5(kv) * (1 - suave5((t - b.tb) / .3));
        patalea = Math.min(clamp((t - b.tv) / .2), 1 - clamp((t - b.tb) / .25));
        x += b.dx * .5 * tam * suave(kv); z += b.dz * .5 * tam * suave(kv);
        if (t > b.tb) {                                                    // se endereza y huye hacia `rumbo`
          const kb = clamp((t - b.tb) / .3), T2 = Math.max(0, t - b.tb - .3), s2 = b.velH * (T2 - .3 * (1 - Math.exp(-T2 / .3)));
          extra += Math.sin(Math.PI * kb) * .25 * tam;
          x += hx * s2; z += hz * s2;
          const ah = Math.atan2(-hz, hx);
          rumbo += Math.atan2(Math.sin(ah - rumbo), Math.cos(ah - rumbo)) * suave(kb);
          fase = T2 * 19;
        }
      }
      pon(b, x, z, rumbo, extra - (1 - ke) * .35 * tam, .35 + .65 * ke, fase, vuelco, patalea, t);
    }
  });
}

// ====== fo_mojave_despues T6_mensajero (diseñado el 3-dic-2026): capa nueva del kit
// LATIDO (T6_mensajero, fo_mojave_despues: «despiertas en la casa del doctor Mitchell el diecinueve… Ocho días en coma»):
// trazo de ELECTROCARDIOGRAMA de fósforo que se levanta sobre el mapa y corre de un punto a otro (de la tumba a la cama) a
// velocidad CONSTANTE, como la línea de un monitor: `latidos` picos P-QRS-T (uno por día) y el último más alto (el
// despertar, con destello). El plano del trazo gira sobre su eje para encarar la cámara (`encara`: 0 = vertical, 1 = de
// frente) y su sombra cae al suelo según el sol de la escena (vuela a `dy`). Lo dibujado se apaga hasta `resto`
// (persistencia del fósforo); al acabar, un pulso lo recorre cada `cada` s hasta `t`; desde `t`, los latidos se encienden
// uno por uno cada `paso` s con un destello en su pico (la cuenta) y se quedan encendidos.
// c: de [u, v], a [u, v], t0, dur (2.5), t (inicio de la cuenta; sin él no cuenta), paso (.15), cada (1.2), latidos (8),
// alto (1.1), altoFin (2 × alto), dy (.45: la línea base), ancho (.05), color ('#7dff8a'), encara (.5), resto (.45),
// sombra (.45: opacidad de la sombra), op (claves), t1 (se apaga desde ahí en .4 s)
function capaLatidoT6(c) {
  const n = Math.max(1, c.latidos || 8), alto = c.alto || 1.1, altoFin = c.altoFin || alto * 2, ancho = c.ancho || .05;
  const t0 = c.t0 || 0, dur = c.dur || 2.5, paso = c.paso || .15, cada = c.cada || 1.2, resto = c.resto ?? .45;
  const dy = c.dy ?? .45, encara = c.encara ?? .5, tFin = t0 + dur, tCuenta = (typeof c.t === 'number') ? c.t : null;
  const col = new THREE.Color(c.color || '#7dff8a');
  // perfil del monitor: s ∈ [0, 1] a lo largo; latido k en sk (de .08 a .92), forma P-QRS-T en unidades del espaciado
  const esp = .84 / Math.max(n - 1, 1), sk = [], amp = [];
  for (let k = 0; k < n; k++) { sk.push(n > 1 ? .08 + esp * k : .5); amp.push(k === n - 1 ? altoFin : alto * (.85 + .3 * ((k * 37) % 7) / 6)); }
  const gs = (x, m, s) => Math.exp(-((x - m) * (x - m)) / (2 * s * s));
  const forma = x => .12 * gs(x, -.28, .06) - .16 * gs(x, -.055, .02) + gs(x, 0, .028) - .3 * gs(x, .06, .024) + .24 * gs(x, .27, .07);
  const N = 1400, S = new Float32Array(N + 1), Hh = new Float32Array(N + 1), Kb = new Int8Array(N + 1);
  for (let i = 0; i <= N; i++) {
    const s = i / N; let h = 0, kk = -1;
    for (let k = 0; k < n; k++) { const x = (s - sk[k]) / esp; if (Math.abs(x) < .5) { h += amp[k] * forma(x); kk = k; } }
    S[i] = s; Hh[i] = h; Kb[i] = kk;
  }
  // degradado transversal (borde → centro → borde) para el halo y la sombra
  const cv = document.createElement('canvas'); cv.width = 4; cv.height = 64;
  const gg = cv.getContext('2d'), gr = gg.createLinearGradient(0, 0, 0, 64);
  gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(.5, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(0,0,0,1)');
  gg.fillStyle = gr; gg.fillRect(0, 0, 4, 64);
  const grad = new THREE.CanvasTexture(cv);
  const idx = [];
  for (let i = 0; i < N; i++) { const a = 2 * i; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  const cinta = (mat, orden) => {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array((N + 1) * 6), 3));
    geo.setAttribute('color', new THREE.BufferAttribute(new Float32Array((N + 1) * 6), 3));
    const uv = new Float32Array((N + 1) * 4);
    for (let i = 0; i <= N; i++) { uv[4 * i] = S[i]; uv[4 * i + 1] = 0; uv[4 * i + 2] = S[i]; uv[4 * i + 3] = 1; }
    geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setIndex(idx);
    const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.renderOrder = orden; m.visible = false; scene.add(m);
    return m;
  };
  const nucleo = cinta(new THREE.MeshBasicMaterial({ color: col.clone().lerp(new THREE.Color('#ffffff'), .4), vertexColors: true,
    transparent: true, depthWrite: false, side: THREE.DoubleSide }), 9);
  const halo = cinta(new THREE.MeshBasicMaterial({ color: col, map: grad, vertexColors: true, transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending, side: THREE.DoubleSide }), 8);
  const sombra = cinta(new THREE.MeshBasicMaterial({ color: '#000000', alphaMap: grad, transparent: true, depthWrite: false,
    side: THREE.DoubleSide }), 5);
  const cabeza = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(225,255,230,1)', 'rgba(60,255,110,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  cabeza.renderOrder = 10; scene.add(cabeza);
  const picos = sk.map(() => { const p = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(235,255,238,1)',
    'rgba(80,255,120,0)'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    p.renderOrder = 10; p.visible = false; scene.add(p); return p; });
  const sn = new THREE.Vector3(...(E.sol || [-40, 70, -30])).normalize();
  const A = new THREE.Vector3(), B = new THREE.Vector3(), ax = new THREE.Vector3(), up = new THREE.Vector3();
  const vc = new THREE.Vector3(), wc = new THREE.Vector3(), q = new THREE.Vector3(), pt = new THREE.Vector3();
  const llena = (m, w, sombraDe, brillo) => {          // posiciones (y colores) de una cinta de ancho w
    const pos = m.geometry.attributes.position.array, colr = m.geometry.attributes.color.array, Lx = A.distanceTo(B);
    for (let i = 0; i <= N; i++) {
      const i0 = Math.max(i - 1, 0), i1 = Math.min(i + 1, N);
      let tx = (S[i1] - S[i0]) * Lx, th = Hh[i1] - Hh[i0]; const l = Math.hypot(tx, th) || 1; tx /= l; th /= l;
      for (const lado of [-1, 1]) {
        const x = S[i] * Lx - th * w * .5 * lado, h = Hh[i] + tx * w * .5 * lado;
        pt.copy(A).addScaledVector(ax, x).addScaledVector(up, h);
        if (sombraDe !== null) { const alt = pt.y - sombraDe; pt.addScaledVector(sn, -alt / Math.max(sn.y, .2)); pt.y = sombraDe + .03; }
        const j = 3 * (2 * i + (lado > 0 ? 1 : 0));
        pos[j] = pt.x; pos[j + 1] = pt.y; pos[j + 2] = pt.z;
        if (brillo) { const b = brillo[i]; colr[j] = colr[j + 1] = colr[j + 2] = b; }
      }
    }
    m.geometry.attributes.position.needsUpdate = true;
    if (brillo) m.geometry.attributes.color.needsUpdate = true;
  };
  const brillo = new Float32Array(N + 1);
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (typeof c.t1 === 'number' ? 1 - suave((t - c.t1) / .4) : 1);
    const sH = clamp((t - t0) / dur), vivo = t >= t0 && op > .01;
    for (const m of [nucleo, halo, sombra]) m.visible = vivo;
    cabeza.visible = vivo;
    if (!vivo) { for (const p of picos) p.visible = false; return; }
    camaraAhora(t);
    A.copy(P(c.de[0], c.de[1], dy)); B.copy(P(c.a[0], c.a[1], dy));
    const suelo0 = A.y - dy, Lx = A.distanceTo(B);
    ax.copy(B).sub(A).normalize();
    vc.copy(camera.position).sub(q.copy(A).add(B).multiplyScalar(.5)); vc.addScaledVector(ax, -vc.dot(ax)).normalize();
    wc.crossVectors(vc, ax); if (wc.y < 0) wc.negate();
    up.set(0, 1, 0).lerp(wc, encara).normalize();
    // brillo de cada muestra: fósforo que se apaga tras la cabeza, pulso tras acabar y la cuenta
    const pulso = t > tFin && (tCuenta === null || t < tCuenta) ? ((t - tFin) % cada) / (cada * .75) : -1;
    for (let i = 0; i <= N; i++) {
      const td = t0 + S[i] * dur;
      let b = resto + (1 - resto) * Math.exp(-Math.max(t - td, 0) / .8);
      if (pulso >= 0 && pulso <= 1) b += .9 * gs(S[i], pulso, .035);
      if (tCuenta !== null && Kb[i] >= 0) { const tk = tCuenta + Kb[i] * paso; if (t >= tk) b = Math.max(b, 1 + .9 * Math.exp(-(t - tk) / .3)); }
      brillo[i] = b;
    }
    const nDib = Math.min(N, Math.floor(sH * N));
    for (const m of [nucleo, halo, sombra]) m.geometry.setDrawRange(0, 6 * nDib);
    llena(nucleo, ancho, null, brillo); llena(halo, ancho * 7, null, brillo); llena(sombra, ancho * 3, suelo0, null);
    nucleo.material.opacity = op; halo.material.opacity = .55 * op; sombra.material.opacity = (c.sombra ?? .45) * op;
    // la cabeza: corre mientras dibuja; al acabar se queda en el punto final y late con cada pulso
    const iH = Math.min(N, Math.round(sH * N));
    cabeza.position.copy(A).addScaledVector(ax, S[iH] * Lx).addScaledVector(up, Hh[iH] + .05);
    const lat = sH >= 1 ? Math.exp(-(((t - tFin) % cada) / .25)) : 0;
    cabeza.scale.setScalar((sH < 1 ? 1.2 : .8) * (1 + .12 * Math.sin(t * 9)) + .7 * lat);
    cabeza.material.opacity = op * (sH < 1 ? 1 : .55 + .45 * lat);
    // destellos en los picos: el último al dibujarse (despiertas) y cada uno en la cuenta
    for (let k = 0; k < n; k++) {
      let fG = 0, fK = 0, base = 0;
      if (k === n - 1) { const tb = t0 + sk[k] * dur; if (t >= tb) fG = 1.8 * Math.exp(-(t - tb) / .5); }
      if (tCuenta !== null) { const tk = tCuenta + k * paso; if (t >= tk) { fK = .7 * Math.exp(-(t - tk) / .3); base = .4; } }
      const p = picos[k], a = Math.min(1, base + fG + fK) * op;
      p.visible = a > .01; if (!p.visible) continue;
      p.position.copy(A).addScaledVector(ax, sk[k] * Lx).addScaledVector(up, amp[k] * .98 + .05);
      p.scale.setScalar(.7 + 1.2 * fG + 1.0 * fK); p.material.opacity = a;
    }
  });
}

// ====== fo_mojave_despues T7_presa_bola (lote 2, integrado el 3-dic-2026)
// ====== fo_mojave_despues T7_presa_bola (diseñado el 3-dic-2026): capas nuevas del kit
// ------------------------------------------------------------------ BOLA DE NIEVE (3-dic-2026, T7_presa_bola de
// fo_mojave_despues: «La presa solo aparece en un cartel borroso y dentro de una bola de nieve»)
// Un lugar del mapa se mete en una BOLA DE NIEVE de recuerdo. Toma el relevo de su losa: `poligono` y `grosor` son los
// MISMOS de la losa (misma extrusión, con la textura del mapa en su sitio), así que en t0, cuando la losa se apaga, no se
// nota la costura. La pieza vuela en arco, gira un poco y se ENCOGE a `escala` encima de una peana que brota del papel; a
// su alrededor crece una esfera de cristal (fresnel aditivo, brillo del sol y reflejo de ventana) sobre un suelo de nieve.
// En `sacude` la bola se sacude (vaivén sobre la peana que se amortigua, con saltito) y la nieve posada en el fondo sube en
// remolino y cae despacio. `banderas`: un banderín clavado en la pieza (`banderaEn` = [dx, dz] en unidades del mundo desde
// el centro, ANTES de encoger) cuyo paño cambia en cada `t` (color de fondo + imagen opcional a sangre + orla opcional,
// con un volteo) y en `arria` baja por el asta y desaparece: queda el asta vacía. Todos los tiempos de dentro (dur,
// sacude, banderas[].t, arria) son DESFASES desde t0 (toma() solo pasa a local t0/t1/op). Peana, pieza, asta y paño echan
// sombra real con el sol de la escena; todo depende solo de t (determinista con `semilla`).
// c: poligono, grosor (.45), elev (cara de la losa en t0, .8), canto ('#04200c'), tinte, tinteK (.03), gris (claves),
// centro ([u, v]; centroide), textura (la del mapa), t0, dur (1.0), escala (.42), radio (2.3), peana (.8: alto), color
// (cristal, '#9dffb8'), filo ('#7dff8a': filete de la peana y brillo del canto), nieve (260 copos), sacude, banderas
// [{t, color, textura?, orla?}], arria, banderaEn ([.5, -2.4]), giroBandera (grados: el paño mira a la cámara con el giro
// de la cámara), op (claves: todo), ancla (encima de la esfera), semilla, estrella
// Integración (3-dic, nota de la crítica del lote 2: «el asta queda VACÍA desde el principio; los emblemas giran alrededor
// de la bola sin posarse»): `orbitan` [{t, color, textura?, orla?}] = medallones (sprites) que nacen en su `t` alrededor de
// la esfera, giran sin posarse nunca en el asta y en `vanse` se alejan subiendo y se apagan; radioOrbita (1.3 × radio),
// tamOrbita (.44 × radio), velOrbita (1.5 rad/s), anguloOrbita (rad). Con `banderas` vacío el asta brota sin paño.
async function capaBolaNieveT7(c) {
  const ld = new THREE.TextureLoader();
  const tex = await ld.loadAsync(c.textura || E._texturaMapa); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const pol = c.poligono, grosor = c.grosor || .45, e0 = c.elev ?? .8, [cu, cv] = c.centro || centroide(pol);
  const cx = (cu - .5) * MAPA, cz = (cv - .5) * D, t0 = c.t0 ?? 0, dur = c.dur || 1.0, esc = c.escala || .42;
  const R = c.radio || 2.3, hP = c.peana ?? .8, yC = hP + R * .62, filo = new THREE.Color(c.filo || '#7dff8a');
  const r = rnd(c.semilla || 77), GIRO = .42;                 // GIRO: lo que gira la pieza al meterse en la bola (rad)
  // --- la BOLA: grupo con el origen en la base de la peana (sobre el papel, en el centro de la pieza); todo va dentro,
  //     así la sacudida (vaivén alrededor de esa base) mueve peana, cristal, nieve, pieza y banderín a la vez
  const gB = new THREE.Group(); scene.add(gB);
  // --- 1) la PIEZA: la misma extrusión que capaLosa (UV del mapa en su sitio), centrada en su centro para encogerla ahí
  const sh = new THREE.Shape(pol.map(([u, v]) => new THREE.Vector2((u - .5) * MAPA, -(v - .5) * D)));
  const geo = new THREE.ExtrudeGeometry(sh, { depth: grosor, bevelEnabled: true, bevelThickness: grosor * .12,
                                             bevelSize: grosor * .12, bevelSegments: 2, curveSegments: 4 });
  geo.rotateX(-Math.PI / 2);
  const pp = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < pp.count; i++) uv.setXY(i, pp.getX(i) / MAPA + .5, 1 - (pp.getZ(i) / D + .5));
  uv.needsUpdate = true; geo.translate(-cx, 0, -cz); geo.computeVertexNormals();
  const top = materialMapa(tex, { tinte: c.tinte || '#ffffff' });
  const lado = new THREE.MeshLambertMaterial({ color: c.canto || '#04200c' });
  const pieza = new THREE.Mesh(geo, [top, lado]); pieza.castShadow = true; pieza.receiveShadow = true;
  const gP = new THREE.Group(); gP.add(pieza); gB.add(gP);
  // --- 2) peana (torneada, oscura, con dos filetes de fósforo) y suelo de nieve
  const perfil = [[0, 0], [1.08, 0], [1.08, .1], [1.0, .2], [.9, .62], [.94, .8], [.9, .94], [.83, 1], [0, 1]]   // cerrada arriba
    .map(([x, y]) => new THREE.Vector2(Math.max(x * R, .001), y * hP));
  const matP = new THREE.MeshStandardMaterial({ color: '#0c1f12', roughness: .42, metalness: .35, side: THREE.DoubleSide });
  const peana = new THREE.Mesh(new THREE.LatheGeometry(perfil, 64), matP); peana.castShadow = true; peana.receiveShadow = true;
  const matF = new THREE.MeshBasicMaterial({ color: filo });
  const filete = new THREE.Mesh(new THREE.TorusGeometry(R * .94 + .02, .035, 8, 96), matF);
  filete.rotation.x = Math.PI / 2; filete.position.y = hP * .8;
  const filete2 = new THREE.Mesh(new THREE.TorusGeometry(R * 1.064 + .02, .025, 8, 96), matF);
  filete2.rotation.x = Math.PI / 2; filete2.position.y = hP * .12;
  const gPe = new THREE.Group(); gPe.add(peana, filete, filete2); gB.add(gPe);
  const matS = new THREE.MeshLambertMaterial({ color: '#d4f2dc', emissive: '#1c3a24' });
  const sueloN = new THREE.Mesh(new THREE.CircleGeometry(R * .76, 64).rotateX(-Math.PI / 2), matS);
  sueloN.position.y = hP + .012; sueloN.receiveShadow = true; gB.add(sueloN);
  // --- 3) cristal: fresnel en el borde (más fuerte por fuera que por dentro), brillo del sol y un reflejo de ventana
  const sn = new THREE.Vector3(...(E.sol || [-40, 70, -30])).normalize();
  const uC = { uK: { value: 0 }, uCol: { value: new THREE.Color(c.color || '#9dffb8') }, uLuz: { value: sn } };
  const matC = new THREE.ShaderMaterial({
    uniforms: uC, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    vertexShader: `varying vec3 vN; varying vec3 vV;
      void main() { vec4 w = modelMatrix * vec4(position, 1.); vN = normalize(mat3(modelMatrix) * normal);
        vV = normalize(cameraPosition - w.xyz); gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `varying vec3 vN; varying vec3 vV; uniform float uK; uniform vec3 uCol, uLuz;
      void main() { vec3 n = normalize(vN); float cara = gl_FrontFacing ? 1. : .4; if (!gl_FrontFacing) n = -n;
        float f = pow(clamp(1. - abs(dot(n, vV)), 0., 1.), 2.6);
        float s = pow(clamp(dot(n, normalize(uLuz + vV)), 0., 1.), 80.);
        float vent = smoothstep(.955, .985, clamp(dot(n, normalize(vec3(-.45, .72, .55))), 0., 1.));
        vec3 col = uCol * (.035 + .95 * f) * cara + vec3(1.) * (1.3 * s + .3 * vent) * cara;
        gl_FragColor = vec4(col * uK, 1.); }`,
  });
  const cristal = new THREE.Mesh(new THREE.SphereGeometry(R, 64, 48), matC);
  cristal.position.y = yC; cristal.renderOrder = 9; cristal.frustumCulled = false; gB.add(cristal);
  // --- 4) NIEVE: copos posados en el fondo; con `sacude` suben en remolino y caen despacio (solo depende de t)
  const nN = c.nieve ?? 260, copos = [];
  for (let i = 0; i < nN; i++) {
    copos.push({ a: r() * 6.2832, rr: Math.sqrt(r()) * .9, hm: .25 + r() * .7, vel: .22 + r() * .3,
                 giro: (r() < .5 ? -1 : 1) * (1.4 + r() * 2.2), ret: r() * .12 });
  }
  const posN = new Float32Array(nN * 3), geoN = new THREE.BufferGeometry();
  geoN.setAttribute('position', new THREE.BufferAttribute(posN, 3));
  const matN = new THREE.PointsMaterial({ color: '#f2fff4', size: .11, sizeAttenuation: true, transparent: true, depthWrite: false,
    opacity: 0, map: texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)') });
  const nieve = new THREE.Points(geoN, matN); nieve.frustumCulled = false; nieve.renderOrder = 8; gB.add(nieve);
  const piso = hP + .03, techo = yC + R * .86;
  const radioEn = y => Math.sqrt(Math.max(R * R * .8 - (y - yC) * (y - yC), 0));   // radio útil de la esfera a esa altura
  // --- 5) BANDERÍN: asta clavada en la pieza YA encogida y girada; un paño por bandera (canvas: color + imagen + orla)
  const yPieza = hP + .02, caraP = yPieza + grosor * 1.12 * esc, bEn = c.banderaEn || [.5, -2.4];
  const bx = (bEn[0] * Math.cos(GIRO) + bEn[1] * Math.sin(GIRO)) * esc, bz = (-bEn[0] * Math.sin(GIRO) + bEn[1] * Math.cos(GIRO)) * esc;
  const altoA = R * .62, anchoP = R * .36, largoP = R * .23;
  const gA = new THREE.Group(); gA.position.set(bx, caraP, bz); gB.add(gA);
  const asta = new THREE.Mesh(new THREE.CylinderGeometry(.022, .03, altoA, 8), new THREE.MeshLambertMaterial({ color: '#2a3a2c' }));
  asta.position.y = altoA / 2; asta.castShadow = true;
  const punta = new THREE.Mesh(new THREE.SphereGeometry(.05, 12, 8), matF); punta.position.y = altoA + .03;
  gA.add(asta, punta);
  const geoPa = new THREE.PlaneGeometry(anchoP, largoP, 10, 6), x0P = [];
  for (let i = 0; i < geoPa.attributes.position.count; i++) x0P.push([geoPa.attributes.position.getX(i), geoPa.attributes.position.getY(i)]);
  const banderas = c.banderas || [], texB = [];
  for (const b of banderas) {
    const cvB = document.createElement('canvas'); cvB.width = 320; cvB.height = 204;
    const g = cvB.getContext('2d'); g.fillStyle = b.color || '#7dff8a'; g.fillRect(0, 0, 320, 204);
    if (b.textura) {
      const im = await cargarImg(b.textura).catch(() => null);
      if (im) { const k = Math.max(320 / im.width, 204 / im.height), w = im.width * k, h = im.height * k;
        g.drawImage(im, (320 - w) / 2, (204 - h) / 2, w, h); }
    }
    if (b.orla) { g.strokeStyle = b.orla; g.lineWidth = 16; g.strokeRect(14, 14, 292, 176); }
    g.strokeStyle = 'rgba(0,0,0,.55)'; g.lineWidth = 6; g.strokeRect(3, 3, 314, 198);
    const tB = new THREE.CanvasTexture(cvB); tB.colorSpace = THREE.SRGBColorSpace; texB.push(tB);
  }
  const matPa = new THREE.MeshLambertMaterial({ map: texB[0] || null, side: THREE.DoubleSide });
  const paño = new THREE.Mesh(geoPa, matPa); paño.castShadow = true; paño.visible = false; gA.add(paño);
  // --- 6) EMBLEMAS QUE ORBITAN la bola sin posarse (medallón: disco de color + emblema + orla)
  const orb = c.orbitan || [], Ro = R * (c.radioOrbita || 1.3), tamO = R * (c.tamOrbita || .44), wO = c.velOrbita ?? 1.5;
  const tVan = c.vanse !== undefined ? t0 + c.vanse : 1e9, medallas = [];
  for (const [j, b] of orb.entries()) {
    const cvO = document.createElement('canvas'); cvO.width = cvO.height = 256;
    const g = cvO.getContext('2d');
    g.save(); g.beginPath(); g.arc(128, 128, 118, 0, 6.2832); g.clip();
    g.fillStyle = b.color || '#7dff8a'; g.fillRect(0, 0, 256, 256);
    if (b.textura) {
      const im = await cargarImg(b.textura).catch(() => null);
      if (im) { const k = Math.min(170 / im.width, 170 / im.height), w = im.width * k, h = im.height * k;
        g.drawImage(im, (256 - w) / 2, (256 - h) / 2, w, h); }
    }
    g.restore();
    g.lineWidth = 14; g.strokeStyle = b.orla || '#041a0b'; g.beginPath(); g.arc(128, 128, 111, 0, 6.2832); g.stroke();
    g.lineWidth = 7; g.strokeStyle = 'rgba(0,0,0,.75)'; g.beginPath(); g.arc(128, 128, 122, 0, 6.2832); g.stroke();
    const tO = new THREE.CanvasTexture(cvO); tO.colorSpace = THREE.SRGBColorSpace;
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tO, transparent: true, alphaTest: .3, depthWrite: true, opacity: 0 }));
    sp.visible = false; sp.renderOrder = 10; gB.add(sp);
    medallas.push({ sp, t: t0 + (b.t || 0), a0: (c.anguloOrbita || 0) + j * 6.2832 / Math.max(orb.length, 1), fase: j * 1.7 });
  }
  const tB0 = banderas.length ? t0 + (banderas[0].t || 0) : 1e9, tArria = c.arria !== undefined ? t0 + c.arria : 1e9;
  const giroB = (c.giroBandera || 0) * Math.PI / 180, tS = c.sacude !== undefined ? t0 + c.sacude : 1e9;
  if (c.ancla) anclasDef[c.ancla] = () => gB.position.clone().add(new THREE.Vector3(0, yC + R * 1.05, 0));
  actualizables.push(t => {
    const op = claves(c.op, t, 1), e = t - t0, vis = e >= 0 && op > .01;
    gB.visible = vis; if (!vis) return;
    // sacudida: vaivén que se amortigua alrededor de la base de la peana, con un saltito al empezar
    const es = t - tS, kS = es > 0 ? Math.exp(-es * 2.6) : 0;
    gB.position.set(cx, sueloTerreno(cu, cv) + (es > 0 && es < .5 ? .45 * Math.sin(Math.PI * es / .5) : 0), cz);
    gB.rotation.set(es > 0 ? .1 * Math.sin(es * 17) * kS : 0, 0, es > 0 ? .16 * Math.sin(es * 20 + .6) * kS : 0);
    // la pieza: arco hacia arriba mientras se encoge y gira, y se posa en la nieve de la bola
    const k = suave5(e / dur);
    gP.scale.setScalar(1 + (esc - 1) * k);
    gP.position.set(0, e0 + (yPieza - e0) * k + 1.7 * Math.sin(Math.PI * k), 0);
    gP.rotation.y = GIRO * k;
    lado.emissive.copy(filo); lado.emissiveIntensity = .22 * (1 - k);
    top.userData.u.uTinteK.value = claves(c.tinteK, t, .03); top.userData.u.uGris.value = claves(c.gris, t, 0);
    // peana que brota del papel; cristal y suelo de nieve que crecen con rebote
    const kP = suave(clamp((e - .1) / .6)), kC = rebote(clamp((e - .5) / .55));
    gPe.scale.set(1, Math.max(kP, .001), 1); gPe.visible = kP > .002;
    sueloN.visible = kC > .02; sueloN.scale.setScalar(Math.max(kC, .001));
    cristal.scale.setScalar(Math.max(kC, .001)); uC.uK.value = clamp((e - .45) / .35) * op;
    // nieve
    nieve.visible = kC > .3; matN.opacity = .95 * op * clamp((e - .75) / .3);
    copos.forEach((q, i) => {
      let y = piso, a = q.a, ra = q.rr;
      const ee = es - q.ret;
      if (ee > 0) {
        const hTop = piso + (techo - piso) * q.hm, sube = .42;
        y = ee < sube ? piso + (hTop - piso) * suave(ee / sube) : Math.max(piso, hTop - q.vel * (ee - sube));
        a = q.a + q.giro * (1 - Math.exp(-ee * 1.1));
        ra = q.rr * (1 - .35 * Math.sin(Math.min(ee, 2.4) * 1.3));
      }
      const rm = radioEn(y) * ra;
      posN[i * 3] = Math.cos(a) * rm; posN[i * 3 + 1] = y; posN[i * 3 + 2] = Math.sin(a) * rm;
    });
    geoN.attributes.position.needsUpdate = true;
    // banderín: el asta brota con la pieza ya encogida; el paño sube, cambia de bando con un volteo y en `arria` baja
    const kA = suave((e - dur * .9) / .25);
    gA.visible = kA > .002; gA.scale.setScalar(Math.max(kA, .001));
    let iB = -1; banderas.forEach((b, j) => { if (t >= t0 + (b.t || 0)) iB = j; });
    paño.visible = gA.visible && iB >= 0 && t < tArria + .55;
    if (paño.visible) {
      if (matPa.map !== texB[iB]) { matPa.map = texB[iB]; matPa.needsUpdate = true; }
      const tj = t0 + (banderas[iB].t || 0), fl = iB > 0 ? Math.abs(Math.cos(Math.PI * clamp((t - tj) / .14))) : 1;
      const sube = suave((t - tB0) / .25), baja = suave((t - tArria) / .5);
      const yTop = altoA - largoP / 2 - .02, yBase = largoP / 2 + .04;
      const pa = geoPa.attributes.position;
      for (let i = 0; i < pa.count; i++) {
        const [x, y] = x0P[i], f = (x + anchoP / 2) / anchoP;
        pa.setXYZ(i, (x + anchoP / 2 + .02) * Math.max(fl, .05), y, Math.sin(f * 5 - t * 7) * .05 * f + Math.sin(y * 9 - t * 5) * .015 * f);
      }
      pa.needsUpdate = true; geoPa.computeVertexNormals();
      paño.position.set(0, yBase + (yTop - yBase) * sube * (1 - baja), 0); paño.rotation.y = giroB;
      paño.scale.set(1, Math.max(1 - baja * .85, .05), 1);
    }
    // emblemas que orbitan sin posarse; en `vanse` se alejan hacia fuera subiendo y se apagan
    for (const m of medallas) {
      const ee = t - m.t; m.sp.visible = ee >= 0 && op > .01 && kC > .3; if (!m.sp.visible) continue;
      const kv = suave(clamp((t - tVan) / .7)), a = m.a0 + wO * (t - t0), rr = Ro * (1 + 1.6 * kv);
      m.sp.position.set(Math.cos(a) * rr, yC + .3 * Math.sin(1.9 * (t - t0) + m.fase) + 2.2 * kv, Math.sin(a) * rr);
      m.sp.scale.setScalar(tamO * Math.max(rebote(clamp(ee / .3)), .001));
      m.sp.material.opacity = op * clamp(ee / .12) * (1 - kv);
    }
    // fundido de salida (`op`): el cristal ya lo lleva en uK; lo demás, opacidad
    for (const m of [top, lado, matP, matS, matF, matPa, asta.material]) { m.transparent = op < .999; m.opacity = op; }
  });
}

// ------------------------------------------------------------------ ESQUELETOS (3-dic-2026, T7_presa_bola de
// fo_mojave_despues: «la RNC contra la Legión, con esqueletos en el suelo»)
// Esqueletos TUMBADOS sobre el mapa, dibujados con código como un ícono del Pip-Boy (calavera con cuencas, columna con
// vértebras, costillas, pelvis, brazos y piernas en hueso de fósforo con contorno oscuro) y PEGADOS al suelo (siguen
// losas y relieve, con polygonOffset). Cada uno cae en su sitio entre t0 y t0 + dur con un golpe (escala 1,3 → 1) y una
// sombra de contacto; se quedan. Cuatro posturas (brazos abiertos o recogidos, piernas flexionadas, alguno sin un brazo).
// Posiciones: `puntos` [[u, v, giro°], …] (en ese orden) o `n` al azar alrededor de `centro` [u, v] dentro de `radio`
// (unidades del mundo). c: puntos | (n, centro, radio), t0, dur (.9), tam (1.1: de la calavera a los pies), color
// ('#d9ffd8'), contorno ('#031408'), op (claves), opMax (.95), dy (.05), semilla
// Integración (3-dic, crítica del lote 2: que no entren como los huesos de sallow_t10): `golpe` (.3 = el bote al caer; 0 =
// ya estaban en el suelo) y `fundido` (.12 s; largo = se REVELAN cuando se asienta el polvo de la batalla)
function texturaEsqueletoT7(pose, col, borde) {
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 256;
  const g = cv.getContext('2d'); g.lineCap = 'round'; g.lineJoin = 'round';
  const brazo = [[[40, 66], [22, 108], [18, 146]], [[40, 66], [34, 112], [48, 140]], [[40, 66], [16, 92], [8, 60]], null][pose];
  const brazo2 = [[[88, 66], [106, 108], [110, 146]], [[88, 66], [100, 110], [118, 128]], [[88, 66], [96, 114], [82, 142]],
                  [[88, 66], [112, 96], [120, 70]]][pose];
  const pierna = [[[54, 160], [48, 204], [46, 246]], [[54, 160], [36, 196], [48, 236]], [[54, 160], [50, 206], [40, 244]],
                  [[54, 160], [40, 200], [30, 240]]][pose];
  const pierna2 = [[[74, 160], [80, 204], [82, 246]], [[74, 160], [84, 204], [80, 246]], [[74, 160], [94, 196], [86, 238]],
                   [[74, 160], [86, 204], [100, 238]]][pose];
  const trazos = (w, c) => {
    g.strokeStyle = c; g.fillStyle = c; g.lineWidth = w;
    g.beginPath(); g.moveTo(64, 46); g.lineTo(64, 150); g.stroke();                                   // columna
    for (let k = 0; k < 4; k++) {                                                                       // costillas
      const y = 66 + k * 14, ab = 30 - k * 3;
      g.beginPath(); g.moveTo(64, y); g.quadraticCurveTo(64 - ab, y - 4, 64 - ab + 4, y + 12); g.stroke();
      g.beginPath(); g.moveTo(64, y); g.quadraticCurveTo(64 + ab, y - 4, 64 + ab - 4, y + 12); g.stroke();
    }
    g.beginPath(); g.moveTo(40, 66); g.lineTo(88, 66); g.stroke();                                    // clavículas
    g.beginPath(); g.ellipse(64, 154, 16, 10, 0, 0, 6.2832); g.stroke();                              // pelvis
    for (const L of [brazo, brazo2, pierna, pierna2]) {
      if (!L) continue;
      g.beginPath(); g.moveTo(...L[0]); g.lineTo(...L[1]); g.lineTo(...L[2]); g.stroke();
      for (const p of L.slice(1)) { g.beginPath(); g.arc(p[0], p[1], w * .55, 0, 6.2832); g.fill(); }   // rótulas y manos
    }
    g.beginPath(); g.ellipse(64, 26, 17, 19, 0, 0, 6.2832); g.fill();                                 // calavera
    g.fillRect(55, 36, 18, 14);                                                                         // mandíbula
  };
  trazos(13, borde); trazos(6, col);
  g.fillStyle = borde;                                                                                  // cuencas y nariz
  g.beginPath(); g.ellipse(57, 25, 5, 6, 0, 0, 6.2832); g.fill();
  g.beginPath(); g.ellipse(71, 25, 5, 6, 0, 0, 6.2832); g.fill();
  g.beginPath(); g.moveTo(64, 32); g.lineTo(61, 38); g.lineTo(67, 38); g.closePath(); g.fill();
  for (let x = 57; x <= 71; x += 4.6) g.fillRect(x, 41, 1.6, 8);                                     // dientes
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function capaEsqueletosT7(c) {
  const r = rnd(c.semilla || 17), tam = c.tam || 1.1, t0 = c.t0 ?? 0, dur = c.dur ?? .9, golpe = c.golpe ?? .3, fun = c.fundido || .12;
  const texs = [0, 1, 2, 3].map(k => texturaEsqueletoT7(k, c.color || '#d9ffd8', c.contorno || '#031408'));
  const sombraT = texturaRadial('rgba(0,0,0,1)', 'rgba(0,0,0,0)');
  let pts = c.puntos;
  if (!pts) {
    const [u0, v0] = c.centro, rad = c.radio || 2;
    pts = []; for (let i = 0; i < (c.n || 8); i++) { const a = r() * 6.2832, d = Math.sqrt(r()) * rad;
      pts.push([u0 + Math.cos(a) * d / MAPA, v0 + Math.sin(a) * d / D, r() * 360]); }
  }
  const geo = new THREE.PlaneGeometry(tam * .5, tam).rotateX(-Math.PI / 2);          // la calavera hacia -Z (norte)
  const geoS = new THREE.PlaneGeometry(tam * .95, tam * 1.35).rotateX(-Math.PI / 2);
  const hs = pts.map(([u, v, giro], i) => {
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: texs[Math.floor(r() * 4) % 4], transparent: true, depthWrite: false,
      polygonOffset: true, polygonOffsetFactor: -3, opacity: 0, side: THREE.DoubleSide }));
    const sb = new THREE.Mesh(geoS, new THREE.MeshBasicMaterial({ map: sombraT, color: '#000000', transparent: true, depthWrite: false,
      polygonOffset: true, polygonOffsetFactor: -2, opacity: 0 }));
    m.renderOrder = 7; sb.renderOrder = 6; m.visible = sb.visible = false; scene.add(sb, m);
    const esc = .85 + r() * .3;
    return { m, sb, u, v, giro: (giro ?? r() * 360) * Math.PI / 180, esc,
             td: t0 + (pts.length > 1 ? dur * i / (pts.length - 1) : 0) };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (c.opMax || .95);
    for (const h of hs) {
      const e = t - h.td, vis = e >= 0 && op > .01; h.m.visible = h.sb.visible = vis; if (!vis) continue;
      const p = P(h.u, h.v, c.dy ?? .05), s = h.esc * (1 + golpe * (1 - suave(e / .18)));
      h.m.position.copy(p); h.sb.position.copy(p); h.sb.position.y -= .01;
      h.m.rotation.y = h.sb.rotation.y = h.giro; h.m.scale.set(s, 1, s); h.sb.scale.set(h.esc, 1, h.esc);
      const a = suave(e / fun); h.m.material.opacity = op * a; h.sb.material.opacity = .45 * op * a;
    }
  });
}

// ====== fo_mojave_despues T9_dlc_quintus (lote 2, integrado el 3-dic-2026)
// ====== fo_mojave_despues T9_dlc_quintus (diseñado el 3-dic): capas nuevas del kit
// ------------------------------------------------------------------ HOJA DE CALCO + LÁPIZ + SOMBRA (3-dic, T9_dlc_quintus)
// «el mapa de un tal Quintus… parece COPIADO del de un fan… dejó esos lugares EN EL AIRE»: hojas de papel de calco
// translúcidas (cinta en las esquinas) que caen sobre el mapa ORIGINAL sin taparlo; sus marcas viven en un canvas de la
// propia hoja (fijas en `trazos`, o a lápiz con `lapiz_t9`) y viajan con ella. En t1 la hoja se despega por la esquina de
// atrás, se comba y un golpe de viento se la lleva hacia `hacia` subiendo hasta `vuela` (sale del cuadro); su sombra la pone
// `sombra_calco_t9`. Todo depende solo de t: el canvas se rehace entero (papel + marcas) cuando cambia su firma.
// hoja_calco_t9: id, u, v (centro ya posada), ancho, alto (unidades), giro (grados; + = antihorario visto desde arriba),
//   dy (.06), color (papel), opPapel (.2), filo (borde), cinta (true), trazos [{pts, color, ancho, flecha, cerrado}] (marcas
//   fijas, en u,v del mapa), res (px por unidad, 56), semilla, t0 (entra), t (se posa), desde [du, dv], desdeDy (2.5),
//   giroDesde (grados), t1 (despega; sin t1 no vuela), durVuelo (3), vuela (9), hacia [du, dv], ladeo (grados), op
//   (claves), renderOrder (5), anclas {id: [u, v, dy]} (siguen a la hoja, también en vuelo y combada), estrella
// lapiz_t9: hoja, pts (una polilínea [[u, v]…] o una lista de polilíneas), t0, dur, color, ancho (.18), modo ('trazo' |
//   'repaso': una estela de luz corre por la línea ya dibujada), borde (repaso del filo de la hoja, en unidades hacia
//   dentro), largo (.22, estela), flecha, cerrado, lapiz (true = un lápiz 3D con sombra real dibuja el trazo; UNO por hoja,
//   viaja entre trazos seguidos), tamLapiz (4), colorLapiz, semilla, op (claves)
// sombra_calco_t9: hoja, op (claves; la de una hoja posada casi nula), fuerza (.4), color ('#000')
const HOJAS_T9 = {};
const _BLANCO_T9 = new THREE.Color('#ffffff');
function _prepT9(px) {                         // polilínea en px del canvas con su largo acumulado
  const acu = [0];
  for (let i = 1; i < px.length; i++) acu.push(acu[i - 1] + Math.hypot(px[i][0] - px[i - 1][0], px[i][1] - px[i - 1][1]));
  return { P: px, acu, L: Math.max(acu[acu.length - 1], 1e-6) };
}
function _puntoT9(tr, s) {                     // [x, y, dx, dy] a la fracción s del largo
  const d = clamp(s) * tr.L, P_ = tr.P, A = tr.acu;
  let i = 1; while (i < P_.length - 1 && A[i] < d) i++;
  const k = (d - A[i - 1]) / Math.max(A[i] - A[i - 1], 1e-6), ex = P_[i][0] - P_[i - 1][0], ey = P_[i][1] - P_[i - 1][1];
  const l = Math.hypot(ex, ey) || 1;
  return [P_[i - 1][0] + ex * k, P_[i - 1][1] + ey * k, ex / l, ey / l];
}
function _caminoT9(g, tr, s0, s1) {            // sub-trazo de s0 a s1 (fracciones del largo) como camino del canvas
  const a = clamp(s0) * tr.L, b = clamp(s1) * tr.L, p0 = _puntoT9(tr, s0), p1 = _puntoT9(tr, s1);
  g.beginPath(); g.moveTo(p0[0], p0[1]);
  for (let i = 1; i < tr.P.length; i++) if (tr.acu[i] > a && tr.acu[i] < b) g.lineTo(tr.P[i][0], tr.P[i][1]);
  g.lineTo(p1[0], p1[1]);
}
function _densaT9(px, paso) {                  // un punto cada `paso` px (para que el pulso de la mano se note)
  const out = [px[0]];
  for (let i = 1; i < px.length; i++) {
    const a = px[i - 1], b = px[i], n = Math.max(1, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / paso));
    for (let k = 1; k <= n; k++) out.push([a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n]);
  }
  return out;
}
function _manoT9(px, amp, r) {                 // pulso de la mano: desvío suave perpendicular al trazo (ruido promediado)
  const n = px.length, ruido = px.map(() => (r() - .5) * 2), liso = [];
  for (let i = 0; i < n; i++) { let s = 0, k = 0; for (let j = -3; j <= 3; j++) { const q = i + j; if (q >= 0 && q < n) { s += ruido[q]; k++; } } liso.push(s / k); }
  return px.map((p, i) => {
    const a = px[Math.max(i - 1, 0)], b = px[Math.min(i + 1, n - 1)], ex = b[0] - a[0], ey = b[1] - a[1], l = Math.hypot(ex, ey) || 1;
    return [p[0] - ey / l * amp * liso[i], p[1] + ex / l * amp * liso[i]];
  });
}
function _pintaTrazoT9(g, tr, s, col, w, op, flecha) {     // trazo de lápiz hasta s: halo de fósforo + grafito + brillo
  if (!(s > 0) || !(op > 0)) return;
  g.save(); g.lineCap = 'round'; g.lineJoin = 'round';
  g.globalCompositeOperation = 'lighter';
  g.strokeStyle = _rgba(col, .16 * op); g.lineWidth = w * 3.4; _caminoT9(g, tr, 0, s); g.stroke();
  g.globalCompositeOperation = 'source-over';
  g.strokeStyle = _rgba(col, .95 * op); g.lineWidth = w; _caminoT9(g, tr, 0, s); g.stroke();
  g.strokeStyle = _rgba(col.clone().lerp(_BLANCO_T9, .45), .5 * op); g.lineWidth = w * .38;
  g.save(); g.translate(-w * .18, -w * .18); _caminoT9(g, tr, 0, s); g.stroke(); g.restore();
  if (flecha && s > .96) {                     // la punta nace al llegar: dos rayas
    const k = clamp((s - .96) / .04), [x, y, dx, dy] = _puntoT9(tr, 1), L = w * 4.4 * k, a0 = Math.atan2(dy, dx) + Math.PI;
    g.strokeStyle = _rgba(col, .95 * op); g.lineWidth = w;
    for (const sg of [-1, 1]) { g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a0 + sg * .5) * L, y + Math.sin(a0 + sg * .5) * L); g.stroke(); }
  }
  g.restore();
}
function _pintaRepasoT9(g, tr, s, largo, col, w, op, tras) {   // estela de luz que corre por la línea; al acabar, destella
  if (!(op > 0) || s <= 0) return;
  g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; g.globalCompositeOperation = 'lighter';
  if (s < 1) {
    const s0 = Math.max(0, s - largo);
    if (s0 > .002) { g.strokeStyle = _rgba(col, .2 * op); g.lineWidth = w * 2.2; _caminoT9(g, tr, 0, s0); g.stroke(); }
    for (let k = 0; k < 4; k++) { g.strokeStyle = _rgba(col, .2 * op); g.lineWidth = w * (4.6 - k); _caminoT9(g, tr, s0 + (s - s0) * k / 4, s); g.stroke(); }
    g.strokeStyle = `rgba(255,255,255,${(.9 * op).toFixed(3)})`; g.lineWidth = w * .8; _caminoT9(g, tr, Math.max(0, s - .05), s); g.stroke();
  } else {
    const k = Math.exp(-Math.max(tras, 0) / .4);
    if (k > .02) { g.strokeStyle = _rgba(col, .3 * op * k); g.lineWidth = w * 3; _caminoT9(g, tr, 0, 1); g.stroke(); }
  }
  g.restore();
}
function _papelT9(c, CW, CH, res, aCanvas) {   // el papel de calco (una vez): velo, fibras, filo, cinta y marcas fijas
  const cv = document.createElement('canvas'); cv.width = CW; cv.height = CH;
  const g = cv.getContext('2d'), r = rnd(c.semilla || 23), pap = new THREE.Color(c.color || '#d3ecd7');
  g.fillStyle = _rgba(pap, c.opPapel ?? .2); g.fillRect(0, 0, CW, CH);
  for (let i = 0; i < 260; i++) {
    const x = r() * CW, y = r() * CH, L = (.3 + r() * 1.2) * res, a = r() * Math.PI;
    g.strokeStyle = _rgba(pap, .05 + .06 * r()); g.lineWidth = .6 + r() * 1.2;
    g.beginPath(); g.moveTo(x, y);
    g.quadraticCurveTo(x + Math.cos(a) * L * .5 + (r() - .5) * L * .3, y + Math.sin(a) * L * .5 + (r() - .5) * L * .3, x + Math.cos(a) * L, y + Math.sin(a) * L);
    g.stroke();
  }
  const fi = new THREE.Color(c.filo || '#cfe8d4'), b = .18 * res;
  g.strokeStyle = _rgba(fi, .6); g.lineWidth = Math.max(2, .07 * res); g.strokeRect(b * .5, b * .5, CW - b, CH - b);
  if (c.cinta !== false) for (const [ex, ey, ang] of [[0, 0, -.7], [1, 0, .7], [1, 1, -.7], [0, 1, .7]]) {
    g.save(); g.translate(ex * CW + (ex ? -1 : 1) * .9 * res, ey * CH + (ey ? -1 : 1) * .9 * res); g.rotate(ang + (r() - .5) * .25);
    const lw = 3.4 * res, lh = 1.05 * res;
    g.fillStyle = 'rgba(236,232,200,.42)'; g.beginPath(); g.moveTo(-lw / 2, -lh / 2); g.lineTo(lw / 2, -lh / 2);
    for (let k = 0; k <= 6; k++) g.lineTo(lw / 2 + (k % 2 ? .08 : -.04) * res, -lh / 2 + lh * k / 6);
    g.lineTo(-lw / 2, lh / 2);
    for (let k = 6; k >= 0; k--) g.lineTo(-lw / 2 + (k % 2 ? -.08 : .04) * res, -lh / 2 + lh * k / 6);
    g.closePath(); g.fill(); g.strokeStyle = 'rgba(255,255,240,.25)'; g.lineWidth = 1.5; g.stroke();
    g.restore();
  }
  for (const tz of (c.trazos || [])) {
    const px = tz.pts.map(([u, v]) => aCanvas(u, v)); if (tz.cerrado) px.push(px[0]);
    _pintaTrazoT9(g, _prepT9(px), 1, new THREE.Color(tz.color || '#f3e3b6'), (tz.ancho || .14) * res, 1, tz.flecha);
  }
  return cv;
}
function capaHojaCalcoT9(c) {
  const AN = c.ancho || 40, AL = c.alto || 24, fi0 = (c.giro || 0) * Math.PI / 180;
  const res = Math.min(c.res || 56, 4096 / AN, 4096 / AL), CW = Math.round(AN * res), CH = Math.round(AL * res);
  const cx0 = (c.u - .5) * MAPA, cz0 = (c.v - .5) * D, cf = Math.cos(fi0), sf = Math.sin(fi0), dy = c.dy ?? .06;
  const aLocal = (u, v) => { const dx = (u - .5) * MAPA - cx0, dz = (v - .5) * D - cz0; return [cf * dx - sf * dz, sf * dx + cf * dz]; };
  const aCanvas = (u, v) => { const [lx, lz] = aLocal(u, v); return [(lx / AN + .5) * CW, (lz / AL + .5) * CH]; };
  const base = _papelT9(c, CW, CH, res, aCanvas);
  const cv = document.createElement('canvas'); cv.width = CW; cv.height = CH;
  const g = cv.getContext('2d'), tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const geo = new THREE.PlaneGeometry(AN, AL, 36, Math.max(8, Math.round(36 * AL / AN))); geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position, L0 = Float32Array.from(pos.array);
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, side: THREE.DoubleSide });
  const malla = new THREE.Mesh(geo, mat); malla.renderOrder = c.renderOrder ?? 5; malla.frustumCulled = false;
  const grupo = new THREE.Group(); grupo.add(malla); grupo.visible = false; scene.add(grupo);
  grupo.position.set(cx0, dy, cz0); grupo.rotation.y = fi0;
  const t0 = c.t0 ?? 0, tP = c.t ?? (t0 + 1), t1 = (typeof c.t1 === 'number') ? c.t1 : null, durV = c.durVuelo || 3;
  const de = c.desde || [0, 0], deDy = c.desdeDy ?? 2.5, giroDe = (c.giroDesde || 0) * Math.PI / 180;
  const ha = c.hacia || [-.1, -.2], vuela = c.vuela ?? 9, ladeo = (c.ladeo ?? 20) * Math.PI / 180;
  const hx = ha[0] * MAPA, hz = ha[1] * D, hl = Math.hypot(hx, hz) || 1;
  const dirV = new THREE.Vector3(hx / hl, 0, hz / hl), eje = new THREE.Vector3(-hz / hl, 0, hx / hl);   // +ladeo = sube el borde de delante
  const tlx = cf * -dirV.x - sf * -dirV.z, tlz = sf * -dirV.x + cf * -dirV.z;                         // la esquina de atrás, en local
  const ext = Math.abs(tlx) * AN / 2 + Math.abs(tlz) * AL / 2;
  const def = { peel: 0, domo: 0 };
  const yLocal = (lx, lz) => {                  // combado: la esquina de atrás se despega primero; el viento abomba el centro
    const pr = (lx * tlx + lz * tlz) / ext, w = Math.pow(clamp((pr + .15) / 1.15), 2);
    const dm = Math.max(0, 1 - Math.pow(2 * lx / AN, 2)) * Math.max(0, 1 - Math.pow(2 * lz / AL, 2));
    return def.peel * w + def.domo * dm;
  };
  const H = { res, CW, CH, AN, AL, grupo, aCanvas, dibujantes: [], trazosLapiz: [], lapiz: null, alto: dy, ladeo: 0, op: 0,
              vis: false, centro: new THREE.Vector3(cx0, dy, cz0), yaw: fi0,
              aMundo: (x, y, h = 0) => grupo.localToWorld(new THREE.Vector3((x / CW - .5) * AN, h, (y / CH - .5) * AL)),
              borde: m => { const a = m * res; return [[a, a], [CW - a, a], [CW - a, CH - a], [a, CH - a], [a, a]]; } };
  HOJAS_T9[c.id || 'hoja'] = H;
  for (const [id, q] of Object.entries(c.anclas || {})) {
    const [lx, lz] = aLocal(q[0], q[1]), h = q[2] ?? .6;
    anclasDef[id] = () => { grupo.updateMatrixWorld(true); return grupo.localToWorld(new THREE.Vector3(lx, yLocal(lx, lz) + h, lz)); };
  }
  const Y = new THREE.Vector3(0, 1, 0), qY = new THREE.Quaternion(), qT = new THREE.Quaternion(), qR = new THREE.Quaternion();
  const sn = new THREE.Vector3(...(E.sol || [-40, 70, -30])).normalize(), nrm = new THREE.Vector3();
  let ultima = null, defo = '';
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * clamp((t - t0) / .3);
    H.vis = grupo.visible = t >= t0 && op > .004; H.op = op;
    if (!grupo.visible) return;
    let x = cx0, y = dy, z = cz0, yaw = fi0, al = 0, roll = 0;
    def.peel = 0; def.domo = 0;
    if (t < tP) {                               // entra planeando y se posa (sale de lejos, baja y gira un poco)
      const k = clamp((t - t0) / Math.max(tP - t0, .01)), e = 1 - Math.pow(1 - k, 3);
      x += (1 - e) * de[0] * MAPA; z += (1 - e) * de[1] * D; y += deDy * Math.pow(1 - k, 2); yaw += (1 - e) * giroDe;
    } else if (t1 !== null && t > t1) {         // «en el aire»: se despega por detrás y se la lleva el viento
      const e = t - t1, f = e / durV, fs = Math.max(0, (f - .1) / .9);
      x += hx * Math.pow(fs, 2.3); z += hz * Math.pow(fs, 2.3); y += vuela * Math.pow(fs, 1.35);   // flota y luego se dispara
      al = ladeo * suave(fs) + .1 * Math.sin(e * 7.5) * Math.min(fs, 1);
      y += ext * Math.sin(ladeo * suave(fs));    // gira sobre el borde de atrás: ninguna esquina se mete en el mapa
      roll = .09 * Math.sin(e * 5.2 + 1) * Math.min(fs, 1);
      def.peel = Math.min(AN, AL) * .14 * (suave(f / .16) - .62 * suave((f - .16) / .4));
      def.domo = 1.1 * suave(fs);
    }
    grupo.position.set(x, y, z);
    qY.setFromAxisAngle(Y, yaw); qT.setFromAxisAngle(eje, al); qR.setFromAxisAngle(dirV, roll);
    grupo.quaternion.copy(qR).multiply(qT).multiply(qY);
    const dk = `${def.peel.toFixed(3)}:${def.domo.toFixed(3)}`;
    if (dk !== defo) {
      for (let i = 0; i < pos.count; i++) pos.setY(i, yLocal(L0[3 * i], L0[3 * i + 2]));
      pos.needsUpdate = true; defo = dk;
    }
    nrm.copy(Y).applyQuaternion(grupo.quaternion);
    mat.color.setScalar(.8 + .2 * Math.max(0, nrm.dot(sn)));
    mat.opacity = op;
    mat.depthWrite = t1 !== null && t > t1 + .2;       // en vuelo entra en la profundidad: el desenfoque la trata por su distancia
    H.alto = y; H.ladeo = al; H.centro.set(x, y, z); H.yaw = yaw;
    const firma = H.dibujantes.map(d => d.firma(t)).join('|');
    if (firma !== ultima) {
      g.clearRect(0, 0, CW, CH); g.drawImage(base, 0, 0);
      for (const d of H.dibujantes) d.dibuja(g, t);
      tex.needsUpdate = true; ultima = firma;
    }
  });
}
function _lapizT9(H, c) {                      // lápiz de acero 3D (punta en el origen, eje +Y) con sombra real; uno por hoja
  const tam = c.tamLapiz || 4, r = .032 * tam, raiz = new THREE.Group(), piezas = [];
  const pieza = (geo, color, y0) => {
    const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ color, transparent: true }));
    m.position.y = y0; m.castShadow = true; raiz.add(m); piezas.push(m); return m;
  };
  const lM = .03 * tam, lW = .1 * tam, lC = .74 * tam, lV = .05 * tam, lG = .06 * tam;
  const mina = new THREE.ConeGeometry(r * .3, lM, 6); mina.rotateX(Math.PI);
  pieza(mina, '#22262c', lM / 2);
  pieza(new THREE.CylinderGeometry(r, r * .3, lW, 6), '#d8b98c', lM + lW / 2);
  pieza(new THREE.CylinderGeometry(r, r, lC, 6), c.colorLapiz || '#3f6f9e', lM + lW + lC / 2);
  pieza(new THREE.CylinderGeometry(r * 1.05, r * 1.05, lV, 14), '#c7ccd2', lM + lW + lC + lV / 2);
  pieza(new THREE.CylinderGeometry(r * .98, r * .98, lG, 14), '#cf7b78', lM + lW + lC + lV + lG / 2);
  raiz.visible = false; scene.add(raiz);
  const inclina = new THREE.Vector3(.45, .8, .4).normalize();
  const qBase = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), inclina), qW = new THREE.Quaternion();
  const lista = H.trazosLapiz;
  actualizables.push(t => {
    if (!lista._ord) { lista.sort((a, b) => a.t0 - b.t0); lista._ord = true; }
    let tip = null, h = 0, op = 1, dib = false, prev = null, next = null;
    for (const A of lista) {
      if (t >= A.t0 && t <= A.t0 + A.dur) { tip = _puntoT9(A.tr, (t - A.t0) / A.dur); dib = true; break; }
      if (A.t0 + A.dur < t) prev = A;
      if (A.t0 > t && !next) next = A;
    }
    if (!tip && prev && next && next.t0 - (prev.t0 + prev.dur) < 1.6) {     // viaja en el aire entre dos trazos seguidos
      const fA = prev.t0 + prev.dur, k = suave((t - fA) / (next.t0 - fA)), p = _puntoT9(prev.tr, 1), q = _puntoT9(next.tr, 0);
      tip = [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k]; h = 1.1 * Math.sin(Math.PI * k);
    } else if (!tip && next && next.t0 - t < .45) {                          // baja a empezar
      const k = (next.t0 - t) / .45; tip = _puntoT9(next.tr, 0); h = 2.6 * suave(k); op = 1 - k;
    } else if (!tip && prev && t - (prev.t0 + prev.dur) < .5) {             // se levanta y se va
      const k = (t - prev.t0 - prev.dur) / .5; tip = _puntoT9(prev.tr, 1); h = 2.6 * suave(k); op = 1 - k;
    }
    raiz.visible = !!tip && H.vis && op > .01;
    if (!raiz.visible) return;
    H.grupo.updateMatrixWorld(true);
    raiz.position.copy(H.aMundo(tip[0], tip[1], .02)).addScaledVector(inclina, h);
    qW.setFromAxisAngle(new THREE.Vector3(0, 1, 0), dib ? .07 * Math.sin(t * 11) : 0);
    raiz.quaternion.copy(qW).multiply(qBase);
    for (const m of piezas) { m.material.opacity = op * H.op; m.castShadow = op > .6; }
  });
  return raiz;
}
function capaLapizT9(c) {
  const H = HOJAS_T9[c.hoja || 'hoja'];
  if (!H) { console.warn('lapiz_t9: no existe la hoja', c.hoja); return; }
  const repaso = c.modo === 'repaso', w = (c.ancho || .18) * H.res, r = rnd(c.semilla || 3);
  const t0 = c.t0 || 0, dur = Math.max(c.dur || 1, .05), largo = c.largo ?? .22, col = new THREE.Color(c.color || '#9fd0ff');
  let listas = c.borde ? [H.borde(c.borde)] : (Array.isArray(c.pts[0][0]) ? c.pts : [c.pts]).map(p => p.map(([u, v]) => H.aCanvas(u, v)));
  if (c.cerrado && !c.borde) listas = listas.map(p => p.concat([p[0]]));
  if (!repaso) listas = listas.map(p => _manoT9(_densaT9(p, w * 2.5), w * .3, r));
  const trs = listas.map(_prepT9);
  H.dibujantes.push({
    firma: t => {
      if (t < t0) return 'n';
      const op = claves(c.op, t, 1).toFixed(3);
      if (repaso) return t > t0 + dur + 1.6 ? 'f' + op : t.toFixed(3) + op;
      return clamp((t - t0) / dur).toFixed(4) + op;
    },
    dibuja: (g, t) => {
      if (t < t0) return;
      const op = claves(c.op, t, 1), s = (t - t0) / dur;
      for (const tr of trs) {
        if (repaso) _pintaRepasoT9(g, tr, Math.min(s, 1), largo, col, w, op, t - t0 - dur);
        else _pintaTrazoT9(g, tr, clamp(s), col, w, op, c.flecha);
      }
    }
  });
  if (c.lapiz && !repaso) {
    for (const tr of trs) H.trazosLapiz.push({ tr, t0, dur });
    if (!H.lapiz) H.lapiz = _lapizT9(H, c);
  }
}
function capaSombraCalcoT9(c) {
  const H = HOJAS_T9[c.hoja || 'hoja'];
  if (!H) { console.warn('sombra_calco_t9: no existe la hoja', c.hoja); return; }
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({
    color: c.color || '#000000', map: texturaSombraRect(.12), transparent: true, depthWrite: false, opacity: 0 }));
  m.renderOrder = 3; m.visible = false; scene.add(m);
  const sn = new THREE.Vector3(...(E.sol || [-40, 70, -30])).normalize(), fuerza = c.fuerza ?? .4;
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * H.op;
    m.visible = H.vis && op > .004; if (!m.visible) return;
    const h = Math.max(H.alto, 0), k = h / Math.max(sn.y, .2), crece = 1 + .035 * h, cl = .5 + .5 * Math.cos(H.ladeo);
    m.position.set(H.centro.x - sn.x * k, .015, H.centro.z - sn.z * k);      // la sombra cae lejos del sol y se separa al subir
    m.rotation.y = H.yaw;
    m.scale.set(H.AN * crece * cl, 1, H.AL * crece * cl);
    m.material.opacity = fuerza * op / (1 + .1 * h);
  });
}

// ====== fo_mojave_despues T10_legion_marcha (lote 2, integrado el 3-dic-2026)
// ====== fo_mojave_despues T10_legion_marcha (diseñado el 3-dic-2026): capa nueva del kit
// SALLOW (T10_legion_marcha, fo_mojave_despues: «Entre los dos campamentos está el esqueleto de Edward Sallow, con su
// armadura. Y en la mano, una nota con el nombre de su sucesor»): esqueleto humano tendido boca arriba, hecho por código
// (cráneo con cuencas y mandíbula, columna, 6 pares de costillas, esternón, clavículas, pelvis, brazos y piernas con manos
// y pies), que SALE de la tierra en t0 (sube y se aclara en .9 s). En `armadura` le CAEN encima, una tras otra y con un
// rebote corto, las piezas de su armadura: coraza de hierro con disco de oro, faldón de tiras rojas, dos hombreras y, la
// última, la corona de laurel de oro sobre el cráneo, con destello al asentarse cada una. En `mano` se enciende la mano
// derecha (ámbar). En `nota`, la nota enrollada que tiene en esa mano sube, se despliega y se vuelve hacia la cámara;
// flota a `alzaNota` sobre la mano, con su SOMBRA en el suelo (castShadow) y un halo. En `nombre` se encienden sus
// renglones uno por uno, y desde `sucesor` late el último, el del nombre, ilegible a propósito. Pisa suelo(), así que sube
// y baja con la losa en la que está tendido. No es `objeto` (piezas sueltas de un catálogo) ni un modelo de wow.export.
// c: u, v, giro (grados: la cabeza apunta a +X local girado; 0 = este, 180 = oeste; la mano derecha queda en −Z local),
//    largo (2: de la coronilla a los talones), dy (0), t0, armadura, mano, nota, nombre, sucesor (s LOCALES; sin ellos
//    ese paso no ocurre), hueso ('#d6dcc0'), metal ('#4a4f55'), tela ('#8e1b14'), oro ('#d8a63a'), papel ('#efe6cc'),
//    brillo (tinta encendida y halo, '#ffc04a'), alzaNota (.75), tamNota (.5), op (claves), t1 (se apaga desde ahí en
//    .5 s), semilla (23: los garabatos de la nota), ancla (sobre el cráneo), anclaNota (sobre la nota)
function capaSallowT10(c) {
  const k = (c.largo || 2) / 2, t0 = c.t0 || 0, alza = c.alzaNota ?? .75, tamN = c.tamNota || .5;
  const num = x => (typeof x === 'number' ? x : null);
  const tArm = num(c.armadura), tMano = num(c.mano), tNota = num(c.nota), tNom = num(c.nombre), tSuc = num(c.sucesor);
  const colBrillo = c.brillo || '#ffc04a';
  const mHueso = new THREE.MeshLambertMaterial({ color: c.hueso || '#d6dcc0' });
  const mHueco = new THREE.MeshBasicMaterial({ color: '#0b0f0a' });
  const mMetal = new THREE.MeshPhongMaterial({ color: c.metal || '#4a4f55', specular: '#9aa3ad', shininess: 38, side: THREE.DoubleSide });
  const mTela = new THREE.MeshLambertMaterial({ color: c.tela || '#8e1b14', side: THREE.DoubleSide });
  const mOro = new THREE.MeshPhongMaterial({ color: c.oro || '#d8a63a', specular: '#fff2c0', shininess: 70, emissive: '#2a1a00' });
  const raiz = new THREE.Group(), cuerpo = new THREE.Group();
  raiz.add(cuerpo); scene.add(raiz); cuerpo.scale.setScalar(k); raiz.visible = false;
  const EJE_Y = new THREE.Vector3(0, 1, 0);
  const malla = (geo, mat, padre = cuerpo) => { const m = new THREE.Mesh(geo, mat); m.castShadow = m.receiveShadow = true; padre.add(m); return m; };
  const bola = (x, y, z, r, mat = mHueso, padre = cuerpo, s = [1, 1, 1]) => {
    const m = malla(new THREE.SphereGeometry(r, 10, 8), mat, padre); m.position.set(x, y, z); m.scale.set(...s); return m; };
  const hueso = (a, b, r, padre = cuerpo, mat = mHueso, nudo = 1.45) => {     // cilindro de a a b con nudos en las puntas
    const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), d = B.clone().sub(A), l = d.length();
    const m = malla(new THREE.CylinderGeometry(r, r * .85, l, 7), mat, padre);
    m.position.copy(A).add(B).multiplyScalar(.5); m.quaternion.setFromUnitVectors(EJE_Y, d.normalize());
    if (nudo) { bola(...a, r * nudo, mat, padre); bola(...b, r * nudo, mat, padre); }
    return m;
  };
  // ---- cráneo boca arriba: la cara mira a +Y, la coronilla a +X; la mandíbula hacia el pecho
  bola(.86, .12, 0, .1, mHueso, cuerpo, [1.12, .95, .9]);
  bola(.905, .195, .037, .026, mHueco); bola(.905, .195, -.037, .026, mHueco);       // cuencas
  bola(.86, .21, 0, .013, mHueco);                                                  // nariz
  malla(new THREE.BoxGeometry(.075, .05, .12), mHueso).position.set(.785, .1, 0);    // mandíbula
  malla(new THREE.BoxGeometry(.018, .022, .085), mHueso).position.set(.812, .158, 0);// dientes
  // ---- columna, costillas, esternón, clavículas, pelvis
  for (let i = 0; i < 15; i++) bola(.75 - i * .041, .05, 0, .025, mHueso, cuerpo, [.8, .9, 1.15]);
  for (let i = 0; i < 6; i++) {
    const x = .64 - i * .052, r = .12 + .035 * Math.sin((i + 1.5) / 7.5 * Math.PI);
    const g = new THREE.TorusGeometry(r, .011, 5, 16, Math.PI); g.rotateY(Math.PI / 2);   // arco en el plano YZ, por encima
    const m = malla(g, mHueso); m.position.set(x, .05, 0); m.rotation.z = .28;
  }
  malla(new THREE.BoxGeometry(.24, .02, .045), mHueso).position.set(.53, .2, 0);       // esternón
  for (const s of [-1, 1]) hueso([.69, .16, s * .03], [.665, .11, s * .22], .012, cuerpo, mHueso, 1.2);
  bola(.165, .075, .085, .07, mHueso, cuerpo, [1.15, .55, 1]); bola(.165, .075, -.085, .07, mHueso, cuerpo, [1.15, .55, 1]);
  bola(.2, .055, 0, .042, mHueso, cuerpo, [1.2, .7, 1]);                               // sacro
  // ---- brazos (izquierdo +Z, derecho −Z) y manos con sus dedos
  const MANO_D = [.085, .055, -.255];
  for (const s of [1, -1]) {
    hueso([.665, .1, s * .23], [.38, .065, s * .275], .022);                           // húmero
    hueso([.38, .06, s * .282], [.12, .05, s * .265], .013, cuerpo, mHueso, 1.3);       // cúbito
    hueso([.375, .065, s * .262], [.125, .055, s * .242], .011, cuerpo, mHueso, 1.3);   // radio
    malla(new THREE.BoxGeometry(.06, .018, .06), mHueso).position.set(.095, .055, s * .255);
    for (let j = 0; j < 4; j++) {
      const z = s * (.232 + j * .016);
      hueso([.07, .055, z], [.018, .05 + (s < 0 ? .018 : 0), z + s * .004 * (j - 1.5)], .006, cuerpo, mHueso, 1.3);
    }
    hueso([.1, .055, s * .228], [.06, .052, s * .205], .006, cuerpo, mHueso, 1.3);       // pulgar
  }
  // ---- piernas y pies (caídos hacia fuera)
  for (const s of [1, -1]) {
    hueso([.13, .07, s * .092], [-.34, .065, s * .112], .03);                          // fémur
    bola(-.355, .075, s * .112, .03, mHueso, cuerpo, [1, .8, 1]);                      // rótula
    hueso([-.36, .06, s * .113], [-.8, .055, s * .1], .021);                           // tibia
    hueso([-.36, .055, s * .135], [-.79, .05, s * .122], .012, cuerpo, mHueso, 1.2);    // peroné
    const pie = malla(new THREE.BoxGeometry(.06, .045, .11), mHueso);
    pie.position.set(-.86, .06, s * .14); pie.rotation.y = s * .5;
  }
  // ---- armadura: cada pieza en su grupo, que CAE en su turno (la corona la última)
  const piezas = [];
  const pieza = (dt) => { const g = new THREE.Group(); g.visible = false; cuerpo.add(g); piezas.push({ g, dt }); return g; };
  {
    const g = pieza(0);                                                               // coraza: medio cilindro sobre el pecho
    const geo = new THREE.CylinderGeometry(.175, .155, .36, 16, 1, true, Math.PI, Math.PI); geo.rotateZ(-Math.PI / 2);
    malla(geo, mMetal, g).position.set(.53, .055, 0);
    const disco = malla(new THREE.CylinderGeometry(.045, .045, .012, 16), mOro, g); disco.position.set(.56, .232, 0);
    for (const x of [.355, .705]) { const filo = malla(new THREE.TorusGeometry(.165, .008, 4, 18, Math.PI), mOro, g);
      filo.geometry.rotateY(Math.PI / 2); filo.position.set(x, .055, 0); }
  }
  {
    const g = pieza(.14);                                                             // faldón de tiras rojas
    for (let i = 0; i < 7; i++) { const z = -.15 + i * .05;
      const t = malla(new THREE.BoxGeometry(.17, .008, .042), mTela, g); t.position.set(.27, .1 - Math.abs(z) * .25, z);
      t.rotation.y = z * .6; t.rotation.x = z * 1.2; }
    malla(new THREE.BoxGeometry(.04, .03, .34), mMetal, g).position.set(.36, .1, 0);  // cinturón
  }
  for (const [s, dt] of [[1, .26], [-1, .34]]) {                                       // hombreras
    const g = pieza(dt);
    const geo = new THREE.SphereGeometry(.085, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2);
    const m = malla(geo, mMetal, g); m.position.set(.655, .1, s * .24); m.scale.set(1.25, .8, 1.05); m.rotation.x = s * .5;
  }
  {
    const g = pieza(.58);                                                             // corona de laurel
    const aro = new THREE.TorusGeometry(.118, .009, 5, 28); aro.rotateY(Math.PI / 2);
    malla(aro, mOro, g).position.set(.86, .12, 0);
    for (let i = 0; i < 18; i++) {
      const a = (i / 18) * Math.PI * 2, y = .12 + Math.sin(a) * .118, z = Math.cos(a) * .118;
      const h = malla(new THREE.SphereGeometry(.028, 6, 4), mOro, g);
      h.position.set(.86 + (i % 2 ? .012 : -.012), y, z); h.scale.set(.35, .5, 1.25); h.rotation.x = a + (i % 2 ? .5 : -.5);
    }
  }
  const destellos = piezas.map(() => {
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,250,225,1)', 'rgba(255,200,90,0)'),
      blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    sp.renderOrder = 9; sp.visible = false; scene.add(sp); return sp; });
  const SITIO_PIEZA = [[.56, .24, 0], [.3, .12, 0], [.66, .16, .24], [.66, .16, -.24], [.86, .25, 0]];
  // ---- la nota: papel con renglones ilegibles y lacre rojo; el brillo (emissiveMap) se repinta al encender renglones
  const CW = 256, CH = 320, RENGLONES = 5, rr = rnd(c.semilla || 23);
  const trazos = [];                                                                  // cada renglón: garabato fijo
  for (let i = 0; i < RENGLONES; i++) {
    const y = 70 + i * 44 + (i === RENGLONES - 1 ? 14 : 0), x1 = i === RENGLONES - 1 ? 200 : 150 + rr() * 70, pts = [];
    for (let x = 34; x < x1; x += 5) pts.push([x, y + Math.sin(x * .21 + rr() * 6) * (i === RENGLONES - 1 ? 7 : 4) + (rr() - .5) * 4]);
    trazos.push(pts);
  }
  const pintaTinta = (g, col, i, a) => {
    g.save(); g.globalAlpha = a; g.strokeStyle = col; g.lineCap = g.lineJoin = 'round';
    g.lineWidth = i === RENGLONES - 1 ? 6 : 3.4; g.beginPath();
    trazos[i].forEach(([x, y], j) => (j ? g.lineTo(x, y) : g.moveTo(x, y))); g.stroke(); g.restore();
  };
  const cvP = document.createElement('canvas'), cvE = document.createElement('canvas');
  cvP.width = cvE.width = CW; cvP.height = cvE.height = CH;
  {
    const g = cvP.getContext('2d'), gr = g.createLinearGradient(0, 0, CW, CH);
    gr.addColorStop(0, c.papel || '#efe6cc'); gr.addColorStop(1, '#cbbd96'); g.fillStyle = gr; g.fillRect(0, 0, CW, CH);
    g.fillStyle = 'rgba(90,60,20,.12)'; g.fillRect(0, CH * .5 - 2, CW, 4);                   // doblez
    for (let i = 0; i < RENGLONES; i++) pintaTinta(g, '#2a1a10', i, .9);
    g.fillStyle = '#9a1a12'; g.beginPath(); g.arc(196, 270, 26, 0, Math.PI * 2); g.fill();    // lacre
    g.fillStyle = '#c83a2a'; g.beginPath(); g.arc(192, 266, 15, 0, Math.PI * 2); g.fill();
  }
  const gE = cvE.getContext('2d');
  const texP = new THREE.CanvasTexture(cvP), texE = new THREE.CanvasTexture(cvE);
  texP.colorSpace = texE.colorSpace = THREE.SRGBColorSpace; texP.anisotropy = 8;
  let ultE = '';
  const pintaBrillo = (n, pulso) => {
    const firma = n + ':' + Math.round(pulso * 24);
    if (firma === ultE) return; ultE = firma;
    gE.fillStyle = '#000'; gE.fillRect(0, 0, CW, CH);
    for (let i = 0; i < Math.min(n, RENGLONES); i++) pintaTinta(gE, colBrillo, i, i === RENGLONES - 1 ? .55 + .45 * pulso : .85);
    texE.needsUpdate = true;
  };
  pintaBrillo(0, 0);
  const mPapel = new THREE.MeshLambertMaterial({ map: texP, emissiveMap: texE, emissive: '#ffffff', emissiveIntensity: 0,
    side: THREE.DoubleSide });
  const nota = new THREE.Mesh(new THREE.PlaneGeometry(tamN * .8, tamN), mPapel);
  nota.castShadow = true; nota.receiveShadow = false; scene.add(nota); nota.visible = false;
  const rollo = new THREE.Mesh(new THREE.CylinderGeometry(.022, .022, .13, 10), new THREE.MeshLambertMaterial({ color: c.papel || '#efe6cc' }));
  rollo.castShadow = true; rollo.rotation.z = Math.PI / 2; rollo.position.set(MANO_D[0] - .02, MANO_D[1] + .03, MANO_D[2] + .01); cuerpo.add(rollo);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,214,120,1)', 'rgba(255,170,40,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  halo.renderOrder = 8; halo.visible = false; scene.add(halo);
  const luzMano = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,220,140,1)', 'rgba(255,160,40,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  luzMano.renderOrder = 8; luzMano.visible = false; scene.add(luzMano);
  const mats = [mHueso, mHueco, mMetal, mTela, mOro, mPapel, rollo.material];
  const vMano = new THREE.Vector3(), vNota = new THREE.Vector3(), vTmp = new THREE.Vector3();
  const qPlano = new THREE.Quaternion(), qCara = new THREE.Quaternion(), mTmp = new THREE.Matrix4();
  if (c.ancla) anclasDef[c.ancla] = () => cuerpo.localToWorld(new THREE.Vector3(.86, .55, 0));
  if (c.anclaNota) anclasDef[c.anclaNota] = () => (nota.visible ? nota.position.clone().add(new THREE.Vector3(0, tamN * .7, 0))
                                                                 : cuerpo.localToWorld(new THREE.Vector3(...MANO_D)).add(new THREE.Vector3(0, .3, 0)));
  const caida = x => (x <= 0 ? 1 : x < .62 ? 1 - (x / .62) ** 2 : .07 * Math.sin(Math.PI * Math.min((x - .62) / .38, 1)));
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (c.t1 !== undefined ? 1 - suave((t - c.t1) / .5) : 1);
    const ent = suave((t - t0) / .5), sube = suave((t - t0) / .9), vis = t >= t0 && op * ent > .01;
    raiz.visible = vis; nota.visible = halo.visible = luzMano.visible = false; destellos.forEach(d => (d.visible = false));
    if (!vis) return;
    const a = op * ent;
    for (const m of mats) { m.transparent = a < .999; m.opacity = a; m.depthWrite = a > .5; }
    raiz.position.copy(P(c.u, c.v, claves(c.dy, t, 0) - (1 - sube) * .35 * k));
    raiz.rotation.y = (c.giro || 0) * Math.PI / 180;
    raiz.updateMatrixWorld(true);
    // armadura que cae
    piezas.forEach((p, i) => {
      if (tArm === null) { p.g.visible = false; return; }
      const tc = tArm + p.dt, x = (t - tc) / .42;
      p.g.visible = x > -.02; if (!p.g.visible) return;
      p.g.position.y = 2.4 * caida(x);
      const kd = Math.exp(-(((t - tc - .26) / .09) ** 2));                              // destello al asentarse
      if (kd > .02) {
        const d = destellos[i]; d.visible = true; d.position.copy(cuerpo.localToWorld(vTmp.set(...SITIO_PIEZA[i])));
        d.scale.setScalar(.55 * k * (i === piezas.length - 1 ? 1.6 : 1) * (.6 + .4 * kd)); d.material.opacity = kd * a;
      }
    });
    raiz.updateMatrixWorld(true);
    cuerpo.localToWorld(vMano.set(...MANO_D));
    // la mano derecha se enciende
    if (tMano !== null && t >= tMano) {
      const km = suave((t - tMano) / .35) * (tNota !== null ? 1 - .6 * suave((t - tNota - .6) / .6) : 1);
      luzMano.visible = km > .01; luzMano.position.copy(vMano).add(vTmp.set(0, .06 * k, 0));
      luzMano.scale.setScalar(.7 * k * (1 + .12 * Math.sin(t * 6))); luzMano.material.opacity = km * a * .9;
    }
    // la nota: sube de la mano, se despliega y encara la cámara (flota con su sombra)
    const kn = tNota === null ? 0 : suave((t - tNota) / .65);
    rollo.visible = kn < .05;
    if (kn > 0) {
      camaraAhora(t);
      nota.visible = true;
      vNota.copy(vMano).add(vTmp.set(0, .05 * k + (alza - .05 * k) * kn + .03 * Math.sin(t * 2.1) * kn, 0));
      nota.position.copy(vNota);
      qPlano.setFromEuler(new THREE.Euler(-Math.PI / 2, raiz.rotation.y, 0, 'YXZ'));
      mTmp.lookAt(camera.position, vNota, EJE_Y); qCara.setFromRotationMatrix(mTmp);
      nota.quaternion.copy(qPlano).slerp(qCara, suave((t - tNota - .1) / .6) * .92);
      nota.scale.set(.14 + .86 * suave((t - tNota - .15) / .45), .35 + .65 * suave((t - tNota) / .35), 1);
      const nLit = tNom === null || t < tNom ? 0 : Math.min(RENGLONES, 1 + Math.floor((t - tNom) / .2));
      const pulso = tSuc !== null && t >= tSuc ? .5 + .5 * Math.sin((t - tSuc) * 7) : (nLit >= RENGLONES ? 1 : 0);
      pintaBrillo(nLit, pulso);
      mPapel.emissiveIntensity = (.18 * kn + (nLit ? .9 : 0)) * a;
      halo.visible = true; halo.position.copy(vNota).add(vTmp.copy(camera.position).sub(vNota).normalize().multiplyScalar(-.08));
      halo.scale.setScalar(tamN * 2.4 * (1 + .08 * Math.sin(t * 3)) * (nLit ? 1.25 : 1));
      halo.material.opacity = kn * a * (nLit ? .75 : .45);
    }
  });
}

// ====== fo_mojave_despues T11_house_77 (lote 2, integrado el 3-dic-2026)
// ====== (1) FUNCIONES: pegar a nivel superior de nucleo/atlas3d/atlas.js (p. ej. justo antes de «// VENTISCA (2-dic-2026»).
// Son síncronas y usan solo globales que ya existen: THREE, scene, MAPA, D, H, camera, actualizables, claves, suave,
// clamp, rnd, texturaRadial, curvaMono, suelo. Los nombres capaRadarT11 y capaOjivasT11 no existen hoy (grep comprobado).

// ====== fo_mojave_despues T11_house_77 (diseñado el 3-dic): capas nuevas del kit
// RADAR T11 (3-dic-2026, videos/fo_mojave_despues T11_house_77: «House desactivó cincuenta y nueve»): disco de radar
// tendido sobre el papel a la altura ABSOLUTA `y` (encima de la losa levantada), con 4 anillos y una cruz que se abren
// desde el centro en t0, y un BRAZO que barre en sentido horario siguiendo `brazo` [[s desde t0, rumbo en grados
// (0 = norte, 90 = este)], …] con curva monótona (pasa por cada clave en su instante: ahí apaga su ojiva) y una estela de
// `estela` grados detrás. Antes de la primera clave el brazo no se ve; tras la última se queda quieto. Siempre encima
// (depthTest false) y aditivo. u, v, radio (14), y (.9), t0, t1 (se apaga en .45 s), brazo, estela (40),
// color ('#58d6ff'), op (claves).
function capaRadarT11(c) {
  const R = c.radio || 14, t0 = c.t0 || 0, br = c.brazo || [];
  const bts = br.map(k => t0 + k[0]), bys = br.map(k => k[1]);
  const U = { uK: { value: 0 }, uAb: { value: 0 }, uAng: { value: 0 }, uBr: { value: 0 },
              uEst: { value: THREE.MathUtils.degToRad(c.estela || 40) }, uC: { value: new THREE.Color(c.color || '#58d6ff') } };
  const m = new THREE.Mesh(new THREE.CircleGeometry(R, 128), new THREE.ShaderMaterial({ uniforms: U, transparent: true,
    depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending,
    vertexShader: 'varying vec2 vU; void main(){ vU = uv * 2. - 1.; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `varying vec2 vU; uniform float uK, uAb, uAng, uBr, uEst; uniform vec3 uC;
      void main(){ float r = length(vU); if (r > 1.) discard;
        float a = atan(vU.x, vU.y);                                    // rumbo: 0 = norte (+y local = −z del mundo), horario
        float dentro = step(r, uAb + .002), anillos = 0.;
        for (int i = 1; i <= 4; i++) anillos += exp(-pow((r - float(i) * .25 * uAb) / .006, 2.)) * .5;
        float borde = exp(-pow((r - uAb) / .012, 2.)) * .8;
        float cruz = (exp(-pow(vU.x / .004, 2.)) + exp(-pow(vU.y / .004, 2.))) * dentro * .22;
        float d = mod(uAng - a, 6.28318);                              // lo que el brazo ya dejó atrás (rad)
        float brazo = uBr * dentro * (exp(-pow(d / .014, 2.)) * 1.5 + step(d, uEst) * pow(1. - d / uEst, 2.) * .4);
        float centro = exp(-r * r * 1800.) * 1.4, fondo = dentro * .035;
        gl_FragColor = vec4(uC * (anillos + borde + cruz + brazo + centro + fondo) * uK, 1.); }` }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = 6; m.frustumCulled = false; scene.add(m);
  m.position.set((c.u - .5) * MAPA, c.y ?? .9, (c.v - .5) * D);
  actualizables.push(t => {
    const k = suave((t - t0) / .5) * (c.t1 !== undefined ? 1 - suave((t - c.t1) / .45) : 1) * claves(c.op, t, 1);
    m.visible = k > .01; if (!m.visible) return;
    U.uK.value = k; U.uAb.value = suave((t - t0) / .8);
    U.uBr.value = br.length ? suave((t - bts[0] + .12) / .15) : 0;
    U.uAng.value = br.length ? THREE.MathUtils.degToRad(curvaMono(bts, bys, t)) : 0;
  });
}
// OJIVAS T11 (3-dic-2026, videos/fo_mojave_despues T11_house_77: «setenta y siete cabezas nucleares venían hacia Las
// Vegas. House desactivó cincuenta y nueve, y los cañones láser del Lucky 38 derribaron otras nueve»). `ojivas`
// [{e, a: [u, v, alto], b: [u, v], T, apaga?, golpe?}] con tiempos en s desde t0: cada ojiva vuela en línea recta de `a`
// a `b` (alto 0) en T s desde t0 + e — la MISMA fórmula que _vuelo_T11 de tomas.py, así cada rayo (`mirada`) llega a su
// ojiva —. Entra como contacto de radar (aro `color` que se abre), cabeza encendida con halo, estela de humo (bocanadas
// cada `paso` s que se abren y se deshacen en `vida` s) y su SOMBRA en el papel justo debajo (más grande y más tenue
// cuanto más alta; sube con las losas levantadas): por ella pasa el brazo del radar. `apaga`: hilo de puntos `cian` desde
// el disco (centro [u, v], alto `yRadar`) hasta la ojiva, parpadeo cian, se apaga (ni luz ni estela) y el casco oscuro
// cae y se desvanece en 1,1 s, sin tocar tierra. `golpe`: destello blanco, bola de fuego, 14 chispas con gravedad, aro
// de choque y anillo de humo, con una luz que parpadea: la ojiva desaparece en el aire. Sin `apaga` ni `golpe`: sigue
// volando. El núcleo de la cabeza escribe profundidad (el desenfoque lo deja nítido); halo, humo y chispas no.
// Coordenadas absolutas del papel plano (relieve 0). t0, ojivas, centro, yRadar (.9), color ('#ffb347'),
// cian ('#58d6ff'), humo ('#cfe9d4'), vida (3), paso (.06), tam (1: halo de la cabeza; núcleo .22·tam),
// grosor (.22: bocanada al nacer), semilla (77), op (claves).
function capaOjivasT11(c) {
  const t0 = c.t0 || 0, O = c.ojivas || [], N = O.length, vida = c.vida || 3, paso = c.paso || .06, tam = c.tam || 1;
  const gro = c.grosor || .22, nP = Math.ceil(vida / paso) + 2, NCH = 14, NHI = 24, NAN = 10, yR = c.yRadar ?? .9;
  const cCab = new THREE.Color(c.color || '#ffb347'), cCian = new THREE.Color(c.cian || '#58d6ff');
  const cHumo = new THREE.Color(c.humo || '#cfe9d4'), cBlanco = new THREE.Color('#fff8e8'), cFuego = new THREE.Color('#ff6a14');
  const cOscuro = new THREE.Color('#13201a'), cHollin = new THREE.Color('#4a5a4c'), cSombra = new THREE.Color('#010603');
  const tmp = new THREE.Color();
  const C0 = new THREE.Vector3(((c.centro || [.5, .5])[0] - .5) * MAPA, yR, ((c.centro || [.5, .5])[1] - .5) * D);
  const r = rnd(c.semilla || 77), dirCh = O.map(() => Array.from({ length: NCH }, () => {
    const a = r() * 6.283, z = r() * 1.6 - .5, v = 4 + r() * 5;
    return [Math.cos(a) * v, z * v, Math.sin(a) * v];
  }));
  const jit = O.map(() => [r() * 6.283, .6 + r() * .8]);
  const aroCv = document.createElement('canvas'); aroCv.width = aroCv.height = 128;
  { const g = aroCv.getContext('2d'); g.strokeStyle = '#fff'; g.lineWidth = 6; g.shadowColor = '#fff'; g.shadowBlur = 12;
    g.beginPath(); g.arc(64, 64, 50, 0, 6.2832); g.stroke(); }
  const texAro = new THREE.CanvasTexture(aroCv), texBlando = texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)');
  const vs = `attribute float aTam; attribute float aAlfa; attribute vec3 aColor; uniform float uEsc;
    varying float vA; varying vec3 vC;
    void main(){ vec4 mv = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * mv;
      gl_PointSize = aTam * uEsc / max(-mv.z, .5); vA = aAlfa; vC = aColor; }`;
  const fsTex = `uniform sampler2D uTex; varying float vA; varying vec3 vC;
    void main(){ float a = texture2D(uTex, gl_PointCoord).a * vA; if (a < .004) discard; gl_FragColor = vec4(vC, a); }`;
  const fsNucleo = `varying float vA; varying vec3 vC;
    void main(){ float q = length(gl_PointCoord - .5) * 2.; float a = (1. - smoothstep(.75, 1., q)) * vA; if (a < .35) discard;
      gl_FragColor = vec4(vC * (1.25 - .35 * q), a); }`;
  const uEsc = { value: 1 };
  function nube(n, fs, tex, mezcla, escribe, orden) {
    const g = new THREE.BufferGeometry(), at = { pos: new Float32Array(n * 3), tam: new Float32Array(n),
      alfa: new Float32Array(n), col: new Float32Array(n * 3) };
    g.setAttribute('position', new THREE.BufferAttribute(at.pos, 3)); g.setAttribute('aTam', new THREE.BufferAttribute(at.tam, 1));
    g.setAttribute('aAlfa', new THREE.BufferAttribute(at.alfa, 1)); g.setAttribute('aColor', new THREE.BufferAttribute(at.col, 3));
    const uni = { uEsc }; if (tex) uni.uTex = { value: tex };
    const p = new THREE.Points(g, new THREE.ShaderMaterial({ uniforms: uni, vertexShader: vs, fragmentShader: fs, transparent: true,
      depthWrite: escribe, blending: mezcla }));
    p.frustumCulled = false; p.renderOrder = orden; scene.add(p);
    at.n = 0; at.g = g; at.p = p;
    return at;
  }
  const SOMBRA = nube(N, fsTex, texBlando, THREE.NormalBlending, false, 7);
  const HUMO = nube(N * nP + N * NAN, fsTex, texBlando, THREE.NormalBlending, false, 8);
  const NUC = nube(N, fsNucleo, null, THREE.NormalBlending, true, 9);
  const LUZ = nube(N * (2 + NHI) + N * (2 + NCH), fsTex, texBlando, THREE.AdditiveBlending, false, 10);
  const ARO = nube(N * 2, fsTex, texAro, THREE.AdditiveBlending, false, 10);
  function pon(at, x, y, z, s, a, col) {
    const i = at.n++; at.pos[i * 3] = x; at.pos[i * 3 + 1] = y; at.pos[i * 3 + 2] = z; at.tam[i] = s; at.alfa[i] = a;
    at.col[i * 3] = col.r; at.col[i * 3 + 1] = col.g; at.col[i * 3 + 2] = col.b;
  }
  const fuego = new THREE.PointLight(c.color || '#ffb347', 0, 30, 1.6); scene.add(fuego);
  const vuelo = (o, tau, out) => {                     // = _vuelo_T11 (tomas.py): recta de a a b (alto 0) en T s
    const s = (tau - (t0 + o.e)) / o.T;
    return out.set((o.a[0] + (o.b[0] - o.a[0]) * s - .5) * MAPA, o.a[2] * (1 - s), (o.a[1] + (o.b[1] - o.a[1]) * s - .5) * D);
  };
  const p = new THREE.Vector3(), q = new THREE.Vector3(), w = new THREE.Vector3();
  actualizables.push(t => {
    uEsc.value = H / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
    for (const at of [SOMBRA, HUMO, NUC, LUZ, ARO]) at.n = 0;
    const op = claves(c.op, t, 1);
    let luzFuego = 0;
    for (let i = 0; i < N; i++) {
      const o = O[i], ts = t0 + o.e;
      if (t < ts || op < .005) continue;
      const tf = o.apaga !== undefined ? t0 + o.apaga : o.golpe !== undefined ? t0 + o.golpe : 1e9;
      const ent = suave((t - ts) / .25), [fase, ritmo] = jit[i];
      // humo: bocanadas en τ = ts + n·paso, de las que aún viven (τ > t − vida) y se emitieron antes de apagarse
      const nMax = Math.floor((Math.min(t, tf) - ts) / paso), nMin = Math.max(0, Math.ceil((t - vida - ts) / paso));
      for (let n = nMin; n <= nMax; n++) {
        const tau = ts + n * paso, edad = t - tau, k = edad / vida;
        vuelo(o, tau, p);
        const ab = Math.sin(n * 1.7 + fase) * .12 * k;
        tmp.copy(cCab).lerp(cHumo, suave(edad / .2));
        pon(HUMO, p.x + ab, p.y + .25 * edad, p.z - ab, gro * (1 + 1.8 * k) * tam, .5 * (1 - k) * (1 - k) * op * ent, tmp);
      }
      // contacto de radar: aro que se abre al aparecer
      if (t - ts < .7) { const k = (t - ts) / .7; vuelo(o, t, p); pon(ARO, p.x, p.y, p.z, tam * (.6 + 3.2 * k), (1 - k) * op, cCab); }
      if (t < tf) {                                     // en vuelo: núcleo + sombra + halo que late
        vuelo(o, t, p);
        let col = cCab, flick = 1;
        if (o.apaga !== undefined && t > tf - .18) {    // el hilo del radar la alcanza: parpadeo cian
          const k = clamp((t - (tf - .18)) / .18); col = tmp.copy(cCab).lerp(cCian, k); flick = .55 + .45 * Math.sin(t * 90);
        }
        pon(NUC, p.x, p.y, p.z, tam * .22, op * ent, col);
        const su = p.x / MAPA + .5, sv = p.z / D + .5;
        pon(SOMBRA, p.x, suelo(su, sv) + .04, p.z, tam * (.7 + .05 * p.y), .45 * op * ent * clamp(1 - p.y / 45), cSombra);
        pon(LUZ, p.x, p.y, p.z, tam * (1 + .12 * Math.sin(t * 17 * ritmo + fase)), .85 * op * ent * flick, col);
      }
      if (o.apaga !== undefined) {
        // hilo de puntos del disco a la ojiva: crece en .14 s antes de apagarla y se borra en .2 s después
        const a0 = tf - .2, kh = clamp((t - a0) / .14), fh = 1 - clamp((t - tf) / .2);
        if (t >= a0 && fh > 0) {
          vuelo(o, Math.min(t, tf), q);
          for (let j = 0; j < NHI; j++) {
            const f = (j + .5) / NHI; if (f > kh) break;
            w.copy(C0).lerp(q, f);
            pon(LUZ, w.x, w.y, w.z, tam * .32, .9 * fh * op, cCian);
          }
          pon(LUZ, q.x, q.y, q.z, tam * 2.2 * (1 - fh * .3), .8 * fh * op * kh, cCian);
        }
        if (t >= tf && t < tf + 1.1) {                  // el casco apagado cae y se desvanece (nunca llega al suelo)
          const dt = t - tf; vuelo(o, t, p); p.y -= 4.5 * dt * dt;
          pon(NUC, p.x, p.y, p.z, tam * .2, op * (1 - dt / 1.1), cOscuro);
          pon(SOMBRA, p.x, suelo(p.x / MAPA + .5, p.z / D + .5) + .04, p.z, tam * (.7 + .05 * p.y), .45 * op * (1 - dt / 1.1),
              cSombra);
        }
      }
      if (o.golpe !== undefined && t >= tf - .02 && t < tf + 1.8) {
        const dt = Math.max(0, t - tf); vuelo(o, tf, q);
        if (dt < .25) pon(LUZ, q.x, q.y, q.z, tam * 4 * (1 - dt / .25), op, cBlanco);                       // destello
        if (dt < .8) { const k = dt / .8; tmp.copy(cBlanco).lerp(cFuego, suave(k / .4));                     // bola de fuego
          pon(LUZ, q.x, q.y + .4 * dt, q.z, tam * (1.6 + 3 * Math.sqrt(k)), .95 * (1 - k) * op, tmp); }
        if (dt < .6) { const k = dt / .6; pon(ARO, q.x, q.y, q.z, tam * (1 + 7 * k), .9 * (1 - k) * op, cCab); } // aro de choque
        if (dt < .9) for (let j = 0; j < NCH; j++) {                                                          // chispas
          const [vx, vy, vz] = dirCh[i][j], k = dt / .9;
          tmp.copy(cBlanco).lerp(cCab, suave(k / .5));
          pon(LUZ, q.x + vx * dt, q.y + vy * dt - 4.5 * dt * dt, q.z + vz * dt, tam * .22 * (1 - k * .6), (1 - k) * op, tmp);
        }
        if (dt > .12) for (let j = 0; j < NAN; j++) {                                                         // anillo de humo
          const k = (dt - .12) / 1.68, a = j / NAN * 6.283 + fase, rr = .6 + 2.4 * Math.sqrt(k);
          tmp.copy(cHollin).lerp(cHumo, k);
          pon(HUMO, q.x + Math.cos(a) * rr, q.y + .5 * k, q.z + Math.sin(a) * rr, tam * (.7 + 1.1 * k), .45 * (1 - k) * op, tmp);
        }
        if (dt < .5) luzFuego = Math.max(luzFuego, (1 - dt / .5) * (.8 + .2 * Math.sin(t * 60)) * op), fuego.position.copy(q);
      }
    }
    fuego.intensity = luzFuego * 140;
    for (const at of [SOMBRA, HUMO, NUC, LUZ, ARO]) {
      at.g.setDrawRange(0, at.n); at.p.visible = at.n > 0;
      for (const k of ['position', 'aTam', 'aAlfa', 'aColor']) at.g.attributes[k].needsUpdate = true;
    }
  });
}

// ====== fo_mojave_despues T8_hermandad_area51 (lote 2, integrado el 3-dic-2026)
// ====== fo_mojave_despues T8_hermandad_area51 (diseñado el 3-dic-2026): capas nuevas del kit
// ÁREA 51 · DIRIGIBLE · FUEGO (T8_hermandad_area51, fo_mojave_despues: «La Hermandad desentierra el Área cincuenta y uno, y
// ahí se reúnen cuatro capítulos del oeste. Sin invitar a la Commonwealth. Hasta que estalla una guerra civil dentro de la
// Hermandad, con un dirigible derribado. Todo por ganarse el reconocimiento del Elder Maxson, allá en el este.»)
// Valen u, v fuera de [0, 1] (la base está FUERA del mapa, como Shady Sands en T2). Las alturas son ABSOLUTAS sobre y = 0
// (el vacío, sin suelo del mapa). Rumbo: 0 = norte (−z), 90 = este (+x).
function rumboT8(rb) { const a = rb * Math.PI / 180; return [Math.sin(a), -Math.cos(a)]; }
function giroT8(dx, dz) { return Math.atan2(-dz, dx); }        // rotation.y que pone el +X local mirando a (dx, dz)

// ÁREA 51: maqueta-esquema de la base en el vacío. Una isla de arena de fósforo con dunas, el borde fundido con el vacío y
// un filo fino de esquema. Lo que cuenta la Fallout Wiki (Area 51, «In the TV series»): la arena lo tapaba todo menos la
// torre de control de las turbinas, escondida en un COHETE de parque infantil; las TURBINAS eólicas del perímetro duermen
// en silos bajo tierra y, encendidas, barren la arena en minutos. Así que antes de `t0` solo asoma el cohete; en `t0 − .25`
// se le enciende la luz de la punta (la consola recibe corriente), en `t0` las turbinas SALEN de sus silos una tras otra y
// arrancan, la duna que tapa la base se hunde con temblor y salen de la arena los hangares de arco y la torre de vigía.
// PUESTOS: marcas de waypoint del Pip-Boy en el suelo (anillo de trazos que gira), una por dirigible: grises hasta su `t`
// y luego ACERO, con un destello al encenderse. Un puesto sin `t` queda gris y en `vacio` parpadea dos veces (el sitio que
// nadie ocupa). `alarma` [a, b]: los puestos encendidos, la punta del cohete y la luz de la base laten en `colorAlarma`.
// Sin letras ni emblemas inventados. Todo depende solo de t (determinista con `semilla`).
// c: u, v, radio (5), t0, dur (1.6), puestos [{rumbo, r (4.8), t, ancla}], turbinas [rumbos], rTurbina (4.3),
// torre [rumbo, r] ([330, 1.8]), hangares {rumbo, r, puertas} ({rumbo: 200, r: .7, puertas: 340}), cohete [rumbo, r]
// ([60, 2.0]), alarma [a, b], vacio, color, color2, arena, linea ('#7dff8a'), acero ('#9fd0ff'), colorAlarma ('#ff3a2a'),
// ancla (el centro de la base, a .6), semilla
function capaArea51T8(c) {
  const R = c.radio || 5, RR = R + .9, t0 = c.t0 ?? 0, dur = c.dur || 1.6, rT = c.rTurbina || 4.3;
  const cx = (c.u - .5) * MAPA, cz = (c.v - .5) * D, r = rnd(c.semilla || 51);
  const acero = new THREE.Color(c.acero || '#9fd0ff'), rojo = new THREE.Color(c.colorAlarma || '#ff3a2a'), gris = new THREE.Color('#7f9184');
  const linea = c.linea || '#7dff8a';
  // --- la isla: arena de fósforo con dunas; el borde se funde con el vacío
  const cv = document.createElement('canvas'); cv.width = cv.height = 512;
  const g = cv.getContext('2d'), k0 = R / RR;
  const gr = g.createRadialGradient(256, 256, 0, 256, 256, 256);
  gr.addColorStop(0, c.color || '#2a6b37'); gr.addColorStop(k0 * .85, c.color2 || '#1d5128');
  gr.addColorStop(k0, 'rgba(14,50,24,1)'); gr.addColorStop(1, 'rgba(3,14,6,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 512, 512);
  g.globalCompositeOperation = 'source-atop'; g.strokeStyle = linea;
  for (let k = 0; k < 30; k++) {                                          // dunas: ondas de fósforo como el relieve del mapa
    const y0 = 18 + k * 16 + r() * 6, amp = 3 + r() * 7, fr = .018 + r() * .016, fa = r() * 6.28;
    g.globalAlpha = .07 + r() * .12; g.lineWidth = 1 + r() * 1.6; g.beginPath();
    for (let x = 0; x <= 512; x += 8) { const y = y0 + amp * Math.sin(x * fr + fa) + 2.5 * Math.sin(x * .09 + k); if (x) g.lineTo(x, y); else g.moveTo(x, y); }
    g.stroke();
  }
  g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const geoI = new THREE.CircleGeometry(RR, 80); geoI.rotateX(-Math.PI / 2);
  const isla = new THREE.Mesh(geoI, new THREE.MeshLambertMaterial({ map: tex, transparent: true, depthWrite: false }));
  isla.position.set(cx, .02, cz); isla.receiveShadow = true; isla.renderOrder = 1; scene.add(isla);
  const geoF = new THREE.RingGeometry(R - .03, R + .03, 96); geoF.rotateX(-Math.PI / 2);
  const filo = new THREE.Mesh(geoF, new THREE.MeshBasicMaterial({ color: linea, transparent: true, opacity: .3, depthWrite: false,
    blending: THREE.AdditiveBlending }));
  filo.position.set(cx, .04, cz); filo.renderOrder = 2; scene.add(filo);
  // --- materiales y piezas
  const std = (col, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: col, roughness: .7, metalness: .2 }, o));
  const arena = std(c.arena || '#2f7a3d', { roughness: .95, metalness: 0 }), metal = std('#8e9c92', { roughness: .45, metalness: .55 });
  const oscuro = std('#1b2a21', { roughness: .8 }), negro = new THREE.MeshBasicMaterial({ color: '#030805' });
  const blanco = std('#c9d6cc', { roughness: .5, metalness: .25 });
  const malla = (geo, mat, padre, x = 0, y = 0, z = 0) => {
    const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; padre.add(m); return m; };
  const base = new THREE.Group(); base.position.set(cx, 0, cz); scene.add(base);
  // --- hangares de arco (3 en fila; las puertas miran a `puertas`) y la duna que los tapa
  const hg = c.hangares || {}, [hx, hz] = rumboT8(hg.rumbo ?? 200).map(q => q * (hg.r ?? .7)), giroH = giroT8(...rumboT8(hg.puertas ?? 340));
  const hang = new THREE.Group(); hang.position.set(hx, 0, hz); hang.rotation.y = giroH; base.add(hang);
  const dunaG = new THREE.Group(); dunaG.position.set(hx, 0, hz); dunaG.rotation.y = giroH; base.add(dunaG);
  const RA = .42, LA = 1.5;
  const geoA = new THREE.CylinderGeometry(RA, RA, LA, 28, 1, true, 0, Math.PI); geoA.rotateZ(Math.PI / 2);   // bóveda: eje X, arriba
  const geoT = new THREE.CircleGeometry(RA, 28, 0, Math.PI); geoT.rotateY(Math.PI / 2);                     // tímpanos
  const geoR = new THREE.TorusGeometry(RA + .012, .016, 5, 28, Math.PI); geoR.rotateY(Math.PI / 2);         // costillas
  const geoP = new THREE.PlaneGeometry(.34, .3); geoP.rotateY(Math.PI / 2);                                // portón
  const metalD = std('#8e9c92', { roughness: .45, metalness: .55, side: THREE.DoubleSide });
  for (const dz of [-1.02, 0, 1.02]) {
    const h = new THREE.Group(); h.position.z = dz; hang.add(h);
    malla(geoA, metalD, h); malla(geoT, metal, h, LA / 2); malla(geoT, metal, h, -LA / 2);
    for (let k = 0; k < 5; k++) malla(geoR, oscuro, h, -LA / 2 + .08 + k * (LA - .16) / 4);
    malla(geoP, negro, h, LA / 2 + .006, .15);
  }
  const duna = malla(new THREE.SphereGeometry(1, 36, 14, 0, Math.PI * 2, 0, Math.PI / 2), arena, dunaG);
  // --- el COHETE de parque infantil (torre de control de las turbinas): lo único que la arena no tapó
  const [kx, kz] = rumboT8((c.cohete || [60])[0]).map(q => q * ((c.cohete || [0, 2.0])[1]));
  const cohete = new THREE.Group(); cohete.position.set(kx, 0, kz); base.add(cohete);
  malla(new THREE.CylinderGeometry(.13, .15, .95, 14), blanco, cohete, 0, .475);                       // fuselaje
  malla(new THREE.ConeGeometry(.13, .34, 14), oscuro, cohete, 0, 1.12);                                // morro
  malla(new THREE.TorusGeometry(.135, .02, 5, 18), metal, cohete, 0, .74).rotation.x = Math.PI / 2;    // anilla
  malla(new THREE.CircleGeometry(.05, 12), negro, cohete, 0, .62, .151);                               // ojo de buey
  for (let k = 0; k < 3; k++) {                                                                        // 3 aletas
    const a = new THREE.Group(); a.rotation.y = k * 2.094; cohete.add(a);
    malla(new THREE.BoxGeometry(.03, .34, .2), oscuro, a, 0, .17, .2);
  }
  const punta = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)'),
    color: acero.clone(), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0 }));
  punta.position.y = 1.33; punta.scale.setScalar(.55); cohete.add(punta);
  // --- torre de vigía (patas, cabina y techo): enterrada entera hasta `t0`
  const [tx, tz] = rumboT8((c.torre || [330])[0]).map(q => q * ((c.torre || [0, 1.8])[1]));
  const torre = new THREE.Group(); torre.position.set(tx, 0, tz); base.add(torre);
  const HT = 2.2, geoL = new THREE.CylinderGeometry(.025, .035, HT, 5);
  for (const [a, b] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
    const p = malla(geoL, metal, torre, a * .16, HT / 2, b * .16); p.rotation.set(-b * .06, 0, a * .06); }
  malla(new THREE.BoxGeometry(.5, .32, .5), metal, torre, 0, HT + .12);
  malla(new THREE.BoxGeometry(.52, .08, .52), oscuro, torre, 0, HT + .02);
  malla(new THREE.ConeGeometry(.42, .22, 4), oscuro, torre, 0, HT + .39).rotation.y = Math.PI / 4;
  // --- turbinas eólicas del perímetro (el rotor mira hacia afuera); salen de su silo (una boca oscura en la arena)
  const turbinas = [], geoSilo = new THREE.CircleGeometry(.22, 16); geoSilo.rotateX(-Math.PI / 2);
  const geoPo = new THREE.CylinderGeometry(.035, .05, 1.7, 6), geoNa = new THREE.BoxGeometry(.26, .11, .11);
  const geoPa = new THREE.BoxGeometry(.03, .72, .06); geoPa.translate(0, .38, 0);
  for (const rb of (c.turbinas || [30, 62, 150, 168, 252, 322])) {
    const [x, z] = rumboT8(rb).map(q => q * rT), q = new THREE.Group(); q.position.set(x, 0, z); base.add(q);
    const silo = new THREE.Mesh(geoSilo, negro.clone()); silo.material.transparent = true; silo.material.opacity = 0;
    silo.material.depthWrite = false; silo.position.set(x, .045, z); silo.renderOrder = 3; base.add(silo);
    malla(geoPo, blanco, q, 0, .85);
    const na = new THREE.Group(); na.position.y = 1.72; na.rotation.y = giroT8(...rumboT8(rb)); q.add(na);
    malla(geoNa, blanco, na, .02);
    const rotor = new THREE.Group(); rotor.position.x = .16; na.add(rotor);
    for (let k = 0; k < 3; k++) malla(geoPa, blanco, rotor).rotation.x = k * 2.094;
    turbinas.push({ q, silo, rotor, fase: r() * 6.28, sale: turbinas.length * .07 });
  }
  // --- puestos: waypoint del Pip-Boy (anillo de trazos + punto) en el suelo bajo cada dirigible
  const cvP = document.createElement('canvas'); cvP.width = cvP.height = 128;
  const gp = cvP.getContext('2d'); gp.strokeStyle = '#fff'; gp.fillStyle = '#fff'; gp.lineWidth = 7;
  for (let k = 0; k < 12; k++) { gp.beginPath(); gp.arc(64, 64, 54, k * Math.PI / 6 + .08, (k + .62) * Math.PI / 6); gp.stroke(); }
  gp.beginPath(); gp.arc(64, 64, 7, 0, Math.PI * 2); gp.fill();
  const texP = new THREE.CanvasTexture(cvP);
  const puestos = (c.puestos || []).map(p => {
    const rp = p.r ?? 4.8, [x, z] = rumboT8(p.rumbo).map(q => q * rp), tam = p.tam || 1.3;
    const geo = new THREE.PlaneGeometry(tam, tam); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: texP, color: gris.clone(), transparent: true, opacity: .3,
      depthWrite: false, blending: THREE.AdditiveBlending }));
    m.position.set(x, .06, z); m.renderOrder = 3; base.add(m);
    if (p.ancla) anclasDef[p.ancla] = () => base.localToWorld(new THREE.Vector3(x, p.alto ?? .6, z));
    return Object.assign({}, p, { m, fase: r() * 6.28 });
  });
  if (c.ancla) anclasDef[c.ancla] = () => new THREE.Vector3(cx, .6, cz);
  const [a0, a1] = c.alarma || [1e9, 1e9];
  const luz = new THREE.PointLight(acero, 0, 16, 1.4); luz.position.set(cx, 3, cz); scene.add(luz);
  actualizables.push(t => {
    const k = suave5((t - t0 - .2) / Math.max(dur - .2, .1)), tiembla = k > 0 && k < 1 ? .02 * Math.sin(t * 61) : 0;
    hang.position.y = -.6 * (1 - k) + tiembla; hang.visible = k > 0;
    torre.position.y = -2.75 * (1 - k) + tiembla; torre.visible = k > 0;
    const kd = suave((t - t0) / (dur * .8));
    duna.scale.set(1.25 + .45 * kd, Math.max(.78 * (1 - kd), .012), 2.05 + .5 * kd); duna.visible = kd < .995;
    for (const q of turbinas) {                     // sube del silo en .55 s y luego arranca (sin giro mientras sube)
      const ks = suave5((t - t0 - q.sale) / .55), T = Math.max(0, t - t0 - q.sale - .45);
      q.q.position.y = -2.7 * (1 - ks); q.q.visible = ks > 0;
      q.silo.material.opacity = .85 * Math.min(1, Math.max(0, (t - t0 - q.sale + .1) / .15));
      q.rotor.rotation.x = q.fase + 8 * (T - .5 * (1 - Math.exp(-T / .5)));
    }
    const alarma = t >= a0 && t < a1, parp = alarma ? .55 + .45 * Math.sin((t - a0) * 19) : 1;
    const kp = clamp((t - t0 + .25) / .2);          // la punta del cohete: se enciende un instante antes (la consola)
    punta.material.color.copy(alarma ? rojo : acero);
    punta.material.opacity = alarma ? parp : kp * (.8 + .2 * Math.sin(t * 6));
    punta.scale.setScalar(.55 + (kp > 0 && kp < 1 ? .5 * Math.sin(Math.PI * kp) : 0));
    let n = 0;
    for (const p of puestos) {
      const on = typeof p.t === 'number' && t >= p.t;
      let col = gris, op = .3, esc = 1;
      if (on) {
        n++; const x = (t - p.t) / .4;
        col = alarma ? rojo : acero; op = alarma ? parp : .8 + .2 * Math.sin(t * 4.5 + p.fase);
        esc = 1 + (x < 1 ? .9 * (1 - suave(x)) : 0);
      } else if (typeof c.vacio === 'number' && t >= c.vacio && t < c.vacio + 1.1) {
        op = .3 + .4 * Math.max(0, Math.sin((t - c.vacio) / 1.1 * Math.PI * 4));
      }
      p.m.material.color.copy(col); p.m.material.opacity = op; p.m.scale.setScalar(esc);
      p.m.rotation.y = (on ? .6 : .12) * t + p.fase;
    }
    luz.color.copy(alarma ? rojo : acero);
    luz.intensity = alarma ? 26 * parp : Math.min(n, 4) * 2.2;
  });
}

// DIRIGIBLE: aeronave de la Hermandad clase Prydwen hecha a mano, sin emblemas ni letras inventadas (globo rígido con
// costillas y paneles, góndola de mando con ventanas, 4 motores de hélice, 4 timones de cola y luces de posición ACERO).
// Llega en arco desde `de` hasta `a` (su centro) frenando, y queda en el aire con la proa hacia `mira` [u, v]
// (todos miran al centro de la base = la reunión), meciéndose. `alarma` [a, b]: las luces laten en `colorAlarma`.
// `proa` {t, rumbo (90), dur (1.6), deriva [du, dv], sube (.3)}: gira la proa hacia `rumbo` mientras deriva.
// `cae` {t, suelo, a [u, v], humo (s, 6)}: en `t` recibe el golpe (sacudida, se apagan las luces), cae de morro y de lado
// dejando estela de humo y toca el suelo en `a` en `suelo`: queda aplastado con fuego y una columna de humo `humo` s.
// `fantasma`: solo el contorno en alambre gris que parpadea (el sitio vacío), sin luces ni sombra; con su `op`.
// Proyecta su sombra REAL (castShadow; la isla la recibe), que se aleja y crece con la altura. Se registra en
// window._dirigiblesT8[id] para la capa `fuego_t8`. c: id, de [u, v, dy], a [u, v, dy], mira [u, v], t0, dur (2.6; 0 = ya
// está), curva (1.5), largo (2.4), color ('#7f8d95'), luz ('#9fd0ff'), alarma, colorAlarma ('#ff3a2a'), proa, cae, fantasma,
// op, ancla, semilla
function capaDirigibleT8(c) {
  const reg = (window._dirigiblesT8 = window._dirigiblesT8 || {});
  const r = rnd(c.semilla || 7), L = c.largo || 2.4, esc = L / 2.4, t0 = c.t0 ?? 0, dur = c.dur ?? 2.6;
  const V3 = p => new THREE.Vector3((p[0] - .5) * MAPA, p[2] ?? 0, (p[1] - .5) * D);
  const A = V3(c.a), B0 = V3(c.de || c.a), Mi = c.mira ? V3([c.mira[0], c.mira[1], 0]) : null;
  const din = Mi ? new THREE.Vector3(Mi.x - A.x, 0, Mi.z - A.z).normalize() : new THREE.Vector3(1, 0, 0);
  const giro0 = giroT8(din.x, din.z);
  // trayectoria de llegada: Bézier cúbica que entra a su puesto con la proa ya hacia `mira`
  const kk = .5 * Math.hypot(A.x - B0.x, A.z - B0.z);
  const P2 = A.clone().addScaledVector(din, -kk); P2.y = A.y + .25;
  const P1 = B0.clone().lerp(P2, .35).add(new THREE.Vector3(-din.z, 0, din.x).multiplyScalar(c.curva ?? 1.5)); P1.y = B0.y;
  const bez = s => { const u = 1 - s; return B0.clone().multiplyScalar(u * u * u).addScaledVector(P1, 3 * u * u * s)
    .addScaledVector(P2, 3 * u * s * s).addScaledVector(A, s * s * s); };
  const dbez = s => { const u = 1 - s; return P1.clone().sub(B0).multiplyScalar(3 * u * u).addScaledVector(P2.clone().sub(P1), 6 * u * s)
    .addScaledVector(A.clone().sub(P2), 3 * s * s); };
  // ---------------------------------------------------------------- el modelo (proa en +X)
  const g = new THREE.Group(); g.rotation.order = 'YZX'; scene.add(g);
  const cuerpo = new THREE.Group(); cuerpo.scale.setScalar(esc); g.add(cuerpo);
  const fantasma = !!c.fantasma;
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128;
  const gx = cv.getContext('2d'); gx.fillStyle = c.color || '#7f8d95'; gx.fillRect(0, 0, 256, 128);
  for (let y = 0; y < 128; y += 9) { gx.fillStyle = 'rgba(16,22,26,.45)'; gx.fillRect(0, y, 256, 2); }       // costillas
  for (let x = 0; x < 256; x += 32) { gx.fillStyle = 'rgba(220,235,245,.13)'; gx.fillRect(x, 0, 2, 128); } // paneles
  for (let i = 0; i < 40; i++) { gx.fillStyle = `rgba(${r() < .5 ? '30,36,40' : '200,214,222'},${.05 + r() * .08})`;
    gx.fillRect(r() * 256, r() * 128, 8 + r() * 26, 4 + r() * 8); }                                       // remiendos
  const texC = new THREE.CanvasTexture(cv); texC.colorSpace = THREE.SRGBColorSpace;
  const alambre = new THREE.MeshBasicMaterial({ color: '#9fb0a4', wireframe: true, transparent: true, opacity: 0, depthWrite: false });
  const mats = fantasma ? { casco: alambre, metal: alambre, oscuro: alambre, vidrio: alambre } : {
    casco: new THREE.MeshStandardMaterial({ map: texC, roughness: .55, metalness: .35 }),
    metal: new THREE.MeshStandardMaterial({ color: '#5d6a70', roughness: .45, metalness: .6 }),
    oscuro: new THREE.MeshStandardMaterial({ color: '#232b2f', roughness: .7, metalness: .3 }),
    vidrio: new THREE.MeshStandardMaterial({ color: '#0d1a22', emissive: new THREE.Color(c.luz || '#9fd0ff'), emissiveIntensity: .8 }) };
  const pon = (geo, mat, x = 0, y = 0, z = 0) => {
    const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = !fantasma; m.receiveShadow = !fantasma; cuerpo.add(m); return m; };
  const perfil = [];
  for (let i = 0; i <= 24; i++) {
    const s = i / 24, rr = .36 * Math.pow(Math.sin(Math.PI * s), .62) * (s < .5 ? .85 + .3 * s : 1);
    perfil.push(new THREE.Vector2(Math.max(rr, .002), -1.2 + 2.4 * s));                                 // de popa a proa
  }
  const geoC = new THREE.LatheGeometry(perfil, fantasma ? 14 : 28); geoC.rotateZ(-Math.PI / 2);
  pon(geoC, mats.casco);
  pon(new THREE.BoxGeometry(1.0, .16, .2), mats.metal, .12, -.42);                                    // góndola
  pon(new THREE.BoxGeometry(.3, .12, .21), mats.vidrio, .67, -.41);                                     // puente de mando
  pon(new THREE.BoxGeometry(.5, .05, .06), mats.oscuro, .1, -.35);                                      // quilla
  for (const [y, z, w, h, d] of [[.3, 0, .42, .34, .025], [-.3, 0, .42, .34, .025], [0, .3, .42, .025, .34], [0, -.3, .42, .025, .34]])
    pon(new THREE.BoxGeometry(w, h, d), mats.metal, -1.0, y, z);                                         // timones de cola
  const helices = [];
  const geoMo = new THREE.CylinderGeometry(.06, .07, .26, 10); geoMo.rotateZ(Math.PI / 2);
  const geoAs = new THREE.BoxGeometry(.04, .03, .14), geoHe = new THREE.BoxGeometry(.012, .22, .03);
  for (const [x, y, z] of [[.15, -.2, .42], [.15, -.2, -.42], [-.55, -.12, .4], [-.55, -.12, -.4]]) {
    pon(geoMo, mats.oscuro, x, y, z); pon(geoAs, mats.metal, x, y + .02, z * .78);
    const h = new THREE.Group(); h.position.set(x - .15, y, z); cuerpo.add(h);
    for (let k = 0; k < 2; k++) { const m = new THREE.Mesh(geoHe, mats.metal); m.rotation.x = k * Math.PI / 2; h.add(m); }
    helices.push(h);
  }
  // luces de posición (sprites aditivos): proa, popa, lomo y góndola
  const luces = [];
  if (!fantasma) {
    const texL = texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)');
    for (const [x, y, z, s] of [[1.2, 0, 0, .55], [-1.16, .02, 0, .4], [0, .37, 0, .4], [.82, -.42, 0, .35], [-.3, -.46, 0, .3]]) {
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: texL, color: new THREE.Color(c.luz || '#9fd0ff'), blending: THREE.AdditiveBlending,
        depthWrite: false, transparent: true }));
      sp.position.set(x, y, z); sp.scale.setScalar(s); cuerpo.add(sp); luces.push({ sp, s, f: r() * 6.28 });
    }
  }
  // humo (estela de la caída y columna después del choque) y fuego en el suelo
  const humo = [], fuego = [];
  const ca = c.cae, pr = c.proa, fase = r() * 6.28;
  let luzF = null;
  // ---------------------------------------------------------------- la pose en el instante t (pura: no depende del orden de los cuadros)
  const quieto = t => {
    const p = A.clone(); let giro = giro0;
    if (pr && t > pr.t) {
      const s = suave((t - pr.t) / (pr.dur || 1.6)), [sx, sz] = rumboT8(pr.rumbo ?? 90);
      let d = giroT8(sx, sz) - giro0; d = Math.atan2(Math.sin(d), Math.cos(d));
      giro = giro0 + d * s;
      if (pr.deriva) { p.x += pr.deriva[0] * MAPA * s; p.z += pr.deriva[1] * D * s; }
      p.y += (pr.sube ?? .3) * s;
    }
    return { p, giro };
  };
  const pose = t => {
    let p, giro, cab = 0, bal = 0, luz = 1, aplasta = 0, vis = t >= t0;
    if (dur > 0 && t < t0 + dur) {
      const s = 1 - Math.pow(1 - clamp((t - t0) / dur), 3), d = dbez(s);
      p = bez(s); giro = giroT8(d.x, d.z);
      cab = clamp(Math.atan2(d.y, Math.hypot(d.x, d.z)), -.12, .12);
      bal = -.1 * Math.sin(Math.PI * s) * Math.sign(c.curva ?? 1.5);
    } else {
      const q = quieto(t); p = q.p; giro = q.giro;
      p.y += .06 * Math.sin(t * 1.3 + fase); bal = .025 * Math.sin(t * .9 + fase); cab = .015 * Math.sin(t * .7 + fase);
    }
    if (ca && t > ca.t) {
      const q = quieto(ca.t), x = t - ca.t, tc = ca.t + .15, s = clamp((t - tc) / Math.max(ca.suelo - tc, .1));
      const C = V3([ca.a[0], ca.a[1], .28]), sh = x < .35 ? .12 * Math.sin(x * 70) * (1 - x / .35) : 0, kh = suave(s);
      p = new THREE.Vector3(q.p.x + (C.x - q.p.x) * kh, q.p.y + (C.y - q.p.y) * s * s, q.p.z + (C.z - q.p.z) * kh);
      p.y += sh * .5; giro = q.giro + .35 * kh; cab = -.5 * kh; bal = .32 * kh + sh;
      luz = 1 - clamp((x - .25) / .2); aplasta = clamp((t - ca.suelo) / .25);
    }
    return { p, giro, cab, bal, luz, aplasta, vis };
  };
  if (ca) {                                    // partículas fijas (cuándo y dónde nacen), calculadas con pose(): deterministas
    const texH = texturaRadial('rgba(52,66,56,1)', 'rgba(52,66,56,0)'), texF = texturaRadial('rgba(255,190,90,1)', 'rgba(255,90,20,0)');
    const nace = (tb, pos, vida, tam, sube, op) => {
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: texH, transparent: true, depthWrite: false, opacity: 0 }));
      sp.visible = false; scene.add(sp); humo.push({ sp, tb, pos, vida, tam, sube, op, dx: (r() - .5) * .5, dz: (r() - .5) * .5 });
    };
    for (let tb = ca.t + .1; tb < ca.suelo; tb += .045) { const q = pose(tb); nace(tb, q.p.clone(), 1.8, .5, .5, .75); }
    const C = V3([ca.a[0], ca.a[1], .2]), hasta = ca.suelo + (ca.humo ?? 6);
    for (let tb = ca.suelo; tb < hasta; tb += .07) nace(tb, C.clone().add(new THREE.Vector3((r() - .5) * .9, 0, (r() - .5) * .5)), 3.2, .8, 1.7, .8);
    for (let i = 0; i < 9; i++) {
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: texF, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false }));
      sp.visible = false; scene.add(sp); fuego.push({ sp, x: (r() - .5) * 1.4 * esc, z: (r() - .5) * .6 * esc, f: r() * 6.28, s: .5 + r() * .5 });
    }
    luzF = new THREE.PointLight('#ff8a3a', 0, 10, 1.5); scene.add(luzF);
  }
  const anc = new THREE.Vector3();
  if (c.ancla) anclasDef[c.ancla] = () => (g.visible ? g.position.clone().add(new THREE.Vector3(0, .6 * esc, 0)) : null);
  // `fuego_t8` pregunta en el MISMO cuadro, después de que este dirigible se movió: se refresca la matriz antes de medir
  // (si no, con un cuadro suelto de render.py --cuadros, la trazadora saldría de la pose del cuadro anterior)
  reg[c.id || ('d' + Object.keys(reg).length)] = {
    vivo: () => g.visible && !fantasma,
    canon: () => { g.updateMatrixWorld(true); return cuerpo.localToWorld(anc.set(.55, -.52, 0).clone()); },
    blanco: (s = 0) => { g.updateMatrixWorld(true);
      return cuerpo.localToWorld(anc.set(-.6 + 1.2 * ((s * 7.31) % 1), (((s * 3.17) % 1) - .5) * .4, 0).clone()); } };
  const [a0, a1] = c.alarma || [1e9, 1e9];
  actualizables.push(t => {
    const q = pose(t), opF = claves(c.op, t, 1);
    g.visible = q.vis && (!fantasma || opF > .01);
    if (g.visible) {
      g.position.copy(q.p); g.rotation.set(q.bal, q.giro, q.cab);
      cuerpo.scale.set(esc, esc * (1 - .3 * q.aplasta), esc);
      if (fantasma) alambre.opacity = opF * (.7 + .3 * Math.sin(t * 13)) * (t - t0 < .35 ? (Math.sin((t - t0) * 60) > 0 ? 1 : .2) : 1);
      const vel = q.luz * (12 + 4 * Math.sin(fase));
      for (const h of helices) h.rotation.x = vel * t;
      const alarma = t >= a0 && t < a1, parp = .5 + .5 * Math.sin((t - a0) * 17);
      for (const l of luces) {
        l.sp.material.color.set(alarma ? (c.colorAlarma || '#ff3a2a') : (c.luz || '#9fd0ff'));
        l.sp.material.opacity = q.luz * (alarma ? parp : .75 + .25 * Math.sin(t * 3 + l.f));
        l.sp.visible = l.sp.material.opacity > .01;
      }
    }
    for (const h of humo) {
      const a = t - h.tb, vis = a > 0 && a < h.vida;
      h.sp.visible = vis; if (!vis) continue;
      const k = a / h.vida;
      h.sp.position.set(h.pos.x + h.dx * a + .35 * a, h.pos.y + h.sube * a * (1 - .25 * k), h.pos.z + h.dz * a);
      h.sp.scale.setScalar((h.tam + 1.6 * k) * esc);
      h.sp.material.opacity = h.op * Math.min(1, a / .15) * (1 - k);
    }
    if (ca) {
      const kf = t > ca.suelo ? Math.min(1, (t - ca.suelo) / .2) : 0, C = V3([ca.a[0], ca.a[1], .3]);
      for (const f of fuego) {
        f.sp.visible = kf > 0; if (!kf) continue;
        const parp = .65 + .35 * Math.sin(t * 17 + f.f) * Math.sin(t * 7.3 + f.f * 2);
        f.sp.position.set(C.x + f.x, C.y + .15 + .2 * Math.sin(t * 5 + f.f), C.z + f.z);
        f.sp.scale.setScalar(f.s * (1.2 + .4 * parp) * esc * (1 + 1.5 * Math.max(0, 1 - (t - ca.suelo) / .4)));
        f.sp.material.opacity = kf * parp;
      }
      luzF.position.set(C.x, 1.2, C.z);
      luzF.intensity = t > ca.suelo ? 18 * (.7 + .3 * Math.sin(t * 13)) : (t > ca.t && t < ca.t + .4 ? 30 * (1 - (t - ca.t) / .4) : 0);
      if (t > ca.t && t < ca.suelo) luzF.position.copy(g.position);
    }
  });
}

// FUEGO (T8): trazadoras entre dirigibles registrados por `dirigible_t8` (mismo color = fuego DENTRO de la Hermandad).
// Cada disparo [de, a, t]: fogonazo en el cañón de `de`, una trazadora (barra luminosa aditiva) que vuela `vuela` s hasta un
// punto del casco de `a` (lo sigue aunque se mueva) y un impacto con chispas. c: disparos [[de, a, t], ...], t0 (nada antes),
// vuela (.3), color ('#bfe4ff'), largo (.9), golpe ('#ffd27a'), op (claves)
function capaFuegoT8(c) {
  const reg = (window._dirigiblesT8 = window._dirigiblesT8 || {});
  const vuela = c.vuela || .3, largo = c.largo || .9, col = c.color || '#bfe4ff';
  const texB = texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)');
  const geoT = new THREE.CylinderGeometry(.04, .04, 1, 6); geoT.rotateZ(Math.PI / 2);         // eje X
  const tiros = (c.disparos || []).map(([de, a, t], i) => {
    const barra = new THREE.Mesh(geoT, new THREE.MeshBasicMaterial({ color: col, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texB, color: new THREE.Color(col), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    const boca = new THREE.Sprite(new THREE.SpriteMaterial({ map: texB, color: new THREE.Color('#ffffff'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    const golpe = new THREE.Sprite(new THREE.SpriteMaterial({ map: texB, color: new THREE.Color(c.golpe || '#ffd27a'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    for (const o of [barra, halo, boca, golpe]) { o.visible = false; o.renderOrder = 8; scene.add(o); }
    return { de, a, t, s: (i * .618) % 1, barra, halo, boca, golpe };
  });
  const dir = new THREE.Vector3(), X = new THREE.Vector3(1, 0, 0), t0 = c.t0 ?? -1e9;
  actualizables.push(t => {
    const op = t < t0 ? 0 : claves(c.op, t, 1);
    for (const q of tiros) {
      const S = reg[q.de], Tg = reg[q.a], x = (t - q.t) / vuela;
      q.barra.visible = q.halo.visible = q.boca.visible = q.golpe.visible = false;
      if (!S || !Tg || x < 0 || x > 1 + .3 / vuela || op < .01) continue;
      const P0 = S.canon(), P1 = Tg.blanco(q.s);
      if (x <= 1) {
        dir.subVectors(P1, P0); const Lt = dir.length(); dir.normalize();
        const cab = P0.clone().addScaledVector(dir, Lt * x), cola = P0.clone().addScaledVector(dir, Math.max(0, Lt * x - largo));
        q.barra.position.copy(cab).add(cola).multiplyScalar(.5); q.barra.scale.set(Math.max(cab.distanceTo(cola), .05), 1, 1);
        q.barra.quaternion.setFromUnitVectors(X, dir); q.barra.material.opacity = op; q.barra.visible = true;
        q.halo.position.copy(cab); q.halo.scale.setScalar(.55); q.halo.material.opacity = .8 * op; q.halo.visible = true;
        if (x < .25) { q.boca.position.copy(P0); q.boca.scale.setScalar(.7 * (1 - x / .25) + .2); q.boca.material.opacity = op; q.boca.visible = true; }
      } else {
        const y = (t - q.t - vuela) / .3;
        q.golpe.position.copy(P1); q.golpe.scale.setScalar(.4 + 1.1 * Math.sin(Math.PI * Math.min(y, 1)));
        q.golpe.material.opacity = op * (1 - y); q.golpe.visible = true;
      }
    }
  });
}

// ====== _demo_atlas_poniente (diseñado el 3-dic, integrado el 4-dic): capas nuevas del kit · campos_quemados_b, destello_b, remolino_pon_d, vetas_oro_e1, chispas_e1, compuerta_e2, sillares_calb, exodo_calb, carta_cae_f, factura_rollo_f
// DÓNDE: las dos funciones van en nucleo/atlas3d/atlas.js ANTES de la línea `(async () => {` (después de capaFuegoT8).
// Las dos líneas de REGISTRO (al final de este bloque) van en el despacho de capas, justo después de
//       else if (c.tipo === 'ojivas_t11') capaOjivasT11(c);
// Probado con una copia (atlas/_dirigir/B_granjas/atlas_prueba.mjs): node --check OK; chequeo 0 ERROR / 0 AVISO.

// ====== _demo_atlas_poniente B_granjas (diseñado el 3-dic): capas nuevas del kit (solo se añaden; no cambian nada de arriba)
// campos_quemados_b · destello_b
// ------------------------------------------------------------------ CAMPOS QUEMADOS (3-dic-2026, _demo_atlas_poniente
// B_granjas: «La Hermandad quemó los campos y saló la tierra para que nada volviera a crecer»). Sobre el rayado REAL de
// cada campo del mapa M (polígono medido en el mapa de la zona): un frente de fuego irregular avanza desde `ini` y deja
// detrás tierra calcinada (velo oscuro que DEJA VER el rayado original: nunca opaco), grietas de brasa que se enfrían,
// humo que sube y, al final, la COSTRA DE SAL: motas blancas que se extienden desde el mismo punto. El estado del campo
// cambia en su sitio: oro → negro → blanco muerto. Plano a la altura del suelo del centro del campo (sube con la losa:
// el polígono tiene que caer ENTERO dentro de la losa; tomas.py lo recorta). No tapa letras: solo pinta dentro del campo.
// c: campos [{poligono [[u, v]…], ini [u, v], retraso (s)}], t0, dur (1.5: el frente cruza el campo), brasas (1.8: vida
//    de la brasa en s), sal (s desde t0 en que entra la sal; dur + .4), salDur (1.0), humo (14 bocanadas por campo),
//    humoVida (2.6), color ('#2a1f19': calcinado), colorBrasa ('#ff6a1a'), colorSal ('#f3efe6'), velo (.62: opacidad
//    máxima del calcinado), op (claves), dy (.1), semilla (5), ancla (encima del centro del primer campo)
function capaCamposQuemadosB(c) {
  const dur = c.dur || 1.5, vidaB = c.brasas || 1.8, tSal = c.sal ?? dur + .4, salDur = c.salDur || 1, velo = c.velo ?? .62;
  const dy = c.dy ?? .1, sem = c.semilla || 5, r = rnd(sem), t0 = c.t0 || 0, nHumo = c.humo ?? 14, vidaH = c.humoVida || 2.6;
  const cC = _col(c.color, '#2a1f19'), cB = _col(c.colorBrasa, '#ff6a1a'), cS = _col(c.colorSal, '#f3efe6');
  const texHumo = texturaRadial('rgba(150,140,130,.85)', 'rgba(110,100,92,0)');
  const ruido = `float h21(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
    float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
      return mix(mix(h21(i), h21(i + vec2(1., 0.)), f.x), mix(h21(i + vec2(0., 1.)), h21(i + vec2(1., 1.)), f.x), f.y); }
    float fbm(vec2 p){ return .55 * vn(p) + .3 * vn(p * 2.03 + 7.1) + .15 * vn(p * 4.1 + 3.7); }`;
  const comun = `varying vec2 vP; uniform sampler2D uMask; uniform vec2 uTam, uIni;
    uniform float uDmax, uEdad, uDur, uVidaB, uSal, uOp, uVelo, uSem; uniform vec3 uC, uB, uS;
    ${ruido}
    float M(){ return texture2D(uMask, vec2(vP.x / uTam.x, 1. - vP.y / uTam.y)).r; }
    float dist(){ return length(vP - uIni) + (fbm(vP * .55 + uSem) - .5) * 3.2; }`;
  // vP = (este, sur) en unidades del mundo desde la esquina noroeste del campo (uv.y = 0 es el sur del plano)
  const vs = 'varying vec2 vP; uniform vec2 uTam; void main(){ vP = vec2(uv.x, 1. - uv.y) * uTam; ' +
             'gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }';
  const fsCal = `${comun}
    void main(){
      float m = M(); if (m < .01 || uEdad < 0.) discard;
      float d = dist(), R = uDmax * clamp(uEdad / uDur, 0., 1.);
      float q = 1. - smoothstep(R - 1.4, R, d);                               // ya pasó el frente
      float n = fbm(vP * 1.7 + uSem * 1.3);
      gl_FragColor = vec4(uC * (.75 + .5 * n), clamp(q * uVelo * (.85 + .3 * n), 0., 1.) * m * uOp);
      #include <colorspace_fragment>
    }`;
  const fsBrasa = `${comun}
    void main(){
      float m = M(); if (m < .01 || uEdad < 0.) discard;
      float d = dist(), R = uDmax * clamp(uEdad / uDur, 0., 1.);
      float e = (d - R) / .8, fr = exp(-e * e) * (1. - smoothstep(uDur, uDur + .5, uEdad));   // el frente encendido
      float edad = uEdad - uDur * clamp(d / uDmax, 0., 1.);                   // s desde que el frente pasó por aquí
      float g = abs(fbm(vP * 1.25 + uSem * .7) - .5);
      float br = (1. - smoothstep(.012, .05, g)) * step(0., edad) * exp(-max(edad, 0.) / uVidaB) * (1. - .6 * uSal);
      float k = (fr * 1.3 + br * (.85 + .25 * sin(uEdad * 9. + vP.x * 3.))) * m * uOp;
      gl_FragColor = vec4(mix(uB, vec3(1., .86, .5), clamp(fr, 0., 1.) * .6), clamp(k, 0., 1.));
      #include <colorspace_fragment>
    }`;
  const fsSal = `${comun}
    void main(){
      float m = M(); if (m < .01 || uSal <= 0.) discard;
      float d = dist(), Rs = uDmax * uSal;
      float fr = 1. - smoothstep(Rs - 1.6, Rs, d);                            // la sal se extiende desde el mismo punto
      float mota = vn(vP * 9. + uSem * 2.1), th = mix(.92, .55, uSal);                  // grano fino: costra, no manchas
      float a = (smoothstep(th, th + .14, mota) * .55 + .32 * uSal) * fr;
      gl_FragColor = vec4(uS * (.92 + .08 * mota), clamp(a, 0., 1.) * m * uOp);
      #include <colorspace_fragment>
    }`;
  const campos = (c.campos || []).map((f, j) => {
    const pol = f.poligono;
    const [u0, v0, u1, v1] = pol.reduce((b, [u, v]) => [Math.min(b[0], u), Math.min(b[1], v), Math.max(b[2], u), Math.max(b[3], v)], [1, 1, 0, 0]);
    const Wd = Math.max((u1 - u0) * MAPA, .1), Hd = Math.max((v1 - v0) * D, .1);
    const cv = document.createElement('canvas'); cv.width = 256; cv.height = Math.max(32, Math.round(256 * Hd / Wd));
    const g = cv.getContext('2d'); g.filter = 'blur(1.5px)'; g.fillStyle = '#fff'; g.beginPath();   // fila 0 = v0 (norte)
    pol.forEach(([u, v], i) => { const x = (u - u0) / (u1 - u0) * cv.width, y = (v - v0) / (v1 - v0) * cv.height; i ? g.lineTo(x, y) : g.moveTo(x, y); });
    g.closePath(); g.fill();
    const ini = f.ini || [(u0 + u1) / 2, (v0 + v1) / 2];
    const iP = new THREE.Vector2((ini[0] - u0) * MAPA, (ini[1] - v0) * D);
    const dMax = Math.max(...[[0, 0], [Wd, 0], [0, Hd], [Wd, Hd]].map(([x, z]) => Math.hypot(x - iP.x, z - iP.y))) * 1.08 + 1.6;
    const U = { uMask: { value: new THREE.CanvasTexture(cv) }, uTam: { value: new THREE.Vector2(Wd, Hd) }, uIni: { value: iP },
                uDmax: { value: dMax }, uEdad: { value: -1 }, uDur: { value: dur }, uVidaB: { value: vidaB }, uSal: { value: 0 },
                uOp: { value: 1 }, uVelo: { value: velo }, uSem: { value: r() * 50 }, uC: { value: cC }, uB: { value: cB }, uS: { value: cS } };
    const geo = new THREE.PlaneGeometry(Wd, Hd); geo.rotateX(-Math.PI / 2);
    const capa = (fs, orden, suma) => {
      const m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: U, vertexShader: vs, fragmentShader: fs, transparent: true,
        depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, blending: suma ? THREE.AdditiveBlending : THREE.NormalBlending }));
      m.renderOrder = orden; m.frustumCulled = false; m.visible = false; scene.add(m); return m;
    };
    const mallas = [capa(fsCal, 4, false), capa(fsSal, 5, false), capa(fsBrasa, 6, true)];
    const cx = ((u0 + u1) / 2 - .5) * MAPA, cz = ((v0 + v1) / 2 - .5) * D;
    const cu = pol.reduce((s, p) => s + p[0], 0) / pol.length, cvv = pol.reduce((s, p) => s + p[1], 0) / pol.length;
    // humo: bocanadas desde puntos DENTRO del campo, cada una nace poco después de que el frente pase por su sitio
    const humo = [];
    for (let i = 0, intentos = 0; i < nHumo && intentos < 400; intentos++) {
      const u = u0 + r() * (u1 - u0), v = v0 + r() * (v1 - v0);
      if (!dentro(pol, u, v)) continue;
      const paso = dur * clamp(Math.hypot((u - ini[0]) * MAPA, (v - ini[1]) * D) / dMax);
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: texHumo, color: new THREE.Color('#3a332e'), transparent: true,
        depthWrite: false, opacity: 0 }));
      sp.renderOrder = 8; sp.visible = false; scene.add(sp);
      humo.push({ sp, u, v, nace: paso + .15 + r() * (vidaB + .8), deriva: .6 + r() * .8, f: r() * 6.28 }); i++;
    }
    return { mallas, U, ret: f.retraso || 0, cx, cz, cu, cv: cvv, humo, pol };
  });
  if (c.ancla && campos.length) anclasDef[c.ancla] = () => P(campos[0].cu, campos[0].cv, dy + 1.2);
  const gris = new THREE.Color(), oscuro = new THREE.Color('#2b2622'), claro = new THREE.Color('#9a928a');
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const k of campos) {
      const edad = t - t0 - k.ret, vis = edad >= -.01 && op > .01;
      k.mallas.forEach(m => { m.visible = vis; });
      if (!vis) { k.humo.forEach(h => { h.sp.visible = false; }); continue; }
      const y = suelo(k.cu, k.cv) + dy;
      k.mallas.forEach(m => m.position.set(k.cx, y, k.cz));
      k.U.uEdad.value = edad; k.U.uOp.value = op; k.U.uSal.value = suave((edad - tSal) / salDur);
      for (const h of k.humo) {
        const a = (edad - h.nace) / vidaH;
        h.sp.visible = a > 0 && a < 1; if (!h.sp.visible) continue;
        const p = P(h.u, h.v, dy);
        h.sp.position.set(p.x + a * h.deriva, y + .3 + a * 3.2 + .1 * Math.sin(t * 2 + h.f), p.z - a * .35);
        h.sp.scale.setScalar(.8 + 2.6 * a);
        h.sp.material.color.copy(gris.copy(oscuro).lerp(claro, a));
        h.sp.material.opacity = .5 * Math.sin(Math.PI * a) * (1 - .3 * a) * op;
      }
    }
  });
}

// ------------------------------------------------------------------ DESTELLO (3-dic-2026, _demo_atlas_poniente B_granjas:
// «dejaron atrás el reloj de bolsillo»): el brillo con que el juego marca un OBJETO DE MISIÓN que se puede recoger
// (estrella de cuatro puntas que late y chispas doradas que suben), puesto donde está el objeto de verdad (el ropero de
// los Cejade, dentro de su casa). `sobre` (true por defecto) = se ve a través del tejado (sin prueba de profundidad).
// u, v, dy (.6), alto (.9: la estrella), n (7 chispas), color ('#ffd76a'), t0, t1 (se encoge en .3 s), op (claves),
// sobre, semilla (3), ancla (encima de la estrella)
function capaDestelloB(c) {
  const alto = c.alto || .9, n = c.n ?? 7, col = _col(c.color, '#ffd76a'), sobre = c.sobre !== false, r = rnd(c.semilla || 3);
  const cv = document.createElement('canvas'); cv.width = cv.height = 128;
  const g = cv.getContext('2d'), gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.16, 'rgba(255,255,255,.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  g.fillStyle = 'rgba(255,255,255,.95)'; g.beginPath();                    // estrella de cuatro puntas
  g.moveTo(64, 0); g.lineTo(69, 59); g.lineTo(128, 64); g.lineTo(69, 69); g.lineTo(64, 128); g.lineTo(59, 69); g.lineTo(0, 64); g.lineTo(59, 59);
  g.closePath(); g.fill();
  const tex = new THREE.CanvasTexture(cv);
  const hazSprite = () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, color: col, transparent: true, depthWrite: false,
    depthTest: !sobre, blending: THREE.AdditiveBlending, opacity: 0 })); s.renderOrder = 11; s.visible = false; scene.add(s); return s; };
  const estrella = hazSprite(), chispas = [];
  for (let i = 0; i < n; i++) chispas.push({ s: hazSprite(), f: r(), ang: r() * 6.28, rad: .25 + r() * .3 });
  if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, (c.dy ?? .6) + alto * .9);
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9;
  actualizables.push(t => {
    const k = rebote((t - t0) / .5) * (1 - suave((t - (t1 - .3)) / .3)) * claves(c.op, t, 1), vis = t >= t0 && t <= t1 && k > .01;
    estrella.visible = vis; chispas.forEach(q => { q.s.visible = vis; });
    if (!vis) return;
    const p = P(c.u, c.v, c.dy ?? .6);
    estrella.position.copy(p); estrella.scale.setScalar(alto * Math.max(k, 1e-3) * (1 + .22 * Math.sin(t * 7)));
    estrella.material.rotation = (t - t0) * .8; estrella.material.opacity = Math.min(k, 1);
    for (const q of chispas) {
      const a = ((t - t0) / 1.3 + q.f) % 1, s = Math.sin(Math.PI * a);
      q.s.position.set(p.x + Math.cos(q.ang + a) * q.rad * alto, p.y + a * alto * 1.4, p.z + Math.sin(q.ang + a) * q.rad * alto);
      q.s.scale.setScalar(.28 * alto * Math.max(s, 1e-3)); q.s.material.opacity = Math.min(k, 1) * s;
    }
  });
}

// ---- REGISTRO (en el despacho, justo después de `      else if (c.tipo === 'ojivas_t11') capaOjivasT11(c);`):

// ====== _demo_atlas_poniente C_albaniles (diseñado el 3-dic): capas nuevas
// ------------------------------------------------------------------ SILLARES (C_albaniles, frases 7-8: «la Hermandad de los
// Albañiles la reconstruyó piedra por piedra… en los disturbios una piedra mató a la reina Tiffin Wrynn»)
// La MURALLA de una ciudad se levanta sillar a sillar sobre su losa. Primero el CORDEL del replanteo: estacas en cada
// vértice del eje y un hilo de tiza que se tiende de un extremo al otro (`abre`, en `trazaDur` s). Luego los sillares CAEN
// uno a uno: los `lentos` primeros al ritmo de la voz (separados `paso0` s, con un destello dorado al asentar) y el resto
// cada vez más deprisa hasta asentar el último en `t1`; hiladas a soga con la junta trabada (media pieza corrida) y, si
// `almenas`, un remate de un sillar sí y otro no. Cada sillar levanta su bocanada de polvo y BORRA el `hollin` que tenía
// más cerca (manchas de ceniza con brasa que salen en `hollin.aparece`: la ciudad arrasada sana piedra por piedra). Al
// asentar el último, una luz dorada recorre el muro (`brilloDur`). `tiembla` (claves de amplitud) sacude los sillares
// (el motín). `lanza` arranca el sillar del remate más cercano a `lanza.de`, lo tira en arco girando y cae en `lanza.a`
// con un destello rojo y polvo; ahí se queda tirado (la piedra que mató a la reina).
// c: muro [[u, v], …] (eje, de un extremo al otro; todo dentro de su losa), hiladas (3), largo (.6), alto (.32),
//    fondo (.42), junta (.06), almenas (true), color ('#cfc2a2'), color2 ('#9d8e70'), abre (s; sin abre no hay cordel),
//    trazaDur (1.2), colorTraza ('#fff0c0'), t0 (s: asienta el 1.er sillar), lentos (2), paso0 (.64), t1 (s: asienta el
//    último), caida (.42 s), altoCaida (4.5), brilloDur (.9), tiembla (claves), hollin {n (30), area [u0, v0, u1, v1],
//    radio (1.5), aparece (s), dur (.7)}, lanza {de [u, v], a [u, v], sale (s), llega (s), arco (3), color ('#ff3a22')},
//    op (claves), dy (claves), semilla, ancla (encima del centro del muro), anclaGolpe (donde cae la piedra lanzada).
// Tiempos LOCALES: t0, t1, abre, op y dy los pasa toma(); tiembla, hollin.aparece y lanza.sale/llega van con _lc().
function texturaBrasaCalb() {                    // anillo de brasa (aditivo) para el borde de las manchas de hollín
  const cv = document.createElement('canvas'); cv.width = cv.height = 128;
  const g = cv.getContext('2d'), gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  // 4-dic: brasas SUELTAS (puntos irregulares + resplandor tenue), no un anillo: el anillo nítido leía como interfaz
  gr.addColorStop(0, 'rgba(255,110,30,0)'); gr.addColorStop(.4, 'rgba(255,110,30,.10)'); gr.addColorStop(.75, 'rgba(255,120,40,.16)');
  gr.addColorStop(1, 'rgba(255,90,20,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  let sem = 7; const al = () => (sem = (sem * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 46; i++) {
    const ang = al() * 6.283, rr = 14 + al() * 44, x = 64 + Math.cos(ang) * rr, y = 64 + Math.sin(ang) * rr, ra = 1.5 + al() * 4;
    const gp = g.createRadialGradient(x, y, 0, x, y, ra);
    gp.addColorStop(0, `rgba(255,${170 + Math.round(al() * 60)},70,${(.55 + al() * .45).toFixed(2)})`); gp.addColorStop(1, 'rgba(255,90,20,0)');
    g.fillStyle = gp; g.fillRect(x - ra, y - ra, ra * 2, ra * 2);
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function capaSillaresCalb(c) {
  const r = rnd(c.semilla || 17);
  const largo = c.largo || .6, alto = c.alto || .32, fondo = c.fondo || .42, junta = c.junta ?? .06;
  const hiladas = c.hiladas || 3, paso = largo + junta, caida = c.caida || .42, altoCaida = c.altoCaida || 4.5;
  // eje del muro en unidades del mundo, con distancia acumulada
  const eje = c.muro.map(([u, v]) => [(u - .5) * MAPA, (v - .5) * D]);
  const acum = [0];
  for (let i = 1; i < eje.length; i++) acum.push(acum[i - 1] + Math.hypot(eje[i][0] - eje[i - 1][0], eje[i][1] - eje[i - 1][1]));
  const total = acum[acum.length - 1];
  const enEje = d => {                                 // (u, v) y rumbo (giro y de three) a la distancia d del eje
    d = clamp(d, 0, total); let i = 0;
    while (i < eje.length - 2 && acum[i + 1] < d) i++;
    const s = (d - acum[i]) / Math.max(acum[i + 1] - acum[i], 1e-6);
    const dx = eje[i + 1][0] - eje[i][0], dz = eje[i + 1][1] - eje[i][1];
    return { u: (eje[i][0] + dx * s) / MAPA + .5, v: (eje[i][1] + dz * s) / D + .5, rumbo: Math.atan2(-dz, dx) };
  };
  // sillares: hiladas a soga con la junta trabada; las impares van al revés (el albañil vuelve por el otro lado)
  const nH = Math.max(2, Math.floor((total + junta) / paso)), margen = (total - (nH * paso - junta)) / 2;
  const sill = [];
  const filas = hiladas + (c.almenas !== false ? 1 : 0);
  for (let h = 0; h < filas; h++) {
    const almena = h === hiladas, corre = h % 2 ? paso / 2 : 0, n = h % 2 ? nH - 1 : nH, fila = [];
    for (let k = 0; k < n; k++) {
      if (almena && k % 2) continue;
      const d = margen + corre + k * paso + largo / 2;
      fila.push({ h, d, ...enEje(d) });
    }
    if (h % 2) fila.reverse();
    sill.push(...fila);
  }
  // cuándo asienta cada sillar: los lentos al ritmo de la voz; los demás se aceleran hasta t1
  const N = sill.length, L = Math.min(c.lentos ?? 2, N), p0 = c.paso0 ?? .64, t0 = c.t0 ?? 0;
  const tL = t0 + Math.max(L - 1, 0) * p0, t1 = Math.max(c.t1 ?? tL + 3, tL + .2), M = N - L;
  sill.forEach((s, i) => { s.T = i < L ? t0 + i * p0 : tL + (t1 - tL) * Math.pow((i - L + 1) / Math.max(M, 1), .6); });
  // mallas
  const geo = new THREE.BoxGeometry(largo, alto, fondo);
  const cA = new THREE.Color(c.color || '#cfc2a2'), cB = new THREE.Color(c.color2 || '#9d8e70'), oro = new THREE.Color('#ffcf70');
  const nube = texturaNube((c.semilla || 17) + 3), colPolvo = new THREE.Color('#d9c7a3');
  for (const s of sill) {
    s.mat = new THREE.MeshStandardMaterial({ color: cA.clone().lerp(cB, r() * .8), roughness: .92, metalness: 0, emissive: oro.clone(),
                                             emissiveIntensity: 0, transparent: true, opacity: 0 });
    s.me = new THREE.Mesh(geo, s.mat); s.me.castShadow = true; s.me.receiveShadow = true; s.me.visible = false; scene.add(s.me);
    s.ladeo = (r() - .5) * .5; s.fase = r() * 6.28; s.giro0 = (r() - .5) * .05;
    s.polvo = [0, 1].map(lado => {
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: nube, color: colPolvo, transparent: true, depthWrite: false, opacity: 0 }));
      sp.renderOrder = 9; sp.visible = false; scene.add(sp); return { sp, lado: lado ? 1 : -1 };
    });
  }
  // destello dorado de los sillares lentos
  const anillos = sill.slice(0, L).map(s => {
    const m = new THREE.Mesh(new THREE.RingGeometry(.55, .75, 48).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: '#ffd890', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    m.renderOrder = 7; m.visible = false; scene.add(m); return { m, s };
  });
  // cordel del replanteo: estacas en los vértices y un hilo por tramo que se tiende de un extremo al otro
  const traza = [];
  if (c.abre !== undefined) {
    const mEst = new THREE.MeshStandardMaterial({ color: '#6b4a2a', roughness: .9 });
    const mHilo = new THREE.MeshBasicMaterial({ color: c.colorTraza || '#fff0c0', transparent: true, depthWrite: false });
    c.muro.forEach(([u, v], i) => {
      const e = new THREE.Mesh(new THREE.CylinderGeometry(.035, .05, .5, 6), mEst); e.castShadow = true; e.visible = false; scene.add(e);
      traza.push({ tipo: 'estaca', e, u, v, d: acum[i] });
    });
    for (let i = 0; i < c.muro.length - 1; i++) {
      const h = new THREE.Mesh(new THREE.BoxGeometry(1, .035, .035), mHilo); h.renderOrder = 6; h.visible = false; scene.add(h);
      traza.push({ tipo: 'hilo', e: h, i, mat: mHilo });
    }
  }
  // hollín: manchas de ceniza con borde de brasa; cada una se borra cuando asienta el sillar más cercano
  const hollin = [];
  if (c.hollin) {
    const HO = c.hollin, a = HO.area, texH = texturaRadial('rgba(26,15,8,.92)', 'rgba(26,15,8,0)'), texB = texturaBrasaCalb();
    for (let i = 0; i < (HO.n || 30); i++) {
      const u = a[0] + r() * (a[2] - a[0]), v = a[1] + r() * (a[3] - a[1]), rad = (HO.radio || 1.5) * (.6 + r() * .7);
      const m1 = new THREE.Mesh(new THREE.CircleGeometry(rad, 28).rotateX(-Math.PI / 2),
        new THREE.MeshBasicMaterial({ map: texH, transparent: true, depthWrite: false, opacity: 0 }));
      const m2 = new THREE.Mesh(new THREE.CircleGeometry(rad * 1.05, 28).rotateX(-Math.PI / 2),
        new THREE.MeshBasicMaterial({ map: texB, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 }));
      m1.renderOrder = 4; m2.renderOrder = 5; m1.visible = m2.visible = false; scene.add(m1, m2);
      const x = (u - .5) * MAPA, z = (v - .5) * D;     // se cura con el sillar más cercano
      let mejor = 1e9, cura = t1;
      for (const s of sill) { const dd = Math.hypot((s.u - .5) * MAPA - x, (s.v - .5) * D - z); if (dd < mejor) { mejor = dd; cura = s.T; } }
      hollin.push({ m1, m2, u, v, sale: (HO.aparece || 0) + r() * (HO.dur || .7), cura: cura + .1, fase: r() * 6.28, dy: .03 + i * .002 });
    }
  }
  // la piedra lanzada: el sillar del remate más cercano a lanza.de
  let lanza = null;
  if (c.lanza) {
    const top = Math.max(...sill.map(s => s.h));
    let mejor = 1e9;
    for (const s of sill) if (s.h === top) {
      const dd = Math.hypot((s.u - c.lanza.de[0]) * MAPA, (s.v - c.lanza.de[1]) * D);
      if (dd < mejor) { mejor = dd; lanza = s; }
    }
    if (lanza) {
      lanza.lanzada = true;
      const ar = new THREE.Mesh(new THREE.RingGeometry(.5, .8, 48).rotateX(-Math.PI / 2),
        new THREE.MeshBasicMaterial({ color: c.lanza.color || '#ff3a22', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
      ar.renderOrder = 7; ar.visible = false; scene.add(ar);
      const pol = [0, 1, 2, 3, 4, 5].map(k => {
        const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: nube, color: new THREE.Color('#cbb894'), transparent: true, depthWrite: false, opacity: 0 }));
        sp.renderOrder = 9; sp.visible = false; scene.add(sp); return { sp, a: k / 6 * 6.283 + r() * .5, v: .8 + r() * .8 };
      });
      lanza.golpe = { ar, pol, giroFinal: [r() * .6 + .2, r() * 6.28, Math.PI / 2 * (r() < .5 ? 1 : -1) * .35] };
    }
  }
  const golpeUV = c.lanza && c.lanza.a ? c.lanza.a : null;
  if (c.ancla) anclasDef[c.ancla] = () => { const m = enEje(total / 2); return P(m.u, m.v, claves(c.dy, ultimoT, 0) + filas * alto + .5); };
  if (c.anclaGolpe && golpeUV) anclasDef[c.anclaGolpe] = () => P(golpeUV[0], golpeUV[1], claves(c.dy, ultimoT, 0) + .45);
  const brilloDur = c.brilloDur || .9;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), dy = claves(c.dy, t, 0), amp = claves(c.tiembla, t, 0);
    const barrido = (t - t1) / brilloDur * (total + 3) - 1.5;              // la luz dorada recorre el muro al terminar
    for (const s of sill) {
      const k = (t - (s.T - caida)) / caida;
      const vis = k >= 0 && op > .01;
      s.me.visible = vis;
      for (const q of s.polvo) q.sp.visible = false;
      if (!vis) continue;
      const base = P(s.u, s.v, dy + s.h * alto + alto / 2);
      let ry = s.rumbo + s.giro0, rx = 0, rz = 0;
      if (k < 1) {                                       // cae con gravedad y se endereza al llegar
        base.y += altoCaida * (1 - k * k); rz = s.ladeo * (1 - k);
      } else {
        const e = t - s.T;
        if (e < .16) base.y += .07 * Math.sin(e / .16 * Math.PI);            // rebote corto al asentar
        if (amp > 0) {                                                        // motín: los sillares tiemblan
          base.x += amp * Math.sin(t * 41 + s.fase); base.z += amp * Math.sin(t * 37 + s.fase * 1.7);
          rz += amp * .8 * Math.sin(t * 29 + s.fase);
        }
        for (const q of s.polvo) {                                            // bocanadas a los dos lados
          const vida = .9, ee = e / vida; if (ee >= 1) continue;
          q.sp.visible = true;
          const ab = 1 - Math.exp(-e * 3);
          q.sp.position.copy(P(s.u, s.v, dy + s.h * alto + .1));
          q.sp.position.x += Math.sin(s.rumbo) * q.lado * (fondo / 2 + .35 * ab); q.sp.position.z += Math.cos(s.rumbo) * q.lado * (fondo / 2 + .35 * ab);
          q.sp.position.y += .35 * ab;
          const sc = (s.T - t0 < .01 + p0 * (L - 1) ? 1.4 : .8) * (.4 + .9 * ab); q.sp.scale.set(sc, sc * .8, 1);
          q.sp.material.opacity = .75 * op * Math.min(1, e / .08) * (1 - ee) ** 1.5;
        }
      }
      if (s.lanzada && c.lanza.sale !== undefined && t >= c.lanza.sale) {    // la piedra lanzada
        const L_ = c.lanza, q = clamp((t - L_.sale) / Math.max(L_.llega - L_.sale, .05));
        const a = P(s.u, s.v, dy + s.h * alto + alto / 2), b = P(L_.a[0], L_.a[1], dy + fondo / 2);
        base.lerpVectors(a, b, q); base.y += (L_.arco || 3) * 4 * q * (1 - q);
        if (q < 1) { rx = q * Math.PI * 3.2; rz = q * Math.PI * 2.1; ry = s.rumbo + q * 1.3; }
        else { [rx, ry, rz] = s.golpe.giroFinal; }
        for (const q2 of s.polvo) q2.sp.visible = false;
        const e = t - L_.llega, g = s.golpe;
        g.ar.visible = e >= 0 && e < .8 && op > .01;
        if (g.ar.visible) { g.ar.position.copy(P(L_.a[0], L_.a[1], dy + .06)); g.ar.scale.setScalar(.4 + e * 4.2); g.ar.material.opacity = (1 - e / .8) ** 1.4 * op; }
        for (const p of g.pol) {
          p.sp.visible = e >= 0 && e < 1.3 && op > .01; if (!p.sp.visible) continue;
          const ab = 1 - Math.exp(-e * 2.6);
          p.sp.position.copy(P(L_.a[0], L_.a[1], dy + .25));
          p.sp.position.x += Math.cos(p.a) * p.v * 1.3 * ab; p.sp.position.z += Math.sin(p.a) * p.v * ab; p.sp.position.y += .7 * ab;
          const sc = .5 + 1.3 * ab; p.sp.scale.set(sc, sc * .8, 1);
          p.sp.material.opacity = .8 * op * Math.min(1, e / .06) * (1 - e / 1.3) ** 1.5;
        }
      }
      s.me.position.copy(base); s.me.rotation.set(rx, ry, rz);
      const kb = t >= t1 ? Math.exp(-((s.d - barrido) ** 2) / 1.4) * clamp(1 - (t - t1 - brilloDur) / .4) : 0;
      s.mat.emissiveIntensity = .9 * kb;
      s.mat.opacity = op * clamp(k * 3.5);
      s.mat.transparent = s.mat.opacity < .999;
    }
    for (const { m, s } of anillos) {
      const e = t - s.T; m.visible = e >= 0 && e < .7 && op > .01; if (!m.visible) continue;
      m.position.copy(P(s.u, s.v, dy + .05)); m.scale.setScalar(.6 + e * 3.2); m.material.opacity = (1 - e / .7) ** 1.6 * op;
    }
    if (traza.length) {
      const kT = suave((t - c.abre) / (c.trazaDur || 1.2)), dd = kT * total;
      const fuera = clamp(1 - (t - t1) / .4) * op;                            // el cordel se recoge al terminar el muro
      for (const q of traza) {
        if (q.tipo === 'estaca') {
          const k = clamp((dd - q.d + .6) / .6);
          q.e.visible = t >= c.abre && k > 0 && fuera > .01; if (!q.e.visible) continue;
          q.e.position.copy(P(q.u, q.v, dy + .25 * k - .25 * (1 - k)));
          q.e.scale.set(1, Math.max(k, .01), 1);
        } else {
          const a = c.muro[q.i], b = c.muro[q.i + 1], seg = acum[q.i + 1] - acum[q.i], k = clamp((dd - acum[q.i]) / Math.max(seg, 1e-6));
          q.e.visible = k > .001 && fuera > .01; if (!q.e.visible) continue;
          const pa = P(a[0], a[1], dy + .32), pb = P(b[0], b[1], dy + .32), pm = pa.clone().lerp(pb, k);
          q.e.position.copy(pa.clone().add(pm).multiplyScalar(.5));
          q.e.scale.set(Math.max(pa.distanceTo(pm), 1e-3), 1, 1);
          q.e.rotation.set(0, Math.atan2(-(pb.z - pa.z), pb.x - pa.x), Math.atan2(pb.y - pa.y, Math.hypot(pb.x - pa.x, pb.z - pa.z)));
          q.mat.opacity = .95 * fuera;
        }
      }
    }
    for (const h of hollin) {
      const kIn = clamp((t - h.sale) / .25), kOut = clamp((t - h.cura) / .35), k = kIn * (1 - kOut) * op;
      h.m1.visible = h.m2.visible = k > .01; if (!h.m1.visible) continue;
      const p = P(h.u, h.v, dy + h.dy); h.m1.position.copy(p); h.m2.position.copy(p); h.m2.position.y += .004;
      h.m1.material.opacity = .78 * k;
      h.m2.material.opacity = k * (.45 + .35 * Math.sin(t * 9 + h.fase)) * (1 - clamp((t - (h.cura - .35)) / .3));
    }
  });
}

// ------------------------------------------------------------------ ÉXODO (C_albaniles, frase 9: «VanCleef sacó a los
// albañiles de la ciudad, juró venganza y fundó en Poniente la Hermandad Defias»)
// Los albañiles = sus SILLARES. `n` sillares brotan uno tras otro (cada `sep` s) en la puerta (ruta[0]) y se van DANDO
// SALTOS por `ruta` hasta su sitio en `destinos` (uno por sillar; el primero que sale va al más lejano): cada salto es un
// cuarto de vuelta y levanta polvo al caer; los cantos de las losas los bajan o los suben con un saltito (la altura
// mira 2,4 unidades atrás y adelante) en vez de atravesarlos. Desde `rojo` (s) el sillar se pone al rojo vivo y su
// polvo se vuelve rojo Defias (juró venganza). En `hunde` (+ `sepHunde` por sillar) cada uno se HUNDE en la losa donde
// cayó y deja una ONDA roja que se abre: la tierra pasa a ser de la Hermandad (el tinte de la losa lo pone la toma con
// su `tinteK`).
// c: ruta [[u, v], …], destinos [[u, v], …], sep (.2 s), tam (.5), salto (1.5 unidades), alturaSalto (.55), t0 (s: brota
//    el primero), llega (s: asienta el primero; los demás + sepLlega), sepLlega (.06), rojo (s), hunde (s), sepHunde
//    (.07), color ('#cdbf9f'), colorRojo ('#b3231b'), radioOnda (2.6), op (claves), semilla, ancla (sobre el primero).
// Tiempos LOCALES: t0 y op los pasa toma(); llega, rojo y hunde van con _lc() en tomas.py.
function capaExodoCalb(c) {
  const r = rnd(c.semilla || 23), tam = c.tam || .5, alturaSalto = c.alturaSalto ?? .55;
  const dest = c.destinos, n = dest.length, t0 = c.t0 || 0, sep = c.sep ?? .2, sepL = c.sepLlega ?? .06;
  const colA = new THREE.Color(c.color || '#cdbf9f'), colR = new THREE.Color(c.colorRojo || '#b3231b');
  const geo = new THREE.BoxGeometry(tam, tam * .62, tam * .8), nube = texturaNube((c.semilla || 23) + 5);
  const ruta = c.ruta.map(([u, v]) => [(u - .5) * MAPA, (v - .5) * D]);
  const fin = ruta[ruta.length - 1];
  const largoRuta = (pts) => { let s = 0; for (let i = 1; i < pts.length; i++) s += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); return s; };
  // el primero que sale va al destino más lejano (todos llegan casi a la vez)
  const orden = dest.map((p, i) => [i, Math.hypot((p[0] - .5) * MAPA - fin[0], (p[1] - .5) * D - fin[1])]).sort((a, b) => b[1] - a[1]).map(x => x[0]);
  const bloques = orden.map((j, i) => {
    const pts = ruta.concat([[(dest[j][0] - .5) * MAPA, (dest[j][1] - .5) * D]]);
    const acum = [0]; for (let k = 1; k < pts.length; k++) acum.push(acum[k - 1] + Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]));
    const Ltot = acum[acum.length - 1], nS = Math.max(1, Math.round(Ltot / (c.salto || 1.5)));
    const mat = new THREE.MeshStandardMaterial({ color: colA.clone().lerp(new THREE.Color('#9d8e70'), r() * .6), roughness: .9,
                                                 emissive: colR.clone(), emissiveIntensity: 0, transparent: true, opacity: 1 });
    const me = new THREE.Mesh(geo, mat); me.castShadow = true; me.visible = false;
    const piv = new THREE.Group(); piv.add(me); scene.add(piv);
    const pol = [0, 1, 2].map(() => {
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: nube, color: colA.clone(), transparent: true, depthWrite: false, opacity: 0 }));
      sp.renderOrder = 9; sp.visible = false; scene.add(sp); return sp;
    });
    const onda = new THREE.Mesh(new THREE.RingGeometry(.7, 1, 56).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: colR.clone().lerp(new THREE.Color('#ff5a3a'), .5), transparent: true, depthWrite: false,
                                    blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    onda.renderOrder = 7; onda.visible = false; scene.add(onda);
    const ts = t0 + i * sep, te = Math.max((c.llega ?? ts + 3) + i * sepL, ts + .5), th = (c.hunde ?? 1e9) + i * (c.sepHunde ?? .07);
    return { pts, acum, Ltot, nS, paso: Ltot / nS, mat, me, piv, pol, onda, ts, te, th, dest: dest[j], fase: r() * 6.28 };
  });
  const enRuta = (b, d) => {                       // (x, z) y rumbo a la distancia d de su recorrido
    d = clamp(d, 0, b.Ltot); let i = 0;
    while (i < b.pts.length - 2 && b.acum[i + 1] < d) i++;
    const s = (d - b.acum[i]) / Math.max(b.acum[i + 1] - b.acum[i], 1e-6), a = b.pts[i], z = b.pts[i + 1];
    return [a[0] + (z[0] - a[0]) * s, a[1] + (z[1] - a[1]) * s, Math.atan2(-(z[1] - a[1]), z[0] - a[0])];
  };
  const sueloXZ = (x, z) => suelo(clamp(x / MAPA + .5), clamp(z / D + .5));
  const alturaSuave = (b, d) => {                  // salta los cantos: máximo de lo que hay 2,4 u atrás y adelante, en parábola
    let h = -1e9;
    for (let k = -6; k <= 6; k++) {
      const dd = k * .4, [x, z] = enRuta(b, d + dd);
      h = Math.max(h, sueloXZ(x, z) - 1.6 * dd * dd);
    }
    return h;
  };
  if (c.ancla) anclasDef[c.ancla] = () => bloques[0].piv.position.clone().add(new THREE.Vector3(0, 1.2, 0));
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const b of bloques) {
      const vivo = t >= b.ts && t < b.th + .5 && op > .01;
      b.me.visible = vivo; b.onda.visible = false;
      for (const sp of b.pol) sp.visible = false;
      const eO = t - b.th;
      if (eO >= 0 && eO < 1.1 && op > .01) {                     // la onda roja donde se hunde
        b.onda.visible = true;
        b.onda.position.copy(P(b.dest[0], b.dest[1], .06));
        b.onda.scale.setScalar(.3 + (c.radioOnda || 2.6) * (1 - (1 - eO / 1.1) ** 2));
        b.onda.material.opacity = (1 - eO / 1.1) ** 1.3 * op;
      }
      if (!vivo) continue;
      const q = clamp((t - b.ts) / (b.te - b.ts)), d = q * b.Ltot;
      const iS = Math.min(Math.floor(d / b.paso), b.nS - 1), f = q >= 1 ? 1 : (d - iS * b.paso) / b.paso;
      const [x, z, rumbo] = enRuta(b, d);
      const giro = (iS + suave(f)) * Math.PI / 2;                 // un cuarto de vuelta por salto
      const medio = .5 * (Math.abs(Math.cos(giro)) * tam * .62 + Math.abs(Math.sin(giro)) * tam);   // media altura del sillar girado
      const y = alturaSuave(b, d) + medio + alturaSalto * 4 * f * (1 - f) * (q < 1 ? 1 : 0);
      const hunde = clamp(eO / .45);
      b.piv.position.set(x, y - (medio * 2 + .1) * suave(hunde), z);
      b.piv.rotation.set(0, rumbo, 0);
      b.me.rotation.set(0, 0, -giro);
      const brota = clamp((t - b.ts) / .25);
      b.me.scale.setScalar(Math.max(rebote(brota), .01));
      const kR = clamp((t - (c.rojo ?? 1e9)) / .5);
      b.mat.color.copy(colA).lerp(new THREE.Color('#6e2a20'), .75 * kR); b.mat.emissiveIntensity = .5 * kR * (.8 + .2 * Math.sin(t * 8 + b.fase));
      b.mat.opacity = op; b.mat.transparent = op < .999;
      // polvo: las 3 últimas caídas (cada sprite guarda la de su turno)
      const ult = q >= 1 ? b.nS - 1 : iS - 1;
      for (let k = 0; k < 3; k++) {
        const j = ult - (((ult - k) % 3) + 3) % 3;
        if (j < 0) continue;
        const tj = b.ts + (b.te - b.ts) * ((j + 1) / b.nS), e = t - tj;
        if (e < 0 || e > .8) continue;
        const [px, pz] = enRuta(b, (j + 1) * b.paso), sp = b.pol[k];
        sp.visible = true;
        const ab = 1 - Math.exp(-e * 3);
        sp.position.set(px, alturaSuave(b, (j + 1) * b.paso) + .15 + .35 * ab, pz);
        const sc = .5 + .9 * ab; sp.scale.set(sc, sc * .75, 1);
        sp.material.color.copy(tj >= (c.rojo ?? 1e9) ? colR : colA);
        sp.material.opacity = .7 * op * Math.min(1, e / .06) * (1 - e / .8) ** 1.5;
      }
    }
  });
}
// registro (en el despacho de capas de atlas.js, justo después de `else if (c.tipo === 'ojivas_t11') capaOjivasT11(c);`):
//      else if (c.tipo === 'sillares_calb') capaSillaresCalb(c);
//      else if (c.tipo === 'exodo_calb') capaExodoCalb(c);

// ====== _demo_atlas_poniente D_viaje (3-dic-2026): ★ «pueblo fantasma»
// REMOLINO DE POLVO (dust devil) que cruza la calle vacía del pueblo: embudo de motas que suben girando (más rápido abajo,
// más ancho arriba) con el eje que serpentea, velo de bocanadas tenues que le da cuerpo, falda de polvo que levanta en la
// base y su SOMBRA en el suelo (corrida según E.sol). Recorre `camina` [[t, u, v], ...] (tomas.py la pasa a local) a velocidad constante por tramo
// (claves() frenaría en cada punto) pegado al suelo REAL (P(): mundo o losa). En `traga` el embudo se encoge, su base va
// a `boca` [u, v] y se deshace con un soplo de polvo en la boca (la mina se lo traga).
// c: camina, t0, alto (.7), radio (.07 abajo; arriba ×5), n (900), tam (.055), vel (7 rad/s), color ('#cdb48a'),
//    colorFalda ('#d9c7a0'), op (claves), traga (t LOCAL: toma() no la convierte), boca [u, v], semilla, estrella.
function capaRemolinoPonD(c) {
  const r = rnd(c.semilla || 23), n = c.n || 900, A = c.alto || .7, R0 = c.radio || .07, t0 = c.t0 ?? 0;
  const cam = c.camina && c.camina.length ? c.camina : [[t0, c.u, c.v]];
  const dondeUV = t => {
    if (t <= cam[0][0]) return [cam[0][1], cam[0][2]];
    for (let i = 0; i < cam.length - 1; i++) {
      const [a, ua, va] = cam[i], [b, ub, vb] = cam[i + 1];
      if (t <= b) { const s = (t - a) / Math.max(b - a, 1e-6); return [ua + (ub - ua) * s, va + (vb - va) * s]; }
    }
    const z = cam[cam.length - 1]; return [z[1], z[2]];
  };
  const col = c.color || '#cdb48a', colF = c.colorFalda || '#d9c7a0', vel = c.vel || 7;
  // 1) embudo: motas que suben girando y se reciclan
  const pos = new Float32Array(n * 3), dat = [];
  for (let i = 0; i < n; i++) dat.push({ a0: r() * 6.283, h0: r(), sube: .35 + r() * .5, rr: .55 + r() * .7, w: .7 + r() * .6, f: r() * 6.283 });
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({ color: col, size: c.tam || .055, map: texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)'),
    transparent: true, depthWrite: false, sizeAttenuation: true });
  const nube = new THREE.Points(geo, mat); nube.renderOrder = 9; nube.frustumCulled = false; scene.add(nube);
  // 2) velo y 3) falda: bocanadas (sprites de nube) del color de la tierra
  const texN = texturaNube(c.semilla || 23);
  const sprite = (color, ord) => { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: texN, color, transparent: true, depthWrite: false, opacity: 0 }));
    sp.renderOrder = ord; scene.add(sp); return sp; };
  const velo = Array.from({ length: 14 }, (_, i) => ({ sp: sprite(col, 9), h: (i + .5) / 14, f: r() * 6.283 }));
  const falda = Array.from({ length: 10 }, () => ({ sp: sprite(colF, 9), a: r() * 6.283, vida: .9 + r() * .8, fase: r() }));
  const soplo = Array.from({ length: 9 }, () => ({ sp: sprite(colF, 10), a: r() * 6.283, v: .6 + r() * .7, f: r() * 6.283 }));
  // 4) sombra en el suelo, corrida hacia el lado contrario del sol
  const sombra = new THREE.Mesh(new THREE.CircleGeometry(.5, 32).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(0,0,0,.6)', 'rgba(0,0,0,0)'), transparent: true, depthWrite: false }));
  sombra.renderOrder = 8; scene.add(sombra);
  const [sx, sy, sz] = E.sol || [-40, 70, -30], kS = 1 / Math.max(sy, 1e-3);
  actualizables.push(t => {
    const e = t - t0, nace = suave(e / .5), kt = c.traga !== undefined ? suave((t - c.traga) / .35) : 0;
    const op = claves(c.op, t, 1) * nace * (1 - kt * kt);
    const vis = e >= 0 && op > .01;
    nube.visible = sombra.visible = vis; velo.forEach(q => { q.sp.visible = vis; }); falda.forEach(q => { q.sp.visible = vis; });
    const ks = c.traga !== undefined ? t - c.traga : -1;               // soplo en la boca al tragárselo
    soplo.forEach(q => { q.sp.visible = ks > 0 && ks < .9 && claves(c.op, t, 1) > .01; });
    let [u, v] = dondeUV(t);
    if (c.boca && kt > 0) { u += (c.boca[0] - u) * kt; v += (c.boca[1] - v) * kt; }
    if (c.boca && ks > 0 && ks < .9) {
      const Bc = P(c.boca[0], c.boca[1], 0), k = ks / .9;
      for (const q of soplo) {
        const rr = R0 * 1.5 + k * (.25 + .25 * q.v);
        q.sp.position.set(Bc.x + Math.cos(q.a) * rr, Bc.y + .05 + k * .22 * q.v, Bc.z + Math.sin(q.a) * rr);
        const s = .12 + k * .45 * q.v; q.sp.scale.set(s, s * .65, 1); q.sp.material.rotation = q.f + k;
        q.sp.material.opacity = claves(c.op, t, 1) * .42 * Math.sin(Math.min(1, k * 1.4) * Math.PI) * (1 - k * .3);
      }
    }
    if (!vis) return;
    const B = P(u, v, 0);
    const Ah = A * (.35 + .65 * nace) * (1 - .75 * kt);                 // crece al nacer; se encoge al tragárselo la mina
    // eje que serpentea: la parte de arriba va retrasada y oscila más
    const eje = h => [Math.sin(t * 1.7 + h * 2.4) * .12 * h * Ah / .7 + Math.sin(t * .9) * .05 * h,
                      Math.cos(t * 1.3 + h * 2.0) * .10 * h * Ah / .7];
    for (let i = 0; i < n; i++) {
      const q = dat[i], h = (q.h0 + e * q.sube * .6) % 1;
      const rad = R0 * (1 + h * h * 4.2) * q.rr * (1 - kt * .6);
      const a = q.a0 + t * vel * q.w * (1.5 - h * .8);
      const [ox, oz] = eje(h);
      pos[i * 3] = B.x + ox + Math.cos(a) * rad;
      pos[i * 3 + 1] = B.y + .02 + h * Ah + Math.sin(a * 2 + q.f) * .01;
      pos[i * 3 + 2] = B.z + oz + Math.sin(a) * rad;
    }
    geo.attributes.position.needsUpdate = true; mat.opacity = op * .85;
    for (const q of velo) {
      const [ox, oz] = eje(q.h), rad = R0 * (1 + q.h * q.h * 4.2) * (1 - kt * .6);
      q.sp.position.set(B.x + ox, B.y + q.h * Ah, B.z + oz);
      const s = rad * 3.2 + .05; q.sp.scale.set(s, s * .7, 1);
      q.sp.material.rotation = q.f + t * vel * .3; q.sp.material.opacity = op * .22 * (1 - q.h * .5);
    }
    for (const q of falda) {
      const k = ((e / q.vida) + q.fase) % 1, rr = R0 * 1.5 + k * R0 * 5;
      q.sp.position.set(B.x + Math.cos(q.a + t * 2) * rr, B.y + .03 + k * Ah * .12, B.z + Math.sin(q.a + t * 2) * rr);
      const s = R0 * 3 + k * R0 * 6; q.sp.scale.set(s, s * .6, 1);
      q.sp.material.opacity = op * .35 * Math.sin(k * Math.PI);
    }
    const sh = Ah * .45 * kS;
    sombra.position.set(B.x - sx * sh, B.y + .03, B.z - sz * sh);
    sombra.scale.set(R0 * 5 + Ah * .25, 1, R0 * 4); sombra.material.opacity = op * .45;
  });
}

// ---- línea de registro (en el despacho de capas de atlas.js, justo después de la de 'ojivas_t11'):

// SIN CAMBIOS respecto a la entrega anterior (el ajuste del crítico es solo de capa 2D y de un ancla). Todavía NO está en
// atlas.js. Comprobado otra vez contra el atlas.js de hoy: no existe ninguna función con estos nombres; las 2 líneas se
// insertan bien después de 'ojivas_t11' (línea 6392); node --check OK.
// ---- DESPACHO (nucleo/atlas3d/atlas.js): agregar estas 2 líneas justo DESPUÉS de
//      `      else if (c.tipo === 'ojivas_t11') capaOjivasT11(c);`

// ---- FUNCIONES: pegar al final de atlas.js (nivel superior; son declaraciones, se elevan solas). Ninguna es async.
// ======================================================================= E1_minas (3-dic-2026, _demo_atlas_poniente)
// DESTELLO E1: textura de brillo con 4 rayos finos (la estrella de una pepita de oro o de un fogonazo). c1 en rgba().
function texturaDestelloE1(c1 = 'rgba(255,236,170,1)') {
  const cv = document.createElement('canvas'); cv.width = cv.height = 128;
  const g = cv.getContext('2d'), a0 = c1.replace(/[\d.]+\)$/, '0)');
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 46);
  gr.addColorStop(0, c1); gr.addColorStop(.18, c1.replace(/[\d.]+\)$/, '.6)')); gr.addColorStop(1, a0);
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  g.globalCompositeOperation = 'lighter';
  for (const [w, h] of [[124, 4], [4, 124]]) {
    const rg = g.createRadialGradient(64, 64, 0, 64, 64, 62);
    rg.addColorStop(0, c1); rg.addColorStop(1, a0);
    g.fillStyle = rg; g.fillRect(64 - w / 2, 64 - h / 2, w, h);
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}

// VETAS DE ORO E1 (3-dic-2026, _demo_atlas_poniente, toma E1_minas; ★ «oro» → principio 6, el estado cambia en su
// sitio): pepitas de oro metálicas con su destello que se ENCIENDEN EN OLA por los túneles del mapa de la mazmorra (de la
// boca al fondo: «la mina de oro más rica») y en t1 («Hoy») dan un último fogonazo y se APAGAN: el oro ya no está.
// Sin `t1`, se quedan. Campos: vetas [[u, v, s]] (s 0-1 = orden de la ola: 0 boca, 1 fondo), t0 (0), dur (1,2: lo que
// tarda la ola), t1 (—), durApaga (.45), tam (.3: pepita), brillo (1,6: tamaño del destello), color ('#ffcf4a'),
// dy (.22), op (claves), semilla (31). Todo con P() en cada cuadro: sube con las losas.
function capaVetasOroE1(c) {
  const V = c.vetas || [], t0 = c.t0 ?? 0, dur = c.dur ?? 1.2, t1 = c.t1, dA = c.durApaga ?? .45;
  const tam = c.tam ?? .3, br = c.brillo ?? 1.6, dy = c.dy ?? .22, r = rnd(c.semilla || 31);
  const geo = new THREE.IcosahedronGeometry(1, 0);
  const mat = new THREE.MeshStandardMaterial({ color: c.color || '#ffcf4a', metalness: .85, roughness: .32,
    emissive: '#8a5a00', emissiveIntensity: .35, flatShading: true });
  const texD = texturaDestelloE1('rgba(255,236,160,1)');
  const items = V.map(([u, v, s]) => {
    const m = new THREE.Mesh(geo, mat); m.rotation.set(r() * 6.28, r() * 6.28, r() * 6.28);
    const e = .7 + r() * .6; m.scale.set(tam * e, tam * e * (.6 + r() * .3), tam * e);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: texD, blending: THREE.AdditiveBlending, depthWrite: false,
      transparent: true }));
    sp.renderOrder = 9; m.visible = sp.visible = false; scene.add(m, sp);
    return { u, v, s, m, sp, e, f: 3 + r() * 5, ph: r() * 6.28, base: m.scale.clone() };
  });
  const arriba = new THREE.Vector3();
  actualizables.push(t => {
    const op = claves(c.op, t, 1), ka = t1 == null ? 0 : clamp((t - t1) / dA);      // 0 → 1 mientras se apagan
    for (const it of items) {
      const tE = t0 + it.s * dur, kOn = suave5((t - tE) / .28);
      const vis = kOn > .01 && ka < 1 && op > .01;
      it.m.visible = it.sp.visible = vis; if (!vis) continue;
      const p = P(it.u, it.v, dy), enc = kOn * (1 - suave5(ka));                       // tamaño de la pepita
      it.m.position.copy(p); it.m.scale.copy(it.base).multiplyScalar(Math.max(enc, .001));
      const tw = .55 + .45 * Math.pow(.5 + .5 * Math.sin(t * it.f + it.ph), 2);         // titileo
      const pico = Math.max(0, 1 - Math.abs((t - tE) / .25)) * .9;                       // chispazo al encenderse
      const fog = Math.sin(Math.PI * clamp(ka * 1.4)) * 1.2;                             // último fogonazo al apagarse
      it.sp.position.copy(p).add(arriba.set(0, tam * .6, 0));
      it.sp.scale.setScalar(br * it.e * (kOn * (.6 + .4 * tw) + pico + fog));
      it.sp.material.opacity = op * Math.min(1, kOn * tw + pico + fog) * (1 - suave5((ka - .5) * 2));
    }
  });
}

// CHISPAS DE FRAGUA E1 (3-dic-2026, _demo_atlas_poniente, toma E1_minas; ★ «trabajan» → principio 2, el verbo le pasa
// al mapa): la fundición TRABAJA: chispas con gravedad que saltan del fondo del pozo (amarillo → rojo al enfriarse),
// con una luz naranja que parpadea. Con `destello` > 0 es un ESTALLIDO: fogonazo con rayos + pico de luz que cae en
// ~.3 s (el aviso del cañón). Sitio: u, v (centro), radio (1,2 unidades: disco de salida), dy (.15). Tiempos: t0 (0),
// t1 (t0 + 1: deja de emitir; las que ya saltaron terminan su vuelo). ritmo (40 chispas/s), vel ([3, 6]: subida),
// apertura (.35: empuje horizontal × subida; NO se llama `abre` porque toma() lo pasaría a tiempo local), grav (9),
// vida ([.5, 1.1] s), tam (.32), color ('#ffd27a'), color2 ('#ff4a12'), luz (40; 0 = sin luz), dyLuz (1,6),
// entra (.3: fundido de la luz), destello (0 = sin fogonazo; si no, su tamaño), op (claves), semilla (53).
function capaChispasE1(c) {
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? t0 + 1, ritmo = c.ritmo ?? 40, R = c.radio ?? 1.2, dy = c.dy ?? .15;
  const [v0, v1] = c.vel || [3, 6], ap = c.apertura ?? .35, gv = c.grav ?? 9, [w0, w1] = c.vida || [.5, 1.1];
  const N = Math.min(600, Math.max(1, Math.ceil(ritmo * Math.max(t1 - t0, .01)))), r = rnd(c.semilla || 53);
  const ch = Array.from({ length: N }, (_, i) => {
    const a = r() * 6.283, d = R * Math.sqrt(r()), vy = v0 + r() * (v1 - v0), b = r() * 6.283, h = ap * vy * (.3 + r() * .7);
    return { tb: t0 + (i + r()) / ritmo, x: Math.cos(a) * d, z: Math.sin(a) * d, vx: Math.cos(b) * h, vz: Math.sin(b) * h, vy,
      vida: w0 + r() * (w1 - w0) };
  });
  const pos = new Float32Array(N * 3), col = new Float32Array(N * 3), geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const mat = new THREE.PointsMaterial({ size: c.tam ?? .32, sizeAttenuation: true, vertexColors: true, transparent: true,
    depthWrite: false, blending: THREE.AdditiveBlending, map: texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)') });
  const pts = new THREE.Points(geo, mat); pts.frustumCulled = false; pts.renderOrder = 9; pts.visible = false; scene.add(pts);
  const cA = new THREE.Color(c.color || '#ffd27a'), cB = new THREE.Color(c.color2 || '#ff4a12'), tmp = new THREE.Color();
  const L = c.luz ?? 40, luz = L > 0 ? new THREE.PointLight(c.color2 || '#ff7a2a', 0, R * 12, 1.6) : null;
  if (luz) scene.add(luz);
  let fog = null;
  if (c.destello) {
    fog = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaDestelloE1('rgba(255,244,214,1)'), blending: THREE.AdditiveBlending,
      depthWrite: false, transparent: true }));
    fog.renderOrder = 9; fog.visible = false; scene.add(fog);
  }
  const entra = c.entra ?? .3, arriba = new THREE.Vector3();
  actualizables.push(t => {
    const op = claves(c.op, t, 1), C = P(c.u, c.v, dy), piso = C.y - dy;
    let vivas = 0;
    for (let i = 0; i < N; i++) {
      const q = ch[i], a = t - q.tb, k = a / q.vida;
      let x = 0, y = -1e4, z = 0, cr = 0, cg = 0, cb = 0;
      if (a >= 0 && k < 1 && op > .01) {
        const yy = C.y + q.vy * a - .5 * gv * a * a;
        if (yy > piso) {
          x = C.x + q.x + q.vx * a; y = yy; z = C.z + q.z + q.vz * a;
          tmp.copy(cA).lerp(cB, Math.min(1, k * 1.3)); const f = Math.pow(1 - k, .7) * op;
          cr = tmp.r * f; cg = tmp.g * f; cb = tmp.b * f; vivas++;
        }
      }
      pos[i * 3] = x; pos[i * 3 + 1] = y; pos[i * 3 + 2] = z; col[i * 3] = cr; col[i * 3 + 1] = cg; col[i * 3 + 2] = cb;
    }
    geo.attributes.position.needsUpdate = true; geo.attributes.color.needsUpdate = true; pts.visible = vivas > 0;
    const kF = c.destello && t >= t0 ? Math.exp(-(t - t0) / .18) : 0;
    if (fog) {
      fog.visible = kF * op > .02; fog.position.copy(C).add(arriba.set(0, .8, 0));
      fog.scale.setScalar(c.destello * (.6 + .4 * kF) * (1 + .5 * (1 - kF))); fog.material.opacity = Math.min(1, kF * 1.3) * op;
    }
    if (luz) {
      const env = suave5((t - t0) / entra) * (1 - suave5((t - t1) / entra));
      const par = .75 + .25 * Math.sin(t * 23.0) * Math.sin(t * 7.3 + 1.1);
      luz.position.copy(C).add(arriba.set(0, c.dyLuz ?? 1.6, 0));
      luz.intensity = L * op * Math.max(env * par, kF);
    }
  });
}

// ---- 1) Pegar en nucleo/atlas3d/atlas.js ANTES de la línea «// ------------------------------------------------------------------ cámara»
// (grep previo: no existe ninguna otra capaCompuertaE2 ni tipo 'compuerta_e2'; sin async)
// COMPUERTA DE MAR (3-dic-2026, demo «Páramos de Poniente», toma E2_cala: «La puerta gigante está hecha para que zarpe
// en cuanto lo terminen»). Es la puerta gigante de la Cala del Acorazado, que el mapa de la mazmorra no dibuja, así que va
// en ESQUEMA: dos pilares de roca a lo ancho del barco y dos hojas de tablones con flejes de hierro, cruz y remaches.
// Sube del suelo con `dy` (claves) y crece con `zoom` (claves, «gigante»). En `abre` las dos hojas se HUNDEN en el agua
// una tras otra (paso libre, con espuma al pie) y en `t` vuelven a subir (se cierra: el barco nunca zarpó). u, v = centro
// del paso; ancho = luz entre pilares (unidades); alto = alto de las hojas; pilar = grosor de cada pilar; giro (grados,
// 0 = a lo largo de X, de cara al sur); op; t0/t1; durAbre/durCierra (s); ancla = encima del pilar de +X.
function capaCompuertaE2(c) {
  const A = c.ancho || 19, HH = c.alto || 3, PR = c.pilar || 1.8, HP = HH * 1.3, ESP = .45, AH = A / 2, NT = 9;
  const r = rnd(c.semilla || 141);
  const raiz = new THREE.Group(), hojas = [new THREE.Group(), new THREE.Group()];
  const lam = (col, extra) => new THREE.MeshLambertMaterial(Object.assign({ color: col, transparent: true }, extra || {}));
  const mMadera = [lam(c.color || '#6a4526'), lam('#5a3a20'), lam('#7a5230')];
  const mFleje = lam(c.fleje || '#2b2d31'), mRemache = lam('#9aa0a8');
  const mRoca = [lam(c.roca || '#6a5f52', { flatShading: true }), lam('#564c41', { flatShading: true })];
  const mEspuma = new THREE.MeshBasicMaterial({ color: '#eef6f2', transparent: true, depthWrite: false, opacity: 0 });
  const mats = [...mMadera, mFleje, mRemache, ...mRoca];
  const caja = (w, h, d, m, x, y, z, padre) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z);
    b.castShadow = true; b.receiveShadow = true; padre.add(b); return b;
  };
  // pilares de roca: cuatro bloques irregulares apilados a cada lado del paso
  for (const s of [-1, 1]) {
    const x = s * (AH + PR * .45);
    for (let k = 0; k < 4; k++) {
      const b = new THREE.Mesh(new THREE.IcosahedronGeometry(PR * (.62 - k * .07), 0), mRoca[k % 2]);
      b.scale.set(1 + r() * .25, .75 + r() * .2, .9 + r() * .3);
      b.rotation.set(r() * .6, r() * 6.28, r() * .6);
      b.position.set(x + (r() - .5) * .3, PR * .45 + k * HP / 4.2, (r() - .5) * .3);
      b.castShadow = true; b.receiveShadow = true; raiz.add(b);
    }
  }
  // hojas: tablones verticales, tres flejes con remaches y un larguero en diagonal; cada una se hunde por su cuenta
  const geoR = new THREE.SphereGeometry(ESP * .22, 6, 5);
  hojas.forEach((h, i) => {
    const s = i ? 1 : -1;
    raiz.add(h);
    for (let k = 0; k < NT; k++) {
      const w = AH / NT;
      caja(w * .94, HH * (1 + (r() - .5) * .04), ESP, mMadera[(k + i) % 3], s * (k + .5) * w, HH / 2, 0, h);
    }
    for (const f of [.18, .52, .86]) {
      caja(AH * .98, HH * .07, ESP * 1.35, mFleje, s * AH / 2, HH * f, 0, h);
      for (let k = 0; k < 6; k++) {
        const m = new THREE.Mesh(geoR, mRemache); m.position.set(s * AH * (k + .5) / 6, HH * f, ESP * .7); h.add(m);
      }
    }
    const dg = caja(Math.hypot(AH, HH * .64), HH * .06, ESP * 1.2, mFleje, s * AH / 2, HH * .52, -ESP * .05, h);
    dg.rotation.z = s * Math.atan2(HH * .64, AH);
  });
  // espuma al pie de las hojas mientras se mueven
  for (const s of [-1, 1]) {
    const e = new THREE.Mesh(new THREE.PlaneGeometry(AH * 1.04, 1.6), mEspuma);
    e.rotation.x = -Math.PI / 2; e.position.set(s * AH / 2, .06, 0); e.renderOrder = 3; raiz.add(e);
  }
  scene.add(raiz);
  if (c.ancla) anclasDef[c.ancla] = () => { raiz.updateMatrixWorld(); return raiz.localToWorld(new THREE.Vector3(AH + PR * .45, HP + .6, 0)); };
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, abre = c.abre ?? 1e9, cierra = c.t ?? 1e9, giro = (c.giro || 0) * Math.PI / 180;
  const dA = c.durAbre || .85, dC = c.durCierra || .75;
  actualizables.push(t => {
    const k = claves(c.op, t, 1) * suave((t - t0) / .15) * (1 - suave((t - t1) / .4));
    raiz.visible = t >= t0 && t <= t1 + .4 && k > .01;
    if (!raiz.visible) return;
    raiz.position.copy(P(c.u, c.v, claves(c.dy, t, 0)));
    raiz.rotation.set(0, giro, 0);
    raiz.scale.setScalar(Math.max(claves(c.zoom, t, 1), 1e-3));
    let espuma = 0;
    hojas.forEach((h, i) => {
      const ta = abre + i * .14, tc = cierra + (1 - i) * .1;
      h.position.y = -HH * 1.04 * suave5((t - ta) / dA) * (1 - suave5((t - tc) / dC));
      const mov = (t > ta && t < ta + dA ? Math.sin(Math.PI * (t - ta) / dA) : 0) + (t > tc && t < tc + dC ? Math.sin(Math.PI * (t - tc) / dC) : 0);
      espuma = Math.max(espuma, mov);
    });
    mEspuma.opacity = k * .55 * espuma;
    for (const m of mats) m.opacity = k;
  });
}

// ---- 2) Línea de registro: en el despacho de capas, justo DESPUÉS de «      else if (c.tipo === 'ojivas_t11') capaOjivasT11(c);»

// ------------------------------------------------------------------ CARTA QUE CAE (F_carta, demo Poniente, 3-dic): «Al vencerlo
// cae una carta sin enviar» → un sobre de pergamino lacrado cae como una hoja (vaivén y giro que se apagan al bajar), rebota
// apenas al tocar el mapa y deja un halo breve. Su sombra crece y se oscurece mientras baja y va con dy alto (no se esconde
// en la cara de la losa). u, v, t0 (empieza a caer), dur (caída, .6), alto (altura inicial sobre el suelo, 5.5), tam (ancho
// del sobre, 1.25), giro (rumbo final, grados), para / sub (destinatario y 2.ª línea, letra del juego), semilla, t1 (se
// apaga en los .3 s previos), op (claves), dy (altura extra del reposo), ancla (el sobre).
async function capaCartaCaeF(c) {
  const FT = await fuentesDelJuego(c);
  const tam = c.tam || 1.25, alto = c.alto ?? 5.5, t0 = c.t0 ?? 0, dur = c.dur || .6, t1 = c.t1 ?? 1e9;
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 358;
  const x = cv.getContext('2d'), r = rnd(c.semilla || 7);
  const gr = x.createLinearGradient(0, 0, 512, 358); gr.addColorStop(0, '#f1e3bd'); gr.addColorStop(1, '#d6bf8e');
  x.fillStyle = gr; x.fillRect(0, 0, 512, 358);
  for (let i = 0; i < 900; i++) { x.fillStyle = `rgba(90,60,20,${.03 + r() * .05})`; x.fillRect(r() * 512, r() * 358, 2 + r() * 3, 1 + r() * 2); }
  x.strokeStyle = 'rgba(80,52,20,.55)'; x.lineWidth = 5; x.strokeRect(9, 9, 494, 340);
  x.beginPath(); x.moveTo(12, 14); x.lineTo(256, 190); x.lineTo(500, 14);                // solapa en V
  x.strokeStyle = 'rgba(90,60,25,.65)'; x.lineWidth = 5; x.stroke();
  x.fillStyle = '#7e160f'; x.beginPath(); x.arc(256, 190, 40, 0, Math.PI * 2); x.fill();   // lacre (liso: sin inventar sello)
  x.fillStyle = '#b3352a'; x.beginPath(); x.arc(249, 183, 25, 0, Math.PI * 2); x.fill();
  x.textAlign = 'center'; x.textBaseline = 'middle';
  x.fillStyle = '#3b2610'; x.font = `44px ${FT.cuerpo}`; x.fillText(c.para || 'Baros Alexston', 256, 276);
  x.fillStyle = '#5a3d1c'; x.font = `28px ${FT.cuerpo}`; x.fillText(c.sub || 'Ventormenta', 256, 320);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const cara = new THREE.MeshLambertMaterial({ map: tex, emissive: '#3a2a12', emissiveMap: tex, emissiveIntensity: .35 });
  const dorso = new THREE.MeshLambertMaterial({ color: '#d9c597' }), lado = new THREE.MeshLambertMaterial({ color: '#b89d68' });
  const sobre = new THREE.Mesh(new THREE.BoxGeometry(tam, tam * .035, tam * .7), [lado, lado, cara, dorso, lado, lado]);
  sobre.castShadow = true;
  const raiz = new THREE.Group(); raiz.add(sobre); scene.add(raiz);
  const sombra = new THREE.Mesh(new THREE.CircleGeometry(.5, 32).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(0,0,0,.75)', 'rgba(0,0,0,0)'), transparent: true, depthWrite: false }));
  sombra.renderOrder = 4; scene.add(sombra);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,238,196,1)', 'rgba(255,200,120,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  scene.add(halo);
  const g1 = (c.giro || 0) * Math.PI / 180;
  if (c.ancla) anclasDef[c.ancla] = () => raiz.position.clone().add(new THREE.Vector3(0, tam * .3, 0));
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1;
    raiz.visible = sombra.visible = halo.visible = vis;
    if (!vis) return;
    const op = claves(c.op, t, 1) * (1 - clamp((t - (t1 - .3)) / .3));
    const s = clamp((t - t0) / dur), e = s * s * (1.6 - .6 * s);         // cae acelerando, sin frenar antes de tocar
    const base = P(c.u, c.v, (c.dy || 0) + .06), tl = t - t0 - dur, vaiven = 1 - s;
    const rebota = tl > 0 ? Math.abs(Math.sin(tl * 14)) * Math.exp(-tl * 9) * tam * .12 : 0;
    raiz.position.set(base.x + Math.sin(s * 9.5) * tam * .9 * vaiven, base.y + alto * (1 - e) + rebota,
                      base.z + Math.cos(s * 7) * tam * .4 * vaiven);
    raiz.rotation.set(Math.sin(s * 9.5 + .6) * .7 * vaiven, g1 + vaiven * 2.4, Math.cos(s * 8) * .5 * vaiven);
    const altura = Math.max(0, raiz.position.y - base.y);
    sombra.position.set(raiz.position.x, base.y - .03 + Math.min(.12, altura * .3), raiz.position.z);
    sombra.scale.setScalar(tam * (1.1 + altura * .12));
    sombra.material.opacity = op * (.35 + .55 * (1 - clamp(altura / Math.max(alto, .01))));
    const k = tl > 0 ? Math.exp(-tl * 3.2) * clamp(tl / .08) : 0;
    halo.position.copy(base).add(new THREE.Vector3(0, .25, 0)); halo.scale.setScalar(tam * (1.6 + 1.4 * (1 - k)));
    halo.material.opacity = k * .8 * op; halo.visible = k * op > .01;
    for (const m of [cara, dorso, lado]) { m.transparent = op < .999; m.opacity = op; }
  });
}

// ------------------------------------------------------------------ FACTURA QUE RUEDA (F_regreso, demo Poniente, 3-dic): «la
// arruinó una factura sin pagar» → un rollo de papel cae en `de` (Ventormenta), RUEDA por el mapa hasta `a` (Poniente) y se
// desenrolla dejando una factura larguísima pegada al suelo; al final se escribe A MANO «SIN PAGAR» en rojo (de izquierda a
// derecha, con dos subrayados). El papel se apoya en el filo de las losas con una rampa (envolvente de pendiente máxima: nunca
// las atraviesa) y se recalcula cuando una losa se mueve (verSuelo). El texto se lee desde el sur (cámara con giro ≈ 0).
// de, a ([u, v]), t0 (cae el rollo, en .3 s), rueda (empieza a rodar; LOCAL), dur (rodada, .95), ancho (unidades, 4.2),
// radio (radio inicial del rollo, .62; acaba en el 45 %), titulo, emisor, para, concepto, subconcepto, renglones ([texto]),
// pie, sello {t (LOCAL), texto, color, dur}, semilla, t1, op (claves), dy (sobre el suelo, .04), ancla (el sello).
async function capaFacturaRolloF(c) {
  const FT = await fuentesDelJuego(c);
  const de = c.de, a = c.a, ancho = c.ancho || 4.2, r0 = c.radio || .62, r1 = r0 * .45, kR = r0 * r0 - r1 * r1;
  const t0 = c.t0 ?? 0, tr = c.rueda ?? (t0 + .3), dur = c.dur || .95, t1 = c.t1 ?? 1e9, dy0 = c.dy ?? .04;
  const dx = (a[0] - de[0]) * MAPA, dz = (a[1] - de[1]) * D, L = Math.hypot(dx, dz) || 1;
  const fx = dx / L, fz = dz / L, ex = fz, ez = -fx, hw = ancho / 2;    // e = up × f: costado derecho visto desde atrás
  // --- el papel (lienzo largo con la factura; base guardada para reescribir el sello cuadro a cuadro)
  const CW = 512, CH = Math.min(4096, Math.round(CW * L / ancho));
  const lienzo = document.createElement('canvas'); lienzo.width = CW; lienzo.height = CH;
  const base = document.createElement('canvas'); base.width = CW; base.height = CH;
  const x = base.getContext('2d'), r = rnd(c.semilla || 11);
  x.fillStyle = '#efe4c6'; x.fillRect(0, 0, CW, CH);
  for (let i = 0; i < CH * 1.5; i++) { x.fillStyle = `rgba(110,80,40,${.025 + r() * .045})`; x.fillRect(r() * CW, r() * CH, 2 + r() * 4, 1 + r() * 2); }
  for (const [x0, x1] of [[0, 46], [CW, CW - 46]]) {
    const g = x.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, 'rgba(120,85,40,.5)'); g.addColorStop(1, 'rgba(120,85,40,0)');
    x.fillStyle = g; x.fillRect(Math.min(x0, x1), 0, 46, CH);
  }
  x.fillStyle = 'rgba(90,60,25,.35)';
  for (let y = 24; y < CH; y += 38) for (const px of [16, CW - 16]) { x.beginPath(); x.arc(px, y, 5, 0, Math.PI * 2); x.fill(); }
  const Y = s => Math.round(s * CH);
  x.textAlign = 'center'; x.textBaseline = 'alphabetic'; x.fillStyle = '#3a2410';
  x.font = `118px ${FT.titulo}`; x.fillText(c.titulo || 'FACTURA', CW / 2, Y(.06));
  x.font = `34px ${FT.cuerpo}`; x.fillText(c.emisor || 'Hermandad de los Albañiles', CW / 2, Y(.088));
  x.fillStyle = '#5a3d1c'; x.font = `29px ${FT.cuerpo}`; x.fillText(c.para || 'Para: los nobles de Ventormenta', CW / 2, Y(.108));
  x.strokeStyle = 'rgba(60,36,16,.7)'; x.lineWidth = 3;
  for (const s of [.118, .123]) { x.beginPath(); x.moveTo(50, Y(s)); x.lineTo(CW - 50, Y(s)); x.stroke(); }
  x.fillStyle = '#3a2410'; x.font = `36px ${FT.cuerpo}`; x.fillText(c.concepto || 'Reconstrucción de Ventormenta', CW / 2, Y(.152));
  x.fillStyle = '#5a3d1c'; x.font = `italic 30px ${FT.cuerpo}`; x.fillText(c.subconcepto || 'piedra por piedra', CW / 2, Y(.172));
  const filas = c.renglones || ['Piedra', 'Mortero', 'Andamios', 'Herramientas', 'Jornales', 'Horas extra'];
  x.textAlign = 'left'; x.font = `38px ${FT.cuerpo}`;
  filas.forEach((txt, i) => {
    const y = Y(.22 + i * (.5 / Math.max(filas.length, 1)));
    x.fillStyle = '#3a2410'; x.fillText(txt, 56, y);
    const w = x.measureText(txt).width; x.fillStyle = 'rgba(60,36,16,.55)';
    for (let px = 56 + w + 16; px < CW - 70; px += 16) x.fillRect(px, y - 6, 5, 5);   // puntos guía, sin cifras
    x.fillStyle = '#3a2410'; x.fillText('—', CW - 62, y);
  });
  x.fillStyle = '#3a2410'; x.font = `40px ${FT.cuerpo}`; x.fillText(c.pie || 'Pagado:', 56, Y(.775));
  x.strokeStyle = 'rgba(60,36,16,.6)'; x.lineWidth = 3; x.beginPath(); x.moveTo(220, Y(.775) + 6); x.lineTo(CW - 56, Y(.775) + 6); x.stroke();
  const ctx = lienzo.getContext('2d'); ctx.drawImage(base, 0, 0);
  const tex = new THREE.CanvasTexture(lienzo); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const sello = c.sello || null; let progSello = -1;
  const escribe = k => {                                   // «SIN PAGAR» a mano: se descubre de izquierda a derecha
    ctx.drawImage(base, 0, 0);
    if (k > 0) {
      ctx.save(); ctx.translate(CW / 2, Y(.885)); ctx.rotate(-.17);
      const w = CW * .92, h = Y(.12);
      ctx.beginPath(); ctx.rect(-w / 2 - 20, -h / 2 - 40, (w + 40) * k, h + 80); ctx.clip();
      ctx.fillStyle = sello.color || '#b3231b'; ctx.strokeStyle = sello.color || '#b3231b';
      const txtS = sello.texto || 'SIN PAGAR';
      ctx.font = `150px ${FT.titulo}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const twS = ctx.measureText(txtS).width;                // 4-dic: cabe ENTERO en el ancho del papel (antes se cortaba)
      if (twS > w * .9) ctx.font = `${Math.floor(150 * w * .9 / twS)}px ${FT.titulo}`;
      ctx.globalAlpha = .9; ctx.fillText(txtS, 0, 0);
      ctx.lineWidth = 9; ctx.lineCap = 'round';
      for (const [yy, cu] of [[78, 10], [100, -8]]) { ctx.beginPath(); ctx.moveTo(-w / 2 + 10, yy); ctx.quadraticCurveTo(0, yy + cu, w / 2 - 10, yy - 6); ctx.stroke(); }
      ctx.restore();
    }
    tex.needsUpdate = true;
  };
  const mat = new THREE.MeshLambertMaterial({ map: tex, emissive: '#2c2010', emissiveMap: tex, emissiveIntensity: .3,
    side: THREE.DoubleSide, transparent: true });
  // --- tira: N tramos, dos vértices por tramo; lo que queda delante del rollo se junta en el frente (sin área)
  const N = 160, pos = new Float32Array((N + 1) * 2 * 3), uv = new Float32Array((N + 1) * 2 * 2), idx = [];
  for (let i = 0; i <= N; i++) { uv.set([0, 1 - i / N, 1, 1 - i / N], i * 4); if (i < N) { const q = i * 2; idx.push(q, q + 2, q + 1, q + 1, q + 2, q + 3); } }
  const geo = new THREE.BufferGeometry(); geo.setIndex(idx);
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  const tira = new THREE.Mesh(geo, mat); tira.receiveShadow = true; tira.renderOrder = 3; tira.frustumCulled = false; scene.add(tira);
  // --- rollo: cilindro con el eje en el costado e; las tapas llevan la espiral del papel enrollado
  const cvT = document.createElement('canvas'); cvT.width = cvT.height = 256; const xt = cvT.getContext('2d');
  xt.fillStyle = '#e8dcbc'; xt.fillRect(0, 0, 256, 256); xt.strokeStyle = 'rgba(110,78,36,.75)'; xt.lineWidth = 3; xt.beginPath();
  for (let k = 0; k < 900; k++) { const an = k * .06, rr = 14 + k * .125; xt.lineTo(128 + Math.cos(an) * rr, 128 + Math.sin(an) * rr); }
  xt.stroke();
  const texT = new THREE.CanvasTexture(cvT); texT.colorSpace = THREE.SRGBColorSpace;
  const matL = new THREE.MeshLambertMaterial({ color: '#eadfc1', transparent: true }), matT = new THREE.MeshLambertMaterial({ map: texT, transparent: true });
  const gR = new THREE.CylinderGeometry(1, 1, ancho * 1.01, 40, 1, false); gR.rotateZ(Math.PI / 2);
  const rollo = new THREE.Mesh(gR, [matL, matT, matT]); rollo.castShadow = true;
  const eje = new THREE.Group(); eje.rotation.y = Math.atan2(-ez, ex); eje.add(rollo); scene.add(eje);
  const sombra = new THREE.Mesh(new THREE.CircleGeometry(.5, 32).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(0,0,0,.7)', 'rgba(0,0,0,0)'), transparent: true, depthWrite: false }));
  sombra.renderOrder = 4; scene.add(sombra);
  // --- altura del papel: suelo en el eje y en los dos filos, con rampa de pendiente máxima (se apoya, no atraviesa)
  let env = null, verEnv = -1;
  const PEND = 1.0, paso = L / N;
  const alturas = () => {
    const raw = [];
    for (let i = 0; i <= N; i++) {
      const s = i / N, u = de[0] + (a[0] - de[0]) * s, v = de[1] + (a[1] - de[1]) * s;
      const du = ex * hw / MAPA, dv = ez * hw / D;
      raw.push(Math.max(suelo(u, v), suelo(clamp(u - du), clamp(v - dv)), suelo(clamp(u + du), clamp(v + dv))));
    }
    env = raw.map((_, i) => { let m = -1e9; for (let j = 0; j <= N; j++) m = Math.max(m, raw[j] - Math.abs(i - j) * paso * PEND); return m; });
    verEnv = verSuelo;
  };
  const hEn = s => { const q = clamp(s) * N, i = Math.min(N - 1, Math.floor(q)), k = q - i; return env[i] * (1 - k) + env[i + 1] * k; };
  const ptoEn = (s, lado) => {
    const u = de[0] + (a[0] - de[0]) * s, v = de[1] + (a[1] - de[1]) * s;
    return [(u - .5) * MAPA + lado * ex * hw, hEn(s) + dy0, (v - .5) * D + lado * ez * hw];
  };
  if (c.ancla) anclasDef[c.ancla] = () => { if (!env) alturas(); const p = ptoEn(.885, 0); return new THREE.Vector3(p[0], p[1] + .2, p[2]); };
  let fAnt = -1;
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1;
    tira.visible = eje.visible = sombra.visible = vis;
    if (!vis) return;
    if (!env || verEnv !== verSuelo) { alturas(); fAnt = -1; }
    const op = claves(c.op, t, 1);
    const f = suave((t - tr) / dur);
    if (Math.abs(f - fAnt) > 1e-5) {
      for (let i = 0; i <= N; i++) {
        const s = Math.min(i / N, f);
        pos.set(ptoEn(s, -1), i * 6); pos.set(ptoEn(s, 1), i * 6 + 3);
      }
      geo.attributes.position.needsUpdate = true; geo.computeVertexNormals(); fAnt = f;
    }
    const rr = Math.sqrt(Math.max(r1 * r1, r0 * r0 - kR * f)), cae = suave5((t - t0) / .3);
    const tl = t - t0 - .3, rebota = tl > 0 ? Math.abs(Math.sin(tl * 13)) * Math.exp(-tl * 10) * .35 : 0;
    const p = ptoEn(f, 0), alturaCaida = (1 - cae) * 3.2 + rebota;
    eje.position.set(p[0], p[1] + rr + alturaCaida, p[2]);
    rollo.scale.set(1, rr, rr);
    rollo.rotation.x = (2 * L / kR) * (r0 - rr);                // gira lo que rueda: ∫ ds / r(s)
    sombra.position.set(p[0], p[1] - .02 + Math.min(.12, alturaCaida * .3), p[2]);
    sombra.scale.set(ancho * 1.15, 1, rr * 2.6 + alturaCaida * .4); sombra.rotation.y = eje.rotation.y;
    sombra.material.opacity = op * (.45 + .3 * (1 - clamp(alturaCaida / 3.2)));
    if (sello) {
      const ts = sello.t ?? 1e9, k = clamp((t - ts) / (sello.dur || .55)), kq = Math.round(k * 40) / 40;
      if (kq !== progSello) { escribe(kq); progSello = kq; }
    }
    mat.opacity = matL.opacity = matT.opacity = op;
  });
}


// ##### er_lugares_pisaste T1 (integrado 4-dic-2026) #####
// ===== T1_alfileres (er_lugares_pisaste, 4-dic-2026, ajustada tras el crítico): 5 capas NUEVAS. Pegar las funciones en el
// nivel superior de atlas.js (por ejemplo, después de capaFacturaRolloF) y las 5 líneas de despacho justo después de
//       else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);
// Solo se AGREGA. Sustituyen a las de la primera versión: guia_gracia_er1 → circulo_tinta_er1 (R51: el rayo de guía es de T7)
// y fantasmas_sangre_er1 → sospechosos_er1 (U10/§6: nada de siluetas). Solo la primera es async (carga los PNG de los
// íconos, como capaModelo): va con await en el despacho. Usan `camera`, `scene`, `actualizables`, `P`, `claves`, `rebote`,
// `suave`, `suave5`, `clamp`, `rnd`, `texturaRadial`, que ya existen. Nombres comprobados: no existen en atlas.js ni en las
// demás tomas del lote (T2-T8).

// ---- DESPACHO (5 líneas) ----






// ---- FUNCIONES ----
// ICONOS_MAPA_ER1 (4-dic-2026, er_lugares_pisaste T1_alfileres: «Elden Ring está LLENO de sitios así»): los íconos ORIGINALES
// del mapa del juego (atlas/iconos/*.png, los de la pantalla de la tecla M) brotan uno a uno, de pie sobre su lugar MEDIDO
// (lugares.json), con un destello dorado al salir. Campos: t0 (primer brote), iconos [{img, u, v, t (local: brota), alto?}], alto (2.4 unidades),
// dy (.15), op (claves), apaga (t local: todos se hunden y se apagan en .5 s), alerta [{i (índice en iconos), t (local)}]: ese
// ícono late en ROJO 1,2 s («y nunca te preguntas qué pasó AHÍ»), pantalla (true: el tamaño sigue a la cámara para que el
// ícono mida lo mismo en pantalla de lejos y de cerca, como en el mapa del juego; `alto` = su alto a 60 unidades de cámara).
async function capaIconosMapaEr1(c) {
  const ld = new THREE.TextureLoader(), alto = c.alto || 2.4;
  const oro = new THREE.Color('#ffe2a8'), rojo = new THREE.Color('#ff3a24');
  const halos = texturaRadial('rgba(255,240,200,1)', 'rgba(255,200,120,0)');
  const items = [];
  for (const it of (c.iconos || [])) {
    const tex = await ld.loadAsync(it.img); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const asp = tex.image.width / Math.max(tex.image.height, 1);
    const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false });
    const s = new THREE.Sprite(mat); s.center.set(.5, 0); s.renderOrder = 10; s.visible = false; scene.add(s);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: halos, color: oro.clone(), transparent: true, depthWrite: false,
      blending: THREE.AdditiveBlending }));
    halo.renderOrder = 9; halo.visible = false; scene.add(halo);
    items.push({ it, s, mat, halo, h: it.alto || alto, asp });
  }
  actualizables.push(t => {
    const op = claves(c.op, t, 1), kA = c.apaga === undefined ? 0 : suave((t - c.apaga) / .5);
    items.forEach((o, i) => {
      const k = (t - (o.it.t ?? c.t0 ?? 0)) / .45, vis = op * (1 - kA);
      o.s.visible = o.halo.visible = k > 0 && vis > .01;
      if (!o.s.visible) return;
      const e = rebote(k) * (1 - .35 * kA);
      let r = 0;
      for (const a of (c.alerta || [])) if (a.i === i && t >= a.t) r = Math.max(r, Math.sin(clamp((t - a.t) / 1.2) * Math.PI));
      const p = P(o.it.u, o.it.v, (c.dy ?? .15) - kA * .6);
      const h = o.h * (c.pantalla === false ? 1 : clamp(camera.position.distanceTo(p) / 60, .45, 2.2)) * e;
      o.s.position.copy(p); o.s.scale.set(h * o.asp, h, 1);
      o.mat.opacity = vis * clamp(k * 3); o.mat.color.setRGB(1, 1 - .7 * r, 1 - .75 * r);
      const fl = Math.exp(-Math.max(k - .25, 0) * 2.2);                 // destello al brotar
      o.halo.position.copy(p); o.halo.position.y += h * .45;
      o.halo.scale.setScalar(Math.max(h, .2 * o.h) * (1.5 + 1.1 * fl + 1.4 * r));
      o.halo.material.color.lerpColors(oro, rojo, r);
      o.halo.material.opacity = vis * (.16 + .55 * fl + .65 * r);
    });
  });
}

// CIRCULO_TINTA_ER1 (4-dic-2026, er_lugares_pisaste T1_alfileres: «mirando el mapa PARA SABER A DÓNDE VAS»): a mano y con
// tinta, alguien rodea su destino en el papel del mapa, como quien marca a dónde va en un mapa de viaje. Es UN trazo de pluma
// que se dibuja en `dur` s: abierto, con la vuelta pasada y un poco en espiral (no es un círculo de compás), grueso en medio y
// afilado en las puntas, con un filo pálido debajo para leerse sobre el dibujo del mapa. No es luz (mezcla normal) ni una ruta.
// Campos: u, v (centro), r (3.0 unidades), achata (1: radio norte-sur / radio este-oeste), giro (grados: dónde arranca el
// trazo; 0 = este, 90 = norte; va en sentido antihorario visto desde arriba), vueltas (1.12), t0, dur (1.1 s), t1 (se apaga en
// .45 s), ancho (.24 unidades), color ('#2a1408'), filo ('#efe2bf'), filoK (.45: opacidad del filo), dy (.05), op (claves),
// semilla.
function capaCirculoTintaEr1(c) {
  const N = 180, r = rnd(c.semilla || 13), R0 = c.r || 3.0, ach = c.achata ?? 1, vueltas = c.vueltas || 1.12;
  const ancho = c.ancho || .24, g0 = (c.giro ?? 60) * Math.PI / 180, f1 = r() * 6, f2 = r() * 6, f3 = r() * 6;
  // el trazo en unidades relativas al centro (x = este, z = sur), su grosor y su normal en el suelo
  const pts = [];
  for (let i = 0; i < N; i++) {
    const s = i / (N - 1), a = g0 + s * vueltas * Math.PI * 2;
    const R = R0 * (1 + .045 * Math.sin(2 * a + f1) + .025 * Math.sin(3 * a + f2)) * (1 + .07 * s);
    const presion = Math.pow(clamp(s / .06), .6) * (1 - .78 * suave((s - .8) / .2)) * (1 + .14 * Math.sin(s * 9 + f3));
    pts.push({ x: Math.cos(a) * R, z: -Math.sin(a) * R * ach, w: ancho * presion });
  }
  pts.forEach((p, i) => {
    const a = pts[Math.max(i - 1, 0)], b = pts[Math.min(i + 1, N - 1)];
    const dx = b.x - a.x, dz = b.z - a.z, l = Math.hypot(dx, dz) || 1;
    p.nx = -dz / l; p.nz = dx / l;
  });
  const cinta = (factor, color, orden) => {
    const pos = new Float32Array(N * 2 * 3), idx = [];
    for (let i = 0; i < N - 1; i++) { const q = i * 2; idx.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setIndex(idx);
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color, transparent: true, depthWrite: false, side: THREE.DoubleSide }));
    m.renderOrder = orden; m.frustumCulled = false; m.visible = false; scene.add(m);
    return { m, pos, factor };
  };
  const filo = cinta(1.8, c.filo || '#efe2bf', 5), tinta = cinta(1, c.color || '#2a1408', 6);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9;
    const env = op * (1 - suave((t - t1) / .45)), prog = suave((t - t0) / (c.dur || 1.1));
    const segs = Math.floor(prog * (N - 1));
    const vis = env > .01 && segs > 0;
    filo.m.visible = tinta.m.visible = vis;
    if (!vis) return;
    const base = P(c.u, c.v, c.dy ?? .05);
    const moja = 1 + .08 * suave((t - t0 - (c.dur || 1.1)) / .5);       // la tinta se abre un poco al secarse
    for (const k of [filo, tinta]) {
      for (let i = 0; i < N; i++) {
        const p = pts[i], w = p.w * k.factor * moja * .5, q = i * 6;
        k.pos[q] = base.x + p.x + p.nx * w; k.pos[q + 1] = base.y; k.pos[q + 2] = base.z + p.z + p.nz * w;
        k.pos[q + 3] = base.x + p.x - p.nx * w; k.pos[q + 4] = base.y; k.pos[q + 5] = base.z + p.z - p.nz * w;
      }
      k.m.geometry.attributes.position.needsUpdate = true;
      k.m.geometry.setDrawRange(0, segs * 6);
    }
    filo.m.material.opacity = env * (c.filoK ?? .45); tinta.m.material.opacity = env * .96;
  });
}

// CHARCOS_SANGRE_ER1 (4-dic-2026, er_lugares_pisaste T1_alfileres: «Hoy el mapa es la ESCENA DEL CRIMEN. CINCO lugares que
// pisaste»): las MANCHAS DE SANGRE de Elden Ring (el charco rojo que deja un jugador al morir, el que al tocarlo enseña cómo
// murió) se derraman sobre cada lugar del crimen y laten en rojo, como en el juego.
// Campos: t0 (la primera), manchas [{u, v, t (local: se derrama), r?, giro?}], r (2.0 unidades), color ('#8a0c0a'), brillo ('#ff2a1a'),
// dy (.06), late (1.6 s: periodo del latido), op (claves), semilla.
function capaCharcosSangreEr1(c) {
  const R0 = c.r || 2.0, late = c.late || 1.6, base = rnd(c.semilla || 5);
  const cRojo = new THREE.Color(c.color || '#8a0c0a');
  const texBrillo = texturaRadial('rgba(255,70,40,1)', 'rgba(255,20,10,0)');
  const textura = sem => {                                              // charco irregular con salpicaduras (determinista)
    const q = rnd(sem), cv = document.createElement('canvas'); cv.width = cv.height = 256;
    const g = cv.getContext('2d');
    g.fillStyle = '#fff'; g.beginPath();
    const f1 = q() * 6, f2 = q() * 6, f3 = q() * 6;
    for (let k = 0; k <= 64; k++) {
      const a = k / 64 * Math.PI * 2, rad = 66 + 16 * Math.sin(a * 3 + f1) + 9 * Math.sin(a * 5 + f2) + 5 * Math.sin(a * 11 + f3);
      const x = 128 + Math.cos(a) * rad, y = 128 + Math.sin(a) * rad;
      if (k) g.lineTo(x, y); else g.moveTo(x, y);
    }
    g.fill();
    for (let k = 0; k < 11; k++) {
      const a = q() * Math.PI * 2, d = 78 + q() * 34, rad = 3 + q() * 10;
      g.beginPath(); g.arc(128 + Math.cos(a) * d, 128 + Math.sin(a) * d, rad, 0, Math.PI * 2); g.fill();
    }
    g.globalCompositeOperation = 'source-in';
    const gr = g.createRadialGradient(128, 128, 0, 128, 128, 120);
    gr.addColorStop(0, 'rgba(255,90,70,1)'); gr.addColorStop(.45, 'rgba(200,30,24,1)'); gr.addColorStop(1, 'rgba(110,8,8,1)');
    g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
  };
  const charcos = (c.manchas || []).map((m, i) => {
    const geo = new THREE.PlaneGeometry(1, 1); geo.rotateX(-Math.PI / 2);
    const mat = new THREE.MeshBasicMaterial({ map: textura(Math.floor(base() * 1e6) + i), color: cRojo.clone().lerp(new THREE.Color('#ffffff'), .35),
      transparent: true, depthWrite: false });
    const mancha = new THREE.Mesh(geo, mat); mancha.renderOrder = 6; mancha.rotation.y = m.giro ?? base() * Math.PI * 2;
    mancha.visible = false; scene.add(mancha);
    const gb = new THREE.PlaneGeometry(1, 1); gb.rotateX(-Math.PI / 2);
    const brillo = new THREE.Mesh(gb, new THREE.MeshBasicMaterial({ map: texBrillo, color: c.brillo || '#ff2a1a', transparent: true,
      depthWrite: false, blending: THREE.AdditiveBlending }));
    brillo.renderOrder = 7; brillo.visible = false; scene.add(brillo);
    return { m, mancha, brillo, fase: base() * 6 };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const o of charcos) {
      const t0 = o.m.t ?? c.t0 ?? 0, k = (t - t0) / .7, vis = op > .01 && k > 0;
      o.mancha.visible = o.brillo.visible = vis;
      if (!vis) continue;
      const R = (o.m.r || R0) * (.15 + .85 * suave5(k) + .06 * Math.sin(clamp(k) * Math.PI));
      const p = P(o.m.u, o.m.v, c.dy ?? .06);
      o.mancha.position.copy(p); o.mancha.scale.set(R * 2, 1, R * 2); o.mancha.material.opacity = op * clamp(k * 2.5) * .95;
      const lat = .5 + .5 * Math.sin((t - t0) / late * Math.PI * 2 + o.fase);
      o.brillo.position.copy(p); o.brillo.position.y += .02; o.brillo.scale.set(R * 3.6, 1, R * 3.6);
      o.brillo.material.opacity = op * clamp(k) * (.35 + .4 * lat + .6 * Math.exp(-k * 1.5));
    }
  });
}

// BRILLO_OCULTO_ER1 (4-dic-2026, er_lugares_pisaste T1_alfileres: «una PRUEBA ESCONDIDA en la descripción de un objeto»): el
// brillo del objeto que se recoge en Elden Ring, pero saliendo DE DEBAJO del mapa (Nokron está bajo tierra): primero la luz
// se filtra por el papel en un disco que crece, luego el destello sube a través del mapa (el papel lo tapa mientras está
// debajo), flota y chispea. Campos: u, v, t0, t1 (local: se apaga en .5 s), color ('#fff1c9'), halo ('#ffcf6a'), tam (1.0),
// dy (.9: altura donde flota), op (claves), semilla.
function capaBrilloOcultoEr1(c) {
  const tam = c.tam || 1.0, r = rnd(c.semilla || 23);
  const disco = new THREE.Mesh((() => { const g = new THREE.PlaneGeometry(1, 1); g.rotateX(-Math.PI / 2); return g; })(),
    new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(255,236,180,1)', 'rgba(255,190,90,0)'), color: c.halo || '#ffcf6a',
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  disco.renderOrder = 7; disco.visible = false; scene.add(disco);
  const nucleo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,255,255,1)', 'rgba(255,240,200,0)'),
    color: c.color || '#fff1c9', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,214,130,.9)', 'rgba(255,170,60,0)'),
    color: c.halo || '#ffcf6a', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  nucleo.renderOrder = 9; halo.renderOrder = 8; nucleo.visible = halo.visible = false; scene.add(nucleo); scene.add(halo);
  const chispas = [];
  for (let i = 0; i < 7; i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,250,230,1)', 'rgba(255,220,150,0)'),
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
    s.renderOrder = 9; s.visible = false; scene.add(s);
    chispas.push({ s, a: r() * Math.PI * 2, rad: .35 + r() * .5, vel: .6 + r() * .9, fase: r() * 6, alto: r() * .9 });
  }
  const luz = new THREE.PointLight(c.halo || '#ffcf6a', 0, 14, 1.6); scene.add(luz);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, x = t - t0;
    const fin = 1 - suave((t - t1) / .5), env = op * fin;
    const base = P(c.u, c.v, 0);
    const kD = suave(x / .5);                                           // la luz se filtra por el papel
    disco.visible = env > .01 && x > 0;
    disco.position.copy(base); disco.position.y += .04;
    disco.scale.set(tam * (1 + 3.2 * kD), 1, tam * (1 + 3.2 * kD));
    disco.material.opacity = env * kD * (.55 + .25 * Math.sin(x * 5));
    const kS = suave5((x - .3) / .8);                                   // sube a través del mapa
    const y = -.6 + ((c.dy ?? .9) + .6) * kS + .08 * Math.sin(x * 2.4);
    nucleo.visible = halo.visible = env > .01 && x > .3;
    nucleo.position.copy(base); nucleo.position.y += y; halo.position.copy(nucleo.position);
    const lat = .85 + .15 * Math.sin(x * 7);
    nucleo.scale.setScalar(tam * .7 * lat); halo.scale.setScalar(tam * 2.6 * lat);
    nucleo.material.opacity = env; halo.material.opacity = env * .8;
    luz.position.copy(nucleo.position); luz.intensity = env * kS * 40;
    for (const ch of chispas) {
      const a = ch.a + x * ch.vel, tw = Math.max(0, Math.sin(x * 4 + ch.fase));
      ch.s.visible = nucleo.visible && kS > .5;
      if (!ch.s.visible) continue;
      ch.s.position.set(nucleo.position.x + Math.cos(a) * ch.rad * tam, nucleo.position.y + (ch.alto - .3) * tam, nucleo.position.z + Math.sin(a) * ch.rad * tam);
      ch.s.scale.setScalar(tam * .22 * tw); ch.s.material.opacity = env * tw;
    }
  });
}

// SOSPECHOSOS_ER1 (4-dic-2026, er_lugares_pisaste T1_alfileres: «Y DETRÁS de cada uno, UN CULPABLE»): DETRÁS de cada lugar
// (visto desde la cámara final) se levanta del papel, como un desplegable, una FICHA DE SOSPECHOSO en blanco: cartulina de
// pergamino con doble filete y esquinas; en `pregunta` le cae de golpe un «?» rojo sangre de sello gastado y la ficha acusa el
// golpe. Sin figura, silueta ni brillo de personaje (U10): el culpable todavía no tiene cara ni nombre. La ficha no sigue a la
// cámara: mira hacia `encara` (el giro y la elevación de la cámara del plano en que se lee) y se inclina hacia atrás para
// leerse; lleva sombra de contacto en el papel.
// Campos: lista [{u, v, t (local: se levanta)}], t0 (la primera), ancho (3.8 unidades), alto (5.2), atras (1.8: cuánto detrás
// del punto), encara ([giro, incl] en grados; sin él, la cámara viva), inclina (17: grados que le faltan para encarar la
// cámara de lleno), pregunta (t local: cae el «?»), paso (.12 s entre fichas), color (pergamino '#e8d9b0'), filete
// ('#5a3a1c'), tinta ('#8a0c0a'), dy (.04), op (claves), semilla.
function capaSospechososEr1(c) {
  const AN = c.ancho || 3.8, AL = c.alto || 5.2, r = rnd(c.semilla || 41), paso = c.paso ?? .12;
  const WC = 256, HC = Math.round(256 * AL / AN);
  const lienzo = () => { const cv = document.createElement('canvas'); cv.width = WC; cv.height = HC; return [cv, cv.getContext('2d')]; };
  const ficha = (() => {                                                // cartulina en blanco con doble filete
    const [cv, g] = lienzo();
    const gr = g.createRadialGradient(WC / 2, HC * .45, 10, WC / 2, HC / 2, HC * .7);
    gr.addColorStop(0, '#f3e7c6'); gr.addColorStop(.6, c.color || '#e8d9b0'); gr.addColorStop(1, '#c7b083');
    g.fillStyle = gr; g.fillRect(0, 0, WC, HC);
    for (let k = 0; k < 260; k++) {                                     // grano del papel
      g.fillStyle = `rgba(90,60,25,${(.03 + r() * .07).toFixed(3)})`;
      g.fillRect(r() * WC, r() * HC, 1 + r() * 2, 1 + r() * 2);
    }
    g.strokeStyle = c.filete || '#5a3a1c'; g.lineWidth = 7; g.strokeRect(12, 12, WC - 24, HC - 24);
    g.lineWidth = 2; g.strokeRect(24, 24, WC - 48, HC - 48);
    g.fillStyle = c.filete || '#5a3a1c';
    for (const [x, y] of [[24, 24], [WC - 24, 24], [24, HC - 24], [WC - 24, HC - 24]]) {
      g.beginPath(); g.moveTo(x, y - 9); g.lineTo(x + 9, y); g.lineTo(x, y + 9); g.lineTo(x - 9, y); g.closePath(); g.fill();
    }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
  })();
  const interrog = (() => {                                             // el «?» de sello, con huecos de tinta gastada
    const [cv, g] = lienzo();
    g.font = `bold ${Math.round(HC * .62)}px Georgia, "Times New Roman", serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillStyle = c.tinta || '#8a0c0a'; g.fillText('?', WC / 2, HC * .53);
    g.globalCompositeOperation = 'destination-out';
    for (let k = 0; k < 140; k++) {
      g.fillStyle = `rgba(0,0,0,${(.25 + r() * .6).toFixed(3)})`;
      g.beginPath(); g.arc(r() * WC, r() * HC, .8 + r() * 2.6, 0, Math.PI * 2); g.fill();
    }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
  })();
  const sombraTex = texturaRadial('rgba(20,10,4,1)', 'rgba(20,10,4,0)');
  const plano = (w, h) => { const g = new THREE.PlaneGeometry(w, h); g.translate(0, h / 2, 0); return g; };   // bisagra abajo
  const fs = (c.lista || []).map((f, i) => {
    const grp = new THREE.Group(), piv = new THREE.Group(); grp.add(piv); grp.visible = false; scene.add(grp);
    const carta = new THREE.Mesh(plano(AN, AL), new THREE.MeshBasicMaterial({ map: ficha, transparent: true, depthWrite: false,
      side: THREE.DoubleSide }));
    carta.renderOrder = 10; piv.add(carta);
    const q = new THREE.Mesh(plano(AN, AL), new THREE.MeshBasicMaterial({ map: interrog, transparent: true, depthWrite: false }));
    q.renderOrder = 11; q.position.z = .03; q.visible = false; piv.add(q);
    const gs = new THREE.PlaneGeometry(1, 1); gs.rotateX(-Math.PI / 2);
    const sombra = new THREE.Mesh(gs, new THREE.MeshBasicMaterial({ map: sombraTex, transparent: true, depthWrite: false }));
    sombra.renderOrder = 8; sombra.visible = false; scene.add(sombra);
    return { f, i, grp, piv, carta, q, sombra, fase: r() * 6 };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const o of fs) {
      const k = (t - (o.f.t ?? c.t0 ?? 0)) / .55, vis = op > .01 && k > 0;
      o.grp.visible = o.sombra.visible = vis;
      if (!vis) continue;
      const p0 = P(o.f.u, o.f.v, c.dy ?? .04);
      let dx, dz, elev;                                                 // hacia dónde mira la ficha (y su «detrás»)
      if (c.encara) {
        const g = c.encara[0] * Math.PI / 180; dx = Math.sin(g); dz = Math.cos(g); elev = c.encara[1] * Math.PI / 180;
      } else {
        dx = camera.position.x - p0.x; dz = camera.position.z - p0.z;
        const l = Math.hypot(dx, dz) || 1; elev = Math.atan2(camera.position.y - p0.y, l); dx /= l; dz /= l;
      }
      const atras = c.atras ?? 1.8;
      o.grp.position.set(p0.x - dx * atras, p0.y, p0.z - dz * atras);
      o.grp.rotation.y = Math.atan2(dx, dz);
      const kq = c.pregunta === undefined ? -1 : (t - c.pregunta - o.i * paso) / .35;
      const golpe = kq > 0 ? Math.sin(clamp(kq * 1.6) * Math.PI) * Math.exp(-kq * 1.2) : 0;
      const final = -(elev - (c.inclina ?? 17) * Math.PI / 180);       // inclinada hacia atrás para leerse
      o.piv.rotation.x = -Math.PI / 2 + (final + Math.PI / 2) * rebote(k) - .16 * golpe + .015 * Math.sin(t * 1.3 + o.fase);
      const e = .82 + .18 * suave(k * 1.5);
      o.piv.scale.set(e, e, 1);
      o.carta.material.opacity = op * clamp(k * 5);
      o.q.visible = kq > 0;
      if (o.q.visible) {
        const s = 1 + .55 * (1 - suave(kq));                            // el sello cae de más grande y asienta
        o.q.scale.set(s, s, 1); o.q.position.y = -AL * (s - 1) / 2; o.q.material.opacity = op * clamp(kq * 3);
      }
      const de = clamp(k * 2);                                          // sombra de contacto, detrás de la bisagra
      o.sombra.position.set(o.grp.position.x - dx * AL * .22, p0.y + .02, o.grp.position.z - dz * AL * .22);
      o.sombra.rotation.y = o.grp.rotation.y; o.sombra.scale.set(AN * 1.35, 1, AL * .7);
      o.sombra.material.opacity = op * de * .42;
    }
  });
}

// ##### er_lugares_pisaste T2 (integrado 4-dic-2026) #####
// ====== er_lugares_pisaste T2_capilla (4-dic-2026): capas nuevas del kit · charco_sangre_t2c, botin_t2c

// CHARCO DE SANGRE (4-dic-2026, er_lugares_pisaste T2_capilla «tirada contra el muro, en un charco de su propia sangre»):
// mancha de sangre que SE EXTIENDE por el suelo (papel o cara de losa) desde un punto. El borde es lobulado y cada lóbulo
// avanza a su ritmo (un líquido que busca camino); casi todo se extiende al principio (ease-out) y a `dur` se para. Más
// oscura y espesa en el centro, más viva en lo delgado, con el filo que se seca más oscuro y un reflejo húmedo. Plano
// pegado al suelo, mezcla normal (se lee rojo sangre sobre el pergamino), por DEBAJO de rutas, tizas y huellas.
// Solo depende de t (determinista).
// c: u, v, radio (.35 u, radio medio al final), alarga (1.25: se estira a lo largo de `giro`), giro (grados, 0 = este-oeste),
// t0, dur (3.5 s), t1 (se seca y apaga en .6 s; sin t1 se queda), color ('#6a0c0c'), borde ('#2a0404'),
// brillo (.5: reflejo húmedo), semilla (7), op (claves), dy (.04), ancla
function capaCharcoSangreT2c(c) {
  const R = c.radio ?? .35, al = Math.max(c.alarga ?? 1.25, .3), S = R * Math.max(al, 1) * 1.6 + .06;
  const r = rnd(c.semilla || 7), fases = [], amps = [], ritmo = [];
  for (let i = 0; i < 6; i++) { fases.push(r() * 6.2832); amps.push(.03 + r() * .05); ritmo.push(r()); }
  const U = { uK: { value: 0 }, uS: { value: S }, uR: { value: R }, uAl: { value: al }, uOp: { value: 1 }, uT: { value: 0 },
              uCol: { value: _col(c.color, '#6a0c0c') }, uBor: { value: _col(c.borde, '#2a0404') }, uBri: { value: c.brillo ?? .5 },
              uF: { value: fases }, uA: { value: amps }, uV: { value: ritmo } };
  const m = new THREE.Mesh(new THREE.PlaneGeometry(S * 2, S * 2), new THREE.ShaderMaterial({ uniforms: U, transparent: true,
    depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    vertexShader: 'varying vec2 vP; uniform float uS; void main(){ vP = (uv * 2. - 1.) * uS; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `varying vec2 vP; uniform float uK, uR, uAl, uOp, uT, uBri; uniform float uF[6]; uniform float uA[6]; uniform float uV[6];
      uniform vec3 uCol, uBor;
      void main(){
        vec2 q = vec2(vP.x / uAl, vP.y);
        float a = atan(q.y, q.x), d = length(q);
        float forma = 1., lag = 0.;
        for (int i = 0; i < 6; i++) {
          float n = float(i) + 2.;
          forma += uA[i] * sin(n * a + uF[i]);
          lag += (uV[i] - .5) * .5 * sin((float(i) + 1.) * a + uF[i] * 1.7);     // por dónde avanza antes el líquido
        }
        forma += .025 * sin(13. * a + uF[0] * 3.);                               // filo menudo
        float k = 1. - pow(1. - uK, 2.2 + 1.6 * clamp(lag + .5, 0., 1.));        // cada lado llega a 1 a su ritmo
        float rr = uR * forma * k;
        float w = .012;
        float dentro = (1. - smoothstep(rr - w, rr + w, d)) * step(.002, k);     // bordes de smoothstep en orden (GLSL)
        float filo = smoothstep(rr - .055, rr - .004, d);                       // el borde que se seca
        vec3 col = mix(uCol * .62, uCol * 1.22, smoothstep(.15 * rr, rr, d));    // espesa en el centro, viva en lo delgado
        col = mix(col, uBor, filo * .85);
        vec2 h = (vP - vec2(-.28 * uR, .22 * uR)) / vec2(.42 * uR * uAl, .13 * uR);
        float brillo = exp(-dot(h, h)) * uBri * (.85 + .15 * sin(uT * 1.3)) * (1. - filo) * k;
        col += vec3(1., .82, .78) * brillo * .55;
        gl_FragColor = vec4(col, dentro * .93 * uOp);
        #include <colorspace_fragment>
      }` }));
  m.rotation.set(-Math.PI / 2, 0, (c.giro || 0) * Math.PI / 180); m.renderOrder = 4; m.frustumCulled = false; m.visible = false;
  scene.add(m);
  if (c.ancla) anclasDef[c.ancla] = () => m.position.clone().add(new THREE.Vector3(0, .5, 0));
  actualizables.push(t => {
    const t0 = c.t0 || 0, dur = c.dur || 3.5, t1 = c.t1 ?? 1e9;
    const op = claves(c.op, t, 1) * (t > t1 ? 1 - suave((t - t1) / .6) : 1);
    m.visible = t >= t0 && op > .01; if (!m.visible) return;
    U.uK.value = clamp((t - t0) / dur); U.uT.value = t; U.uOp.value = op; m.position.copy(P(c.u, c.v, c.dy ?? .04));
  });
}

// BOTÍN (4-dic-2026, er_lugares_pisaste T2_capilla «lo que llevaba encima»): el brillo de objeto recogible de Elden Ring
// encima de un cuerpo: núcleo blanco cálido que late, halo dorado que respira, motas que suben despacio en espiral y una luz
// cálida de verdad que alumbra el suelo (y el charco) alrededor. Entra con un destello (crece 1,6× y se asienta en .6 s).
// Sprites aditivos (no tapan el mapa: lo encienden). Solo depende de t (determinista).
// c: u, v, dy (.35 u sobre el suelo), t0, t1 (se apaga en .4 s), tam (.35 u = núcleo; el halo mide 2,4×), color ('#fff4d6'),
// halo ('#ffd27a'), motas (9, máx. 16), intensidad (luz, 6), alcance (luz, 3.5 u), semilla (11), op (claves), ancla
function capaBotinT2c(c) {
  const tam = c.tam || .35, n = Math.min(c.motas ?? 9, 16), r = rnd(c.semilla || 11);
  const rgba = (hex, a) => { let h = String(hex || '#ffffff').replace('#', ''); if (h.length === 3) h = [...h].map(x => x + x).join('');
    const q = parseInt(h, 16); return `rgba(${q >> 16 & 255},${q >> 8 & 255},${q & 255},${a})`; };     // sRGB tal cual (sin pasar por THREE.Color)
  const spr = (tex, ord) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, blending: THREE.AdditiveBlending,
    depthWrite: false, transparent: true })); s.renderOrder = ord; s.visible = false; scene.add(s); return s; };
  const texN = texturaRadial(rgba(c.color || '#fff4d6', 1), rgba(c.color || '#fff4d6', 0));
  const texH = texturaRadial(rgba(c.halo || '#ffd27a', .85), rgba(c.halo || '#ffd27a', 0));
  const halo = spr(texH, 8), nucleo = spr(texN, 9);
  const motas = [];
  for (let i = 0; i < n; i++) motas.push({ s: spr(texN, 9), fase: r(), ang: r() * 6.2832, rad: .08 + r() * .14, alto: .5 + r() * .5,
                                            tam: .05 + r() * .05, vel: .45 + r() * .35 });
  const luz = new THREE.PointLight(c.halo || '#ffd27a', 0, c.alcance || 3.5, 1.5); scene.add(luz);
  if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, (c.dy ?? .35) + .3);
  actualizables.push(t => {
    const t0 = c.t0 || 0, t1 = c.t1 ?? 1e9;
    const k = suave((t - t0) / .5) * (t > t1 ? 1 - suave((t - t1) / .4) : 1) * claves(c.op, t, 1);
    const vivo = t >= t0 && k > .01;
    halo.visible = nucleo.visible = vivo; luz.intensity = vivo ? k * (c.intensidad ?? 6) * (1 + .12 * Math.sin(t * 4.1)) : 0;
    for (const q of motas) q.s.visible = vivo;
    if (!vivo) return;
    const C = P(c.u, c.v, c.dy ?? .35), e = t - t0, flash = 1 + .6 * Math.exp(-e * 5);
    nucleo.position.copy(C); halo.position.copy(C); luz.position.copy(C).y += .25;
    nucleo.scale.setScalar(tam * flash * (1 + .1 * Math.sin(t * 6.3))); nucleo.material.opacity = k;
    halo.scale.setScalar(tam * 2.4 * flash * (1 + .07 * Math.sin(t * 2.2))); halo.material.opacity = k * .8;
    for (const q of motas) {
      const x = ((e * q.vel + q.fase) % 1 + 1) % 1, a = q.ang + x * 2.4;              // sube en espiral y vuelve a nacer
      q.s.position.set(C.x + Math.cos(a) * q.rad * (1 - .4 * x), C.y - .1 + x * q.alto, C.z + Math.sin(a) * q.rad * (1 - .4 * x));
      q.s.scale.setScalar(q.tam * (1 - .5 * x)); q.s.material.opacity = k * Math.sin(Math.PI * x) * .9;
    }
  });
}

// --- registro (pegar en el despacho de capas de atlas.js, justo después de la línea
//     «else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);»):

// ##### er_lugares_pisaste T3 (integrado 4-dic-2026) #####
// ===== 1) Funciones: pegarlas a nivel superior de nucleo/atlas3d/atlas.js, junto a las demás capas propias de toma
//          (por ejemplo después de capaAnillosPuestoT3). Cierran con «}» en la columna 0, como pide chequeo.py.
// ASPAS DE DOMINULA (4-dic-2026, videos/er_lugares_pisaste T3_dominula, ★ «Molinos que giran»): sobre cada molino DIBUJADO
// en el mapa brota una torrecita de piedra con cuatro aspas de celosía que giran. Sigue al suelo en cada cuadro (losa,
// diorama, papel), así que sube y baja con ellos. molinos [[u, v, escala?, eje? (grados; 0 = las aspas miran al sur)]],
// alto (.34 = altura del eje), largo (.2 = aspa), t0 (brotan, escalonados .12 s), dur (.8), vel (claves en vueltas/s; el
// ángulo es su integral EXACTA, el mismo aunque el render se salte cuadros), eje (grados, a todos), color ('#4a3626',
// madera), tela ('#cdbb94', celosía), piedra ('#8d8678'), op (claves), semilla.
function capaAspasDominulaT3(c) {
  const r = rnd(c.semilla || 31), H = c.alto ?? .34, L = c.largo ?? .2, t0 = c.t0 || 0, dur = c.dur || .8;
  const cv = document.createElement('canvas'); cv.width = 32; cv.height = 128;          // celosía: se ve el mapa a través
  const g = cv.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, 32, 128); g.fillStyle = '#fff';
  g.fillRect(0, 0, 32, 5); g.fillRect(0, 123, 32, 5); g.fillRect(0, 0, 4, 128); g.fillRect(28, 0, 4, 128); g.fillRect(14, 0, 3, 128);
  for (let y = 14; y < 120; y += 14) g.fillRect(0, y, 32, 3);
  const tex = new THREE.CanvasTexture(cv);
  const mPalo = new THREE.MeshLambertMaterial({ color: c.color || '#4a3626' });
  const mTela = new THREE.MeshLambertMaterial({ color: c.tela || '#cdbb94', alphaMap: tex, alphaTest: .5, side: THREE.DoubleSide });
  const mPiedra = new THREE.MeshLambertMaterial({ color: c.piedra || '#8d8678', flatShading: true });
  const gPalo = new THREE.BoxGeometry(L * .08, L, L * .08); gPalo.translate(0, L / 2, 0);        // radio: del eje hacia +Y
  const gTela = new THREE.PlaneGeometry(L * .32, L * .78); gTela.translate(L * .2, L * .58, 0);  // panel a un lado del radio
  const gTorre = new THREE.CylinderGeometry(.05, .08, 1, 8); gTorre.translate(0, .5, 0);
  const gCubo = new THREE.SphereGeometry(L * .1, 8, 6);
  const mol = (c.molinos || []).map(([u, v, esc, eje], i) => {
    const raiz = new THREE.Group(), rotor = new THREE.Group(); scene.add(raiz);
    const torre = new THREE.Mesh(gTorre, mPiedra); torre.castShadow = true; torre.receiveShadow = true; raiz.add(torre);
    rotor.position.z = .06; raiz.add(rotor);
    const cubo = new THREE.Mesh(gCubo, mPalo); cubo.castShadow = true; rotor.add(cubo);
    for (let k = 0; k < 4; k++) {
      const brazo = new THREE.Group(); brazo.rotation.z = k * Math.PI / 2;
      const p = new THREE.Mesh(gPalo, mPalo), tl = new THREE.Mesh(gTela, mTela);
      p.castShadow = true; tl.castShadow = true; brazo.add(p, tl); rotor.add(brazo);
    }
    return { raiz, rotor, torre, u, v, esc: esc || 1, eje: ((eje ?? 0) + (c.eje || 0)) * Math.PI / 180, fase: r() * 6.283, ret: i * .12 };
  });
  const vueltas = (k, t) => {                // ∫ claves(vel) dt: por tramo smoothstep, ∫0^X S = X³ − X⁴/2
    if (k === undefined || k === null) return 0;
    if (typeof k === 'number') return k * t;
    if (t <= k[0][0]) return k[0][1] * t;
    let s = k[0][1] * k[0][0];
    for (let i = 0; i < k.length - 1; i++) {
      const [a, va] = k[i], [b, vb] = k[i + 1];
      if (t <= b) { const h = Math.max(b - a, 1e-6), X = (t - a) / h; return s + (t - a) * va + (vb - va) * h * (X * X * X - X * X * X * X / 2); }
      s += (b - a) * (va + vb) / 2;
    }
    const [tl, vl] = k[k.length - 1]; return s + (t - tl) * vl;
  };
  actualizables.push(t => {
    const op = claves(c.op, t, 1), ang = vueltas(c.vel, t) * 2 * Math.PI;
    for (const m of mol) {
      const k = suave5((t - t0 - m.ret) / dur), vis = k > .002 && op > .01;
      m.raiz.visible = vis; if (!vis) continue;
      m.raiz.position.copy(P(m.u, m.v, -.02)); m.raiz.rotation.y = m.eje;
      const s = m.esc * op, ka = suave5((t - t0 - m.ret - dur * .45) / (dur * .6));
      m.torre.scale.set(s, Math.max(k, .01) * H * m.esc, s);
      m.rotor.position.y = k * H * m.esc;
      m.rotor.scale.setScalar(Math.max(ka, .001) * s);
      m.rotor.rotation.z = m.fase - ang;
    }
  });
}

// MANCHA DE SANGRE (4-dic-2026, videos/er_lugares_pisaste T3_dominula, ★ «Ligeramente manchado de sangre»): mancha roja
// plana sobre el papel que se extiende desde un punto, con borde irregular y salpicaduras sueltas que llegan después.
// Se revela con alphaTest sobre un campo de «llegada» (0 en el centro, 1 en el borde de la mancha principal, hasta 1.35
// las salpicaduras): nítida a cualquier distancia y con luz y sombras del sol (Lambert). u, v (centro), radio (1.2,
// unidades del borde principal), crece (claves 0 → 1 = mancha entera, 1.4 = con salpicaduras), t0 (desde cuándo se ve),
// gotas (14), poligono (opcional: dentro se extiende antes, fuera se frena), color ('#6e0b0e', centro cuajado), color2
// ('#a3161a', borde fresco), dy (.03), op (claves; < .01 la esconde), semilla.
function capaManchaSangreT3(c) {
  const r = rnd(c.semilla || 13), R = c.radio || 1.2, N = 512, ext = 1.45;
  const arm = []; for (let i = 0; i < 7; i++) arm.push([1 + Math.floor(r() * 9), r() * 6.283, .03 + r() * .08]);
  const gotas = []; for (let i = 0; i < (c.gotas ?? 14); i++) { const a = r() * 6.283, d = 1.03 + r() * .32; gotas.push([Math.cos(a) * d, Math.sin(a) * d, .02 + r() * .05, d]); }
  const alfa = new Uint8Array(N * N * 4), color = new Uint8Array(N * N * 4);
  const c1 = _col(c.color, '#6e0b0e'), c2 = _col(c.color2, '#a3161a');
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const px = (x / (N - 1) * 2 - 1) * ext, py = (y / (N - 1) * 2 - 1) * ext, a = Math.atan2(py, px);   // +py = norte
    let borde = 1; for (const [f, ph, amp] of arm) borde += amp * Math.sin(f * a + ph);
    let f = Math.hypot(px, py) / borde;
    for (const [gx, gy, gr, gd] of gotas) { const dd = Math.hypot(px - gx, py - gy); if (dd < gr) f = Math.min(f, gd + dd / gr * .05); }
    if (c.poligono) f *= dentro(c.poligono, c.u + px * R / MAPA, c.v - py * R / D) ? .84 : 1.14;
    const q = clamp(1 - f / 1.5), k = (y * N + x) * 4, m = suave((f - .45) / .55), ruido = .9 + .1 * Math.sin(px * 37 + py * 23) * Math.sin(py * 41 - px * 17);
    alfa[k] = alfa[k + 1] = alfa[k + 2] = Math.round(q * 255); alfa[k + 3] = 255;
    color[k] = Math.round((c1.r + (c2.r - c1.r) * m) * 255 * ruido); color[k + 1] = Math.round((c1.g + (c2.g - c1.g) * m) * 255 * ruido);
    color[k + 2] = Math.round((c1.b + (c2.b - c1.b) * m) * 255 * ruido); color[k + 3] = 255;
  }
  const tA = new THREE.DataTexture(alfa, N, N, THREE.RGBAFormat); tA.needsUpdate = true;
  const tC = new THREE.DataTexture(color, N, N, THREE.RGBAFormat); tC.colorSpace = THREE.SRGBColorSpace; tC.needsUpdate = true;
  const mat = new THREE.MeshLambertMaterial({ map: tC, alphaMap: tA, alphaTest: .999, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 });
  const geo = new THREE.PlaneGeometry(2 * R * ext, 2 * R * ext); geo.rotateX(-Math.PI / 2);   // uv.y = 1 al norte (−Z)
  const m = new THREE.Mesh(geo, mat); m.receiveShadow = true; m.renderOrder = 4; m.visible = false; scene.add(m);
  const t0 = c.t0 || 0;
  actualizables.push(t => {
    const k = clamp(claves(c.crece, t, 0), 0, 1.5), op = claves(c.op, t, 1);
    m.visible = t >= t0 && k > .005 && op > .01; if (!m.visible) return;
    m.position.copy(P(c.u, c.v, claves(c.dy, t, .03)));
    mat.alphaTest = clamp(1 - k / 1.5, .002, .999);
  });
}

// ===== 2) Registro: en el despacho de capas, después de
//      else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);

// ##### er_lugares_pisaste T4 (integrado 4-dic-2026) #####
// PAPEL QUE SE DESHACE EN ESTRELLAS (4-dic-2026, er_lugares_pisaste T4_nokron: «Bajo Necrolimbo hay otro mundo… algo que no
// debería estar ahí. Un cielo estrellado. Bajo tierra»). Sin bisagra, sin rendija y sin portazo: el papel de una región
// (su contorno REAL, `poligono` [[u, v]]) primero se vuelve TRANSLÚCIDO (`op` 0-1: se trasluce el mapa de abajo, como una
// hoja a contraluz) y luego se DESHACE en polvo de estrellas (`sale` 0-1.08: el frente avanza desde `origen` [u, v] con
// ruido; cada mota se enciende, sube `sube` unidades y se apaga en `vida` s). Si `sale` vuelve a bajar, las motas CAEN (.8 s)
// y se posan justo cuando el papel se REHACE en su sitio (de fuera hacia `origen`). Por la boca se ve `fondo` (el mapa
// subterráneo ORIGINAL, mismo marco u,v que el papel) a la hondura −`dy`, con perspectiva de verdad: es una VENTANA CON
// PARALAJE calculada en el shader (la malla es plana, a ras del papel: no sube geometría ni hay paredes); bajo la cornisa
// el suelo queda en sombra; mientras solo se trasluce, las partes claras del mapa de abajo encienden el papel. Entre la boca y el
// suelo cuelga un cielo de estrellas a la altura `techo` (y < 0) que titila. `gris` (0-1) = el cielo deja de titilar y
// asoma la roca entre las estrellas: es falso. `oscuro` (0-1) = las estrellas se apagan una a una con un último destello y
// el suelo se vuelve ceniza. `crecer` [t0, t1] = círculo de invocación en el SUELO, en `centro` [u, v] (`radio`, `color3`).
// Campos: poligono, fondo, origen, op, sale, dy (claves, negativo; -2.2), techo (-1), intensidad (claves: brillo de las
// estrellas; 1), brilloK (claves: brillo del frente; 1), tinteK (claves: el frente pasa de `color` a `color2`), gris,
// oscuro, crecer, centro, radio (1.3), color3 ('#96baff'), color ('#cfe0ff'), color2 ('#ffd27a'), tinteFondo ('#c4d0f2'),
// exposicion (1.7: el mapa subterráneo del juego es oscuro; solo brillo, sin tocar su dibujo),
// paso (.5: rejilla del cielo en unidades), densidad (.42: fracción de celdas con estrella), filo (.018: ancho del frente),
// motas (650), sube (2), vida (1.5), semilla, t0, t1, anclas {id: [u, v, alto sobre el suelo]} (siguen a `dy`; nulas con la
// boca cerrada), anclaCielo (id: el centro del cielo colgado). Tiempos en segundos LOCALES (toma() convierte op, sale, dy,
// intensidad, brilloK, tinteK, gris, oscuro, crecer, t0 y t1).
// Sin depthWrite: el papel sigue escribiendo su profundidad (el desenfoque trata la boca como papel). Nada opaco debe ir
// por debajo de y = 0 dentro del contorno: el papel lo taparía (lo de abajo vive en el shader).
async function capaPapelEstrellasT4N(c) {
  const pol = c.poligono, sem = c.semilla || 404, r = rnd(sem);
  const X = u => (u - .5) * MAPA, Z = v => (v - .5) * D;
  const [oU, oV] = c.origen || centroide(pol), oX = X(oU), oZ = Z(oV);
  const [aU, aV] = c.centro || [oU, oV], cX = X(aU), cZ = Z(aV);
  let R = 1; for (const [u, v] of pol) R = Math.max(R, Math.hypot(X(u) - oX, Z(v) - oZ));
  const u0 = Math.min(...pol.map(p => p[0])), u1 = Math.max(...pol.map(p => p[0]));
  const v0 = Math.min(...pol.map(p => p[1])), v1 = Math.max(...pol.map(p => p[1]));
  const mx0 = X(u0) - (X(u1) - X(u0)) * .45, mx1 = X(u1) + (X(u1) - X(u0)) * .45;
  const mz0 = Z(v0) - (Z(v1) - Z(v0)) * .45, mz1 = Z(v1) + (Z(v1) - Z(v0)) * .45;
  // máscara del contorno difuminada (~.5 u): labio de la boca y sombra de la cornisa sobre el suelo
  const MW = 1024, MH = Math.max(64, Math.round(MW * (mz1 - mz0) / (mx1 - mx0)));
  const cv = document.createElement('canvas'); cv.width = MW; cv.height = MH;
  const g = cv.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, MW, MH);
  g.filter = `blur(${Math.max(2, .5 * MW / (mx1 - mx0)).toFixed(1)}px)`; g.fillStyle = '#fff'; g.beginPath();
  pol.forEach(([u, v], i) => { const x = (X(u) - mx0) / (mx1 - mx0) * MW, y = (Z(v) - mz0) / (mz1 - mz0) * MH; if (i) g.lineTo(x, y); else g.moveTo(x, y); });
  g.closePath(); g.fill(); g.filter = 'none';
  const texM = new THREE.CanvasTexture(cv); texM.wrapS = texM.wrapT = THREE.ClampToEdgeWrapping;
  const texF = await new THREE.TextureLoader().loadAsync(c.fondo);
  texF.colorSpace = THREE.SRGBColorSpace; texF.anisotropy = 16;
  const col = _col(c.color, '#cfe0ff'), col2 = _col(c.color2, '#ffd27a');
  const U = {
    tF: { value: texF }, tM: { value: texM }, uMc: { value: new THREE.Vector4(mx0, mz0, mx1, mz1) },
    uMapa: { value: MAPA }, uD: { value: D }, uH: { value: 2.2 }, uHs: { value: Math.max(-(c.techo ?? -1), .1) },
    uS: { value: 0 }, uOp: { value: 0 }, uK: { value: 1 }, uTk: { value: 0 }, uI: { value: 1 }, uGris: { value: 0 },
    uOsc: { value: 0 }, uT: { value: 0 }, uR: { value: R }, uSem: { value: (sem % 97) * .731 }, uW: { value: c.filo ?? .018 },
    uO: { value: new THREE.Vector2(oX, oZ) }, uCol: { value: col }, uCol2: { value: col2 },
    uTinte: { value: _col(c.tinteFondo, '#c4d0f2') }, uAn: { value: new THREE.Vector4(cX, cZ, 0, 0) },
    uAnC: { value: _col(c.color3, '#96baff') }, uPaso: { value: c.paso || .5 }, uDens: { value: c.densidad ?? .42 },
    uExp: { value: c.exposicion ?? 1.7 } };
  const fs = `varying vec3 vW;
    uniform sampler2D tF, tM; uniform vec4 uMc, uAn;
    uniform float uMapa, uD, uH, uHs, uS, uOp, uK, uTk, uI, uGris, uOsc, uT, uR, uSem, uW, uPaso, uDens, uExp;
    uniform vec2 uO; uniform vec3 uCol, uCol2, uTinte, uAnC;
    float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    float ruido(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
      return mix(mix(h21(i), h21(i + vec2(1., 0.)), f.x), mix(h21(i + vec2(0., 1.)), h21(i + vec2(1., 1.)), f.x), f.y); }
    float fbm(vec2 p){ float s = 0., a = .5; for (int i = 0; i < 4; i++){ s += a * ruido(p); p = p * 2.03 + 17.1; a *= .5; } return s; }
    float masc(vec2 xz){ vec2 q = (xz - uMc.xy) / (uMc.zw - uMc.xy);
      if (q.x <= 0. || q.y <= 0. || q.x >= 1. || q.y >= 1.) return 0.;
      return texture2D(tM, vec2(q.x, 1. - q.y)).r; }
    vec2 golpe(vec3 p, vec3 v, float h){ return p.xz + v.xz * ((p.y + h) / max(-v.y, .06)); }
    vec3 cielo(vec2 xz){
      vec2 gi = floor(xz / uPaso); vec3 acc = vec3(0.);
      vec3 cs = mix(vec3(.82, .9, 1.), vec3(1., .9, .7), uGris);
      for (int dx = -1; dx <= 1; dx++) for (int dz = -1; dz <= 1; dz++){
        vec2 ce = gi + vec2(float(dx), float(dz));
        float r1 = h21(ce + uSem), r2 = h21(ce * 1.7 + 3.1 + uSem), r3 = h21(ce * 2.3 + 7.7 + uSem), rk = h21(ce * 3.9 + 1.3 + uSem);
        if (r1 > uDens) continue;
        vec2 sp = (ce + vec2(r2, r3)) * uPaso;
        float big = 1. - step(.045, r1);
        float rad = mix(.03, .065, r3) + big * .045;
        vec2 d = xz - sp; float d2 = dot(d, d);
        float tw = mix(.5 + .5 * sin(uT * (1.2 + 2.6 * r2) + rk * 40.), 1., uGris);
        float x = uOsc * 1.08 - rk;
        float vivo = 1. - smoothstep(-.005, .02, x), fl = exp(-x * x / .0012) * step(.001, uOsc) * 2.5;
        float nucleo = exp(-d2 / (rad * rad)), halo = .22 * exp(-d2 / (rad * rad * 10.));
        float cruz = big * .6 * (exp(-abs(d.x) / .01) * exp(-abs(d.y) / (rad * 3.)) + exp(-abs(d.y) / .01) * exp(-abs(d.x) / (rad * 3.)));
        acc += cs * (nucleo + halo + cruz) * (.55 + .45 * tw) * (vivo + fl);
      }
      return acc;
    }
    void main(){
      vec3 p = vW, v = normalize(p - cameraPosition);
      float m0 = masc(p.xz);
      float f = clamp(.58 * length(p.xz - uO) / uR + .42 * fbm(p.xz * .35 + uSem), 0., 1.);
      float e = uS - f, abre = smoothstep(0., .012, e), qf = (e + uW * .3) / uW;
      float frente = exp(-qf * qf) * smoothstep(0., .03, uS) * uK;
      if (abre < .002 && uOp < .002 && frente < .003) discard;
      vec2 xf = golpe(p, v, uH);
      vec3 cf = texture2D(tF, vec2(xf.x / uMapa + .5, .5 - xf.y / uD)).rgb;
      float mf = masc(xf);
      cf *= uTinte * uExp * mix(.22, 1., smoothstep(.2, .8, mf));
      float lf = dot(cf, vec3(.3, .55, .15));
      cf = mix(cf, vec3(.015, .02, .05), clamp((uH - 1.5) / 10., 0., .4));
      float lum = dot(cf, vec3(.3, .55, .15));
      cf = mix(cf, vec3(lum) * vec3(.6, .28, .2), uOsc * .85);
      float dA = length(xf - uAn.xy), qa = (dA - uAn.z) / .16;
      cf += uAnC * (exp(-qa * qa) * 1.4 + .3 * exp(-dA * dA / (uAn.z * uAn.z + .01))) * uAn.w;
      vec2 xs = golpe(p, v, uHs);
      float ms = masc(xs);
      vec3 cr = vec3(.15, .13, .11) * (.35 + 1.4 * fbm(xs * 1.1 + uSem * 2.));
      cr *= 1. - .6 * smoothstep(.9, 1., 1. - abs(2. * ruido(xs * .8 + 9.) - 1.));
      float ar = uGris * .5 * smoothstep(.1, .6, ms);
      vec3 cw = mix(cf, cr, ar) + cielo(xs) * uI * mix(.3, 1., smoothstep(.1, .7, ms));
      cw *= mix(.5, 1., smoothstep(.45, .85, m0));
      float fib = .78 + .22 * fbm(p.xz * 2.1 + 5.);
      // op = hoja a contraluz: el papel deja pasar el mapa de abajo y sus partes claras ENCIENDEN el papel
      float tr = (1. - abre) * uOp * fib;
      float a = clamp(abre + tr * .55, 0., 1.);
      vec3 luzT = vec3(1., .92, .78) * smoothstep(.03, .16, lf) * tr * 1.2 * smoothstep(.3, .7, m0);
      vec3 cg = mix(uCol, uCol2, uTk) * 1.1;
      float ag = clamp(frente, 0., 1.) * (1. - abre * .6);
      float A = 1. - (1. - a) * (1. - ag);
      vec3 Cp = (cw * a + luzT) * (1. - ag) + cg * ag;          // premultiplicado (premultipliedAlpha: true)
      if (A < .002 && Cp.r + Cp.g + Cp.b < .003) discard;
      gl_FragColor = vec4(Cp, A);
      #include <colorspace_fragment>
    }`;
  const geo = new THREE.ShapeGeometry(new THREE.Shape(pol.map(([u, v]) => new THREE.Vector2(X(u), -Z(v)))), 1);
  geo.rotateX(-Math.PI / 2);
  const malla = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false,
    premultipliedAlpha: true, side: THREE.DoubleSide, fragmentShader: fs,
    vertexShader: 'varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }' }));
  malla.position.y = .015; malla.renderOrder = 2; malla.frustumCulled = false; malla.visible = false; scene.add(malla);

  // --- las MOTAS: el mismo campo del frente que el shader (h21/ruido/fbm calcados) dice cuándo pasa por cada una
  const fr = x => x - Math.floor(x);
  const h21 = (x, y) => { x = fr(x * 123.34); y = fr(y * 456.21); const d = x * (x + 45.32) + y * (y + 45.32); return fr((x + d) * (y + d)); };
  const ruido = (x, y) => { const ix = Math.floor(x), iy = Math.floor(y); let fx = x - ix, fy = y - iy;
    fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy);
    const a = h21(ix, iy), b = h21(ix + 1, iy), cc = h21(ix, iy + 1), dd = h21(ix + 1, iy + 1);
    return (a + (b - a) * fx) * (1 - fy) + (cc + (dd - cc) * fx) * fy; };
  const fbm = (x, y) => { let s = 0, a = .5; for (let i = 0; i < 4; i++) { s += a * ruido(x, y); x = x * 2.03 + 17.1; y = y * 2.03 + 17.1; a *= .5; } return s; };
  const campo = (x, z) => clamp(.58 * Math.hypot(x - oX, z - oZ) / R + .42 * fbm(x * .35 + U.uSem.value, z * .35 + U.uSem.value));
  const N = c.motas ?? 650, VIDA = c.vida || 1.5, SUBE = c.sube ?? 2, CAE = Math.min(VIDA, .8);   // al rehacerse caen en .8 s
  const bx = new Float32Array(N), bz = new Float32Array(N), dx = new Float32Array(N), dz = new Float32Array(N);
  const hz = new Float32Array(N), ph = new Float32Array(N), ev = [];
  const posM = new Float32Array(N * 3), aA = new Float32Array(N), aT = new Float32Array(N);
  const TF = (E && E.a) || 600, DT = 1 / 60, NS = Math.ceil(TF / DT) + 2, sS = new Float32Array(NS);
  for (let k = 0; k < NS; k++) sS[k] = claves(c.sale, k * DT, 0);
  for (let i = 0; i < N; i++) {
    let u, v, k = 0; do { u = u0 + r() * (u1 - u0); v = v0 + r() * (v1 - v0); k++; } while (!dentro(pol, u, v) && k < 200);
    bx[i] = X(u); bz[i] = Z(v); dx[i] = (r() - .5) * .9; dz[i] = (r() - .5) * .9; hz[i] = .55 + r() * .7; ph[i] = r() * 6.283;
    aT[i] = r() < .12 ? .26 + r() * .14 : .09 + r() * .14;
    const fi = campo(bx[i], bz[i]), lst = [];
    for (let j = 1; j < NS; j++) { const a = sS[j - 1] - fi, b = sS[j] - fi; if ((a < 0) !== (b < 0)) lst.push([(j - 1 + a / (a - b)) * DT, b >= 0 ? 1 : -1]); }
    ev.push(lst);
  }
  const gM = new THREE.BufferGeometry();
  gM.setAttribute('position', new THREE.BufferAttribute(posM, 3)); gM.setAttribute('aA', new THREE.BufferAttribute(aA, 1));
  gM.setAttribute('aTam', new THREE.BufferAttribute(aT, 1));
  const uP = { uC: { value: col.clone() }, uEsc: { value: H / (2 * Math.tan(35 * Math.PI / 360)) } };
  const motas = new THREE.Points(gM, new THREE.ShaderMaterial({ uniforms: uP, transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending,
    vertexShader: `attribute float aA, aTam; uniform float uEsc; varying float vA;
      void main(){ vec4 mv = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * mv; vA = aA;
        gl_PointSize = aA > .003 ? max(aTam * uEsc / -mv.z, 1.) : 0.; }`,
    fragmentShader: `uniform vec3 uC; varying float vA;
      void main(){ vec2 q = gl_PointCoord * 2. - 1.; float r2 = dot(q, q); if (r2 > 1.) discard;
        float k = exp(-r2 * 5.) + .3 * exp(-abs(q.x) * 18.) * (1. - abs(q.y)) + .3 * exp(-abs(q.y) * 18.) * (1. - abs(q.x));
        gl_FragColor = vec4(uC * k * vA, 1.);
        #include <colorspace_fragment>
      }` }));
  motas.renderOrder = 9; motas.frustumCulled = false; motas.visible = false; scene.add(motas);

  // --- anclas del HUD: el suelo (sigue a dy) y el cielo colgado; nulas con la boca cerrada
  let abierta = false;
  const [cU, cV] = centroide(pol);
  for (const [id, q] of Object.entries(c.anclas || {})) anclasDef[id] = () => abierta ? new THREE.Vector3(X(q[0]), -U.uH.value + (q[2] ?? .4), Z(q[1])) : null;
  if (c.anclaCielo) anclasDef[c.anclaCielo] = () => abierta && U.uI.value > .1 ? new THREE.Vector3(X(cU), -U.uHs.value, Z(cV)) : null;

  actualizables.push(t => {
    const vivo = t >= (c.t0 ?? 0) && (c.t1 === undefined || t <= c.t1);
    const s = vivo ? claves(c.sale, t, 0) : 0, op = vivo ? clamp(claves(c.op, t, 0)) : 0;
    abierta = Math.max(s, op) > .35;
    malla.visible = vivo && (s > .001 || op > .002);
    U.uS.value = s; U.uOp.value = op; U.uK.value = vivo ? Math.max(claves(c.brilloK, t, 1), 0) : 0;
    U.uTk.value = clamp(claves(c.tinteK, t, 0)); U.uH.value = Math.max(-claves(c.dy, t, -2.2), .3);
    U.uI.value = Math.max(claves(c.intensidad, t, 1), 0); U.uGris.value = clamp(claves(c.gris, t, 0));
    U.uOsc.value = clamp(claves(c.oscuro, t, 0)); U.uT.value = t;
    const cr = c.crecer; let ka = 0, ra = 0;
    if (cr && vivo) { const a = (t - cr[0]) / .6, b = (t - cr[1]) / .5;
      ka = clamp(a * 2) * (1 - clamp(b)) * (.75 + .25 * Math.sin((t - cr[0]) * 7));
      ra = (c.radio || 1.3) * suave5(a) * (1 + .06 * Math.sin((t - cr[0]) * 3)); }
    U.uAn.value.z = ra; U.uAn.value.w = ka;
    uP.uC.value.copy(col).lerp(col2, U.uTk.value); uP.uEsc.value = H / (2 * Math.tan(camera.fov * Math.PI / 360));
    let alguna = false;
    for (let i = 0; i < N; i++) {
      let k = -1, dir = 0;
      if (vivo) for (const [te, d] of ev[i]) { const x = d > 0 ? (t - te) / VIDA : (te - t) / CAE; if (x >= 0 && x < 1) { k = x; dir = d; } }
      if (k < 0) { aA[i] = 0; continue; }
      const sb = 1 - (1 - k) * (1 - k), j = i * 3;
      posM[j] = bx[i] + dx[i] * sb; posM[j + 1] = .05 + SUBE * hz[i] * sb; posM[j + 2] = bz[i] + dz[i] * sb;
      const parpa = .8 + .2 * Math.sin(t * 13 + ph[i]);
      aA[i] = parpa * (dir > 0 ? Math.min(1, k / .05) * Math.pow(1 - k, 1.5) : (1 - suave((k - .8) / .2)) * (.5 + .5 * (1 - k)));
      alguna = true;
    }
    gM.attributes.position.needsUpdate = true; gM.attributes.aA.needsUpdate = true;
    motas.visible = alguna;
  });
}

// ---- registro: esta ÚNICA línea va en la cadena de despacho, justo después de
//      «else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);» (hoy la última):
//      else if (c.tipo === 'papel_estrellas_t4n') await capaPapelEstrellasT4N(c);

// ##### er_lugares_pisaste T5 (integrado 4-dic-2026) #####
// ------------------------------------------------------------------ ICONO NEVADO (4-dic-2026, T5_sol de videos/er_lugares_pisaste)
// ★ «Un castillo enterrado en la nieve»: el ícono ORIGINAL del mapa (PNG con alfa, p. ej. atlas/iconos/castle_sol.png) se
// DESPLIEGA del papel como el recortable de un libro desplegable (bisagra en la base, tumbado → de pie con rebote) y un
// ventisquero (media esfera con ruido, sombreada) crece delante y lo entierra hasta las murallas. Va pegado al suelo (papel,
// losa o diorama: sube con el relieve), mira siempre a la cámara (camaraAhora) y deja una sombra de contacto.
// c: imagen, u, v, alto (2.2; el ancho sale de la proporción), t0, t1, elev (claves 0-1: 0 = tumbado, 1 = de pie),
//    sale (claves 0-1: el montículo de nieve), op (claves), hunde (.42 = fracción del alto que tapa la nieve con sale 1),
//    nieve ('#eef3f8'), dy (.03), mira (true; false = `giro` fijo en grados), giro, semilla, ancla (cima del ícono), estrella
async function capaIconoNevadoT5sol(c) {
  const tex = await new THREE.TextureLoader().loadAsync(c.imagen);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const alto = c.alto || 2.2, ancho = alto * tex.image.width / tex.image.height;
  const raiz = new THREE.Group(), bisagra = new THREE.Group(); raiz.add(bisagra); scene.add(raiz);
  const gIco = new THREE.PlaneGeometry(ancho, alto); gIco.translate(0, alto / 2, 0);          // bisagra en el borde de abajo
  const mIco = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: .03, depthWrite: false,
    side: THREE.DoubleSide, toneMapped: false });
  const ico = new THREE.Mesh(gIco, mIco); ico.renderOrder = 7; bisagra.add(ico);
  // ventisquero: media esfera deformada con ruido determinista; pivote en la base, delante del ícono (lado de la cámara)
  const r = rnd(c.semilla || 37), fa = Array.from({ length: 6 }, () => r() * 6.283);
  const gM = new THREE.SphereGeometry(1, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2), pm = gM.attributes.position;
  for (let i = 0; i < pm.count; i++) {
    const x = pm.getX(i), y = pm.getY(i), z = pm.getZ(i), a = Math.atan2(z, x);
    const n = .16 * Math.sin(a * 3 + fa[0]) + .1 * Math.sin(a * 5 + fa[1]) + .06 * Math.sin(a * 9 + fa[2]), k = 1 + n * (1 - y * .6);
    pm.setXYZ(i, x * k, y * (1 + .22 * Math.sin(a * 2 + fa[3]) + .12 * Math.sin(a * 7 + fa[4])), z * k);
  }
  gM.computeVertexNormals();
  const mM = new THREE.MeshLambertMaterial({ color: c.nieve || '#eef3f8', emissive: '#3a4a5e', emissiveIntensity: .35 });
  const mont = new THREE.Mesh(gM, mM); mont.castShadow = true; mont.receiveShadow = true; mont.renderOrder = 6; raiz.add(mont);
  // sombra de contacto: mancha oscura que se alarga al ponerse de pie
  const gS = new THREE.PlaneGeometry(1, 1); gS.rotateX(-Math.PI / 2);
  const mS = new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(20,14,8,.7)', 'rgba(20,14,8,0)'), transparent: true,
    depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3 });
  const sombra = new THREE.Mesh(gS, mS); sombra.renderOrder = 5; raiz.add(sombra);
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, hunde = c.hunde ?? .42, giroFijo = (c.giro || 0) * Math.PI / 180;
  const kE = Array.isArray(c.elev) ? c.elev : null, tPie = kE ? (kE.find(q => q[1] >= .98) || [1e9])[0] : t0;   // queda de pie
  const cima = new THREE.Vector3(), arriba = new THREE.Vector3();
  if (c.ancla) anclasDef[c.ancla] = () => cima.clone();
  actualizables.push(t => {
    const op = (t >= t0 && t <= t1) ? claves(c.op, t, 1) : 0; raiz.visible = op > .01; if (!raiz.visible) return;
    const e = clamp(claves(c.elev, t, 1)), s = clamp(claves(c.sale, t, 0));
    raiz.position.copy(P(c.u, c.v, c.dy ?? .03));
    if (c.mira !== false) { camaraAhora(t); raiz.rotation.y = Math.atan2(camera.position.x - raiz.position.x, camera.position.z - raiz.position.z); }
    else raiz.rotation.y = giroFijo;
    const dt = t - tPie, reb = dt > 0 ? Math.sin(dt * 15) * Math.exp(-dt * 5.5) : 0;                // rebote al quedar de pie
    bisagra.rotation.x = -Math.PI / 2 * (1 - e) - .16 * reb;
    bisagra.scale.set(1 + .04 * reb, 1 - .06 * reb, 1);
    mIco.opacity = op;
    mont.visible = s > .01;
    if (mont.visible) { const R = ancho * (.34 + .3 * s); mont.scale.set(R, Math.max(alto * hunde * s, .01), R * .8); mont.position.set(0, -.02, alto * .1); }
    mM.transparent = op < .99; mM.opacity = op;
    const sx = ancho * (1.1 + .3 * s), sz = alto * (.25 + .35 * e);
    sombra.scale.set(sx, 1, sz); sombra.position.set(0, .01, -sz * .25); mS.opacity = op * (.35 + .4 * e);
    cima.copy(raiz.position).add(arriba.set(0, alto * (.15 + .95 * e) + .2, 0));
  });
}

// LÍNEA DE REGISTRO, en la cadena de `else if` del despacho, justo debajo de
//      else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);

// ##### er_lugares_pisaste T6 (integrado 4-dic-2026) #####
// SIN CAMBIOS respecto a la versión anterior (la nota del crítico era solo de cámara).
// ---- 1) Pegar en nucleo/atlas3d/atlas.js ANTES de la línea «// ------------------------------------------------------------------ cámara»
// ====== er_lugares_pisaste T6_aldea (dirigida el 4-dic-2026): capas nuevas del kit
// PEDAZOS DEL PUEBLO (★ «un pueblo hecho PEDAZOS», principio 2: el verbo le pasa al mapa). El DIBUJO del pueblo en el papel
// se raja desde el centro (grietas de brasa que corren hacia fuera de t0 a `rompe`) y en `rompe` se parte en placas del
// propio papel (su textura, canto oscuro y sombra) que saltan, giran y caen LADEADAS sobre un hueco oscuro con vetas de
// brasa; se quedan así (el estado cambia en su sitio). En `sangre` las grietas y las vetas se vuelven rojo sangre y laten.
// u, v (centro), radio (1.3: semieje mayor, unidades), ancho (.55: semieje menor / mayor), giro (18°: el semieje mayor, de +X
// hacia +Z), anillos (3), sectores (7: placas del anillo de dentro; el de fuera lleva el doble), t0, rompe, sangre (LOCALES;
// sangre opcional), grosor (.22), salto (.75: altura del salto), anchoGrieta (.16), colorGrieta ('#ff7a2a'), colorSangre
// ('#c0101c'), canto ('#3a2a1c'), hueco ('#0d0806'), gris (claves, como el papel), op (claves), semilla (29), textura (por
// defecto la del papel: se recorta SOLO el trozo del pueblo en un lienzo, no se sube otra textura de 8k a la GPU).
async function capaPedazosAldeaER(c) {
  const R = c.radio || 1.3, K = c.ancho || .55, gr = (c.giro ?? 18) * Math.PI / 180, NA = Math.max(2, c.anillos || 3);
  const NV = Math.max(3, c.sectores || 7) * 2, r = rnd(c.semilla || 29);
  const t0 = c.t0 || 0, rompe = c.rompe ?? t0 + .4, sangre = c.sangre ?? 1e9, grosor = c.grosor || .22, aG = c.anchoGrieta || .16;
  const cx = (c.u - .5) * MAPA, cz = (c.v - .5) * D, cg = Math.cos(gr), sg = Math.sin(gr);
  const aMundo = (a, b) => [cx + a * cg - b * sg, cz + a * sg + b * cg];          // (semieje mayor, menor) → (x, z)
  const radioN = (x, z) => { const dx = x - cx, dz = z - cz; return Math.hypot((dx * cg + dz * sg) / R, (-dx * sg + dz * cg) / (R * K)); };
  // rejilla polar con temblor: anillo k = 1..NA (el NA es el borde de la rotura) con NV vértices; los impares, medio sector girados
  const V = new Map(), vid = (k, j) => k * 1000 + ((j % NV) + NV) % NV;
  for (let k = 1; k <= NA; k++) for (let j = 0; j < NV; j++) {
    const ang = (j + (k % 2 ? .5 : 0) + (r() - .5) * .44) / NV * 6.2832;
    const rad = Math.pow(k / NA, .85) * (1 + (r() - .5) * (k === NA ? .1 : .16));
    V.set(vid(k, j), aMundo(R * rad * Math.cos(ang), R * K * rad * Math.sin(ang)));
  }
  // aristas QUEBRADAS compartidas (la misma sirve a sus dos placas y a su grieta): 2 quiebres a ±9 % del largo
  const aristas = new Map();
  const arista = (a, b) => {
    const [p0, p1] = a < b ? [a, b] : [b, a], clave = p0 + '_' + p1;
    if (!aristas.has(clave)) {
      const p = V.get(p0), q = V.get(p1), dx = q[0] - p[0], dz = q[1] - p[1], L = Math.hypot(dx, dz) || 1e-6, pts = [p];
      for (const s of [.33, .67]) {
        const s2 = s + (r() - .5) * .12, d = (r() - .5) * .18 * L;
        pts.push([p[0] + dx * s2 - dz / L * d, p[1] + dz * s2 + dx / L * d]);
      }
      pts.push(q); aristas.set(clave, pts);
    }
    return a < b ? aristas.get(clave) : aristas.get(clave).slice().reverse();
  };
  const contorno = ids => ids.flatMap((id, i) => arista(id, ids[(i + 1) % ids.length]).slice(0, -1));
  const placas = [{ pol: contorno([...Array(NV).keys()].map(j => vid(1, j))) }];
  for (let k = 1; k < NA; k++) {
    const G = k < NA - 1 ? 2 : 1;
    for (let j = 0; j < NV; j += G) {
      const ids = [];
      for (let s = 0; s <= G; s++) ids.push(vid(k, j + s));
      for (let s = G; s >= 0; s--) ids.push(vid(k + 1, j + s));
      placas.push({ pol: contorno(ids) });
    }
  }
  const borde = contorno([...Array(NV).keys()].map(j => vid(NA, j)));
  // textura: el trozo del papel que cubre la rotura, recortado a un lienzo (u, v de cada placa relativas al recorte)
  const im = await cargarImg(c.textura || E._texturaMapa), IW = im.width, IH = im.height;
  let b0u = 1, b0v = 1, b1u = 0, b1v = 0;
  for (const pts of aristas.values()) for (const [x, z] of pts) {
    const u = x / MAPA + .5, v = z / D + .5;
    b0u = Math.min(b0u, u); b0v = Math.min(b0v, v); b1u = Math.max(b1u, u); b1v = Math.max(b1v, v);
  }
  const x0 = Math.max(0, Math.floor(b0u * IW) - 3), y0 = Math.max(0, Math.floor(b0v * IH) - 3);
  const x1 = Math.min(IW, Math.ceil(b1u * IW) + 3), y1 = Math.min(IH, Math.ceil(b1v * IH) + 3);
  const ES = Math.max(1, Math.min(4, Math.floor(1024 / Math.max(x1 - x0, y1 - y0, 1))));
  const lz = document.createElement('canvas'); lz.width = (x1 - x0) * ES; lz.height = (y1 - y0) * ES;
  const gz = lz.getContext('2d'); gz.imageSmoothingQuality = 'high';
  gz.drawImage(im, x0, y0, x1 - x0, y1 - y0, 0, 0, lz.width, lz.height);
  const tex = new THREE.CanvasTexture(lz); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const ua = x0 / IW, ub = x1 / IW, va = y0 / IH, vb = y1 / IH;
  const uvDe = (x, z) => [(x / MAPA + .5 - ua) / (ub - ua), 1 - (z / D + .5 - va) / (vb - va)];
  // placas: extrusión de cada trozo con la cara de arriba a ras del papel; la tapa de abajo y los lados = canto (el revés)
  const matTop = materialMapa(tex), matCanto = new THREE.MeshLambertMaterial({ color: c.canto || '#3a2a1c' });
  for (const q of placas) {
    const n = q.pol.length, cen = q.pol.reduce((s, p) => [s[0] + p[0] / n, s[1] + p[1] / n], [0, 0]);
    const geo = new THREE.ExtrudeGeometry(new THREE.Shape(q.pol.map(([x, z]) => new THREE.Vector2(x - cen[0], -(z - cen[1])))),
                                          { depth: grosor, bevelEnabled: false, curveSegments: 1 });
    geo.rotateX(-Math.PI / 2); geo.translate(0, -grosor, 0);
    const p = geo.attributes.position, uv = geo.attributes.uv;
    for (let i = 0; i < p.count; i++) { const [s, w] = uvDe(p.getX(i) + cen[0], p.getZ(i) + cen[1]); uv.setXY(i, s, w); }
    uv.needsUpdate = true;
    const [tapas, lados] = geo.groups; geo.clearGroups();
    geo.addGroup(tapas.start, tapas.count / 2, 1); geo.addGroup(tapas.start + tapas.count / 2, tapas.count / 2, 0);
    geo.addGroup(lados.start, lados.count, 1); geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, [matTop, matCanto]); m.castShadow = true; m.receiveShadow = true; m.visible = false; scene.add(m);
    const dn = clamp(radioN(cen[0], cen[1])), dl = Math.hypot(cen[0] - cx, cen[1] - cz);
    const ang = dl > 1e-3 ? Math.atan2(cen[1] - cz, cen[0] - cx) : r() * 6.2832, dir = [Math.cos(ang), Math.sin(ang)];
    const dentroE = Math.max(...q.pol.map(([x, z]) => -((x - cen[0]) * dir[0] + (z - cen[1]) * dir[1])));
    const ladeo = (6 + r() * 8) * Math.PI / 180;
    Object.assign(q, { m, cen, dir, uc: cen[0] / MAPA + .5, vc: cen[1] / D + .5, ret: dn * .22 + r() * .05, dur: .62 + r() * .2,
      alto: (c.salto || .75) * (.75 + r() * .5) * (1 - .35 * dn), ladeo, vuelo: (25 + r() * 18) * Math.PI / 180 * (r() < .5 ? -1 : 1),
      yaw: (r() - .5) * .4, deriva: .06 + r() * .12 + dn * .06, reposo: .035 + dentroE * Math.sin(ladeo), bote: .03 + r() * .03 });
  }
  // hueco y grietas comparten uniformes: frente de la grieta (uP), brillo (uI), sangre (uS), tiempo, opacidad y colores
  const U = { uP: { value: 0 }, uI: { value: 0 }, uS: { value: 0 }, uT: { value: 0 }, uOp: { value: 1 },
              uG: { value: new THREE.Color(c.colorGrieta || '#ff7a2a') }, uR: { value: new THREE.Color(c.colorSangre || '#c0101c') },
              uH: { value: new THREE.Color(c.hueco || '#0d0806') } };
  const gH = new THREE.ShapeGeometry(new THREE.Shape(borde.map(([x, z]) => new THREE.Vector2(x - cx, -(z - cz)))));
  gH.rotateX(-Math.PI / 2);
  const ph = gH.attributes.position, aP = new Float32Array(ph.count * 2);
  for (let i = 0; i < ph.count; i++) {
    const x = ph.getX(i), z = ph.getZ(i);
    aP[i * 2] = (x * cg + z * sg) / R; aP[i * 2 + 1] = (-x * sg + z * cg) / (R * K);
  }
  gH.setAttribute('aP', new THREE.BufferAttribute(aP, 2));
  const matH = new THREE.ShaderMaterial({ uniforms: U, transparent: true,
    vertexShader: 'attribute vec2 aP; varying vec2 vP; void main(){ vP = aP; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `varying vec2 vP; uniform float uI, uS, uT, uOp; uniform vec3 uG, uR, uH;
      float hq(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float rq(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(hq(i), hq(i + vec2(1, 0)), f.x), mix(hq(i + vec2(0, 1)), hq(i + vec2(1, 1)), f.x), f.y); }
      void main(){
        float rr = length(vP), n = rq(vP * 6.5) * .6 + rq(vP * 15. + 3.1) * .4;
        float vena = 1. - smoothstep(.0, .055, abs(n - .5));
        float fondo = 1. - smoothstep(.1, 1.05, rr);
        vec3 brasa = mix(uG, uR, uS) * (.8 + .2 * sin(uT * (3. + 2. * uS) + n * 6.));
        gl_FragColor = vec4(uH * (.7 + .5 * n) + brasa * (vena * .7 + fondo * .22) * uI, uOp);
        #include <colorspace_fragment>
      }` });
  const hueco = new THREE.Mesh(gH, matH); hueco.renderOrder = 1; hueco.visible = false; scene.add(hueco);
  // grietas: una cinta aditiva por arista a ras del suelo; se encienden del centro hacia fuera y en `rompe` destellan
  const gp = [], gb = [], ga = [], gi = [];
  for (const pts of aristas.values()) {
    const base = gp.length / 3;
    pts.forEach((p, i) => {
      const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)];
      const dx = b[0] - a[0], dz = b[1] - a[1], L = Math.hypot(dx, dz) || 1e-6, nx = -dz / L * aG / 2, nz = dx / L * aG / 2;
      const rr = radioN(p[0], p[1]);
      for (const s of [-1, 1]) {
        const x = p[0] + nx * s, z = p[1] + nz * s;
        gp.push(x, 0, z); gb.push(x / MAPA + .5, z / D + .5); ga.push(rr, s);
      }
      if (i) { const k = base + (i - 1) * 2; gi.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); }
    });
  }
  const gG = new THREE.BufferGeometry();
  gG.setAttribute('position', new THREE.Float32BufferAttribute(gp, 3));
  gG.setAttribute('aG', new THREE.Float32BufferAttribute(ga, 2)); gG.setIndex(gi);
  const matG = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    vertexShader: 'attribute vec2 aG; varying vec2 vG; void main(){ vG = aG; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `varying vec2 vG; uniform float uP, uI, uS, uT, uOp; uniform vec3 uG, uR;
      void main(){
        float ve = 1. - smoothstep(uP - .08, uP, vG.x);
        float nucleo = exp(-vG.y * vG.y * 26.), halo = exp(-vG.y * vG.y * 3.5) * .45;
        float lat = 1. + uS * .45 * (.5 + .5 * sin(uT * 8.8));
        vec3 col = mix(mix(vec3(1., .93, .7), uG, .55), uR * 1.6, uS);
        gl_FragColor = vec4(col * (nucleo + halo) * ve * uI * lat * uOp, 1.);
        #include <colorspace_fragment>
      }` });
  const grietas = new THREE.Mesh(gG, matG); grietas.renderOrder = 6; grietas.frustumCulled = false; grietas.visible = false;
  scene.add(grietas);
  const gpos = gG.attributes.position;
  let verG = -1;
  const qT = new THREE.Quaternion(), qY = new THREE.Quaternion(), eje = new THREE.Vector3(), ejeY = new THREE.Vector3(0, 1, 0);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), vivo = op > .01;
    U.uP.value = suave((t - t0) / Math.max(rompe - t0, .05)) * 1.12;
    U.uI.value = t < rompe ? 1 : .75 + 1.45 * Math.exp(-(t - rompe) * 4.5);
    U.uS.value = suave((t - sangre) / .6); U.uT.value = t; U.uOp.value = op;
    grietas.visible = vivo && t >= t0;
    if (grietas.visible && verG !== verSuelo) {          // las cintas siguen al suelo (en t0 el diorama aún está bajando)
      for (let i = 0; i < gpos.count; i++) gpos.setY(i, suelo(gb[i * 2], gb[i * 2 + 1]) + .03);
      gpos.needsUpdate = true; verG = verSuelo;
    }
    hueco.visible = vivo && t >= rompe - .02;
    hueco.position.set(cx, suelo(c.u, c.v) + .012, cz); matH.transparent = op < .999;
    matTop.userData.u.uGris.value = claves(c.gris, t, 0);
    for (const mm of [matTop, matCanto]) { mm.transparent = op < .999; mm.opacity = op; }
    for (const q of placas) {
      q.m.visible = vivo && t >= rompe - .15;
      if (!q.m.visible) continue;
      const e = t - rompe - q.ret, s = clamp(e / q.dur), ss = suave(s), y0 = suelo(q.uc, q.vc);
      let y = y0 + .015, inc = 0, yaw = 0, der = 0;
      if (e > 0) {
        y = y0 + .015 + (q.reposo - .015) * ss + 4 * s * (1 - s) * q.alto;
        const b = (e - q.dur) / .28;
        if (b > 0 && b < 1) y += q.bote * Math.sin(Math.PI * b);
        inc = q.ladeo * ss + q.vuelo * Math.sin(Math.PI * s); yaw = q.yaw * ss; der = q.deriva * ss;
      }
      q.m.position.set(q.cen[0] + q.dir[0] * der, y, q.cen[1] + q.dir[1] * der);
      eje.set(-q.dir[1], 0, q.dir[0]); qT.setFromAxisAngle(eje, inc); qY.setFromAxisAngle(ejeY, yaw);
      q.m.quaternion.copy(qY).multiply(qT);
    }
  });
}
// VASIJAS DE LA ALDEA (★ «para que no los ENCUENTREN», principio 1: el sustantivo se vuelve objeto): vasijas de barro de
// torno con faja oscura que asoman del escombro (suben con rebote, una tras otra) y una TIEMBLA cuando la voz dice que no
// los encuentren: hay alguien dentro. pos [[u, v], …], t0, paso (.14 s entre una y otra), alto (.42), tiembla [[t LOCAL,
// índice], …], dy (.03), t1 (opcional: se hunden desde ahí en .4 s), op (claves), semilla (41), color ('#8e7d66'),
// faja ('#4a3b2c').
function capaVasijasAldeaER(c) {
  const r = rnd(c.semilla || 41), A = c.alto || .42, t0 = c.t0 || 0, paso = c.paso ?? .14;
  const perfil = [[0, 0], [.2, 0], [.27, .06], [.4, .3], [.43, .45], [.38, .66], [.24, .82], [.16, .88], [.15, .94], [.2, .97],
                  [.19, 1], [.12, 1], [0, .96]];
  const gV = new THREE.LatheGeometry(perfil.map(([x, y]) => new THREE.Vector2(x * A, y * A)), 28);
  const gF = new THREE.TorusGeometry(.418 * A, .03 * A, 6, 28); gF.rotateX(Math.PI / 2); gF.translate(0, .52 * A, 0);
  const mV = new THREE.MeshStandardMaterial({ color: c.color || '#8e7d66', roughness: .88, metalness: 0 });
  const mF = new THREE.MeshStandardMaterial({ color: c.faja || '#4a3b2c', roughness: .7, metalness: .05 });
  const vas = (c.pos || []).map(([u, v], i) => {
    const g = new THREE.Group(), m = new THREE.Mesh(gV, mV), f = new THREE.Mesh(gF, mF);
    m.castShadow = f.castShadow = true; m.receiveShadow = true; g.add(m, f); g.visible = false; scene.add(g);
    return { g, u, v, ts: t0 + i * paso, giro: r() * 6.2832, lad: (r() - .5) * .18, esc: .85 + r() * .3 };
  });
  const sacude = c.tiembla || [];
  actualizables.push(t => {
    const op = claves(c.op, t, 1), baja = c.t1 !== undefined ? 1 - suave((t - c.t1) / .4) : 1;
    for (const mm of [mV, mF]) { mm.transparent = op < .999; mm.opacity = op; }
    vas.forEach((q, i) => {
      const k = rebote((t - q.ts) / .45) * baja, vis = op > .01 && k > .005;
      q.g.visible = vis;
      if (!vis) return;
      let ax = 0, az = 0;
      for (const [tt, j] of sacude) if (j === i && t >= tt && t < tt + .7) {
        const e = t - tt, f = (1 - e / .7) * .12;
        ax += Math.sin(e * 55) * f; az += Math.sin(e * 41 + 1) * f * .7;
      }
      const p = P(q.u, q.v, c.dy ?? .03); p.y -= A * q.esc * .6 * (1 - Math.min(k, 1));
      q.g.position.copy(p); q.g.rotation.set(q.lad + ax, q.giro, az); q.g.scale.setScalar(q.esc * (.55 + .45 * k));
    });
  });
}

// ---- 2) Registro: en el despacho de capas, justo después de «else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);»

// ##### er_lugares_pisaste T7 (integrado 4-dic-2026) #####
// ====== er_lugares_pisaste T7_direccion (diseñado el 4-dic-2026): capas nuevas del kit · medallon_er7, guia_gracia_er7
// ------------------------------------------------------------------ MEDALLÓN PARTIDO (4-dic-2026, T7_direccion de
// er_lugares_pisaste: «te da la dirección exacta de la OTRA MITAD. Si tienes la izquierda… / Si tienes la derecha…»)
// Un objeto del juego partido en dos mitades REALES (dos PNG con alfa, cada una con su canto recto hacia la otra) que flota
// sobre el mapa como un objeto por recoger de Elden Ring: halo dorado que late, vaivén suave y su SOMBRA en el papel (una
// mancha que crece y se aclara con la altura). Cada mitad se enciende o se apaga por separado (`izq`, `der`: claves 0-1) y
// las dos se separan (`sep`: claves, fracción del ancho de una mitad): una mitad puede quedarse sola o cambiar por la otra
// en su sitio. `dy` (claves) = altura del CENTRO sobre el papel; negativa = se hunde y el mapa lo tapa («lo escondieron
// ahí»). Entra en t0 con rebote de escala y un destello; `destellos` [t…] = destellos extra (p. ej. al cambiar de mitad).
// c: imagen (mitad izquierda), imagen2 (mitad derecha), junta (px de la imagen: la mitad derecha se dibuja corrida `junta`
// px a la derecha de la izquierda para que encajen; 150 con los PNG de 700 px del medallón secreto del Árbol Hierático),
// u, v, dy (claves, 2.4), alto (2 unidades), izq, der, sep (claves), t0, t1, op (claves), color (halo, '#ffd27a'),
// sombra (.45), vaiven (.06), destellos [t], ancla (encima del objeto, en pantalla), anclaAbajo (true = el ancla va al PIE
// del objeto: para un rótulo «abajo» que no se salga por arriba), estrella. OJO: toma() convierte t0/t1/dy/op a tiempo
// local, pero NO `izq`, `der`, `sep` ni `destellos`: van ya en segundos LOCALES (la sección de tomas.py los pasa a mano).
async function capaMedallonEr7(c) {
  const [imI, imD] = await Promise.all([cargarImg(c.imagen), cargarImg(c.imagen2)]);
  const iw = imI.width, ih = imI.height, jn = c.junta ?? Math.round(iw * .214);
  const maxK = k => (k === undefined || k === null) ? 0 : (typeof k === 'number' ? k : Math.max(...k.map(q => q[1])));
  const sMax = clamp(maxK(c.sep), 0, 1.5);
  const CW = Math.ceil(iw + jn + sMax * iw) + 8, CH = ih;
  const cv = document.createElement('canvas'); cv.width = CW; cv.height = CH;
  const g = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  let ultimo = '';
  const dibuja = (a, b, s) => {                         // solo se redibuja cuando cambia lo que se ve
    const q = Math.round(a * 40) + ',' + Math.round(b * 40) + ',' + Math.round(s * 300);
    if (q === ultimo) return; ultimo = q;
    g.clearRect(0, 0, CW, CH);
    const x0 = (CW - (iw + jn)) / 2, d = s * iw / 2;
    if (a > .01) { g.globalAlpha = clamp(a); g.drawImage(imI, x0 - d, 0); }
    if (b > .01) { g.globalAlpha = clamp(b); g.drawImage(imD, x0 + jn + d, 0); }
    g.globalAlpha = 1; tex.needsUpdate = true;
  };
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, alphaTest: .02 });
  const sp = new THREE.Sprite(mat); sp.renderOrder = 10; scene.add(sp);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,226,150,1)', 'rgba(255,190,80,0)'),
    color: new THREE.Color(c.color || '#ffd27a'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  halo.renderOrder = 9; scene.add(halo);
  const chispa = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,250,225,1)', 'rgba(255,220,150,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  chispa.renderOrder = 11; scene.add(chispa);
  const sombra = new THREE.Mesh(new THREE.CircleGeometry(1, 40).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(0,0,0,1)', 'rgba(0,0,0,0)'), transparent: true, depthWrite: false }));
  sombra.renderOrder = 6; scene.add(sombra);
  const alto = c.alto || 2, t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, vai = c.vaiven ?? .06, asp = CW / CH;
  const flashes = [t0, ...(c.destellos || [])];
  if (c.ancla) anclasDef[c.ancla] = () => {           // arriba / al pie del objeto EN PANTALLA (eje «arriba» de la cámara)
    const h = sp.visible ? sp.scale.y : alto;
    return sp.position.clone().add(new THREE.Vector3(0, 1, 0).applyQuaternion(camera.quaternion)
      .multiplyScalar((c.anclaAbajo ? -.5 : .5) * h));
  };
  actualizables.push(t => {
    const a = clamp(claves(c.izq, t, 1)), b = clamp(claves(c.der, t, 1)), s = Math.max(0, claves(c.sep, t, 0));
    const sal = 1 - suave((t - (t1 - .35)) / .35), op = clamp(claves(c.op, t, 1)) * sal;
    const dy = claves(c.dy, t, 2.4), e = t - t0;
    const vis = t >= t0 && t <= t1 && op > .01 && Math.max(a, b) > .01;
    const pos = P(c.u, c.v, dy + (vis ? Math.sin(e * 1.7) * vai * alto : 0));
    sp.position.copy(pos); halo.position.copy(pos); chispa.position.copy(pos);
    sp.visible = halo.visible = vis;
    const k = Math.max(rebote(e / .6), .001);
    if (vis) {
      dibuja(a, b, s);
      sp.scale.set(alto * asp * k, alto * k, 1);
      mat.opacity = op * clamp(e / .12); mat.rotation = .05 * Math.sin(e * 1.1);
      halo.scale.setScalar(alto * 2.1 * k * (1 + .06 * Math.sin(t * 3.1)));
      halo.material.opacity = op * Math.max(a, b) * (.42 + .1 * Math.sin(t * 2.3));
    }
    let f = 0;
    for (const td of flashes) { const x = (t - td) / .5; if (x >= 0 && x < 1) f = Math.max(f, 1 - x); }
    chispa.visible = vis && f > .01;
    if (chispa.visible) { chispa.scale.setScalar(alto * (1.1 + 2.6 * (1 - f))); chispa.material.opacity = op * f * .95; }
    // sombra en el papel: crece y se aclara con la altura; se va mientras el objeto se hunde
    const h = Math.max(dy, 0), hund = clamp(dy / .6 + 1);
    sombra.visible = vis && hund > .01;
    if (sombra.visible) {
      sombra.position.copy(P(c.u, c.v, .04));
      const r = alto * (.42 + .1 * h) * k;
      sombra.scale.set(r, 1, r);
      sombra.material.opacity = (c.sombra ?? .45) * op * Math.max(a, b) * hund / (1 + .3 * h);
    }
  });
}
// ------------------------------------------------------------------ GUÍA DE GRACIA (4-dic-2026, T7_direccion de
// er_lugares_pisaste: «te da la DIRECCIÓN exacta… busca el pueblo… / busca a la mujer albináurica… en una cueva»)
// Los rayos dorados de la «guía de gracia» de Elden Ring (los que salen de un lugar de gracia y señalan adónde ir) puestos
// en el mapa como la dirección que alguien te da: hebras de luz que nacen en `de` (a `dyDe` sobre el papel: el objeto que
// da la pista), bajan en arco ondulando y se posan en `a`, donde se abre un ANILLO de luz en el suelo que late con cada
// rayo que llega y se queda (el sitio señalado; `radio` = el tamaño de la ZONA, no un alfiler fino). Nace un rayo cada
// `cada` s de t0 a t1; cada uno tarda `vuelo` s y arrastra una estela de `n` chispas aditivas que se recoge al llegar.
// c: de [u, v], dyDe (2.4), a [u, v], dyA (.2), t0, t1, cada (.3), vuelo (1.4), n (16), tam (.4), arco (1.4: lo que sube
// el arco sobre la recta), onda (.3: ondular lateral), abre (.5: lo que se separan los rayos a media ida), estela (.32:
// largo de la estela, fracción del camino), radio (1.2), anillo (true), color ('#ffd27a'), op (claves: todo; el anillo se
// queda mientras op > 0), semilla, ancla (sobre el anillo), estrella. Determinista: todo sale de t y de `semilla`.
function capaGuiaGraciaEr7(c) {
  const col = new THREE.Color(c.color || '#ffd27a'), t0 = c.t0 ?? 0, t1 = c.t1 ?? t0 + 2, cada = c.cada || .3;
  const vuelo = c.vuelo || 1.4, n = c.n || 16, tam = c.tam || .4, R = c.radio || 1.2, r = rnd(c.semilla || 7);
  const arco = c.arco ?? 1.4, onda = c.onda ?? .3, abre = c.abre ?? .5, estela = c.estela ?? .32;
  const ease = s => s * (1.25 - .25 * s);                // sale rápido de la mano y se posa despacio
  const texC = texturaRadial('rgba(255,240,200,1)', 'rgba(255,190,80,0)');
  const rayos = [];
  for (let i = 0; t0 + i * cada <= t1 + 1e-6; i++) {
    const sp = [];
    for (let j = 0; j < n; j++) {
      const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texC, color: col, blending: THREE.AdditiveBlending,
        depthWrite: false, transparent: true }));
      s.renderOrder = 9; s.visible = false; scene.add(s); sp.push(s);
    }
    rayos.push({ td: t0 + i * cada, sp, ph: r() * 6.283, lado: r() * 2 - 1, fr: .8 + r() * .5, al: .75 + r() * .5, vel: .9 + r() * .2 });
  }
  // el ANILLO: aro de luz con el centro suave (textura de canvas), plano sobre el papel
  const cvA = document.createElement('canvas'); cvA.width = cvA.height = 256;
  const gA = cvA.getContext('2d'), grA = gA.createRadialGradient(128, 128, 0, 128, 128, 128);
  grA.addColorStop(0, 'rgba(255,230,160,.22)'); grA.addColorStop(.62, 'rgba(255,220,140,.10)');
  grA.addColorStop(.8, 'rgba(255,236,180,1)'); grA.addColorStop(.88, 'rgba(255,210,120,.55)'); grA.addColorStop(1, 'rgba(255,190,80,0)');
  gA.fillStyle = grA; gA.fillRect(0, 0, 256, 256);
  const texA = new THREE.CanvasTexture(cvA); texA.colorSpace = THREE.SRGBColorSpace;
  const aro = new THREE.Mesh(new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: texA,
    color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  aro.renderOrder = 7; aro.visible = false; scene.add(aro);
  const luz = new THREE.PointLight(col, 0, R * 5, 1.6); scene.add(luz);
  if (c.ancla) anclasDef[c.ancla] = () => P(c.a[0], c.a[1], .4);
  const tA = t0 + vuelo * .9;                             // el primer rayo (vel .9-1.1) toca el suelo
  const pto = new THREE.Vector3();
  actualizables.push(t => {
    const op = clamp(claves(c.op, t, 1));
    const A = P(c.de[0], c.de[1], c.dyDe ?? 2.4), B = P(c.a[0], c.a[1], c.dyA ?? .2);
    const dx = B.x - A.x, dz = B.z - A.z, L = Math.hypot(dx, dz) || 1, nx = -dz / L, nz = dx / L;
    let pulso = 0;
    for (const q of rayos) {
      const dur = vuelo * q.vel, x = (t - q.td) / dur, llega = t - q.td - dur;
      if (llega >= 0 && llega < .5) pulso = Math.max(pulso, 1 - llega / .5);
      const recoge = 1 - clamp((x - 1) / (estela + .1));
      for (let j = 0; j < n; j++) {
        const s = q.sp[j], sj = x - j * estela / n;
        s.visible = op > .01 && x >= 0 && sj >= 0 && recoge > .01;
        if (!s.visible) continue;
        const u = ease(Math.min(sj, 1)), env = Math.sin(Math.PI * u);
        const w = q.lado * abre * env + onda * Math.sin(u * 9.4 * q.fr + q.ph + t * 2.2) * env;
        pto.set(A.x + dx * u + nx * w, A.y + (B.y - A.y) * u + arco * q.al * env * (1 - .35 * u), A.z + dz * u + nz * w);
        s.position.copy(pto);
        const f = 1 - j / n;
        s.scale.setScalar(tam * (.35 + .65 * f) * (1 + .15 * Math.sin(t * 13 + j)));
        s.material.opacity = op * Math.pow(f, 1.4) * recoge * clamp(x / .1) * .9;
      }
    }
    const ka = t >= tA ? Math.max(rebote((t - tA) / .6), .001) : 0;
    aro.visible = (c.anillo ?? true) && ka > 0 && op > .01;
    if (aro.visible) {
      aro.position.copy(P(c.a[0], c.a[1], .05));
      const late = (1 + .05 * Math.sin(t * 3) + .08 * pulso) * R * ka;
      aro.scale.set(late, 1, late);
      aro.material.opacity = Math.min(1, op * (.7 + .2 * Math.sin(t * 2.6) + .4 * pulso));
    }
    luz.position.copy(P(c.a[0], c.a[1], 1.2)); luz.intensity = aro.visible ? op * (8 + 14 * pulso) : 0;
  });
}

// ---- REGISTRO: estas 2 líneas van en el despachador de capas, justo DESPUÉS de
//      `      else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);`  (hoy l. 7412 de atlas.js)

// ##### er_lugares_pisaste T8 (integrado 4-dic-2026) #####
// DÓNDE VA: (1) las funciones, justo ANTES de la línea «(async () => {» (hoy l. 7307 de nucleo/atlas3d/atlas.js, tras el bloque
// E1_minas); (2) las 6 líneas de despacho, justo DESPUÉS de
//       else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);
// Solo se AGREGA: no cambia nada de lo que ya hay. Ninguna es async (todo procedural, sin cargar archivos).
// Probado sin GPU: node --check del atlas.js parcheado, prueba de humo en node con three.js de vendor (57 objetos, 0 NaN en 35 s
// de toma) y chequeo.py con Kit leyendo el atlas.js parcheado: 0 ERROR.

// ------------------------------------------------------------------ T8 · EL MAPA ES UN EXPEDIENTE (er_lugares_pisaste, 4-dic):
// alfileres de latón que se clavan en el papel, mancha de sangre que se extiende, cúpula de cielo falso, faros de luz, el HILO
// ROJO de expediente que une los alfileres y el LACRE que lo sella. Todas siguen al papel cuando la capa «escritorio» lo ondula
// (ondPapelT8 = la misma onda que pone la capa «mapa» × E._papel; sin escritorio vale 0).
function ondPapelT8(u, v, t) {
  const k = E._papel ? E._papel(t) : 0;
  if (!(k > 0)) return 0;
  u = clamp(u); v = clamp(v);
  const bx = Math.min(u, 1 - u) * MAPA, bz = Math.min(v, 1 - v) * D;
  return k * (.16 + .2 * (1 + Math.sin(u * 7.3 + v * 3.1)) * (.5 + .5 * Math.sin(v * 5.7 - u * 2.3 + 1))
    + .7 * Math.exp(-bx / 3.2) + .5 * Math.exp(-bz / 3.2) + 1.1 * Math.exp(-bx / 5) * Math.exp(-bz / 5)
    - .14 * Math.exp(-Math.abs(u - .5) * MAPA / 1.4) - .1 * Math.exp(-Math.abs(v - .5) * D / 1.4));
}
function sombraBlobT8() {
  const m = new THREE.Mesh(new THREE.CircleGeometry(.5, 32).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaRadial('rgba(0,0,0,.8)', 'rgba(0,0,0,0)'), transparent: true, depthWrite: false }));
  m.renderOrder = 4; scene.add(m); return m;
}
function destelloT8(c1, c2) {
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial(c1, c2), blending: THREE.AdditiveBlending,
    depthWrite: false, transparent: true }));
  s.visible = false; scene.add(s); return s;
}

// ALFILER (alfiler_t8): un alfiler de latón cae de punta y se clava en (u, v) en t0 (cae acelerando durante `caida`, vibra al
// clavarse y levanta un anillo de polvo del papel); `late` [t] = la cabeza destella; `hunde` {t, dur, k} = se hunde en el papel
// (k = parte de la aguja que entra; «ciudad enterrada»); t1 = se va. La aguja sigue .9 por debajo del papel (nunca flota).
// u, v, t0, caida (.38), desde (altura de la caída, 9), alto (aguja fuera del papel, 2.6), radio (cabeza, .5), color ('#d6b66e'),
// inclina (grados, 7), rumbo (grados del vuelco), late ([t]), hunde ({t, dur, k}), t1, op (claves), ancla (la cabeza), semilla.
function capaAlfilerT8(c) {
  const alto = c.alto ?? 2.6, rad = c.radio ?? .5, t0 = c.t0 ?? 0, caida = c.caida ?? .38, t1 = c.t1 ?? 1e9, desde = c.desde ?? 9;
  const r = rnd(c.semilla || 11);
  const metal = new THREE.MeshStandardMaterial({ color: c.color || '#d6b66e', metalness: .85, roughness: .28, emissive: '#3a2a0c',
    emissiveIntensity: .55 });
  const acero = new THREE.MeshStandardMaterial({ color: '#c9ccd2', metalness: .9, roughness: .25 });
  const BAJO = .9, largo = alto + BAJO, pin = new THREE.Group();
  const aguja = new THREE.Mesh(new THREE.CylinderGeometry(rad * .09, rad * .025, largo, 10), acero);
  aguja.position.y = largo / 2 - BAJO;
  const cuello = new THREE.Mesh(new THREE.CylinderGeometry(rad * .36, rad * .55, rad * .5, 20), metal);
  cuello.position.y = alto + rad * .1;
  const cabeza = new THREE.Mesh(new THREE.SphereGeometry(rad, 28, 18), metal);
  cabeza.position.y = alto + rad * .78;
  for (const m of [aguja, cuello, cabeza]) { m.castShadow = true; m.receiveShadow = true; pin.add(m); }
  const raiz = new THREE.Group(); raiz.add(pin); scene.add(raiz);
  const inc = (c.inclina ?? 7) * Math.PI / 180, rum = (c.rumbo ?? r() * 360) * Math.PI / 180;
  const eje = new THREE.Vector3(Math.cos(rum), 0, Math.sin(rum)), q = new THREE.Quaternion();
  const sombra = sombraBlobT8();
  const anillo = new THREE.Mesh(new THREE.RingGeometry(.55, 1, 40).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: '#efe1bf', transparent: true, depthWrite: false, opacity: 0 }));
  anillo.renderOrder = 4; scene.add(anillo);
  const halo = destelloT8('rgba(255,236,180,1)', 'rgba(255,190,90,0)');
  const late = [t0, ...(c.late || [])];
  const hunde = c.hunde || null;
  const cabezaW = new THREE.Vector3();
  if (c.ancla) anclasDef[c.ancla] = () => { raiz.updateMatrixWorld(true); return cabeza.getWorldPosition(new THREE.Vector3()); };
  actualizables.push(t => {
    const vis = t >= t0 - caida && t <= t1 + .3;
    raiz.visible = sombra.visible = vis; anillo.visible = vis && t >= t0 && t < t0 + .6;
    if (!vis) { halo.visible = false; return; }
    const op = claves(c.op, t, 1) * (1 - clamp((t - t1) / .3));
    const base = P(c.u, c.v, ondPapelT8(c.u, c.v, t));
    const s = clamp((t - (t0 - caida)) / caida), e = s * s;                     // cae acelerando, de punta
    const tl = t - t0;
    const hun = hunde ? (hunde.k ?? .5) * alto * suave5((t - hunde.t) / (hunde.dur || .7)) : 0;
    raiz.position.set(base.x, base.y + desde * (1 - e) - hun, base.z);
    const vib = tl > 0 ? .3 * Math.sin(tl * 34) * Math.exp(-tl * 7) : 0;      // vibra al clavarse
    q.setFromAxisAngle(eje, inc * clamp(tl / .12 + .0001) + vib); raiz.quaternion.copy(q);
    raiz.rotation.y += (1 - s) * 2.2;                                           // gira un poco mientras cae
    const altura = Math.max(0, raiz.position.y - base.y);
    sombra.position.set(base.x, base.y + .04 + Math.min(.1, altura * .02), base.z);
    sombra.scale.setScalar(rad * (1.8 + altura * .25));
    sombra.material.opacity = op * (.25 + .5 * (1 - clamp(altura / desde)));
    const ka = clamp(tl / .55);
    anillo.position.set(base.x, base.y + .05, base.z); anillo.scale.setScalar(rad * (.8 + 4.2 * suave(ka)));
    anillo.material.opacity = op * .55 * (1 - ka) * (tl >= 0 ? 1 : 0);
    let k = 0;
    for (const tt of late) { const d = t - tt; if (d >= 0 && d < 1.2) k = Math.max(k, Math.exp(-d * 4) * clamp(d / .06)); }
    raiz.updateMatrixWorld(true); cabeza.getWorldPosition(cabezaW);              // matriz al día (cuadros sueltos en paralelo)
    halo.position.copy(cabezaW); halo.scale.setScalar(rad * (3 + 4 * (1 - k))); halo.material.opacity = k * .9 * op;
    halo.visible = k * op > .01;
    metal.emissiveIntensity = .55 + 1.6 * k;
    for (const m of [metal, acero]) { m.transparent = op < .999; m.opacity = op; }
  });
}

// MANCHA (mancha_t8): mancha de sangre que se extiende por el papel en (u, v) desde t0 durante dur (más deprisa hacia un lado,
// con salpicaduras) y se queda; u, v, t0, dur (.9), radio (2.2), color ('#7a0f0c'), semilla, t1, op.
function capaManchaT8(c) {
  const t0 = c.t0 ?? 0, dur = c.dur || .9, R = c.radio || 2.2, t1 = c.t1 ?? 1e9, r = rnd(c.semilla || 23);
  const cv = document.createElement('canvas'); cv.width = cv.height = 512;
  const g = cv.getContext('2d'), col = new THREE.Color(c.color || '#7a0f0c');
  const rgb = (a, f = 1) => `rgba(${Math.round(col.r * 255 * f)},${Math.round(col.g * 255 * f)},${Math.round(col.b * 255 * f)},${a})`;
  for (let i = 0; i < 26; i++) {                                    // cuerpo: manchones que se solapan, corridos hacia +x
    const a = r() * 6.28, d = r() * 120, x = 256 + Math.cos(a) * d * 1.25, y = 256 + Math.sin(a) * d * .8, rr = 50 + r() * 70;
    const gr = g.createRadialGradient(x, y, 0, x, y, rr);
    gr.addColorStop(0, rgb(.85, .8 + r() * .3)); gr.addColorStop(.7, rgb(.75)); gr.addColorStop(1, rgb(0));
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, rr, 0, 6.29); g.fill();
  }
  for (let i = 0; i < 60; i++) {                                    // salpicaduras
    const a = r() * 6.28, d = 150 + r() * 95, x = 256 + Math.cos(a) * d, y = 256 + Math.sin(a) * d * .85, rr = 2 + r() * 9;
    g.fillStyle = rgb(.8, .7); g.beginPath(); g.arc(x, y, rr, 0, 6.29); g.fill();
  }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const mat = new THREE.MeshStandardMaterial({ map: tex, transparent: true, depthWrite: false, roughness: .35, metalness: .1,
    polygonOffset: true, polygonOffsetFactor: -2 });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(2 * R, 2 * R).rotateX(-Math.PI / 2), mat);
  m.renderOrder = 3; m.rotation.y = r() * 6.28; scene.add(m);
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1 + .3; m.visible = vis; if (!vis) return;
    const k = suave5((t - t0) / dur), op = claves(c.op, t, 1) * (1 - clamp((t - t1) / .3));
    const p = P(c.u, c.v, .03 + ondPapelT8(c.u, c.v, t));
    m.position.copy(p); m.scale.set(.12 + .88 * k, 1, .12 + .88 * Math.pow(k, 1.6));
    mat.opacity = op * clamp(k * 4);
  });
}

// CIELO FALSO (cielo_t8): sobre (u, v) se cierra una cúpula de cielo nocturno estrellado (Nokron, la ciudad bajo un cielo
// falso): crece del papel hacia arriba en dur; dentro, el papel se tiñe de noche y las estrellas giran despacio.
// u, v, t0, dur (1.0), radio (3.2), alto (.8 × radio), semilla, t1, op.
function capaCieloT8(c) {
  const t0 = c.t0 ?? 0, dur = c.dur || 1, R = c.radio || 3.2, A = c.alto ?? R * .8, t1 = c.t1 ?? 1e9, r = rnd(c.semilla || 31);
  const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 512;
  const g = cv.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 0, 512);
  gr.addColorStop(0, 'rgba(10,12,40,.92)'); gr.addColorStop(.6, 'rgba(28,30,82,.72)'); gr.addColorStop(1, 'rgba(70,80,150,.35)');
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 512);
  for (let i = 0; i < 520; i++) {
    const x = r() * 1024, y = r() * 430, s = r() < .08 ? 2.6 : .7 + r() * 1.3;
    g.fillStyle = `rgba(235,238,255,${.55 + r() * .45})`; g.beginPath(); g.arc(x, y, s, 0, 6.29); g.fill();
  }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.wrapS = THREE.RepeatWrapping;
  const matC = new THREE.MeshBasicMaterial({ map: tex, transparent: true, side: THREE.DoubleSide, depthWrite: false });
  const cupula = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 20, 0, Math.PI * 2, 0, Math.PI / 2), matC);
  cupula.renderOrder = 6; scene.add(cupula);
  const matD = new THREE.MeshBasicMaterial({ color: '#141a44', transparent: true, depthWrite: false, polygonOffset: true,
    polygonOffsetFactor: -2 });
  const disco = new THREE.Mesh(new THREE.CircleGeometry(1, 48).rotateX(-Math.PI / 2), matD);
  disco.renderOrder = 3; scene.add(disco);
  const borde = new THREE.Mesh(new THREE.RingGeometry(.96, 1.08, 64).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: '#9fb4ff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  borde.renderOrder = 5; scene.add(borde);
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1 + .4; cupula.visible = disco.visible = borde.visible = vis; if (!vis) return;
    const k = suave5((t - t0) / dur), op = claves(c.op, t, 1) * (1 - clamp((t - t1) / .4));
    const p = P(c.u, c.v, .04 + ondPapelT8(c.u, c.v, t));
    const rr = R * (.35 + .65 * k);
    cupula.position.copy(p); cupula.scale.set(rr, A * k + .01, rr); cupula.rotation.y = t * .12;
    disco.position.copy(p); disco.scale.setScalar(rr);
    borde.position.copy(p).add(new THREE.Vector3(0, .02, 0)); borde.scale.setScalar(rr);
    matC.opacity = op * .78 * clamp(k * 2); matD.opacity = op * .55 * k;
    borde.material.opacity = op * (.5 + .25 * Math.sin(t * 5)) * k;
  });
}

// FAROS (faro_t8): de cada punto sube una columna de luz que se ve desde lejos («no están escondidos»), escalonadas `cada` s.
// puntos [[u, v]], t0, cada (.12), dur (subida, .5), alto (16), radio (.55), color ('#ffd27a'), t1, op.
function capaFaroT8(c) {
  const t0 = c.t0 ?? 0, cada = c.cada ?? .12, dur = c.dur || .5, A = c.alto || 16, R = c.radio || .55, t1 = c.t1 ?? 1e9;
  const cv = document.createElement('canvas'); cv.width = 8; cv.height = 256;
  const g = cv.getContext('2d'), gr = g.createLinearGradient(0, 256, 0, 0);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.25, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 8, 256);
  const tex = new THREE.CanvasTexture(cv);
  const cols = (c.puntos || []).map((pt, i) => {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(R, R * 1.25, 1, 24, 1, true).translate(0, .5, 0),
      new THREE.MeshBasicMaterial({ map: tex, color: c.color || '#ffd27a', transparent: true, depthWrite: false,
        blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    m.renderOrder = 7; scene.add(m);
    const pie = destelloT8('rgba(255,226,150,1)', 'rgba(255,190,90,0)');
    return { m, pie, u: pt[0], v: pt[1], ti: t0 + i * cada };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (1 - clamp((t - t1) / .5));
    for (const f of cols) {
      const k = suave5((t - f.ti) / dur), vis = k > .001 && op > .001;
      f.m.visible = f.pie.visible = vis; if (!vis) continue;
      const p = P(f.u, f.v, ondPapelT8(f.u, f.v, t));
      f.m.position.copy(p); f.m.scale.set(1, A * k, 1);
      f.m.material.opacity = op * (.55 + .08 * Math.sin(t * 9 + f.ti * 3));
      f.pie.position.copy(p).add(new THREE.Vector3(0, .3, 0)); f.pie.scale.setScalar(R * 7); f.pie.material.opacity = op * .7 * k;
    }
  });
}

// HILO ROJO (hilo_rojo_t8): un hilo de lana roja de expediente se tiende de punto en punto a velocidad constante desde t0
// durante dur: el tramo que avanza va tirante hacia la punta (con un destello), al llegar a cada alfiler se anuda (el nudo late)
// y el tramo queda colgando con su comba y un leve vaivén; `tenso` (claves 0-1) lo va tensando hasta casi recto.
// puntos [[u, v, dy]] (dy = altura del nudo sobre el papel), t0, dur, color ('#b3261e'), grosor (radio, .11),
// comba (por unidad de largo, .035; tope 1.6), tenso (claves), t1, op.
function capaHiloRojoT8(c) {
  const pts = c.puntos || [], t0 = c.t0 ?? 0, dur = c.dur || 3, gro = c.grosor || .11, t1 = c.t1 ?? 1e9;
  const cpu = c.comba ?? .035;
  const mat = new THREE.MeshStandardMaterial({ color: c.color || '#b3261e', roughness: .85, metalness: 0, emissive: '#4a0905',
    emissiveIntensity: .6 });
  const malla = new THREE.Mesh(new THREE.BufferGeometry(), mat); malla.castShadow = true; malla.frustumCulled = false; scene.add(malla);
  const nudos = pts.map(() => {
    const n = new THREE.Mesh(new THREE.SphereGeometry(gro * 2.3, 14, 10), mat); n.castShadow = true; n.visible = false; scene.add(n);
    return { n, h: destelloT8('rgba(255,120,90,1)', 'rgba(220,40,20,0)') };
  });
  const punta = destelloT8('rgba(255,210,170,1)', 'rgba(255,60,30,0)');
  const largos = [];
  for (let i = 0; i < pts.length - 1; i++) largos.push(Math.hypot((pts[i + 1][0] - pts[i][0]) * MAPA, (pts[i + 1][1] - pts[i][1]) * D));
  const total = largos.reduce((a, b) => a + b, 0) || 1;
  const llega = [t0]; { let ac = 0; for (const L of largos) { ac += L; llega.push(t0 + dur * ac / total); } }
  const W3 = (i, t) => P(pts[i][0], pts[i][1], (pts[i][2] ?? 2.2) + ondPapelT8(pts[i][0], pts[i][1], t));
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1 + .3 && pts.length > 1;
    malla.visible = punta.visible = vis; nudos.forEach(o => { o.n.visible = o.h.visible = false; });
    if (!vis) return;
    const op = claves(c.op, t, 1) * (1 - clamp((t - t1) / .3)), tens = claves(c.tenso, t, 0);
    const avance = clamp((t - t0) / dur) * total;
    const muestras = []; let ac = 0, tip = null;
    for (let i = 0; i < largos.length && ac < avance - 1e-6; i++) {
      const A = W3(i, t), B = W3(i + 1, t), L = largos[i], fin = Math.min(1, (avance - ac) / L), hecho = fin >= 1;
      const relaja = hecho ? suave((t - llega[i + 1]) / .45) : 0;            // al anudarse, el tramo cede y cuelga
      const cb = Math.min(1.6, cpu * L) * relaja * (1 - .88 * tens);
      const lado = new THREE.Vector3(-(B.z - A.z), 0, B.x - A.x).normalize();
      const vai = .18 * Math.sin(t * 2.3 + i * 1.7) * relaja * (1 - tens);
      const n = Math.max(6, Math.ceil(L * fin / .7));
      for (let j = (muestras.length ? 1 : 0); j <= n; j++) {
        const q = fin * j / n, cur = 4 * q * (1 - q);
        const p = A.clone().lerp(B, q);
        p.y -= cb * cur; p.addScaledVector(lado, vai * cur);
        muestras.push(p);
      }
      if (!hecho) tip = muestras[muestras.length - 1];
      ac += L;
    }
    if (muestras.length < 2) { malla.visible = false; punta.visible = false; return; }
    const curva = new THREE.CatmullRomCurve3(muestras, false, 'centripetal');
    const geo = new THREE.TubeGeometry(curva, Math.min(700, muestras.length * 2), gro, 6, false);
    malla.geometry.dispose(); malla.geometry = geo;
    pts.forEach((_, i) => {
      if (t < llega[i]) return;
      const o = nudos[i], p = W3(i, t), d = t - llega[i], k = Math.exp(-d * 3.5) * clamp(d / .05);
      o.n.visible = true; o.n.position.copy(p);
      o.h.visible = k * op > .01; o.h.position.copy(p); o.h.scale.setScalar(gro * 30 * (1 - .5 * k)); o.h.material.opacity = k * op;
    });
    punta.visible = !!tip && op > .01;
    if (tip) { punta.position.copy(tip); punta.scale.setScalar(gro * 22 * (1 + .15 * Math.sin(t * 40))); punta.material.opacity = op; }
    mat.transparent = op < .999; mat.opacity = op;
  });
}

// EQUIS_TESORO (9-dic-2026, tes_tesoros_escondidos at_gancho: «quince tesoros escondidos de Skyrim»): la X roja de los
// MAPAS DEL TESORO de Skyrim, pintada a mano sobre el papel en cada sitio real: dos trazos de pincel (el segundo cruza al
// primero), gruesos en medio y afilados en las puntas, con su filo pálido debajo y un charquito de tinta que se abre al
// apoyar el pincel. `foco` = una de las X crece y late («hasta el número uno»); `apaga` = las demás se van a `apaga.op`.
// Campos: marcas [{u, v, t (local: empieza la X), tam?, giro?}], tam (2.0 unidades: largo del trazo), ancho (.34),
// dur (.32 s por X), color ('#9b1a10'), filo ('#f3e6c4'), filoK (.5), dy (.05), t1 (se apagan en .4 s), op (claves),
// foco {i, t, escala (1.7), late (1.1 s)}, apaga {t, op (.18)}, semilla.
function capaEquisTesoro(c) {
  const N = 40, ms = c.marcas || [], TAM = c.tam || 2.0, AN = c.ancho || .34, DUR = c.dur || .32, r = rnd(c.semilla || 21);
  const foco = c.foco || null, apaga = c.apaga || null;
  const cinta = (color, orden) => {
    const pos = new Float32Array(N * 2 * 3), idx = [];
    for (let i = 0; i < N - 1; i++) { const q = i * 2; idx.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setIndex(idx);
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color, transparent: true, depthWrite: false, side: THREE.DoubleSide }));
    m.renderOrder = orden; m.frustumCulled = false; m.visible = false; scene.add(m);
    return { m, pos };
  };
  const charco = (color, orden) => {
    const m = new THREE.Mesh(new THREE.CircleGeometry(1, 28), new THREE.MeshBasicMaterial({ color, transparent: true, depthWrite: false }));
    m.rotation.x = -Math.PI / 2; m.renderOrder = orden; m.frustumCulled = false; m.visible = false; scene.add(m);
    return m;
  };
  const X = ms.map((mk, j) => {
    const g = ((mk.giro ?? (r() * 16 - 8)) + 45) * Math.PI / 180, tam = (mk.tam || 1) * TAM;
    const trazos = [g, g + Math.PI / 2 + (r() - .5) * .25].map((a, k) => {
      const pts = [], cu = (r() - .5) * .18, f = r() * 6;
      for (let i = 0; i < N; i++) {
        const s = i / (N - 1), d = (s - .5) * tam;
        const curva = cu * tam * (1 - (2 * s - 1) ** 2);              // el pincel no va recto: un pelín de arco
        const x = Math.cos(a) * d - Math.sin(a) * curva, z = -Math.sin(a) * d - Math.cos(a) * curva;
        const presion = Math.pow(clamp(s / .12), .55) * (1 - .82 * suave((s - .72) / .28)) * (1 + .12 * Math.sin(s * 7 + f));
        pts.push({ x, z, w: AN * presion * (k ? .92 : 1) });
      }
      pts.forEach((p, i) => {
        const a2 = pts[Math.max(i - 1, 0)], b = pts[Math.min(i + 1, N - 1)];
        const dx = b.x - a2.x, dz = b.z - a2.z, l = Math.hypot(dx, dz) || 1;
        p.nx = -dz / l; p.nz = dx / l;
      });
      return { pts, filo: cinta(c.filo || '#f3e6c4', 5), tinta: cinta(c.color || '#9b1a10', 6) };
    });
    return { mk, trazos, gota: charco(c.color || '#9b1a10', 6) };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1), t1 = c.t1 ?? 1e9, env = op * (1 - suave((t - t1) / .4));
    X.forEach((x, j) => {
      const t0 = x.mk.t ?? 0;
      let esc = 1, opj = env;
      if (foco && foco.i === j) {
        const k = suave((t - foco.t) / .5);
        esc = 1 + ((foco.escala || 1.7) - 1) * k * (1 + .06 * Math.sin((t - foco.t) * Math.PI * 2 / (foco.late || 1.1)) * k);
      } else if (apaga) opj = env * (1 - (1 - (apaga.op ?? .18)) * suave((t - apaga.t) / .6));
      const base = P(x.mk.u, x.mk.v, c.dy ?? .05);
      x.trazos.forEach((tr, k) => {
        const prog = suave((t - t0 - k * DUR * .55) / (DUR * .55)), segs = Math.floor(prog * (N - 1));
        const vis = opj > .01 && segs > 0;
        tr.filo.m.visible = tr.tinta.m.visible = vis;
        if (!vis) return;
        for (const [q, fac] of [[tr.filo, 1.7], [tr.tinta, 1]]) {
          for (let i = 0; i < N; i++) {
            const p = tr.pts[i], w = p.w * fac * .5 * esc, o = i * 6;
            q.pos[o] = base.x + p.x * esc + p.nx * w; q.pos[o + 1] = base.y + k * .004; q.pos[o + 2] = base.z + p.z * esc + p.nz * w;
            q.pos[o + 3] = base.x + p.x * esc - p.nx * w; q.pos[o + 4] = base.y + k * .004; q.pos[o + 5] = base.z + p.z * esc - p.nz * w;
          }
          q.m.geometry.attributes.position.needsUpdate = true;
          q.m.geometry.setDrawRange(0, segs * 6);
        }
        tr.filo.m.material.opacity = opj * (c.filoK ?? .5); tr.tinta.m.material.opacity = opj * .95;
      });
      const kg = suave((t - t0) / .18), vg = opj > .01 && t >= t0;
      x.gota.visible = vg;
      if (vg) {
        const R = AN * 1.25 * (.4 + .6 * kg) * esc;
        x.gota.position.set(base.x, base.y - .002, base.z); x.gota.scale.set(R, R, R); x.gota.material.opacity = opj * .9 * kg;
      }
    });
  });
}

// PILARES GIRATORIOS (9-dic-2026, tes_tesoros_escondidos at_p6: «tres pilares giratorios con una serpiente, una ballena y
// un águila», el puzle de las ruinas nórdicas de Skyrim): tres pilares de piedra hexagonales que BROTAN del papel (o de su
// losa) en fila, GIRAN deprisa y frenan uno a uno hasta enseñar de frente su animal tallado (serpiente, ballena, águila,
// dibujados a cincel en el canvas: sin imágenes de fuera); al pararse el relieve se enciende un instante. En t1 se hunden.
// Campos: u, v (centro de la fila), sep (1.1 unidades entre pilares), giroFila (grados: rumbo de la fila; 0 = oeste-este),
// radio (.3), alto (2.1), t0 (brotan, escalonados .15 s), sube (.8 s), paradas [t, t, t] (LOCALES: cada pilar frena y queda
// de frente), frena (1.0 s de frenada), vel (6 rad/s), glifos (['serpiente', 'ballena', 'aguila']), color (piedra),
// brillo (color del relieve al pararse), t1 (se hunden en .7 s), op (claves), frente (grados extra: hacia dónde miran al
// pararse; 0 = hacia el sur, la cámara de siempre), semilla, hunde (.7 s: lo que tardan en hundirse desde t1),
// piedras {t, n (6), radio (1.7: anillo alrededor de la fila), tam (.6), color} = «piedras enormes»: bloques de roca
// tosca que brotan del papel uno tras otro (.09 s) alrededor de los pilares y se hunden con ellos en t1.
function _glifoPilarT6(g, nombre, x, y, s) {
  g.save(); g.translate(x, y); g.scale(s, s); g.lineCap = 'round'; g.lineJoin = 'round';
  if (nombre === 'serpiente') {
    g.lineWidth = 13; g.beginPath(); g.moveTo(-30, 70);
    g.bezierCurveTo(40, 60, 40, 15, 0, 5); g.bezierCurveTo(-40, -5, -40, -50, 5, -58); g.stroke();
    g.beginPath(); g.ellipse(14, -62, 15, 10, -.3, 0, 6.2832); g.fill();
    g.lineWidth = 3; g.beginPath(); g.moveTo(28, -66); g.lineTo(42, -70); g.moveTo(42, -70); g.lineTo(48, -76); g.moveTo(42, -70); g.lineTo(49, -66); g.stroke();
  } else if (nombre === 'ballena') {
    g.beginPath(); g.moveTo(-45, 10); g.bezierCurveTo(-45, -30, 30, -35, 42, 0); g.bezierCurveTo(48, 20, 0, 28, -30, 22);
    g.lineTo(-52, 40); g.lineTo(-60, 18); g.lineTo(-68, 0); g.lineTo(-48, 12); g.closePath(); g.fill();
    g.lineWidth = 5; for (const dx of [-8, 4, 16]) { g.beginPath(); g.moveTo(8, -28); g.quadraticCurveTo(dx, -52, dx * 1.6, -62); g.stroke(); }
  } else {                                                              // águila de frente con las alas abiertas
    g.beginPath(); g.moveTo(0, -48); g.lineTo(-12, -30); g.lineTo(-62, -42); g.lineTo(-48, -20); g.lineTo(-70, -12); g.lineTo(-42, 2);
    g.lineTo(-14, 6); g.lineTo(-22, 50); g.lineTo(0, 36); g.lineTo(22, 50); g.lineTo(14, 6); g.lineTo(42, 2); g.lineTo(70, -12);
    g.lineTo(48, -20); g.lineTo(62, -42); g.lineTo(12, -30); g.closePath(); g.fill();
    g.beginPath(); g.ellipse(0, -52, 10, 11, 0, 0, 6.2832); g.fill();
    g.beginPath(); g.moveTo(6, -54); g.lineTo(18, -50); g.lineTo(6, -46); g.closePath(); g.fill();
  }
  g.restore();
}
function _texPilarT6(nombre, semilla, glow) {
  const cv = document.createElement('canvas'); cv.width = 768; cv.height = 384; const g = cv.getContext('2d');
  const r = rnd(semilla);
  if (glow) { g.fillStyle = '#000'; g.fillRect(0, 0, 768, 384); }
  else {
    const gr = g.createLinearGradient(0, 0, 0, 384); gr.addColorStop(0, '#8d877a'); gr.addColorStop(1, '#5b564c');
    g.fillStyle = gr; g.fillRect(0, 0, 768, 384);
    for (let i = 0; i < 2600; i++) { const k = r(); g.fillStyle = `rgba(${k > .5 ? '255,250,235' : '20,16,10'},${.05 + r() * .08})`;
      g.fillRect(r() * 768, r() * 384, 1 + r() * 3, 1 + r() * 3); }
    g.strokeStyle = 'rgba(30,24,16,.75)'; g.lineWidth = 4;                 // aristas del hexágono y bandas talladas
    for (let k = 0; k <= 6; k++) { g.beginPath(); g.moveTo(k * 128, 0); g.lineTo(k * 128, 384); g.stroke(); }
    for (const y of [26, 358]) { g.beginPath(); g.moveTo(0, y); g.lineTo(768, y); g.stroke(); }
    g.strokeStyle = 'rgba(30,24,16,.45)'; g.lineWidth = 2;
    for (let k = 1; k < 6; k++) { g.beginPath(); g.moveTo(k * 128 + 30, 120); g.lineTo(k * 128 + 98, 120); g.moveTo(k * 128 + 30, 264);
      g.lineTo(k * 128 + 98, 264); g.stroke(); }
  }
  // la cara 0 (u de 0 a 1/6) lleva el animal: relieve oscuro con filo claro (cincel)
  if (!glow) { g.fillStyle = 'rgba(240,232,210,.55)'; g.strokeStyle = 'rgba(240,232,210,.55)'; _glifoPilarT6(g, nombre, 66, 194, .78); }
  g.fillStyle = glow ? '#fff' : '#211a12'; g.strokeStyle = glow ? '#fff' : '#211a12'; _glifoPilarT6(g, nombre, 64, 192, .78);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function capaPilaresT6(c) {
  const glifos = c.glifos || ['serpiente', 'ballena', 'aguila'], n = glifos.length, R = c.radio || .3, A = c.alto || 2.1;
  const sep = c.sep || 1.1, rf = (c.giroFila || 0) * Math.PI / 180, t0 = c.t0 ?? 0, sube = c.sube || .8, t1 = c.t1 ?? 1e9;
  const paradas = c.paradas || [], frena = c.frena || 1.0, vel = c.vel || 6, frente = (c.frente || 0) * Math.PI / 180;
  const piezas = glifos.map((gl, i) => {
    const k = i - (n - 1) / 2, du = Math.cos(rf) * k * sep / MAPA, dv = -Math.sin(rf) * k * sep / D;
    const geo = new THREE.CylinderGeometry(R, R * 1.06, A, 6, 1, false);
    const mat = new THREE.MeshStandardMaterial({ map: _texPilarT6(gl, (c.semilla || 6) + i, false), color: c.color || '#ffffff',
      roughness: .92, metalness: 0, emissive: new THREE.Color(c.brillo || '#ffcf70'), emissiveMap: _texPilarT6(gl, 1, true),
      emissiveIntensity: 0, transparent: true });
    const tapa = new THREE.MeshStandardMaterial({ color: '#6b665b', roughness: .95, transparent: true });
    const m = new THREE.Mesh(geo, [mat, tapa, tapa]); m.castShadow = m.receiveShadow = true; scene.add(m);
    return { m, mat, tapa, u: c.u + du, v: c.v + dv, ts: paradas[i] ?? 1e9, tb: t0 + i * .15, fase: i * 1.7 };
  });
  const hunde = c.hunde || .7, rocas = [];
  if (c.piedras) {
    const Pd = c.piedras, rr = rnd(Pd.semilla || 9), nP = Pd.n || 6, RP = Pd.radio || 1.7, TP = Pd.tam || .6;
    const matR = new THREE.MeshStandardMaterial({ color: Pd.color || '#7a7362', roughness: .95, metalness: 0, flatShading: true,
      transparent: true });
    for (let i = 0; i < nP; i++) {
      const m = new THREE.Mesh(new THREE.DodecahedronGeometry(TP, 0), matR); m.castShadow = m.receiveShadow = true;
      const sx = .8 + rr() * .5, sy = 1.0 + rr() * .9, sz = .8 + rr() * .5; m.scale.set(sx, sy, sz); scene.add(m);
      const a = (i / nP) * 6.2832 + rr() * .6, rad = RP * (.85 + rr() * .35);
      rocas.push({ m, mat: matR, u: c.u + Math.cos(a) * rad / MAPA, v: c.v + Math.sin(a) * rad / D * .8, tb: (Pd.t ?? t0) + i * .09,
        ry: rr() * 6.28, rx: (rr() - .5) * .5, h: TP * sy });
    }
  }
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const r of rocas) {
      const kS = suave5((t - r.tb) / .55), kH = suave((t - t1) / hunde), vis = t >= r.tb && kS > .001 && kH < .999 && op > .01;
      r.m.visible = vis; if (!vis) continue;
      const b = P(r.u, r.v, 0);
      r.m.position.set(b.x, b.y + r.h * .55 - (1 - kS) * r.h * 2.1 - kH * r.h * 2.1, b.z);
      r.m.rotation.set(r.rx, r.ry, 0); r.mat.opacity = op;
    }
    for (const p of piezas) {
      const kS = suave5((t - p.tb) / sube), kH = suave((t - t1) / hunde), vis = t >= p.tb && kS > .001 && kH < .999 && op > .01;
      p.m.visible = vis; if (!vis) continue;
      const base = P(p.u, p.v, 0);
      p.m.position.set(base.x, base.y + A / 2 - (1 - kS) * A * 1.02 - kH * A * 1.02, base.z);
      const fin = -Math.PI / 6 + frente, falta = p.ts - t;
      let ang = fin;
      if (falta > 0) ang = fin - (falta < frena ? vel * falta * falta / (2 * frena) : vel * (falta - frena / 2)) - p.fase;
      p.m.rotation.y = ang;
      const e = t - p.ts; p.mat.emissiveIntensity = e >= 0 ? 1.4 * Math.exp(-e * 1.6) + .6 : 0;
      p.mat.opacity = p.tapa.opacity = op;
    }
  });
}

// LACRE (lacre_t8): una barra de lacre encendida baja sobre (u, v) en t0 y deja caer gotas (`gotas` [t]) que forman un charco
// rojo; en `sella` baja un sello de latón, aplasta el charco en un disco de cera con su anillo (liso: sin inventar emblema) y
// se va. u, v, t0, gotas ([t]), sella (t), radio (disco final, 2.4), color ('#8e1b14'), t1, op, semilla.
function capaLacreT8(c) {
  const t0 = c.t0 ?? 0, R = c.radio || 2.4, gotas = c.gotas || [], sel = c.sella ?? (t0 + 2), t1 = c.t1 ?? 1e9;
  const r = rnd(c.semilla || 41);
  const cera = new THREE.MeshStandardMaterial({ color: c.color || '#8e1b14', roughness: .32, metalness: .05, emissive: '#2a0402',
    emissiveIntensity: .5 });
  const laton = new THREE.MeshStandardMaterial({ color: '#c9a45a', metalness: .9, roughness: .3 });
  const madera = new THREE.MeshStandardMaterial({ color: '#4a2c17', roughness: .8 });
  // la barra: cilindro de cera con la punta derretida y una llamita
  const barra = new THREE.Group();
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(.3, .3, 4.4, 16), cera); cuerpo.position.y = 2.2;
  const punta = new THREE.Mesh(new THREE.SphereGeometry(.34, 14, 10), cera);
  barra.add(cuerpo, punta); barra.traverse(o => { if (o.isMesh) o.castShadow = true; });
  barra.rotation.set(0, r() * 6.28, .6); scene.add(barra);
  const llama = destelloT8('rgba(255,236,170,1)', 'rgba(255,110,20,0)');
  // el charco y el disco sellado
  const charco = new THREE.Mesh(new THREE.CylinderGeometry(1, 1.04, 1, 48), cera); charco.receiveShadow = true; charco.castShadow = true;
  scene.add(charco);
  const aro = new THREE.Mesh(new THREE.TorusGeometry(.62, .07, 10, 48).rotateX(Math.PI / 2), cera); aro.castShadow = true; scene.add(aro);
  const gotaG = new THREE.SphereGeometry(.2, 12, 8), gm = gotas.map(() => { const m = new THREE.Mesh(gotaG, cera); scene.add(m); return m; });
  // el sello de latón con mango de madera
  const sello = new THREE.Group();
  const disco = new THREE.Mesh(new THREE.CylinderGeometry(R * .62, R * .62, .35, 40), laton); disco.position.y = .18;
  const mango = new THREE.Mesh(new THREE.CylinderGeometry(.28, .36, 2.6, 16), madera); mango.position.y = 1.65;
  const pomo = new THREE.Mesh(new THREE.SphereGeometry(.52, 18, 12), madera); pomo.position.y = 3.1;
  sello.add(disco, mango, pomo); sello.traverse(o => { if (o.isMesh) o.castShadow = true; }); scene.add(sello);
  const sB = sombraBlobT8(), sS = sombraBlobT8();
  const flash = destelloT8('rgba(255,200,170,1)', 'rgba(200,40,20,0)');
  actualizables.push(t => {
    const vis = t >= t0 && t <= t1 + .3;
    for (const o of [barra, charco, aro, sello, sB, sS, llama, flash, ...gm]) o.visible = false;
    if (!vis) return;
    const op = claves(c.op, t, 1) * (1 - clamp((t - t1) / .3));
    const base = P(c.u, c.v, ondPapelT8(c.u, c.v, t));
    // barra: baja en .5 s, tiembla mientras gotea, se va antes del sello
    const baja = suave5((t - t0) / .5), va = suave5((t - (sel - .75)) / .45), hb = 3.4 + 9 * (1 - baja) + 10 * va;
    if (va < 1) {
      barra.visible = true;
      barra.position.set(base.x - .9 - 4 * va, base.y + hb, base.z + .3);
      barra.rotation.x = .05 * Math.sin(t * 7);
      llama.visible = true; llama.position.copy(barra.position).add(new THREE.Vector3(0, -.15, 0));
      llama.scale.set(.9 + .1 * Math.sin(t * 23), 1.3 + .2 * Math.sin(t * 17), 1); llama.material.opacity = op * (1 - va);
      sB.visible = true; sB.position.set(barra.position.x, base.y + .05, barra.position.z); sB.scale.setScalar(2.2 + hb * .2);
      sB.material.opacity = op * .35 * (1 - va);
    }
    // gotas: caen de la punta al papel en .28 s; cada una agranda el charco
    let n = 0;
    gotas.forEach((tg, i) => {
      const k = (t - tg) / .28;
      if (k >= 1) n++;
      else if (k >= 0) { const m = gm[i]; m.visible = true; m.position.set(base.x - .9 + .9 * k, base.y + 3.2 * (1 - k * k), base.z + .3 * (1 - k)); }
    });
    const prensa = suave5((t - sel) / .18);
    const rC = n ? R * (.32 + .12 * n) * (1 - prensa) + R * prensa : 0, hC = .28 * (1 - prensa) + .14 * prensa;
    if (rC > 0) {
      charco.visible = true; charco.position.set(base.x, base.y + hC / 2 + .02, base.z); charco.scale.set(rC, hC, rC);
    }
    if (prensa > 0) { aro.visible = true; aro.position.set(base.x, base.y + hC + .03, base.z); aro.scale.setScalar(R * prensa); }
    // el sello: baja, aprieta en `sella`, sube y se va
    const sb = suave5((t - (sel - .4)) / .4), ss = suave5((t - (sel + .25)) / .5);
    if (sb > 0 && ss < 1) {
      sello.visible = true;
      sello.position.set(base.x + 3 * ss, base.y + hC + 7 * (1 - sb) + 8 * ss - .05 * prensa * (1 - ss), base.z - 2 * ss);
      sS.visible = true; sS.position.set(sello.position.x, base.y + .06, sello.position.z); sS.scale.setScalar(R * 1.6 + (sello.position.y - base.y) * .25);
      sS.material.opacity = op * .4 * (1 - ss);
    }
    const kf = t >= sel ? Math.exp(-(t - sel) * 4) : 0;
    flash.visible = kf * op > .01; flash.position.set(base.x, base.y + .5, base.z); flash.scale.setScalar(R * 4); flash.material.opacity = kf * op * .8;
    for (const m of [cera, laton, madera]) { m.transparent = op < .999; m.opacity = op; }
  });
}

// ---- LÍNEAS DE DESPACHO (pegar después de «else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);»):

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
    camera = new THREE.PerspectiveCamera(35, W / H, E.near ?? .1, E.far ?? 2000);   // near/far opcionales (INMERSIÓN: rasante a 2-4 m = near .01)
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
      else if (c.tipo === 'diorama') await capaDiorama(c);
      else if (c.tipo === 'sello') capaSello(c);
      else if (c.tipo === 'pozo') capaPozo(c);
      else if (c.tipo === 'arbol_mundo') capaArbolMundo(c);
      else if (c.tipo === 'aliento') capaAliento(c);
      else if (c.tipo === 'huevos') capaHuevos(c);
      else if (c.tipo === 'nova') capaNova(c);
      else if (c.tipo === 'huellas') capaHuellas(c);
      else if (c.tipo === 'mirada') capaMirada(c);
      else if (c.tipo === 'ventisca') capaVentisca(c);
      else if (c.tipo === 'arboles') { if (c.modelos) await capaArbolesJuego(c); else capaArboles(c); }
      else if (c.tipo === 'luces') capaLuces(c);
      else if (c.tipo === 'ruta') capaRuta(c);
      else if (c.tipo === 'niebla') capaNiebla(c);
      else if (c.tipo === 'modelo') await capaModelo(c);
      else if (c.tipo === 'mundo') await capaMundo(c);
      else if (c.tipo === 'brasa') capaBrasa(c);
      else if (c.tipo === 'fuego') capaFuego(c);
      else if (c.tipo === 'ambiente') capaAmbiente(c);
      else if (c.tipo === 'vela') await capaVela(c);
      else if (c.tipo === 'escritorio') escritorios.push(c);   // al final: necesita el D del mapa y las losas
      else if (c.tipo === 'corte') capaCorte(c);
      else if (c.tipo === 'luz') capaLuz(c);
      else if (c.tipo === 'region') capaRegion(c);
      else if (c.tipo === 'bandera') capaBandera(c);
      else if (c.tipo === 'polvo') capaPolvo(c);
      else if (c.tipo === 'flecha') capaFlecha(c);
      else if (c.tipo === 'puerta') capaPuerta(c);
      else if (c.tipo === 'nieve') capaNieve(c);
      else if (c.tipo === 'zarpas') capaZarpas(c);
      else if (c.tipo === 'lamina') await capaLamina(c);
      else if (c.tipo === 'jaula') capaJaula(c);
      else if (c.tipo === 'gota') capaGota(c);
      else if (c.tipo === 'ficha') capaFicha(c);
      else if (c.tipo === 'tooltip') capaTooltip(c);
      else if (c.tipo === 'guardian') capaGuardian(c);
      else if (c.tipo === 'hilos') capaHilos(c);
      else if (c.tipo === 'aviso_mision') await capaAvisoMision(c);
      else if (c.tipo === 'rastreador') await capaRastreador(c);
      else if (c.tipo === 'pergamino') capaPergamino(c);
      else if (c.tipo === 'decreto') await capaDecreto(c);
      else if (c.tipo === 'lanzamiento') await capaLanzamiento(c);
      else if (c.tipo === 'empalizada') capaEmpalizada(c);
      else if (c.tipo === 'signo') await capaSigno(c);
      else if (c.tipo === 'haz') capaHaz(c);
      else if (c.tipo === 'puerta_celda') await capaPuertaCelda(c);
      else if (c.tipo === 'peones') capaPeones(c);
      else if (c.tipo === 'estandarte') await capaEstandarte(c);
      else if (c.tipo === 'pendon') await capaPendon(c);
      else if (c.tipo === 'ruleta') capaRuleta(c);
      else if (c.tipo === 'aura') capaAura(c);
      else if (c.tipo === 'cueva') capaCueva(c);
      else if (c.tipo === 'cadena') capaCadena(c);
      else if (c.tipo === 'ojos') await capaOjos(c);
      else if (c.tipo === 'letrero') await capaLetrero(c);
      else if (c.tipo === 'vuelo') await capaVuelo(c);
      else if (c.tipo === 'objeto') capaObjeto(c);
      else if (c.tipo === 'niebla_guerra_t1') capaNieblaGuerraT1(c);
      else if (c.tipo === 'valla_fosforo_t2') capaVallaFosforoT2(c);
      else if (c.tipo === 'cursor_pip_t2') capaCursorPipT2(c);
      else if (c.tipo === 'anillos_puesto_t3') capaAnillosPuestoT3(c);
      else if (c.tipo === 'zarpazo_t4') capaZarpazoT4(c);
      else if (c.tipo === 'radcucarachas_t5') capaRadcucarachasT5(c);
      else if (c.tipo === 'latido_t6') capaLatidoT6(c);
      else if (c.tipo === 'bola_nieve_t7') await capaBolaNieveT7(c);
      else if (c.tipo === 'esqueletos_t7') capaEsqueletosT7(c);
      else if (c.tipo === 'area51_t8') capaArea51T8(c);
      else if (c.tipo === 'dirigible_t8') capaDirigibleT8(c);
      else if (c.tipo === 'fuego_t8') capaFuegoT8(c);
      else if (c.tipo === 'hoja_calco_t9') capaHojaCalcoT9(c);
      else if (c.tipo === 'lapiz_t9') capaLapizT9(c);
      else if (c.tipo === 'sombra_calco_t9') capaSombraCalcoT9(c);
      else if (c.tipo === 'sallow_t10') capaSallowT10(c);
      else if (c.tipo === 'radar_t11') capaRadarT11(c);
      else if (c.tipo === 'ojivas_t11') capaOjivasT11(c);
      else if (c.tipo === 'campos_quemados_b') capaCamposQuemadosB(c);
      else if (c.tipo === 'destello_b') capaDestelloB(c);
      else if (c.tipo === 'remolino_pon_d') capaRemolinoPonD(c);
      else if (c.tipo === 'vetas_oro_e1') capaVetasOroE1(c);
      else if (c.tipo === 'chispas_e1') capaChispasE1(c);
      else if (c.tipo === 'compuerta_e2') capaCompuertaE2(c);
      else if (c.tipo === 'sillares_calb') capaSillaresCalb(c);
      else if (c.tipo === 'exodo_calb') capaExodoCalb(c);
      else if (c.tipo === 'carta_cae_f') await capaCartaCaeF(c);
      else if (c.tipo === 'factura_rollo_f') await capaFacturaRolloF(c);
      else if (c.tipo === 'iconos_mapa_er1') await capaIconosMapaEr1(c);
      else if (c.tipo === 'circulo_tinta_er1') capaCirculoTintaEr1(c);
      else if (c.tipo === 'charcos_sangre_er1') capaCharcosSangreEr1(c);
      else if (c.tipo === 'brillo_oculto_er1') capaBrilloOcultoEr1(c);
      else if (c.tipo === 'sospechosos_er1') capaSospechososEr1(c);
      else if (c.tipo === 'charco_sangre_t2c') capaCharcoSangreT2c(c);
      else if (c.tipo === 'botin_t2c') capaBotinT2c(c);
      else if (c.tipo === 'aspas_dominula_t3') capaAspasDominulaT3(c);
      else if (c.tipo === 'mancha_sangre_t3') capaManchaSangreT3(c);
      else if (c.tipo === 'papel_estrellas_t4n') await capaPapelEstrellasT4N(c);
      else if (c.tipo === 'icono_nevado_t5sol') await capaIconoNevadoT5sol(c);
      else if (c.tipo === 'pedazos_aldea_er') await capaPedazosAldeaER(c);
      else if (c.tipo === 'vasijas_aldea_er') capaVasijasAldeaER(c);
      else if (c.tipo === 'medallon_er7') await capaMedallonEr7(c);
      else if (c.tipo === 'guia_gracia_er7') capaGuiaGraciaEr7(c);
      else if (c.tipo === 'penumbra_md1') capaPenumbraMd1(c);
      else if (c.tipo === 'avisos_md1') capaAvisosMd1(c);
      else if (c.tipo === 'jugador_md1') capaJugadorMd1(c);
      else if (c.tipo === 'racimos_md2') capaRacimosMd2(c);
      else if (c.tipo === 'locura_md2') capaLocuraMd2(c);
      else if (c.tipo === 'rosa_md2') capaRosaMd2(c);
      else if (c.tipo === 'libros_md3') capaLibrosMd3(c);
      else if (c.tipo === 'ratas_md3') capaRatasMd3(c);
      else if (c.tipo === 'parpado_md3') capaParpadoMd3(c);
      else if (c.tipo === 'llamas_md3') capaLlamasMd3(c);
      else if (c.tipo === 'descenso_md4') capaDescensoMd4(c);
      else if (c.tipo === 'sello_md4') capaSelloMd4(c);
      else if (c.tipo === 'recuerdo_md4') capaRecuerdoMd4(c);
      else if (c.tipo === 'picas_md4') capaPicasMd4(c);
      else if (c.tipo === 'frenesi_md1') capaFrenesiMd1(c);
      else if (c.tipo === 'niebla_jefe_md1') capaNieblaJefeMd1(c);
      else if (c.tipo === 'estela_ast') capaEstelaAst(c);
      else if (c.tipo === 'toque_ast') capaToqueAst(c);
      else if (c.tipo === 'sombra_nave_ast') capaSombraNaveAst(c);
      else if (c.tipo === 'misil_nv') capaMisilNv(c);
      else if (c.tipo === 'platillo_nv') capaPlatilloNv(c);
      else if (c.tipo === 'figuras_nv') capaFigurasNv(c);
      else if (c.tipo === 'rastros_nv') capaRastrosNv(c);
      else if (c.tipo === 'ondas_nv') capaOndasNv(c);
      else if (c.tipo === 'nidos_nv') capaNidosNv(c);
      else if (c.tipo === 'radiacion_nv') capaRadiacionNv(c);
      else if (c.tipo === 'torretas_nv') capaTorretasNv(c);
      else if (c.tipo === 'chevrones_nv') capaChevronesNv(c);
      else if (c.tipo === 'hormiguero_nv') capaHormigueroNv(c);
      else if (c.tipo === 'escala_nv') capaEscalaNv(c);
      else if (c.tipo === 'agujero_nv') capaAgujeroNv(c);
      else if (c.tipo === 'alfiler_t8') capaAlfilerT8(c);
      else if (c.tipo === 'mancha_t8') capaManchaT8(c);
      else if (c.tipo === 'cielo_t8') capaCieloT8(c);
      else if (c.tipo === 'faro_t8') capaFaroT8(c);
      else if (c.tipo === 'hilo_rojo_t8') capaHiloRojoT8(c);
      else if (c.tipo === 'lacre_t8') capaLacreT8(c);
      else if (c.tipo === 'equis_tesoro') capaEquisTesoro(c);
      else if (c.tipo === 'pilares_t6') capaPilaresT6(c);
      else if (c.tipo === 'senal_radio_cw') await capaSenalRadioCw(c);
      else if (c.tipo === 'fichas_pie_cw') capaFichasPieCw(c);
      else if (c.tipo === 'escarcha_cw') capaEscarchaCw(c);
      else if (c.tipo === 'exodo_cw') capaExodoCw(c);
      else if (c.tipo === 'hongo_cw') capaHongoCw(c);
      else if (c.tipo === 'puestos_cw') capaPuestosCw(c);
      else if (c.tipo === 'obuses_cw') capaObusesCw(c);
      else if (c.tipo === 'rumor_dlg') await capaRumorDlg(c);
      else if (c.tipo === 'retratos_dlg') await capaRetratosDlg(c);
      else if (c.tipo === 'anillo_razas') await capaAnilloRazas(c);
      else if (c.tipo === 'monedas_dlg') await capaMonedasDlg(c);
      else if (c.tipo === 'pasaporte_dlg') capaPasaporteDlg(c);
      else if (c.tipo === 'circulo_lobo') await capaCirculoLobo(c);
      else if (c.tipo === 'cara_cita') await capaCaraCita(c);
      else if (c.tipo === 'voxel') await capaVoxel(c);                      // MINECRAFT (13-dic, §11)
      else if (c.tipo === 'ente_mc') await capaEnteMC(c);
      else if (c.tipo === 'item_mc') await capaItemMC(c);
      else if (c.tipo === 'particulas_mc') await capaParticulasMC(c);
      else if (c.tipo === 'vuelan_mc') await capaVuelanMC(c);
      else if (c.tipo === 'cielo_mc') await capaCieloMC(c);
      else if (c.tipo === 'calco_mc') await capaCalcoMC(c);
      else if (c.tipo === 'temblor_mc') capaTemblorMC(c);
    }
    for (const c of escritorios) await capaEscritorio(c);
    for (const [id, [u, v, dy]] of Object.entries(E.anclas || {})) anclasDef[id] = () => P(u, v, dy || 0);
    for (const [id, xyz] of Object.entries(E.anclasXYZ || {})) anclasDef[id] = () => new THREE.Vector3(...xyz);
    window.LISTO = true;
    if (Q.get('vivo')) { const t0 = performance.now(); const bucle = () => { window.cuadro((E.de || 0) + (performance.now() - t0) / 1000); requestAnimationFrame(bucle); }; bucle(); }
    else if (Q.get('t')) window.cuadro(+Q.get('t'));
  } catch (e) { window.ERROR = String(e && e.stack || e); console.error(e); }
})();

// ======================================================================= fo_commonwealth_despues (Radio Yermo, 9-dic-2026)
// Capas nuevas del Kit Atlas Pip-Boy de la Commonwealth. Solo se añadieron: no cambian nada de lo de arriba.
// SEÑAL DE RADIO (T1_intro_senal: «Aquí Radio Yermo, transmitiendo desde el techo de una parada Red Rocket»): desde el
// punto (u, v) salen `pulsos` frentes de onda, uno cada `cada` s, a `vel` unidades/s. No es un anillo pintado: el frente
// ENCIENDE lo que toca del mapa ORIGINAL (los íconos y las líneas brillantes del Pip-Boy se iluminan al pasar, lo oscuro
// casi no cambia), y detrás deja una estela que se apaga. Un plano aditivo con la MISMA textura del papel, a `dy` sobre él.
// Así «transmitir» le pasa al mapa (principio 2): cada lugar que recibe la señal se prende un instante.
// u, v, textura, t0, pulsos (3), cada (1.2), vel (34), ancho (2.2, grosor del frente), estela (6), alcance (140),
// color ('#c8ffd2'), ganancia (1.6), op (claves), dy (.04), umbral ([.30, .75]: luminancia desde la que «es ícono»).
async function capaSenalRadioCw(c) {
  const tex = await new THREE.TextureLoader().loadAsync(c.textura);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const N = Math.min(c.pulsos || 3, 6);
  const U = { uTex: { value: tex }, uT: { value: -1 }, uO: { value: new THREE.Vector2((c.u - .5) * MAPA, (c.v - .5) * D) },
              uVel: { value: c.vel || 34 }, uAncho: { value: c.ancho || 2.2 }, uEst: { value: c.estela || 6 },
              uAlc: { value: c.alcance || 140 }, uCada: { value: c.cada || 1.2 }, uN: { value: N },
              uCol: { value: _colCw(c.color || '#c8ffd2') }, uGan: { value: c.ganancia ?? 1.6 }, uOp: { value: 1 },
              uUm: { value: new THREE.Vector2(...(c.umbral || [.30, .75])) } };
  const m = new THREE.Mesh(new THREE.PlaneGeometry(MAPA, D, 1, 1), new THREE.ShaderMaterial({ uniforms: U, transparent: true,
    depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: 'varying vec2 vUv; varying vec3 vW; void main(){ vUv = uv; vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
    fragmentShader: `varying vec2 vUv; varying vec3 vW; uniform sampler2D uTex; uniform float uT, uVel, uAncho, uEst, uAlc, uCada, uGan, uOp;
      uniform int uN; uniform vec2 uO, uUm; uniform vec3 uCol;
      void main(){
        vec3 t = texture2D(uTex, vUv).rgb; float L = dot(t, vec3(.3, .59, .11));
        float ic = smoothstep(uUm.x, uUm.y, L);
        float d = length(vW.xz - uO), k = 0., f = 0.;
        for (int i = 0; i < 6; i++){
          if (i >= uN) break;
          float R = (uT - float(i) * uCada) * uVel;
          if (R <= 0.) continue;
          float fade = 1. - smoothstep(uAlc * .55, uAlc, R);
          float q = (d - R) / uAncho;
          float frente = exp(-q * q);
          float est = (d < R) ? exp(-(R - d) / uEst) * .45 : 0.;
          k = max(k, (frente + est) * fade); f = max(f, frente * fade);
        }
        vec3 col = uCol * (k * (.035 + ic * 1.9) + f * .045) * uGan * uOp;
        gl_FragColor = vec4(col, 1.);
      }` }));
  m.rotation.x = -Math.PI / 2; m.position.y = c.dy ?? .04; m.renderOrder = 5; m.frustumCulled = false; scene.add(m);
  const luz = new THREE.PointLight(c.color || '#c8ffd2', 0, 18, 1.6); scene.add(luz);
  actualizables.push(t => {
    const tl = t - (c.t0 || 0), op = claves(c.op, t, 1);
    const vivo = tl > 0 && tl < (N - 1) * (c.cada || 1.2) + (c.alcance || 140) / (c.vel || 34) && op > .01;
    m.visible = vivo; U.uT.value = tl; U.uOp.value = op;
    luz.position.copy(P(c.u, c.v, 2.2));
    const fase = tl > 0 ? (tl % (c.cada || 1.2)) / (c.cada || 1.2) : 1;
    luz.intensity = vivo && tl < N * (c.cada || 1.2) ? (1 - fase) * (c.luz ?? 40) : 0;
  });
}
function _colCw(h) { return new THREE.Color(h); }
function _easeBack(x) { x = Math.min(Math.max(x, 0), 1); const s = 1.9; return 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2); }
function _sat(x) { return Math.min(Math.max(x, 0), 1); }

// FICHAS DE PIE (T2_intro_lugares: «recorremos la Commonwealth lugar por lugar»): en cada lugar un palito de luz sube del
// mapa y una ficha numerada (disco con su número, tipografía del Pip-Boy) se LEVANTA de estar acostada a ponerse de pie,
// con rebote, y mira siempre a la cámara. items [{u, v, n, t}] (t local), alto (2.6), tam (2.4), color, t1 (se hunden), op.
function capaFichasPieCw(c) {
  const col = c.color || '#c8ffd2', alto = c.alto || 2.6, tam = c.tam || 2.4;
  const fichas = (c.items || []).map(it => {
    const cv = document.createElement('canvas'); cv.width = cv.height = 256;
    const g = cv.getContext('2d');
    g.fillStyle = 'rgba(2,14,5,.92)'; g.beginPath(); g.arc(128, 128, 112, 0, Math.PI * 2); g.fill();
    g.strokeStyle = col; g.lineWidth = 14; g.stroke();
    g.lineWidth = 4; g.beginPath(); g.arc(128, 128, 88, 0, Math.PI * 2); g.stroke();
    g.fillStyle = col; g.font = 'bold 120px "Roboto Condensed", "Arial Narrow", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText(String(it.n), 128, 136);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const grupo = new THREE.Group(); grupo.position.copy(P(it.u, it.v, 0)); scene.add(grupo);
    const palo = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, 1, 8), new THREE.MeshBasicMaterial({ color: col, transparent: true }));
    palo.geometry.translate(0, .5, 0); grupo.add(palo);
    const giro = new THREE.Group(); grupo.add(giro);                     // pivote en la base de la ficha
    const disco = new THREE.Mesh(new THREE.PlaneGeometry(tam, tam), new THREE.MeshBasicMaterial({ map: tex, transparent: true, side: THREE.DoubleSide }));
    disco.position.y = tam / 2; giro.add(disco);
    const anillo = new THREE.Mesh(new THREE.RingGeometry(.6, .8, 40), new THREE.MeshBasicMaterial({ color: col, transparent: true,
      blending: THREE.AdditiveBlending, depthWrite: false }));
    anillo.rotation.x = -Math.PI / 2; anillo.position.y = .05; grupo.add(anillo);
    grupo.visible = false; return { it, grupo, palo, giro, disco, anillo };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const f of fichas) {
      const k = t - f.it.t, baja = c.t1 != null ? _sat((t - c.t1 - (f.it.t - fichas[0].it.t) * .3) / .45) : 0;
      f.grupo.visible = k > 0 && op > .01 && baja < 1; if (!f.grupo.visible) continue;
      const sube = _easeBack(k / .35) * (1 - baja), pie = _easeBack((k - .12) / .45);
      f.palo.scale.y = Math.max(.001, alto * sube);
      f.giro.position.y = alto * sube;
      const dx = camera.position.x - f.grupo.position.x, dz = camera.position.z - f.grupo.position.z;
      const mira = Math.atan2(camera.position.y - f.grupo.position.y - alto, Math.hypot(dx, dz)) * .85;   // se recuesta hacia la cámara
      f.giro.rotation.x = -Math.PI / 2 * (1 - pie) - mira * pie;          // acostada → de pie (mirando a la cámara)
      f.giro.scale.setScalar(Math.max(.001, sube));
      f.grupo.rotation.y = Math.atan2(camera.position.x - f.grupo.position.x, camera.position.z - f.grupo.position.z);
      const a = _sat(k / .5); f.anillo.scale.setScalar(1 + 3 * a); f.anillo.material.opacity = (1 - a) * op;
      f.palo.material.opacity = op; f.disco.material.opacity = op;
    }
  });
}

// ESCARCHA (T3_linea_111: «sales del Refugio 111 después de 210 años congelado»): un disco de escarcha con agujas de hielo
// cubre el refugio creciendo desde el centro; en t_rompe se agrieta (celdas de Voronoi con borde brillante) y se desprende
// celda a celda. u, v, radio (5), t0, crece (2.5), t_rompe, color ('#d8f6ff'), dy (.08), op, semilla.
function capaEscarchaCw(c) {
  const R = c.radio || 5;
  const U = { uT: { value: -1 }, uR: { value: -99 }, uCre: { value: c.crece || 2.5 }, uOp: { value: 1 },
              uCol: { value: new THREE.Color(c.color || '#d8f6ff') }, uS: { value: (c.semilla || 7) * 1.37 } };
  const m = new THREE.Mesh(new THREE.CircleGeometry(R, 96), new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false,
    vertexShader: 'varying vec2 vP; void main(){ vP = position.xy / ' + R.toFixed(3) + '; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `varying vec2 vP; uniform float uT, uR, uCre, uOp, uS; uniform vec3 uCol;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7)) + uS) * 43758.5453); }
      float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
      float fbm(vec2 p){ float a = .5, s = 0.; for (int i = 0; i < 5; i++){ s += a * n(p); p *= 2.07; a *= .5; } return s; }
      void main(){
        float r = length(vP), ang = atan(vP.y, vP.x);
        float g = clamp(uT / uCre, 0., 1.); g = 1. - pow(1. - g, 2.);
        float borde = g * 1.05 + (fbm(vP * 4.) - .5) * .25;
        float cubre = smoothstep(borde, borde - .06, r) * smoothstep(1., .9, r);
        float agujas = pow(abs(sin(ang * 23. + fbm(vP * 3.) * 7.)), 9.) * smoothstep(.1, .8, r);
        float hielo = fbm(vP * 9.) * .7 + agujas * .22 + fbm(vP * 26.) * .3;
        float a = cubre * (.10 + .42 * smoothstep(.35, .95, hielo));
        vec3 col = mix(uCol * .5, uCol * 1.15, clamp(hielo, 0., 1.));
        if (uR > 0.){
          vec2 q = vP * 4.2; vec2 ic = floor(q), fc = fract(q); float d1 = 9., d2 = 9.; vec2 id = vec2(0.);
          for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++){
            vec2 o = vec2(float(x), float(y)), pt = o + vec2(h(ic + o), h(ic + o + 3.1));
            float d = length(pt - fc);
            if (d < d1){ d2 = d1; d1 = d; id = ic + o; } else if (d < d2) d2 = d; }
          float grieta = 1. - smoothstep(0., .07, d2 - d1);
          float frente = smoothstep(uR * 2.6, uR * 2.6 - .15, r);
          col = mix(col, vec3(1.), grieta * frente);
          a = max(a, grieta * frente * cubre * 1.2);
          a *= 1. - smoothstep(.15, .55, uR - h(id) * .5 - r * .15);
        }
        gl_FragColor = vec4(col, a * uOp);
      }` }));
  m.rotation.x = -Math.PI / 2; m.position.copy(P(c.u, c.v, c.dy ?? .08)); m.renderOrder = 9; scene.add(m);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), tl = t - (c.t0 || 0);
    U.uT.value = tl; U.uR.value = c.t_rompe != null ? t - c.t_rompe : -99; U.uOp.value = op;
    m.position.copy(P(c.u, c.v, claves(c.dy, t, .08)));
    m.visible = tl > 0 && op > .01 && U.uR.value < 1.2;
  });
}

// ÉXODO (T7_goodneighbor: «se fue cuando su hermano echó a los necrófagos, y se volvió necrófago a propósito»): `n` puntos
// salen de `de` (escalonados en `dur` s), recorren `ruta` [[u, v]…] en `viaje` s y se apagan al llegar; el punto `elegido`
// llega el último y en `t_elegido` se vuelve `colorElegido`, crece y late. t0, n (36), dur (2.4), viaje (2.2), tam (.7),
// color, colorElegido ('#9dff3a'), dy (.5), op.
function capaExodoCw(c) {
  const r = rnd(c.semilla || 5), n = c.n || 36, { pts, total } = polilinea(c.ruta, .2);
  const tex = texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)'), viaje = c.viaje || 2.2, tam = c.tam || .7;
  const puntos = [];
  for (let i = 0; i < n; i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, color: c.color || '#c8ffd2', transparent: true,
      blending: THREE.AdditiveBlending, depthWrite: false }));
    s.renderOrder = 9; scene.add(s);
    const ultimo = i === n - 1;
    puntos.push({ s, t: (c.t0 || 0) + (ultimo ? (c.dur || 2.4) * 1.05 : r() * (c.dur || 2.4)), lat: (r() - .5) * 1.6,
                  vel: ultimo ? 1 : .85 + r() * .3, ultimo });
  }
  const col0 = new THREE.Color(c.color || '#c8ffd2'), col1 = new THREE.Color(c.colorElegido || '#9dff3a');
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const p of puntos) {
      const k = (t - p.t) / (viaje / p.vel);
      if (p.ultimo && c.t_elegido != null && k >= 1) {                 // el elegido se queda y se vuelve otro
        const e = _sat((t - c.t_elegido) / .6), late = 1 + .25 * Math.sin((t - c.t_elegido) * 7) * e;
        const z = muestra(pts, total); p.s.position.copy(P(z[0], z[1], (c.dy ?? .5) + 1.4 * e));
        p.s.material.color.copy(col0).lerp(col1, e); p.s.scale.setScalar(tam * (1.3 + 4.2 * e) * late);
        p.s.material.opacity = op; p.s.visible = op > .01;
        if (!p.nucleo) {                                                  // núcleo opaco: el ácido se lee sobre el verde
          p.nucleo = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, color: '#0b1a02', transparent: true, depthWrite: false }));
          p.nucleo.renderOrder = 10; scene.add(p.nucleo);
          p.aro = new THREE.Mesh(new THREE.RingGeometry(.85, 1, 48), new THREE.MeshBasicMaterial({ color: col1, transparent: true,
            blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
          p.aro.rotation.x = -Math.PI / 2; p.aro.renderOrder = 10; scene.add(p.aro);
        }
        p.nucleo.position.copy(p.s.position); p.nucleo.scale.setScalar(tam * 1.6 * e); p.nucleo.material.opacity = op * .8 * e;
        const fa = ((t - c.t_elegido) % .9) / .9;
        p.aro.position.copy(P(z[0], z[1], (c.dy ?? .5) + .1)); p.aro.scale.setScalar(tam * (1 + 6 * fa));
        p.aro.material.opacity = op * e * (1 - fa); continue;
      }
      p.s.visible = k > 0 && k < 1.15 && op > .01; if (!p.s.visible) continue;
      const d = total * Math.min(k, 1), a = muestra(pts, d), b = muestra(pts, Math.min(total, d + .5));
      const nx = -(b[1] - a[1]) * D, nz = (b[0] - a[0]) * MAPA, nl = Math.hypot(nx, nz) || 1;
      const lat = p.lat * Math.sin(Math.PI * Math.min(k, 1));
      p.s.position.copy(P(a[0] + nx / nl * lat / MAPA, a[1] + nz / nl * lat / D, c.dy ?? .5));
      p.s.material.color.copy(col0); p.s.scale.setScalar(tam * (p.ultimo ? 1.3 : 1));
      p.s.material.opacity = op * (k < 1 ? Math.min(1, k * 6) : 1 - (k - 1) / .15);
    }
  });
}

// HONGO (T8_mar_cero: «la bomba estalló aquí, y el hongo se vio desde Sanctuary»): destello en el suelo, tallo de humo que
// sube y un sombrero que se abre y se enrolla (bocanadas de nube), primero incandescente y luego ceniza de fósforo.
// u, v, t0, alto (22), radio (7, del sombrero), caliente ('#fff1b8'), frio ('#5f8f66'), luz (2500), op, semilla.
function capaHongoCw(c) {
  const r = rnd(c.semilla || 77), alto = c.alto || 22, Rs = c.radio || 7, base = P(c.u, c.v, 0);
  const caliente = new THREE.Color(c.caliente || '#fff1b8'), frio = new THREE.Color(c.frio || '#5f8f66');
  const nube = texturaNube(c.semilla || 31), bocanadas = [];
  const pon = (tipo, i, nT) => {
    const mat = new THREE.SpriteMaterial({ map: nube, transparent: true, depthWrite: false, color: caliente.clone() });
    const s = new THREE.Sprite(mat); s.renderOrder = 10; scene.add(s);
    bocanadas.push({ s, tipo, f: i / Math.max(1, nT - 1), a: r() * Math.PI * 2, j: r(), rot: (r() - .5) * 2 });
  };
  for (let i = 0; i < 24; i++) pon('tallo', i, 24);
  for (let i = 0; i < 46; i++) pon('sombrero', i, 46);
  for (let i = 0; i < 14; i++) pon('falda', i, 14);
  const destello = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,255,235,1)', 'rgba(200,255,190,0)'),
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); destello.renderOrder = 11; scene.add(destello);
  const luz = new THREE.PointLight(c.caliente || '#fff1b8', 0, 90, 1.4); scene.add(luz);
  actualizables.push(t => {
    const k = t - (c.t0 || 0), op = claves(c.op, t, 1), vivo = k > 0 && op > .01;
    destello.visible = luz.visible = vivo;
    for (const b of bocanadas) b.s.visible = vivo;
    if (!vivo) { luz.intensity = 0; return; }
    const fl = Math.exp(-k / .35);
    destello.position.copy(base).add(new THREE.Vector3(0, 1.5 + 6 * _sat(k / .6), 0));
    destello.scale.setScalar(6 + 30 * _sat(k / .25)); destello.material.opacity = fl * op;
    luz.position.copy(base).add(new THREE.Vector3(0, 8, 0)); luz.intensity = (c.luz ?? 2500) * (fl + .08 * _sat(1 - k / 4));
    const sube = 1 - Math.pow(1 - _sat(k / 2.6), 3), h = alto * sube, abre = 1 - Math.pow(1 - _sat((k - .3) / 3), 2);
    const enfria = _sat((k - .4) / 2.4);
    for (const b of bocanadas) {
      let x = 0, y = 0, z = 0, s = 1;
      if (b.tipo === 'tallo') {
        y = h * b.f; const ancho = .6 + .9 * (1 - b.f); x = Math.cos(b.a) * ancho * .5; z = Math.sin(b.a) * ancho * .5;
        s = (2.6 + 1.8 * (1 - b.f)) * (.5 + .5 * sube);
      } else if (b.tipo === 'sombrero') {
        const ang = b.a + k * .25 * b.rot, rr = Rs * (.2 + .6 * abre) * (.45 + .55 * Math.sqrt(b.j));
        const rueda = b.f * Math.PI * 2 + k * 1.3;
        x = Math.cos(ang) * rr; z = Math.sin(ang) * rr; y = h + Math.sin(rueda) * Rs * .16 * abre + Rs * .12 * (1 - rr / Rs);
        s = (3.6 + 3.6 * abre) * (.8 + .4 * b.j);
      } else {
        const rr = (2 + 9 * _sat(k / 1.6)) * (.7 + .3 * b.j);
        x = Math.cos(b.a) * rr; z = Math.sin(b.a) * rr; y = .8 + b.j; s = 3 + 3 * _sat(k / 1.6);
      }
      b.s.position.set(base.x + x, base.y + y, base.z + z); b.s.scale.setScalar(s);
      b.s.material.color.copy(caliente).lerp(frio, b.tipo === 'sombrero' ? enfria : Math.min(1, enfria * 1.3));
      b.s.material.opacity = op * (b.tipo === 'falda' ? .32 * (1 - _sat((k - 1.2) / 2)) : .97) * _sat(k / .2);
    }
  });
}

// PUESTOS (T10_nuka_puestos: «o la Commonwealth se llena de puestos de saqueadores»): desde `origen` la marca de los
// saqueadores (aro dentado con una X) brota en cada asentamiento por orden de distancia, cada una con su mancha de color
// que se extiende por el papel. origen [u, v], puntos [[u, v]…], t0, dur (3), color ('#e07b39'), tam (2.2), mancha (5), op.
function capaPuestosCw(c) {
  const col = c.color || '#e07b39', tam = c.tam || 2.2, O = c.origen;
  const cv = document.createElement('canvas'); cv.width = cv.height = 128;
  const g = cv.getContext('2d'); g.strokeStyle = col; g.fillStyle = 'rgba(20,6,0,.85)'; g.lineWidth = 9;
  g.beginPath(); for (let i = 0; i <= 24; i++) { const a = i / 24 * Math.PI * 2, rr = i % 2 ? 46 : 58; g.lineTo(64 + Math.cos(a) * rr, 64 + Math.sin(a) * rr); }
  g.closePath(); g.fill(); g.stroke();
  g.lineWidth = 12; g.beginPath(); g.moveTo(44, 44); g.lineTo(84, 84); g.moveTo(84, 44); g.lineTo(44, 84); g.stroke();
  const ico = new THREE.CanvasTexture(cv); ico.colorSpace = THREE.SRGBColorSpace;
  const halo = texturaRadial('rgba(255,140,60,.9)', 'rgba(255,90,20,0)');
  const ds = c.puntos.map(p => Math.hypot((p[0] - O[0]) * MAPA, (p[1] - O[1]) * D)), dmax = Math.max(...ds, 1);
  const marcas = c.puntos.map((p, i) => {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: ico, transparent: true, depthWrite: false })); s.renderOrder = 10;
    const m = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshBasicMaterial({ map: halo, transparent: true,
      blending: THREE.AdditiveBlending, depthWrite: false }));
    m.rotation.x = -Math.PI / 2; m.renderOrder = 6; scene.add(s, m);
    return { p, s, m, t: (c.t0 || 0) + (c.dur || 3) * Math.pow(ds[i] / dmax, .8) };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const k of marcas) {
      const e = t - k.t; k.s.visible = k.m.visible = e > 0 && op > .01; if (!k.s.visible) continue;
      const sube = _easeBack(e / .3);
      k.s.position.copy(P(k.p[0], k.p[1], .4 + tam * .5 * sube)); k.s.scale.setScalar(Math.max(.001, tam * sube));
      k.s.material.opacity = op;
      k.m.position.copy(P(k.p[0], k.p[1], .05)); k.m.scale.setScalar((c.mancha || 5) * (1 - Math.exp(-e / .7)));
      k.m.material.opacity = op * .55;
    }
  });
}

// OBUSES (T11_castillo: «recuperas El Castillo y su artillería»): desde `de` salen obuses en parábola, uno cada `cada` s,
// hacia `blancos` [[u, v]…]; la estela se dibuja con el obús, en el blanco hay destello + aro de impacto y la estela se
// apaga. de [u, v], blancos, t0, cada (.4), vuelo (1.1), alto (12), color ('#6fb7ff'), impacto ('#fff1b8'), op.
function capaObusesCw(c) {
  const col = new THREE.Color(c.color || '#6fb7ff'), vuelo = c.vuelo || 1.1, alto = c.alto || 12;
  const rad = texturaRadial('rgba(255,255,240,1)', 'rgba(255,220,150,0)');
  const tiros = c.blancos.map((b, i) => {
    const A = P(c.de[0], c.de[1], 1.2), B = P(b[0], b[1], .2), pts = [];
    for (let j = 0; j <= 48; j++) { const s = j / 48; pts.push(new THREE.Vector3().lerpVectors(A, B, s).add(new THREE.Vector3(0, alto * 4 * s * (1 - s), 0))); }
    const tubo = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 48, .12, 6, false),
      new THREE.MeshBasicMaterial({ color: col, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    tubo.renderOrder = 9; scene.add(tubo);
    const bala = new THREE.Sprite(new THREE.SpriteMaterial({ map: rad, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: rad, color: c.impacto || '#fff1b8', transparent: true,
      blending: THREE.AdditiveBlending, depthWrite: false }));
    const aro = new THREE.Mesh(new THREE.RingGeometry(.8, 1, 48), new THREE.MeshBasicMaterial({ color: c.impacto || '#fff1b8',
      transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
    aro.rotation.x = -Math.PI / 2; aro.position.copy(B); bala.renderOrder = flash.renderOrder = aro.renderOrder = 11;
    scene.add(bala, flash, aro);
    return { tubo, bala, flash, aro, pts, B, t: (c.t0 || 0) + i * (c.cada || .4) };
  });
  const salida = new THREE.Sprite(new THREE.SpriteMaterial({ map: rad, color: c.color || '#6fb7ff', transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false })); salida.position.copy(P(c.de[0], c.de[1], 1.6)); scene.add(salida);
  actualizables.push(t => {
    const op = claves(c.op, t, 1); let fs = 0;
    for (const x of tiros) {
      const k = (t - x.t) / vuelo, vis = k > 0 && op > .01;
      x.tubo.visible = vis && k < 2.2; x.bala.visible = vis && k < 1; x.flash.visible = x.aro.visible = vis && k >= 1 && k < 2.2;
      if (!vis) continue;
      fs = Math.max(fs, Math.exp(-(t - x.t) / .15));
      const p = Math.min(k, 1); x.tubo.geometry.setDrawRange(0, Math.floor(p * 48) * 6 * 6);
      x.tubo.material.opacity = op * (k < 1 ? .9 : .9 * (1 - _sat((k - 1) / 1.2)));
      if (k < 1) { const j = p * 48, i0 = Math.floor(j), a = x.pts[i0], b = x.pts[Math.min(48, i0 + 1)];
        x.bala.position.lerpVectors(a, b, j - i0); x.bala.scale.setScalar(1.6); x.bala.material.opacity = op; }
      else { const e = (k - 1) * vuelo;
        x.flash.position.copy(x.B).add(new THREE.Vector3(0, 1, 0)); x.flash.scale.setScalar(2 + 9 * _sat(e / .2));
        x.flash.material.opacity = op * Math.exp(-e / .25);
        x.aro.scale.setScalar(.5 + 5 * _sat(e / .7)); x.aro.material.opacity = op * (1 - _sat(e / .7)); }
    }
    salida.visible = fs > .01; salida.scale.setScalar(2 + 4 * fs); salida.material.opacity = fs * op;
  });
}

// ================================================================================= er_midra_atrocidades (10-dic-2026) · _md1
// Capas NUEVAS del Atlas de «5 atrocidades de Midra» (Runa Caída). Copia de trabajo en videos/er_midra_atrocidades/atlas/js/.
// PENUMBRA_MD1 (T1: «un bosque tan OSCURO que casi no ves tu propia MANO»): el mapa entero se hunde en negro y solo queda una
// ANTORCHA (el círculo de luz cálida que parpadea) que viaja por el papel. Campos: ruta [[t, u, v], …] (local), r (3 unidades:
// radio de la luz), rK (claves: multiplica el radio; «mano» = casi nada), oscuro (claves 0-1), color ('#ffb45a'), dy (.35), op.
function capaPenumbraMd1(c) {
  const ruta = c.ruta || [[0, .5, .5]];
  const y0 = P(ruta[0][1], ruta[0][2], c.dy ?? .35).y;
  const geo = new THREE.PlaneGeometry(MAPA * 4, D * 4); geo.rotateX(-Math.PI / 2);
  const U = { uC: { value: new THREE.Vector2() }, uR: { value: 3 }, uOsc: { value: 0 }, uT: { value: 0 },
    uCol: { value: new THREE.Color(c.color || '#ffb45a') }, uNeg: { value: new THREE.Color(c.negro || '#050403') } };
  const mat = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, depthTest: false,
    vertexShader: 'varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
    fragmentShader: `uniform vec2 uC; uniform float uR, uOsc, uT; uniform vec3 uCol, uNeg; varying vec3 vW;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + vec2(1., 1.)), f.x), f.y); }
      void main(){ vec2 d = vW.xz - uC; float a = atan(d.y, d.x), r = length(d);
        float borde = uR * (1. + .16 * (n(vec2(a * 2.5 + 7., uT * 1.7)) - .5) + .04 * sin(uT * 13.));
        float k = smoothstep(borde * .35, borde * 1.3, r);
        float tibio = (1. - k) * smoothstep(borde * .05, borde * .8, r);
        vec3 col = mix(uCol * .5, uNeg, k);
        gl_FragColor = vec4(col, uOsc * (k * .985 + tibio * .22)); }` });
  const m = new THREE.Mesh(geo, mat); m.position.y = y0; m.renderOrder = c.orden ?? 40; m.frustumCulled = false; scene.add(m);
  const fuego = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,214,140,1)', 'rgba(255,120,30,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true }));
  fuego.renderOrder = 41; scene.add(fuego);
  const nucleo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,250,225,1)', 'rgba(255,200,90,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true }));
  nucleo.renderOrder = 42; scene.add(nucleo);
  const donde = t => {
    if (t <= ruta[0][0]) return [ruta[0][1], ruta[0][2]];
    for (let i = 0; i < ruta.length - 1; i++) {
      const [a, ua, va] = ruta[i], [b, ub, vb] = ruta[i + 1];
      if (t <= b) { const k = suave((t - a) / Math.max(b - a, 1e-6)); return [ua + (ub - ua) * k, va + (vb - va) * k]; }
    }
    const z = ruta[ruta.length - 1]; return [z[1], z[2]];
  };
  actualizables.push(t => {
    const osc = claves(c.oscuro, t, .9) * claves(c.op, t, 1);
    m.visible = fuego.visible = nucleo.visible = osc > .005;
    if (!m.visible) return;
    const [u, v] = donde(t), p = P(u, v, c.dy ?? .35);
    const fl = 1 + .07 * Math.sin(t * 17.3) + .05 * Math.sin(t * 29.1 + 1.3) + .03 * Math.sin(t * 47.7);
    const R = (c.r || 3) * claves(c.rK, t, 1) * fl;
    U.uC.value.set(p.x, p.z); U.uR.value = R; U.uOsc.value = osc; U.uT.value = t;
    fuego.position.set(p.x, p.y + .5, p.z); fuego.scale.setScalar(Math.max(R * .7, .5)); fuego.material.opacity = osc * .75;
    nucleo.position.set(p.x, p.y + .55, p.z); nucleo.scale.setScalar(Math.max(R * .16, .25) * fl); nucleo.material.opacity = osc;
  });
}

// AVISOS_MD1 (T1: «Te lo dice TRES VECES. Que te marches. Que no te acerques. Que la locura brota»): tres anillos de sello
// alrededor de la casa, de fuera adentro; cada aviso enciende el suyo (se dibuja como un trazo y late) y, cuando el jugador lo
// cruza («Sigues caminando»), el anillo se parte en 16 trozos que salen despedidos. Campos: u, v, aparece (local: los tres se
// insinúan a la vez), anillos [{r, t (local: se enciende), cruza (local: se rompe), color}], ancho (.16), apaga (local), dy (.08),
// op (claves), semilla.
function capaAvisosMd1(c) {
  const base = P(c.u, c.v, c.dy ?? .08);
  const ani = (c.anillos || []).map((a, i) => {
    const R = a.r, S = (R + 3.5) * 2;
    const geo = new THREE.PlaneGeometry(S, S); geo.rotateX(-Math.PI / 2);
    const U = { uR: { value: R }, uW: { value: c.ancho || .16 }, uProg: { value: 0 }, uGhost: { value: 0 }, uLit: { value: 0 },
      uRot: { value: 0 }, uBreak: { value: 0 }, uCol: { value: new THREE.Color(a.color || '#ffd27a') },
      uSem: { value: i * 7.13 + (c.semilla || 3) } };
    const mat = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      vertexShader: 'varying vec2 vP; void main(){ vP = position.xz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `uniform float uR, uW, uProg, uGhost, uLit, uBreak, uSem, uRot; uniform vec3 uCol; varying vec2 vP;
        float h(float x){ return fract(sin(x * 91.7 + uSem) * 43758.5453); }
        void main(){
          float r = length(vP), a = fract(atan(vP.y, vP.x) / 6.2831853 + .25 + uRot);
          float seg = floor(a * 16.), fs = fract(a * 16.), hueco = uBreak * .55;
          float enTrozo = step(hueco * .5, fs) * step(fs, 1. - hueco * .5);
          float rr = uR + uBreak * (.5 + 1.8 * h(seg));
          float banda = smoothstep(uW, uW * .25, abs(r - rr));
          float halo = exp(-abs(r - rr) * 2.2) * .4;
          float marca = step(fract(a * 48.), .18) * smoothstep(uW * 1.3, uW * .4, abs(r - (rr + uW * 3.2)));
          float lit = uGhost + uLit;
          float al = (banda * (.3 + .7 * lit) + halo * uLit + marca * .85 * lit) * step(a, uProg) * enTrozo * (1. - uBreak * uBreak);
          gl_FragColor = vec4(mix(uCol, vec3(1.), banda * min(uLit, 1.) * .3), al); }` });
    const m = new THREE.Mesh(geo, mat); m.position.copy(base); m.renderOrder = 8; m.visible = false; m.frustumCulled = false;
    scene.add(m);
    return { a, m, U, giro: (i % 2 ? 1 : -1) * (.006 + .003 * i) };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (c.apaga === undefined ? 1 : 1 - suave((t - c.apaga) / .5));
    for (const x of ani) {
      const a = x.a, t0 = c.aparece ?? a.t, dt = t - a.t;
      const prog = Math.max(suave((t - t0) / 1.0), suave(dt / .55));
      const lit = suave(dt / .3) * (1 + 1.4 * Math.exp(-Math.max(dt, 0) * 2.4) + .12 * Math.sin(t * 3.1 + x.giro * 400));
      const br = a.cruza === undefined ? 0 : clamp((t - a.cruza) / .6);
      x.m.visible = op > .01 && prog > 0 && br < 1;
      if (!x.m.visible) continue;
      x.U.uProg.value = prog; x.U.uGhost.value = .22 * op; x.U.uLit.value = lit * op; x.U.uBreak.value = br;
      x.U.uRot.value = t * x.giro;
    }
  });
}

// JUGADOR_MD1 (T1: «Sigues CAMINANDO»): la flecha del jugador del mapa del juego (dorada, con filo blanco) camina por el papel
// siguiendo `ruta` [[t, u, v], …] (local; tramos a paso constante) y mira hacia donde va. Campos: ruta, tam (1.1 unidades),
// t1 (local: se apaga), color ('#ffd27a'), dy (.12), op.
function capaJugadorMd1(c) {
  const ruta = c.ruta || [[0, .5, .5]], tam = c.tam || 1.1;
  const sh = new THREE.Shape(); sh.moveTo(0, 1); sh.lineTo(.66, -.72); sh.lineTo(0, -.34); sh.lineTo(-.66, -.72); sh.closePath();
  const geo = new THREE.ShapeGeometry(sh); geo.rotateX(-Math.PI / 2);
  const g = new THREE.Group(); scene.add(g);
  const filo = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: '#fff6dc', transparent: true, depthWrite: false }));
  filo.scale.setScalar(1.28); filo.position.y = -.01; filo.renderOrder = 9;
  const cuerpo = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: c.color || '#ffd27a', transparent: true, depthWrite: false }));
  cuerpo.renderOrder = 10; g.add(filo); g.add(cuerpo);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,230,160,1)', 'rgba(255,190,80,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  scene.add(halo);
  const donde = t => {
    if (t <= ruta[0][0]) return [ruta[0][1], ruta[0][2], 0];
    for (let i = 0; i < ruta.length - 1; i++) {
      const [a, ua, va] = ruta[i], [b, ub, vb] = ruta[i + 1];
      if (t <= b) { const k = clamp((t - a) / Math.max(b - a, 1e-6)); return [ua + (ub - ua) * k, va + (vb - va) * k, i]; }
    }
    const z = ruta[ruta.length - 1]; return [z[1], z[2], ruta.length - 2];
  };
  let rumbo = null;
  actualizables.push(t => {
    const t0 = ruta[0][0], op = claves(c.op, t, 1) * suave((t - t0 + .25) / .3) * (1 - suave((t - (c.t1 ?? 1e9)) / .4));
    g.visible = halo.visible = op > .01;
    if (!g.visible) return;
    const [u, v, i] = donde(t), p = P(u, v, c.dy ?? .12);
    const A = P(ruta[i][1], ruta[i][2]), B = P(ruta[i + 1][1], ruta[i + 1][2]);
    const obj = Math.atan2(-(B.x - A.x), -(B.z - A.z));
    rumbo = rumbo === null ? obj : rumbo + Math.atan2(Math.sin(obj - rumbo), Math.cos(obj - rumbo)) * .25;
    const paso = 1 + .06 * Math.sin(t * 14);
    g.position.copy(p); g.rotation.y = rumbo; g.scale.setScalar(tam * paso);
    filo.material.opacity = op; cuerpo.material.opacity = op;
    halo.position.set(p.x, p.y + .2, p.z); halo.scale.setScalar(tam * 3.2); halo.material.opacity = op * .45;
  });
}

// FRENESI_MD1 (T1: «la locura BROTA» … «una eternidad AGUANTANDO» … «lo que aguantaba SALIÓ»): grietas de la Llama Frenética
// (amarillo de los ojos de Midra) se abren en el papel desde la casa; `crece` (claves 0-1) las alarga: apenas asoman, se
// contienen y, en `estalla` (local), revientan: destello, onda que barre el papel y pavesas amarillas que suben.
// Campos: u, v, ramas (9), largo (5 unidades), ancho (.22), crece, estalla, color ('#ffd23a'), dy (.07), op, semilla.
function capaFrenesiMd1(c) {
  const r = rnd(c.semilla || 21), N = c.ramas || 9, L0 = c.largo || 5, segs = [];
  const rama = (x, z, ang, largo, d, w, nivel) => {
    const n = 10;
    for (let i = 1; i <= n; i++) {
      ang += (r() - .5) * .75; const paso = largo / n;
      const nx = x + Math.cos(ang) * paso, nz = z + Math.sin(ang) * paso, ww = w * (1 - .75 * i / n);
      segs.push([x, z, nx, nz, d, d + paso, ww]);
      if (nivel < 2 && r() < .22) rama(nx, nz, ang + (r() < .5 ? 1 : -1) * (.5 + r() * .6), largo * (.35 + r() * .25), d + paso, ww * .8, nivel + 1);
      x = nx; z = nz; d += paso;
    }
  };
  for (let i = 0; i < N; i++) rama(0, 0, i / N * Math.PI * 2 + (r() - .5) * .5, L0 * (.6 + r() * .6), 0, c.ancho || .22, 0);
  const dmax = Math.max(...segs.map(s => s[5]));
  const malla = (fw, orden, opK) => {
    const pos = new Float32Array(segs.length * 12), dd = new Float32Array(segs.length * 4), la = new Float32Array(segs.length * 4), idx = [];
    segs.forEach((s, i) => {
      const [x0, z0, x1, z1, d0, d1, w] = s, dx = x1 - x0, dz = z1 - z0, l = Math.hypot(dx, dz) || 1;
      const nx = -dz / l * w * fw / 2, nz = dx / l * w * fw / 2, q = i * 4;
      [[x0 + nx, z0 + nz, d0, 1], [x0 - nx, z0 - nz, d0, -1], [x1 + nx, z1 + nz, d1, 1], [x1 - nx, z1 - nz, d1, -1]].forEach((p, j) => {
        pos[(q + j) * 3] = p[0]; pos[(q + j) * 3 + 1] = 0; pos[(q + j) * 3 + 2] = p[1]; dd[q + j] = p[2]; la[q + j] = p[3]; });
      idx.push(q, q + 1, q + 2, q + 1, q + 3, q + 2);
    });
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('dd', new THREE.BufferAttribute(dd, 1));
    geo.setAttribute('la', new THREE.BufferAttribute(la, 1)); geo.setIndex(idx);
    const U = { uK: { value: 0 }, uT: { value: 0 }, uOp: { value: 0 }, uMax: { value: dmax }, uCol: { value: new THREE.Color(c.color || '#ffd23a') } };
    const m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      side: THREE.DoubleSide,
      vertexShader: 'attribute float dd, la; varying float vD, vL; void main(){ vD = dd; vL = la; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `uniform float uK, uT, uOp, uMax; uniform vec3 uCol; varying float vD, vL;
        void main(){ float frente = uK * uMax; if (vD > frente) discard;
          float nucleo = 1. - abs(vL), punta = exp(-(frente - vD) * 1.6);
          float fl = .78 + .22 * sin(uT * 19. + vD * 3.1) * sin(uT * 7.3 - vD);
          vec3 col = mix(uCol, vec3(1., .98, .86), nucleo * nucleo * ${opK > .5 ? '.7' : '.15'});
          gl_FragColor = vec4(col, (nucleo * .85 + .15) * (fl + punta * .8) * uOp * ${opK.toFixed(3)}); }` }));
    m.renderOrder = orden; m.frustumCulled = false; return { m, U };
  };
  const g = new THREE.Group(); g.position.copy(P(c.u, c.v, c.dy ?? .07)); scene.add(g);
  const brillo = malla(3.2, 11, .3), linea = malla(1, 12, 1);
  g.add(brillo.m); g.add(linea.m);
  const tex = texturaRadial('rgba(255,236,120,1)', 'rgba(255,190,20,0)');
  const sp = () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true }));
    s.renderOrder = 14;
    scene.add(s); return s; };
  const foco = sp(), flash = sp();
  const onda = new THREE.Mesh(new THREE.RingGeometry(.92, 1, 96).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: c.color || '#ffd23a', transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
  onda.position.copy(g.position); scene.add(onda);
  const q = rnd((c.semilla || 21) + 5), pav = [];
  for (let i = 0; i < 70; i++) {
    const a = q() * Math.PI * 2, d = q() * L0 * .9;
    pav.push({ s: sp(), x: Math.cos(a) * d, z: Math.sin(a) * d, vy: 1.5 + q() * 3.5, vx: (q() - .5) * 1.2, vz: (q() - .5) * 1.2,
      vida: 1.2 + q() * 1.3, tam: .18 + q() * .3, ret: q() * .35 });
  }
  actualizables.push(t => {
    const op = claves(c.op, t, 1), k = clamp(claves(c.crece, t, 0)), te = c.estalla ?? 1e9, de = t - te;
    const fl = .85 + .15 * Math.sin(t * 11.3) * Math.sin(t * 4.1);
    for (const x of [brillo, linea]) { x.U.uK.value = k; x.U.uT.value = t; x.U.uOp.value = op; }
    g.visible = k > .001 && op > .01;
    foco.visible = g.visible;
    if (foco.visible) { foco.position.set(g.position.x, g.position.y + .6, g.position.z); foco.scale.setScalar((1.5 + 7 * k) * fl);
      foco.material.opacity = op * (.25 + .6 * k) * fl; }
    const fe = de >= 0 ? Math.exp(-de * 2.6) : 0;
    flash.visible = de >= 0 && fe > .01 && op > .01;
    if (flash.visible) { flash.position.set(g.position.x, g.position.y + 1.2, g.position.z); flash.scale.setScalar(6 + 30 * (1 - fe)); flash.material.opacity = op * fe; }
    const ko = clamp(de / 1.1);
    onda.visible = de >= 0 && ko < 1 && op > .01;
    if (onda.visible) { onda.scale.setScalar(1 + L0 * 2.6 * suave(ko)); onda.material.opacity = op * (1 - ko) * (1 - ko) * .55; }
    for (const p of pav) {
      const e = de - p.ret, kv = e / p.vida;
      p.s.visible = e > 0 && kv < 1 && op > .01;
      if (!p.s.visible) continue;
      p.s.position.set(g.position.x + p.x + p.vx * e, g.position.y + .2 + p.vy * e - .4 * e * e, g.position.z + p.z + p.vz * e);
      p.s.scale.setScalar(p.tam * (1 - .5 * kv)); p.s.material.opacity = op * (1 - kv) * (.7 + .3 * Math.sin(e * 30 + p.x));
    }
  });
}

// NIEBLA_JEFE_MD1 (T1: «NO ERA un JEFE esperándote»): la NIEBLA DORADA de la puerta de un jefe se levanta delante de la casa
// (lo que esperas en Elden Ring al final de una casa así) y, en `t1`, se deshace en pavesas: no había jefe detrás.
// Campos: u, v, ancho (3.2), alto (3.6), t0, t1 (local), color ('#ffd27a'), op, semilla.
function capaNieblaJefeMd1(c) {
  const w = c.ancho || 3.2, h = c.alto || 3.6, base = P(c.u, c.v, 0);
  const U = { uT: { value: 0 }, uOp: { value: 0 }, uDis: { value: 0 }, uCol: { value: new THREE.Color(c.color || '#ffd27a') } };
  const geo = new THREE.PlaneGeometry(w, h, 1, 1);
  const m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `uniform float uT, uOp, uDis; uniform vec3 uCol; varying vec2 vU;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + vec2(1., 1.)), f.x), f.y); }
      float fbm(vec2 p){ float s = 0., a = .5; for (int i = 0; i < 5; i++){ s += a * n(p); p *= 2.03; a *= .5; } return s; }
      void main(){
        vec2 p = vU * vec2(3., 3.4);
        float f = fbm(p + vec2(fbm(p + uT * .25) * 1.6, -uT * .55));
        float borde = smoothstep(0., .3, vU.x) * smoothstep(1., .7, vU.x) * smoothstep(1., .45, vU.y) * smoothstep(0., .38, vU.y);
        float roto = smoothstep(uDis - .02, uDis + .12, fbm(vU * 6. + 3.1));
        float filoQuema = (1. - smoothstep(uDis + .0, uDis + .06, fbm(vU * 6. + 3.1))) * step(.001, uDis);
        float al = min(1., (.16 + 2.4 * f * f) * borde * uOp);
        vec3 col = mix(uCol * 1.15, vec3(1., .96, .78), f * f * .8);
        gl_FragColor = vec4(col, al * roto + filoQuema * borde * uOp * .9); }` }));
  m.position.set(base.x, base.y + h / 2, base.z); m.renderOrder = 13; scene.add(m);
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * suave((t - (c.t0 ?? 0)) / .45), dis = clamp((t - (c.t1 ?? 1e9)) / .9);
    m.visible = op > .01 && dis < 1;
    if (!m.visible) return;
    m.quaternion.copy(camera.quaternion);
    U.uT.value = t; U.uOp.value = op; U.uDis.value = dis * 1.05;
  });
}

// ================================================================================= asteroides_tocados (10-dic-2026) · _ast
// Capas NUEVAS del Atlas «en el espacio» de «6 asteroides que hemos TOCADO» (T Menos Cero): el papel es el MAPA GLOBAL REAL
// de cada asteroide (lámina IAU/USGS) y las naves son minis. Copia de trabajo en videos/asteroides_tocados/atlas/js/.
// Solo se añadieron: no cambian nada de lo de arriba.
//
// ESTELA_AST (eros: «la primera nave en ORBITAR un asteroide» y «BAJARLA a la superficie»): la TRAYECTORIA de una nave en el
// aire, que se dibuja a la vez que la nave avanza: cinta de trazos luminosos con cabeza brillante. No es la `ruta` (pegada
// al papel): va a la altura que diga cada punto, así que una órbita se ve como un anillo flotando y un descenso como una
// espiral que baja hasta tocar el mapa. pts [[t, u, v, h], …] (t LOCAL; h = altura absoluta en unidades), color ('#9fe8ff'),
// ancho (.09), guion (1.4 unidades; 0 = continua), cola (s de estela que se conserva; 0 = toda), op (claves), cabeza (true),
// t0 (opcional: no se ve antes; por defecto el primer punto), tamCabeza (1.1), segs (12 muestras por punto).
function capaEstelaAst(c) {
  const pts = c.pts || [], N = Math.max(60, (c.segs || 12) * pts.length);
  const tA = pts[0][0], tB = pts[pts.length - 1][0];
  const enT = tt => {           // posición a la hora tt (lineal por tramo, con la curva Catmull después)
    let i = 0; while (i < pts.length - 2 && tt > pts[i + 1][0]) i++;
    const a = pts[i], b = pts[i + 1], k = clamp((tt - a[0]) / Math.max(b[0] - a[0], 1e-6));
    const u = a[1] + (b[1] - a[1]) * k, v = a[2] + (b[2] - a[2]) * k, h = a[3] + (b[3] - a[3]) * k;
    return new THREE.Vector3((u - .5) * MAPA, h, (v - .5) * D);
  };
  const muestras = []; for (let k = 0; k <= N; k++) muestras.push(enT(tA + (tB - tA) * k / N));
  const curva = new THREE.CatmullRomCurve3(muestras, false, 'centripetal');
  const largo = curva.getLength(), an = c.ancho || .09;
  const geo = new THREE.TubeGeometry(curva, N * 2, an, 6, false);
  const U = { uT: { value: -1e9 }, uA: { value: tA }, uB: { value: tB }, uCola: { value: c.cola || 0 }, uOp: { value: 1 },
    uL: { value: largo }, uG: { value: c.guion ?? 1.4 }, uCol: { value: new THREE.Color(c.color || '#9fe8ff') } };
  const mat = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `varying vec2 vUv; uniform float uT, uA, uB, uCola, uOp, uL, uG; uniform vec3 uCol;
      void main(){ float tt = uA + (uB - uA) * vUv.x; if (tt > uT) discard;
        float edad = uT - tt, a = uOp * (uCola > 0. ? 1. - smoothstep(uCola * .5, uCola, edad) : 1.);
        if (uG > 0.) { float g = fract(vUv.x * uL / uG); a *= smoothstep(0., .08, g) * (1. - smoothstep(.55, .63, g)); }
        a *= .55 + .45 * exp(-edad * 2.5);                   // lo recién dibujado brilla más
        gl_FragColor = vec4(uCol * a * 1.6, 1.); }` });
  const m = new THREE.Mesh(geo, mat); m.renderOrder = 8; m.frustumCulled = false; scene.add(m);
  const cab = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(235,252,255,1)', 'rgba(150,230,255,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  cab.renderOrder = 9; scene.add(cab);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), vis = t >= Math.max(tA, c.t0 ?? tA) && op > .01;
    m.visible = vis; cab.visible = vis && c.cabeza !== false && t <= tB + .3; if (!vis) return;
    U.uT.value = t; U.uOp.value = op;
    if (cab.visible) { cab.position.copy(enT(Math.min(t, tB))); cab.scale.setScalar((c.tamCabeza || 1.1) * (1 + .15 * Math.sin(t * 11)));
      cab.material.opacity = op * (1 - suave((t - tB) / .3)); }
  });
}

// TOQUE_AST (gancho: «bajó a tocar un asteroide durante SEIS segundos»): un reloj de contacto TENDIDO en el suelo alrededor
// del punto que toca: `n` gajos de un anillo se encienden uno por segundo-de-la-voz (cada `cada` s) como una cuenta atrás que
// se llena; cada gajo nuevo da un destello y una onda corta; al completarse, el anillo entero late y se apaga.
// u, v, radio (1.6), grueso (.32), n (6), t0, cada (.3), t1 (se apaga en .5 s), color ('#ffe08a'), apagado ('#3a3226'),
// dy (.06), op (claves), achata (1 = círculo en unidades del mundo).
function capaToqueAst(c) {
  const n = c.n || 6, R = c.radio || 1.6, G = c.grueso || .32, hueco = .08;
  const grupo = new THREE.Group(); grupo.renderOrder = 7; scene.add(grupo);
  const gajos = [];
  for (let i = 0; i < n; i++) {
    const a0 = Math.PI / 2 - (i + 1) * 2 * Math.PI / n + hueco, a1 = Math.PI / 2 - i * 2 * Math.PI / n - hueco;
    const g = new THREE.RingGeometry(R - G / 2, R + G / 2, 24, 1, a0, a1 - a0); g.rotateX(-Math.PI / 2);
    const mt = new THREE.MeshBasicMaterial({ color: c.apagado || '#3a3226', transparent: true, depthWrite: false, side: THREE.DoubleSide });
    const q = new THREE.Mesh(g, mt); q.renderOrder = 7; grupo.add(q);
    const gl = g.clone(); const ml = new THREE.MeshBasicMaterial({ color: c.color || '#ffe08a', transparent: true, depthWrite: false,
      blending: THREE.AdditiveBlending, side: THREE.DoubleSide });
    const ql = new THREE.Mesh(gl, ml); ql.renderOrder = 8; ql.scale.setScalar(1.0); grupo.add(ql);
    gajos.push([mt, ml, ql]);
  }
  const ondaG = new THREE.RingGeometry(.92, 1, 64); ondaG.rotateX(-Math.PI / 2);
  const onda = new THREE.Mesh(ondaG, new THREE.MeshBasicMaterial({ color: c.color || '#ffe08a', transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending, side: THREE.DoubleSide })); onda.renderOrder = 8; grupo.add(onda);
  const t0 = c.t0 || 0, cada = c.cada || .3;
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * suave((t - t0 + .25) / .25) * (c.t1 !== undefined ? 1 - suave((t - c.t1) / .5) : 1);
    grupo.visible = op > .01; if (!grupo.visible) return;
    grupo.position.copy(P(c.u, c.v, c.dy ?? .06)); grupo.scale.set(1, 1, c.achata || 1);
    let yMax = grupo.position.y;          // en un cráter las paredes tapaban el anillo (10-dic): a la altura del borde más alto
    for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8;
      yMax = Math.max(yMax, suelo(c.u + (R + G) * Math.cos(a) / MAPA, c.v + (R + G) * Math.sin(a) / D) + (c.dy ?? .06)); }
    grupo.position.y = yMax;
    const fin = t0 + (n - 1) * cada, late = t > fin + .2 ? .75 + .25 * Math.sin((t - fin) * 9) : 1;
    let ultimo = -1;
    gajos.forEach(([mt, ml, ql], i) => {
      const ti = t0 + i * cada, k = suave((t - ti) / .12);
      mt.opacity = op * .55 * (1 - k); ml.opacity = op * k * late * (1 + 1.2 * Math.exp(-Math.max(t - ti, 0) * 6));
      ql.scale.setScalar(1 + .12 * Math.exp(-Math.max(t - ti, 0) * 8) * k);
      if (t >= ti) ultimo = i;
    });
    const tu = ultimo >= 0 ? t0 + ultimo * cada : -1e9, e = t - tu;
    onda.visible = e >= 0 && e < .6; if (onda.visible) { onda.scale.setScalar(R * (1.05 + e * 2.2)); onda.material.opacity = op * .7 * (1 - e / .6); }
  });
}

// SOMBRA_NAVE_AST (ryugu: «TOCÓ la superficie unos segundos»; la cámara de Hayabusa2 fotografió SU PROPIA SOMBRA sobre
// Ryugu): la sombra de la nave —cuerpo + dos alas de paneles— cae sobre el mapa, grande y difusa cuando la nave está
// alta y cada vez más chica y nítida al bajar; al tocar, queda nítida. Sin modelo 3D (no hay uno fiel): solo la sombra.
// u, v, alto (claves 0-1: 1 = alta = difusa y 1,6 × más grande; 0 = tocando), cuerpo [ancho, largo] (1.0, .8), alas [largo,
// ancho] (1.9, .62: cada panel), cuerno (.55: largo del cuerno de muestras), giro (grados), escala (1), op (claves), t0, t1,
// negro ('#06070a'), fuerza (.78), dy (.05). Se dibuja SIN prueba de profundidad (calcomanía: en un diorama con rocas el
// plano quedaba enterrado; 10-dic); `prueba: true` la vuelve a poner.
function capaSombraNaveAst(c) {
  const geo = new THREE.PlaneGeometry(1, 1); geo.rotateX(-Math.PI / 2);
  const cu = c.cuerpo || [1.0, .8], al = c.alas || [1.9, .62];
  const U = { uDif: { value: 0 }, uOp: { value: 0 }, uCol: { value: new THREE.Color(c.negro || '#06070a') },
    uCu: { value: new THREE.Vector2(cu[0] / 2, cu[1] / 2) }, uAl: { value: new THREE.Vector2(al[0], al[1] / 2) }, uCuerno: { value: c.cuerno ?? .55 } };
  const mat = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, depthTest: c.prueba === true,
    vertexShader: 'varying vec2 vP; void main(){ vP = position.xz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `varying vec2 vP; uniform float uDif, uOp, uCuerno; uniform vec3 uCol; uniform vec2 uCu, uAl;
      float caja(vec2 p, vec2 b){ vec2 d = abs(p) - b; return length(max(d, 0.)) + min(max(d.x, d.y), 0.); }
      void main(){ vec2 p = vP * 8.;                                   // el plano mide 8 × 8 unidades de nave
        float d = caja(p, uCu);
        d = min(d, caja(p - vec2(uCu.x + .08 + uAl.x / 2., 0.), vec2(uAl.x / 2., uAl.y)));
        d = min(d, caja(p + vec2(uCu.x + .08 + uAl.x / 2., 0.), vec2(uAl.x / 2., uAl.y)));
        d = min(d, caja(p - vec2(uCu.x + .04, 0.), vec2(.06, .05)));
        d = min(d, caja(p + vec2(uCu.x + .04, 0.), vec2(.06, .05)));
        d = min(d, caja(p - vec2(0., uCu.y + uCuerno / 2.), vec2(.07, uCuerno / 2.)));
        float w = .02 + uDif * .3;
        float a = 1. - smoothstep(-w, w, d);
        gl_FragColor = vec4(uCol, a * uOp * (1. - .3 * uDif)); }` });
  const m = new THREE.Mesh(geo, mat); m.renderOrder = 6; m.frustumCulled = false; scene.add(m);
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (c.t0 !== undefined ? suave((t - c.t0) / .5) : 1) * (c.t1 !== undefined ? 1 - suave((t - c.t1) / .5) : 1);
    m.visible = op > .01; if (!m.visible) return;
    const h = clamp(claves(c.alto, t, 0)), e = (c.escala || 1) * (1 + .6 * h) * 8;
    m.position.copy(P(c.u, c.v, c.dy ?? .05)); m.scale.set(e, 1, e); m.rotation.y = (c.giro || 0) * Math.PI / 180;
    U.uDif.value = h; U.uOp.value = op * (c.fuerza ?? .78);
  });
}

// ================================================================================= er_midra_atrocidades (10-dic-2026) · _md2
// Capas NUEVAS de T2 (N.º 5, «Los ancianos que maduran ojos»). Copia de trabajo en videos/er_midra_atrocidades/atlas/js/.
// RACIMOS_MD2 (T2: «los ancianos INTOCABLES» … «uno SOLO lleva un talismán»): cada anciano es un RACIMO de uvas-ojo encendidas
// (la cabeza que la voz describe) que ronda su lazo de patrulla por el bosque; `conos` (claves 0-1) les abre un cono de vista
// que barre el suelo; `persigue` lleva a uno hasta un punto; `destaca` apaga a todos menos a uno, que late con su aureola.
// Campos: ancianos [{u, v, r (lazo, en u), vel (rad/s), fase, t (local: aparece)}], tam (2), color ('#ffb347'), conos (claves),
// conoR (3.2), conoA (grados, 56), persigue {i, t0, t1, a: [u, v]}, destaca {i, t}, dy (.12), op, semilla.
function capaRacimosMd2(c) {
  const tam = c.tam || 2, colU = new THREE.Color(c.color || '#ffb347');
  const tU = texturaRadial('rgba(255,226,150,1)', 'rgba(255,140,30,0)');
  const tH = texturaRadial('rgba(255,248,225,1)', 'rgba(255,190,90,0)');
  const q = rnd(c.semilla || 31), pe = c.persigue, de = c.destaca;
  const spr = (tx, o) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, blending: THREE.AdditiveBlending,
    depthWrite: false, depthTest: false, transparent: true })); s.renderOrder = o; scene.add(s); return s; };
  const A = (c.ancianos || []).map((a, i) => {
    const uvas = [];
    for (let k = 0; k < 8; k++) {
      const an = k / 7 * Math.PI * 2 + q() * .6, rr = k === 0 ? 0 : .2 + q() * .12;
      uvas.push({ s: spr(tU, 16), x: Math.cos(an) * rr, z: Math.sin(an) * rr, y: .25 + (k === 0 ? .18 : q() * .22), f: q() * 6, g: .8 + q() * .5 });
    }
    const aure = spr(tH, 15);
    const cono = new THREE.Mesh(new THREE.CircleGeometry(c.conoR || 3.2, 24, -(c.conoA || 56) * Math.PI / 360, (c.conoA || 56) * Math.PI / 180)
      .rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ff9a3a', transparent: true, depthWrite: false, depthTest: false,
      blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    cono.renderOrder = 12; scene.add(cono);
    const pts = []; const C0 = P(a.u, a.v), rw = (a.r || .008) * MAPA;
    for (let k = 0; k <= 72; k++) { const w = k / 72 * Math.PI * 2; pts.push(new THREE.Vector3(Math.cos(w) * rw, 0, Math.sin(w) * rw)); }
    const lazo = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(pts),
      new THREE.LineDashedMaterial({ color: '#d9a35a', dashSize: .35, gapSize: .3, transparent: true, depthTest: false }));
    lazo.computeLineDistances(); lazo.position.set(C0.x, C0.y + .06, C0.z); lazo.renderOrder = 11; scene.add(lazo);
    const anillo = new THREE.Mesh(new THREE.RingGeometry(.9, 1, 64).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffe2a0',
      transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    anillo.renderOrder = 14; scene.add(anillo);
    return { a, i, uvas, aure, cono, lazo, anillo, C0, rw };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1), kc = clamp(claves(c.conos, t, 0));
    for (const o of A) {
      const { a, i } = o, ka = suave((t - (a.t ?? 0)) / .45), pop = 1 + .5 * Math.exp(-Math.max(t - (a.t ?? 0), 0) * 5) * (t > (a.t ?? 0) ? 1 : 0);
      let vis = op * ka;
      if (de && i !== de.i) vis *= 1 - .82 * suave((t - de.t) / .6);
      const w = (a.fase || 0) + (a.vel ?? .35) * t;
      let x = o.C0.x + Math.cos(w) * o.rw, z = o.C0.z + Math.sin(w) * o.rw, y = o.C0.y + (c.dy ?? .12);
      let dir = Math.atan2(Math.cos(w), -Math.sin(w)) + ((a.vel ?? .35) >= 0 ? 0 : Math.PI);
      if (pe && pe.i === i && t > pe.t0) {
        const k = suave((t - pe.t0) / Math.max(pe.t1 - pe.t0, .01)), B = P(pe.a[0], pe.a[1]);
        dir = Math.atan2(B.z - z, B.x - x);
        x += (B.x - x) * k; z += (B.z - z) * k;
      }
      const on = vis > .01;
      for (const u of o.uvas) {
        u.s.visible = on; if (!on) continue;
        const lat = .8 + .2 * Math.sin(t * 3.1 * u.g + u.f);
        u.s.position.set(x + u.x * tam, y + u.y * tam + .04 * Math.sin(t * 2 + u.f), z + u.z * tam);
        u.s.scale.setScalar(.36 * tam * pop * lat); u.s.material.opacity = vis * lat;
      }
      const dest = de && i === de.i ? suave((t - de.t) / .5) : 0;
      o.aure.visible = on; if (on) { o.aure.position.set(x, y + .3 * tam, z);
        o.aure.scale.setScalar(tam * (1.6 + 1.4 * dest * (1 + .15 * Math.sin(t * 6)))); o.aure.material.opacity = vis * (.35 + .5 * dest); }
      o.lazo.visible = on && !(pe && pe.i === i && t > pe.t0); if (o.lazo.visible) o.lazo.material.opacity = vis * .55;
      o.cono.visible = on && kc > .01;
      if (o.cono.visible) { o.cono.position.set(x, y - .05, z); o.cono.rotation.y = -dir + .35 * Math.sin(t * 1.3 + i);
        o.cono.material.opacity = vis * kc * (.30 + .06 * Math.sin(t * 4 + i)); }
      const ka2 = dest > 0 ? ((t - de.t) % 1.1) / 1.1 : 0;
      o.anillo.visible = on && dest > .01; if (o.anillo.visible) { o.anillo.position.set(x, y, z);
        o.anillo.scale.setScalar(tam * (.6 + 2.6 * ka2)); o.anillo.material.opacity = vis * dest * (1 - ka2) * .9; }
    }
  });
}

// LOCURA_MD2 (T2: «si te alcanzan, la LOCURA te llena hasta MATARTE»): el jugador (punto claro) con un medidor circular de
// LOCURA de muescas alrededor; `llena` (claves 0-1) enciende muescas en amarillo, que parpadean; en `revienta` (local) el
// medidor estalla hacia fuera, el punto se apaga en rojo oscuro: muerto. Campos: u, v, radio (1.5), muescas (28), llena,
// revienta, color ('#ffc21a'), dy (.14), op.
function capaLocuraMd2(c) {
  const R = c.radio || 1.5, N = c.muescas || 28, base = P(c.u, c.v, c.dy ?? .14), col = new THREE.Color(c.color || '#ffc21a');
  const g = new THREE.Group(); g.position.copy(base); scene.add(g);
  const apag = new THREE.Color('#3a2c18'), M = [];
  for (let k = 0; k < N; k++) {
    const a0 = Math.PI / 2 - (k + 1) / N * Math.PI * 2;
    const m = new THREE.Mesh(new THREE.RingGeometry(R, R * 1.3, 3, 1, a0 + .03, Math.PI * 2 / N - .06).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: apag.clone(), transparent: true, depthWrite: false, depthTest: false, side: THREE.DoubleSide }));
    m.renderOrder = 17; g.add(m); M.push({ m, a: a0 + Math.PI / N });
  }
  const pt = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,255,245,1)', 'rgba(255,240,200,0)'),
    depthWrite: false, depthTest: false, transparent: true })); pt.renderOrder = 18; scene.add(pt);
  const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,236,120,1)', 'rgba(255,170,20,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true })); fl.renderOrder = 19; scene.add(fl);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), k = clamp(claves(c.llena, t, 0)), te = c.revienta ?? 1e9, d = t - te;
    g.visible = pt.visible = op > .01; fl.visible = false;
    if (!g.visible) return;
    const lit = k * N, vuela = d > 0 ? suave(d / .9) : 0;
    M.forEach((s, j) => {
      const on = clamp(lit - j), par = .75 + .25 * Math.sin(t * 22 + j * 1.7);
      s.m.material.color.copy(apag).lerp(col, on);
      s.m.material.opacity = op * (on > 0 ? par : .75) * (1 - vuela);
      const r = vuela * R * 2.2; s.m.position.set(Math.cos(s.a) * r, 0, -Math.sin(s.a) * r);
    });
    const muerto = d > 0 ? suave(d / .5) : 0;
    pt.position.set(base.x, base.y + .2, base.z); pt.scale.setScalar(R * (.9 - .45 * muerto) * (1 + .12 * k * Math.sin(t * 17)));
    pt.material.color.setRGB(1, 1 - .75 * muerto, 1 - .85 * muerto); pt.material.opacity = op * (1 - .55 * muerto);
    if (d > 0 && d < 1) { fl.visible = true; fl.position.copy(pt.position); fl.scale.setScalar(R * (2 + 7 * suave(d / .5)));
      fl.material.opacity = op * Math.exp(-d * 3.5); }
  });
}

// ROSA_MD2 (T2: «la Iglesia en ruinas, AL SURESTE»): una rosa de los vientos dorada se dibuja girando sobre el papel; su aguja
// da vueltas y se clava hacia `apunta`, y de la punta sale un haz que corre por el suelo hasta el sitio.
// Campos: u, v, radio (3), t0 (local), giro (1.4 s), apunta [u, v], color ('#e8c77a'), dy (.1), op.
function capaRosaMd2(c) {
  const R = c.radio || 3, base = P(c.u, c.v, c.dy ?? .1), col = c.color || '#e8c77a', t0 = c.t0 ?? 0, gi = c.giro || 1.4;
  const mat = (o, cc = col, add = false) => new THREE.MeshBasicMaterial({ color: cc, transparent: true, depthWrite: false, depthTest: false,
    side: THREE.DoubleSide, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending });
  const g = new THREE.Group(); g.position.copy(base); scene.add(g);
  const rosa = new THREE.Group(); g.add(rosa);
  const punta = (l, w) => { const s = new THREE.Shape(); s.moveTo(0, l); s.lineTo(w, 0); s.lineTo(0, -w * .2); s.lineTo(-w, 0); s.closePath(); return s; };
  for (let k = 0; k < 8; k++) {
    const larga = k % 2 === 0, m = new THREE.Mesh(new THREE.ShapeGeometry(punta(larga ? R : R * .55, larga ? R * .16 : R * .1)), mat());
    m.geometry.rotateZ(-k * Math.PI / 4); m.geometry.rotateX(-Math.PI / 2); m.renderOrder = 20; rosa.add(m);
  }
  const aro = new THREE.Mesh(new THREE.RingGeometry(R * .72, R * .76, 96).rotateX(-Math.PI / 2), mat()); aro.renderOrder = 20; rosa.add(aro);
  const aro2 = new THREE.Mesh(new THREE.RingGeometry(R * 1.04, R * 1.07, 96).rotateX(-Math.PI / 2), mat()); aro2.renderOrder = 20; rosa.add(aro2);
  const sN = new THREE.Shape(); sN.moveTo(0, R * 1.5); sN.lineTo(R * .13, 0); sN.lineTo(0, -R * .35); sN.lineTo(-R * .13, 0); sN.closePath();
  const aguja = new THREE.Mesh(new THREE.ShapeGeometry(sN).rotateX(-Math.PI / 2), mat(0, '#c0392b')); aguja.renderOrder = 21;
  aguja.position.y = .04; g.add(aguja);
  const B = P(c.apunta[0], c.apunta[1], c.dy ?? .1), dx = B.x - base.x, dz = B.z - base.z, dist = Math.hypot(dx, dz);
  const ang = Math.atan2(-dx, -dz);                        // rotation.y que lleva el +Y de la forma (= −Z del mundo) hacia B
  const haz = new THREE.Mesh(new THREE.PlaneGeometry(.5, 1).translate(0, .5, 0).rotateX(-Math.PI / 2), mat(0, '#ffe7a8', true));
  haz.renderOrder = 19; haz.rotation.y = ang; g.add(haz);
  const chispa = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,245,210,1)', 'rgba(255,200,90,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true })); chispa.renderOrder = 22; scene.add(chispa);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), d = t - t0, e = suave(d / .7);
    g.visible = op > .01 && d > 0; chispa.visible = false;
    if (!g.visible) return;
    rosa.scale.setScalar(.2 + .8 * e); rosa.rotation.y = (1 - e) * Math.PI * 1.5;
    rosa.children.forEach(m => { m.material.opacity = op * e * .92; });
    const ka = clamp(d / gi), sobre = Math.sin(ka * Math.PI * 3) * (1 - ka) * .5;
    aguja.rotation.y = ang + (1 - suave(ka)) * Math.PI * 5 + sobre;
    aguja.material.opacity = op * e;
    const kh = suave((d - gi) / .8);
    haz.visible = kh > .001; haz.scale.set(1 + .3 * Math.sin(t * 9), dist * kh, 1); haz.material.opacity = op * .75 * (1 - .3 * Math.max(0, (d - gi - .8) / 2));
    if (kh > .001) { chispa.visible = true; chispa.position.set(base.x + dx * kh, base.y + .3, base.z + dz * kh);
      chispa.scale.setScalar(1.6 + .4 * Math.sin(t * 13)); chispa.material.opacity = op * (kh < 1 ? 1 : .6); }
  });
}

// ================================================================================= fo_nv_enemigos (10-dic-2026) · _nv
// Capas NUEVAS del Atlas Pip-Boy de «15 ENEMIGOS ocultos de New Vegas» (Radio Yermo). Ninguna repite forma del canal
// (fo_mojave_despues *_t1…t11, fo_commonwealth_despues *_cw, _atlas_yermo).
//
// MISIL_NV (T1: «solo existe si tú le lanzas misiles nucleares a la RNC»): un misil cae CASI EN VERTICAL desde el cielo
// (no en arco como obuses_cw, sin hongo como hongo_cw) con su estela de humo que se queda colgada; al tocar el papel,
// destello + onda que barre el suelo y queda un CRÁTER: mancha negra con un filo de brasas que se enfría y, encima, un
// resplandor de radiación que late (el cráter que lo regenera). u, v (blanco), t (impacto), caida (1.4 s antes de t),
// de [du, dv] (de dónde entra, desplazado del blanco; [.04, -.05]), alto (26), radio (crater, 3.2), color ('#ffb347'),
// rad ('#9dff3a': latido de radiación; null = sin él), op, ancla.
function capaMisilNv(c) {
  const t = c.t ?? 1, cae = c.caida || 1.4, alto = c.alto || 26, Rc = c.radio || 3.2, de = c.de || [.04, -.05];
  const B = P(c.u, c.v, 0), A = P(c.u + de[0], c.v + de[1], 0); A.y = B.y + alto;
  const col = new THREE.Color(c.color || '#ffb347');
  const g = new THREE.Group(); scene.add(g);                                   // el misil (punta hacia +Y)
  const casco = new THREE.MeshStandardMaterial({ color: '#c9d2c6', roughness: .45, metalness: .5 });
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(.22, .22, 1.6, 12), casco); g.add(cuerpo);
  const punta = new THREE.Mesh(new THREE.ConeGeometry(.22, .6, 12), casco); punta.position.y = 1.1; g.add(punta);
  for (let i = 0; i < 4; i++) { const a = new THREE.Mesh(new THREE.BoxGeometry(.04, .45, .38), new THREE.MeshStandardMaterial({ color: '#7a1f1a' }));
    a.position.set(Math.cos(i * Math.PI / 2) * .26, -.6, Math.sin(i * Math.PI / 2) * .26); a.rotation.y = -i * Math.PI / 2; g.add(a); }
  const tobera = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,250,220,1)', 'rgba(255,150,40,0)'),
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); tobera.position.y = -1.1; tobera.renderOrder = 11; g.add(tobera);
  const nube = texturaNube(c.semilla || 41), humo = [];
  for (let i = 0; i < 40; i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: nube, transparent: true, depthWrite: false, color: '#9fb59f' }));
    s.renderOrder = 9; scene.add(s); humo.push({ s, f: i / 39, j: Math.random() });
  }
  const rad = texturaRadial('rgba(255,255,235,1)', 'rgba(255,200,120,0)');
  const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: rad, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
  flash.renderOrder = 12; scene.add(flash);
  const onda = new THREE.Mesh(new THREE.RingGeometry(.86, 1, 64), new THREE.MeshBasicMaterial({ color: col, transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); onda.rotation.x = -Math.PI / 2; onda.renderOrder = 8; scene.add(onda);
  // cráter: canvas radial (negro dentro, filo de brasas con dientes)
  const cv = document.createElement('canvas'); cv.width = cv.height = 256; const gx = cv.getContext('2d');
  const gr = gx.createRadialGradient(128, 128, 10, 128, 128, 128);
  gr.addColorStop(0, 'rgba(4,6,3,.96)'); gr.addColorStop(.62, 'rgba(8,10,5,.92)'); gr.addColorStop(.74, 'rgba(255,150,50,.95)');
  gr.addColorStop(.83, 'rgba(120,40,10,.6)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); gx.fillStyle = gr;
  gx.beginPath(); for (let i = 0; i <= 40; i++) { const a = i / 40 * 6.2832, rr = 118 + (i % 2 ? -10 : 6) + Math.sin(i * 2.3) * 5;
    gx.lineTo(128 + Math.cos(a) * rr, 128 + Math.sin(a) * rr); } gx.fill();
  const texC = new THREE.CanvasTexture(cv); texC.colorSpace = THREE.SRGBColorSpace;
  const crater = new THREE.Mesh(new THREE.CircleGeometry(Rc, 48), new THREE.MeshBasicMaterial({ map: texC, transparent: true, depthWrite: false }));
  crater.rotation.x = -Math.PI / 2; crater.renderOrder = 7; scene.add(crater);
  const latido = new THREE.Mesh(new THREE.CircleGeometry(Rc * 1.6, 48), new THREE.MeshBasicMaterial({
    map: texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)'), color: c.rad || '#9dff3a', transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false })); latido.rotation.x = -Math.PI / 2; latido.renderOrder = 8;
  if (c.rad !== null) scene.add(latido);
  const luz = new THREE.PointLight(c.color || '#ffb347', 0, 40, 1.5); luz.position.copy(B).add(new THREE.Vector3(0, 3, 0)); scene.add(luz);
  if (c.ancla) anclasDef[c.ancla] = () => B.clone().add(new THREE.Vector3(0, 1.2, 0));
  const dir = B.clone().sub(A).normalize(), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.clone().negate());
  g.quaternion.copy(q);
  actualizables.push(tt => {
    const op = claves(c.op, tt, 1), k = (tt - (t - cae)) / cae, e = tt - t;
    B.copy(P(c.u, c.v, 0));            // la cara de la losa de debajo sube y baja (losasPisables): el cráter va con ella
    g.visible = k > 0 && k < 1 && op > .01;
    if (g.visible) { g.position.lerpVectors(A, B, k * k);
      tobera.scale.setScalar(1.3 + .4 * Math.sin(tt * 40)); }
    for (const h of humo) {                     // la estela: cada bocanada nace al paso del misil y se queda colgada
      const kn = h.f, nace = t - cae + cae * Math.sqrt(kn), vive = tt - nace;
      h.s.visible = vive > 0 && op > .01;
      if (!h.s.visible) continue;
      const p = A.clone().lerp(B, kn); p.x += (h.j - .5) * .5 * vive; p.y += .25 * vive; p.z += (h.j - .5) * .3 * vive;
      h.s.position.copy(p); h.s.scale.setScalar((.7 + 1.6 * _sat(vive / 2)) * (1 + h.j * .4));
      h.s.material.opacity = op * .55 * (1 - _sat((vive - 1.5) / 3)) * (1 - .6 * kn * _sat(e / 2));
    }
    const vis = e > 0 && op > .01; flash.visible = onda.visible = vis; crater.visible = latido.visible = vis;
    if (!vis) { luz.intensity = 0; return; }
    flash.position.copy(B).add(new THREE.Vector3(0, 1.5, 0)); flash.scale.setScalar(3 + 16 * _sat(e / .18));
    flash.material.opacity = op * Math.exp(-e / .3);
    onda.position.copy(B).add(new THREE.Vector3(0, .12, 0)); onda.scale.setScalar(.5 + Rc * 4 * _sat(e / .9));
    onda.material.opacity = op * .9 * (1 - _sat(e / .9));
    crater.position.copy(B).add(new THREE.Vector3(0, .06, 0)); latido.position.copy(B).add(new THREE.Vector3(0, .1, 0));
    luz.position.copy(B).add(new THREE.Vector3(0, 3, 0));
    crater.scale.setScalar(_easeBack(e / .35)); crater.material.opacity = op;
    const brasa = .45 + .55 * Math.exp(-e / 2.5); crater.material.color.setRGB(brasa, brasa, brasa);
    const lat = .5 + .5 * Math.sin(e * 3.2); latido.material.opacity = op * _sat((e - .8) / 1) * (.12 + .2 * lat);
    latido.scale.setScalar(.9 + .12 * lat);
    luz.intensity = (c.luz ?? 900) * (Math.exp(-e / .4) + .04);
  });
}

// PLATILLO_NV (T1 ★: «En una colina del norte hay tres alienígenas»): un platillo volante entra por el cielo dando bandazos,
// echando humo, cae en diagonal, toca el papel, DERRAPA abriendo un surco y queda clavado e inclinado con las luces del
// canto parpadeando y una columna de humo. La cámara lo persigue (tomas.py replica la trayectoria: platillo_pos()).
// de [u, v, alto], a [u, v] (donde toca), t0 (entra), dur (vuelo, 2.4), derrape (unidades, 3.2), tDer (.9 s), tam (1.6 de
// radio), inclina (grados al final, 18), op, ancla.
// Trayectoria (la misma en tomas.py): xz lineal de `de` a `a` con s = k; y = alto·(1-k)^1.6 + bandazo .5·sin(k·9)·(1-k).
function capaPlatilloNv(c) {
  const t0 = c.t0 ?? 0, dur = c.dur || 2.4, R0 = c.tam || 1.6, der = c.derrape ?? 3.2, tD = c.tDer || .9;
  const A = P(c.de[0], c.de[1], 0), B = P(c.a[0], c.a[1], 0), alto = c.de[2] ?? 14;
  const hor = new THREE.Vector3(B.x - A.x, 0, B.z - A.z).normalize(), lado = new THREE.Vector3(-hor.z, 0, hor.x);
  const g = new THREE.Group(), cuerpo = new THREE.Group(); g.add(cuerpo); scene.add(g);
  const metal = new THREE.MeshStandardMaterial({ color: '#b9c2bd', roughness: .32, metalness: .85, envMapIntensity: 1 });
  const disco = new THREE.Mesh(new THREE.SphereGeometry(R0, 48, 16), metal); disco.scale.y = .22; disco.castShadow = true; cuerpo.add(disco);
  const panza = new THREE.Mesh(new THREE.CylinderGeometry(R0 * .45, R0 * .3, R0 * .2, 32), new THREE.MeshStandardMaterial({ color: '#59625d', roughness: .5, metalness: .7 }));
  panza.position.y = -R0 * .2; cuerpo.add(panza);
  const cupula = new THREE.Mesh(new THREE.SphereGeometry(R0 * .42, 32, 16, 0, 6.2832, 0, Math.PI / 2), new THREE.MeshStandardMaterial({
    color: '#7dff8a', emissive: '#2bff6a', emissiveIntensity: .7, transparent: true, opacity: .78, roughness: .1, metalness: .2 }));
  cupula.position.y = R0 * .12; cuerpo.add(cupula);
  const luces = [];
  for (let i = 0; i < 14; i++) {
    const a = i / 14 * 6.2832, m = new THREE.Mesh(new THREE.SphereGeometry(R0 * .055, 8, 8), new THREE.MeshBasicMaterial({ color: '#c8ffd0' }));
    m.position.set(Math.cos(a) * R0 * .96, 0, Math.sin(a) * R0 * .96); cuerpo.add(m); luces.push(m);
  }
  const nube = texturaNube(c.semilla || 23), humo = [];
  for (let i = 0; i < 46; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: nube, transparent: true, depthWrite: false, color: '#6f7d72' }));
    s.renderOrder = 9; scene.add(s); humo.push({ s, f: i / 46, j: Math.random(), a: Math.random() * 6.28 }); }
  const fuego = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,240,200,1)', 'rgba(255,120,30,0)'),
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); fuego.renderOrder = 11; scene.add(fuego);
  // el surco: tira oscura sobre el papel que crece con el derrape, con bordes de tierra levantada
  const cv = document.createElement('canvas'); cv.width = 64; cv.height = 256; const gx = cv.getContext('2d');
  const gr = gx.createLinearGradient(0, 0, 64, 0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.2, 'rgba(110,150,100,.5)');
  gr.addColorStop(.35, 'rgba(3,8,4,.92)'); gr.addColorStop(.65, 'rgba(3,8,4,.92)'); gr.addColorStop(.8, 'rgba(110,150,100,.5)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
  gx.fillStyle = gr; gx.fillRect(0, 0, 64, 256);
  const texS = new THREE.CanvasTexture(cv); texS.colorSpace = THREE.SRGBColorSpace;
  const surco = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: texS, transparent: true, depthWrite: false }));
  surco.rotation.order = 'YXZ'; surco.rotation.x = -Math.PI / 2; surco.rotation.y = Math.atan2(-hor.x, -hor.z) ; surco.renderOrder = 7; scene.add(surco);
  const polvoG = [];
  for (let i = 0; i < 30; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: nube, transparent: true, depthWrite: false, color: '#9fc49a' }));
    s.renderOrder = 10; scene.add(s); polvoG.push({ s, a: Math.random() * 6.28, j: Math.random(), f: Math.random() }); }
  const luz = new THREE.PointLight('#7dff8a', 0, 18, 1.6); scene.add(luz);
  const fin = B.clone().addScaledVector(hor, der);
  const pos = tt => {                                  // centro del platillo a la hora tt (misma fórmula que tomas.py)
    const k = (tt - t0) / dur;
    if (k <= 1) { const kk = Math.max(0, k); const p = A.clone().lerp(B, kk);
      p.y = B.y + alto * Math.pow(1 - kk, 1.6) + .5 * Math.sin(kk * 9) * (1 - kk) + R0 * .25; p.addScaledVector(lado, .8 * Math.sin(kk * 5) * (1 - kk)); return p; }
    const e = _sat((tt - t0 - dur) / tD), s = 1 - Math.pow(1 - e, 2.2);
    const p = B.clone().addScaledVector(hor, der * s); p.y = B.y + R0 * (.25 - .2 * s); return p;
  };
  if (c.ancla) anclasDef[c.ancla] = () => pos(ultimoT).add(new THREE.Vector3(0, R0 * .9, 0));
  actualizables.push(tt => {
    const op = claves(c.op, tt, 1), k = (tt - t0) / dur, e = tt - t0 - dur, vivo = k > 0 && op > .01;
    g.visible = fuego.visible = vivo; surco.visible = vivo && e > 0;
    for (const h of humo) h.s.visible = vivo;
    for (const p of polvoG) p.s.visible = vivo && e > 0 && e < 3.5;
    if (!vivo) { luz.intensity = 0; return; }
    const p = pos(tt); g.position.copy(p);
    const inc = (c.inclina ?? 18) * Math.PI / 180;
    if (k <= 1) {                                       // bandazos: alabeo y cabeceo
      cuerpo.rotation.set(.35 * Math.sin(k * 11) * (1 - k * .5) - .25, tt * 5.5, .3 * Math.cos(k * 7));
    } else {
      const s = _sat(e / tD), giro = cuerpo.rotation.y;
      cuerpo.rotation.set(-inc * s - .25 * (1 - s), giro + 5.5 * (1 - s) * .016, .12 * s);
    }
    luces.forEach((m, i) => { const on = k <= 1 ? (Math.floor(tt * 10) + i) % 3 === 0 : ((Math.floor(tt * 3.3 + i * 1.7) % 5) !== 0 && Math.sin(tt * 17 + i) > -.2);
      m.material.color.set(on ? '#eaffee' : '#1d3a22'); });
    cupula.material.emissiveIntensity = k <= 1 ? .7 : .25 + .35 * Math.abs(Math.sin(tt * 2.4));
    fuego.position.copy(p).addScaledVector(hor, -R0 * .8); fuego.position.y += R0 * .2;
    fuego.scale.setScalar(k <= 1 ? 1.4 + .5 * Math.sin(tt * 30) : .8 + .3 * Math.sin(tt * 12)); fuego.material.opacity = op * (k <= 1 ? 1 : .55);
    luz.position.copy(p); luz.position.y += 1.5; luz.intensity = 60 * (k <= 1 ? 1 : .5 + .4 * Math.sin(tt * 2.4)) * op;
    for (const h of humo) {                             // en vuelo: estela; en tierra: columna que sube y se inclina
      let q, vive;
      if (k <= 1) { const kn = Math.max(0, k - h.f * .5); q = pos(t0 + kn * dur); vive = (k - kn) * dur;
        q.x += Math.cos(h.a) * .3 * vive; q.z += Math.sin(h.a) * .3 * vive; q.y += .5 * vive; }
      else { const ph = (e * .45 + h.f) % 1; q = p.clone(); q.y += R0 * .3 + ph * 7; q.x += ph * 1.8 + Math.cos(h.a) * ph * .8; q.z += Math.sin(h.a) * ph * .8; vive = ph * 3; }
      h.s.position.copy(q); h.s.scale.setScalar(.6 + 1.5 * _sat(vive / 2) * (1 + h.j * .5));
      h.s.material.opacity = op * .5 * (1 - _sat(vive / 3.2));
    }
    if (e > 0) {
      const s = 1 - Math.pow(1 - _sat(e / tD), 2.2), largo = Math.max(.01, der * s + R0 * .6);
      surco.scale.set(R0 * 1.25, largo, 1); surco.position.copy(B).addScaledVector(hor, (der * s - R0 * .6) / 2 + R0 * .3); surco.position.y = B.y + .07;
      surco.material.opacity = op;
      for (const d of polvoG) {
        const vi = e - d.f * tD; d.s.visible = vi > 0 && vi < 2.6; if (!d.s.visible) continue;
        const base = B.clone().addScaledVector(hor, der * (1 - Math.pow(1 - _sat(d.f), 2.2)));
        const r = .6 + 2.4 * _sat(vi / 1.2); d.s.position.copy(base).addScaledVector(lado, Math.cos(d.a) * r).addScaledVector(hor, Math.sin(d.a) * r * .5);
        d.s.position.y = B.y + .4 + vi * .5; d.s.scale.setScalar(1 + 2.2 * _sat(vi / 1.5)); d.s.material.opacity = op * .6 * (1 - _sat(vi / 2.6));
      }
    }
  });
}

// FIGURAS_NV (T1: «tres alienígenas… El capitán…»): recortes REALES (png con alfa) de pie sobre el papel, cada uno salta
// en su `t` (una por golpe de la voz) con sombra en el suelo; en `t_elegido` el `elegido` (índice) sube un poco, le nace
// un anillo que gira bajo los pies y los demás se apagan. imagen (ruta), puntos [[u, v, t]…], alto (2.4), elegido (-1),
// t_elegido, color ('#7dff8a'), op.
function capaFigurasNv(c) {
  const tex = new THREE.TextureLoader().load(c.imagen); tex.colorSpace = THREE.SRGBColorSpace;
  const alto = c.alto || 2.4, col = new THREE.Color(c.color || '#7dff8a');
  const sombra = texturaRadial('rgba(0,0,0,.75)', 'rgba(0,0,0,0)');
  const figs = c.puntos.map(p => {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, alphaTest: .05, depthWrite: true })); s.renderOrder = 10;
    s.center.set(.5, 0);
    const so = new THREE.Mesh(new THREE.CircleGeometry(alto * .3, 24), new THREE.MeshBasicMaterial({ map: sombra, transparent: true, depthWrite: false }));
    so.rotation.x = -Math.PI / 2; so.renderOrder = 7; scene.add(s, so); return { s, so, p };
  });
  const anillo = new THREE.Mesh(new THREE.RingGeometry(alto * .34, alto * .42, 48, 1, 0, 5.2), new THREE.MeshBasicMaterial({ color: col,
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); anillo.rotation.x = -Math.PI / 2; anillo.renderOrder = 8; scene.add(anillo);
  const ar = tex.image ? tex.image.width / tex.image.height : .75;
  if (c.ancla) { const el = c.puntos[Math.max(0, c.elegido ?? 0)]; anclasDef[c.ancla] = () => P(el[0], el[1], alto * 1.05); }
  actualizables.push(t => {
    const op = claves(c.op, t, 1), te = c.t_elegido ?? 1e9, ee = t - te;
    const asp = tex.image ? tex.image.width / tex.image.height : ar;
    figs.forEach((f, i) => {
      const e = t - f.p[2], vis = e > 0 && op > .01; f.s.visible = f.so.visible = vis; if (!vis) return;
      const sal = _easeBack(e / .35), yo = i === c.elegido, sube = yo && ee > 0 ? .5 * _sat(ee / .4) : 0;
      const h = alto * sal * (yo && ee > 0 ? 1 + .15 * _sat(ee / .4) : 1);
      f.s.scale.set(h * asp, h, 1); f.s.position.copy(P(f.p[0], f.p[1], sube + .05 * Math.sin(t * 2.5 + i)));
      const apaga = !yo && ee > 0 ? .35 * _sat(ee / .4) : 0;
      f.s.material.color.setScalar(1 - apaga); f.s.material.opacity = op;
      f.so.position.copy(P(f.p[0], f.p[1], .05)); f.so.scale.setScalar(sal); f.so.material.opacity = op * .8;
    });
    anillo.visible = ee > 0 && op > .01 && c.elegido >= 0;
    if (anillo.visible) { const p = c.puntos[c.elegido]; anillo.position.copy(P(p[0], p[1], .09)); anillo.rotation.z = t * 1.6;
      anillo.scale.setScalar(.6 + .4 * _easeBack(ee / .4)); anillo.material.opacity = op * .95; }
  });
}

// ------------------------------------------------------------------ RASTROS_NV ★ (fo_nv_enemigos T2, 10-dic: «casi nadie las recorre hasta el final»)
// n rastros de jugadores (puntitos del Pip-Boy) salen de un arco alrededor de la entrada `a`, entran y siguen por `fondo`;
// cada uno se APAGA en su parada (gris + X) y solo `llegan` alcanzan el final, que late con un anillo. t0 = sale el primero.
function capaRastrosNv(c) {
  const r = rnd(c.semilla || 31), n = c.n || 14, t0 = c.t0 ?? 0, ritmo = c.ritmo || 46, llegan = c.llegan ?? 1;
  const A = c.a, FO = c.fondo || [], paso = c.paso || .0034, col = new THREE.Color(c.color || '#7dff8a'), gris = new THREE.Color('#3d5a42');
  const tP = texturaRadial('rgba(255,255,255,1)', 'rgba(255,255,255,0)');
  const cvX = document.createElement('canvas'); cvX.width = cvX.height = 64; const gx = cvX.getContext('2d');
  gx.strokeStyle = '#ffffff'; gx.lineWidth = 9; gx.lineCap = 'round'; gx.beginPath(); gx.moveTo(14, 14); gx.lineTo(50, 50); gx.moveTo(50, 14); gx.lineTo(14, 50); gx.stroke();
  const tX = new THREE.CanvasTexture(cvX);
  const cvA = document.createElement('canvas'); cvA.width = cvA.height = 128; const ga = cvA.getContext('2d');
  ga.strokeStyle = '#ffffff'; ga.lineWidth = 8; ga.beginPath(); ga.arc(64, 64, 52, 0, 6.2832); ga.stroke();
  const tA = new THREE.CanvasTexture(cvA);
  // paradas: unos cuantos se quedan antes de la entrada, el resto se va apagando por dentro; `llegan` llegan al final
  const orden = [...Array(n).keys()].sort(() => r() - .5), fr = new Array(n);
  orden.forEach((i, k) => { fr[i] = k < llegan ? 1 : (k < llegan + (c.fuera ?? 3) ? -(.25 + r() * .5) : .08 + .85 * (k - llegan - (c.fuera ?? 3)) / Math.max(1, n - llegan - (c.fuera ?? 3))); });
  const rs = [];
  for (let i = 0; i < n; i++) {
    const ang = c.arco ? c.arco[0] + (c.arco[1] - c.arco[0]) * (i + .2 + r() * .6) / n : r() * 6.2832;
    const dist = (c.desde || .07) * (.75 + r() * .5), s = [A[0] + Math.cos(ang) * dist, A[1] + Math.sin(ang) * dist];
    const m = [(s[0] + A[0]) / 2 + (r() - .5) * dist * .45, (s[1] + A[1]) / 2 + (r() - .5) * dist * .45];
    const pts = [];
    for (let k = 0; k <= 1.0001; k += paso / dist * 1.6) {                        // tramo de fuera: curva cuadrática s → m → A
      const a1 = 1 - k; pts.push([a1 * a1 * s[0] + 2 * a1 * k * m[0] + k * k * A[0], a1 * a1 * s[1] + 2 * a1 * k * m[1] + k * k * A[1]]);
    }
    const iA = pts.length, jit = (r() - .5) * .006;
    let prev = A;
    for (const q of FO) {                                                         // tramo de dentro: por `fondo`, cada uno un poco corrido
      const L = Math.hypot(q[0] - prev[0], q[1] - prev[1]), nn = Math.max(1, Math.round(L / paso));
      const nx = -(q[1] - prev[1]) / (L || 1), ny = (q[0] - prev[0]) / (L || 1);
      for (let k = 1; k <= nn; k++) { const e = k / nn, w = Math.sin(e * 3.1416) * jit; pts.push([prev[0] + (q[0] - prev[0]) * e + nx * w, prev[1] + (q[1] - prev[1]) * e + ny * w]); }
      prev = q;
    }
    const f = fr[i], para = f >= 1 ? pts.length : f < 0 ? Math.max(4, Math.round(iA * -f)) : iA + Math.round((pts.length - iA) * f);
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pts.length * 3), 3));
    const mat = new THREE.PointsMaterial({ size: c.tam || .34, map: tP, color: col.clone(), transparent: true, depthWrite: false });
    const pnt = new THREE.Points(geo, mat); pnt.renderOrder = 12; pnt.frustumCulled = false; scene.add(pnt);
    const cab = new THREE.Sprite(new THREE.SpriteMaterial({ map: tP, color: '#d8ffd8', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); cab.renderOrder = 13; scene.add(cab);
    const x = new THREE.Sprite(new THREE.SpriteMaterial({ map: tX, color: '#9fb8a3', transparent: true, depthWrite: false })); x.renderOrder = 13; scene.add(x);
    rs.push({ pts, para, llega: f >= 1, ti: t0 + i * (c.escalon ?? .09) + r() * .15, geo, mat, cab, x });
  }
  const anillo = new THREE.Sprite(new THREE.SpriteMaterial({ map: tA, color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); anillo.renderOrder = 14; scene.add(anillo);
  const fin = rs.find(q => q.llega) || rs[0], pf = fin.pts[fin.pts.length - 1];
  if (c.ancla) anclasDef[c.ancla] = () => P(pf[0], pf[1], .6);
  actualizables.push(t => {
    const op = claves(c.op, t, 1); let tLlega = 1e9;
    for (const q of rs) {
      const e = t - q.ti, idx = Math.min(q.para, Math.floor(e * ritmo)), vis = e > 0 && op > .01;
      q.cab.visible = q.x.visible = false; if (!vis) { q.geo.setDrawRange(0, 0); continue; }
      const N = Math.max(0, idx), arr = q.geo.attributes.position.array;
      for (let k = 0; k < N; k++) { const p = P(q.pts[k][0], q.pts[k][1], .07); arr[k * 3] = p.x; arr[k * 3 + 1] = p.y; arr[k * 3 + 2] = p.z; }
      q.geo.attributes.position.needsUpdate = true; q.geo.setDrawRange(0, N);
      const tPara = q.ti + q.para / ritmo, ep = t - tPara;                       // ep > 0: ya llegó a su parada
      if (q.llega) { q.mat.color.copy(col); q.mat.opacity = op; tLlega = Math.min(tLlega, tPara); }
      else { const g = _sat(ep / .5); q.mat.color.copy(col).lerp(gris, g); q.mat.opacity = op * (1 - .55 * g); }
      if (ep < 0 && N > 0) { const h = q.pts[N - 1]; q.cab.visible = true; q.cab.position.copy(P(h[0], h[1], .12)); q.cab.scale.setScalar((c.tam || .34) * 2.6); q.cab.material.opacity = op; }
      if (!q.llega && ep > 0) { const h = q.pts[q.para - 1]; q.x.visible = true; q.x.position.copy(P(h[0], h[1], .25));
        q.x.scale.setScalar(.55 * _easeBack(ep / .3)); q.x.material.opacity = op * (.9 - .4 * _sat(ep / 1.5)); }
    }
    const el = t - tLlega; anillo.visible = el > 0 && op > .01;
    if (anillo.visible) { anillo.position.copy(P(pf[0], pf[1], .3)); const k = (el % 1.1) / 1.1;
      anillo.scale.setScalar(.6 + 2.4 * k); anillo.material.opacity = op * (1 - k) * .95; }
  });
}

// ------------------------------------------------------------------ ONDAS_NV (fo_nv_enemigos T2: «junto al lago Mead»): anillos que se abren en el agua
function capaOndasNv(c) {
  const col = c.color || '#7dff8a', n = c.n || 4, R = c.radio || 3, per = c.cada || 1.3, t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9;
  const an = [];
  for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.RingGeometry(.9, 1, 72), new THREE.MeshBasicMaterial({ color: col, transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); m.rotation.x = -Math.PI / 2; m.renderOrder = 7; scene.add(m); an.push(m); }
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    an.forEach((m, i) => {
      const e = t - t0 - i * per / n, nace = e - (((e % per) + per) % per);          // hora en que nació este anillo
      const k = (((e % per) + per) % per) / per, vis = e > 0 && nace + t0 + i * per / n < t1 && op > .01; m.visible = vis; if (!vis) return;
      const s = .15 + R * (1 - (1 - k) * (1 - k)); m.scale.set(s, s, 1); m.position.copy(P(c.u, c.v, .05)); m.material.opacity = op * (1 - k) * .85;
    });
  });
}

// ------------------------------------------------------------------ NIDOS_NV (fo_nv_enemigos T2: «una sala llena de nidos de huevos, está el rey»)
// puntos = [[u, v, t, huevos]]: cada nido (anillo de barro) brota en t y sus huevos moteados salen uno a uno y tiemblan;
// rey_img/rey_uv/rey_t: el rey SALE DEL SUELO en medio (el recorte sube desde debajo del papel) con salpicadura de agua.
function capaNidosNv(c) {
  const r = rnd(c.semilla || 17), tam = c.tam || .3;
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 128; const g = cv.getContext('2d');
  g.fillStyle = '#a9b58c'; g.fillRect(0, 0, 128, 128);
  for (let i = 0; i < 70; i++) { g.fillStyle = `rgba(${60 + r() * 50 | 0},${80 + r() * 50 | 0},${40 + r() * 30 | 0},${.25 + r() * .45})`;
    g.beginPath(); g.ellipse(r() * 128, r() * 128, 2 + r() * 7, 1.5 + r() * 5, r() * 3, 0, 6.2832); g.fill(); }
  const texH = new THREE.CanvasTexture(cv); texH.colorSpace = THREE.SRGBColorSpace;
  const matH = new THREE.MeshStandardMaterial({ map: texH, roughness: .35, metalness: 0, emissive: '#1d3a18', emissiveIntensity: .12 });
  const geoH = new THREE.SphereGeometry(1, 20, 14), matB = new THREE.MeshStandardMaterial({ color: '#25331f', roughness: .95 });
  const nidos = (c.puntos || []).map(([u, v, tn, k = 6]) => {
    const gr = new THREE.Group(); scene.add(gr);
    const barro = new THREE.Mesh(new THREE.TorusGeometry(tam * 2.2, tam * .5, 8, 30), matB); barro.rotation.x = -Math.PI / 2; barro.scale.z = .45; gr.add(barro);
    const hs = [];
    for (let i = 0; i < k; i++) { const m = new THREE.Mesh(geoH, matH); m.castShadow = true;
      const a = i / k * 6.2832 + r() * .5, d = i === 0 ? 0 : tam * (.9 + r() * .7);
      m.position.set(Math.cos(a) * d, tam * .9, Math.sin(a) * d); m.rotation.set((r() - .5) * .5, r() * 6, (r() - .5) * .5); gr.add(m);
      hs.push({ m, d: .12 + i * .09 + r() * .06, ph: r() * 6.28 }); }
    return { u, v, tn, gr, barro, hs };
  });
  let rey = null;
  if (c.rey_img) {
    const tex = new THREE.TextureLoader().load(c.rey_img); tex.colorSpace = THREE.SRGBColorSpace;
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, alphaTest: .05 })); s.renderOrder = 10; scene.add(s);
    const gotas = new THREE.BufferGeometry(), N = 60, vel = [];
    gotas.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3), 3));
    for (let i = 0; i < N; i++) { const a = r() * 6.2832, h = .4 + r() * .9; vel.push([Math.cos(a) * h * 2.2, 3 + r() * 4, Math.sin(a) * h * 2.2]); }
    const pg = new THREE.Points(gotas, new THREE.PointsMaterial({ size: .22, map: texturaRadial('rgba(220,255,220,1)', 'rgba(220,255,220,0)'), color: '#bfffd0',
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); pg.frustumCulled = false; pg.renderOrder = 11; scene.add(pg);
    rey = { s, tex, pg, gotas, vel, alto: c.rey_alto || 3.2 };
    if (c.ancla) anclasDef[c.ancla] = () => P(c.rey_uv[0], c.rey_uv[1], rey.alto * 1.0);
  }
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const q of nidos) {
      const e = t - q.tn; q.gr.visible = e > 0 && t >= (c.t0 ?? -1e9) - .01 && op > .01; if (!q.gr.visible) continue;
      q.gr.position.copy(P(q.u, q.v, 0)); q.barro.scale.set(_easeBack(e / .3), _easeBack(e / .3), .45 * _sat(e / .3));
      for (const h of q.hs) { const eh = e - h.d, k = _easeBack(eh / .3); h.m.visible = eh > 0;
        h.m.scale.set(tam * .72 * k, tam * k, tam * .72 * k); h.m.rotation.z = .12 * Math.sin(t * 7 + h.ph) * (.4 + .6 * Math.exp(-Math.max(0, eh) * 1.2)); }
    }
    if (rey) {
      const e = t - c.rey_t, vis = e > 0 && op > .01; rey.s.visible = rey.pg.visible = vis; if (!vis) return;
      const asp = rey.tex.image ? rey.tex.image.width / rey.tex.image.height : .85, k = 1 - Math.pow(1 - _sat(e / .9), 3);
      const sac = e < 1.2 ? .06 * Math.sin(e * 40) * (1 - e / 1.2) : 0;
      rey.s.scale.set(rey.alto * asp, rey.alto, 1); rey.s.center.set(.5 + sac, 1 - k);         // sube desde debajo del papel
      rey.s.position.copy(P(c.rey_uv[0], c.rey_uv[1], .02)); rey.s.material.opacity = op;
      const b = P(c.rey_uv[0], c.rey_uv[1], .05), arr = rey.gotas.attributes.position.array;
      for (let i = 0; i < rey.vel.length; i++) { const v = rey.vel[i], tt = Math.min(e, 1.4);
        arr[i * 3] = b.x + v[0] * tt * .5; arr[i * 3 + 1] = Math.max(b.y, b.y + v[1] * tt - 4.9 * tt * tt); arr[i * 3 + 2] = b.z + v[2] * tt * .5; }
      rey.gotas.attributes.position.needsUpdate = true; rey.pg.material.opacity = op * (1 - _sat((e - .6) / .9));
    }
  });
}

// ------------------------------------------------------------------ RADIACION_NV ★ (fo_nv_enemigos T3, 10-dic: «está inundado de radiación»)
// un líquido verde radiactivo INUNDA la losa: sube de nivel dentro del `poligono` (uv) desde t0 en `sube` s, con superficie que
// ondula, burbujas que suben y revientan, y luz verde que late (contador Geiger). `alto` = nivel final sobre el suelo.
function capaRadiacionNv(c) {
  const r = rnd(c.semilla || 34), col = new THREE.Color(c.color || '#9dff3a'), t0 = c.t0 ?? 0, sube = c.sube || 1.6, alto = c.alto ?? .5;
  const pol = c.poligono, cu = pol.reduce((s, p) => s + p[0], 0) / pol.length, cv0 = pol.reduce((s, p) => s + p[1], 0) / pol.length;
  const C = P(cu, cv0, 0), forma = new THREE.Shape();
  pol.forEach((p, i) => { const q = P(p[0], p[1], 0), x = q.x - C.x, y = -(q.z - C.z); i ? forma.lineTo(x, y) : forma.moveTo(x, y); });
  const cvs = document.createElement('canvas'); cvs.width = cvs.height = 256; const g = cvs.getContext('2d');
  g.fillStyle = 'rgba(60,140,30,.55)'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 140; i++) { const x = r() * 256, y = r() * 256, rr = 6 + r() * 26, gr = g.createRadialGradient(x, y, 0, x, y, rr);
    gr.addColorStop(0, `rgba(210,255,120,${.25 + r() * .35})`); gr.addColorStop(1, 'rgba(160,255,60,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2); }
  const tex = new THREE.CanvasTexture(cvs); tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(.35, .35);
  const geo = new THREE.ShapeGeometry(forma, 6); geo.rotateX(-Math.PI / 2);
  const mat = new THREE.MeshBasicMaterial({ map: tex, color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide });
  const sup = new THREE.Mesh(geo, mat); sup.renderOrder = 9; scene.add(sup);
  const mat2 = mat.clone(); mat2.map = tex.clone(); mat2.map.needsUpdate = true; mat2.map.repeat.set(.22, .22);
  const sup2 = new THREE.Mesh(geo, mat2); sup2.renderOrder = 9; scene.add(sup2);
  const luz = new THREE.PointLight(col, 0, 18, 1.4); scene.add(luz);
  const NB = c.burbujas ?? 70, bg = new THREE.BufferGeometry(), bpos = new Float32Array(NB * 3), bs = [];
  bg.setAttribute('position', new THREE.BufferAttribute(bpos, 3));
  const dentro = (u, v) => { let k = false; for (let i = 0, j = pol.length - 1; i < pol.length; j = i++) {
    const a = pol[i], b = pol[j]; if ((a[1] > v) !== (b[1] > v) && u < (b[0] - a[0]) * (v - a[1]) / (b[1] - a[1]) + a[0]) k = !k; } return k; };
  const ext = pol.reduce((s, p) => Math.max(s, Math.hypot(p[0] - cu, p[1] - cv0)), 0);
  for (let i = 0; i < NB; i++) { let u, v, n = 0; do { u = cu + (r() - .5) * 2 * ext; v = cv0 + (r() - .5) * 2 * ext; } while (!dentro(u, v) && ++n < 40);
    bs.push({ u, v, ph: r(), per: .7 + r() * 1.1 }); }
  const bp = new THREE.Points(bg, new THREE.PointsMaterial({ size: .26, map: texturaRadial('rgba(230,255,180,1)', 'rgba(160,255,60,0)'), color: col,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); bp.frustumCulled = false; bp.renderOrder = 10; scene.add(bp);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), e = t - t0, vis = e > 0 && op > .01; sup.visible = sup2.visible = bp.visible = vis; luz.intensity = 0;
    if (!vis) return;
    const k = 1 - Math.pow(1 - _sat(e / sube), 2.4), base = P(cu, cv0, 0).y, y = base + .03 + alto * k + .04 * Math.sin(t * 3.1);
    sup.position.set(C.x, y, C.z); sup2.position.set(C.x, y + .02, C.z);
    tex.offset.set(t * .03, t * .018); mat2.map.offset.set(-t * .021, t * .027);
    const geiger = .75 + .25 * Math.abs(Math.sin(t * 17.3) * Math.sin(t * 5.1));
    mat.opacity = op * .55 * _sat(e / .3) * geiger; mat2.opacity = op * .4 * _sat(e / .3);
    luz.position.set(C.x, y + 2.5, C.z); luz.intensity = op * (c.luzInt ?? 40) * k * geiger;
    for (let i = 0; i < NB; i++) { const b = bs[i], f = ((t + b.ph * b.per) % b.per) / b.per, q = P(b.u, b.v, 0);
      bpos[i * 3] = q.x; bpos[i * 3 + 1] = q.y + .03 + (alto * k + .05) * f; bpos[i * 3 + 2] = q.z; }
    bg.attributes.position.needsUpdate = true; bp.material.opacity = op * _sat(e / .5) * .9;
  });
}

// ------------------------------------------------------------------ TORRETAS_NV (fo_nv_enemigos T3: «sobre una plataforma con dos torretas debajo, te espera ella»)
// plataforma metálica que sube en `t`; dos torretas (base + cabeza + dos cañones) salen debajo en `t_torretas`, barren y
// disparan fogonazos desde `t_fuego`; la figura (`imagen`) aparece arriba en `t_fig` con halo naranja que late.
function capaTorretasNv(c) {
  const R0 = c.radio || 1.4, h0 = c.alto_plat || 1.1, metal = new THREE.MeshStandardMaterial({ color: '#8f9a92', roughness: .38, metalness: .8 });
  const oscuro = new THREE.MeshStandardMaterial({ color: '#2d3530', roughness: .6, metalness: .6 });
  const plat = new THREE.Group(); scene.add(plat);
  const tapa = new THREE.Mesh(new THREE.CylinderGeometry(R0, R0, .16, 40), metal); tapa.position.y = h0; plat.add(tapa);
  const baranda = new THREE.Mesh(new THREE.TorusGeometry(R0 * .97, .04, 6, 40), metal); baranda.rotation.x = -Math.PI / 2; baranda.position.y = h0 + .1; plat.add(baranda);
  for (let i = 0; i < 4; i++) { const a = i / 4 * 6.2832 + .4, p = new THREE.Mesh(new THREE.CylinderGeometry(.08, .1, h0, 10), oscuro);
    p.position.set(Math.cos(a) * R0 * .7, h0 / 2, Math.sin(a) * R0 * .7); plat.add(p); }
  const flashT = texturaRadial('rgba(255,250,210,1)', 'rgba(255,170,40,0)');
  const tor = (c.torretas || [[-1, .6], [1, .6]]).map(([dx, dz], i) => {
    const g = new THREE.Group(); plat.add(g); g.position.set(dx * R0 * 1.25, 0, dz * R0 * 1.25);
    const base = new THREE.Mesh(new THREE.CylinderGeometry(.3, .42, .75, 16), oscuro); base.position.y = .37; g.add(base);
    const cab = new THREE.Group(); cab.position.y = .9; g.add(cab);
    const caja = new THREE.Mesh(new THREE.BoxGeometry(.5, .3, .42), metal); cab.add(caja);
    const fl = [];
    for (const s of [-.1, .1]) { const ca = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, .6, 8), oscuro); ca.rotation.z = Math.PI / 2; ca.position.set(.5, 0, s); cab.add(ca);
      const f = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashT, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); f.position.set(.85, 0, s); f.renderOrder = 12; cab.add(f); fl.push(f); }
    return { g, cab, fl, ph: i * 1.7 };
  });
  let fig = null;
  if (c.imagen) { const tx = new THREE.TextureLoader().load(c.imagen); tx.colorSpace = THREE.SRGBColorSpace;
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, transparent: true, alphaTest: .05 })); s.center.set(.5, 0); s.renderOrder = 10; scene.add(s);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,160,60,.8)', 'rgba(255,90,10,0)'), transparent: true, depthWrite: false,
      blending: THREE.AdditiveBlending })); halo.renderOrder = 9; scene.add(halo); fig = { s, tx, halo, alto: c.alto_fig || 2.3 }; }
  if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, h0 + (fig ? fig.alto : 1) + .2);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), e = t - (c.t0 ?? c.t ?? 0); plat.visible = e > 0 && op > .01;
    if (fig) fig.s.visible = fig.halo.visible = false;
    if (!plat.visible) return;
    const k = _easeBack(e / .5); plat.position.copy(P(c.u, c.v, 0)); plat.scale.set(k, _sat(e / .5), k); plat.rotation.y = c.giro || 0;
    for (const q of tor) {
      const et = t - (c.t_torretas ?? c.t ?? 0); q.g.visible = et > 0; if (!q.g.visible) continue;
      q.g.scale.setScalar(_easeBack(et / .35)); q.cab.rotation.y = .9 * Math.sin(t * 1.3 + q.ph);
      const ef = t - (c.t_fuego ?? 1e9), dis = ef > 0 && Math.sin(t * 38 + q.ph * 3) > .2;
      q.fl.forEach(f => { f.visible = dis; f.scale.setScalar(.45 + .25 * Math.abs(Math.sin(t * 91 + q.ph))); f.material.opacity = op; });
    }
    if (fig) { const ef = t - (c.t_fig ?? 1e9), vis = ef > 0; fig.s.visible = fig.halo.visible = vis;
      if (vis) { const asp = fig.tx.image ? fig.tx.image.width / fig.tx.image.height : .45, kk = _easeBack(ef / .45);
        fig.s.scale.set(fig.alto * asp * kk, fig.alto * kk, 1); fig.s.position.copy(P(c.u, c.v, h0 + .08)); fig.s.material.opacity = op;
        fig.halo.position.copy(P(c.u, c.v, h0 + fig.alto * .55)); const lat = .8 + .2 * Math.sin(t * 6);
        fig.halo.scale.setScalar(fig.alto * 1.9 * lat * kk); fig.halo.material.opacity = op * .75; } }
  });
}

// ------------------------------------------------------------------ CHEVRONES_NV ★ (fo_nv_enemigos T4, 10-dic: «Ninguna misión te lleva ahí»)
// los marcadores de misión de New Vegas (triángulo verde que apunta hacia abajo) flotan y giran sobre otros lugares
// (`puntos` = [[u, v, t]]); el de `falso` (índice) aparece sobre el lugar nombrado, parpadea en `t_falla` y se apaga con una
// chispa: ninguna misión apunta ahí. Debajo de cada uno, un anillo en el suelo.
function capaChevronesNv(c) {
  const col = new THREE.Color(c.color || '#7dff8a'), alto = c.alto || 2.4, tam = c.tam || .55;
  const geo = new THREE.ConeGeometry(tam, tam * 1.6, 3); geo.rotateX(Math.PI);           // punta hacia abajo
  const anT = texturaRadial('rgba(125,255,138,.9)', 'rgba(125,255,138,0)');
  const cs = c.puntos.map(([u, v, t], i) => {
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: .9, roughness: .3, transparent: true }));
    m.renderOrder = 12; scene.add(m);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: anT, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); halo.renderOrder = 11; scene.add(halo);
    const piso = new THREE.Mesh(new THREE.RingGeometry(tam * .9, tam * 1.15, 40), new THREE.MeshBasicMaterial({ color: col, transparent: true,
      blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); piso.rotation.x = -Math.PI / 2; piso.renderOrder = 7; scene.add(piso);
    return { u, v, t, m, halo, piso, i };
  });
  const tf = c.t_falla ?? 1e9;
  if (c.ancla && c.falso != null) { const q = c.puntos[c.falso]; anclasDef[c.ancla] = () => P(q[0], q[1], alto + tam); }
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    for (const q of cs) {
      const e = t - q.t; let vis = e > 0 && t >= (c.t0 ?? -1e9) - .01 && op > .01, k = _easeBack(e / .4), luz = 1;
      if (q.i === c.falso && t > tf) { const ef = t - tf; luz = ef < .7 ? (Math.sin(ef * 55) > 0 ? 1 : .15) : 0;
        k *= ef < .7 ? 1 : Math.max(0, 1 - (ef - .7) / .25); if (ef > .95) vis = false; }
      q.m.visible = q.halo.visible = q.piso.visible = vis; if (!vis) continue;
      const b = P(q.u, q.v, 0), bob = .18 * Math.sin(t * 2.6 + q.i);
      q.m.position.set(b.x, b.y + alto + bob, b.z); q.m.scale.setScalar(Math.max(.001, k)); q.m.rotation.y = t * 1.4 + q.i;
      q.m.material.opacity = op * luz; q.m.material.emissiveIntensity = .9 * luz;
      q.halo.position.copy(q.m.position); q.halo.scale.setScalar(tam * 4 * k); q.halo.material.opacity = op * .5 * luz;
      q.piso.position.set(b.x, b.y + .06, b.z); const pul = (t * .8 + q.i * .3) % 1; q.piso.scale.setScalar(Math.max(.001, k * (1 + pul)));
      q.piso.material.opacity = op * (1 - pul) * .8 * luz;
    }
  });
}

// ------------------------------------------------------------------ HORMIGUERO_NV (fo_nv_enemigos T5, 10-dic: «una granja en ruinas con un hormiguero»)
// montículo de tierra que brota en `t` en (u, v) con boca oscura arriba; `n` hormigas (puntos oscuros alargados) salen y
// entran por senderos que serpentean alrededor; desde `t_entra` todas vuelven a la boca (la reina está abajo).
function capaHormigueroNv(c) {
  const r = rnd(c.semilla || 11), R0 = c.radio || 1.3, H0 = c.alto || .9, n = c.n || 28;
  const geo = new THREE.ConeGeometry(R0, H0, 40, 6, true), pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) { const y = pos.getY(i), k = .5 - y / H0; pos.setX(i, pos.getX(i) * (1 + .12 * Math.sin(i * 1.7) * k)); pos.setZ(i, pos.getZ(i) * (1 + .12 * Math.cos(i * 2.3) * k)); }
  geo.computeVertexNormals(); geo.translate(0, H0 / 2, 0);
  const monte = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: '#4a5a34', roughness: .95, flatShading: true })); scene.add(monte);
  const boca = new THREE.Mesh(new THREE.CircleGeometry(R0 * .22, 20), new THREE.MeshBasicMaterial({ color: '#020402' })); boca.rotation.x = -Math.PI / 2; scene.add(boca);
  const tx = document.createElement('canvas'); tx.width = 32; tx.height = 64; const g = tx.getContext('2d');
  g.fillStyle = '#1b1408'; [[16, 12, 6, 8], [16, 30, 5, 7], [16, 50, 8, 12]].forEach(([x, y, a, b]) => { g.beginPath(); g.ellipse(x, y, a, b, 0, 0, 6.2832); g.fill(); });
  g.strokeStyle = '#1b1408'; g.lineWidth = 2; for (const s of [-1, 1]) for (const y of [24, 32, 40]) { g.beginPath(); g.moveTo(16, y); g.lineTo(16 + s * 14, y + 6); g.stroke(); }
  const tH = new THREE.CanvasTexture(tx);
  const hs = [];
  for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(.18, .36), new THREE.MeshBasicMaterial({ map: tH, transparent: true, depthWrite: false }));
    m.rotation.order = 'YXZ'; m.rotation.x = -Math.PI / 2; m.renderOrder = 9; scene.add(m);
    hs.push({ m, a0: r() * 6.2832, dist: R0 * (1.3 + r() * 2.2), vel: .25 + r() * .3, ph: r(), ser: (r() - .5) * 1.2 }); }
  if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, H0 * 1.1);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), e = t - (c.t0 ?? 0), vis = e > 0 && op > .01; monte.visible = boca.visible = vis; hs.forEach(h => h.m.visible = false);
    if (!vis) return;
    const k = _easeBack(e / .5), b = P(c.u, c.v, 0);
    monte.position.copy(b); monte.scale.set(k, Math.max(.01, k), k); boca.position.set(b.x, b.y + H0 * k + .01, b.z); boca.scale.setScalar(Math.max(.01, k));
    const te = c.t_entra ?? 1e9;
    for (const h of hs) {
      let f = ((t * h.vel + h.ph) % 1);                                         // 0 = boca → 1 = punta del sendero (ida y vuelta)
      let d = f < .5 ? f * 2 : 2 - f * 2;
      if (t > te) d *= Math.max(0, 1 - (t - te) / 1.2);                         // todas vuelven a la boca
      if (e < .5 + h.ph * .6 || d < .02) continue;
      const ang = h.a0 + h.ser * Math.sin(d * 3), rr = R0 * .25 + d * h.dist;
      const x = b.x + Math.cos(ang) * rr, z = b.z + Math.sin(ang) * rr, y = rr < R0 ? b.y + H0 * (1 - rr / R0) * k + .03 : P(c.u + (x - b.x) / MAPA, c.v + (z - b.z) / D, .03).y;
      h.m.visible = true; h.m.position.set(x, y, z); h.m.rotation.y = -ang + (f < .5 ? Math.PI / 2 : -Math.PI / 2); h.m.material.opacity = op;
    }
  });
}

// ------------------------------------------------------------------ ESCALA_NV ★ (fo_nv_enemigos T5: «la criatura más grande de todo el Mojave»)
// la figura (`imagen`) crece hasta `alto` en (u, v) desde `t`; al lado una REGLA 3D que sube contando marcas hasta su altura
// y, junto a sus patas, la silueta de una persona (el Mensajero) para la escala, que aparece en `t_persona`.
function capaEscalaNv(c) {
  const alto = c.alto || 5, col = new THREE.Color(c.color || '#ffc04a');
  const tx = new THREE.TextureLoader().load(c.imagen); tx.colorSpace = THREE.SRGBColorSpace;
  const fig = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, transparent: true, alphaTest: .05 })); fig.center.set(.5, 0); fig.renderOrder = 10; scene.add(fig);
  const cv = document.createElement('canvas'); cv.width = 64; cv.height = 160; const g = cv.getContext('2d'); g.fillStyle = '#071107';
  g.beginPath(); g.arc(32, 20, 13, 0, 6.2832); g.fill(); g.fillRect(19, 36, 26, 62); g.fillRect(21, 96, 9, 62); g.fillRect(34, 96, 9, 62); g.fillRect(9, 38, 8, 52); g.fillRect(47, 38, 8, 52);
  const per = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(cv), transparent: true })); per.center.set(.5, 0); per.renderOrder = 11; scene.add(per);
  const perB = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(125,255,138,.7)', 'rgba(125,255,138,0)'), transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending })); perB.renderOrder = 10; scene.add(perB);
  const regla = new THREE.Group(); scene.add(regla);
  const barra = new THREE.Mesh(new THREE.BoxGeometry(.07, 1, .07), new THREE.MeshBasicMaterial({ color: col })); barra.position.y = .5; regla.add(barra);
  const marcas = []; for (let i = 0; i <= 10; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(i % 5 ? .28 : .5, .05, .05), new THREE.MeshBasicMaterial({ color: col }));
    m.position.set(i % 5 ? .14 : .25, i / 10, 0); regla.add(m); marcas.push(m); }
  const tope = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,220,120,1)', 'rgba(255,160,40,0)'), transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending })); tope.renderOrder = 12; scene.add(tope);
  const off = c.lado || [.012, 0], pp = c.persona || [-.006, .004];
  if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, alto * 1.02);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), e = t - (c.t0 ?? 0), vis = e > 0 && op > .01;
    fig.visible = vis; regla.visible = tope.visible = per.visible = perB.visible = false; if (!vis) return;
    const asp = tx.image ? tx.image.width / tx.image.height : 1.2, k = 1 - Math.pow(1 - _sat(e / (c.crece || 1.4)), 3), h = alto * (.12 + .88 * k);
    fig.scale.set(h * asp, h, 1); fig.position.copy(P(c.u, c.v, .02)); fig.material.opacity = op;
    const er = t - (c.t_regla ?? c.t0 ?? 0);
    if (er > 0) { const kr = 1 - Math.pow(1 - _sat(er / 1.1), 2), hr = h * kr; regla.visible = tope.visible = true;
      regla.position.copy(P(c.u + off[0], c.v + off[1], .02)); regla.scale.set(1, Math.max(.01, hr), 1);
      marcas.forEach((m, i) => { m.visible = i / 10 <= kr + .001; m.scale.set(1, 1 / Math.max(.01, hr), 1); });
      tope.position.set(regla.position.x, regla.position.y + hr, regla.position.z); tope.scale.setScalar(.9 + .3 * Math.sin(t * 8)); tope.material.opacity = op; }
    const ep = t - (c.t_persona ?? 1e9);
    if (ep > 0) { per.visible = perB.visible = true; const kp = _easeBack(ep / .35), hp = (c.alto_persona || .9) * kp;
      per.scale.set(hp * .4, hp, 1); per.position.copy(P(c.u + pp[0], c.v + pp[1], .03)); per.material.opacity = op;
      perB.position.copy(P(c.u + pp[0], c.v + pp[1], hp * .5)); perB.scale.setScalar(hp * 2.4); perB.material.opacity = op * .6; }
  });
}

// ------------------------------------------------------------------ AGUJERO_NV ★ (fo_nv_enemigos T6, 10-dic: «en el lecho seco, hay un agujero en el suelo»)
// el lecho seco se AGRIETA desde (u, v) en `t_grietas` (grietas que crecen dibujándose sobre una calcomanía del suelo) y en
// `t0` se abre un AGUJERO negro de borde irregular que crece, con tierra que cae dentro y un brillo rojo muy tenue al fondo.
function capaAgujeroNv(c) {
  const r = rnd(c.semilla || 7), R0 = c.radio || 1.1, L = c.largo || 5;
  const N = 512, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv);
  const grietas = [];
  for (let i = 0; i < (c.n || 9); i++) { let a = i / (c.n || 9) * 6.2832 + r() * .5, x = N / 2, y = N / 2; const pts = [[x, y]];
    const lg = N * .22 + r() * N * .22; for (let k = 0; k < 14; k++) { a += (r() - .5) * .9; x += Math.cos(a) * lg / 14; y += Math.sin(a) * lg / 14; pts.push([x, y]); }
    grietas.push(pts); if (r() < .6) { const b = pts[5 + (r() * 6 | 0)], ra = []; let bx = b[0], by = b[1], aa = a + (r() < .5 ? 1 : -1);
      ra.push([bx, by]); for (let k = 0; k < 7; k++) { aa += (r() - .5) * .8; bx += Math.cos(aa) * lg / 18; by += Math.sin(aa) * lg / 18; ra.push([bx, by]); } grietas.push(ra); } }
  const deca = new THREE.Mesh(new THREE.PlaneGeometry(L, L), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false }));
  deca.rotation.x = -Math.PI / 2; deca.renderOrder = 7; scene.add(deca);
  const hc = document.createElement('canvas'); hc.width = hc.height = 256; const h = hc.getContext('2d');
  h.beginPath(); for (let i = 0; i <= 48; i++) { const a = i / 48 * 6.2832, rr = 100 + (Math.sin(i * 2.3) * .5 + r() - .5) * 22; const x = 128 + Math.cos(a) * rr, y = 128 + Math.sin(a) * rr; i ? h.lineTo(x, y) : h.moveTo(x, y); }
  h.closePath(); const gr = h.createRadialGradient(128, 128, 10, 128, 128, 120); gr.addColorStop(0, '#3a0a05'); gr.addColorStop(.35, '#0b0201'); gr.addColorStop(.75, '#010201'); gr.addColorStop(1, '#0d1a0e');
  h.fillStyle = gr; h.fill(); h.strokeStyle = 'rgba(120,180,110,.55)'; h.lineWidth = 5; h.stroke();
  const hoyo = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(hc), transparent: true, depthWrite: false }));
  hoyo.rotation.x = -Math.PI / 2; hoyo.renderOrder = 8; scene.add(hoyo);
  const fondo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,60,30,.55)', 'rgba(255,40,20,0)'), transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending })); fondo.renderOrder = 9; scene.add(fondo);
  const NP = 50, pg = new THREE.BufferGeometry(), pp = new Float32Array(NP * 3), ps = [];
  pg.setAttribute('position', new THREE.BufferAttribute(pp, 3));
  for (let i = 0; i < NP; i++) ps.push({ a: r() * 6.2832, per: .6 + r() * .7, ph: r() });
  const pts = new THREE.Points(pg, new THREE.PointsMaterial({ size: .1, color: '#8fbf86', transparent: true, depthWrite: false })); pts.frustumCulled = false; pts.renderOrder = 10; scene.add(pts);
  if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, .4);
  let hechas = -1;
  actualizables.push(t => {
    const op = claves(c.op, t, 1), b = P(c.u, c.v, 0);
    const eg = t - (c.t_grietas ?? c.t0 ?? 0); deca.visible = eg > 0 && op > .01;
    if (deca.visible) { const kg = _sat(eg / (c.dur_grietas || 1.2)), q = Math.round(kg * 100);
      if (q !== hechas) { hechas = q; g.clearRect(0, 0, N, N); g.strokeStyle = 'rgba(2,8,3,.95)'; g.lineCap = 'round';
        for (const pl of grietas) { const n = Math.max(1, Math.floor((pl.length - 1) * kg)); g.lineWidth = 7; g.beginPath(); g.moveTo(pl[0][0], pl[0][1]);
          for (let k = 1; k <= n; k++) g.lineTo(pl[k][0], pl[k][1]); g.lineWidth = 6; g.stroke(); }
        g.strokeStyle = 'rgba(150,220,140,.35)'; g.lineWidth = 1.5; for (const pl of grietas) { const n = Math.max(1, Math.floor((pl.length - 1) * kg)); g.beginPath();
          g.moveTo(pl[0][0] + 3, pl[0][1] + 3); for (let k = 1; k <= n; k++) g.lineTo(pl[k][0] + 3, pl[k][1] + 3); g.stroke(); }
        tex.needsUpdate = true; }
      deca.position.set(b.x, b.y + .03, b.z); deca.material.opacity = op; }
    const e = t - (c.t0 ?? 0), vis = e > 0 && op > .01; hoyo.visible = fondo.visible = pts.visible = vis; if (!vis) return;
    const k = 1 - Math.pow(1 - _sat(e / .8), 3) + .04 * Math.sin(e * 30) * Math.exp(-e * 4);
    hoyo.position.set(b.x, b.y + .05, b.z); hoyo.scale.setScalar(R0 * Math.max(.01, k)); hoyo.material.opacity = op;
    fondo.position.set(b.x, b.y + .1, b.z); fondo.scale.setScalar(R0 * .5 * k * (.85 + .15 * Math.sin(t * 3))); fondo.material.opacity = op * .18;
    for (let i = 0; i < NP; i++) { const s = ps[i], f = ((t + s.ph * s.per) % s.per) / s.per, rr = R0 * k * (1.25 - f * 1.1);
      pp[i * 3] = b.x + Math.cos(s.a) * rr; pp[i * 3 + 1] = b.y + .08 - f * .25; pp[i * 3 + 2] = b.z + Math.sin(s.a) * rr; }
    pg.attributes.position.needsUpdate = true; pts.material.opacity = op * .9;
  });
}

// ================================================================================= er_midra_atrocidades (10-dic-2026) · _md3
// Capas NUEVAS de T3 (N.º 4, «La servidumbre que se quedó ciega»). Copia de trabajo en videos/er_midra_atrocidades/atlas/js/.
function _lienzoMd3(w, h, dibuja) {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h; dibuja(cv.getContext('2d'), w, h);
  const tx = new THREE.CanvasTexture(cv); tx.anisotropy = 4; tx.colorSpace = THREE.SRGBColorSpace; return tx;
}
function _planoMd3(tx, w, h, o, aditivo) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false,
    depthTest: false, side: THREE.DoubleSide, blending: aditivo ? THREE.AdditiveBlending : THREE.NormalBlending }));
  m.renderOrder = o; scene.add(m); return m;
}

// LIBROS_MD3 (T3: «casi todo el mundo ABRE esos manuales para ver qué FRASCO desbloquea. Nadie lee el PÁRRAFO de arriba. Y
// fíjate dónde están»): los tres Manuales de artesano lunático flotan sobre su sitio REAL y se abren (las dos páginas se
// despliegan desde el lomo); en `frasco` un frasco de llama sale de la página derecha y sube brillando (lo que todos buscan);
// `parrafo` (claves 0-1) enciende en oro el párrafo de arriba de la página izquierda (lo que nadie lee); en `cae` los libros
// se cierran y bajan a su sitio, donde queda un anillo que late. Campos: libros [{u, v, t (local)}], tam (1.6), alto (2.4),
// frasco (local), sale (claves 0-1: el párrafo encendido), cae (local), op (claves).
function capaLibrosMd3(c) {
  const tam = c.tam || 1.6, alto = c.alto ?? 2.4;
  const pagI = _lienzoMd3(256, 340, (g, w, h) => {
    g.fillStyle = '#e8dcc0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#7a5a30'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6);
    g.fillStyle = '#2a1c10';
    for (let k = 0; k < 4; k++) g.fillRect(22, 28 + k * 18, w - 44 - (k === 3 ? 70 : 0), 7);
    g.fillStyle = '#6c5a44';
    for (let k = 0; k < 9; k++) g.fillRect(22, 130 + k * 20, w - 44 - (k % 3 === 2 ? 50 : 0), 5);
  });
  const pagD = _lienzoMd3(256, 340, (g, w, h) => {
    g.fillStyle = '#e8dcc0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#7a5a30'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6);
    g.strokeStyle = '#3a2614'; g.lineWidth = 5; g.beginPath(); g.arc(w / 2, 150, 52, 0, Math.PI * 2); g.stroke();
    g.strokeRect(w / 2 - 16, 62, 32, 40); g.fillStyle = '#c8891e'; g.beginPath(); g.arc(w / 2, 158, 40, 0, Math.PI); g.fill();
    g.fillStyle = '#6c5a44'; for (let k = 0; k < 4; k++) g.fillRect(30, 232 + k * 20, w - 60, 5);
  });
  const brillo = _lienzoMd3(256, 128, (g, w, h) => {
    const gr = g.createRadialGradient(w / 2, h / 2, 4, w / 2, h / 2, w / 2);
    gr.addColorStop(0, 'rgba(255,214,110,1)'); gr.addColorStop(1, 'rgba(255,170,40,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
  const tFr = texturaRadial('rgba(255,236,150,1)', 'rgba(255,140,20,0)');
  const W = tam * .75, H = tam;
  const L = (c.libros || []).map(b => {
    const piv = new THREE.Group(); scene.add(piv);
    const izq = _planoMd3(pagI, W, H, 20), der = _planoMd3(pagD, W, H, 20), par = _planoMd3(brillo, W * 1.1, H * .42, 21, true);
    scene.remove(izq); scene.remove(der); scene.remove(par); piv.add(izq); piv.add(der); piv.add(par);
    const fr = new THREE.Sprite(new THREE.SpriteMaterial({ map: tFr, blending: THREE.AdditiveBlending, depthTest: false,
      depthWrite: false, transparent: true })); fr.renderOrder = 22; scene.add(fr);
    const ani = new THREE.Mesh(new THREE.RingGeometry(.8, 1, 48).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({
      color: '#ffd27a', transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    ani.renderOrder = 13; scene.add(ani);
    return { b, piv, izq, der, par, fr, ani, S: P(b.u, b.v, 0) };
  });
  actualizables.push(t => {
    camaraAhora(t);
    const op = claves(c.op, t, 1), kp = clamp(claves(c.sale, t, 0));
    for (const o of L) {
      const t0 = o.b.t ?? 0, ka = suave((t - t0) / .5), abre = suave((t - t0 - .25) / .7);
      const kc = c.cae != null ? suave((t - c.cae) / .9) : 0;
      const vis = op * ka;
      o.piv.visible = vis > .01 && kc < .99;
      if (o.piv.visible) {
        const y = o.S.y + alto * (1 - kc) + .12 * Math.sin(t * 1.6 + o.b.u * 40) + .3;
        o.piv.position.set(o.S.x, y, o.S.z); o.piv.quaternion.copy(camera.quaternion);
        const ab = abre * (1 - kc), s = 1 - .6 * kc;
        o.piv.scale.setScalar(s * (1 + .25 * Math.exp(-Math.max(t - t0, 0) * 4)));
        o.izq.scale.x = Math.max(ab, .02); o.izq.position.x = -W / 2 * ab; o.der.scale.x = Math.max(ab, .02); o.der.position.x = W / 2 * ab;
        o.izq.material.opacity = o.der.material.opacity = vis;
        o.par.position.set(-W / 2 * ab, H * .3, .01); o.par.scale.x = Math.max(ab, .02);
        o.par.material.opacity = vis * kp * ab * (.75 + .25 * Math.sin(t * 5));
      }
      const kf = c.frasco != null ? clamp((t - c.frasco - (o.b.t ?? 0) * 0) / 1.6) : 0;
      o.fr.visible = vis > .01 && kf > 0 && kf < 1 && kc < .5;
      if (o.fr.visible) {
        const p = o.piv.position, dx = new THREE.Vector3(W / 2, H * .1, 0).applyQuaternion(camera.quaternion);
        o.fr.position.set(p.x + dx.x, p.y + dx.y + 1.6 * suave(kf), p.z + dx.z);
        o.fr.scale.setScalar(tam * (.5 + .5 * suave(kf * 2))); o.fr.material.opacity = vis * Math.sin(Math.PI * kf);
      }
      const kr = (c.cae != null ? suave((t - c.cae - .7) / .4) : 0) * (c.t1 != null ? 1 - suave((t - c.t1) / .5) : 1);
      o.ani.visible = vis * kr > .01;
      if (o.ani.visible) { const w = ((t - c.cae) % 1.3) / 1.3; o.ani.position.set(o.S.x, o.S.y + .08, o.S.z);
        o.ani.scale.setScalar(tam * (.35 + 1.1 * w)); o.ani.material.opacity = vis * kr * (1 - w); }
    }
  });
}

// RATAS_MD3 (T3: «solo el tercero se quedó dentro, en un cuarto OSCURO lleno de RATAS»): un charco de oscuridad se abre sobre
// el sitio real del manual 3 y lo llenan ratas (silueta negra con ojos rojos) que corretean en círculos; `crece` (local) pasa
// de pocas a todas. Campos: u, v, radio (1.6), n (36), t0, crece, t1, tam (.42), op.
function capaRatasMd3(c) {
  const R = c.radio || 1.6, N = c.n || 36, q = rnd(c.semilla || 77), tam = c.tam || .42, C0 = P(c.u, c.v, .05);
  const tOsc = _lienzoMd3(128, 128, (g, w, h) => {
    const gr = g.createRadialGradient(w / 2, h / 2, 2, w / 2, h / 2, w / 2);
    gr.addColorStop(0, 'rgba(0,0,0,.92)'); gr.addColorStop(.6, 'rgba(4,2,2,.75)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
  const osc = new THREE.Mesh(new THREE.PlaneGeometry(R * 3, R * 3).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tOsc,
    transparent: true, depthWrite: false, depthTest: false })); osc.position.copy(C0); osc.renderOrder = 12; scene.add(osc);
  const tRata = _lienzoMd3(128, 64, (g) => {
    g.fillStyle = '#120c0a'; g.beginPath(); g.ellipse(58, 32, 34, 15, 0, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.ellipse(96, 32, 14, 9, 0, 0, Math.PI * 2); g.fill();
    g.strokeStyle = '#120c0a'; g.lineWidth = 4; g.beginPath(); g.moveTo(26, 32); g.quadraticCurveTo(8, 18, 2, 40); g.stroke();
  });
  const tOjo = texturaRadial('rgba(255,60,40,1)', 'rgba(255,0,0,0)');
  const Rs = [];
  for (let k = 0; k < N; k++) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(tam * 2, tam).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tRata,
      transparent: true, depthWrite: false, depthTest: false })); m.renderOrder = 13; scene.add(m);
    const ojo = new THREE.Sprite(new THREE.SpriteMaterial({ map: tOjo, blending: THREE.AdditiveBlending, depthTest: false,
      depthWrite: false, transparent: true })); ojo.renderOrder = 14; scene.add(ojo);
    Rs.push({ m, ojo, r: R * (.25 + .7 * q()), w: (q() < .5 ? -1 : 1) * (.9 + q() * 1.6), f: q() * 6.3, d: k / N, y: q() * .05 });
  }
  actualizables.push(t => {
    const vis = claves(c.op, t, 1) * suave((t - (c.t0 ?? 0)) / .6) * (c.t1 != null ? 1 - suave((t - c.t1) / .5) : 1);
    osc.visible = vis > .01; osc.material.opacity = vis; osc.scale.setScalar(.6 + .4 * suave((t - (c.t0 ?? 0)) / .9));
    const cuantas = c.crece != null ? .25 + .75 * suave((t - c.crece) / 1.5) : 1;
    for (const r of Rs) {
      const on = vis > .01 && r.d < cuantas; r.m.visible = r.ojo.visible = on; if (!on) continue;
      const a = r.f + r.w * t, rr = r.r * (1 + .12 * Math.sin(t * 3 + r.f));
      const x = C0.x + Math.cos(a) * rr, z = C0.z + Math.sin(a) * rr, h = a + Math.sign(r.w) * Math.PI / 2;
      r.m.position.set(x, C0.y + .03 + r.y, z); r.m.rotation.y = -h; r.m.material.opacity = vis;
      r.ojo.position.set(x + Math.cos(h) * tam * .85, C0.y + .12, z + Math.sin(h) * tam * .85);
      r.ojo.scale.setScalar(tam * .45 * (.8 + .2 * Math.sin(t * 9 + r.f))); r.ojo.material.opacity = vis;
    }
  });
}

// PARPADO_MD3 (T3: «solo que su dueño ya NO VEÍA»): la vista del espectador se apaga como la del artesano: dos párpados
// negros de borde blando bajan y suben desde los bordes de la pantalla y el centro se vela de rojo quemado. `cierra` (claves
// 0-1: 1 = casi cerrado), color del velo ('#5a1a08'), op.
function capaParpadoMd3(c) {
  const tP = _lienzoMd3(64, 256, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(.72, 'rgba(0,0,0,1)');
    gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
  const tV = texturaRadial('rgba(255,110,40,0)', c.color || 'rgba(90,26,8,1)');
  const mk = (tx, o) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tx, transparent: true,
    depthWrite: false, depthTest: false })); m.renderOrder = o; m.frustumCulled = false; scene.add(m); return m; };
  const arr = mk(tP, 60), aba = mk(tP, 60), velo = mk(tV, 59);
  actualizables.push(t => {
    camaraAhora(t);                          // la cámara de ESTE cuadro (las capas corren antes que camaraEn)
    const k = clamp(claves(c.cierra, t, 0)) * claves(c.op, t, 1) * (t >= (c.t0 ?? -1e9) ? 1 : 0), on = k > .005;
    arr.visible = aba.visible = velo.visible = on; if (!on) return;
    const d = 1, hV = 2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * d, wV = hV * camera.aspect;
    const fw = new THREE.Vector3(0, 0, -d).applyQuaternion(camera.quaternion), up = new THREE.Vector3(0, 1, 0).applyQuaternion(camera.quaternion);
    const base = camera.position.clone().add(fw), hp = hV * .75;
    for (const [m, s] of [[arr, 1], [aba, -1]]) {
      const cen = hV / 2 + hp / 2 - k * hp * .62;
      m.position.copy(base).addScaledVector(up, s * cen); m.quaternion.copy(camera.quaternion); m.scale.set(wV * 1.1, hp, 1);
      if (s < 0) m.rotateZ(Math.PI);
    }
    velo.position.copy(base); velo.quaternion.copy(camera.quaternion); velo.scale.set(wV * 1.2, hV * 1.2, 1); velo.material.opacity = k * .85;
  });
}

// LLAMAS_MD3 (T3: «la casa sigue HABITADA … las primeras llamas que FABRICAS con sus manuales las recoges de un cadáver en un
// BALCÓN de la casa, justo donde uno de esos muertos te la LANZA A LA CARA»): `velas` [[u, v]] se encienden una a una en la casa
// desde `habitada` (local) y titilan; en `fabrica` (local) brota una llama frenética sobre cada sitio de `de` [[u, v]] (los
// manuales) y vuela en arco hasta el `balcon` [u, v], donde se juntan en una sola; en `lanza` (local) esa llama sale disparada
// hacia la cámara y revienta en un fogonazo amarillo que llena la pantalla (`fogonazo` s). Campos: color ('#ffd23a'), op.
function capaLlamasMd3(c) {
  const col = c.color || '#ffd23a', tV = texturaRadial('rgba(255,214,140,1)', 'rgba(255,120,30,0)');
  const tL = texturaRadial('rgba(255,250,200,1)', 'rgba(255,200,30,0)');
  const spr = (tx, o) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, blending: THREE.AdditiveBlending,
    depthWrite: false, depthTest: false, transparent: true })); s.renderOrder = o; scene.add(s); return s; };
  const q = rnd(c.semilla || 5);
  const V = (c.velas || []).map((p, k) => ({ s: spr(tV, 15), P: P(p[0], p[1], .25), d: k * .18 + q() * .1, f: q() * 7 }));
  const B = c.balcon ? P(c.balcon[0], c.balcon[1], .5) : null;
  const Ls = (c.de || []).map((p, k) => ({ s: spr(tL, 18), A: P(p[0], p[1], .5), d: k * .35, tr: [0, 1, 2, 3].map(() => spr(tL, 17)) }));
  const nuc = spr(tL, 19), bola = spr(tL, 24), estela = [0, 1, 2, 3, 4, 5].map(() => spr(tL, 23));
  const fog = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false,
    depthTest: false, blending: THREE.AdditiveBlending })); fog.renderOrder = 70; fog.frustumCulled = false; scene.add(fog);
  const vol = 1.8;
  actualizables.push(t => {
    camaraAhora(t);
    const op = claves(c.op, t, 1) * (t >= (c.t0 ?? -1e9) - .05 ? 1 : 0);
    for (const v of V) {
      const k = c.habitada != null ? suave((t - c.habitada - v.d) / .25) : 0; v.s.visible = op * k > .01; if (!v.s.visible) continue;
      const fl = .7 + .3 * Math.sin(t * 11 + v.f) * Math.sin(t * 7.3 + v.f * 2);
      v.s.position.copy(v.P); v.s.scale.setScalar(1.5 * fl * (1 + .6 * Math.exp(-(t - c.habitada - v.d) * 5))); v.s.material.opacity = op * k * fl;
    }
    let junt = 0;
    for (const l of Ls) {
      const t0 = (c.fabrica ?? 1e9) + l.d, k = (t - t0 - .5) / vol, ap = suave((t - t0) / .4);
      const on = op * ap > .01 && t < (c.lanza ?? 1e9);
      l.s.visible = on; l.tr.forEach(s => s.visible = on && k > 0 && k < 1);
      if (!on) continue;
      const kk = clamp(k), e = suave(kk), pos = l.A.clone().lerp(B, e); pos.y += Math.sin(Math.PI * kk) * 5;
      l.s.position.copy(pos); l.s.scale.setScalar((1.1 + .2 * Math.sin(t * 13)) * (kk >= 1 ? .6 : 1)); l.s.material.opacity = op * ap * (kk >= 1 ? .5 : 1);
      l.tr.forEach((s, j) => { const kj = clamp(kk - (j + 1) * .045), pj = l.A.clone().lerp(B, suave(kj)); pj.y += Math.sin(Math.PI * kj) * 5;
        s.position.copy(pj); s.scale.setScalar(.8 - j * .15); s.material.opacity = op * (.5 - j * .1); });
      junt += kk >= 1 ? 1 : 0;
    }
    const tj = (c.fabrica ?? 1e9) + .5 + vol;
    const kn = suave((t - tj) / .4) * op; nuc.visible = B && kn > .01 && t < (c.lanza ?? 1e9);
    if (nuc.visible) { nuc.position.copy(B); nuc.scale.setScalar(1.6 + .5 * junt / Math.max(Ls.length, 1) + .25 * Math.sin(t * 9)); nuc.material.opacity = kn; }
    const kb = c.lanza != null ? (t - c.lanza) / (c.vuelo || .9) : -1;
    bola.visible = B && kb >= 0 && kb < 1; estela.forEach(s => s.visible = bola.visible);
    const C = camera.position.clone().add(new THREE.Vector3(0, 0, -1.2).applyQuaternion(camera.quaternion));
    if (bola.visible) {
      const e = kb * kb, p = B.clone().lerp(C, e); p.y += Math.sin(Math.PI * kb) * 2.5;
      bola.position.copy(p); bola.scale.setScalar(1.6 + 2.5 * e); bola.material.opacity = op;
      estela.forEach((s, j) => { const ej = Math.max(kb - (j + 1) * .05, 0) ** 2, pj = B.clone().lerp(C, ej); pj.y += Math.sin(Math.PI * Math.max(kb - (j + 1) * .05, 0)) * 2.5;
        s.position.copy(pj); s.scale.setScalar((1.4 + 2 * ej) * (1 - j * .12)); s.material.opacity = op * (.6 - j * .08); });
    }
    const kf = kb >= 1 ? (t - c.lanza - (c.vuelo || .9)) / (c.fogonazo || .7) : -1;
    fog.visible = kf >= 0 && kf < 1;
    if (fog.visible) {
      const d = 1, hV = 2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * d;
      fog.position.copy(camera.position).add(new THREE.Vector3(0, 0, -d).applyQuaternion(camera.quaternion));
      fog.quaternion.copy(camera.quaternion); fog.scale.set(hV * camera.aspect * 1.2, hV * 1.2, 1); fog.material.opacity = (1 - kf) ** 1.5;
    }
  });
}

// ================================================================================= er_midra_atrocidades (10-dic-2026) · _md4
// Capas NUEVAS de T4/T5 (N.º 3, «La condena dorada»). Copia de trabajo en videos/er_midra_atrocidades/atlas/js/.
function _sprMd4(tx, o) {
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false,
    transparent: true })); s.renderOrder = o; scene.add(s); return s;
}

// DESCENSO_MD4 (T4: «hay que BAJAR a las Catacumbas de Luz Oscura»): sobre la entrada real de las catacumbas el papel se abre
// en un pozo: anillos que se hunden uno tras otro (túnel en perspectiva), una escalera de peldaños en espiral que baja y una
// luz que desciende por ella hasta el fondo. Campos: u, v, t0, dur (2.4), radio (1.4), hondo (7), anillos (9), color, t1, op.
function capaDescensoMd4(c) {
  const R = c.radio || 1.4, H = c.hondo || 7, N = c.anillos || 9, C0 = P(c.u, c.v, 0), col = c.color || '#9fb4d6', dur = c.dur || 2.4;
  const tOsc = texturaRadial('rgba(0,0,0,1)', 'rgba(0,0,0,0)');
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(R * 3.2, R * 3.2).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tOsc,
    transparent: true, depthWrite: false, depthTest: false })); fondo.position.set(C0.x, C0.y + .03, C0.z); fondo.renderOrder = 12; scene.add(fondo);
  const An = [];
  for (let k = 0; k < N; k++) {
    const m = new THREE.Mesh(new THREE.RingGeometry(.93, 1, 64).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: col,
      transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    m.renderOrder = 13; scene.add(m); An.push(m);
  }
  const Pe = [], NP = 22;
  for (let k = 0; k < NP; k++) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(.5, .06, .22), new THREE.MeshBasicMaterial({ color: '#8a7a62', transparent: true,
      depthWrite: false, depthTest: false })); m.renderOrder = 14; scene.add(m); Pe.push(m);
  }
  const luz = _sprMd4(texturaRadial('rgba(235,245,255,1)', 'rgba(140,180,255,0)'), 16);
  actualizables.push(t => {
    const t0 = c.t0 ?? 0, vis = claves(c.op, t, 1) * suave((t - t0) / .4) * (c.t1 != null ? 1 - suave((t - c.t1) / .5) : 1);
    fondo.visible = vis > .01; if (!fondo.visible) { An.forEach(m => m.visible = false); Pe.forEach(m => m.visible = false); luz.visible = false; return; }
    const k = clamp((t - t0) / dur); fondo.material.opacity = vis * suave(k * 3);
    An.forEach((m, i) => {
      const f = i / (N - 1), ki = suave((k * 1.3 - f * .8) * 3); m.visible = ki > .01;
      const s = R * (1 - .72 * f); m.position.set(C0.x, C0.y - H * f * ki, C0.z); m.scale.setScalar(s);
      m.material.opacity = vis * ki * (1 - .8 * f) * .6 * (.75 + .25 * Math.sin(t * 3 - i));
    });
    Pe.forEach((m, i) => {
      const f = i / (NP - 1), ki = suave((k * 1.4 - f) * 4); m.visible = ki > .01;
      const a = f * Math.PI * 3.2, r = R * (1 - .72 * f) * .8;
      m.position.set(C0.x + Math.cos(a) * r, C0.y - H * f, C0.z + Math.sin(a) * r); m.rotation.y = -a; m.material.opacity = vis * ki * (1 - .6 * f);
    });
    const kl = clamp((t - t0 - .5) / (dur * .9)); luz.visible = kl > 0;
    if (luz.visible) { const f = suave(kl), a = f * Math.PI * 3.2, r = R * (1 - .72 * f) * .8;
      luz.position.set(C0.x + Math.cos(a) * r, C0.y - H * f + .3, C0.z + Math.sin(a) * r); luz.scale.setScalar(1.3 * (1 - .5 * f));
      luz.material.opacity = vis * (1 - .4 * f); }
  });
}

// SELLO_MD4 (T4: «el bosque estaba PROHIBIDO, y él guardaba el paso. Lo MATAS y pasas … guardando la PUERTA de un bosque que
// nadie debía cruzar»): una barrera de púas doradas brota una a una en arco a lo largo del paso (de → a); en `rompe` (local)
// las púas saltan y caen; en `vuelve` (local) se levantan otra vez, ya espectrales (azul ceniza, translúcidas): la puerta que
// sigue guardando. Campos: de, a ([u, v]), t0, dur (1.2), n (15), alto (1.5), curva (.35, flecha del arco), rompe, vuelve, op.
function capaSelloMd4(c) {
  const n = c.n || 15, alto = c.alto || 1.5, A = P(c.de[0], c.de[1], 0), B = P(c.a[0], c.a[1], 0), dur = c.dur || 1.2;
  const N = new THREE.Vector3(-(B.z - A.z), 0, B.x - A.x).normalize().multiplyScalar(A.distanceTo(B) * (c.curva ?? .35));
  const q = rnd(c.semilla || 9), tB = texturaRadial('rgba(255,236,170,1)', 'rgba(255,190,60,0)');
  const Pu = [];
  for (let k = 0; k < n; k++) {
    const f = k / (n - 1), p = A.clone().lerp(B, f).addScaledVector(N, 4 * f * (1 - f));
    const g = new THREE.Group(); g.position.copy(p); scene.add(g);
    const h = alto * (.75 + .5 * q());
    const asta = new THREE.Mesh(new THREE.CylinderGeometry(.05, .07, h, 6), new THREE.MeshBasicMaterial({ color: '#b8892e', transparent: true,
      depthWrite: false, depthTest: false })); asta.position.y = h / 2; asta.renderOrder = 15; g.add(asta);
    const pu = new THREE.Mesh(new THREE.ConeGeometry(.13, .42, 6), new THREE.MeshBasicMaterial({ color: '#ffd77a', transparent: true,
      depthWrite: false, depthTest: false })); pu.position.y = h + .2; pu.renderOrder = 16; g.add(pu);
    const br = _sprMd4(tB, 17);
    Pu.push({ g, asta, pu, br, h, f, vx: (q() - .5) * 3, vz: (q() - .5) * 3, rx: (q() - .5) * 6, rz: (q() - .5) * 6 });
  }
  const oro = new THREE.Color('#b8892e'), oroP = new THREE.Color('#ffd77a'), esp = new THREE.Color('#8fa8c8');
  actualizables.push(t => {
    const op = claves(c.op, t, 1), t0 = c.t0 ?? 0;
    for (const p of Pu) {
      const ks = suave((t - t0 - p.f * dur) / .3);
      let s = ks, al = op, ghost = 0, cae = 0;
      if (c.rompe != null && t > c.rompe) { cae = t - c.rompe; al *= 1 - suave(cae / .9); }
      if (c.vuelve != null && t > c.vuelve) { const kv = suave((t - c.vuelve - p.f * dur * .6) / .35); s = kv; al = op * kv * .55 * clamp(claves(c.sale, t, 1)); ghost = 1; cae = 0; }
      const on = al * s > .01; p.g.visible = on; p.br.visible = on && !ghost; if (!on) continue;
      p.g.scale.set(1, Math.max(s, .01), 1);
      p.g.position.y = P(0, 0, 0).y + (cae > 0 ? 2.2 * cae - 5 * cae * cae : 0);
      p.g.rotation.set(cae * p.rx * .4, 0, cae * p.rz * .4);
      const bx = p.g.position.x, bz = p.g.position.z;
      if (cae > 0) { p.g.position.x += 0; }
      p.asta.material.color.copy(ghost ? esp : oro); p.pu.material.color.copy(ghost ? esp : oroP);
      p.asta.material.opacity = p.pu.material.opacity = al;
      if (p.br.visible) { p.br.position.set(bx, p.g.position.y + (p.h + .25) * s, bz);
        p.br.scale.setScalar(.7 * (1 + 1.5 * Math.exp(-Math.max(t - t0 - p.f * dur, 0) * 6))); p.br.material.opacity = al * (.5 + .3 * Math.sin(t * 6 + p.f * 9)); }
    }
  });
}

// RECUERDO_MD4 (T4: «quedó un RECUERDO SIN USAR, el del inquisidor anciano. Jori iba a ser un jefe de recuerdo, COMO MIDRA. Lo
// DEJARON FUERA»): sobre cada sitio de `orbes` [{u, v, t}] sube un recuerdo (esfera pálida con jirones que la orbitan); el 0
// sale con `glitch` [t0, t1] (parpadea y se descuadra como archivo roto); `enlaza` (local) tiende un hilo de luz del 0 al 1;
// en `apaga` (local) el 0 se agrieta, se encoge y se deshace en ceniza que cae. Campos: alto (2.6), tam (1.5), color, op.
function capaRecuerdoMd4(c) {
  const tam = c.tam || 1.5, alto = c.alto ?? 2.6;
  const tO = texturaRadial('rgba(240,236,255,1)', 'rgba(150,160,220,0)'), tJ = texturaRadial('rgba(220,225,255,1)', 'rgba(120,130,200,0)');
  const tC = texturaRadial('rgba(120,110,100,1)', 'rgba(60,50,40,0)');
  const q = rnd(c.semilla || 21);
  const O = (c.orbes || []).map(o => ({ o, S: P(o.u, o.v, alto), s: _sprMd4(tO, 18), j: [0, 1, 2, 3, 4].map(() => ({ s: _sprMd4(tJ, 17), f: q() * 6.3, r: .5 + q() * .4, w: 1 + q() * 1.5, y: (q() - .5) * .6 })),
    ce: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(() => ({ s: (() => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tC, transparent: true, depthTest: false, depthWrite: false })); s.renderOrder = 18; scene.add(s); return s; })(),
      x: (q() - .5) * 1.2, z: (q() - .5) * 1.2, v: .6 + q() * .8 })) }));
  const NB = 46, hilo = { visible: false }, cuentas = new Array(NB).fill(0).map(() => _sprMd4(tJ, 16));
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    O.forEach((e, i) => {
      const t0 = e.o.t ?? 0, ka = suave((t - t0) / .7);
      let vis = op * ka * (i === 1 && c.sale != null ? clamp(claves(c.sale, t, 1)) : 1), esc = 1, dx = 0;
      if (i === 0 && c.glitch && t > c.glitch[0] && t < c.glitch[1]) {
        const g = Math.sin(t * 47) * Math.sin(t * 31); if (g > .55) vis *= .25; dx = (Math.sin(t * 23) > .7 ? .35 : 0);
      }
      const kd = i === 0 && c.apaga != null ? clamp((t - c.apaga) / 1.1) : 0;
      if (kd > 0) { esc = kd < .25 ? 1 + .4 * Math.sin(kd / .25 * Math.PI) : 1 - suave((kd - .25) / .5); vis *= 1 - suave((kd - .6) / .4); }
      const y = e.S.y + .6 * (1 - ka) * -1 + .1 * Math.sin(t * 1.4 + i);
      e.s.visible = vis * esc > .01;
      if (e.s.visible) { e.s.position.set(e.S.x + dx, y, e.S.z); e.s.scale.setScalar(tam * esc * (1 + .06 * Math.sin(t * 3))); e.s.material.opacity = vis; }
      for (const j of e.j) { j.s.visible = e.s.visible; if (!j.s.visible) continue;
        const a = j.f + j.w * t; j.s.position.set(e.S.x + dx + Math.cos(a) * j.r * tam * esc, y + j.y * tam, e.S.z + Math.sin(a) * j.r * tam * esc);
        j.s.scale.setScalar(tam * .35 * esc); j.s.material.opacity = vis * .7; }
      for (const p of e.ce) { const kc = kd > .25 ? (t - c.apaga - .3) : -1; p.s.visible = kc > 0 && kc < 2.2; if (!p.s.visible) continue;
        p.s.position.set(e.S.x + p.x * (1 + kc * .5), y - p.v * kc * kc * 1.2, e.S.z + p.z * (1 + kc * .5)); p.s.scale.setScalar(.25);
        p.s.material.opacity = op * (1 - kc / 2.2); }
    });
    const ke = c.enlaza != null && O.length > 1 ? clamp((t - c.enlaza) / .9) : 0;
    const kfin = c.apaga != null ? 1 - suave((t - c.apaga) / .5) : 1;
    hilo.visible = ke > 0 && kfin > .01;
    cuentas.forEach((s, k) => {
      const f = k / (NB - 1); s.visible = hilo.visible && f <= suave(ke); if (!s.visible) return;
      const p = O[0].S.clone().lerp(O[1].S, f); p.y += Math.sin(Math.PI * f) * 4;
      s.position.copy(p); s.scale.setScalar(tam * .42 * (.8 + .3 * Math.sin(t * 6 - k * .5)));
      s.material.opacity = op * kfin * (.55 + .35 * Math.sin(t * 6 - k * .5));
    });
  });
}

// PICAS_MD4 (T5: «una FILA de cuerpos. DECAPITADOS. Con el cuello ENSARTADO en púas doradas»): a lo largo de la fila real de
// la entrada (de → a) se alzan `n` cuerpos de rodillas (silueta oscura) uno tras otro; en `ensarta` (local) una púa dorada
// sube por cada cuello y su punta destella, de un extremo al otro. Campos: de, a, t0, dur (1.4), n (10), tam (.9), ensarta,
// op. Siluetas y púas miran a la cámara (cartón recortado).
function capaPicasMd4(c) {
  const n = c.n || 10, tam = c.tam || .9, A = P(c.de[0], c.de[1], 0), B = P(c.a[0], c.a[1], 0), dur = c.dur || 1.4;
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 160; const g = cv.getContext('2d');
  g.fillStyle = '#16100c'; g.beginPath(); g.moveTo(34, 158); g.lineTo(30, 112); g.quadraticCurveTo(26, 62, 50, 50); g.lineTo(78, 50);
  g.quadraticCurveTo(102, 62, 98, 112); g.lineTo(94, 158); g.closePath(); g.fill();
  g.fillRect(54, 38, 20, 16);
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
  const tB = texturaRadial('rgba(255,240,180,1)', 'rgba(255,190,60,0)');
  const C = [];
  for (let k = 0; k < n; k++) {
    const f = n > 1 ? k / (n - 1) : 0, p = A.clone().lerp(B, f);
    const cu = new THREE.Mesh(new THREE.PlaneGeometry(tam, tam * 1.25), new THREE.MeshBasicMaterial({ map: tx, transparent: true,
      depthWrite: false, depthTest: false, side: THREE.DoubleSide })); cu.renderOrder = 15; scene.add(cu);
    const pu = new THREE.Mesh(new THREE.ConeGeometry(.06, 1, 5), new THREE.MeshBasicMaterial({ color: '#ffcf5a', transparent: true,
      depthWrite: false, depthTest: false })); pu.renderOrder = 16; scene.add(pu);
    C.push({ p, f, cu, pu, br: _sprMd4(tB, 17) });
  }
  actualizables.push(t => {
    camaraAhora(t);
    const op = claves(c.op, t, 1), t0 = c.t0 ?? 0;
    for (const e of C) {
      const ka = suave((t - t0 - e.f * dur) / .35), on = op * ka > .01; e.cu.visible = on; if (!on) { e.pu.visible = e.br.visible = false; continue; }
      e.cu.position.set(e.p.x, e.p.y + tam * .62 * ka, e.p.z); e.cu.quaternion.copy(camera.quaternion); e.cu.material.opacity = op * ka;
      const ke = c.ensarta != null ? suave((t - c.ensarta - e.f * dur * .8) / .3) : 0;
      e.pu.visible = e.br.visible = ke > .01;
      if (e.pu.visible) {
        const L = tam * .55 * ke; e.pu.scale.set(1, Math.max(L, .01), 1); e.pu.position.set(e.p.x, e.p.y + tam * 1.12 + L / 2, e.p.z);
        e.pu.material.opacity = op;
        const fl = Math.exp(-Math.max(t - c.ensarta - e.f * dur * .8 - .3, 0) * 3);
        e.br.position.set(e.p.x, e.p.y + tam * 1.12 + L, e.p.z); e.br.scale.setScalar(tam * (.5 + 1.1 * fl)); e.br.material.opacity = op * (.45 + .55 * fl);
      }
    }
  });
}

// ======================================================================= tes_dialogos_cambian (Crónicas de Tamriel, 11-dic-2026)
// RUMOR_DLG («lo que hiciste se COMENTA»: la voz cuenta que los PNJ de Skyrim hablan de tus actos): desde el sitio del
// hecho salen ONDAS DE TINTA que corren por el papel; cuando el frente llega a cada pueblo, ahí brota un GLOBO DE DIÁLOGO al
// estilo del menú de diálogo de Skyrim (caja oscura translúcida, filete hueso, letra condensada clara; con `retrato`, la cara
// del PNJ en un círculo a la izquierda). El globo flota, mira a la cámara y escribe profundidad (nítido con el desenfoque).
// Campos: origen [u, v], t0 (local: sale la primera onda), vel (16 unidades/s del frente; el mapa mide 100), ondas (3),
// cada (.45 s entre ondas), alcance (90 unidades: donde se apagan), color ('#4a2412'), ancho (.35), dy (.05),
// puntos [{u, v, texto, sub?, retrato?, t? (local; si no, cuando llega el frente), dura? (s), alto? (1.7), dyG? (1.6),
//          lado? ('izq': el globo se abre a la IZQUIERDA del punto, para los del borde este)}],
// alto (1.7), dyG (1.6: altura del pie del globo), t1 (todo se va en .4 s), op (claves), quedan (true: los globos siguen hasta t1;
// número = segundos que dura cada uno), ancla (prefijo: ancla<i> = la punta de cada globo).
const _texRumor = {};
async function texturaRumorDlg(p) {
  const clave = (p.texto || '') + '|' + (p.sub || '') + '|' + (p.retrato || '') + '|' + (p.lado || '');
  if (_texRumor[clave]) return _texRumor[clave];
  let img = null;
  if (p.retrato) { img = new Image(); img.crossOrigin = 'anonymous'; img.src = p.retrato;
    try { await img.decode(); } catch (e) { console.warn('[rumor_dlg] sin ' + p.retrato); img = null; } }
  const FAM = '"Bahnschrift SemiCondensed", "Bahnschrift", "Arial Narrow", sans-serif';
  const cv = document.createElement('canvas'), g = cv.getContext('2d');
  const R = img ? 120 : 0, PAD = 44, ANCHO_TXT = 760;
  g.font = `600 64px ${FAM}`;
  const palabras = (p.texto || '').split(' '), lineas = []; let lin = '';
  for (const w of palabras) { const prueba = lin ? lin + ' ' + w : w;
    if (g.measureText(prueba).width > ANCHO_TXT && lin) { lineas.push(lin); lin = w; } else lin = prueba; }
  if (lin) lineas.push(lin);
  const wTxt = Math.max(...lineas.map(l => (g.font = `600 64px ${FAM}`, g.measureText(l).width)),
    p.sub ? (g.font = `500 40px ${FAM}`, g.measureText(p.sub).width) : 0);
  const W = Math.ceil(PAD * 2 + (img ? R * 2 + 36 : 0) + wTxt), Hc = Math.max(img ? R * 2 + PAD * 1.4 : 0, PAD * 2 + lineas.length * 74 + (p.sub ? 50 : 0));
  const COLA = 70; cv.width = W + 16; cv.height = Math.ceil(Hc + COLA + 16);
  g.lineJoin = 'round';
  const x0 = 8, y0 = 8, x1 = W + 8, y1 = Hc + 8, r = 34, cx = p.lado === 'izq' ? x1 - Math.min(150, W * .3) - 40 : x0 + Math.min(150, W * .3);
  g.beginPath(); g.moveTo(x0 + r, y0); g.arcTo(x1, y0, x1, y1, r); g.arcTo(x1, y1, x0, y1, r);
  if (p.lado === 'izq') { g.lineTo(cx + 36, y1); g.lineTo(cx + 50, y1 + COLA); g.lineTo(cx - 6, y1); }   // cola a la derecha
  else { g.lineTo(cx + 46, y1); g.lineTo(cx - 10, y1 + COLA); g.lineTo(cx + 4, y1); }
  g.arcTo(x0, y1, x0, y0, r); g.arcTo(x0, y0, x1, y0, r); g.closePath();
  const fondo = g.createLinearGradient(0, y0, 0, y1); fondo.addColorStop(0, 'rgba(18,16,14,.93)'); fondo.addColorStop(1, 'rgba(6,5,4,.9)');
  g.fillStyle = fondo; g.fill(); g.lineWidth = 6; g.strokeStyle = 'rgba(226,214,186,.95)'; g.stroke();
  let tx = x0 + PAD;
  if (img) {
    const ccx = x0 + PAD + R, ccy = (y0 + y1) / 2;
    g.save(); g.beginPath(); g.arc(ccx, ccy, R, 0, Math.PI * 2); g.clip();
    const s = Math.max(2 * R / img.width, 2 * R / img.height), iw = img.width * s, ih = img.height * s;
    g.drawImage(img, ccx - iw / 2, ccy - R, iw, ih);                     // recorte desde ARRIBA: se ve la cara (R44)
    g.restore(); g.lineWidth = 6; g.strokeStyle = 'rgba(226,214,186,.95)'; g.beginPath(); g.arc(ccx, ccy, R, 0, Math.PI * 2); g.stroke();
    tx += R * 2 + 36;
  }
  g.textBaseline = 'middle'; g.textAlign = 'left';
  const alto = lineas.length * 74 + (p.sub ? 50 : 0); let ty = (y0 + y1) / 2 - alto / 2 + 37;
  g.shadowColor = 'rgba(0,0,0,.9)'; g.shadowBlur = 6;
  g.font = `600 64px ${FAM}`; g.fillStyle = '#f1eadb';
  for (const l of lineas) { g.fillText(l, tx, ty); ty += 74; }
  if (p.sub) { g.font = `500 40px ${FAM}`; g.fillStyle = '#b9a77f'; g.fillText(p.sub, tx, ty - 14); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  _texRumor[clave] = { tex: t, asp: cv.width / cv.height, k: cv.height / 240 };   // k: misma letra en todos los globos
  return _texRumor[clave];
}
async function capaRumorDlg(c) {
  const [ou, ov] = c.origen || [.5, .5], vel = c.vel || 16, N = c.ondas ?? 3, cada = c.cada ?? .45, ALC = c.alcance || 90;
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, AN = c.ancho || .35, col = c.color || '#4a2412';
  const ondas = [];
  for (let i = 0; i < N; i++) {
    const m = new THREE.Mesh(new THREE.RingGeometry(1 - .5 * AN / 10, 1, 128),
      new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false, side: THREE.DoubleSide }));
    m.rotation.x = -Math.PI / 2; m.renderOrder = 6; m.frustumCulled = false; m.visible = false; scene.add(m); ondas.push(m);
  }
  const ptos = [];
  for (const [i, p] of (c.puntos || []).entries()) {
    const { tex, asp, k: kAlto } = await texturaRumorDlg(p);
    const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: true, alphaTest: .08 });
    const sp = new THREE.Sprite(mat); sp.center.set(p.lado === 'izq' ? .83 : .17, 0); sp.renderOrder = 12; sp.visible = false; scene.add(sp);
    const d = Math.hypot((p.u - ou) * MAPA, (p.v - ov) * D), tl = p.t ?? (t0 + d / vel), alto = (p.alto || c.alto || 1.7) * kAlto;
    if (c.ancla) anclasDef[c.ancla + i] = () => sp.position.clone().add(new THREE.Vector3(0, alto, 0));
    ptos.push({ p, sp, mat, tl, alto, asp });
  }
  actualizables.push(t => {
    const env = claves(c.op, t, 1) * (1 - suave((t - t1) / .4));
    const o = P(ou, ov, c.dy ?? .05);
    ondas.forEach((m, i) => {
      const ti = t0 + i * cada, rad = (t - ti) * vel;
      const vis = env > .01 && t >= ti && rad > .05 && rad < ALC;
      m.visible = vis; if (!vis) return;
      m.position.copy(o); m.position.y = o.y + .01 + i * .002;
      m.scale.setScalar(rad);
      m.material.opacity = env * .8 * (1 - rad / ALC) * clamp(rad / 1.5);
      m.geometry.dispose(); m.geometry = new THREE.RingGeometry(Math.max(rad - AN * (1 + rad / 30), .01) / rad, 1, 128);
    });
    for (const q of ptos) {
      const dura = q.p.dura ?? (typeof c.quedan === 'number' ? c.quedan : 1e9), fin = Math.min(t1, q.tl + dura);
      const sal = 1 - suave((t - (fin - .3)) / .3);
      const vis = env > .01 && t >= q.tl && sal > .01; q.sp.visible = vis; if (!vis) continue;
      const s = q.alto * Math.max(rebote((t - q.tl) / .5), .001) * (.7 + .3 * sal);
      q.sp.scale.set(s * q.asp, s, 1);
      q.sp.position.copy(P(q.p.u, q.p.v, (q.p.dyG ?? c.dyG ?? 1.6) + Math.sin((t - q.tl) * 2.1) * .06));
      q.mat.opacity = env * sal * clamp((t - q.tl) / .12);
    }
  });
}

// RETRATOS_DLG (11-dic-2026, tes_dialogos_cambian at_gancho; pieza que faltaba en U21: «medallón que CAMBIA DE ESTADO»):
// medallones de PIE sobre el mapa (Sprite: miran siempre a la cámara) con la CARA del personaje en un círculo con aro hueso y
// su nombre en una placa oscura debajo. Entran con rebote y flotan; `gris` (claves 0-1) los apaga a blanco y negro en su
// sitio («al que mataste»), `tacha` (t local) les cruza un tajo rojo. Una sola capa lleva a todo el reparto de la toma.
// c: figuras [{u, v, imagen, nombre, t0, t1, gris (claves), tacha (t), alto (3), dy (1.2)}], alto, dy, op (claves),
// aro ('#e2d6ba'), ancla (prefijo: ancla<i> = encima de cada medallón).
const _texRetrato = {};
async function texturasRetratoDlg(f) {
  const clave = f.imagen + '|' + (f.nombre || '');
  if (_texRetrato[clave]) return _texRetrato[clave];
  const img = new Image(); img.crossOrigin = 'anonymous'; img.src = f.imagen;
  try { await img.decode(); } catch (e) { console.warn('[retratos_dlg] sin ' + f.imagen); }
  const FAM = '"Bahnschrift SemiCondensed", "Bahnschrift", "Arial Narrow", sans-serif';
  const hazla = gris => {
    const cv = document.createElement('canvas'); cv.width = 512; cv.height = 640; const g = cv.getContext('2d');
    const R = 220, cx = 256, cy = 240;
    g.save(); g.beginPath(); g.arc(cx, cy, R, 0, Math.PI * 2); g.clip();
    if (gris) g.filter = 'grayscale(1) brightness(.78) contrast(1.05)';
    if (img.width) { const s = Math.max(2 * R / img.width, 2 * R / img.height); g.drawImage(img, cx - img.width * s / 2, cy - R, img.width * s, img.height * s); }
    g.restore(); g.filter = 'none';
    g.lineWidth = 16; g.strokeStyle = gris ? '#8d877b' : '#e2d6ba'; g.beginPath(); g.arc(cx, cy, R, 0, Math.PI * 2); g.stroke();
    g.lineWidth = 4; g.strokeStyle = 'rgba(20,14,8,.9)'; g.beginPath(); g.arc(cx, cy, R + 10, 0, Math.PI * 2); g.stroke();
    if (f.nombre) {
      g.font = `600 58px ${FAM}`; const w = Math.min(500, g.measureText(f.nombre).width + 60);
      g.fillStyle = 'rgba(10,8,6,.92)'; g.beginPath(); g.roundRect(cx - w / 2, 498, w, 84, 16); g.fill();
      g.lineWidth = 4; g.strokeStyle = gris ? '#8d877b' : '#e2d6ba'; g.stroke();
      g.fillStyle = gris ? '#bdb6a8' : '#f1eadb'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(f.nombre, cx, 541);
    }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
  };
  _texRetrato[clave] = { color: hazla(false), gris: hazla(true) };
  return _texRetrato[clave];
}
async function capaRetratosDlg(c) {
  const figs = [];
  for (const [i, f] of (c.figuras || []).entries()) {
    const tx = await texturasRetratoDlg(f), alto = f.alto || c.alto || 3;
    const mk = (map, orden) => { const m = new THREE.SpriteMaterial({ map, transparent: true, depthWrite: orden === 13, alphaTest: .05 });
      const sp = new THREE.Sprite(m); sp.center.set(.5, 0); sp.renderOrder = orden; sp.visible = false; scene.add(sp); return sp; };
    const a = mk(tx.color, 13), b = mk(tx.gris, 14);
    let tajo = null;
    if (f.tacha != null) {
      tajo = new THREE.Sprite(new THREE.SpriteMaterial({ map: (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 256;
        const g = cv.getContext('2d'); g.strokeStyle = '#a3180c'; g.lineCap = 'round'; g.lineWidth = 26;
        g.beginPath(); g.moveTo(40, 52); g.lineTo(216, 204); g.stroke(); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })(),
        transparent: true, depthWrite: false })); tajo.center.set(.5, 0); tajo.renderOrder = 15; tajo.visible = false; scene.add(tajo);
    }
    if (c.ancla) anclasDef[c.ancla + i] = () => a.position.clone().add(new THREE.Vector3(0, alto * 1.25, 0));
    figs.push({ f, a, b, tajo, alto });
  }
  actualizables.push(t => {
    const env = claves(c.op, t, 1);
    for (const q of figs) {
      const t0 = q.f.t0 ?? 0, t1 = q.f.t1 ?? 1e9, sal = 1 - suave((t - (t1 - .35)) / .35);
      const vis = env > .01 && t >= t0 && sal > .01;
      q.a.visible = q.b.visible = vis; if (q.tajo) q.tajo.visible = false; if (!vis) continue;
      const s = q.alto * Math.max(rebote((t - t0) / .55), .001) * (.75 + .25 * sal), pos = P(q.f.u, q.f.v, (q.f.dy ?? c.dy ?? 1.2) + Math.sin((t - t0) * 2) * .08);
      for (const sp of [q.a, q.b]) { sp.scale.set(s * .8, s, 1); sp.position.copy(pos); }
      const kg = claves(q.f.gris, t, 0);
      q.a.material.opacity = env * sal * clamp((t - t0) / .12); q.b.material.opacity = env * sal * kg; q.b.visible = kg > .01;
      if (q.tajo && t >= q.f.tacha) { const k = suave((t - q.f.tacha) / .25); q.tajo.visible = true;
        q.tajo.scale.set(s * .8 * k, s * .8 * k, 1); q.tajo.position.copy(pos).add(new THREE.Vector3(0, s * .12, 0)); q.tajo.material.opacity = env * sal; }
    }
  });
}

// ---- tes_dialogos_cambian, tomas p20-p15 (11-dic-2026): cinco animaciones nuevas (R48) que comparten dos ayudas ----
const _FAMDLG = '"Bahnschrift SemiCondensed", "Bahnschrift", "Arial Narrow", sans-serif';
function _placaDlg(texto, o = {}) {            // placa de texto oscura con aro hueso → {tex, asp}
  const cv = document.createElement('canvas'), g = cv.getContext('2d'), px = o.px || 64;
  g.font = `${o.peso || 600} ${px}px ${_FAMDLG}`;
  const w = Math.ceil(g.measureText(texto).width + px * 1.2), h = Math.ceil(px * 1.6);
  cv.width = w + 12; cv.height = h + 12;
  g.fillStyle = o.fondo || 'rgba(12,10,8,.93)'; g.beginPath(); g.roundRect(6, 6, w, h, h * .28); g.fill();
  g.lineWidth = o.borde ? 9 : 5; g.strokeStyle = o.borde || 'rgba(226,214,186,.95)'; g.stroke();
  g.font = `${o.peso || 600} ${px}px ${_FAMDLG}`; g.fillStyle = o.color || '#f1eadb'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText(texto, cv.width / 2, cv.height / 2 + px * .04);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return { tex: t, asp: cv.width / cv.height };
}
function _spriteDlg(tex, orden = 13, cx = .5, cy = 0) {
  const m = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, alphaTest: .03 });
  const s = new THREE.Sprite(m); s.center.set(cx, cy); s.renderOrder = orden; s.visible = false; s.frustumCulled = false; scene.add(s); return s;
}

// ANILLO_RAZAS (p20 «su frase cambia con tu raza; hay diez»): las N razas brotan una a una como placas en un ANILLO que gira
// despacio alrededor de un punto (Helgen), con la cara del que habla en el centro; `marcas` encienden una placa (crece, aro de
// color, las demás se apagan) mientras la voz cita la frase de esa raza.
// c: centro [u,v], radio (unidades de mundo, 7), dy (1.4), alto (1.3), items [{texto, t}], marcas [{i, t0, t1, color}],
// cara {imagen, nombre, t0, alto (4), dy}, gira (rad/s, .08), op (claves), t1.
async function capaAnilloRazas(c) {
  const [cu, cv] = c.centro || [.5, .5], R = c.radio || 7, t1 = c.t1 ?? 1e9, alto = c.alto || 1.3;
  const items = [];
  for (const it of c.items || []) {
    const a = _placaDlg(it.texto), b = _placaDlg(it.texto, { borde: '#ffd27a', color: '#fff4d6' });
    items.push({ it, a: _spriteDlg(a.tex, 13), b: _spriteDlg(b.tex, 14), asp: a.asp });
  }
  const aro = new THREE.Mesh(new THREE.RingGeometry(R - .06, R + .06, 160),
    new THREE.MeshBasicMaterial({ color: '#3a2412', transparent: true, depthWrite: false, side: THREE.DoubleSide }));
  aro.rotation.x = -Math.PI / 2; aro.renderOrder = 6; aro.visible = false; scene.add(aro);
  let cara = null;
  if (c.cara) { const tx = await texturasRetratoDlg(c.cara); cara = _spriteDlg(tx.color, 15); }
  actualizables.push(t => {
    const env = claves(c.op, t, 1) * (1 - suave((t - t1) / .45));
    const o = P(cu, cv, 0), N = items.length, rot = (t - (items[0]?.it.t ?? 0)) * (c.gira ?? .08);
    aro.visible = env > .01 && t >= (items[0]?.it.t ?? 0); aro.position.copy(o); aro.position.y += .03;
    aro.material.opacity = env * .55 * clamp((t - (items[0]?.it.t ?? 0)) / .6);
    const activas = (c.marcas || []).filter(m => t >= m.t0 && t < m.t1);
    items.forEach((q, i) => {
      const ti = q.it.t ?? 0, vis = env > .01 && t >= ti; q.a.visible = q.b.visible = vis; if (!vis) return;
      const ang = i / N * Math.PI * 2 + rot, mk = activas.find(m => m.i === i);
      const kOn = mk ? suave((t - mk.t0) / .35) : 0, dim = activas.length && !mk ? .4 : 1;
      const s = alto * Math.max(rebote((t - ti) / .5), .001) * (1 + .7 * kOn);
      const pos = new THREE.Vector3(o.x + Math.cos(ang) * R, o.y + (c.dy ?? 1.4) + kOn * 1.2, o.z + Math.sin(ang) * R * .82);
      for (const sp of [q.a, q.b]) { sp.scale.set(s * q.asp, s, 1); sp.position.copy(pos); }
      q.a.material.opacity = env * dim * clamp((t - ti) / .15); q.b.material.opacity = env * kOn; q.b.visible = kOn > .01;
    });
    if (cara) { const t0 = c.cara.t0 ?? 0, vis = env > .01 && t >= t0; cara.visible = vis;
      if (vis) { const s = (c.cara.alto || 4) * Math.max(rebote((t - t0) / .55), .001); cara.scale.set(s * .8, s, 1);
        cara.position.copy(P(cu, cv, (c.cara.dy ?? 1) + Math.sin((t - t0) * 2) * .08)); cara.material.opacity = env; } }
  });
}

// MONEDAS_DLG (p19 «lo que te dice depende de cuánto oro llevas»): una pila de monedas de oro 3D que sube con el contador,
// una RAYA roja translúcida a la altura del umbral (500) y el número encima; si la cuenta baja, las monedas de arriba saltan
// fuera. Al lado, la cara del que cuenta. c: u, v, dy (0), n (monedas a valorMax, 26), valorMax (650), umbral (500),
// cuenta (claves [[t, valor]]), radio (.9), grosor (.16), cara {imagen, nombre, du, dv, alto, t0}, t0, t1, op.
async function capaMonedasDlg(c) {
  const n = c.n || 26, vmax = c.valorMax || 650, R = c.radio || .9, H = c.grosor || .16, t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9;
  const geo = new THREE.CylinderGeometry(R, R, H * .92, 40);
  const mat = new THREE.MeshStandardMaterial({ color: '#d9aa3c', metalness: .75, roughness: .32, emissive: '#3a2604', transparent: true });
  const monedas = Array.from({ length: n }, () => { const m = new THREE.Mesh(geo, mat); m.visible = false; m.renderOrder = 9; scene.add(m); return m; });
  const kU = Math.round((c.umbral ?? 500) / vmax * n);
  const raya = new THREE.Mesh(new THREE.CylinderGeometry(R * 2.1, R * 2.1, .05, 48, 1, true),
    new THREE.MeshBasicMaterial({ color: '#c2261a', transparent: true, depthWrite: false, side: THREE.DoubleSide }));
  raya.renderOrder = 10; raya.visible = false; scene.add(raya);
  const et = _placaDlg(String(c.umbral ?? 500), { borde: '#c2261a', color: '#ffd9d0', px: 56 }), spU = _spriteDlg(et.tex, 13, 0, .5);
  const cvN = document.createElement('canvas'); cvN.width = 360; cvN.height = 130; const gN = cvN.getContext('2d');
  const texN = new THREE.CanvasTexture(cvN); texN.colorSpace = THREE.SRGBColorSpace; const spN = _spriteDlg(texN, 14);
  let ultimo = null;
  let cara = null; if (c.cara) { const tx = await texturasRetratoDlg(c.cara); cara = _spriteDlg(tx.color, 15); }
  const sem = i => { const x = Math.sin(i * 91.7) * 43758.5; return x - Math.floor(x); };
  actualizables.push(t => {
    const env = claves(c.op, t, 1) * (1 - suave((t - t1) / .4)), vis = env > .01 && t >= t0;
    const val = claves(c.cuenta, t, 0), k = val / vmax * n, base = P(c.u, c.v, c.dy ?? 0);
    monedas.forEach((m, i) => {
      const dentro = clamp(k - i), sale = clamp(i - k + 1) * (i < k + 1 ? 0 : 1);
      m.visible = vis && (dentro > .02 || (i < (c._pico || 0) && false));
      if (!m.visible) return;
      const caida = 1 - dentro;
      m.position.set(base.x + (sem(i) - .5) * .14 + caida * (sem(i + 7) - .5) * 4, base.y + H * (i + .5) + caida * 2.5, base.z + (sem(i + 3) - .5) * .14);
      m.rotation.set(caida * 2, sem(i) * 6, caida * 1.3); mat.opacity = env;
    });
    const yU = base.y + H * kU;
    raya.visible = vis; raya.position.set(base.x, yU, base.z); raya.material.opacity = env * .6 * clamp((t - t0) / .5);
    spU.visible = vis; spU.scale.set(.9 * et.asp, .9, 1); spU.position.set(base.x + R * 2.3, yU, base.z); spU.material.opacity = env;
    const txt = Math.round(val).toString();
    if (txt !== ultimo) { ultimo = txt; gN.clearRect(0, 0, 360, 130); gN.font = `700 104px ${_FAMDLG}`; gN.textAlign = 'center'; gN.textBaseline = 'middle';
      gN.lineWidth = 12; gN.strokeStyle = 'rgba(10,8,6,.95)'; gN.strokeText(txt, 180, 68); gN.fillStyle = val >= (c.umbral ?? 500) ? '#ffe08a' : '#f1eadb'; gN.fillText(txt, 180, 68); texN.needsUpdate = true; }
    spN.visible = vis; spN.scale.set(1.5 * 360 / 130, 1.5, 1); spN.position.set(base.x, base.y + H * Math.max(k, kU) + .5, base.z); spN.material.opacity = env;
    if (cara) { const tc = c.cara.t0 ?? t0, vc = vis && t >= tc; cara.visible = vc;
      if (vc) { const s = (c.cara.alto || 3.6) * Math.max(rebote((t - tc) / .55), .001); cara.scale.set(s * .8, s, 1);
        cara.position.copy(P(c.u + (c.cara.du ?? -.03), c.v + (c.cara.dv ?? 0), .6)); cara.material.opacity = env; } }
  });
}

// PASAPORTE_DLG (p18 «el vampirismo cuenta como una raza aparte»): una cédula de pergamino de pie sobre el mapa con la RAZA en
// grande y un sello verde; en `mordida` dos marcas de colmillo la perforan, la raza se tacha y un sello rojo «VAMPIRO» cae
// de golpe (la cédula da un respingo). c: u, v, dy (1), alto (4), raza, sello, t0, mordida, t1, op, titulo.
function _cedulaDlg(c, mordida) {
  const cv = document.createElement('canvas'); cv.width = 900; cv.height = 600; const g = cv.getContext('2d');
  g.fillStyle = '#e8d9b4'; g.beginPath(); g.roundRect(10, 10, 880, 580, 26); g.fill(); g.lineWidth = 10; g.strokeStyle = '#3b2814'; g.stroke();
  g.lineWidth = 3; g.strokeRect(36, 36, 828, 528);
  g.fillStyle = '#3b2814'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = `700 52px ${_FAMDLG}`; g.fillText(c.titulo || 'CÉDULA DE SKYRIM', 450, 98);
  g.font = `500 40px ${_FAMDLG}`; g.fillText('RAZA', 450, 190);
  g.font = `800 132px ${_FAMDLG}`; g.fillStyle = mordida ? '#6f5a3e' : '#1d2e1a'; g.fillText(c.raza || 'NÓRDICO', 450, 300);
  if (!mordida) { g.save(); g.translate(720, 470); g.rotate(-.2); g.lineWidth = 9; g.strokeStyle = '#2f6b2a'; g.fillStyle = '#2f6b2a';
    g.beginPath(); g.arc(0, 0, 82, 0, 7); g.stroke(); g.font = `700 34px ${_FAMDLG}`; g.fillText('SKYRIM', 0, -12); g.fillText('✔', 0, 30); g.restore(); }
  else {
    g.lineWidth = 16; g.strokeStyle = '#a3180c'; g.lineCap = 'round'; g.beginPath(); g.moveTo(150, 306); g.lineTo(750, 296); g.stroke();
    g.save(); g.translate(460, 470); g.rotate(-.12); g.lineWidth = 12; g.strokeStyle = '#b01c10'; g.fillStyle = '#b01c10';
    g.strokeRect(-230, -62, 460, 124); g.font = `800 92px ${_FAMDLG}`; g.fillText(c.sello || 'VAMPIRO', 0, 6); g.restore();
    for (const x of [120, 196]) { g.fillStyle = '#5a0904'; g.beginPath(); g.ellipse(x, 140, 15, 22, 0, 0, 7); g.fill();
      g.strokeStyle = 'rgba(120,10,6,.7)'; g.lineWidth = 6; g.beginPath(); g.moveTo(x, 160); g.lineTo(x + 3, 205); g.stroke(); }
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function capaPasaporteDlg(c) {
  const a = _spriteDlg(_cedulaDlg(c, false), 13), b = _spriteDlg(_cedulaDlg(c, true), 14);
  const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, tm = c.mordida ?? 1e9, alto = c.alto || 4;
  actualizables.push(t => {
    const env = claves(c.op, t, 1) * (1 - suave((t - t1) / .4)), vis = env > .01 && t >= t0;
    a.visible = b.visible = vis; if (!vis) return;
    const km = clamp((t - tm) / .12), golpe = t >= tm ? Math.exp(-(t - tm) * 7) * Math.sin((t - tm) * 40) * .08 : 0;
    const s = alto * Math.max(rebote((t - t0) / .55), .001) * (1 + golpe);
    for (const sp of [a, b]) { sp.scale.set(s * 1.5, s, 1); sp.position.copy(P(c.u, c.v, (c.dy ?? 1) + Math.sin((t - t0) * 1.7) * .06)); sp.material.rotation = golpe * .6; }
    a.material.opacity = env * (1 - km * .999); b.material.opacity = env * km; b.visible = km > .001;
  });
}

// CIRCULO_LOBO (p17 «el Círculo son hombres lobo»): las caras del Círculo entran una a una sobre un ANILLO de piedra que sube
// alrededor de Jorrvaskr; `cura` (t) pone a cada una una placa verde «CURA»; `garra` (t) le cruza tres zarpazos rojos y la
// agranda (la que no quiere curarse); `lunas` (t) hace salir Masser y Secunda al fondo. c: u, v, radio (3.2), dy (.9),
// alto (3.4), figuras [{imagen, nombre, t0, cura?, garra?}], lunas (t), lunaPos [du, dv, alto] ([0, -.07, 9]), t1, op.
async function capaCirculoLobo(c) {
  const R = c.radio || 3.2, t1 = c.t1 ?? 1e9;
  const anillo = new THREE.Mesh(new THREE.TorusGeometry(R, .22, 12, 96), new THREE.MeshStandardMaterial({ color: '#6c665c', roughness: .9, transparent: true }));
  anillo.rotation.x = -Math.PI / 2; anillo.visible = false; scene.add(anillo);
  const figs = [];
  const cura = _placaDlg('CURA', { borde: '#5fbf5a', color: '#dff7d8', px: 54 });
  const garra = (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g = cv.getContext('2d');
    g.strokeStyle = '#b3170b'; g.lineCap = 'round'; g.lineWidth = 18;
    for (const d of [-60, 0, 60]) { g.beginPath(); g.moveTo(70 + d, 30); g.quadraticCurveTo(128 + d, 128, 150 + d, 226); g.stroke(); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  for (const f of c.figuras || []) {
    const tx = await texturasRetratoDlg(f);
    figs.push({ f, sp: _spriteDlg(tx.color, 13), cu: f.cura != null ? _spriteDlg(cura.tex, 14, .5, 1) : null, ga: f.garra != null ? _spriteDlg(garra, 15) : null });
  }
  const luna = (col, r) => { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g = cv.getContext('2d');
    const gr = g.createRadialGradient(128, 128, 20, 128, 128, 128); gr.addColorStop(0, col); gr.addColorStop(.62, col); gr.addColorStop(.7, 'rgba(255,240,220,.35)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 256, 256); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return { sp: _spriteDlg(t, 3, .5, .5), r }; };
  const lunas = [luna('#d9654a', 5.5), luna('#e9e4ee', 2.6)];
  const t00 = Math.min(...figs.map(q => q.f.t0 ?? 0));
  actualizables.push(t => {
    const env = claves(c.op, t, 1) * (1 - suave((t - t1) / .45)), o = P(c.u, c.v, 0), vis0 = env > .01 && t >= t00 - .3;
    anillo.visible = vis0; anillo.position.set(o.x, o.y + .25 * suave((t - t00 + .3) / .8) - .1, o.z); anillo.material.opacity = env;
    figs.forEach((q, i) => {
      const t0 = q.f.t0 ?? 0, vis = env > .01 && t >= t0; q.sp.visible = vis; if (q.cu) q.cu.visible = false; if (q.ga) q.ga.visible = false; if (!vis) return;
      const ang = i / figs.length * Math.PI * 2 - Math.PI / 2 + (t - t00) * .05;
      const kg = q.f.garra != null ? suave((t - q.f.garra) / .3) : 0;
      const s = (q.f.alto || c.alto || 3.4) * Math.max(rebote((t - t0) / .55), .001) * (1 + .35 * kg);
      const pos = new THREE.Vector3(o.x + Math.cos(ang) * R, o.y + (c.dy ?? .9) + Math.sin((t - t0) * 2) * .08, o.z + Math.sin(ang) * R * .85);
      q.sp.scale.set(s * .8, s, 1); q.sp.position.copy(pos); q.sp.material.opacity = env;
      if (q.cu && t >= q.f.cura) { const k = rebote((t - q.f.cura) / .45); q.cu.visible = true; q.cu.scale.set(.85 * cura.asp * k, .85 * k, 1);
        q.cu.position.copy(pos).add(new THREE.Vector3(0, -.05, 0)); q.cu.material.opacity = env; }
      if (q.ga && kg > .01) { q.ga.visible = true; q.ga.scale.set(s * .7 * kg, s * .7 * kg, 1); q.ga.position.copy(pos).add(new THREE.Vector3(0, s * .18, 0)); q.ga.material.opacity = env; }
    });
    const [du, dv, al] = c.lunaPos || [0, -.07, 9];
    lunas.forEach((l, i) => { const tl = (c.lunas ?? 1e9) + i * .5, k = suave((t - tl) / 1.4); l.sp.visible = env > .01 && k > .01;
      if (!l.sp.visible) return; l.sp.scale.set(l.r, l.r, 1);
      l.sp.position.copy(P(c.u + du + i * .045, c.v + dv - i * .01, al * (.55 + .45 * k) + i * 1.8)); l.sp.material.opacity = env * k; });
  });
}

// CARA_CITA (p16, p15: el que habla deja su frase escrita): medallón con la cara que entra de pie y, debajo, una cinta oscura
// donde la cita se ESCRIBE letra a letra (máquina de escribir) mientras la voz la dice; el medallón late en cada palabra.
// c: u, v, imagen, nombre, cita, t0, tc (empieza a escribir), vel (letras/s, 16), t1, alto (3.6), dy (1.2), ancho (letras por
// línea, 30), op.
async function capaCaraCita(c) {
  const tx = await texturasRetratoDlg(c), sp = _spriteDlg(tx.color, 13);
  const cv = document.createElement('canvas'); cv.width = 1100; cv.height = 300; const g = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; const cinta = _spriteDlg(tex, 14, .5, 1);
  const palabras = (c.cita || '').split(' '), lineas = []; let lin = '';
  for (const w of palabras) { if ((lin + ' ' + w).trim().length > (c.ancho || 30) && lin) { lineas.push(lin); lin = w; } else lin = (lin + ' ' + w).trim(); }
  if (lin) lineas.push(lin);
  const total = lineas.join('\n'); let ultimo = -1;
  const t0 = c.t0 ?? 0, tc = c.tc ?? t0 + .6, t1 = c.t1 ?? 1e9, vel = c.vel || 16;
  actualizables.push(t => {
    const env = claves(c.op, t, 1) * (1 - suave((t - t1) / .4)), vis = env > .01 && t >= t0;
    sp.visible = cinta.visible = vis; if (!vis) return;
    const nL = clamp(Math.floor((t - tc) * vel), 0, total.length), late = nL < total.length && nL > 0 && total[nL - 1] === ' ' ? .04 : 0;
    const s = (c.alto || 3.6) * Math.max(rebote((t - t0) / .55), .001) * (1 + late);
    const pos = P(c.u, c.v, (c.dy ?? 1.2) + Math.sin((t - t0) * 2) * .07);
    sp.scale.set(s * .8, s, 1); sp.position.copy(pos); sp.material.opacity = env;
    if (nL !== ultimo) { ultimo = nL; g.clearRect(0, 0, 1100, 300);
      const vis2 = total.slice(0, nL).split('\n'), nlin = lineas.length, h = 40 + nlin * 74;
      g.fillStyle = 'rgba(12,10,8,.93)'; g.beginPath(); g.roundRect(6, 6, 1088, h, 26); g.fill(); g.lineWidth = 5; g.strokeStyle = 'rgba(226,214,186,.95)'; g.stroke();
      g.font = `italic 600 60px ${_FAMDLG}`; g.fillStyle = '#f1eadb'; g.textAlign = 'left'; g.textBaseline = 'middle';
      vis2.forEach((l, i) => g.fillText((i === 0 ? '«' : '') + l + (nL >= total.length && i === vis2.length - 1 ? '»' : ''), 36, 6 + 20 + 37 + i * 74));
      tex.needsUpdate = true; }
    const cs = s * .62; cinta.scale.set(cs * 1100 / 300, cs, 1); cinta.position.copy(pos); cinta.material.opacity = env * clamp((t - tc + .2) / .25);
  });
}

// ======================================================================= MINECRAFT (13-dic-2026, demo videos/_atlas_minecraft)
// Kit Atlas en VOXEL con material DEL JUEGO (estilo_atlas3d §11). Todo en coordenadas de BLOQUE (x este, y arriba, z sur);
// la capa «voxel» fija dónde cae el bloque (0, 0, 0) en el mundo (por defecto, el rincón del mapa lleno que pinta
// nucleo/atlas3d/minecraft/mapa.py) y las demás capas MC la usan (MCW). Texturas siempre «nearest» (pixel del juego).
//   voxel       malla de nucleo/atlas3d/minecraft/bloques.py: sube del papel por grupos, «pop» bloque a bloque, cráter
//               (la animación va en la GPU: atributos aT/aH/aC). c.datos = json; c.hunde = t en que vuelve al papel.
//   ente_mc     criatura con el modelo de cajas del juego (creeper, cerdo, «cerdo de pie» = el modelo fallido) y su
//               textura: camina, mira, mecha (se hincha y parpadea), morfo cerdo→creeper con disolución por texel.
//   item_mc     objeto del juego extruido de su PNG de 16 px (como se ve en la mano o tirado en el suelo).
//   particulas_mc  explosión (explosion_0-15), humo (generic_7→0), llamas de antorcha, hojas que caen, brillo,
//               trozos de bloque y bloques que salen volando (con su textura) y quedan como objetos tirados.
//   cielo_mc    sol cuadrado y nubes del juego.   calco_mc  plano con otra textura sobre el mapa (el mapa «después»).
//   temblor_mc  sacudida de cámara (posCamara, después de camaraEn).
const posCamara = [];
const MCW = {};
const MC_TEX = '/videos/_kit_atlas3d/modelos_mc/textures/';
const _mcTexCache = {};
async function texMC(url, mip = false) {
  const k = url + mip; if (_mcTexCache[k]) return _mcTexCache[k];
  const t = await new THREE.TextureLoader().loadAsync(url);
  t.colorSpace = THREE.SRGBColorSpace; t.magFilter = THREE.NearestFilter;
  t.minFilter = mip ? THREE.LinearMipmapLinearFilter : THREE.NearestFilter; t.generateMipmaps = mip; t.anisotropy = mip ? 8 : 1;
  _mcTexCache[k] = t; return t;
}
function BW(w, x, y, z) { return new THREE.Vector3(w.X0 + x * w.b, w.Y0 + y * w.b, w.Z0 + z * w.b); }
function alturaMC(w, x, z, despues = false) {   // superficie (y del primer bloque libre) en la columna
  const A = despues && w.J && w.J.alturas_despues ? w.J.alturas_despues : w.alturas; if (!A) return 0;
  const i = Math.min(Math.max(Math.floor(x), 0), w.N - 1), j = Math.min(Math.max(Math.floor(z), 0), w.N - 1);
  return A[j * w.N + i];
}
const MC_PARS = `
attribute vec4 aT; attribute vec2 aH; attribute vec3 aC;
uniform float uT, uDR, uDP, uHr, uSink, uSinkK, uRise0;
float mcRebote(float x) { x = clamp(x, 0., 1.); return x >= 1. ? 1. : 1. - cos(x * 4.712389) * exp(-x * 4.5) * (1. - x); }
float mcBack(float x) { x = clamp(x, 0., 1.); float s = 1.9; return 1. + (s + 1.) * pow(x - 1., 3.) + s * pow(x - 1., 2.); }`;
const MC_VERT = `
{
  float t = uT; bool muere = false;
  float s = clamp((t - aT.x) / uDR, 0., 1.);
  float off = -(1. - mcRebote(s)) * uHr;
  if (s <= 0.) muere = true;
  float tS = uSink + (aT.x - uRise0) * uSinkK;
  float k = clamp((t - tS) / uDR, 0., 1.); off -= k * k * (3. - 2. * k) * uHr; if (k >= 1.) muere = true;
  if (aT.y > -1e8) { float p = clamp((t - aT.y) / uDP, 0., 1.); if (p <= 0.) muere = true; transformed = aC + (transformed - aC) * mcBack(p); }
  if (t >= aT.z) muere = true;
  if (t >= aH.x && t < aH.y) muere = true;
  transformed.y += off;
  if (muere) transformed = vec3(0., -1e4, 0.);
}`;
function inyectaMC(mat, U) {
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + MC_PARS)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n' + MC_VERT);
  };
  mat.customProgramCacheKey = () => 'mcvoxel';
}
async function capaVoxel(c) {
  const J = await (await fetch(c.datos)).json();
  const base = c.datos.slice(0, c.datos.lastIndexOf('/') + 1);
  const buf = await (await fetch(base + J.bin)).arrayBuffer();
  const atlas = await texMC(base + J.atlas, true);
  const m = J.mapa || {};
  const b = c.bloque ?? m.bloque ?? 1;
  const w = { b, X0: c.origen ? c.origen[0] : (m.u0 - .5) * MAPA, Y0: c.origen ? c.origen[1] : (c.y0 ?? .002),
              Z0: c.origen ? c.origen[2] : (m.v0 - .5) * D, J, N: J.n || 128, alturas: J.alturas, atlasTex: atlas, cel: J.celda,
              tiles: J.tiles, base };
  MCW[c.id || 'zona'] = w;
  const U = { uT: { value: 0 }, uDR: { value: J.DR }, uDP: { value: J.DP }, uHr: { value: c.hondo ?? 18 },
              uSink: { value: c.hunde ?? 1e9 }, uSinkK: { value: c.hundeK ?? .35 }, uRise0: { value: c.sube0 ?? 0 } };
  const raiz = new THREE.Group(); raiz.position.set(w.X0, w.Y0, w.Z0); raiz.scale.setScalar(b); scene.add(raiz);
  for (const [clase, d] of Object.entries(J.mallas)) {
    const g = new THREE.BufferGeometry();
    const F = k => new Float32Array(buf, d[k][0], d[k][1]);
    g.setAttribute('position', new THREE.BufferAttribute(F('pos'), 3));
    g.setAttribute('normal', new THREE.BufferAttribute(F('nor'), 3));
    g.setAttribute('uv', new THREE.BufferAttribute(F('uv'), 2));
    const col = F('col'); for (let i = 0; i < col.length; i++) col[i] = Math.pow(col[i], 2.2);   // tinte y sombra del juego (sRGB) → lineal
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
    g.setAttribute('aT', new THREE.BufferAttribute(F('t'), 4));
    g.setAttribute('aH', new THREE.BufferAttribute(F('h'), 2));
    g.setAttribute('aC', new THREE.BufferAttribute(F('c'), 3));
    g.setIndex(new THREE.BufferAttribute(new Uint32Array(buf, d.idx[0], d.idx[1]), 1));
    const agua = clase === 'agua';
    // el agua del juego casi no recibe sombra de cara: sin luz (Basic) se ve el azul del bioma como en el juego
    const mat = new (agua ? THREE.MeshBasicMaterial : THREE.MeshLambertMaterial)({ map: atlas, vertexColors: true,
      alphaTest: agua ? 0 : .5, transparent: agua, opacity: agua ? .9 : 1, depthWrite: !agua,
      side: clase === 'planta' ? THREE.DoubleSide : THREE.FrontSide });
    inyectaMC(mat, U);
    const malla = new THREE.Mesh(g, mat); malla.frustumCulled = false; malla.castShadow = !agua; malla.receiveShadow = true;
    if (!agua) {
      const dm = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: atlas, alphaTest: .5,
        side: clase === 'planta' ? THREE.DoubleSide : THREE.FrontSide });
      inyectaMC(dm, U); dm.customProgramCacheKey = () => 'mcvoxeldepth'; malla.customDepthMaterial = dm;
    }
    if (agua) malla.renderOrder = 5;
    raiz.add(malla);
  }
  actualizables.push(t => { U.uT.value = t; raiz.visible = claves(c.op, t, 1) > .01; });
}

// ---------------------------------------------------------------- criaturas (modelo de cajas del juego)
// caja con el UV del juego (texOffs u, v; w, h, d en píxeles); frente = +z, derecha de la criatura = -x
function cajaMC(w, h, d, u, v, tw, th, ox = 0, oy = 0, oz = 0) {
  const g = new THREE.BoxGeometry(w, h, d);
  const R = [[u + d + w, v + d, d, h], [u, v + d, d, h], [u + d, v, w, d], [u + d + w, v, w, d], [u + d, v + d, w, h], [u + 2 * d + w, v + d, w, h]];
  const uv = g.attributes.uv;
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) {
    const i = f * 4 + k, [rx, ry, rw, rh] = R[f];
    uv.setXY(i, (rx + uv.getX(i) * rw) / tw, 1 - (ry + (1 - uv.getY(i)) * rh) / th);
  }
  g.translate(ox, oy, oz);
  return g;
}
// definiciones en píxeles del MUNDO (y hacia arriba desde los pies, frente +z), traducidas de los modelos de Java
const MODELOS_MC = {
  creeper: { tex: 'entity/creeper/creeper.png', tw: 64, th: 32, partes: [
    { id: 'cabeza', piv: [0, 18, 0], caja: [8, 8, 8, 0, 0, 0, 4, 0] },
    { id: 'cuerpo', piv: [0, 12, 0], caja: [8, 12, 4, 16, 16, 0, 0, 0] },
    { id: 'p0', piv: [-2, 6, -4], caja: [4, 6, 4, 0, 16, 0, -3, 0], pierna: 0 },
    { id: 'p1', piv: [2, 6, -4], caja: [4, 6, 4, 0, 16, 0, -3, 0], pierna: 1 },
    { id: 'p2', piv: [-2, 6, 4], caja: [4, 6, 4, 0, 16, 0, -3, 0], pierna: 1 },
    { id: 'p3', piv: [2, 6, 4], caja: [4, 6, 4, 0, 16, 0, -3, 0], pierna: 0 }] },
  cerdo: { tex: 'entity/pig/temperate_pig.png', tw: 64, th: 64, partes: [
    { id: 'cabeza', piv: [0, 12, 6], caja: [8, 8, 8, 0, 0, 0, 0, 4] },
    { id: 'hocico', padre: 'cabeza', piv: [0, 0, 0], caja: [4, 3, 1, 16, 16, 0, -1.5, 8.5] },
    { id: 'cuerpo', piv: [0, 13, -2], caja: [10, 16, 8, 28, 8, 0, 2, 3], rx: Math.PI / 2 },
    { id: 'p0', piv: [-3, 6, -7], caja: [4, 6, 4, 0, 16, 0, -3, 0], pierna: 0 },
    { id: 'p1', piv: [3, 6, -7], caja: [4, 6, 4, 0, 16, 0, -3, 0], pierna: 1 },
    { id: 'p2', piv: [-3, 6, 5], caja: [4, 6, 4, 0, 16, 0, -3, 0], pierna: 1 },
    { id: 'p3', piv: [3, 6, 5], caja: [4, 6, 4, 0, 16, 0, -3, 0], pierna: 0 }] },
};
async function modeloMC(nombre, matExtra = {}) {
  const M = MODELOS_MC[nombre];
  const tex = await texMC(MC_TEX + M.tex);
  const mat = new THREE.MeshLambertMaterial({ map: tex, alphaTest: .1, ...matExtra });
  const raiz = new THREE.Group(), partes = {};
  for (const p of M.partes) {
    const [w, h, d, u, v, ox, oy, oz] = p.caja;
    const g = new THREE.Group(); g.position.set(...p.piv);
    const m = new THREE.Mesh(cajaMC(w, h, d, u, v, M.tw, M.th, ox, oy, oz), mat); m.castShadow = true; m.receiveShadow = true;
    g.add(m); if (p.rx) g.rotation.x = p.rx;
    (p.padre ? partes[p.padre] : raiz).add(g); partes[p.id] = g; g.userData = { ...p, base: g.position.clone() };
  }
  return { raiz, partes, mat, tex };
}
function sombraBlob(tam) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(tam, tam), new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, opacity: .55 }));
  texMC(MC_TEX + 'misc/shadow.png').then(t => { m.material.map = t; m.material.needsUpdate = true; });
  m.rotation.x = -Math.PI / 2; m.renderOrder = 2; return m;
}
// disolución por TEXEL (el pixel del juego): uDis 0→1; `entra` = la que aparece (las dos van en el mismo morfo)
function disolverMC(mat, U, entra, tw, th) {
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uDis, uBlanco;')
      .replace('#include <map_fragment>', `#include <map_fragment>
        { vec2 tx = floor(vMapUv * vec2(${tw}., ${th}.)); float n = fract(sin(dot(tx, vec2(12.9898, 78.233))) * 43758.5453);
          ${entra ? 'if (n >= uDis) discard;' : 'if (n < uDis) discard;'}
          float borde = ${entra ? 'step(uDis - .08, n)' : 'step(n, uDis + .08)'} * step(.001, uDis) * step(uDis, .999);
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.55, 1., .45), borde * .8);
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(1.), uBlanco); }`);
  };
  mat.customProgramCacheKey = () => 'mcdis' + (entra ? 1 : 0) + tw;
}
function camino(k, t) {                 // [[t, x, z], ...] → [x, z, rumbo (rad, 0 = +z), velocidad (bloques/s)]
  if (!k || !k.length) return null;
  if (t <= k[0][0]) return [k[0][1], k[0][2], null, 0];
  for (let i = 0; i < k.length - 1; i++) {
    const [ta, xa, za] = k[i], [tb, xb, zb] = k[i + 1];
    if (t <= tb) { const s = (t - ta) / Math.max(tb - ta, 1e-6), e = suave(s);
      const dx = xb - xa, dz = zb - za, L = Math.hypot(dx, dz);
      const vel = L / Math.max(tb - ta, 1e-6) * 6 * s * (1 - s);
      return [xa + dx * e, za + dz * e, L > 1e-4 ? Math.atan2(dx, dz) : null, L > 0 ? vel : 0]; }
  }
  const u = k[k.length - 1]; return [u[1], u[2], null, 0];
}
// ente_mc: modelo 'creeper' | 'cerdo' | 'morfo' (cerdo → de pie → creeper). camina [[t, x, z]], rumbo (grados, 0 = sur/+z),
// mira: {t0, t1, xyz?: 'camara'} (la cabeza sigue a la cámara), mecha: [t0, t1] (se hincha y parpadea; en t1 desaparece),
// morfo: {pie: [t0, t1] (el cuerpo gira de tumbado a de pie), dis: [t0, t1] (disolución al creeper)}, t0/t1, ancla.
async function capaEnteMC(c) {
  const w = MCW[c.mundo || 'zona'] || { b: c.bloque || 1, X0: 0, Y0: 0, Z0: 0 };
  const esc = w.b / 16 * (c.escala || 1);
  const grupo = new THREE.Group(); scene.add(grupo);
  const morfo = c.modelo === 'morfo';
  const A = await modeloMC(morfo ? 'cerdo' : c.modelo);
  A.raiz.scale.setScalar(esc); grupo.add(A.raiz);
  let B = null;
  const U = { uDis: { value: 0 }, uBlanco: { value: 0 } }, UB = { uDis: { value: 0 }, uBlanco: { value: 0 } };
  if (morfo) {
    B = await modeloMC('creeper'); B.raiz.scale.setScalar(esc); grupo.add(B.raiz);
    disolverMC(A.mat, U, false, 64, 64); disolverMC(B.mat, UB, true, 64, 32);
  } else disolverMC(A.mat, UB, true, MODELOS_MC[c.modelo].tw, MODELOS_MC[c.modelo].th);
  const blob = sombraBlob(14 * esc); grupo.add(blob);
  let rumbo = (c.rumbo || 0) * Math.PI / 180, fase = 0, ultT = null, pos = new THREE.Vector3();
  const altoCab = morfo ? 28 : (c.modelo === 'creeper' ? 22 : 12);
  if (c.ancla) anclasDef[c.ancla] = () => grupo.visible ? grupo.position.clone().add(new THREE.Vector3(0, altoCab * esc * 1.25, 0)) : null;
  if (c.anclaPies) anclasDef[c.anclaPies] = () => grupo.visible ? grupo.position.clone() : null;
  const pata = (P, k, amp) => { for (const id of ['p0', 'p1', 'p2', 'p3']) { const g = P.partes[id]; if (g) g.rotation.x = (g.userData.pierna ? 1 : -1) * Math.sin(k) * amp; } };
  actualizables.push(t => {
    const vis = t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9);
    grupo.visible = vis; if (!vis) return;
    const cp = camino(c.camina, t) || [c.x, c.z, null, 0];
    const dt = ultT === null ? 0 : Math.max(0, Math.min(t - ultT, .1)); ultT = t;
    // gira hacia donde camina en ~0,3 s (sin salto); `giraDesde` = cuándo empieza a voltear antes de caminar
    let objetivoR = cp[2];
    if (objetivoR === null && c.camina && c.giraDesde !== undefined && t >= c.giraDesde && t <= c.camina[0][0]) {
      const [, xa, za] = c.camina[0], [, xb, zb] = c.camina[1]; objetivoR = Math.atan2(xb - xa, zb - za); }
    if (objetivoR !== null) { const d = Math.atan2(Math.sin(objetivoR - rumbo), Math.cos(objetivoR - rumbo));
      rumbo += ultT !== null && dt > 0 ? d * Math.min(1, dt * 9) : d; }
    fase += cp[3] * dt * 2.6;
    const y = c.y ?? alturaMC(w, cp[0], cp[1]);
    // aparece con «pop» (como un bloque) si trae `aparece`
    const ap = c.aparece !== undefined ? rebote((t - c.aparece) / .35) : 1;
    grupo.position.copy(BW(w, cp[0], y, cp[1])); grupo.rotation.y = rumbo; grupo.scale.setScalar(Math.max(ap, .0001));
    blob.position.y = .02 * w.b;
    const amp = Math.min(cp[3] / 1.5, 1) * .9;
    pata(A, fase, amp); if (B) pata(B, fase, amp);
    // la cabeza mira a la cámara (la IA del modelo «miraba al jugador»)
    if (c.mira && t >= c.mira[0] && t <= c.mira[1]) {
      for (const P of [A, B]) { if (!P) continue; const cab = P.partes.cabeza; if (!cab) continue;
        const l = cab.getWorldPosition(new THREE.Vector3()); camaraAhora(t);
        const d = camera.position.clone().sub(l); const yaw = Math.atan2(d.x, d.z) - rumbo;
        const yy = Math.atan2(Math.sin(yaw), Math.cos(yaw));
        const k = suave((t - c.mira[0]) / .5) * (1 - suave((t - c.mira[1] + .5) / .5));
        cab.rotation.y = clamp(yy, -1.1, 1.1) * k; cab.rotation.x = -clamp(Math.atan2(d.y, Math.hypot(d.x, d.z)), -.6, .6) * k; }
    }
    // morfo: el cuerpo del cerdo gira de tumbado (π/2) a de pie (0); la cabeza sube encima; las patas se juntan debajo
    if (morfo) {
      const m = c.morfo, s = suave5((t - m.pie[0]) / (m.pie[1] - m.pie[0]));
      const P = A.partes;
      P.cuerpo.rotation.x = Math.PI / 2 * (1 - s);
      P.cuerpo.position.set(0, 13 - s, -2);                       // de pie: el cuerpo va de 6 a 22, sobre las patas
      P.cabeza.position.set(0, 12 + 14 * s, 6 - 9 * s);           // la cabeza termina encima del cuerpo
      for (const [id, z0, z1] of [['p0', -7, -1], ['p1', -7, -1], ['p2', 5, 3], ['p3', 5, 3]]) P[id].position.z = z0 + (z1 - z0) * s;
      const dsk = clamp((t - m.dis[0]) / (m.dis[1] - m.dis[0]));
      U.uDis.value = dsk; UB.uDis.value = dsk; B.raiz.visible = dsk > 0; A.raiz.visible = dsk < 1;
    } else UB.uDis.value = 1;
    // mecha (Java): progreso f; escala (1 + f⁴·0,4)·g en x/z y (1 + f⁴·0,1)/g en y, g = 1 + sin(100 f)·f·0,01;
    // destello blanco: con int(f·10) par no hay; si no, clamp(f, .5, 1)
    let sx = 1, sy = 1, blanco = 0;
    if (c.mecha && t >= c.mecha[0]) {
      let f = clamp((t - c.mecha[0]) / (c.mecha[1] - c.mecha[0]));
      const g = 1 + Math.sin(f * 100) * f * .01; const f4 = f * f * f * f;
      sx = (1 + f4 * .4) * g; sy = (1 + f4 * .1) / g;
      blanco = (Math.floor(f * 10) % 2 === 0) ? 0 : clamp(f, .5, 1) * .7;
    }
    const R = B || A; R.raiz.scale.set(esc * sx, esc * sy, esc * sx);
    (B ? UB : UB).uBlanco.value = blanco;
  });
}

// ---------------------------------------------------------------- objetos extruidos (16 px → cubitos de 1/16)
async function geoItemMC(url) {
  const im = await cargarImg(url);
  const cv = document.createElement('canvas'); cv.width = im.width; cv.height = im.height;
  const g = cv.getContext('2d'); g.drawImage(im, 0, 0); const px = g.getImageData(0, 0, im.width, im.height).data;
  const N = im.width, pos = [], nor = [], col = [];
  const op = (x, y) => x >= 0 && y >= 0 && x < N && y < N && px[(y * N + x) * 4 + 3] > 20;
  const cc = new THREE.Color();
  const quad = (a, b2, c2, d2, n, k) => { for (const p of [a, b2, c2, a, c2, d2]) { pos.push(...p); nor.push(...n); col.push(cc.r * k, cc.g * k, cc.b * k); } };
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    if (!op(x, y)) continue;
    const i = (y * N + x) * 4; cc.setRGB(px[i] / 255, px[i + 1] / 255, px[i + 2] / 255, THREE.SRGBColorSpace);
    const x0 = x / N - .5, x1 = (x + 1) / N - .5, y0 = .5 - (y + 1) / N, y1 = .5 - y / N, z0 = -.5 / N, z1 = .5 / N;
    quad([x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], [0, 0, 1], 1);
    quad([x1, y0, z0], [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [0, 0, -1], .8);
    if (!op(x - 1, y)) quad([x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0], [-1, 0, 0], .7);
    if (!op(x + 1, y)) quad([x1, y0, z1], [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [1, 0, 0], .7);
    if (!op(x, y - 1)) quad([x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0], [0, 1, 0], .9);
    if (!op(x, y + 1)) quad([x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], [0, -1, 0], .6);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  return geo;
}
// item_mc: png (relativo a textures/), en [x, y, z] de bloque (o xyz del mundo), tam (bloques), giro [rx, ry, rz] grados,
// flota (como tirado: gira y sube y baja), aparece (t, pop), op (claves)
async function capaItemMC(c) {
  const w = MCW[c.mundo || 'zona'];
  const m = new THREE.Mesh(await geoItemMC(MC_TEX + c.png), new THREE.MeshLambertMaterial({ vertexColors: true }));
  m.castShadow = true; m.receiveShadow = true;
  const g = new THREE.Group(); g.add(m); scene.add(g);
  const tam = (c.tam || 1) * (w ? w.b : 1);
  const [rx, ry, rz] = (c.giro || [0, 0, 0]).map(a => a * Math.PI / 180);
  actualizables.push(t => {
    const op = claves(c.op, t, 1); g.visible = op > .01; if (!g.visible) return;
    const p = c.xyz ? new THREE.Vector3(...c.xyz) : BW(w, ...c.en);
    const ap = c.aparece !== undefined ? rebote((t - c.aparece) / .35) : 1;
    if (c.flota) { p.y += (Math.sin(t * 2.2 + (c.fase || 0)) * .08 + .12) * tam; }
    g.position.copy(p); g.scale.setScalar(Math.max(tam * ap, 1e-4));
    g.rotation.set(rx, ry + (c.flota ? t * 1.2 + (c.fase || 0) : 0), rz);
  });
}

// ---------------------------------------------------------------- partículas del juego (Points con atlas de cuadros)
const MC_PART = { explosion: [...Array(16).keys()].map(i => `particle/explosion_${i}.png`),
  humo: [...Array(8).keys()].map(i => `particle/generic_${7 - i}.png`), llama: ['particle/flame.png'],
  hoja: [...Array(12).keys()].map(i => `particle/leaf_${i}.png`), brillo: [...Array(8).keys()].map(i => `particle/glitter_${i}.png`),
  luciernaga: ['particle/firefly.png'] };
async function atlasParticulas() {
  if (MCW._part) return MCW._part;
  const lista = Object.values(MC_PART).flat(), CEL = 32, COLS = 16;
  const cv = document.createElement('canvas'); cv.width = CEL * COLS; cv.height = CEL * Math.ceil(lista.length / COLS);
  const g = cv.getContext('2d'); g.imageSmoothingEnabled = false;
  const idx = {};
  for (let i = 0; i < lista.length; i++) {
    const im = await cargarImg(MC_TEX + lista[i]); const k = Math.floor(CEL / im.width) * im.width;
    g.drawImage(im, (i % COLS) * CEL + (CEL - k) / 2, Math.floor(i / COLS) * CEL + (CEL - k) / 2, k, k); idx[lista[i]] = i;
  }
  const tex = new THREE.CanvasTexture(cv); tex.magFilter = THREE.NearestFilter; tex.minFilter = THREE.NearestFilter;
  tex.generateMipmaps = false; tex.colorSpace = THREE.SRGBColorSpace;
  MCW._part = { tex, idx, cols: COLS, filas: Math.ceil(lista.length / COLS) };
  return MCW._part;
}
// cada partícula: t0, vida, p0 (mundo), v (mundo/s), g (gravedad), arrastre, tam0, tam1, cuadros (lista), color, alfa
function capaParticulasMC_(c, A, lista, aditivo) {
  const n = lista.length;
  const geo = new THREE.BufferGeometry();
  const P = new Float32Array(n * 3), S = new Float32Array(n), F = new Float32Array(n), AL = new Float32Array(n), CO = new Float32Array(n * 3);
  geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('aTam', new THREE.BufferAttribute(S, 1));
  geo.setAttribute('aCuadro', new THREE.BufferAttribute(F, 1)); geo.setAttribute('aAlfa', new THREE.BufferAttribute(AL, 1));
  geo.setAttribute('aColor', new THREE.BufferAttribute(CO, 3));
  const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: aditivo ? THREE.AdditiveBlending : THREE.NormalBlending,
    uniforms: { uTex: { value: A.tex }, uCols: { value: A.cols }, uFilas: { value: A.filas }, uEsc: { value: H / 2 / Math.tan(17.5 * Math.PI / 180) } },
    vertexShader: `attribute float aTam, aCuadro, aAlfa; attribute vec3 aColor; uniform float uEsc; varying float vC, vA; varying vec3 vCol;
      void main() { vec4 mv = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * mv;
        gl_PointSize = aAlfa > 0. ? aTam * uEsc / max(-mv.z, .01) : 0.; vC = aCuadro; vA = aAlfa; vCol = aColor; }`,
    fragmentShader: `uniform sampler2D uTex; uniform float uCols, uFilas; varying float vC, vA; varying vec3 vCol;
      void main() { vec2 q = vec2(gl_PointCoord.x, gl_PointCoord.y); vec2 cel = vec2(mod(vC, uCols), floor(vC / uCols));
        vec4 tx = texture2D(uTex, vec2((cel.x + q.x) / uCols, 1. - (cel.y + q.y) / uFilas));
        if (tx.a < .1) discard; gl_FragColor = vec4(tx.rgb * vCol, tx.a * vA);
        #include <colorspace_fragment>
      }` });
  const pts = new THREE.Points(geo, mat); pts.frustumCulled = false; pts.renderOrder = 8; scene.add(pts);
  actualizables.push(t => {
    for (let i = 0; i < n; i++) {
      const q = lista[i], tau = t - q.t0, s = tau / q.vida;
      if (s < 0 || s >= 1) { AL[i] = 0; S[i] = 0; continue; }
      const dr = q.arrastre || 0, e = dr ? (1 - Math.exp(-dr * tau)) / dr : tau;
      P[i * 3] = q.p[0] + q.v[0] * e; P[i * 3 + 1] = q.p[1] + q.v[1] * e - .5 * (q.g || 0) * tau * tau; P[i * 3 + 2] = q.p[2] + q.v[2] * e;
      S[i] = q.tam0 + (q.tam1 - q.tam0) * s;
      F[i] = q.cuadros[Math.min(q.cuadros.length - 1, Math.floor(s * q.cuadros.length))];
      AL[i] = (q.alfa ?? 1) * (q.fundir ? Math.min(1, (1 - s) * 3) : 1);
      CO[i * 3] = q.color[0]; CO[i * 3 + 1] = q.color[1]; CO[i * 3 + 2] = q.color[2];
    }
    for (const k of ['position', 'aTam', 'aCuadro', 'aAlfa', 'aColor']) geo.attributes[k].needsUpdate = true;
  });
}
// grupos: [{clase: 'explosion'|'humo'|'llama'|'hoja'|'brillo'|'luciernaga', t0, dur, n, centro [x,y,z] bloque, radio,
//           fuentes [[x,y,z]...] (llamas), area [x0,z0,x1,z1,y] (hojas/luciérnagas), color, semilla}]
async function capaParticulasMC(c) {
  const w = MCW[c.mundo || 'zona'], A = await atlasParticulas(), b = w.b;
  const lista = [], adit = [];
  const cu = nombre => MC_PART[nombre].map(f => A.idx[f]);
  for (const G of c.grupos) {
    const r = rnd(G.semilla || 7), col = G.color;
    if (G.clase === 'explosion') {        // explosion_emitter: bolas grises que se abren y se apagan (16 cuadros)
      for (let i = 0; i < (G.n || 18); i++) {
        const a = r() * 6.283, e = Math.acos(2 * r() - 1), rr = (G.radio || 2.4) * Math.cbrt(r());
        const p = BW(w, G.centro[0] + rr * Math.sin(e) * Math.cos(a), G.centro[1] + rr * Math.cos(e) * .6 + .6, G.centro[2] + rr * Math.sin(e) * Math.sin(a));
        const k = .55 + r() * .45;
        lista.push({ t0: G.t0 + r() * (G.dur || .25), vida: .35 + r() * .35, p: p.toArray(), v: [0, .4 * b, 0], tam0: (2.2 + r() * 2.2) * b,
          tam1: (2.6 + r() * 2.4) * b, cuadros: cu('explosion'), color: [k, k, k] });
      }
    } else if (G.clase === 'humo') {      // poof/humo: generic 7→0, sube y se abre
      for (let i = 0; i < (G.n || 40); i++) {
        const a = r() * 6.283, rr = (G.radio || 2) * Math.sqrt(r());
        const p = BW(w, G.centro[0] + rr * Math.cos(a), G.centro[1] + r() * (G.alto || 1.5), G.centro[2] + rr * Math.sin(a));
        const k = (G.gris ?? .25) + r() * .15, vel = (G.vel ?? 1.2) * b;
        lista.push({ t0: G.t0 + r() * (G.dur || .4), vida: (G.vida || 1.6) * (.6 + r() * .8), p: p.toArray(),
          v: [Math.cos(a) * vel * (G.abre ?? .8), vel * (1 + r()), Math.sin(a) * vel * (G.abre ?? .8)], arrastre: 1.4,
          tam0: (G.tam || 1) * (.5 + r() * .5) * b, tam1: (G.tam || 1) * (1.2 + r()) * b, cuadros: cu('humo'), color: col || [k, k, k], fundir: true, alfa: G.alfa ?? .9 });
      }
    } else if (G.clase === 'llama') {     // antorchas: una llamita y humo cada `cada` s en la punta
      for (const f of G.fuentes) for (let tt = G.t0; tt < G.t1; tt += (G.cada || .22) * (.6 + r() * .8)) {
        const p = BW(w, f[0] + (r() - .5) * .08, f[1], f[2] + (r() - .5) * .08);
        lista.push({ t0: tt, vida: .5 + r() * .3, p: p.toArray(), v: [0, .35 * b, 0], tam0: .16 * b, tam1: .06 * b, cuadros: cu('llama'), color: [1, 1, 1] });
        if (r() < .35) lista.push({ t0: tt + .2, vida: 1 + r() * .6, p: p.clone().add(new THREE.Vector3(0, .15 * b, 0)).toArray(),
          v: [(r() - .5) * .1 * b, .5 * b, (r() - .5) * .1 * b], tam0: .1 * b, tam1: .18 * b, cuadros: cu('humo'), color: [.3, .3, .3], fundir: true, alfa: .8 });
      }
    } else if (G.clase === 'hoja' || G.clase === 'luciernaga') {
      const [x0, z0, x1, z1, y] = G.area;
      for (let i = 0; i < (G.n || 60); i++) {
        const x = x0 + r() * (x1 - x0), z = z0 + r() * (z1 - z0), hoja = G.clase === 'hoja';
        const y0 = (G.desde ? (alturaMC(w, x, z) + G.desde) : y) + r() * (G.altoR || 2);
        const tt = G.t0 + r() * (G.t1 - G.t0);
        lista.push({ t0: tt, vida: hoja ? 2.5 + r() * 2 : 2 + r() * 2, p: BW(w, x, y0, z).toArray(),
          v: hoja ? [(r() - .3) * .6 * b, -.6 * b, (r() - .5) * .4 * b] : [(r() - .5) * .3 * b, (r() - .3) * .2 * b, (r() - .5) * .3 * b],
          tam0: (hoja ? .13 : .1) * b, tam1: (hoja ? .13 : .1) * b, cuadros: hoja ? [cu('hoja')[Math.floor(r() * 12)]] : cu('luciernaga'),
          color: col || (hoja ? [.47, .67, .25] : [1, 1, 1]), fundir: true, alfa: 1 });
        if (!hoja) adit.push(lista.pop());
      }
    } else if (G.clase === 'brillo') {
      for (let i = 0; i < (G.n || 50); i++) {
        const a = r() * 6.283, rr = (G.radio || 1) * Math.sqrt(r());
        const p = BW(w, G.centro[0] + rr * Math.cos(a), G.centro[1] + r() * (G.alto || 2), G.centro[2] + rr * Math.sin(a));
        adit.push({ t0: G.t0 + r() * (G.dur || .8), vida: .6 + r() * .6, p: p.toArray(), v: [0, .5 * b, 0], tam0: .25 * b, tam1: .1 * b,
          cuadros: cu('brillo'), color: col || [.6, 1, .5], fundir: true });
      }
    }
  }
  if (lista.length) capaParticulasMC_(c, A, lista, false);
  if (adit.length) capaParticulasMC_(c, A, adit, true);
}

// ---------------------------------------------------------------- bloques que vuelan + trozos (explosión), con su textura
// datos = json de la zona (explosion.bloques/caras); t0; cuantos 'enteros' (fracción que sale como bloque entero), el resto
// como objeto tirado (cubito de 1/4 que cae, rebota y se queda flotando y girando) + trozos (partículas de bloque).
async function capaVuelanMC(c) {
  const w = MCW[c.mundo || 'zona'], J = w.J, X = J.explosion, r = rnd(c.semilla || 31), b = w.b;
  const [CEL, PAD, AW, AH] = w.cel;
  const tile = nombre => { const i = w.tiles[nombre]; if (i === undefined) return [0, 0]; return [((i % 32) * CEL + PAD) / AW, 1 - ((Math.floor(i / 32)) * CEL + PAD + 16) / AH]; };
  const piezas = [];
  for (const [x, y, z, n] of X.bloques) {
    const f = X.caras[n] || {}; const lado = f.north || f.south || f.east || f.up || Object.values(f)[0]; if (!lado) continue;
    const arriba = f.up || lado, abajo = f.down || lado;
    const d = new THREE.Vector3(x + .5 - X.centro[0], y + .5 - X.centro[1], z + .5 - X.centro[2]);
    const L = Math.max(d.length(), .3); d.divideScalar(L);
    const entero = r() < (c.enteros ?? .3);
    const v = 4 + r() * 7;
    piezas.push({ x: x + .5, y: y + .5, z: z + .5, vx: d.x * v + (r() - .5) * 2, vy: Math.abs(d.y) * v + 5 + r() * 6, vz: d.z * v + (r() - .5) * 2,
      tam: entero ? .9 + r() * .1 : .25, entero, giro: [r() * 9 - 4.5, r() * 9 - 4.5, r() * 9 - 4.5], lado: tile(lado), arriba: tile(arriba), abajo: tile(abajo),
      suelo: alturaMC(w, x, z, true), vida: entero ? 1.2 + r() * .8 : 99 });
    for (let k = 0; k < 5; k++) piezas.push({ x: x + .5 + (r() - .5) * .6, y: y + .5, z: z + .5 + (r() - .5) * .6, vx: d.x * 5 * r() + (r() - .5) * 4,
      vy: 2 + r() * 6, vz: d.z * 5 * r() + (r() - .5) * 4, tam: .12 + r() * .06, entero: true, giro: [r() * 12, r() * 12, r() * 12],
      lado: tile(lado), arriba: tile(lado), abajo: tile(lado), suelo: -99, vida: .5 + r() * .7, trozo: true });
  }
  const n = piezas.length;
  const geo = new THREE.BoxGeometry(1, 1, 1);
  const cara = new Float32Array(24); for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) cara[f * 4 + k] = f === 2 ? 1 : (f === 3 ? 2 : 0);
  geo.setAttribute('aCara', new THREE.BufferAttribute(cara, 1));
  const TL = new Float32Array(n * 2), TA = new Float32Array(n * 2), TB = new Float32Array(n * 2), TS = new Float32Array(n);
  piezas.forEach((p, i) => { TL.set(p.lado, i * 2); TA.set(p.arriba, i * 2); TB.set(p.abajo, i * 2); TS[i] = p.trozo ? .25 : 1; });
  geo.setAttribute('aTL', new THREE.InstancedBufferAttribute(TL, 2)); geo.setAttribute('aTA', new THREE.InstancedBufferAttribute(TA, 2));
  geo.setAttribute('aTB', new THREE.InstancedBufferAttribute(TB, 2)); geo.setAttribute('aTS', new THREE.InstancedBufferAttribute(TS, 1));
  const mat = new THREE.MeshLambertMaterial({ map: w.atlasTex, alphaTest: .5 });
  mat.onBeforeCompile = sh => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float aCara, aTS; attribute vec2 aTL, aTA, aTB;')
      .replace('#include <uv_vertex>', `#include <uv_vertex>
        vec2 o = aCara > 1.5 ? aTB : (aCara > .5 ? aTA : aTL);
        vMapUv = o + (vec2(.5) + (uv - vec2(.5)) * aTS) * vec2(16. / ${AW}., 16. / ${AH}.);`);
  };
  mat.customProgramCacheKey = () => 'mcvuelan';
  const im = new THREE.InstancedMesh(geo, mat, n); im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false; scene.add(im);
  const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), Eu = new THREE.Euler(), S = new THREE.Vector3(), Pp = new THREE.Vector3();
  const G = 32;
  actualizables.push(t => {
    const tau = t - X.t, fin = claves(c.op, t, 1);
    for (let i = 0; i < n; i++) {
      const p = piezas[i];
      if (tau < 0 || tau > p.vida || fin < .01) { M4.makeScale(0, 0, 0); im.setMatrixAt(i, M4); continue; }
      let x = p.x + p.vx * tau, y = p.y + p.vy * tau - .5 * G * tau * tau, z = p.z + p.vz * tau, rot = tau;
      if (!p.entero) {                     // objeto tirado: cae, se queda en el suelo flotando y girando (como en el juego)
        const tSuelo = (p.vy + Math.sqrt(p.vy * p.vy + 2 * G * Math.max(p.y - p.suelo - .25, 0))) / G;
        if (tau > tSuelo) { const tl = tSuelo; x = p.x + p.vx * tl; z = p.z + p.vz * tl; y = p.suelo + .2 + Math.sin(t * 2.2 + i) * .08; rot = tl; }
      }
      const s = p.tam * (p.entero && !p.trozo ? 1 - suave((tau - p.vida + .25) / .25) : 1) * (p.trozo ? 1 - tau / p.vida : 1);
      Pp.copy(BW(w, x, y, z)); Eu.set(p.giro[0] * rot, p.giro[1] * rot + (p.entero ? 0 : t * 1.2), p.giro[2] * rot); Q.setFromEuler(Eu);
      S.setScalar(Math.max(s, 0) * b * fin); M4.compose(Pp, Q, S); im.setMatrixAt(i, M4);
    }
    im.instanceMatrix.needsUpdate = true;
  });
}

// ---------------------------------------------------------------- cielo del juego: sol cuadrado + nubes
async function capaCieloMC(c) {
  const sol = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: await texMC(MC_TEX + 'environment/sun.png'),
    blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, fog: false }));
  sol.renderOrder = -90; scene.add(sol);
  const nt = await texMC(MC_TEX + 'environment/clouds.png'); nt.wrapS = nt.wrapT = THREE.RepeatWrapping;
  const nm = new THREE.MeshBasicMaterial({ map: nt, transparent: true, opacity: .8, depthWrite: false, alphaTest: .5, fog: true, side: THREE.DoubleSide });
  const nubes = new THREE.Mesh(new THREE.PlaneGeometry(c.nubesTam || 900, c.nubesTam || 900), nm); nubes.rotation.x = -Math.PI / 2;
  nubes.position.y = c.nubesY || 40; scene.add(nubes);
  nt.repeat.set((c.nubesTam || 900) / ((c.pixel || 7.3) * 256), (c.nubesTam || 900) / ((c.pixel || 7.3) * 256));
  actualizables.push(t => {
    const op = claves(c.op, t, 1); sol.visible = nubes.visible = op > .01; if (!sol.visible) return;
    camaraAhora(t);
    const [sx, sy, sz] = c.dir || E.sol || [-40, 70, -30]; const d = new THREE.Vector3(sx, sy, sz).normalize();
    sol.position.copy(camera.position).addScaledVector(d, 700); sol.lookAt(camera.position); sol.scale.setScalar(c.solTam || 90);
    sol.material.opacity = op;
    nt.offset.x = t * (c.viento || .002); nm.opacity = .8 * op;
  });
}
async function capaCalcoMC(c) {
  const tex = await new THREE.TextureLoader().loadAsync(c.textura); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(MAPA, D), new THREE.MeshLambertMaterial({ map: tex, transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; m.position.y = c.dy ?? .004; m.receiveShadow = true; m.renderOrder = 1; scene.add(m);
  actualizables.push(t => { const op = claves(c.op, t, 0); m.visible = op > .01; m.material.opacity = op; });
}
function capaTemblorMC(c) {
  const r = rnd(c.semilla || 3), fases = [...Array(6)].map(() => r() * 6.28);
  posCamara.push(t => {
    const s = (t - c.t0) / c.dur; if (s < 0 || s > 1) return;
    const a = (c.amp || .4) * Math.pow(1 - s, 2);
    camera.position.x += a * Math.sin(t * 47 + fases[0]) * .6; camera.position.y += a * Math.sin(t * 53 + fases[1]);
    camera.rotation.z += a * .03 * Math.sin(t * 41 + fases[2]);
  });
}
