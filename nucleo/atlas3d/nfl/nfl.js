// KIT NFL del Atlas 3D (20-dic-2026, Snap Theory, docs/estilo_atlas3d.md §13).
// Se carga con `"modulos": ["/nucleo/atlas3d/nfl/nfl.js"]` en la escena (gancho `E.modulos` de atlas.js).
// Unidades: 1 unidad del motor = 1 YARDA. x = a lo largo del campo (yarda 50 en x = 0, líneas de gol en x = ±50, líneas de
// fondo en ±60), z = a lo ancho (bandas en z = ±26,667; z+ = banda «local», la de los números al derecho), y = arriba.
// La cámara del motor sigue en u, v (u = .5 + x/100, v = .5 + z/D): nfl.py (Python) hace la conversión.
// Capas:
//   estadio_nfl   campo reglamentario (franjas, yardas, números con flecha, hash marks, línea de 2, zonas de anotación de color,
//                 postes, pilones), muro con banda LED, gradas con público insinuado, techo con anillo de focos, haces de luz
//                 volumétricos y polvo en el aire. Luz de estadio (blanca, cenital) en vez del sol.
//   jugadores_nfl 22 jugadores articulados (casco con máscara, hombreras, número delante y detrás, nombre, guantes, tacos),
//                 poses (stance de 3 y 2 apoyos, escopeta, centro, corre, retrocede, lanza, atrapa, bloquea, pitch, celebra),
//                 recorrido suave por claves [[t, x, z]], balón (en mano / en vuelo con espiral y estela) y RELOJ de la jugada
//                 (congelar el tiempo: [[t_escena, t_jugada], …]).
//   holo_nfl      capa holograma de la identidad del canal: O cian (ofensiva), X naranja (defensa), rutas que se DIBUJAN en el
//                 pasto con flecha, líneas de lectura, círculos de zona, arco del pase, onda + rejilla al congelar, etiquetas
//                 de jugador con placa, chispas.
import * as THREE from 'three';

let A = null;
const M = 1 / 0.9144;                 // metros → yardas
const JUG = {};                       // id → jugador
let RELOJ = t => t;                   // tiempo de escena → tiempo de la jugada
const tJ = (J, t) => J.relojPropio ? lineal(J.relojPropio, t) : RELOJ(t);   // t de jugada de ESE jugador
const CIAN = '#29d3ff', NARANJA = '#ff7a1a';

export function registrar(api) {
  A = api;
  return { estadio_nfl: capaEstadio, jugadores_nfl: capaJugadores, holo_nfl: capaHolo, utileria_nfl: capaUtileria };
}
const K = (k, t, d) => A.claves(k, t, d);
const lerp = (a, b, s) => a + (b - a) * s;
const cl = (x, a = 0, b = 1) => Math.min(Math.max(x, a), b);
const sst = x => { x = cl(x); return x * x * (3 - 2 * x); };
function lineal(k, t) {               // claves lineales (sin frenar en cada clave): [[t, v], …]
  if (typeof k === 'number') return k;
  if (t <= k[0][0]) return k[0][1];
  for (let i = 0; i < k.length - 1; i++) { const [a, va] = k[i], [b, vb] = k[i + 1]; if (t <= b) return va + (vb - va) * (t - a) / Math.max(b - a, 1e-6); }
  return k[k.length - 1][1];
}

// ======================================================================================================== ESTADIO
async function capaEstadio(c) {
  const S = A.scene, n0 = S.children.length;
  try { await document.fonts.load('bold 100px Rockwell'); await document.fonts.load('900 100px "Arial Black"'); } catch (e) { /* fuentes del sistema */ }
  // ---------- campo (textura de canvas)
  const DIA = !!c.dia;          // DE DÍA (20-dic, el usuario): sol por el techo translúcido, pasto real, sombras duras, tono de videojuego
  const PX = c.px || 56, X0 = -64, X1 = 64, Z0 = -31, Z1 = 31;
  const cv = document.createElement('canvas'); cv.width = (X1 - X0) * PX; cv.height = (Z1 - Z0) * PX;
  const g = cv.getContext('2d');
  const px = x => (x - X0) * PX, pz = z => (z - Z0) * PX;
  const P1 = c.pasto || (DIA ? ['#3b7431', '#468439'] : ['#24532a', '#28592e']);
  g.fillStyle = c.pastoFuera || (DIA ? '#3a6f30' : '#1f4724'); g.fillRect(0, 0, cv.width, cv.height);
  for (let x = -50; x < 50; x += 5) { g.fillStyle = P1[((x + 50) / 5) % 2]; g.fillRect(px(x), pz(-26.667), 5 * PX + 1, 53.333 * PX); }
  // zonas de anotación (color del equipo, tramado diagonal sutil, SIN rótulos ni logos)
  for (const [lado, s] of [['izq', -1], ['der', 1]]) {
    const z = (c.zonas || {})[lado] || {}; const xa = s < 0 ? -60 : 50;
    g.fillStyle = z.color || '#123a2a'; g.fillRect(px(xa), pz(-26.667), 10 * PX, 53.333 * PX);
    g.save(); g.beginPath(); g.rect(px(xa), pz(-26.667), 10 * PX, 53.333 * PX); g.clip();
    g.strokeStyle = z.color2 || 'rgba(255,255,255,.05)'; g.lineWidth = 1.2 * PX;
    for (let k = -80; k < 80; k += 3) { g.beginPath(); g.moveTo(px(xa + k), pz(-27)); g.lineTo(px(xa + k + 54), pz(27)); g.stroke(); }
    g.restore();
  }
  // ruido del pasto artificial (patrón 512² en overlay) + hebras
  const nz = document.createElement('canvas'); nz.width = nz.height = 512; const gn = nz.getContext('2d'); const id = gn.createImageData(512, 512);
  const r0 = A.rnd(77);
  for (let i = 0; i < 512 * 512; i++) { const v = 100 + r0() * 56 + (r0() < .04 ? 40 : 0); id.data[i * 4] = id.data[i * 4 + 1] = id.data[i * 4 + 2] = v; id.data[i * 4 + 3] = 255; }
  gn.putImageData(id, 0, 0);
  g.save(); g.globalCompositeOperation = 'overlay'; g.globalAlpha = DIA ? .35 : .55; g.fillStyle = g.createPattern(nz, 'repeat'); g.fillRect(0, 0, cv.width, cv.height); g.restore();
  if (!DIA) { const r = g.createRadialGradient(cv.width / 2, cv.height / 2, cv.height * .2, cv.width / 2, cv.height / 2, cv.width * .62);
    r.addColorStop(0, 'rgba(255,255,255,0)'); r.addColorStop(1, 'rgba(0,0,0,.38)'); g.fillStyle = r; g.fillRect(0, 0, cv.width, cv.height); }
  // líneas
  const BL = c.blanco || 'rgba(244,246,240,.94)';
  g.fillStyle = BL;
  const rect = (xa, za, xb, zb) => g.fillRect(px(Math.min(xa, xb)), pz(Math.min(za, zb)), Math.abs(xb - xa) * PX, Math.abs(zb - za) * PX);
  rect(-62, -28.667, 62, -26.667); rect(-62, 26.667, 62, 28.667);              // bordes de 6 ft (bandas)
  rect(-62, -28.667, -60, 28.667); rect(60, -28.667, 62, 28.667);              // líneas de fondo
  rect(50, -26.667, 50.222, 26.667); rect(-50.222, -26.667, -50, 26.667);      // líneas de gol (8 in)
  for (let x = -45; x <= 45; x += 5) rect(x - .056, -26.4, x + .056, 26.4);    // yardas cada 5 (4 in)
  for (let x = -49; x <= 49; x++) {
    if (x % 5 === 0) continue;
    rect(x - .056, 3.083, x + .056, 3.75); rect(x - .056, -3.75, x + .056, -3.083);           // hash marks (70'9")
    rect(x - .056, 26.556 - .667, x + .056, 26.556); rect(x - .056, -26.556, x + .056, -26.556 + .667);   // marcas de banda
  }
  rect(48 - .056, -.5, 48 + .056, .5); rect(-48 - .056, -.5, -48 + .056, .5);  // línea de 2 (conversión)
  // números (6 ft de alto, la parte de arriba a 9 yd de la banda) con su flecha hacia la meta más cercana
  g.textAlign = 'center'; g.textBaseline = 'alphabetic';
  const fuente = c.fuenteNum || 'bold PXpx Rockwell, Georgia, serif';
  for (let x = -40; x <= 40; x += 10) {
    const n = 50 - Math.abs(x), d0 = String(Math.floor(n / 10)), d1 = String(n % 10);
    for (const lado of [1, -1]) {
      g.save();
      // lado +1: banda z+ (abajo en el lienzo), se lee de pie desde esa banda; lado -1: girado 180°
      g.translate(px(x), pz(lado * (26.667 - 8))); if (lado < 0) g.rotate(Math.PI);
      g.font = fuente.replace('PX', String(Math.round(2 * PX * 1.36)));
      const sx = 1.333 * PX / g.measureText('0').width;
      for (const [dig, off] of [[d0, -1.0], [d1, 1.0]]) {
        g.save(); g.translate(off * PX, 1.0 * PX); g.scale(sx, 1); g.fillText(dig, 0, 0); g.restore();
      }
      if (x !== 0) {               // flecha: triángulo junto al dígito exterior, hacia la meta más cercana
        const s = Math.sign(x) * lado;
        g.beginPath(); const ax = s * 2.15 * PX, ay = -.62 * PX;
        g.moveTo(ax + s * .5 * PX, ay); g.lineTo(ax, ay - .33 * PX); g.lineTo(ax, ay + .33 * PX); g.closePath(); g.fill();
      }
      g.restore();
    }
  }
  if (DIA) {   // pintura gastada: el grano del pasto se transparenta en líneas y números
    g.save(); g.globalCompositeOperation = 'multiply'; g.globalAlpha = .22; g.fillStyle = g.createPattern(nz, 'repeat'); g.fillRect(0, 0, cv.width, cv.height); g.restore();
  }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  tex.generateMipmaps = true; tex.minFilter = THREE.LinearMipmapLinearFilter;
  const mCampo = new THREE.MeshStandardMaterial({ map: tex, roughness: .88, metalness: 0 });
  if (DIA) detallePasto(mCampo, X1 - X0, Z1 - Z0);
  const campo = new THREE.Mesh(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0), mCampo);
  campo.rotation.x = -Math.PI / 2; campo.receiveShadow = true; S.add(campo);
  if (DIA && c.briznas !== false) briznas(c, P1);
  if (DIA && c.capasPasto !== false) pastoCapas(c, tex, X0, X1, Z0, Z1);      // 20-dic: pasto «hair» por capas cerca de la cámara
  const fuera = new THREE.Mesh(new THREE.PlaneGeometry(400, 300), new THREE.MeshStandardMaterial({ color: c.pastoLejos || (DIA ? '#35652c' : '#1c3d1e'), roughness: .95 }));
  fuera.rotation.x = -Math.PI / 2; fuera.position.y = -.02; fuera.receiveShadow = true; S.add(fuera);
  // zona de bancas: alfombra oscura a lo largo de las bandas, entre las 30
  for (const s of [1, -1]) {
    const b = new THREE.Mesh(new THREE.PlaneGeometry(64, 6), new THREE.MeshStandardMaterial({ color: '#101a14', roughness: .95 }));
    b.rotation.x = -Math.PI / 2; b.position.set(0, .005, s * 34.5); b.receiveShadow = true; S.add(b);
  }
  // ---------- postes (amarillos, cuello de ganso detrás de la línea de fondo) y pilones naranjas
  const amar = new THREE.MeshStandardMaterial({ color: c.poste || '#f2d21b', roughness: .45, metalness: .25 });
  const cil = (r, h, mat) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 14), mat); m.castShadow = true; return m; };
  for (const s of [1, -1]) {
    const P = new THREE.Group(); P.position.x = s * 60; S.add(P);
    const base = cil(.17, 3.4, amar); base.position.set(s * 2.0, 1.7, 0); P.add(base);
    const pad = cil(.33, 2.0, new THREE.MeshStandardMaterial({ color: c.acolchado || '#1d2433', roughness: .8 })); pad.position.set(s * 2.0, 1.0, 0); P.add(pad);
    const cuello = new THREE.Mesh(new THREE.TorusGeometry(1.0, .13, 10, 20, Math.PI / 2), amar); cuello.castShadow = true;
    cuello.rotation.y = s > 0 ? 0 : Math.PI; cuello.position.set(s * 1.0, 3.33, 0); cuello.rotation.z = 0;   // curva de la base al travesaño
    P.add(cuello);
    const trav = cil(.11, 6.167, amar); trav.rotation.x = Math.PI / 2; trav.position.set(0, 3.333 + 1.0, 0); P.add(trav);
    const col = cil(.1, 1.0, amar); col.position.set(0, 3.333 + .5, 0); P.add(col);
    for (const z of [-3.083, 3.083]) {
      const up = cil(.075, 11.67, amar); up.position.set(0, 4.333 + 5.835, z); P.add(up);
      const cinta = new THREE.Mesh(new THREE.PlaneGeometry(.12, 1.3), new THREE.MeshBasicMaterial({ color: '#ff4a1c', side: THREE.DoubleSide }));
      cinta.position.set(-s * .1, 4.333 + 11.67 - .5, z); P.add(cinta);
    }
  }
  const pil = new THREE.MeshStandardMaterial({ color: '#ff6a12', roughness: .6, emissive: '#3a1200' });
  for (const x of [-60, -50, 50, 60]) for (const z of [-26.8, 26.8]) {
    const p = new THREE.Mesh(new THREE.BoxGeometry(.111, .5, .111), pil); p.position.set(x + (Math.abs(x) === 50 ? Math.sign(x) * .1 : -Math.sign(x) * .1), .25, z); p.castShadow = true; S.add(p);
  }
  // ---------- muro con banda LED, gradas, público, techo con focos
  const HX = c.muroX || 70, HZ = c.muroZ || 38, RC = 12;
  const perimetro = (d, paso) => {      // rectángulo redondeado a distancia d del muro → [[x, z, nx, nz], …] (n = hacia fuera)
    const hx = HX + d - RC - d, hz = HZ + d - RC - d, r = RC + d, pts = [];
    const tramos = [[[-hx, hz + r - RC + RC], [hx, hz + r]]];
    const L = 2 * (2 * hx) + 2 * (2 * hz) + 2 * Math.PI * r, n = Math.max(8, Math.round(L / paso));
    for (let i = 0; i < n; i++) {
      let s = i / n * L, x, z, nx, nz;
      const seg = [2 * hx, Math.PI * r / 2, 2 * hz, Math.PI * r / 2, 2 * hx, Math.PI * r / 2, 2 * hz, Math.PI * r / 2];
      let k = 0; while (s > seg[k]) { s -= seg[k]; k++; }
      if (k === 0) { x = -hx + s; z = hz + r; nx = 0; nz = 1; }
      else if (k === 1) { const a = s / r; x = hx + r * Math.sin(a); z = hz + r * Math.cos(a); nx = Math.sin(a); nz = Math.cos(a); }
      else if (k === 2) { x = hx + r; z = hz - s; nx = 1; nz = 0; }
      else if (k === 3) { const a = s / r; x = hx + r * Math.cos(a); z = -hz - r * Math.sin(a); nx = Math.cos(a); nz = -Math.sin(a); }
      else if (k === 4) { x = hx - s; z = -hz - r; nx = 0; nz = -1; }
      else if (k === 5) { const a = s / r; x = -hx - r * Math.sin(a); z = -hz - r * Math.cos(a); nx = -Math.sin(a); nz = -Math.cos(a); }
      else if (k === 6) { x = -hx - r; z = -hz + s; nx = -1; nz = 0; }
      else { const a = s / r; x = -hx - r * Math.cos(a); z = hz + r * Math.sin(a); nx = -Math.cos(a); nz = Math.sin(a); }
      pts.push([x, z, nx, nz]);
    }
    return pts;
  };
  // muro: tira vertical con textura LED
  {
    const p = perimetro(0, .5); const pos = [], uv = [], idx = [];
    p.push(p[0]);
    p.forEach(([x, z], i) => { pos.push(x, 0, z, x, 1.25, z); uv.push(i / (p.length - 1), 0, i / (p.length - 1), 1); if (i) { const a = (i - 1) * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } });
    const gm = new THREE.BufferGeometry(); gm.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); gm.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); gm.setIndex(idx); gm.computeVertexNormals();
    const lc = document.createElement('canvas'); lc.width = 4096; lc.height = 64; const gl = lc.getContext('2d');
    gl.fillStyle = '#0a1224'; gl.fillRect(0, 0, 4096, 64);
    const gr = gl.createLinearGradient(0, 0, 4096, 0);
    (c.led || ['#0d3a5c', '#1b5f7a', '#0d3a5c', '#3a1d5c', '#0d3a5c']).forEach((col, i, arr) => gr.addColorStop(i / (arr.length - 1), col));
    gl.fillStyle = gr; gl.fillRect(0, 26, 4096, 30);
    for (let x = 0; x < 4096; x += 6) { gl.fillStyle = 'rgba(0,0,0,.35)'; gl.fillRect(x, 26, 2, 30); }
    const lt = new THREE.CanvasTexture(lc); lt.colorSpace = THREE.SRGBColorSpace; lt.wrapS = THREE.RepeatWrapping; lt.repeat.x = 6;
    const muro = new THREE.Mesh(gm, new THREE.MeshStandardMaterial({ map: lt, emissiveMap: lt, emissive: '#ffffff', emissiveIntensity: c.ledK ?? .55, roughness: .7, side: THREE.DoubleSide }));
    muro.receiveShadow = true; S.add(muro);
  }
  // gradas: rampa escalonada (oscura) + público instanciado
  const niveles = c.gradas || [{ d0: 1, filas: 30, alto0: 1.6, paso: .9, sube: .5 }, { d0: 31, filas: 3, alto0: 18.5, paso: .9, sube: .3, palcos: true },
                                 { d0: 35, filas: 34, alto0: 21, paso: .9, sube: .62 }];
  const rP = A.rnd(c.semilla || 9);
  const colores = (c.publico && c.publico.colores) || [['#0b4a52', 30], ['#e8e8e8', 16], ['#151515', 18], ['#9aa3ab', 8], ['#0f2346', 12], ['#b3132b', 6], ['#5a4a3a', 10]];
  const totalW = colores.reduce((s, q) => s + q[1], 0);
  const colorAzar = () => { let x = rP() * totalW; for (const [col, w] of colores) { if ((x -= w) <= 0) return col; } return colores[0][0]; };
  const dens = (c.publico && c.publico.densidad) ?? .92;
  const ocupa = [];
  const grisG = new THREE.MeshStandardMaterial({ color: DIA ? '#5a606a' : '#16181e', roughness: .9 });
  for (const N of niveles) {
    const pos = [], idx = []; let fila0 = null;
    for (let f = 0; f <= N.filas; f++) {
      const d = N.d0 + f * N.paso, y = N.alto0 + f * N.sube, p = perimetro(d, 1.2); p.push(p[0]);
      const base = pos.length / 3;
      for (const [x, z] of p) pos.push(x, y, z, x, y + N.sube, z);
      if (fila0 !== null) for (let i = 0; i < p.length - 1; i++) {
        // contrahuella (vertical) y huella (horizontal) unidas con la fila anterior
        const a = fila0 + i * 2, b = base + i * 2; idx.push(a + 1, b, a + 3, a + 3, b, b + 2, b, b + 1, b + 2, b + 2, b + 1, b + 3);
      }
      fila0 = base;
      if (!N.palcos && f < N.filas) for (const [x, z, nx, nz] of perimetro(d + N.paso * .5, .62)) if (rP() < dens) ocupa.push([x, y + N.sube, z, nx, nz]);
    }
    const gm = new THREE.BufferGeometry(); gm.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); gm.setIndex(idx); gm.computeVertexNormals();
    const m = new THREE.Mesh(gm, grisG); m.receiveShadow = true; S.add(m);
    if (N.palcos) {      // franja de palcos: vidrio con luz cálida
      const y = N.alto0 + .5, p = perimetro(N.d0 + 1.5, 2.2); const pos2 = [], uv2 = [], idx2 = []; p.push(p[0]);
      p.forEach(([x, z], i) => { pos2.push(x, y, z, x, y + 1.6, z); uv2.push(i, 0, i, 1); if (i) { const a = (i - 1) * 2; idx2.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } });
      const g2 = new THREE.BufferGeometry(); g2.setAttribute('position', new THREE.Float32BufferAttribute(pos2, 3)); g2.setAttribute('uv', new THREE.Float32BufferAttribute(uv2, 2)); g2.setIndex(idx2);
      const pc = document.createElement('canvas'); pc.width = 64; pc.height = 16; const gp = pc.getContext('2d');
      gp.fillStyle = '#0b0d12'; gp.fillRect(0, 0, 64, 16); gp.fillStyle = '#ffcf8a'; gp.globalAlpha = .55; gp.fillRect(4, 4, 56, 8);
      const pt = new THREE.CanvasTexture(pc); pt.wrapS = THREE.RepeatWrapping; pt.colorSpace = THREE.SRGBColorSpace;
      S.add(new THREE.Mesh(g2, new THREE.MeshBasicMaterial({ map: pt, side: THREE.DoubleSide, fog: true })));
    }
  }
  {   // público: cajitas (torso + cabeza) mirando al campo, color al azar, sin luz propia
    const n = ocupa.length, geo = new THREE.BoxGeometry(.42, .72, .3); geo.translate(0, .36, 0);
    const cab = new THREE.SphereGeometry(.13, 8, 6); cab.translate(0, .86, 0);
    const mat = new THREE.MeshLambertMaterial({ color: '#ffffff' }), matC = new THREE.MeshLambertMaterial({ color: '#c79a7a' });
    const I = new THREE.InstancedMesh(geo, mat, n), Ic = new THREE.InstancedMesh(cab, matC, n);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), col = new THREE.Color(), pieles = ['#8a5a3c', '#c79a7a', '#e0b896', '#5e3b26', '#a87454'];
    ocupa.forEach(([x, y, z, nx, nz], i) => {
      e.set(0, Math.atan2(-nx, -nz) + (rP() - .5) * .5, 0); q.setFromEuler(e);
      const s = .9 + rP() * .25; m4.compose(new THREE.Vector3(x + (rP() - .5) * .2, y, z + (rP() - .5) * .2), q, new THREE.Vector3(s, s * (rP() < .25 ? 1.25 : 1), s));
      I.setMatrixAt(i, m4); Ic.setMatrixAt(i, m4);
      I.setColorAt(i, col.set(colorAzar()).multiplyScalar(DIA ? .8 + rP() * .3 : .5 + rP() * .25)); Ic.setColorAt(i, col.set(pieles[Math.floor(rP() * pieles.length)]));
    });
    S.add(I, Ic);
    // destellos de teléfonos / flashes
    if ((c.publico && c.publico.flashes) ?? !DIA) {
      const nf = Math.min(1600, n), pf = new Float32Array(nf * 3), fa = new Float32Array(nf);
      for (let i = 0; i < nf; i++) { const o = ocupa[Math.floor(rP() * n)]; pf.set([o[0], o[1] + 1.1, o[2]], i * 3); fa[i] = rP() * 100; }
      const gf = new THREE.BufferGeometry(); gf.setAttribute('position', new THREE.BufferAttribute(pf, 3)); gf.setAttribute('fase', new THREE.BufferAttribute(fa, 1));
      const mf = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 }, uH: { value: 1080 } },
        vertexShader: 'attribute float fase; uniform float uT, uH; varying float vA; void main(){ vec4 mv = modelViewMatrix * vec4(position,1.); gl_Position = projectionMatrix * mv;'
          + ' float k = fract(sin(floor(uT * 3. + fase) * 12.9898 + fase) * 43758.5453); vA = step(.86, k) * (.5 + .5 * k); gl_PointSize = uH * .0035 * (60. / -mv.z) + 1.; }',
        fragmentShader: 'varying float vA; void main(){ vec2 d = gl_PointCoord - .5; float a = exp(-dot(d, d) * 16.) * vA; gl_FragColor = vec4(vec3(1., .97, .9) * a, a); }' });
      const pts = new THREE.Points(gf, mf); pts.frustumCulled = false; S.add(pts);
      A.actualizables.push(t => { mf.uniforms.uT.value = t; mf.uniforms.uH.value = A.H; });
    }
  }
  // techo: plano oscuro + anillo de focos (bancos de LED) con halo + haces volumétricos hacia el campo
  const YT = c.techoY || 58;
  const techo = new THREE.Mesh(new THREE.PlaneGeometry(320, 240), DIA ? techoETFE() : new THREE.MeshBasicMaterial({ color: c.techoColor || '#07090e', side: THREE.DoubleSide }));
  techo.rotation.x = Math.PI / 2; techo.position.y = YT + 6; S.add(techo);
  const focos = [], nF = c.focos ?? (DIA ? 0 : 28);
  const halo = (() => { const k = document.createElement('canvas'); k.width = k.height = 128; const q = k.getContext('2d'); const r = q.createRadialGradient(64, 64, 0, 64, 64, 64);
    r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.18, 'rgba(225,238,255,.55)'); r.addColorStop(1, 'rgba(200,220,255,0)'); q.fillStyle = r; q.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(k); })();
  const pF = perimetro(48, 1);
  for (let i = 0; i < nF; i++) {
    const [x, z] = pF[Math.floor(i / nF * pF.length)];
    const cuerpo = new THREE.Mesh(new THREE.BoxGeometry(3.2, .8, 1.2), new THREE.MeshBasicMaterial({ color: '#f4f8ff' }));
    cuerpo.position.set(x * .78, YT, z * .78); cuerpo.lookAt(0, 0, 0); S.add(cuerpo);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo, color: '#e8f0ff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .9, fog: false }));
    sp.position.copy(cuerpo.position); sp.scale.setScalar(c.haloFoco ?? 4.5); S.add(sp);
    focos.push(cuerpo.position.clone());
  }
  // haces volumétricos: conos aditivos desde cada foco hacia su punto del campo
  const hacesOp = c.haces ?? (DIA ? 0 : .045);
  if (hacesOp > 0) {
    // suma SOLO color: el alfa del destino no se toca (con AdditiveBlending el alfa > 1 salía como líneas NEGRAS tras el desenfoque)
    const mh = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
      uniforms: { uOp: { value: hacesOp }, uC: { value: new THREE.Color(c.hacesColor || '#cfe0ff') } },
      vertexShader: 'varying float vL; varying vec3 vN, vV; void main(){ vL = uv.y; vec4 w = modelMatrix * vec4(position, 1.); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - w.xyz); gl_Position = projectionMatrix * viewMatrix * w; }',
      fragmentShader: 'uniform float uOp; uniform vec3 uC; varying float vL; varying vec3 vN, vV; void main(){ float f = pow(abs(dot(vN, vV)), 1.6); float a = uOp * f * pow(clamp(vL, 0., 1.), 1.4); gl_FragColor = vec4(uC * a, 1.); }' });
    focos.forEach((p, i) => {
      const dst = new THREE.Vector3((rP() - .5) * 70, 0, (rP() - .5) * 34);
      const L = p.distanceTo(dst), cono = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 9, L, 24, 1, true), mh);
      cono.position.copy(p).add(dst).multiplyScalar(.5); cono.lookAt(dst); cono.rotateX(-Math.PI / 2); S.add(cono);
    });
  }
  // polvo en el aire (se ve en los haces)
  {
    const n = c.motas ?? 2600, pa = new Float32Array(n * 3), fa = new Float32Array(n);
    for (let i = 0; i < n; i++) { pa.set([(rP() - .5) * 150, rP() * 40, (rP() - .5) * 90], i * 3); fa[i] = rP() * 6.283; }
    const gp = new THREE.BufferGeometry(); gp.setAttribute('position', new THREE.BufferAttribute(pa, 3)); gp.setAttribute('fase', new THREE.BufferAttribute(fa, 1));
    const mp = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 }, uH: { value: 1080 } },
      vertexShader: 'attribute float fase; uniform float uT, uH; varying float vA; void main(){ vec3 p = position + vec3(sin(uT * .13 + fase) * 1.5, sin(uT * .07 + fase * 2.) * .8, cos(uT * .11 + fase) * 1.5);'
        + ' vec4 mv = modelViewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * mv; vA = .22 * smoothstep(2., 12., -mv.z); gl_PointSize = clamp(uH * .05 / -mv.z, 1., 6.); }',
      fragmentShader: 'varying float vA; void main(){ vec2 d = gl_PointCoord - .5; float a = exp(-dot(d, d) * 12.) * vA; gl_FragColor = vec4(vec3(.9, .95, 1.) * a, a); }' });
    const pp = new THREE.Points(gp, mp); pp.frustumCulled = false; S.add(pp);
    A.actualizables.push(t => { mp.uniforms.uT.value = t; mp.uniforms.uH.value = A.H; });
  }
  if (c.exterior) exteriorPlaza(S, n0, c);      // br13 (estatua): fuera del estadio, explanada y cielo abierto
  // niebla del estadio (lo lejano se funde en azul noche) + LUZ DE ESTADIO en lugar del sol (corre tras luces(t) del motor)
  S.fog = new THREE.FogExp2(c.niebla?.color || (DIA ? '#c9d5df' : '#0b111b'), c.niebla?.densidad ?? (DIA ? .0011 : .0065));
  if (DIA) cieloDia(c);
  if (DIA && !c.exterior) luzYAire(c);      // 20-dic: rayos por el techo, polvo en el aire, destello leve del sol
  const extra = [];
  for (const [x, y, z, k] of (c.lucesExtra || (DIA ? [[50, 60, -40, .12]] : [[60, 70, 40, .55], [-60, 70, -40, .45], [0, 60, -70, .35]]))) {
    const l = new THREE.DirectionalLight('#e6efff', k); l.position.set(x, y, z); S.add(l); extra.push([l, k]);
  }
  A.posCamara.push(t => {
    const k = K(c.luz, t, 1);
    A.sol.color.set(c.solColor || (DIA ? '#fff1dc' : '#f2f6ff')); A.sol.intensity = (c.solK ?? (DIA ? 4.2 : 2.1)) * k;
    A.cielo.color.set(DIA ? '#d6e6ff' : '#9fb4d8'); A.cielo.groundColor.set(DIA ? '#55733f' : '#1d3a22'); A.cielo.intensity = (c.rellenoK ?? (DIA ? .3 : .38)) * k;
    for (const [l, kk] of extra) l.intensity = kk * k;
    A.scene.background = new THREE.Color(c.fondo || (DIA ? '#cfdbe6' : '#04060a'));
    // (sin tone mapping: el desenfoque de atlas.js compone a pantalla con su propio shader y no lo aplicaría)
  });
}

// ---------- DÍA: detalle de pasto (albedo + relieve en mosaico), briznas en 3D junto a la jugada, techo ETFE y cielo de entorno
function texturasPasto() {
  // mosaico 1024² de hojas cortas (alto en gris) → albedo de detalle y mapa de normales
  const N = 1024, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d');
  g.fillStyle = '#7a7a7a'; g.fillRect(0, 0, N, N);
  const r = A.rnd(311);
  for (let i = 0; i < 26000; i++) {
    const x = r() * N, y = r() * N, L = 8 + r() * 22, a = r() * Math.PI * 2, v = 60 + Math.floor(r() * 170);
    g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 1.2 + r() * 1.6; g.lineCap = 'round';
    for (const [ox, oy] of [[0, 0], [N, 0], [-N, 0], [0, N], [0, -N]]) { g.beginPath(); g.moveTo(x + ox, y + oy); g.lineTo(x + ox + Math.cos(a) * L, y + oy + Math.sin(a) * L); g.stroke(); }
  }
  const alb = new THREE.CanvasTexture(cv); alb.wrapS = alb.wrapT = THREE.RepeatWrapping; alb.anisotropy = 16;
  const src = g.getImageData(0, 0, N, N).data, nc = document.createElement('canvas'); nc.width = nc.height = N; const gn = nc.getContext('2d'), out = gn.createImageData(N, N);
  const h = (x, y) => src[(((y + N) % N) * N + ((x + N) % N)) * 4] / 255;
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const dx = (h(x + 1, y) - h(x - 1, y)) * 2.2, dy = (h(x, y + 1) - h(x, y - 1)) * 2.2, l = Math.hypot(dx, dy, 1), o = (y * N + x) * 4;
    out.data[o] = (-dx / l * .5 + .5) * 255; out.data[o + 1] = (-dy / l * .5 + .5) * 255; out.data[o + 2] = (1 / l * .5 + .5) * 255; out.data[o + 3] = 255;
  }
  gn.putImageData(out, 0, 0);
  const nor = new THREE.CanvasTexture(nc); nor.wrapS = nor.wrapT = THREE.RepeatWrapping; nor.anisotropy = 16;
  return { alb, nor };
}
function detallePasto(m, ancho, largo) {
  const { alb, nor } = texturasPasto(), TILE = 1.1;                       // un mosaico cada 1,1 yd
  nor.repeat.set(ancho / TILE, largo / TILE); m.normalMap = nor; m.normalScale = new THREE.Vector2(.55, .55);
  m.roughness = .92;
  m.onBeforeCompile = sh => {
    sh.uniforms.uDet = { value: alb }; sh.uniforms.uRep = { value: new THREE.Vector2(ancho / TILE, largo / TILE) };
    sh.fragmentShader = 'uniform sampler2D uDet; uniform vec2 uRep;\n' + sh.fragmentShader.replace('#include <map_fragment>',
      '#include <map_fragment>\n float dd = texture2D(uDet, vMapUv * uRep).r; float dl = texture2D(uDet, vMapUv * uRep * .23 + .37).r;\n'
      + ' diffuseColor.rgb *= mix(.7, 1.22, dd) * mix(.9, 1.08, dl);');
  };
}
function briznas(c, P1) {
  // hojas de pasto en 3D (InstancedMesh de triángulos) en la zona de la jugada; no tapan la pintura (líneas, números, hash)
  const B = c.briznas || {}, [xa, xb] = B.x || [28, 62], [za, zb] = B.z || [-27.5, 27.5], n = B.n || 380000;
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute([-.5, 0, 0, .5, 0, 0, 0, 1, 0], 3));
  geo.setAttribute('normal', new THREE.Float32BufferAttribute([0, 1, 0, 0, 1, 0, 0, 1, 0], 3));
  const mat = new THREE.MeshLambertMaterial({ color: '#ffffff', side: THREE.DoubleSide });
  // las dos caras con la normal hacia arriba (si no, la cara de atrás sale NEGRA: «rayitas negras» del revisor)
  mat.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>',
    THREE.ShaderChunk.normal_fragment_begin.replace(/gl_FrontFacing\s*\?\s*1\.0\s*:\s*-\s*1\.0/, '1.0')); };
  const I = new THREE.InstancedMesh(geo, mat, n); I.receiveShadow = false; I.frustumCulled = false;
  const r = A.rnd(c.semilla || 5), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), col = new THREE.Color();
  const zonas = c.zonas || {}, enLinea = (x, z) => {
    const fx = Math.abs(x - Math.round(x / 5) * 5); if (fx < .09 && Math.abs(z) < 26.5 && Math.abs(x) <= 50.3) return true;      // yardas y gol
    if (Math.abs(Math.abs(z) - 27.667) < 1.05 || Math.abs(Math.abs(x) - 61) < 1.05) return true;                               // bordes
    const fh = Math.abs(x - Math.round(x)); if (fh < .08 && ((Math.abs(z) > 3.0 && Math.abs(z) < 3.8) || Math.abs(z) > 25.8)) return true;  // hash
    if (Math.abs(Math.abs(z) - 17.9) < 1.3 && Math.abs(x - Math.round(x / 10) * 10) < 2.6 && Math.abs(x) < 42) return true;   // números
    return false;
  };
  let k = 0;
  while (k < n) {
    const x = xa + r() * (xb - xa), z = za + r() * (zb - za);
    if (enLinea(x, z) || Math.abs(x) > 49.9) continue;          // sin briznas sobre la zona de anotación (se veían negras)
    const h = .045 + r() * .05, w = .008 + r() * .006;
    e.set((r() - .5) * .5, r() * Math.PI, (r() - .5) * .5); q.setFromEuler(e);
    m4.compose(new THREE.Vector3(x, 0, z), q, new THREE.Vector3(w, h, 1)); I.setMatrixAt(k, m4);
    let base = Math.abs(x) > 50 && Math.abs(x) < 60 && Math.abs(z) < 26.667 ? ((zonas[x > 0 ? 'der' : 'izq'] || {}).color || P1[0])
             : Math.abs(x) <= 50 && Math.abs(z) < 26.667 ? P1[Math.floor((x + 50) / 5) % 2] : (c.pastoFuera || '#3a6f30');
    col.set(base).multiplyScalar(.95 + r() * .4); I.setColorAt(k, col); k++;
  }
  A.scene.add(I);
}
function exteriorPlaza(S, n0, c) {
  for (const o of S.children.slice(n0)) if (!o.isLight) o.visible = false;
  const N = 1024, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d'), r = A.rnd(31);
  g.fillStyle = '#a7a299'; g.fillRect(0, 0, N, N);
  for (let y = 0; y < N; y += 64) for (let x = 0; x < N; x += 128) { const v = 150 + r() * 30 | 0, o = (y / 64) % 2 ? 64 : 0;
    g.fillStyle = `rgb(${v},${v - 4},${v - 12})`; g.fillRect(x + o + 2, y + 2, 124, 60); }
  for (let i = 0; i < 9000; i++) { const v = 120 + r() * 70 | 0; g.fillStyle = `rgba(${v},${v},${v - 8},.25)`; g.fillRect(r() * N, r() * N, 2, 2); }
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(24, 24); tx.anisotropy = 8;
  const piso = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshStandardMaterial({ map: tx, roughness: .9 })); piso.rotation.x = -Math.PI / 2; piso.receiveShadow = true; S.add(piso);
  const cm = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying vec3 vP; void main(){ float h = max(vP.y, 0.); vec3 b = vec3(.93, .94, .95), t = vec3(.42, .62, .92); vec3 col = mix(b, t, clamp(pow(h, .6) * 1.2, 0., 1.));'
      + ' col += vec3(1., .93, .78) * pow(max(dot(vP, normalize(vec3(' + (c.solDir || '-.55, .32, -.6') + '))), 0.), 24.) * 1.6; gl_FragColor = vec4(col, 1.); }' });
  const cielo = new THREE.Mesh(new THREE.SphereGeometry(400, 48, 24), cm); cielo.renderOrder = -1; A.posCamara.push(() => cielo.position.copy(A.camera.position)); S.add(cielo);
  // silueta lejana del estadio (anillo de fachada con columnas) para dar escala al contraluz
  const mF = new THREE.MeshStandardMaterial({ color: '#59616b', roughness: .8, metalness: .2, side: THREE.DoubleSide });
  const fach = new THREE.Mesh(new THREE.CylinderGeometry(120, 120, 34, 96, 1, true), mF); fach.position.set(0, 17, 290); S.add(fach);
  const mC = new THREE.MeshStandardMaterial({ color: '#3a4048', roughness: .7 });
  for (let i = 0; i < 40; i++) { const a = Math.PI * (1.15 + i / 40 * .7), col = new THREE.Mesh(new THREE.BoxGeometry(2, 40, 2), mC); col.position.set(Math.cos(a) * 119, 20, 290 + Math.sin(a) * 119); S.add(col); }
}
function techoETFE() {
  // techo de U.S. Bank: paneles translúcidos (ETFE) que dejan pasar el día + armaduras oscuras
  const cv = document.createElement('canvas'); cv.width = 2048; cv.height = 1536; const g = cv.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 2048, 0); gr.addColorStop(0, '#f4f8fc'); gr.addColorStop(.55, '#e2ecf6'); gr.addColorStop(1, '#9aa6b2');
  g.fillStyle = gr; g.fillRect(0, 0, 2048, 1536);
  g.fillStyle = '#3a414a'; for (let x = 0; x < 2048; x += 128) g.fillRect(x, 0, 10, 1536); for (let y = 0; y < 1536; y += 96) g.fillRect(0, y, 2048, 5);
  g.fillStyle = '#20252b'; for (const y of [380, 760, 1140]) g.fillRect(0, y - 14, 2048, 28);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  return new THREE.MeshBasicMaterial({ map: t, side: THREE.DoubleSide, fog: false });
}
function cieloDia(c) {
  // entorno de cielo de día (reflejos en cascos y tela) por PMREM de una esfera degradada
  const es = new THREE.Scene();
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: {},
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying vec3 vP; void main(){ float h = vP.y; vec3 a = vec3(.42, .55, .36), b = vec3(.93, .95, .97), t = vec3(.62, .78, 1.); '
      + 'vec3 col = h < 0. ? mix(b, a, clamp(-h * 3., 0., 1.)) : mix(b, t, clamp(h * 1.6, 0., 1.)); col += vec3(1., .95, .85) * pow(max(dot(vP, normalize(vec3(-.4, .75, .3))), 0.), 64.) * 6.; gl_FragColor = vec4(col, 1.); }' });
  es.add(new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24), m));
  const pm = new THREE.PMREMGenerator(A.renderer); A.scene.environment = pm.fromScene(es, .02).texture;
  A.scene.traverse(o => { if (o.material && o.material.isMeshStandardMaterial) o.material.envMapIntensity = c.entornoK ?? .4; });
}

// ======================================================================================================== JUGADORES
// Equipo: {camiseta, numero, contorno, pantalon, franjaPantalon, casco, franjaCasco, mascara, medias, guantes, tacos}
// Jugador: {id, eq, num, nombre, pos ('QB','RB','WR','TE','OL','DL','LB','DB'), talla ('linea'|'normal'|'ligero'), piel,
//           ruta: [[t, x, z], …] (yardas, t de la JUGADA), poses: [[t, 'pose', {param}], …], mira: [[t, ángulo° | [x, z]], …]}
// Poses: erguido, stance3, stance2, escopeta, centro, listo (LB/DB), corre (sale de la velocidad), lanza, atrapa, bloquea,
// pitch, recibe, celebra, apunta. `p` (0-1) de las poses de acción avanza con `dur` desde su t.
const L1 = .45, L2 = .47, PIE = .07;          // muslo, pierna, pie (m)
async function capaJugadores(c) {
  const S = A.scene;
  if (c.reloj) { const kr = c.reloj; RELOJ = t => lineal(kr, t); }
  const equipos = c.equipos || {};
  // modelo detallado (GLB con esqueleto Rigify; 20-dic: «jugador_22654», Hikky, CC-BY): el muñeco procedural sigue como
  // ESQUELETO GUÍA (poses, carrera, manos) y el modelo copia su rotación hueso a hueso; árbitros y `j.procedural` = muñeco
  let GLB = null; const FICHAS = c.fichas !== false;
  if (c.modelo && !FICHAS) GLB = await new A.GLTFLoader().loadAsync(c.modelo);
  for (const j of (c.jugadores || [])) {
    const eq = equipos[j.eq] || {};
    const J = construirJugador(j, eq);
    if (FICHAS && !j.bronce) fichaJugador(J, j, eq, c);
    else if (GLB && !eq.gorra && !j.procedural) vestirModelo(J, GLB, j, eq);
    S.add(J.raiz);
    JUG[j.id] = J;
    if (j.reloj) J.relojPropio = j.reloj;      // reloj propio (escena → su t): gestos antes del snap con la jugada congelada
    A.anclasDef['j_' + j.id] = () => J.cabezaMundo();
  }
  // balón
  const bal = construirBalon(); S.add(bal.g);
  const segs = c.balon || [];
  const estela = crearEstela(c.estelaColor || '#e9fbff');
  S.add(estela.m);
  // `aparece` / `desaparece` (t de ESCENA) por jugador: se materializa de abajo arriba con una columna de luz de su color holo
  const colAp = new THREE.CylinderGeometry(.55, .55, 2.6, 32, 1, true); colAp.translate(0, 1.3, 0);
  for (const j of (c.jugadores || [])) {
    if (j.aparece == null && j.desaparece == null) continue;
    const J = JUG[j.id], col = new THREE.Color(j.colorAparece || (j.eq === (c.ofensiva || 'PHI') ? '#29d3ff' : '#ff7a1a'));
    const m = new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending,
      blendSrc: THREE.SrcAlphaFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor });
    const haz = new THREE.Mesh(colAp, m); S.add(haz);
    J.aparicion = t => {
      const k = j.aparece == null ? 1 : cl((t - j.aparece) / .45), d = j.desaparece == null ? 1 : cl((j.desaparece - t) / .35), v = Math.min(k, d);
      const b0 = J.escala0 ?? (J.escala0 = J.raiz.scale.x); J.raiz.visible = v > 0; J.raiz.scale.set(b0, b0 * Math.max(.02, sst(v)), b0);
      const f = j.aparece == null ? 0 : Math.max(0, 1 - Math.abs(t - j.aparece - .3) / .55);
      haz.visible = f > 0; m.opacity = .55 * f; const [x, z] = J.posEn(tJ(J, t)); haz.position.set(x, 0, z); haz.scale.set(1, .4 + .6 * cl((t - j.aparece) / .4), 1);
    };
  }
  const patadas = FICHAS && c.patadas !== false ? patadasPasto(c.jugadores || []) : null, anillos = FICHAS ? anillosAtrapada(segs) : null;
  A.actualizables.push(t => {
    const tj = RELOJ(t);
    for (const J of Object.values(JUG)) { J.poner(J.relojPropio ? lineal(J.relojPropio, t) : tj); if (J.aparicion) J.aparicion(t); }
    if (patadas) patadas(tj); if (anillos) anillos(tj);
    ponerBalon(bal, segs, tj, estela);
    if (c.balonAparece != null) bal.g.visible = t >= c.balonAparece;
  });
  A.anclasDef['balon'] = () => bal.g.position.clone();
}

function texJersey(j, eq) {
  const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 512; const g = cv.getContext('2d');
  g.fillStyle = eq.camiseta || '#ffffff'; g.fillRect(0, 0, 1024, 512);
  if (eq.rayas) { g.fillStyle = eq.rayas; for (let x = 0; x < 1024; x += 64) g.fillRect(x, 0, 30, 512); }   // árbitro: rayas verticales
  if (eq.franjaManga) { g.fillStyle = eq.franjaManga; g.fillRect(0, 20, 1024, 18); }
  // costuras laterales sutiles
  g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(0, 0, 1024, 512 * .04);
  for (const u of [0, .5]) { g.fillStyle = 'rgba(0,0,0,.07)'; g.fillRect(u * 1024 - 6, 0, 12, 512); }
  const num = String(j.num ?? '');
  const dib = (cx, cy, alto, sombra) => {
    g.save(); g.font = `900 ${alto}px "Arial Black", Impact, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
    const w = g.measureText(num).width, sx = Math.min(1, 230 / w) * .82; g.translate(cx, cy); g.scale(sx, 1);
    g.lineJoin = 'round';
    if (eq.contorno2) { g.strokeStyle = eq.contorno2; g.lineWidth = 30; g.strokeText(num, 0, 0); }
    if (eq.contorno) { g.strokeStyle = eq.contorno; g.lineWidth = 16; g.strokeText(num, 0, 0); }
    g.fillStyle = eq.numero || '#004c54'; g.fillText(num, 0, 0); g.restore();
  };
  dib(256, 300, 270);           // delante (u .25)
  dib(768, 316, 300);           // detrás (u .75)
  if (j.nombre) {               // nombre en la espalda
    g.save(); g.font = '800 46px "Arial Black", Impact, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.translate(768, 112); const w = g.measureText(j.nombre.toUpperCase()).width; g.scale(Math.min(1, 300 / w), 1);
    g.fillStyle = eq.numero || '#004c54'; g.fillText(j.nombre.toUpperCase(), 0, 0); g.restore();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function texManga(j, eq) {      // número de la manga/hombro (TV numbers)
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128; const g = cv.getContext('2d');
  g.fillStyle = eq.camiseta || '#fff'; g.fillRect(0, 0, 256, 128);
  if (eq.franjaManga) { g.fillStyle = eq.franjaManga; g.fillRect(0, 100, 256, 14); }
  g.font = '900 70px "Arial Black", Impact, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const x of [64, 192]) { g.save(); g.translate(x, 56); g.scale(.75, 1); if (eq.contorno) { g.strokeStyle = eq.contorno; g.lineWidth = 8; g.strokeText(String(j.num), 0, 0); } g.fillStyle = eq.numero || '#004c54'; g.fillText(String(j.num), 0, 0); g.restore(); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}

// tela de malla del jersey (agujeritos en rombo) como relieve; una sola textura para todos
let _malla = null;
function MALLA() {
  if (_malla) return _malla;
  const cv = document.createElement('canvas'); cv.width = cv.height = 64; const g = cv.getContext('2d');
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, 64, 64); g.fillStyle = '#5a5a5a';
  for (let y = 0; y < 64; y += 8) for (let x = (y / 8) % 2 ? 4 : 0; x < 64; x += 8) { g.beginPath(); g.arc(x + 2, y + 2, 1.6, 0, Math.PI * 2); g.fill(); }
  _malla = new THREE.CanvasTexture(cv); _malla.wrapS = _malla.wrapT = THREE.RepeatWrapping; _malla.repeat.set(26, 12); return _malla;
}

function construirJugador(j, eq) {
  const talla = j.talla || ({ OL: 'linea', DL: 'linea' }[j.pos] || 'normal');
  const AN = { linea: 1.2, normal: 1.0, ligero: .92 }[talla], AL = { linea: 1.03, normal: 1.0, ligero: .98 }[talla] * (j.alto || 1);
  const mat = (col, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: col, roughness: .62, metalness: 0 }, o));
  const piel = mat(j.piel || '#7a4e33', { roughness: .55 });
  const tela = (map) => new THREE.MeshPhysicalMaterial({ color: '#ffffff', map, roughness: .78, sheen: .6, sheenRoughness: .5, sheenColor: new THREE.Color('#ffffff'), bumpMap: MALLA(), bumpScale: .6 });
  const mCam = tela(texJersey(j, eq));
  const mManga = tela(texManga(j, eq));
  const mPant = new THREE.MeshPhysicalMaterial({ color: eq.pantalon || '#e8e8e8', roughness: .5, sheen: .5, sheenRoughness: .4, sheenColor: new THREE.Color('#ffffff') });
  const mMed = mat(eq.medias || '#004c54', { roughness: .8 });
  const mCasco = new THREE.MeshPhysicalMaterial({ color: eq.casco || '#004c54', roughness: .3, metalness: eq.cascoMetal ?? .35, clearcoat: 1, clearcoatRoughness: .08 });
  const mMasc = mat(eq.mascara || '#1b1b1b', { roughness: .4, metalness: .3 });
  const mGuan = mat(eq.guantes || '#1a1a1a', { roughness: .7 });
  const mTaco = mat(eq.tacos || '#111111', { roughness: .5 });
  const sh = m => { m.castShadow = true; m.receiveShadow = true; return m; };
  const cap = (r, l, m) => { const g = new THREE.CapsuleGeometry(r, l, 8, 20); g.translate(0, -l / 2 - r * .3, 0); return sh(new THREE.Mesh(g, m)); };
  const G = () => new THREE.Group();

  const raiz = G(); raiz.scale.setScalar(M * AL);       // trabaja en metros
  const pelvis = G(); raiz.add(pelvis);
  const cadera = sh(new THREE.Mesh(new THREE.SphereGeometry(.17 * AN, 16, 12), mPant)); cadera.scale.set(1.05, .78, .78); pelvis.add(cadera);
  // torso
  const torso = G(); pelvis.add(torso);
  const pecho = G(); pecho.position.y = .06; torso.add(pecho);
  const tg = new THREE.CylinderGeometry(.205 * AN, .165 * AN, .52, 28, 6); tg.translate(0, .26, 0);
  const tm = sh(new THREE.Mesh(tg, mCam)); tm.rotation.y = -Math.PI / 2; const tz = G(); tz.scale.z = .66; tz.add(tm); pecho.add(tz);
  if (talla === 'linea') { const pan = sh(new THREE.Mesh(new THREE.SphereGeometry(.2, 16, 12), mCam)); pan.scale.set(1.05, .9, .85); pan.position.set(0, .14, .05); pecho.add(pan); }
  const hombreras = sh(new THREE.Mesh(new THREE.SphereGeometry(.3 * AN, 24, 12, 0, Math.PI * 2, 0, Math.PI * .55), mManga));
  hombreras.scale.set(1, .55, .66); hombreras.position.y = .5; if (!eq.gorra) pecho.add(hombreras);
  const cuello = sh(new THREE.Mesh(new THREE.CylinderGeometry(.065, .075, .12, 12), piel)); cuello.position.y = .6; pecho.add(cuello);
  // cabeza + casco
  const cabeza = G(); cabeza.position.y = .66; pecho.add(cabeza);
  const cara = sh(new THREE.Mesh(new THREE.SphereGeometry(.105, 16, 12), piel)); cara.position.set(0, .1, .03); cara.scale.set(.92, 1.1, 1); cabeza.add(cara);
  const casco = sh(new THREE.Mesh(new THREE.SphereGeometry(.15, 28, 20, 0, Math.PI * 2, 0, Math.PI * .62), mCasco));
  casco.scale.set(.98, 1.04, 1.16); casco.position.set(0, .1, -.015);
  if (eq.gorra) {   // árbitro: gorra con visera en vez de casco (y sin máscara)
    const mG = mat(eq.gorra, { roughness: .7 });
    const copa = sh(new THREE.Mesh(new THREE.SphereGeometry(.112, 20, 12, 0, Math.PI * 2, 0, Math.PI * .5), mG)); copa.position.set(0, .14, 0); cabeza.add(copa);
    const visera = sh(new THREE.Mesh(new THREE.CylinderGeometry(.085, .085, .012, 20, 1, false, -Math.PI / 2, Math.PI), mG)); visera.position.set(0, .14, .07); cabeza.add(visera);
  } else cabeza.add(casco);
  // oreja/mandíbula del casco (lados que bajan) + franja
  if (!eq.gorra) for (const s of [1, -1]) { const lado = sh(new THREE.Mesh(new THREE.SphereGeometry(.07, 12, 10), mCasco)); lado.scale.set(.6, 1.1, 1.1); lado.position.set(s * .12, .03, .01); cabeza.add(lado); }
  if (eq.franjaCasco) { const fr = sh(new THREE.Mesh(new THREE.TorusGeometry(.155, .012, 6, 24, Math.PI * 1.1), mat(eq.franjaCasco, { roughness: .3 }))); fr.rotation.set(0, Math.PI / 2, Math.PI * -.05); fr.scale.set(1, 1.05, 1.16); fr.position.set(0, .1, -.015); cabeza.add(fr); }
  // máscara: 3 barras horizontales en arco + 2 verticales
  if (!eq.gorra) for (const [y, r] of [[.11, .145], [.05, .15], [-.01, .14]]) {
    const b = sh(new THREE.Mesh(new THREE.TorusGeometry(r, .0085, 6, 20, Math.PI * .72), mMasc));
    b.rotation.set(Math.PI / 2, 0, Math.PI * .14); b.position.set(0, y, .03); b.scale.set(1, 1.05, 1); cabeza.add(b);
  }
  if (!eq.gorra) for (const s of [1, -1]) { const v = sh(new THREE.Mesh(new THREE.CylinderGeometry(.008, .008, .14, 6), mMasc)); v.position.set(s * .045, .05, .17); cabeza.add(v); }
  // brazos
  const brazo = s => {
    const hom = G(); hom.position.set(s * .225 * AN, .47, 0); pecho.add(hom);
    const manga = sh(new THREE.Mesh(new THREE.CylinderGeometry(.075 * AN, .07 * AN, .16, 14), mManga)); manga.position.y = -.06; hom.add(manga);
    hom.add(cap(.052 * AN, .2, piel));
    const codo = G(); codo.position.y = -.32; hom.add(codo);
    codo.add(cap(.045 * AN, .21, piel));
    const mano = G(); mano.position.y = -.3; codo.add(mano);
    const mg = sh(new THREE.Mesh(new THREE.SphereGeometry(.05, 12, 10), mGuan)); mg.scale.set(.8, 1.25, .55); mg.position.y = -.04; mano.add(mg);
    return { hom, codo, mano };
  };
  const BR = brazo(-1), BL = brazo(1);      // derecho = -X (mira a +Z)
  // piernas
  const pierna = s => {
    const cad = G(); cad.position.set(s * .1 * AN, -.04, 0); pelvis.add(cad);
    const mus = cap(.085 * AN, L1 - .1, mPant); cad.add(mus);
    const rod = G(); rod.position.y = -L1; cad.add(rod);
    const rodP = sh(new THREE.Mesh(new THREE.SphereGeometry(.07 * AN, 12, 10), mPant)); rod.add(rodP);
    rod.add(cap(.058 * AN, L2 - .1, mMed));
    const tob = G(); tob.position.y = -L2; rod.add(tob);
    const pie = sh(new THREE.Mesh(new THREE.BoxGeometry(.1, .07, .27), mTaco)); pie.position.set(0, -.03, .06); tob.add(pie);
    return { cad, rod, tob };
  };
  const PR = pierna(-1), PL = pierna(1);

  // ---------- recorrido (Hermite por tiempo) y orientación
  const R = (j.ruta && j.ruta.length) ? j.ruta : [[0, 0, 0]];
  const pos = t => {
    if (t <= R[0][0]) return [R[0][1], R[0][2]];
    if (t >= R[R.length - 1][0]) { const q = R[R.length - 1]; return [q[1], q[2]]; }
    let i = 0; while (t > R[i + 1][0]) i++;
    const a = R[i], b = R[i + 1], dt = b[0] - a[0], s = (t - a[0]) / dt;
    const tan = k => {              // tangente (yd/s) en la clave k: Catmull-Rom por tiempo, 0 en las paradas
      const p = R[k - 1], n = R[k + 1]; if (!p || !n) return [0, 0];
      if (j.lineal) return [0, 0];
      const vx = (n[1] - p[1]) / (n[0] - p[0]), vz = (n[2] - p[2]) / (n[0] - p[0]);
      const quieto = (R[k][1] === p[1] && R[k][2] === p[2]) || (R[k][1] === n[1] && R[k][2] === n[2]);
      return quieto ? [0, 0] : [vx, vz];
    };
    const [m0x, m0z] = tan(i), [m1x, m1z] = tan(i + 1);
    const h00 = 2 * s ** 3 - 3 * s ** 2 + 1, h10 = s ** 3 - 2 * s ** 2 + s, h01 = -2 * s ** 3 + 3 * s ** 2, h11 = s ** 3 - s ** 2;
    return [h00 * a[1] + h10 * dt * m0x + h01 * b[1] + h11 * dt * m1x, h00 * a[2] + h10 * dt * m0z + h01 * b[2] + h11 * dt * m1z];
  };
  // muestreo: velocidad, distancia recorrida (fase de carrera) y rumbo suavizado
  const T0 = Math.min(R[0][0], 0) - 1, T1 = R[R.length - 1][0] + 4, DT = 1 / 120, NS = Math.ceil((T1 - T0) / DT) + 1;
  const vel = new Float32Array(NS), dist = new Float32Array(NS), rumbo = new Float32Array(NS);
  let prev = pos(T0), d = 0, yaw = (j.rumbo0 ?? 0) * Math.PI / 180;
  for (let i = 0; i < NS; i++) {
    const p = pos(T0 + i * DT), dx = p[0] - prev[0], dz = p[1] - prev[1], ds = Math.hypot(dx, dz);
    d += ds; dist[i] = d; vel[i] = ds / DT;
    if (ds / DT > .6) { const obj = Math.atan2(dx, dz); let dd = obj - yaw; dd = Math.atan2(Math.sin(dd), Math.cos(dd)); yaw += dd * Math.min(1, DT * 9); }
    rumbo[i] = yaw; prev = p;
  }
  const muestra = (arr, t) => { const f = cl((t - T0) / DT, 0, NS - 1), i = Math.floor(f), k = f - i; return arr[i] * (1 - k) + arr[Math.min(i + 1, NS - 1)] * k; };
  const velS = t => { let s = 0; for (let k = -6; k <= 6; k++) s += muestra(vel, t + k * DT * 2); return s / 13; };
  const MIRA = j.mira || null;
  const anguloMira = t => {
    if (!MIRA) return null;
    let q = null; for (const m of MIRA) if (t >= m[0]) q = m;
    if (!q || q[1] === null) return null;
    if (Array.isArray(q[1])) { const p = pos(t); return Math.atan2(q[1][0] - p[0], q[1][1] - p[1]); }
    return q[1] * Math.PI / 180;
  };
  const POS = (j.poses && j.poses.length) ? j.poses : [[-99, 'erguido']];
  const poseEn = t => {
    let i = 0; while (i < POS.length - 1 && t >= POS[i + 1][0]) i++;
    return i;
  };
  // ---------- poses → ángulos (rad). Convenio: hip/sh < 0 = hacia delante; knee > 0 dobla; el < 0 dobla; lean > 0 = al frente
  const Z = () => ({ lean: 0, twist: 0, roll: 0, hipL: 0, hipR: 0, kneeL: .08, kneeR: .08, shL: .05, shR: .05, abL: .14, abR: .14, rotL: 0, rotR: 0,
                      elL: -.25, elR: -.25, head: 0, headY: 0, abhL: 0, abhR: 0, alzaL: 0, alzaR: 0 });
  const poses = {
    erguido: () => Object.assign(Z(), { kneeL: .15, kneeR: .15, hipL: -.08, hipR: -.08, lean: .05 }),
    stance3: (p, prm) => { const m = prm.mano === 'L' ? 'L' : 'R', o = m === 'L' ? 'R' : 'L';
      return Object.assign(Z(), { lean: 1.56, hipL: -1.42, hipR: -1.22, kneeL: 2.15, kneeR: 1.9, abhL: .2, abhR: .2, ['sh' + m]: -1.82, ['el' + m]: 0, ['ab' + m]: .04,
        ['sh' + o]: -.75, ['el' + o]: -.55, ['ab' + o]: .25, head: -1.05 }); },
    centro: () => Object.assign(Z(), { lean: 1.42, hipL: -1.25, hipR: -1.25, kneeL: 1.92, kneeR: 1.92, abhL: .28, abhR: .28, shL: -1.3, shR: -1.4, elL: -.1, elR: -.05, abL: .08, abR: .05, head: -1.0 }),
    stance2: () => Object.assign(Z(), { lean: .55, hipL: -.75, hipR: -.35, kneeL: .9, kneeR: .65, shL: -.25, shR: .35, elL: -.9, elR: -.9, head: -.45 }),
    escopeta: () => Object.assign(Z(), { lean: .32, hipL: -.4, hipR: -.4, kneeL: .55, kneeR: .55, abhL: .1, abhR: .1, shL: -.5, shR: -.5, elL: -1.2, elR: -1.2, abL: .3, abR: .3, head: -.25 }),
    manosRodillas: () => Object.assign(Z(), { lean: .7, hipL: -.65, hipR: -.65, kneeL: .7, kneeR: .7, abhL: .12, abhR: .12, shL: -.05, shR: -.05, elL: -.1, elR: -.1, abL: .25, abR: .25, head: -.6 }),
    listo: () => Object.assign(Z(), { lean: .45, hipL: -.6, hipR: -.6, kneeL: .85, kneeR: .85, abhL: .16, abhR: .16, shL: -.35, shR: -.35, elL: -1.3, elR: -1.3, abL: .2, abR: .2, head: -.35 }),
    bloquea: (p) => { const f = Math.sin(p * 9) * .12; return Object.assign(Z(), { lean: .6, hipL: -.7 + f, hipR: -.5 - f, kneeL: .95, kneeR: .8, abhL: .14, abhR: .14, shL: -1.15, shR: -1.15, elL: -.45, elR: -.45, abL: .12, abR: .12, head: -.35 }); },
    pitch: (p) => { const s = sst(p); return Object.assign(Z(), { lean: .35, hipL: -.5, hipR: -.2, kneeL: .7, kneeR: .5, shR: lerp(-.6, -1.2, s), abR: lerp(.3, 1.0, s), elR: lerp(-1.2, -.15, s), shL: -.3, elL: -1.0, twist: lerp(.0, .5, s) }); },
    recibe: (p) => Object.assign(Z(), { lean: .35, hipL: -.5, hipR: -.3, kneeL: .6, kneeR: .5, shL: -.9, shR: -.9, elL: -.9, elR: -.9, abL: .15, abR: .15, head: -.2 }),
    lanza: (p) => {      // 0-.45 armado · .45-.7 latigazo · .7-1 seguimiento (diestro)
      const a = sst(p / .45), b = sst((p - .45) / .25), cc = sst((p - .7) / .3);
      return Object.assign(Z(), {
        lean: lerp(.1, .05, a) + b * .35 - cc * .05, twist: lerp(0, -.75, a) + b * 1.2 - cc * .1,
        hipL: lerp(-.1, -.55, a) - b * .1, hipR: lerp(-.1, .25, a), kneeL: .3 + .2 * a, kneeR: .35,
        shR: lerp(.1, .25, a) - b * 1.5 - cc * .3, abR: lerp(.2, 1.45, a) - b * .65 - cc * .45, rotR: lerp(0, -1.3, a) + b * 1.0 + cc * .3, elR: lerp(-.3, -1.55, a) + b * 1.35,
        shL: lerp(.05, -1.35, a) + b * 1.0 + cc * .25, abL: lerp(.15, .35, a), elL: lerp(-.3, -.25, a) - b * .9, head: -.05 });
    },
    atrapa: (p) => { const s = sst(p / .5), r = sst((p - .55) / .45);
      return Object.assign(Z(), { lean: .2 + .1 * r, twist: .3 * s * (1 - r), hipL: -.55 * s * (1 - r) - .15, hipR: -.15, kneeL: .3 + .7 * s * (1 - r), kneeR: .3,
        shL: lerp(-.4, -1.2, s) + r * .75, shR: lerp(-.4, -1.2, s) + r * .75, elL: lerp(-.9, -1.15, s) - r * .75, elR: lerp(-.9, -1.15, s) - r * .75,
        abL: lerp(.2, .32, s) - r * .1, abR: lerp(.2, .32, s) - r * .1, rotL: .35 * s, rotR: .35 * s, head: lerp(-.1, -.3, s) }); },
    celebra: (p) => { const s = sst(p / .4); return Object.assign(Z(), { lean: -.1 * s, kneeL: .2, kneeR: .2, shL: -2.9 * s, shR: -2.9 * s, abL: .35, abR: .35, elL: -.2, elR: -.2, head: .3 * s }); },
    platica: (p) => { const g = Math.sin(p * 5) * .12; return Object.assign(Z(), { kneeL: .12, kneeR: .2, hipL: -.06, hipR: -.12, lean: .08, shL: -.55 + g, abL: .3, elL: -1.35, rotL: .4, shR: .05, elR: -.3, head: -.05, headY: .1 }); },
    cascoMano: () => Object.assign(Z(), { kneeL: .14, kneeR: .14, hipL: -.06, hipR: -.06, lean: .04, shR: -.12, abR: .22, elR: -.75, rotR: .3, shL: .04, elL: -.25, head: -.05 }),
    apunta: (p) => Object.assign(Z(), { lean: .1, kneeL: .2, kneeR: .2, shR: -1.45, abR: .2, elR: -.1, shL: .1, elL: -.4, head: 0 }),
    corre: () => Z(),
  };
  const ANG = Object.keys(Z());
  const mezcla = (a, b, s) => { const o = {}; for (const k of ANG) o[k] = lerp(a[k], b[k], s); return o; };
  const evalPose = (q, t) => { const [tq, nom, prm = {}] = q; const f = poses[nom] || poses.erguido; return f(cl((t - tq) / (prm.dur || .6)), prm); };
  const carrera = (t, v, retro) => {       // ciclo de carrera procedural, amplitud con la velocidad (yd/s)
    const s = cl(v / 8.5), ph = (muestra(dist, t) / (1.6 + 1.3 * s)) * Math.PI * 2 * (retro ? -1 : 1);
    const Aa = .25 + .75 * s, sn = Math.sin(ph), cs = Math.cos(ph);
    const flex = k => .22 + (.4 + 1.25 * s) * Math.pow(Math.max(0, k), 1.4);
    return Object.assign(Z(), {
      lean: retro ? .25 : .12 + .3 * s, twist: .14 * sn * s, hipL: -Aa * sn - .15, hipR: Aa * sn - .15,
      kneeL: flex(cs), kneeR: flex(-cs), shL: Aa * .95 * sn, shR: -Aa * .95 * sn, elL: -1.35 - .25 * s, elR: -1.35 - .25 * s,
      abL: .16, abR: .16, head: -.15 * s, bob: .035 * Math.abs(Math.cos(ph)) * s });
  };
  // ---------- aplicar
  const aplicar = (p) => {
    torso.rotation.set(p.lean, p.twist, p.roll, 'YXZ'); torso.rotation.order = 'XYZ';
    cabeza.rotation.set(-p.lean * .55 - p.head * .3 + (p.head < 0 ? -p.head * .2 : 0) + p.head * 0 + (p.lean > .9 ? -p.lean * .25 : 0), p.headY, 0);
    BL.hom.rotation.set(p.shL, p.rotL, p.abL, 'ZXY'); BR.hom.rotation.set(p.shR, -p.rotR, -p.abR, 'ZXY');
    BL.codo.rotation.set(p.elL, 0, 0); BR.codo.rotation.set(p.elR, 0, 0);
    PL.cad.rotation.set(p.hipL, 0, p.abhL); PR.cad.rotation.set(p.hipR, 0, -p.abhR);
    PL.rod.rotation.set(p.kneeL, 0, 0); PR.rod.rotation.set(p.kneeR, 0, 0);
    PL.tob.rotation.set(-(p.hipL + p.kneeL) * .85, 0, 0); PR.tob.rotation.set(-(p.hipR + p.kneeR) * .85, 0, 0);
    const alto = k => L1 * Math.cos(p['hip' + k]) * Math.cos(p['abh' + k]) + L2 * Math.cos(p['hip' + k] + p['knee' + k]);
    pelvis.position.y = Math.max(alto('L'), alto('R')) + PIE + .04 + (p.bob || 0);
  };
  const J = { raiz, cabeza, BR, BL, def: j, grupos: { pelvis, torso, pecho, cabeza, BL, BR, PL, PR }, AN, aplicarCero: () => aplicar(Z()) };
  J.poner = (t) => {
    const [x, z] = pos(t); raiz.position.set(x, j.y || 0, z);
    const v = velS(t);
    const ma = anguloMira(t); let ry = muestra(rumbo, t);
    let retro = false;
    if (ma !== null) { if (v > .6) { const d = Math.cos(ma - ry); retro = d < -.2; } ry = ma; }
    raiz.rotation.y = ry;
    const i = poseEn(t), q = POS[i], nom = q[1];
    let p = nom === 'corre' ? carrera(t, v, retro) : evalPose(q, t);
    const tq = q[0], bl = (q[2] && q[2].mezcla) || .22;
    if (i > 0 && t - tq < bl) {
      const q0 = POS[i - 1], p0 = q0[1] === 'corre' ? carrera(tq, velS(tq), retro) : evalPose(q0, tq);
      p = mezcla(p0, p, sst((t - tq) / bl));
    }
    // locomoción encima de una pose de acción (lanzar corriendo, atrapar en carrera): piernas del ciclo si se mueve
    if (nom !== 'corre' && v > 1.2 && !(q[2] && q[2].quieto)) {
      const r = carrera(t, v, retro), k = cl((v - 1.2) / 2.5);
      for (const kk of ['hipL', 'hipR', 'kneeL', 'kneeR', 'abhL', 'abhR']) p[kk] = lerp(p[kk], r[kk], k);
      p.bob = r.bob * k;
    }
    aplicar(p);
  };
  J.posEn = t => pos(t);
  J.manoMundo = (lado = 'R') => { raiz.updateMatrixWorld(true); return (lado === 'L' ? BL : BR).mano.getWorldPosition(new THREE.Vector3()); };
  J.manosMundo = () => { raiz.updateMatrixWorld(true); return BL.mano.getWorldPosition(new THREE.Vector3()).add(BR.mano.getWorldPosition(new THREE.Vector3())).multiplyScalar(.5); };
  J.cabezaMundo = () => { raiz.updateMatrixWorld(true); return cabeza.localToWorld(new THREE.Vector3(0, .12, 0)); };
  J.pechoMundo = () => { raiz.updateMatrixWorld(true); return pecho.localToWorld(new THREE.Vector3(0, .3, .2)); };
  J.poseNom = t => POS[poseEn(t)][1];     // fichas: se agachan en el stance y pulsan en el snap
  return J;
}

// ---------- modelo detallado sobre el esqueleto guía
const _texCache = {};
function texUniforme(img, j, eq) {
  // ROUPA_Color (2048²): jersey delante/detrás a la derecha (número «21»), pantalón a la izquierda abajo, mangas arriba a la derecha.
  // negro → color del equipo, blanco → acento; se tapa el «21» y se pinta el número del jugador (Bahnschrift, la del canal)
  const clave = [eq.camiseta, eq.camisetaK, eq.pantalon, eq.numero, eq.acento, j.num].join('|');
  if (_texCache[clave]) return _texCache[clave];
  const N = 2048, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d');
  g.drawImage(img, 0, 0, N, N);
  const id = g.getImageData(0, 0, N, N), d = id.data, C = h => { const c = new THREE.Color(h); return [c.r * 255, c.g * 255, c.b * 255]; };
  const kc = eq.camisetaK ?? 1, cam = C(eq.camiseta || '#ffffff').map(v => Math.min(255, v * kc)),   // albedo: el verde oscuro se lee VERDE al sol
   acc = C(eq.acento || eq.numero || '#0b2347'), pan = C(eq.pantalon || '#e8e8e8'), panA = C(eq.pantalonFranja || eq.acento || eq.numero || '#0b2347');
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const o = (y * N + x) * 4; const v = Math.min(1, Math.max(0, ((d[o] + d[o + 1] + d[o + 2]) / 3 - 22) / 200));
    const enPant = x < N * .55 && y > N * .24, a = enPant ? pan : cam, b = enPant ? panA : acc;
    const sh = (enPant ? .93 : .92) + (enPant ? .07 : .08) * Math.min(1, ((d[o] + d[o + 1] + d[o + 2]) / 3) / 40);   // conserva algo del sombreado pintado
    d[o] = (a[0] + (b[0] - a[0]) * v) * (v > .5 ? 1 : sh); d[o + 1] = (a[1] + (b[1] - a[1]) * v) * (v > .5 ? 1 : sh); d[o + 2] = (a[2] + (b[2] - a[2]) * v) * (v > .5 ? 1 : sh);
  }
  g.putImageData(id, 0, 0);
  const num = String(j.num ?? '');
  for (const [x0, y0, x1, y1, cy] of [[1318, 770, 1842, 1110, 940], [1318, 1440, 1842, 1790, 1612]]) {
    g.fillStyle = eq.camiseta || '#ffffff'; g.fillRect(x0, y0, x1 - x0, y1 - y0);
    if (!num) continue;
    g.save(); g.font = '700 300px "Bahnschrift", "Arial Black", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    const w = g.measureText(num).width; g.translate((x0 + x1) / 2, cy); g.scale(Math.min(1, 420 / w), 1.05); g.lineJoin = 'round';
    if (eq.contorno) { g.strokeStyle = eq.contorno; g.lineWidth = 18; g.strokeText(num, 0, 0); }
    g.fillStyle = eq.numero || '#004c54'; g.fillText(num, 0, 0); g.restore();
  }
  const t = new THREE.CanvasTexture(cv); t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return (_texCache[clave] = t);
}
let _bronce = null;
function BRONCE() {    // bronce con pátina (estatua, br13): metálico .9, rugosidad .35, tono #8C6A3F; manchas verdosas en el mapa
  if (_bronce) return _bronce;
  const N = 512, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d'), r = A.rnd(77);
  g.fillStyle = '#8c6a3f'; g.fillRect(0, 0, N, N);
  for (let i = 0; i < 260; i++) { const x = r() * N, y = r() * N, rr = 6 + r() * 40; const gr = g.createRadialGradient(x, y, 0, x, y, rr);
    const c = r() < .35 ? 'rgba(74,110,88,' : (r() < .5 ? 'rgba(60,40,22,' : 'rgba(176,138,84,'); gr.addColorStop(0, c + (.25 + r() * .25) + ')'); gr.addColorStop(1, c + '0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2); }
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.wrapS = tx.wrapT = THREE.RepeatWrapping;
  _bronce = new THREE.MeshPhysicalMaterial({ color: '#ffffff', map: tx, metalness: .9, roughness: .35, clearcoat: .2, clearcoatRoughness: .5, envMapIntensity: 1.2 });
  return _bronce;
}
function vestirModelo(J, gltf, j, eq) {
  const SN = n => n.replace(/[.\s]/g, '');
  const inst = A.SkeletonUtils.clone(gltf.scene);
  const bola = inst.getObjectByName('BALL'); if (bola) bola.parent.remove(bola);
  const hueso = n => { let r = null; inst.traverse(o => { if (!r && o.isBone && SN(o.name) === SN(n)) r = o; }); return r; };
  J.raiz.traverse(o => { if (o.isMesh) o.visible = false; });        // el muñeco queda de esqueleto guía
  const ref = new THREE.Color(j.piel || '#7a4e33'), base = new THREE.Color('#c9967e');
  const tintePiel = new THREE.Color(Math.min(1.1, ref.r / base.r), Math.min(1.1, ref.g / base.g), Math.min(1.1, ref.b / base.b));
  inst.traverse(o => {
    if (!o.isMesh) return;
    o.castShadow = o.receiveShadow = true; o.frustumCulled = false;
    const m0 = o.material, n = m0.name || '';
    let m = m0.clone();
    if (/ROUPA/.test(n)) { m = new THREE.MeshPhysicalMaterial({ map: texUniforme(m0.map.image, j, eq), roughness: .6, sheen: .25, sheenRoughness: .6, sheenColor: new THREE.Color('#9aa4a8'), bumpMap: MALLA(), bumpScale: .5, envMapIntensity: .35 }); }
    else if (/^HELMET/.test(n)) { m = new THREE.MeshPhysicalMaterial({ color: eq.casco || '#004c54', roughness: .28, metalness: eq.cascoMetal ?? .35, clearcoat: 1, clearcoatRoughness: .08 }); }
    else if (/FACE_MASK/.test(n)) { m = new THREE.MeshStandardMaterial({ color: eq.mascara || '#1b1b1b', roughness: .4, metalness: .4 }); }
    else if (/CORPO|SOMBRANCELHA|LUVA/.test(n)) { m.color.copy(tintePiel); }
    if (j.bronce) {
      if (/ROUPA/.test(n) && m.map) {     // el uniforme se GRABA en el bronce: dos tonos (lum.) + relieve, así no parece desnudo
        const im = m.map.image, W = im.width, Hh = im.height, cv = document.createElement('canvas'); cv.width = W; cv.height = Hh; const g = cv.getContext('2d');
        g.drawImage(im, 0, 0); const d = g.getImageData(0, 0, W, Hh), a = d.data, rr = A.rnd(5);
        for (let i = 0; i < a.length; i += 4) { const l = (a[i] * .3 + a[i + 1] * .59 + a[i + 2] * .11) / 255, k = .62 + .5 * l, pt = rr() < .02 ? .85 : 1;
          a[i] = Math.min(255, 140 * k * pt); a[i + 1] = Math.min(255, 106 * k); a[i + 2] = Math.min(255, 63 * k * (pt < 1 ? 1.15 : 1)); }
        g.putImageData(d, 0, 0); const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.flipY = m.map.flipY;
        m = new THREE.MeshPhysicalMaterial({ map: tx, bumpMap: tx, bumpScale: 3, metalness: .9, roughness: .38, clearcoat: .2, clearcoatRoughness: .5, envMapIntensity: 1.2 });
      } else m = BRONCE();
      if (j.sinCasco && /^HELMET|FACE_MASK|SOMBRANCELHA/.test(n)) o.visible = false;
    }
    o.material = m;
  });
  J.raiz.add(inst);
  if (j.bronce && j.cascoMano) {        // casco en la mano (estatua): media esfera + barras, colgado de la mano derecha
    const c = new THREE.Group(), b = BRONCE();
    const h = new THREE.Mesh(new THREE.SphereGeometry(.15, 24, 16, 0, Math.PI * 2, 0, Math.PI * .62), b); h.castShadow = true; c.add(h);
    for (const [y, r] of [[-.02, .15], [-.07, .14]]) { const v = new THREE.Mesh(new THREE.TorusGeometry(r, .009, 6, 20, Math.PI * .9), b); v.position.set(0, y, 0); v.rotation.set(Math.PI / 2, 0, Math.PI * .05); c.add(v); }
    c.position.set(.1, -.1, 0); c.rotation.set(0, 0, -Math.PI / 2); J.grupos.BR.mano.add(c);     // de lado, tomado por la máscara
  }
  if (j.bronce && j.gorraBronce) {      // gorra de coach (estatua de Pederson)
    const c = new THREE.Group(), b = BRONCE();
    const cop = new THREE.Mesh(new THREE.SphereGeometry(.135, 20, 12, 0, Math.PI * 2, 0, Math.PI * .5), b); c.add(cop);
    const vis = new THREE.Mesh(new THREE.CylinderGeometry(.11, .11, .012, 20, 1, false, -Math.PI * .45, Math.PI * .9), b); vis.position.set(0, .005, .08); vis.scale.set(1, 1, 1.1); c.add(vis);
    c.traverse(o => { if (o.isMesh) o.castShadow = true; }); c.position.set(0, -.035, -.01); c.scale.setScalar(1.08); J.grupos.cabeza.add(c);
  }
  // ----- calibración: raíz neutra + pose cero del muñeco → corrección por hueso (T-pose → brazos colgando)
  const r = J.raiz, p0 = r.position.clone(), q0 = r.quaternion.clone(), s0 = r.scale.clone();
  r.position.set(0, 0, 0); r.quaternion.identity(); r.scale.set(1, 1, 1); J.aplicarCero(); r.updateMatrixWorld(true);
  const G = J.grupos, ARR = new THREE.Vector3(0, 1, 0), ABA = new THREE.Vector3(0, -1, 0);
  const pares = [['spine', G.pelvis, ARR], ['spine.001', G.torso, ARR], ['spine.002', G.pecho, ARR], ['spine.003', G.pecho, ARR], ['Bone', G.pecho, ARR], ['spine.006', G.cabeza, ARR],
    ['upper_arm.L', G.BL.hom, ABA], ['forearm.L', G.BL.codo, ABA], ['hand.L', G.BL.mano, ABA],
    ['upper_arm.R', G.BR.hom, ABA], ['forearm.R', G.BR.codo, ABA], ['hand.R', G.BR.mano, ABA],
    ['thigh.L', G.PL.cad, ABA], ['shin.L', G.PL.rod, ABA], ['foot.L', G.PL.tob, null],
    ['thigh.R', G.PR.cad, ABA], ['shin.R', G.PR.rod, ABA], ['foot.R', G.PR.tob, null]];
  const lista = [];
  for (const [nb, grp, dir] of pares) {
    const b = hueso(nb); if (!b) continue;
    const Qb = b.getWorldQuaternion(new THREE.Quaternion());
    if (dir) { const db = new THREE.Vector3(0, 1, 0).applyQuaternion(Qb); Qb.premultiply(new THREE.Quaternion().setFromUnitVectors(db, dir)); }
    const C = grp.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(Qb);
    lista.push({ b, grp, C });
  }
  // dedos cerrados (puño con guante)
  inst.traverse(o => { if (o.isBone && /^(f_|thumb)/.test(o.name)) { const k = /thumb/.test(o.name) ? .35 : (/01/.test(o.name) ? .7 : .9); o.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), k)); } });
  const cad = hueso('spine'), cad0 = cad.position.clone(), hP = G.pelvis.position.y;
  const mano = { L: hueso('hand.L'), R: hueso('hand.R') }, cabezaB = hueso('spine.006');
  r.position.copy(p0); r.quaternion.copy(q0); r.scale.copy(s0); r.updateMatrixWorld(true);
  const Qt = new THREE.Quaternion(), Qp = new THREE.Quaternion();
  J.sincronizar = () => {
    cad.position.set(cad0.x, cad0.y * G.pelvis.position.y / hP, cad0.z);
    r.updateMatrixWorld(true);
    for (const { b, grp, C } of lista) {
      grp.getWorldQuaternion(Qt).multiply(C);
      b.parent.getWorldQuaternion(Qp); b.quaternion.copy(Qp.invert().multiply(Qt));
      b.updateMatrixWorld(true);
    }
  };
  const ponerOrig = J.poner;
  J.poner = t => { ponerOrig(t); J.sincronizar(); };
  J.manoMundo = (lado = 'R') => { r.updateMatrixWorld(true); return mano[lado === 'L' ? 'L' : 'R'].localToWorld(new THREE.Vector3(0, .06, 0)); };
  J.manosMundo = () => J.manoMundo('L').add(J.manoMundo('R')).multiplyScalar(.5);
  J.cabezaMundo = () => { r.updateMatrixWorld(true); return cabezaB.localToWorld(new THREE.Vector3(0, .12, 0)); };
  J.modelo = inst;
}

// ======================================================================================================== BALÓN
function construirBalon() {
  const g = new THREE.Group();
  const cuero = new THREE.MeshStandardMaterial({ color: '#6a3519', roughness: .55, metalness: .02 });
  const b = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 18), cuero); b.scale.set(.085 * M, .085 * M, .145 * M); b.castShadow = true; g.add(b);
  const cord = new THREE.MeshStandardMaterial({ color: '#f4f1ea', roughness: .6 });
  const tira = new THREE.Mesh(new THREE.BoxGeometry(.012 * M, .006 * M, .085 * M), cord); tira.position.y = .084 * M; g.add(tira);
  for (let i = -3; i <= 3; i++) { const l = new THREE.Mesh(new THREE.BoxGeometry(.03 * M, .006 * M, .007 * M), cord); l.position.set(0, .085 * M, i * .012 * M); g.add(l); }
  return { g, b };
}
// segmentos: {t0, t1, de: 'id', mano: 'R'|'L'|'dos'} (en mano) · {t0, t1, de: 'id', a: 'id', alto (yd), espiral: true,
// manoDe, manoA} (en vuelo). Antes del primero: en el suelo en `inicio` [x, z]; después del último, donde quedó.
function ponerBalon(B, segs, t, estela) {
  const g = B.g; estela.m.visible = false;
  const manoDe = (id, lado) => { const J = JUG[id]; if (!J) return new THREE.Vector3(); return lado === 'dos' ? J.manosMundo() : J.manoMundo(lado || 'R'); };
  let s = null; for (const q of segs) if (t >= q.t0) s = q;
  if (!s) { const p = segs.inicio || (segs[0] && segs[0].suelo) || [0, 0]; g.position.set(p[0], .1, p[1]); g.rotation.set(0, 0, 0); return; }
  if (s.suelo) { g.position.set(s.suelo[0], .1, s.suelo[1]); return; }
  if (s.cae) {                          // se le cae de las manos (20-dic, T5 Brady): sale de sus manos, toca el pasto y rebota
    const J = JUG[s.de]; if (J) J.poner(s.t0); const p0 = manoDe(s.de, 'dos'); if (J) J.poner(t);
    const u = cl((t - s.t0) / (s.t1 - s.t0)), [cx, cz] = s.cae, k1 = .45;          // 45 % cae, 55 % dos botes
    let y, h;
    if (u < k1) { const v = u / k1; h = v; y = p0.y * (1 - v * v) + .1; }
    else { const v = (u - k1) / (1 - k1); h = 1; y = .1 + Math.abs(Math.sin(v * Math.PI * 2)) * .55 * (1 - v) ; }
    const fx = p0.x + (cx - p0.x) * Math.min(1, u / k1 * .7 + (u > k1 ? (u - k1) / (1 - k1) * .3 : 0)), fz = p0.z + (cz - p0.z) * Math.min(1, u / k1 * .7 + (u > k1 ? (u - k1) / (1 - k1) * .3 : 0));
    g.position.set(fx, y, fz); g.rotation.set(u * 9, u * 4, u * 6); return;
  }
  if (!s.a) {                           // en mano
    const J = JUG[s.de]; const p = manoDe(s.de, s.mano); g.position.copy(p);
    if (J) { g.rotation.set(0, J.raiz.rotation.y, 0); g.rotateX(s.mano === 'dos' ? 0 : -.5); }
    return;
  }
  // en vuelo: punto de salida a t0 y de llegada a t1 (evalúa a cada jugador en ese instante y vuelve a t)
  const reevalua = (id, tt) => { const J = JUG[id]; if (J) J.poner(tt); };
  reevalua(s.de, s.t0); const p0 = manoDe(s.de, s.manoDe); reevalua(s.de, t);
  reevalua(s.a, s.t1); const p1 = manoDe(s.a, s.manoA || 'dos'); reevalua(s.a, t);
  const u = cl((t - s.t0) / (s.t1 - s.t0));
  const arc = uu => { const p = p0.clone().lerp(p1, uu); p.y += 4 * (s.alto ?? 1.5) * uu * (1 - uu); return p; };
  const p = arc(u); g.position.copy(p);
  if (u >= 1) return;
  const q = arc(Math.min(1, u + .01)).sub(p).normalize();
  g.lookAt(p.clone().add(q)); if (s.espiral !== false) g.rotateZ((t - s.t0) * 6.283 * 9);
  // estela: los últimos .35 s del arco
  const n = 24, pts = [];
  for (let i = 0; i < n; i++) { const uu = Math.max(0, u - (n - 1 - i) / (n - 1) * .35 / (s.t1 - s.t0)); pts.push(arc(uu)); }
  estela.poner(pts); estela.m.visible = true;
}
function crearEstela(color) {
  const n = 24, pos = new Float32Array(n * 2 * 3), al = new Float32Array(n * 2), idx = [];
  for (let i = 0; i < n - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  for (let i = 0; i < n; i++) al[i * 2] = al[i * 2 + 1] = i / (n - 1);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('al', new THREE.BufferAttribute(al, 1)); g.setIndex(idx);
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uC: { value: new THREE.Color(color) } },
    vertexShader: 'attribute float al; varying float vA; void main(){ vA = al; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'uniform vec3 uC; varying float vA; void main(){ float a = pow(vA, 1.8) * .9; gl_FragColor = vec4(uC * a, a); }' }));
  m.frustumCulled = false;
  return { m, poner(pts) {
    const cam = A.camera.position;
    for (let i = 0; i < n; i++) {
      const p = pts[i], q = pts[Math.min(i + 1, n - 1)], r = pts[Math.max(i - 1, 0)];
      const tg = q.clone().sub(r).normalize(), vv = cam.clone().sub(p).normalize(), ld = tg.clone().cross(vv).normalize().multiplyScalar(.13 * (.3 + .7 * i / (n - 1)));
      pos.set([p.x + ld.x, p.y + ld.y, p.z + ld.z, p.x - ld.x, p.y - ld.y, p.z - ld.z], i * 6);
    }
    g.attributes.position.needsUpdate = true;
  } };
}

// ======================================================================================================== HOLOGRAMA
// c.items = [{tipo, …}] con t0/t1 (tiempo de ESCENA) y `op` opcional. Tipos:
//  marca   {sigue:'id' | x, z, simbolo 'O'|'X', color, t0, t1, tam}
//  ruta    {puntos:[[x,z],…] | sigue:'id', de, a (t de jugada), t0, dur, color, ancho, punteada, flecha (true), t1}
//  lectura {de:'id', a:'id', t0, t1, color}            línea de lectura (ojos → blanco) punteada que corre
//  zona    {x, z, r | sigue:'id', color, t0, t1}        círculo de zona con borde que late
//  arco    {de:[x,y,z], a:[x,y,z], alto, t0, dur, t1, color}  trayectoria del pase dibujada
//  onda    {x, z, t0, color, radio}                    onda + rejilla que barre el campo (congelar)
//  etiqueta{sigue:'id', titulo, sub, color, t0, t1, alto (tamaño, .085), sube (yd extra sobre la cabeza)}
//  chispas {x, y, z | sigue:'id', t0, color, n}
async function capaHolo(c) {
  const S = A.scene, lista = [];
  // fotos de los globos (20-dic): `c.fotos` = carpeta servida (p. ej. /videos/<v>/atlas/fotos/); <apellido>.jpg en minúsculas
  const FOTOS = {}, lim = x => x.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g, '');
  const cands = it => { if (it.foto) return [lim(it.foto)]; const w = (it.titulo || '').trim().split(/\s+/).map(lim).filter(Boolean); if (!w.length) return [];
    return [w[w.length - 1], w[0][0] + w[w.length - 1], w.slice(-2).join(''), w.slice(1).join('')]; };      // foles · ljohnson · vannoy
  if (c.fotos) for (const it of (c.items || [])) {
    if (it.tipo !== 'etiqueta' || !it.sub || it.foto === false) continue;
    for (const ap of cands(it)) {
      if (!(ap in FOTOS)) { try { const im = new Image(); im.src = c.fotos + ap + '.jpg'; await im.decode(); FOTOS[ap] = im; } catch (e) { FOTOS[ap] = null; } }
      if (FOTOS[ap]) break;
    }
  }
  const fotoDe = it => { for (const ap of cands(it)) if (FOTOS[ap]) return FOTOS[ap]; return null; };
  const tSig = id => JUG[id];
  const glow = (() => { const k = document.createElement('canvas'); k.width = k.height = 128; const q = k.getContext('2d'); const r = q.createRadialGradient(64, 64, 0, 64, 64, 64);
    r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.35, 'rgba(255,255,255,.35)'); r.addColorStop(1, 'rgba(255,255,255,0)'); q.fillStyle = r; q.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(k); })();
  const basic = (col, o = {}) => new THREE.MeshBasicMaterial(Object.assign({ color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false }, o));
  const vida = (it, t) => { const e = cl((t - it.t0) / (it.entra ?? .35)), s = it.t1 !== undefined ? 1 - cl((t - it.t1) / (it.sale ?? .4)) : 1; return Math.min(e, s) * K(it.op, t, 1); };
  for (const it of (c.items || [])) {
    const col = it.color || (it.simbolo === 'X' ? NARANJA : CIAN);
    if (it.tipo === 'marca') {
      const g = new THREE.Group(); S.add(g); const tam = it.tam || 1;
      if (it.simbolo === 'X') { for (const r of [Math.PI / 4, -Math.PI / 4]) { const b = new THREE.Mesh(new THREE.PlaneGeometry(1.5 * tam, .2 * tam), basic(col)); b.rotation.set(-Math.PI / 2, 0, r); g.add(b); } }
      else { const r = new THREE.Mesh(new THREE.RingGeometry(.52 * tam, .7 * tam, 48), basic(col)); r.rotation.x = -Math.PI / 2; g.add(r); }
      const gl = new THREE.Mesh(new THREE.PlaneGeometry(3.2 * tam, 3.2 * tam), basic(col, { map: glow, opacity: .35 })); gl.rotation.x = -Math.PI / 2; g.add(gl);
      g.position.y = .03;
      lista.push(t => { const v = vida(it, t); g.visible = v > .01; if (!g.visible) return;
        const k = A.rebote ? A.rebote(cl((t - it.t0) / .45)) : 1; g.scale.setScalar(Math.max(.001, k));
        g.children.forEach((m, i) => m.material.opacity = v * (i === g.children.length - 1 ? .35 : .95));
        if (it.sigue && tSig(it.sigue)) { const [x, z] = tSig(it.sigue).posEn(tJ(tSig(it.sigue), t)); g.position.set(x, .03, z); } else g.position.set(it.x, .03, it.z); });
    }
    else if (it.tipo === 'ruta') lista.push(rutaHolo(it, col, basic));
    else if (it.tipo === 'lectura') {
      const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uC: { value: new THREE.Color(col) }, uT: { value: 0 }, uO: { value: 0 }, uL: { value: 1 } },
        vertexShader: 'varying float vY; void main(){ vY = uv.y; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: 'uniform vec3 uC; uniform float uT, uO, uL; varying float vY; void main(){ float d = step(.45, fract(vY * uL / .7 - uT * 2.5)); float a = uO * (.35 + .65 * d); gl_FragColor = vec4(uC * a, a); }' });
      const m = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, 1, 8, 1, true), mat); m.frustumCulled = false; S.add(m);
      const ojo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow, color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false })); S.add(ojo);
      lista.push(t => { const v = vida(it, t); m.visible = ojo.visible = v > .01; if (!m.visible) return;
        const A1 = tSig(it.de), B1 = tSig(it.a); if (!A1 || !B1) return; A1.poner(tJ(A1, t)); B1.poner(tJ(B1, t));
        const a = A1.cabezaMundo(), b = B1.cabezaMundo(); const crece = cl((t - it.t0) / .5);
        b.lerpVectors(a, b, crece); const L = a.distanceTo(b);
        m.position.lerpVectors(a, b, .5); m.scale.set(1, Math.max(L, .01), 1); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize());
        mat.uniforms.uT.value = t; mat.uniforms.uO.value = v; mat.uniforms.uL.value = L; ojo.position.copy(b); ojo.scale.setScalar(1.4); ojo.material.opacity = v; });
    }
    else if (it.tipo === 'zona') {
      const g = new THREE.Group(); S.add(g);
      const fill = new THREE.Mesh(new THREE.CircleGeometry(1, 64), basic(col, { opacity: .12 })); fill.rotation.x = -Math.PI / 2; g.add(fill);
      const borde = new THREE.Mesh(new THREE.RingGeometry(.95, 1, 96), basic(col)); borde.rotation.x = -Math.PI / 2; g.add(borde);
      const late = new THREE.Mesh(new THREE.RingGeometry(.9, 1, 96), basic(col)); late.rotation.x = -Math.PI / 2; g.add(late);
      g.position.y = .025;
      lista.push(t => { const v = vida(it, t); g.visible = v > .01; if (!g.visible) return;
        const r = (it.r || 4) * sst(cl((t - it.t0) / .5));
        if (it.sigue && tSig(it.sigue)) { const [x, z] = tSig(it.sigue).posEn(tJ(tSig(it.sigue), t)); g.position.set(x, .025, z); } else g.position.set(it.x, .025, it.z);
        g.scale.setScalar(Math.max(r, .001)); fill.material.opacity = .13 * v; borde.material.opacity = .9 * v;
        const f = ((t - it.t0) % 1.2) / 1.2; late.scale.setScalar(1 + f * .35); late.material.opacity = v * .6 * (1 - f); });
    }
    else if (it.tipo === 'arco') {
      const n = 64, pts = [];
      const a = new THREE.Vector3(...it.de), b = new THREE.Vector3(...it.a);
      for (let i = 0; i <= n; i++) { const u = i / n, p = a.clone().lerp(b, u); p.y += 4 * (it.alto ?? 1.5) * u * (1 - u); pts.push(p); }
      const geo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 96, .07, 6, false);
      const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uC: { value: new THREE.Color(col) }, uP: { value: 0 }, uO: { value: 0 } },
        vertexShader: 'varying float vU; void main(){ vU = uv.x; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: 'uniform vec3 uC; uniform float uP, uO; varying float vU; void main(){ if (vU > uP) discard; float d = step(.4, fract(vU * 26.)); float a = uO * (.45 + .55 * d) * (.6 + .4 * smoothstep(uP - .08, uP, vU)); gl_FragColor = vec4(uC * a, a); }' });
      const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; S.add(m);
      lista.push(t => { const v = vida(it, t); m.visible = v > .01; mat.uniforms.uO.value = v; mat.uniforms.uP.value = sst(cl((t - it.t0) / (it.dur || 1))); });
    }
    else if (it.tipo === 'onda') {
      const anillo = new THREE.Mesh(new THREE.RingGeometry(.96, 1, 128), basic(col)); anillo.rotation.x = -Math.PI / 2; anillo.position.y = .04; S.add(anillo);
      const rej = new THREE.Mesh(new THREE.PlaneGeometry(130, 62), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false,
        uniforms: { uC: { value: new THREE.Color(col) }, uR: { value: 0 }, uO: { value: 0 }, uO2: { value: new THREE.Vector2(it.x, it.z) } },
        vertexShader: 'varying vec2 vW; void main(){ vec4 w = modelMatrix * vec4(position, 1.); vW = w.xz; gl_Position = projectionMatrix * viewMatrix * w; }',
        fragmentShader: 'uniform vec3 uC; uniform float uR, uO; uniform vec2 uO2; varying vec2 vW; void main(){ vec2 g = abs(fract(vW / 1. + .5) - .5); float l = 1. - smoothstep(.0, .035, min(g.x, g.y));'
          + ' vec2 g5 = abs(fract(vW / 5. + .5) - .5); float l5 = 1. - smoothstep(.0, .012, min(g5.x, g5.y)); float d = length(vW - uO2); float dentro = 1. - smoothstep(uR - 1., uR, d);'
          + ' float frente = exp(-pow((d - uR) / 1.2, 2.)); float a = uO * (dentro * (l * .10 + l5 * .22) + frente * .55); gl_FragColor = vec4(uC * a, a); }' }));
      rej.rotation.x = -Math.PI / 2; rej.position.y = .035; S.add(rej);
      lista.push(t => { const tl = t - it.t0, v = K(it.op, t, 1) * (it.t1 !== undefined ? 1 - cl((t - it.t1) / .5) : 1);
        anillo.visible = tl > 0 && tl < 1.2; rej.visible = tl > 0 && v > .01;
        const R = (it.radio || 60) * (1 - Math.pow(1 - cl(tl / 1.1), 3));
        anillo.position.set(it.x, .04, it.z); anillo.scale.setScalar(Math.max(R, .01)); anillo.material.opacity = (1 - cl(tl / 1.2)) * v;
        rej.material.uniforms.uR.value = R; rej.material.uniforms.uO.value = v; });
    }
    else if (it.tipo === 'etiqueta') lista.push(etiquetaHolo(it, col, fotoDe(it), (() => { const e = JUG[it.sigue] && JUG[it.sigue].def.eq, f = FICHA_COL[e]; return f ? (e === 'PHI' ? '#004c54' : e === 'NE' ? '#0b2347' : f[0]) : null; })()));
    else if (it.tipo === 'chispas') lista.push(chispasHolo(it, col, glow));
  }
  A.actualizables.push(t => { for (const f of lista) f(t); });
}

function rutaHolo(it, col, basic) {
  const S = A.scene;
  // puntos: fijos o el recorrido del jugador entre `de` y `a` (t de jugada)
  let pts = it.puntos;
  if (!pts && it.sigue) { const J = JUG[it.sigue]; pts = []; const n = 60; for (let i = 0; i <= n; i++) pts.push(J.posEn(lerp(it.de, it.a, i / n))); }
  const v3 = pts.map(([x, z]) => new THREE.Vector3(x, 0, z));
  const curva = v3.length > 2 ? new THREE.CatmullRomCurve3(v3, false, 'centripetal', .5) : new THREE.LineCurve3(v3[0], v3[1]);
  const N = 160, P = curva.getSpacedPoints(N), largo = curva.getLength();
  const w = (it.ancho || .32) / 2, pos = [], uv = [], idx = [];
  for (let i = 0; i <= N; i++) {
    const p = P[i], q = P[Math.min(i + 1, N)], r = P[Math.max(i - 1, 0)], tg = q.clone().sub(r).normalize(), nn = new THREE.Vector3(-tg.z, 0, tg.x);
    pos.push(p.x + nn.x * w, .03, p.z + nn.z * w, p.x - nn.x * w, .03, p.z - nn.z * w); uv.push(i / N, 0, i / N, 1);
    if (i < N) { const a = i * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false,
    uniforms: { uC: { value: new THREE.Color(col) }, uP: { value: 0 }, uO: { value: 0 }, uL: { value: largo }, uD: { value: it.punteada ? 1 : 0 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'uniform vec3 uC; uniform float uP, uO, uL, uD; varying vec2 vUv; void main(){ if (vUv.x > uP) discard;'
      + ' float borde = 1. - pow(abs(vUv.y - .5) * 2., 3.); float dash = uD > .5 ? step(.42, fract(vUv.x * uL / 1.1)) : 1.;'
      + ' float cabeza = smoothstep(uP - 2.5 / uL, uP, vUv.x); float a = uO * borde * dash * (.75 + .6 * cabeza); gl_FragColor = vec4(uC * a * (1. + cabeza * .6), a); }' });
  const m = new THREE.Mesh(g, mat); m.frustumCulled = false; S.add(m);
  // halo ancho
  const g2 = g.clone(); const p2 = g2.attributes.position;
  for (let i = 0; i <= N; i++) { const p = P[i], q = P[Math.min(i + 1, N)], r = P[Math.max(i - 1, 0)], tg = q.clone().sub(r).normalize(), nn = new THREE.Vector3(-tg.z, 0, tg.x), W2 = w * 4;
    p2.setXYZ(i * 2, p.x + nn.x * W2, .028, p.z + nn.z * W2); p2.setXYZ(i * 2 + 1, p.x - nn.x * W2, .028, p.z - nn.z * W2); }
  const matH = mat.clone(); matH.uniforms = THREE.UniformsUtils.clone(mat.uniforms); matH.uniforms.uD.value = 0;
  const mh = new THREE.Mesh(g2, matH); mh.frustumCulled = false; S.add(mh);
  // flecha
  const fl = new THREE.Shape(); fl.moveTo(0, .75); fl.lineTo(.55, -.25); fl.lineTo(0, -.05); fl.lineTo(-.55, -.25); fl.closePath();
  const flecha = new THREE.Mesh(new THREE.ShapeGeometry(fl), basic(col)); flecha.rotation.x = -Math.PI / 2; const fg = new THREE.Group(); fg.add(flecha); S.add(fg);
  const tam = (it.ancho || .32) * 3.2; fg.scale.setScalar(tam);
  return t => {
    const e = it.t1 !== undefined ? 1 - cl((t - it.t1) / (it.sale ?? .4)) : 1, v = e * K(it.op, t, 1) * cl((t - it.t0) / .05);
    const pr = sst(cl((t - it.t0) / (it.dur || 1)));
    m.visible = mh.visible = fg.visible = v > .01 && pr > 0;
    mat.uniforms.uP.value = matH.uniforms.uP.value = pr; mat.uniforms.uO.value = v; matH.uniforms.uO.value = v * .22;
    if (it.flecha !== false) {
      const u = Math.max(pr, .001), p = curva.getPointAt(Math.min(u, 1)), tg = curva.getTangentAt(Math.min(u, 1));
      fg.position.set(p.x, .035, p.z); fg.rotation.y = Math.atan2(tg.x, tg.z) + Math.PI; flecha.material.opacity = v;
      fg.visible = fg.visible && pr > .02;
    } else fg.visible = false;
  };
}

let HUD = null; const HUD_FNS = [];   // etiquetas: escena aparte pintada DESPUÉS del desenfoque (siempre nítidas), medidas con la cámara del cuadro
function escenaHUD() {
  if (HUD) return HUD;
  HUD = new THREE.Scene();
  A.trasRender.push(t => { for (const f of HUD_FNS) f(t); const r = A.renderer, ac = r.autoClear; r.autoClear = false; r.clearDepth(); r.render(HUD, A.camera); r.autoClear = ac; });
  return HUD;
}
const GLOBOS = [];       // globos con foto vivos: si hay varios a la vez, solo el MÁS RECIENTE lleva la foto (los demás = placa)
function etiquetaHolo(it, col, foto, aroEq) {
  if (it.sub && it.foto !== false && !it._plano && A.trasRender) {
    const vis = t => t >= it.t0 && (it.t1 === undefined || t < it.t1 + .3);
    const G = { it, vis, foto: true }; GLOBOS.push(G);
    if (GLOBOS.length === 1) { escenaHUD(); HUD_FNS.unshift(t => {
      const v = GLOBOS.filter(g => g.vis(t) && !g.it.junto); let top = null; for (const g of v) if (!top || g.it.t0 > top.it.t0) top = g;
      for (const g of GLOBOS) g.foto = g.it.junto || g === top; });   /* junto: globos que se comparan lado a lado (T3a estaturas) */ }
    etiquetaHolo(Object.assign({}, it, { foto: false, _plano: G }), col);
    it._G = G;
  }
  // la placa se ajusta al texto (conteo «1», «7 ?» = placa chica; nombre + sub = placa ancha). 20-dic (fichas): con `sub`
  // (= jugador) es un GLOBO: foto real grande en círculo (aro del color del equipo; sin foto = su número) y la placa debajo
  const CON = !!it.sub && it.foto !== false;
  const cv = document.createElement('canvas'); const g0 = cv.getContext('2d');
  const FT = CON ? 62 : 54, FS = CON ? 44 : 40;
  g0.font = `900 ${FT}px "Arial Black", Impact, sans-serif`; const tw0 = g0.measureText(it.titulo || '').width;
  g0.font = `700 ${FS}px "Segoe UI", Arial, sans-serif`; const sw0 = it.sub ? g0.measureText(it.sub).width : 0;
  const D = CON ? 250 : 0, BH = it.sub ? (CON ? 128 : 120) : 82, TM = CON ? D + 14 : 8;
  const PW = Math.round(Math.min(640, Math.max(140, Math.max(tw0, sw0) + (CON ? 60 : 76))));
  const CW = Math.max(PW + 16, D + 16), CH = TM + BH + 40, X0 = (CW - PW) / 2, TX = CON ? CW / 2 : 40;
  cv.width = CW; cv.height = CH; const g = cv.getContext('2d');
  g.fillStyle = 'rgba(4,12,20,.92)'; g.beginPath(); g.roundRect(X0, TM, PW, BH, 14); g.fill();
  g.strokeStyle = col; g.lineWidth = 5; g.stroke();
  g.fillStyle = col; if (!CON) g.fillRect(8, TM, 14, BH);
  g.beginPath(); g.moveTo(CW / 2 - 20, BH + TM); g.lineTo(CW / 2, BH + TM + 32); g.lineTo(CW / 2 + 20, BH + TM); g.closePath(); g.fill();
  g.fillStyle = '#ffffff'; g.font = `900 ${FT}px "Arial Black", Impact, sans-serif`; g.textBaseline = 'middle'; if (CON) g.textAlign = 'center';
  const tw = g.measureText(it.titulo || '').width; g.save(); g.translate(TX, it.sub ? TM + (CON ? 48 : 50) : TM + BH / 2); g.scale(Math.min(1, (PW - 40) / tw), 1); g.fillText(it.titulo || '', 0, 0); g.restore();
  if (it.sub) { g.fillStyle = '#e4f8ff'; g.font = `700 ${FS}px "Segoe UI", Arial, sans-serif`; g.fillText(it.sub, TX, TM + (CON ? 100 : 106)); }
  g.textAlign = 'start';
  if (CON) {
    const cx = CW / 2, cy = D / 2 + 4, R = D / 2 - 10;
    g.save(); g.beginPath(); g.arc(cx, cy, R, 0, 7); g.closePath(); g.fillStyle = '#0a1c27'; g.fill(); g.clip();
    if (foto) { const k = Math.max(2 * R / foto.width, 2 * R / foto.height); g.drawImage(foto, cx - foto.width * k / 2, cy - foto.height * k / 2, foto.width * k, foto.height * k); }
    else { const m = /#\s*(\d+)/.exec(it.sub || ''); g.fillStyle = '#ffffff'; g.font = `700 ${Math.round(R * 1.1)}px Bahnschrift, "Arial Narrow", Arial, sans-serif`; g.textAlign = 'center';
      g.fillText(m ? m[1] : '', cx, cy + 4); g.textAlign = 'start'; }
    g.restore();
    g.beginPath(); g.arc(cx, cy, R + 4, 0, 7); g.strokeStyle = aroEq || col; g.lineWidth = 12; g.stroke();
    g.beginPath(); g.arc(cx, cy, R + 10.5, 0, 7); g.strokeStyle = '#ffffff'; g.lineWidth = 3; g.stroke();
  }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false, fog: false })); sp.renderOrder = 50;
  sp.center.set(.5, 0); (A.trasRender ? escenaHUD() : A.scene).add(sp);
  const kAlto = CON ? (it.altoFoto || .16) / (it.alto || .085) * CH / D : CH / 168;
  const fn = t => {
    const e = cl((t - it.t0) / .3), s = it.t1 !== undefined ? 1 - cl((t - it.t1) / .3) : 1, v = Math.min(e, s);
    sp.visible = v > .01 && (it._G ? it._G.foto : it._plano ? false : true)   /* un globo a la vez: el que la voz nombra al último */; if (!sp.visible) return;
    const J = JUG[it.sigue]; if (!J) return; J.poner(tJ(J, t));
    const p = J.cabezaMundo(); p.y += .55 + (it.sube || 0); sp.position.copy(p);
    const d = A.camera.position.distanceTo(p), k = d * Math.tan(A.camera.fov * Math.PI / 360) * 2 * (it.alto || .085) * kAlto, rb = A.rebote ? A.rebote(e) : 1;
    sp.scale.set(k * CW / CH * rb, k * rb, 1); sp.material.opacity = v;
  };
  if (A.trasRender) { HUD_FNS.push(fn); return () => {}; }      // tras mover la cámara de este cuadro
  return fn;
}

function chispasHolo(it, col, glow) {
  const n = it.n || 90, r = A.rnd(it.semilla || 5), dir = [], pos = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const a = r() * 6.283, b = r() * 1.2 + .2, v = 3 + r() * 7; dir.push([Math.cos(a) * Math.cos(b) * v, Math.sin(b) * v * 1.2, Math.sin(a) * Math.cos(b) * v]); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const m = new THREE.Points(g, it.pasto      // pasto/tierra que salta (br14): puntitos opacos, sin brillo de holograma
    ? new THREE.PointsMaterial({ color: col, size: it.tam || .05, transparent: true, depthWrite: false })
    : new THREE.PointsMaterial({ color: col, size: .22, map: glow, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
  m.frustumCulled = false; A.scene.add(m);
  const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow, color: '#ffffff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); A.scene.add(flash);
  return t => {
    const tl = t - it.t0; m.visible = flash.visible = tl > 0 && tl < 1.4; if (it.pasto) flash.visible = false; if (!m.visible) return;
    let o; if (it.sigue && JUG[it.sigue]) { const J = JUG[it.sigue]; J.poner(tJ(J, t)); o = J.manosMundo(); } else o = new THREE.Vector3(it.x, it.y ?? 1, it.z);
    for (let i = 0; i < n; i++) { const [vx, vy, vz] = dir[i]; pos.set([o.x + vx * tl * .5, Math.max(.05, o.y + vy * tl * .5 - 4.9 * tl * tl * .5), o.z + vz * tl * .5], i * 3); }
    g.attributes.position.needsUpdate = true; m.material.opacity = 1 - cl(tl / 1.4);
    flash.position.copy(o); flash.scale.setScalar(3.5 * (1 - cl(tl / .35)) + .01); flash.material.opacity = 1 - cl(tl / .35);
  };
}


// ======================================================================================================== UTILERÍA (B-roll, 20-dic)
// capa utileria_nfl: {items: [...]}
//  marcador  {pos:[x,y,z], giro (°), ancho (yd), lineas: [[texto, color, tamaño 0-1], …] | arriba/abajo, t0}  pantalla LED gigante
//  balon     {pos:[x,y,z], giroVel (vueltas/s), eje:[x,y,z] (inclinación), escala, desliza:[dx,dy,dz] (yd/s)}           balón detallado
//  confeti   {centro:[x,y,z], radio, alto, n, colores:[…], t0, caida (yd/s)}                                               papelitos
//  servilleta {pos:[x,z], ancho (yd), giro (°), cae:[t0, dur, altura], tinta, trazos:[{t0, dur, tipo, …}]}  servilleta de papel
//            que cae al pasto y en la que se DIBUJA a mano (tinta de pluma): coordenadas 0-1 del papel (y hacia abajo)
//            O {x,y,r} · X {x,y,r} · linea {pts:[[x,y],…], flecha, punteada} · texto {x,y,txt,tam} · tacha {x,y,w} · aro {x,y,r}
function capaUtileria(c) {
  const S = A.scene, fns = [];
  for (const it of (c.items || [])) {
    if (it.tipo === 'marcador') fns.push(marcadorLED(it, S));
    else if (it.tipo === 'balon') fns.push(balonHeroe(it, S));
    else if (it.tipo === 'confeti') fns.push(confeti(it, S));
    else if (it.tipo === 'servilleta') fns.push(servilleta(it, S));
    else if (it.tipo === 'pedestal') fns.push(pedestal(it, S));
  }
  A.actualizables.push(t => { for (const f of fns) f(t); });
}
//  pedestal {pos:[x,z], ancho, fondo, alto, giro}  base de piedra para la estatua (br13) con una placa de bronce SIN texto
function pedestal(it, S) {
  const [x, z] = it.pos || [0, 0], w = it.ancho || 2.4, d = it.fondo || 1.6, h = it.alto || 1.1, g = new THREE.Group();
  const N = 256, cv = document.createElement('canvas'); cv.width = cv.height = N; const c = cv.getContext('2d'), r = A.rnd(9);
  c.fillStyle = '#8f8a80'; c.fillRect(0, 0, N, N);
  for (let i = 0; i < 3000; i++) { const v = 110 + r() * 60 | 0; c.fillStyle = `rgba(${v},${v - 4},${v - 10},.35)`; c.fillRect(r() * N, r() * N, 1 + r() * 3, 1 + r() * 3); }
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
  const mP = new THREE.MeshStandardMaterial({ map: tx, roughness: .92, metalness: 0, bumpMap: tx, bumpScale: .6 });
  const b1 = new THREE.Mesh(new THREE.BoxGeometry(w, h * .82, d), mP); b1.position.y = h * .41;
  const b2 = new THREE.Mesh(new THREE.BoxGeometry(w + .25, h * .18, d + .25), mP); b2.position.y = h * .91;
  const b0 = new THREE.Mesh(new THREE.BoxGeometry(w + .35, .12, d + .35), mP); b0.position.y = .06;
  const pl = new THREE.Mesh(new THREE.BoxGeometry(w * .55, h * .32, .03), BRONCE()); pl.position.set(0, h * .45, d / 2 + .016);
  for (const m of [b0, b1, b2, pl]) { m.castShadow = m.receiveShadow = true; g.add(m); }
  g.position.set(x, 0, z); g.rotation.y = (it.giro || 0) * Math.PI / 180; S.add(g);
  return () => {};
}
function marcadorLED(it, S) {
  const W = 2048, H = 832, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
  g.fillStyle = '#05070a'; g.fillRect(0, 0, W, H);
  for (const [tx, col, tam, y, x] of it.lineas || []) {
    g.save(); g.font = `700 ${Math.round(H * tam)}px "Bahnschrift", "Arial Black", sans-serif`; g.textAlign = x != null ? 'left' : 'center'; g.textBaseline = 'middle';
    g.shadowColor = col; g.shadowBlur = 28; g.fillStyle = col; g.fillText(tx, x != null ? x * W : W / 2, y * H); g.restore();
  }
  // rejilla de LED: puntos oscuros entre diodos
  g.fillStyle = 'rgba(0,0,0,.55)'; for (let y = 0; y < H; y += 6) g.fillRect(0, y, W, 2); for (let x = 0; x < W; x += 6) g.fillRect(x, 0, 2, H);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const an = it.ancho || 40, al = an * H / W, grp = new THREE.Group();
  const pan = new THREE.Mesh(new THREE.PlaneGeometry(an, al), new THREE.MeshBasicMaterial({ map: tex, fog: false, toneMapped: false })); grp.add(pan);
  const marco = new THREE.Mesh(new THREE.BoxGeometry(an + 1.4, al + 1.4, 1.2), new THREE.MeshStandardMaterial({ color: '#1b1f25', roughness: .6, metalness: .4 }));
  marco.position.z = -.65; marco.castShadow = true; grp.add(marco);
  for (const sx of [-1, 1]) { const col = new THREE.Mesh(new THREE.BoxGeometry(.8, 30, .8), marco.material); col.position.set(sx * an * .3, -al / 2 - 15, -.8); grp.add(col); }
  const [x, y, z] = it.pos || [75, 30, 0]; grp.position.set(x, y, z); grp.rotation.y = (it.giro ?? -90) * Math.PI / 180; S.add(grp);
  return t => { pan.material.opacity = 1; grp.visible = it.t0 == null || t >= it.t0; };
}
function balonHeroe(it, S) {
  // ovoide con puntas (perfil de torno), cuero granulado (relieve), costuras y cordones blancos
  const L = .14 * M, Rr = .086 * M, pts = [];
  for (let i = 0; i <= 40; i++) { const y = -L + 2 * L * i / 40, u = Math.abs(y / L); pts.push(new THREE.Vector2(Math.max(.0005, Rr * Math.pow(1 - u * u, .72)), y)); }
  const geo = new THREE.LatheGeometry(pts, 64);
  const cv = document.createElement('canvas'); cv.width = cv.height = 512; const g = cv.getContext('2d');
  g.fillStyle = '#808080'; g.fillRect(0, 0, 512, 512); const r = A.rnd(77);
  for (let i = 0; i < 9000; i++) { const v = 90 + r() * 120 | 0; g.fillStyle = `rgb(${v},${v},${v})`; g.beginPath(); g.arc(r() * 512, r() * 512, 1.2 + r() * 1.6, 0, 7); g.fill(); }
  for (const u of [0, .25, .5, .75]) { g.fillStyle = '#202020'; g.fillRect(u * 512 - 2, 0, 4, 512); }     // costuras de los 4 paneles
  const bump = new THREE.CanvasTexture(cv); bump.wrapS = bump.wrapT = THREE.RepeatWrapping;
  const cuero = new THREE.MeshPhysicalMaterial({ color: '#7a3e1c', roughness: .5, bumpMap: bump, bumpScale: 1.2, clearcoat: .35, clearcoatRoughness: .45 });
  const b = new THREE.Mesh(geo, cuero); b.castShadow = true;
  const grp = new THREE.Group(), cuerpo = new THREE.Group(); cuerpo.add(b); grp.add(cuerpo);
  const cord = new THREE.MeshStandardMaterial({ color: '#f4f1ea', roughness: .55 });
  const costura = new THREE.Mesh(new THREE.BoxGeometry(.012 * M, .085 * M, .006 * M), cord); costura.position.z = Rr * .985; cuerpo.add(costura);
  for (let i = -3; i <= 3; i++) { const l = new THREE.Mesh(new THREE.BoxGeometry(.034 * M, .0075 * M, .008 * M), cord); l.position.set(0, i * .0125 * M, Rr * .99); cuerpo.add(l); }
  cuerpo.rotation.x = Math.PI / 2;                            // eje largo a lo largo de z local
  const k = it.escala || 1; grp.scale.setScalar(k);
  const [x, y, z] = it.pos || [0, 1, 0], e = it.eje || [0, 0, 0]; grp.rotation.set(e[0] * Math.PI / 180, e[1] * Math.PI / 180, e[2] * Math.PI / 180); S.add(grp);
  const d = it.desliza || [0, 0, 0];
  return t => { grp.position.set(x + d[0] * t, y + d[1] * t, z + d[2] * t); cuerpo.rotation.z = t * (it.giroVel ?? .35) * Math.PI * 2; };
}
function confeti(it, S) {
  const n = it.n || 1800, cols = (it.colores || ['#004c54', '#ffffff', '#a5acaf']).map(h => new THREE.Color(h)), r = A.rnd(it.semilla || 9);
  const geo = new THREE.PlaneGeometry(.11, .07), mat = new THREE.MeshStandardMaterial({ color: '#ffffff', side: THREE.DoubleSide, roughness: .5, metalness: .25 });
  const I = new THREE.InstancedMesh(geo, mat, n); I.castShadow = true; I.frustumCulled = false;
  const P = []; const [cx, cy, cz] = it.centro || [0, 0, 0], rad = it.radio || 20, al = it.alto || 25;
  for (let i = 0; i < n; i++) { I.setColorAt(i, cols[i % cols.length].clone().multiplyScalar(.85 + r() * .3));
    P.push([cx + (r() - .5) * 2 * rad, cy + r() * al, cz + (r() - .5) * 2 * rad, r() * 6.28, r() * 6.28, .6 + r() * .8, r() * 6.28]); }
  S.add(I);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3(1, 1, 1);
  return t => {
    const tt = Math.max(0, t - (it.t0 || 0)), cae = it.caida || 1.1;
    for (let i = 0; i < n; i++) { const p = P[i];
      let y = p[1] - tt * cae * p[5]; y = ((y - cy) % al + al) % al + cy;            // cae y vuelve arriba (bucle sin costura visible: lejos)
      v.set(p[0] + Math.sin(tt * 1.7 * p[5] + p[6]) * .6, y, p[2] + Math.cos(tt * 1.3 * p[5] + p[6]) * .6);
      e.set(p[3] + tt * 3.1 * p[5], p[4] + tt * 2.3, tt * 1.7); q.setFromEuler(e); m4.compose(v, q, sc); I.setMatrixAt(i, m4); }
    I.instanceMatrix.needsUpdate = true; I.visible = t >= (it.t0 || 0) - .01;
  };
}

function servilleta(it, S) {
  const N = 1024, base = document.createElement('canvas'); base.width = base.height = N; const b = base.getContext('2d'), r = A.rnd(31);
  b.fillStyle = '#f4f0e6'; b.fillRect(0, 0, N, N);
  for (let i = 0; i < 16000; i++) { const v = 222 + r() * 30 | 0; b.fillStyle = `rgba(${v},${v - 4},${v - 12},.45)`; b.fillRect(r() * N, r() * N, 2, 2); }
  b.strokeStyle = 'rgba(176,166,148,.6)'; b.lineWidth = 3;                    // relieve del borde (dos cuadros + rombitos)
  for (const m of [30, 46]) b.strokeRect(m, m, N - 2 * m, N - 2 * m);
  for (let k = 60; k < N - 60; k += 26) for (const [x, y] of [[k, 38], [k, N - 38], [38, k], [N - 38, k]]) { b.beginPath(); b.arc(x, y, 4, 0, 7); b.stroke(); }
  for (const vert of [true, false]) {                                           // pliegues en cruz
    const gr = vert ? b.createLinearGradient(N / 2 - 26, 0, N / 2 + 26, 0) : b.createLinearGradient(0, N / 2 - 26, 0, N / 2 + 26);
    gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.48, 'rgba(100,88,64,.2)'); gr.addColorStop(.52, 'rgba(255,255,255,.4)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    b.fillStyle = gr; vert ? b.fillRect(N / 2 - 26, 0, 52, N) : b.fillRect(0, N / 2 - 26, N, 52);
  }
  const cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const an = it.ancho || 10, geo = new THREE.PlaneGeometry(an, an, 30, 30), pa = geo.attributes.position;
  for (let i = 0; i < pa.count; i++) {                                         // papel no del todo plano: esquinas levantadas, ondita
    const x = pa.getX(i) / an, y = pa.getY(i) / an, e = Math.pow(Math.max(Math.abs(x), Math.abs(y)) * 2, 6);
    pa.setZ(i, e * an * .018 + Math.sin(x * 9 + y * 5) * an * .002 + (Math.abs(x) < .012 || Math.abs(y) < .012 ? an * .0015 : 0) + an * .003);
  }
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, roughness: .92, side: THREE.DoubleSide }));
  m.castShadow = true; m.receiveShadow = true; const grp = new THREE.Group(); grp.add(m); m.rotation.x = -Math.PI / 2; S.add(grp);
  const [px, pz] = it.pos || [0, 0], giro = (it.giro || 0) * Math.PI / 180;
  const tinta = it.tinta || '#1c347e';
  // trazos con temblor de mano (determinista)
  const tiembla = (pts, k) => { const out = []; const rr = A.rnd(k);
    for (let i = 0; i < pts.length - 1; i++) { const [x0, y0] = pts[i], [x1, y1] = pts[i + 1], L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(2, Math.ceil(L * 90));
      for (let j = 0; j < n; j++) { const u = j / n; out.push([x0 + (x1 - x0) * u + (rr() - .5) * .0025, y0 + (y1 - y0) * u + (rr() - .5) * .0025]); } }
    out.push(pts[pts.length - 1]); return out; };
  const T = (it.trazos || []).map((q, k) => {
    if (q.tipo === 'O' || q.tipo === 'aro') { const pts = []; for (let i = 0; i <= 40; i++) { const a = -Math.PI / 2 + i / 40 * Math.PI * 2.08; pts.push([q.x + Math.cos(a) * q.r, q.y + Math.sin(a) * q.r * .95]); } return Object.assign({ P: tiembla(pts, k + 1) }, q); }
    if (q.tipo === 'X') return Object.assign({ P: tiembla([[q.x - q.r, q.y - q.r], [q.x + q.r, q.y + q.r]], k + 1), P2: tiembla([[q.x + q.r, q.y - q.r], [q.x - q.r, q.y + q.r]], k + 50) }, q);
    if (q.tipo === 'linea') return Object.assign({ P: tiembla(q.pts, k + 1) }, q);
    if (q.tipo === 'tacha') return Object.assign({ P: tiembla([[q.x, q.y], [q.x + q.w, q.y - .008], [q.x, q.y + .012], [q.x + q.w, q.y + .004]], k + 1) }, q);
    return q;
  });
  const linea = (P, u, ancho, punteada) => { const n = Math.max(1, Math.floor(P.length * u)); g.lineWidth = ancho * N; g.setLineDash(punteada ? [N * .018, N * .014] : []);
    g.beginPath(); g.moveTo(P[0][0] * N, P[0][1] * N); for (let i = 1; i < n; i++) g.lineTo(P[i][0] * N, P[i][1] * N); g.stroke(); return P[n - 1]; };
  let ultimo = '';
  const dibuja = t => {
    const us = T.map(q => cl((t - q.t0) / (q.dur || .6))), clave = us.map(u => (u * 40 | 0)).join(',');
    if (clave === ultimo) return; ultimo = clave;
    g.drawImage(base, 0, 0); g.strokeStyle = tinta; g.fillStyle = tinta; g.lineCap = 'round'; g.lineJoin = 'round';
    T.forEach((q, i) => { const u = us[i]; if (u <= 0) return; g.globalAlpha = .92;
      if (q.tipo === 'texto') { g.save(); g.font = `${Math.round((q.tam || .07) * N)}px "Ink Free", "Segoe Print", "Comic Sans MS", cursive`; g.textBaseline = 'middle';
        const w = g.measureText(q.txt).width; g.beginPath(); g.rect(q.x * N - 4, q.y * N - N * .1, w * u + 8, N * .2); g.clip(); g.fillText(q.txt, q.x * N, q.y * N); g.restore(); return; }
      if (q.tipo === 'X') { linea(q.P, Math.min(1, u * 2), .007); if (u > .5) linea(q.P2, (u - .5) * 2, .007); return; }
      const fin = linea(q.P, u, q.tipo === 'aro' ? .006 : q.tipo === 'tacha' ? .008 : .0065, q.punteada);
      if (q.flecha && u >= .98) { const P = q.P, a = P[P.length - 1], c = P[Math.max(0, P.length - 8)], ang = Math.atan2(a[1] - c[1], a[0] - c[0]);
        g.setLineDash([]); g.beginPath(); for (const s of [2.6, -2.6]) { g.moveTo(a[0] * N, a[1] * N); g.lineTo(a[0] * N + Math.cos(ang + s) * N * .028, a[1] * N + Math.sin(ang + s) * N * .028); } g.stroke(); }
    });
    g.globalAlpha = 1; g.setLineDash([]); tex.needsUpdate = true;
  };
  const [c0, cd, ch] = it.cae || [-1, .01, 0];
  return t => {
    const u = cl((t - c0) / cd), e = 1 - Math.pow(1 - u, 2.2);
    const ax = Math.sin(u * 9) * .35 * (1 - u), az = Math.cos(u * 8) * .3 * (1 - u), media = (it.ancho || 10) * .5;
    const alza = media * (Math.abs(Math.sin(ax)) + Math.abs(Math.sin(az)));      // inclinado: ninguna esquina se hunde en el pasto
    grp.position.set(px + Math.sin(u * 7) * (1 - u) * 1.6, .1 + alza + (ch || 0) * (1 - e), pz + Math.cos(u * 5) * (1 - u) * 1.2);
    grp.rotation.set(ax, giro + (1 - e) * 1.4, az);
    grp.visible = t >= c0 - .01;
    dibuja(t);
  };
}

// ======================================================================================================== FICHAS (20-dic, el usuario)
// «sustituye a los jugadores por algún tipo de figura… el balón sigue siendo el balón»: pieza de pizarra táctica premium
// (peón con casco liso, laca del color del equipo, aro, número en el pecho/espalda y en un disco arriba, aro de base que
// brilla con el color holo: cian = ofensiva, naranja = defensa). Se DESLIZA por la misma ruta del jugador (el muñeco sigue
// como guía invisible: manos del balón, rumbo, poses): se inclina al acelerar, rebota al frenar, se agacha en el stance y
// «pulsa» en el snap; estela suave en el pasto. `c.fichas === false` → jugadores de antes (estatua de br13, br14).
const FICHA_COL = { PHI: ['#003c44', '#ffffff', '#ffffff'], NE: ['#eceef1', '#0b2347', '#0b2347'], CHI: ['#0b162a', '#c83803', '#ffffff'],
                    MIN: ['#4f2683', '#ffc62f', '#ffffff'], REF: ['#1c1c1c', '#f2f2f2', '#f2f2f2'] };
const AGACHA = { stance3: .78, centro: .8, stance2: .9, listo: .92, manosRodillas: .9, escopeta: .93 };
const RESORTE = (() => { const w = 15, z = .32, wd = w * Math.sqrt(1 - z * z);       // respuesta a escalón, subamortiguada
  return tau => 1 - Math.exp(-z * w * tau) * (Math.cos(wd * tau) + z / Math.sqrt(1 - z * z) * Math.sin(wd * tau)); })();
function resorte(f, t, N = 24, dt = .025) {        // f filtrada por el resorte (convolución de sus saltos con la respuesta)
  let y = f(t - N * dt);
  for (let k = 0; k < N; k++) { const a = f(t - k * dt), b = f(t - (k + 1) * dt); if (a !== b) y += (a - b) * RESORTE(k * dt + dt / 2); }
  return y;
}
function texFicha(num, cC, cN, cA, v0, v1, rayas) {
  const W = 1024, H = 1024, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
  g.fillStyle = cC; g.fillRect(0, 0, W, H);
  if (rayas) { g.fillStyle = rayas; for (let x = 0; x < W; x += 64) g.fillRect(x, 0, 32, H); }        // árbitro: rayas verticales
  const r = A.rnd(9); for (let i = 0; i < 4000; i++) { g.fillStyle = `rgba(255,255,255,${r() * .025})`; g.fillRect(r() * W, r() * H, 3, 3); }
  const y0 = (1 - v1) * H, y1 = (1 - v0) * H, hh = y1 - y0;
  g.font = `700 ${Math.round(hh * .92)}px Bahnschrift, "Arial Narrow", Arial, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const u of [.25, .75]) {
    const x = u * W, s = String(num ?? '');
    g.lineWidth = hh * .09; g.strokeStyle = cA === cN ? 'rgba(0,0,0,.35)' : cA; g.lineJoin = 'round';
    g.save(); g.translate(x, y0 + hh * .54); g.scale(.82, 1); g.strokeText(s, 0, 0); g.fillStyle = cN; g.fillText(s, 0, 0); g.restore();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function texDisco(num, fondo, tinta) {
  const N = 256, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d');
  g.fillStyle = fondo; g.fillRect(0, 0, N, N);
  g.strokeStyle = tinta; g.lineWidth = 10; g.beginPath(); g.arc(N / 2, N / 2, N * .43, 0, 7); g.stroke();
  g.fillStyle = tinta; g.font = `700 ${N * .5}px Bahnschrift, "Arial Narrow", Arial, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.save(); g.translate(N / 2, N * .53); g.scale(.85, 1); g.fillText(String(num ?? ''), 0, 0); g.restore();
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
let _glowF = null;
function glowFicha() {
  if (_glowF) return _glowF;
  const k = document.createElement('canvas'); k.width = k.height = 128; const q = k.getContext('2d'); const r = q.createRadialGradient(64, 64, 0, 64, 64, 64);
  r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.4, 'rgba(255,255,255,.3)'); r.addColorStop(1, 'rgba(255,255,255,0)'); q.fillStyle = r; q.fillRect(0, 0, 128, 128);
  return (_glowF = new THREE.CanvasTexture(k));
}
function fichaJugador(J, j, eq, c) {
  const [cC, cA, cN] = (c.fichaColores || {})[j.eq] || FICHA_COL[j.eq] || FICHA_COL[String(j.eq).split('_')[0]] || [eq.casco || eq.camiseta || '#888888', eq.numero || '#ffffff', eq.numero || '#ffffff'];
  const colHolo = new THREE.Color(j.eq === (c.ofensiva || 'PHI') ? CIAN : (j.eq === 'REF' ? '#ffffff' : NARANJA));
  const raiz = J.raiz; raiz.traverse(o => { if (o.isMesh) o.visible = false; });
  const F = new THREE.Group(); raiz.add(F);
  const sh = m => { m.castShadow = true; m.receiveShadow = true; return m; };
  const laca = (map, col) => new THREE.MeshPhysicalMaterial({ color: map ? '#ffffff' : col, map: map || null, roughness: .26, metalness: .05, clearcoat: 1, clearcoatRoughness: .2 });
  // cuerpo: torneado (metros; el grupo raíz ya escala a yardas y a la talla)
  const P = [[0, 0], [.40, 0], [.43, .02], [.43, .075], [.40, .10], [.33, .13], [.29, .2], [.27, .35], [.255, .55], [.25, .75], [.245, .95],
             [.24, 1.08], [.28, 1.12], [.29, 1.16], [.26, 1.20], [.17, 1.24], [.13, 1.29]];
  const n = P.length - 1, v0 = 7 / n, v1 = 10 / n;
  const cuerpo = sh(new THREE.Mesh(new THREE.LatheGeometry(P.map(([r, y]) => new THREE.Vector2(r, y)), 64, Math.PI / 2), laca(texFicha(j.num, cC, cN, cA, v0, v1, j.eq === 'REF' ? '#f2f2f2' : null))));
  F.add(cuerpo);
  const mA = laca(null, cA);
  for (const [r, tb, y] of [[.405, .028, .105], [.285, .022, 1.16]]) { const a = sh(new THREE.Mesh(new THREE.TorusGeometry(r, tb, 12, 64), mA)); a.rotation.x = Math.PI / 2; a.position.y = y; F.add(a); }
  // cabeza = casco liso (un poco más largo de frente a nuca) con franja central del acento
  const cab = sh(new THREE.Mesh(new THREE.SphereGeometry(.22, 40, 28), laca(null, cC))); cab.scale.set(1, 1.0, 1.12); cab.position.y = 1.47; F.add(cab);
  const fr = sh(new THREE.Mesh(new THREE.TorusGeometry(.222, .014, 8, 48, Math.PI * 1.05), mA)); fr.rotation.set(0, Math.PI / 2, Math.PI * -.025); fr.scale.set(1, 1, 1.12); fr.position.y = 1.47; F.add(fr);
  if (eq.gorra) {           // entrenadores / staff: visera de gorra al frente del casco
    const vis = sh(new THREE.Mesh(new THREE.CylinderGeometry(.27, .27, .025, 40, 1, false, -Math.PI / 2, Math.PI), mA));
    vis.position.set(0, 1.5, .05); F.add(vis);
  }
  // disco del número arriba
  const dT = texDisco(j.num, cA, cC), mD = new THREE.MeshPhysicalMaterial({ map: dT, roughness: .3, clearcoat: 1, clearcoatRoughness: .1 });
  const disco = sh(new THREE.Mesh(new THREE.CylinderGeometry(.21, .21, .04, 48), [laca(null, cA), mD, laca(null, cA)])); disco.position.y = 1.73; F.add(disco);
  const pie = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, .06, 8), mA); pie.position.y = 1.68; F.add(pie);
  // aro de base que brilla (y halo en el pasto)
  const aroM = new THREE.MeshBasicMaterial({ color: colHolo, transparent: true, opacity: .8, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
  const aro = new THREE.Mesh(new THREE.RingGeometry(.45, .5, 64), aroM); aro.rotation.x = -Math.PI / 2; aro.position.y = .012; F.add(aro);
  const haloM = new THREE.MeshBasicMaterial({ map: glowFicha(), color: colHolo, transparent: true, opacity: .22, depthWrite: false, blending: THREE.AdditiveBlending, fog: false });
  const halo = new THREE.Mesh(new THREE.PlaneGeometry(1.9, 1.9), haloM); halo.rotation.x = -Math.PI / 2; halo.position.y = .01; F.add(halo);
  // estela en el pasto (cinta de las últimas posiciones)
  const NE_ = 16, ep = new Float32Array(NE_ * 2 * 3), ea = new Float32Array(NE_ * 2), idx = [];
  for (let i = 0; i < NE_ - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  const eg = new THREE.BufferGeometry(); eg.setAttribute('position', new THREE.BufferAttribute(ep, 3)); eg.setAttribute('aA', new THREE.BufferAttribute(ea, 1)); eg.setIndex(idx);
  const em = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uC: { value: colHolo } },
    vertexShader: 'attribute float aA; varying float vA; void main(){ vA = aA; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'uniform vec3 uC; varying float vA; void main(){ gl_FragColor = vec4(uC * vA, vA); }' });
  const estela = new THREE.Mesh(eg, em); estela.frustumCulled = false; A.scene.add(estela);
  // movimiento
  const pos = J.posEn, h = 1 / 30;
  const acel = tt => { const a = pos(tt - h), b = pos(tt), d = pos(tt + h); return [(d[0] - 2 * b[0] + a[0]) / (h * h), (d[1] - 2 * b[1] + a[1]) / (h * h)]; };
  const velo = tt => { const a = pos(tt - h), d = pos(tt + h); return Math.hypot(d[0] - a[0], d[1] - a[1]) / (2 * h); };
  const KL = .022, TOPE = .3;
  const lx = tt => cl(acel(tt)[0] * KL, -TOPE, TOPE), lz = tt => cl(acel(tt)[1] * KL, -TOPE, TOPE);
  const agacha = tt => AGACHA[J.poseNom(tt)] ?? 1;
  const ponerOrig = J.poner;
  J.poner = tt => {
    ponerOrig(tt);
    const ry = raiz.rotation.y, wx = resorte(lx, tt), wz = resorte(lz, tt);
    const loX = wx * Math.cos(ry) - wz * Math.sin(ry), loZ = wx * Math.sin(ry) + wz * Math.cos(ry);
    F.rotation.set(loZ, 0, -loX);
    const v = velo(tt), vf = resorte(velo, tt), rb = cl((vf - v) * .018, -.09, .09);
    const ag = resorte(agacha, tt), ag0 = agacha(tt);
    const AF = c.fichaAncho ?? .8;      // 20-dic, director: la línea se amontonaba → fichas más delgadas
    F.scale.set(AF * (1 + (1 - ag) * .3 - rb * .5), ag * (1 + rb), AF * (1 + (1 - ag) * .3 - rb * .5));
    const pulso = cl(Math.abs(ag - ag0) * 7);
    aroM.opacity = .55 + .45 * pulso; haloM.opacity = .18 + .5 * pulso; halo.scale.setScalar(1 + pulso * .6);
    // estela
    for (let i = 0; i < NE_; i++) {
      const ti = tt - i * .035, p = pos(ti), q = pos(ti - .02), dx = p[0] - q[0], dz = p[1] - q[1], L = Math.hypot(dx, dz) || 1;
      const w = .36 * (1 - i / NE_) + .04, nx = -dz / L * w, nz = dx / L * w;
      ep.set([p[0] + nx, .035, p[1] + nz, p[0] - nx, .035, p[1] - nz], i * 6);
      const al = Math.pow(1 - i / NE_, 1.6) * cl((velo(ti) - 1.8) / 5) * .42; ea[i * 2] = ea[i * 2 + 1] = al;
    }
    eg.attributes.position.needsUpdate = true; eg.attributes.aA.needsUpdate = true;
    estela.visible = raiz.visible;
  };
  const enF = (x, y, z) => { raiz.updateMatrixWorld(true); return F.localToWorld(new THREE.Vector3(x, y, z)); };
  J.manoMundo = (lado = 'R') => enF(lado === 'L' ? .07 : -.07, .98, .33);
  J.manosMundo = () => enF(0, .98, .34);
  J.cabezaMundo = () => enF(0, 1.62, 0);
  J.pechoMundo = () => enF(0, 1.0, .26);
  J.ficha = F;
}
// tierra y pasto que saltan en cada arranque o corte de ficha (eventos precalculados de la ruta; t de jugada)
function patadasPasto(js) {
  const ev = [];
  for (const j of js) {
    const J = JUG[j.id]; if (!J || !J.ficha || !j.ruta || j.ruta.length < 2) continue;
    const t0 = j.ruta[0][0], t1 = j.ruta[j.ruta.length - 1][0], h = 1 / 30, pos = J.posEn;
    let ult = -9, vPrev = 0;
    for (let t = t0; t <= t1; t += 1 / 60) {
      const a = pos(t - h), b = pos(t), d = pos(t + h), ax = (d[0] - 2 * b[0] + a[0]) / (h * h), az = (d[1] - 2 * b[1] + a[1]) / (h * h), am = Math.hypot(ax, az);
      const v = Math.hypot(d[0] - a[0], d[1] - a[1]) / (2 * h);
      if ((am > 14 || (vPrev < 1.5 && v >= 1.5)) && t - ult > .45) { ev.push({ t, x: b[0], z: b[1], ax: am ? ax / am : 0, az: am ? az / am : 0 }); ult = t; }
      vPrev = v;
    }
  }
  if (!ev.length) return null;
  const P = 22, n = ev.length * P, pos = new Float32Array(n * 3), col = new Float32Array(n * 3), sem = [], r = A.rnd(404), cc = new THREE.Color();
  for (let i = 0; i < n; i++) {
    const tierra = r() < .3; cc.set(tierra ? '#5a4128' : ['#3f7a2c', '#4f8f35', '#2f6524'][Math.floor(r() * 3)]).multiplyScalar(.85 + r() * .3);
    col.set([cc.r, cc.g, cc.b], i * 3);
    sem.push([(r() - .5) * 1.6, 2.2 + r() * 3.2, (r() - .5) * 1.6, r() * .08, .9 + r() * .4]);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const m = new THREE.Points(g, new THREE.PointsMaterial({ size: .075, vertexColors: true, map: glowFicha(), alphaTest: .35, transparent: true, depthWrite: true }));
  m.frustumCulled = false; A.scene.add(m);
  return tj => {
    for (let e = 0; e < ev.length; e++) {
      const E_ = ev[e];
      for (let k = 0; k < P; k++) {
        const i = e * P + k, [sx, sy, sz, dl, vida] = sem[i], tau = tj - E_.t - dl;
        if (tau <= 0 || tau > vida) { pos.set([0, -50, 0], i * 3); continue; }
        const vx = -E_.ax * 2.6 + sx, vz = -E_.az * 2.6 + sz;
        pos.set([E_.x + vx * tau * .7, Math.max(.02, .1 + sy * tau - 5.4 * tau * tau), E_.z + vz * tau * .7], i * 3);
      }
    }
    g.attributes.position.needsUpdate = true;
  };
}
// anillo de impacto y destello cuando una ficha atrapa el balón (fin de cada segmento en vuelo)
function anillosAtrapada(segs) {
  const lst = [];
  for (const s of segs) {
    if (!s.a || s.t1 > 90 || segs.some(q => q.cae && Math.abs(q.t0 - s.t1) < .05)) continue;      // se le cayó: sin destello
    const fuerte = (s.alto || 0) >= .5, mR = new THREE.MeshBasicMaterial({ color: '#e9fbff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
    const ring = new THREE.Mesh(new THREE.RingGeometry(.9, 1, 72), mR); ring.rotation.x = -Math.PI / 2; A.scene.add(ring);
    const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowFicha(), color: '#ffffff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); A.scene.add(fl);
    lst.push(tj => {
      const tau = tj - s.t1, on = tau >= 0 && tau < .8; ring.visible = fl.visible = on; if (!on) return;
      const J = JUG[s.a]; if (!J) return; const [x, z] = J.posEn(tj), mano = J.manosMundo();
      const k = 1 - Math.pow(1 - tau / .8, 2.4), R = (fuerte ? 3.2 : 1.6) * k + .3;
      ring.position.set(x, .04, z); ring.scale.set(R, R, 1); mR.opacity = (fuerte ? .95 : .5) * (1 - tau / .8);
      fl.position.copy(mano); fl.scale.setScalar((fuerte ? 2.6 : 1.2) * (1 - cl(tau / .3)) + .01); fl.material.opacity = 1 - cl(tau / .3);
    });
  }
  return tj => lst.forEach(f => f(tj));
}

// ======================================================================================================== PASTO POR CAPAS (20-dic)
// «un pasto más real… el efecto de cabello de Blender»: shells (capas apiladas) con hojas por celda, viento que las mece,
// tono y altura variables, oclusión en la base; toma el color del campo (franjas de corte, líneas y números pintados quedan
// como pasto pintado). Solo cerca de la cámara (lejos = el campo plano de siempre). `c.capasPasto` = {n, alto, dens, lejos}.
function pastoCapas(c, mapCampo, X0, X1, Z0, Z1) {
  const o = c.capasPasto || {}, N = o.n || 20, ALTO = o.alto || .085, DENS = o.dens || 42, LEJOS = o.lejos || 30;
  const u = { uMap: { value: mapCampo }, uT: { value: 0 }, uDens: { value: DENS }, uLejos: { value: LEJOS }, uTam: { value: new THREE.Vector4(X0, X1, Z0, Z1) } };
  A.actualizables.push(t => { u.uT.value = t; });
  const geo = new THREE.PlaneGeometry(X1 - X0, Z1 - Z0); geo.rotateX(-Math.PI / 2);
  for (let i = 1; i <= N; i++) {
    const hf = i / N, m = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .9, metalness: 0 });
    m.onBeforeCompile = sh => {
      Object.assign(sh.uniforms, u); sh.uniforms.uH = { value: hf };
      sh.vertexShader = 'varying vec3 vWp;\n' + sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n vWp = (modelMatrix * vec4(transformed, 1.)).xyz;');
      sh.fragmentShader = `varying vec3 vWp; uniform sampler2D uMap; uniform float uT, uDens, uLejos, uH; uniform vec4 uTam;
        float hs(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
        vec2 hs2(vec2 p){ return vec2(hs(p), hs(p + 17.3)); }\n` + sh.fragmentShader.replace('#include <map_fragment>', `
        float dc = distance(cameraPosition, vWp);
        if (dc > uLejos) discard;
        vec2 w = vWp.xz + vec2(sin(uT * 1.7 + vWp.x * .35 + vWp.z * .21), cos(uT * 1.3 + vWp.z * .29)) * .012 * uH * uH;   // viento
        vec2 q = w * uDens, ce = floor(q); vec2 fq = fract(q) - .5;
        float best = 9., hb = 0.; vec2 idb = ce;
        for (int a = -1; a <= 1; a++) for (int b = -1; b <= 1; b++) {
          vec2 id = ce + vec2(a, b), of = hs2(id) - .5; float an = hs(id + 7.7) * 6.283; vec2 dr = vec2(cos(an), sin(an));
          vec2 dd = fq - vec2(a, b) - of * .8 - dr * uH * uH * .55;                       // cada hoja se inclina a su lado
          float d = length(vec2(dot(dd, dr) * .75, dot(dd, vec2(-dr.y, dr.x)) * 2.6));     // hoja plana y delgada
          if (d < best) { best = d; hb = .45 + .55 * hs(id + 3.1); idb = id; }
        }
        float rad = .42 * (1. - uH / hb);
        float lejos = smoothstep(uLejos * .55, uLejos, dc);
        if (uH > hb || best > rad || hs(idb + 9.7) < lejos) discard;
        vec2 uvC = vec2((vWp.x - uTam.x) / (uTam.y - uTam.x), (-vWp.z - uTam.z) / (uTam.w - uTam.z));
        vec3 base = texture2D(uMap, uvC).rgb;
        float vt = .82 + .36 * hs(idb + 5.5);
        diffuseColor.rgb = base * vt * mix(.42, 1.12, uH);`);
    };
    const s = new THREE.Mesh(geo, m); s.position.y = ALTO * hf; s.receiveShadow = true; s.castShadow = false; s.renderOrder = -1; A.scene.add(s);
  }
}

// ======================================================================================================== LUZ Y AIRE (20-dic)
// rayos de luz que entran por el techo ETFE (haces volumétricos aditivos a lo largo del sol), polvo en el aire y un destello
// leve del sol (lens flare en el HUD). `c.rayos === false` / `c.polvoAire === false` / `c.flare === false` los apagan.
function luzYAire(c) {
  const S = A.scene, sd = new THREE.Vector3(...(c.solDirRayos || [-56, 46, 40])).normalize(), r = A.rnd(c.semilla || 91);
  if (c.rayos !== false) {
    const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false,
      uniforms: { uT: { value: 0 }, uK: { value: c.rayosK ?? .045 } },
      vertexShader: 'varying vec3 vN, vV; varying float vY; void main(){ vec4 wp = modelMatrix * vec4(position, 1.); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - wp.xyz); vY = uv.y; gl_Position = projectionMatrix * viewMatrix * wp; }',
      fragmentShader: 'uniform float uT, uK; varying vec3 vN, vV; varying float vY; void main(){ float f = pow(abs(dot(normalize(vN), normalize(vV))), 2.2); float a = uK * f * smoothstep(0., .25, vY) * smoothstep(1., .55, vY) * (.75 + .25 * sin(uT * .6 + vY * 9.)); gl_FragColor = vec4(vec3(1., .96, .86) * a, a); }' });
    A.actualizables.push(t => { mat.uniforms.uT.value = t; });
    const YT = (c.techoY || 58) + 5, nR = c.nRayos || 9;
    for (let i = 0; i < nR; i++) {
      const bx = -35 + r() * 100, bz = -34 + r() * 68, L = YT / sd.y, ancho = 3 + r() * 5;
      const g = new THREE.CylinderGeometry(ancho, ancho * 1.15, L, 24, 1, true); g.translate(0, L / 2, 0);
      const m = new THREE.Mesh(g, mat); m.position.set(bx, 0, bz);
      m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), sd); m.frustumCulled = false; S.add(m);
    }
  }
  if (c.polvoAire !== false) {
    const n = c.nPolvo || 1200, p = new Float32Array(n * 3), sem = [];
    for (let i = 0; i < n; i++) sem.push([-20 + r() * 90, r() * 14, -32 + r() * 64, r() * 6.28, .2 + r() * .5]);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    const m = new THREE.Points(g, new THREE.PointsMaterial({ size: .03, map: glowFicha(), color: '#fff3dc', transparent: true, opacity: .28, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    m.frustumCulled = false; S.add(m);
    A.actualizables.push(t => {
      for (let i = 0; i < n; i++) { const [x, y, z, f, v] = sem[i]; p.set([x + Math.sin(t * v + f) * .6 + t * .05, (y + t * v * .08) % 14, z + Math.cos(t * v * .8 + f) * .6], i * 3); }
      g.attributes.position.needsUpdate = true;
    });
  }
  if (c.flare !== false && A.trasRender) {
    const H = escenaHUD(), sp = [];
    const tex = glowFicha();
    for (const [k, s, col] of [[0, .32, '#fff4dc'], [.35, .05, '#ffd9a0'], [.6, .09, '#a8d8ff'], [.85, .035, '#ffe6b0'], [1.25, .14, '#b8ffd8']]) {
      const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, color: col, transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
      m.renderOrder = 40; H.add(m); sp.push([m, k, s]);
    }
    HUD_FNS.push(() => {
      const cam = A.camera, P = cam.position.clone().addScaledVector(sd, 500), v = P.clone().project(cam);
      const de = cam.getWorldDirection(new THREE.Vector3()).dot(sd), fuera = Math.max(Math.abs(v.x), Math.abs(v.y));
      const k = de > 0 ? cl(1.5 - fuera) * (c.flareK ?? .55) : 0;
      for (const [m, f, s] of sp) {
        m.visible = k > .01; if (!m.visible) continue;
        const x = v.x * (1 - f), y = v.y * (1 - f), w = new THREE.Vector3(x, y, .5).unproject(cam);
        const d = cam.position.distanceTo(w), e = d * Math.tan(cam.fov * Math.PI / 360) * 2 * s;
        m.position.copy(w); m.scale.set(e, e, 1); m.material.opacity = k * (f === 0 ? 1 : .5);
      }
    });
  }
}
