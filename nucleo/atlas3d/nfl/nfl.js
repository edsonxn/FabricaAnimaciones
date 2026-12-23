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
import * as V3 from './nfl_v3.js';     // [Tlacuache 21-dic-2026] kit v3 «atardecer» (opt-in)

let A = null;
const M = 1 / 0.9144;                 // metros → yardas
const JUG = {};                       // id → jugador
let BALON_EN = null;                  // t de jugada → posición del balón (v3: hilo)
let RELOJ = t => t;                   // tiempo de escena → tiempo de la jugada
const tJ = (J, t) => J.relojPropio ? lineal(J.relojPropio, t) : RELOJ(t);   // t de jugada de ESE jugador
const CIAN = '#29d3ff', NARANJA = '#ff7a1a';

export function registrar(api) {
  A = api; V3.iniciar(api);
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
  const CIN = !!c.cinematico;   // [Neon 21-dic-2026] Estadio Super Bowl Nocturno Cinemático (alto contraste, focos, LEDs, pasto real)
  const DIA = !!c.dia && !CIN;  // DE DÍA (20-dic, el usuario) — en modo cinemático manda iluminación nocturna dramática con pasto 3D
  const TARDE = !!c.tarde && DIA;   // [Tlacuache 21-dic] v3: sol bajo, cielo tras cristales, público vivo, pasto que reacciona
  if (c.pisoVivo) V3.abrePiso(c.pisoVivo === true ? null : c.pisoVivo);
  const PX = c.px || 56, X0 = -64, X1 = 64, Z0 = -31, Z1 = 31;
  const cv = document.createElement('canvas'); cv.width = (X1 - X0) * PX; cv.height = (Z1 - Z0) * PX;
  const g = cv.getContext('2d');
  const px = x => (x - X0) * PX, pz = z => (z - Z0) * PX;
  const P1 = c.pasto || (CIN ? ['#144522', '#236835'] : (DIA ? ['#3b7431', '#468439'] : ['#24532a', '#28592e']));
  g.fillStyle = c.pastoFuera || (CIN ? '#0e2d17' : (DIA ? '#3a6f30' : '#1f4724')); g.fillRect(0, 0, cv.width, cv.height);
  for (let x = -50; x < 50; x += 5) { g.fillStyle = P1[((x + 50) / 5) % 2]; g.fillRect(px(x), pz(-26.667), 5 * PX + 1, 53.333 * PX); }
  // zonas de anotación (color del equipo, tramado diagonal + pintura deportiva desgastada SIN logos oficiales [Neon Ronda 6])
  for (const [lado, s] of [['izq', -1], ['der', 1]]) {
    const z = (c.zonas || {})[lado] || {}; const xa = s < 0 ? -60 : 50;
    g.fillStyle = z.color || '#123a2a'; g.fillRect(px(xa), pz(-26.667), 10 * PX, 53.333 * PX);
    g.save(); g.beginPath(); g.rect(px(xa), pz(-26.667), 10 * PX, 53.333 * PX); g.clip();
    g.strokeStyle = z.color2 || 'rgba(255,255,255,.07)'; g.lineWidth = 1.2 * PX;
    for (let k = -80; k < 80; k += 3) { g.beginPath(); g.moveTo(px(xa + k), pz(-27)); g.lineTo(px(xa + k + 54), pz(27)); g.stroke(); }
    if (CIN || TARDE) {
      g.save();
      g.translate(px(xa + 5.0), pz(0));
      g.rotate(s < 0 ? -Math.PI / 2 : Math.PI / 2);
      g.font = `900 ${Math.round(5.4 * PX)}px Bahnschrift, "Arial Black", sans-serif`;
      g.textAlign = 'center'; g.textBaseline = 'middle';
      const lblEZ = z.texto ?? (s < 0 ? 'PHILADELPHIA' : 'NEW ENGLAND');
      g.strokeStyle = s < 0 ? 'rgba(165,180,188,.34)' : 'rgba(200,24,52,.32)';
      g.lineWidth = .32 * PX; g.strokeText(lblEZ, 0, 0);
      g.fillStyle = TARDE ? 'rgba(244,246,244,.86)' : 'rgba(232,240,238,.20)'; g.fillText(lblEZ, 0, 0);
      g.restore();
    }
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
  if (DIA || CIN) {   // [Neon 21-dic-2026] Ronda 4: línea punteada de restricción en banda + pintura limpia sin brillo gris de lija
    if (CIN) {
      g.fillStyle = 'rgba(240,244,240,.65)';
      for (let x = -50; x <= 50; x += 1.2) {
        g.fillRect(px(x), pz(29.05), .55 * PX, .14 * PX);
        g.fillRect(px(x), pz(-29.19), .55 * PX, .14 * PX);
      }
    }
    g.save(); g.globalCompositeOperation = 'multiply'; g.globalAlpha = CIN ? .10 : .22; g.fillStyle = g.createPattern(nz, 'repeat'); g.fillRect(0, 0, cv.width, cv.height); g.restore();
  }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  tex.generateMipmaps = true; tex.minFilter = THREE.LinearMipmapLinearFilter;
  const mCampo = new THREE.MeshStandardMaterial({ map: tex, roughness: CIN ? .91 : .88, metalness: 0 });
  if (DIA || CIN) detallePasto(mCampo, X1 - X0, Z1 - Z0);
  const campo = new THREE.Mesh(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0), mCampo);
  campo.rotation.x = -Math.PI / 2; campo.receiveShadow = true; S.add(campo);
  if ((DIA || CIN) && c.briznas !== false) briznas(c, P1);
  if ((DIA || CIN) && c.capasPasto !== false) pastoCapas(c, tex, X0, X1, Z0, Z1);      // 20-dic: pasto «hair» por capas cerca de la cámara
  const fuera = new THREE.Mesh(new THREE.PlaneGeometry(400, 300), new THREE.MeshStandardMaterial({ color: c.pastoLejos || (CIN ? '#0b1812' : (DIA ? '#35652c' : '#1c3d1e')), roughness: .95 }));
  fuera.rotation.x = -Math.PI / 2; fuera.position.y = -.02; fuera.receiveShadow = true; S.add(fuera);
  // [Neon 21-dic-2026] Ronda 4: Banda lateral VIVA (marcadores de yarda con números G/10/20/30, cadena 1st down + caja "4",
  // bancas con enfriadores, siluetas de staff/suplentes y cámaras de broadcast con tally LED rojo)
  const texYarda = lbl => {
    const k = document.createElement('canvas'); k.width = 256; k.height = 192; const q = k.getContext('2d');
    q.fillStyle = '#11151d'; q.fillRect(0, 0, 256, 192);
    q.fillStyle = '#e8a825'; q.fillRect(0, 0, 256, 22); q.fillRect(0, 174, 256, 18);
    q.fillStyle = '#ffffff'; q.font = '700 126px Bahnschrift, "Arial Black", sans-serif'; q.textAlign = 'center'; q.textBaseline = 'middle';
    q.fillText(lbl, 128, 102);
    const t = new THREE.CanvasTexture(k); t.colorSpace = THREE.SRGBColorSpace; return t;
  };
  const mBlkLado = new THREE.MeshStandardMaterial({ color: '#11161e', roughness: .7, metalness: .15 });
  const mBan = new THREE.MeshStandardMaterial({ color: '#39434f', roughness: .45, metalness: .65 });
  const mCoolO = new THREE.MeshStandardMaterial({ color: '#ff6d14', roughness: .35, metalness: .1 });
  const mCoolT = new THREE.MeshStandardMaterial({ color: '#eef2f5', roughness: .4 });
  const mCam = new THREE.MeshStandardMaterial({ color: '#181e27', roughness: .4, metalness: .6 });
  const mTally = new THREE.MeshBasicMaterial({ color: '#ff1f2d' });
  const mStaff = new THREE.MeshStandardMaterial({ color: '#141d26', roughness: .85 });
  const mAsta = new THREE.MeshStandardMaterial({ color: '#1a2028', roughness: .5, metalness: .5 });
  for (const s of [1, -1]) {
    const b = new THREE.Mesh(new THREE.PlaneGeometry(76, 7), new THREE.MeshStandardMaterial({ color: CIN ? '#0b1118' : '#101a14', roughness: .92 }));
    b.rotation.x = -Math.PI / 2; b.position.set(0, .005, s * 34.5); b.receiveShadow = true; S.add(b);
    if (CIN) {
      for (let x = -50; x <= 50; x += 10) {
        const lbl = Math.abs(x) === 50 ? 'G' : String(50 - Math.abs(x));
        const mF = new THREE.MeshStandardMaterial({ map: texYarda(lbl), roughness: .55 });
        const blk = new THREE.Mesh(new THREE.BoxGeometry(.95, .62, .48), [mBlkLado, mBlkLado, mBlkLado, mBlkLado, mF, mF]);
        blk.position.set(x, .31, s * 29.8); blk.castShadow = true; S.add(blk);
      }
      for (const bx of [-22, -6, 10, 26]) {
        const ban = new THREE.Mesh(new THREE.BoxGeometry(10, .48, .9), mBan);
        ban.position.set(bx, .45, s * 33.8); ban.castShadow = true; S.add(ban);
        const clC = new THREE.Mesh(new THREE.CylinderGeometry(.32, .30, .72, 16), mCoolO);
        clC.position.set(bx + 5.7, .36, s * 33.8); clC.castShadow = true; S.add(clC);
        const clT = new THREE.Mesh(new THREE.CylinderGeometry(.33, .33, .1, 16), mCoolT);
        clT.position.set(bx + 5.7, .76, s * 33.8); S.add(clT);
      }
      const rSt = A.rnd(s > 0 ? 71 : 83);
      for (let k = 0; k < 22; k++) {
        const sx = -32 + rSt() * 72, sz = s * (31.4 + rSt() * 2.2);
        const st = new THREE.Mesh(new THREE.CylinderGeometry(.22, .28, 1.45, 10), mStaff);
        st.position.set(sx, .72, sz); st.castShadow = true; S.add(st);
        const hd = new THREE.Mesh(new THREE.SphereGeometry(.17, 10, 8), mStaff);
        hd.position.set(sx, 1.56, sz); S.add(hd);
      }
      for (const cx of [18, 42, 56]) {
        const cg = new THREE.Group(); cg.position.set(cx, 0, s * 30.8);
        const trip = new THREE.Mesh(new THREE.CylinderGeometry(.06, .35, 1.35, 6), mCam); trip.position.y = .68; cg.add(trip);
        const body = new THREE.Mesh(new THREE.BoxGeometry(.42, .32, .72), mCam); body.position.set(0, 1.48, 0); body.castShadow = true; cg.add(body);
        const lens = new THREE.Mesh(new THREE.CylinderGeometry(.09, .11, .45, 12), mCam); lens.rotation.x = Math.PI / 2; lens.position.set(0, 1.48, -s * .45); cg.add(lens);
        const tally = new THREE.Mesh(new THREE.SphereGeometry(.045, 8, 8), mTally); tally.position.set(0, 1.68, -s * .22); cg.add(tally);
        S.add(cg);
      }
    }
  }
  if (CIN) {
    // [Neon 21-dic-2026] Ronda 4: Cadena completa de 1st Down + caja de Down con el número "4" pintado en la banda z+
    const mPost = new THREE.MeshStandardMaterial({ color: '#ff6a14', roughness: .35, metalness: .2, emissive: '#ff4800', emissiveIntensity: .38 });
    const cDown = document.createElement('canvas'); cDown.width = cDown.height = 192; const gd = cDown.getContext('2d');
    gd.fillStyle = '#141820'; gd.fillRect(0, 0, 192, 192); gd.strokeStyle = '#ff6a14'; gd.lineWidth = 14; gd.strokeRect(7, 7, 178, 178);
    gd.fillStyle = '#ffffff'; gd.font = '700 135px Bahnschrift, "Arial Black", sans-serif'; gd.textAlign = 'center'; gd.textBaseline = 'middle'; gd.fillText('4', 96, 102);
    const tDown = new THREE.CanvasTexture(cDown); tDown.colorSpace = THREE.SRGBColorSpace;
    const mDownBox = new THREE.MeshStandardMaterial({ map: tDown, roughness: .45 });
    const astaD = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, 2.5, 10), mAsta); astaD.position.set(49.0, 1.25, 29.2); astaD.castShadow = true; S.add(astaD);
    const boxD = new THREE.Mesh(new THREE.BoxGeometry(.55, .62, .12), mDownBox); boxD.position.set(49.0, 2.55, 29.2); S.add(boxD);
    for (const cx of [50.0, 60.0]) {
      const asta = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, 2.5, 10), mAsta); asta.position.set(cx, 1.25, 29.5); asta.castShadow = true; S.add(asta);
      const disco = new THREE.Mesh(new THREE.CylinderGeometry(.32, .32, .08, 24), mPost); disco.rotation.x = Math.PI / 2; disco.position.set(cx, 2.48, 29.5); S.add(disco);
    }
    const cadena = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, 10.0, 8), new THREE.MeshStandardMaterial({ color: '#b8c4d0', roughness: .3, metalness: .85 }));
    cadena.rotation.z = Math.PI / 2; cadena.position.set(55.0, .06, 29.5); S.add(cadena);
  }
  // ---------- postes Pro (amarillos, acolchado detallado, red negra de contención y cintas de viento animadas [Neon Ronda 4])
  const amar = new THREE.MeshStandardMaterial({ color: c.poste || '#f5d428', roughness: .38, metalness: .35 });
  const cil = (r, h, mat) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 14), mat); m.castShadow = true; return m; };
  const cintasViento = [];
  const redTex = (() => {
    const rc = document.createElement('canvas'); rc.width = rc.height = 128; const rg = rc.getContext('2d');
    rg.clearRect(0, 0, 128, 128); rg.strokeStyle = 'rgba(20,26,34,.75)'; rg.lineWidth = 3;
    for (let k = 0; k < 128; k += 16) { rg.beginPath(); rg.moveTo(k, 0); rg.lineTo(k, 128); rg.moveTo(0, k); rg.lineTo(128, k); rg.stroke(); }
    const t = new THREE.CanvasTexture(rc); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(16, 12); return t;
  })();
  const mRed = new THREE.MeshBasicMaterial({ map: redTex, transparent: true, opacity: .65, side: THREE.DoubleSide, depthWrite: false });
  const mPad = new THREE.MeshStandardMaterial({ color: c.acolchado || '#161c28', roughness: .75 });
  const mPadBand = new THREE.MeshStandardMaterial({ color: '#ffd24a', roughness: .4, metalness: .3 });
  for (const s of [1, -1]) {
    const P = new THREE.Group(); P.position.x = s * 60; S.add(P);
    const base = cil(.17, 3.4, amar); base.position.set(s * 2.0, 1.7, 0); P.add(base);
    const pad = cil(.38, 2.2, mPad); pad.position.set(s * 2.0, 1.1, 0); P.add(pad);
    for (const py of [.4, 1.8]) { const bd = new THREE.Mesh(new THREE.CylinderGeometry(.395, .395, .14, 16), mPadBand); bd.position.set(s * 2.0, py, 0); P.add(bd); }
    const cuello = new THREE.Mesh(new THREE.TorusGeometry(1.0, .13, 10, 20, Math.PI / 2), amar); cuello.castShadow = true;
    cuello.rotation.y = s > 0 ? 0 : Math.PI; cuello.position.set(s * 1.0, 3.33, 0); cuello.rotation.z = 0;
    P.add(cuello);
    const trav = cil(.11, 6.167, amar); trav.rotation.x = Math.PI / 2; trav.position.set(0, 3.333 + 1.0, 0); P.add(trav);
    const col = cil(.1, 1.0, amar); col.position.set(0, 3.333 + .5, 0); P.add(col);
    for (const z of [-3.083, 3.083]) {
      const up = cil(.075, 11.67, amar); up.position.set(0, 4.333 + 5.835, z); P.add(up);
      const cGeo = new THREE.PlaneGeometry(.15, 1.45, 1, 6); cGeo.translate(0, -.72, 0);
      const cinta = new THREE.Mesh(cGeo, new THREE.MeshBasicMaterial({ color: '#ff521c', side: THREE.DoubleSide }));
      cinta.position.set(-s * .1, 4.333 + 11.67 - .05, z); P.add(cinta);
      cintasViento.push([cinta, s, z]);
    }
    if (CIN) {
      const net = new THREE.Mesh(new THREE.PlaneGeometry(15, 13), mRed);
      net.rotation.y = Math.PI / 2; net.position.set(s * 5.2, 7.5, 0); P.add(net);
      for (const nz of [-7.5, 7.5]) {
        const mast = new THREE.Mesh(new THREE.CylinderGeometry(.07, .09, 14.5, 10), mAsta);
        mast.position.set(s * 5.2, 7.25, nz); P.add(mast);
      }
    }
  }
  if (cintasViento.length) {
    A.actualizables.push(t => {
      for (const [ct, s, z] of cintasViento) {
        ct.rotation.z = .28 + Math.sin(t * 5.5 + z) * .22;
        ct.rotation.x = Math.cos(t * 4.2 + s) * .16;
      }
    });
  }
  const pil = new THREE.MeshStandardMaterial({ color: '#ff6a12', roughness: .42, emissive: '#ff4400', emissiveIntensity: CIN ? .45 : .15 });
  const pilCam = new THREE.MeshStandardMaterial({ color: '#11151c', roughness: .3, metalness: .7 });
  for (const x of [-60, -50, 50, 60]) for (const z of [-26.8, 26.8]) {
    const pxp = x + (Math.abs(x) === 50 ? Math.sign(x) * .1 : -Math.sign(x) * .1);
    const p = new THREE.Mesh(new THREE.BoxGeometry(.13, .54, .13), pil); p.position.set(pxp, .27, z); p.castShadow = true; S.add(p);
    if (CIN) {
      const cap = new THREE.Mesh(new THREE.BoxGeometry(.135, .06, .135), pilCam); cap.position.set(pxp, .54, z); S.add(cap);
    }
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
    (c.led || (CIN ? ['#005d68', '#29d3ff', '#f5b83d', '#0b2f4a', '#007a6e', '#29d3ff', '#005d68'] : ['#0d3a5c', '#1b5f7a', '#0d3a5c', '#3a1d5c', '#0d3a5c'])).forEach((col, i, arr) => gr.addColorStop(i / (arr.length - 1), col));
    gl.fillStyle = gr; gl.fillRect(0, 20, 4096, 38);
    if (CIN) {
      // [Neon 21-dic-2026] segmentos gráficos LED animados (sin logos oficiales) para dar energía de transmisión Super Bowl
      gl.fillStyle = 'rgba(255,255,255,.22)';
      for (let x = 0; x < 4096; x += 256) { gl.fillRect(x + 20, 26, 90, 8); gl.fillRect(x + 20, 40, 140, 6); }
    }
    for (let x = 0; x < 4096; x += 6) { gl.fillStyle = 'rgba(0,0,0,.35)'; gl.fillRect(x, 20, 2, 38); }
    const lt = new THREE.CanvasTexture(lc); lt.colorSpace = THREE.SRGBColorSpace; lt.wrapS = THREE.RepeatWrapping; lt.repeat.x = 6;
    const muroMat = new THREE.MeshStandardMaterial({ map: lt, emissiveMap: lt, emissive: '#ffffff', emissiveIntensity: c.ledK ?? (CIN ? 1.15 : .55), roughness: .6, side: THREE.DoubleSide });
    const muro = new THREE.Mesh(gm, muroMat);
    muro.receiveShadow = true; S.add(muro);
    if (CIN) {
      // [Neon 21-dic-2026] Ronda 3: LEDs perimetrales reactivos al Touchdown (cambian a barrido rápido esmeralda/oro en tdEn)
      const tdT_led = c.tdEn ?? 9999;
      A.actualizables.push(t => {
        const td = cl((t - tdT_led) / .3);
        lt.offset.x = (t * (0.035 + 0.14 * td)) % 1;
        muroMat.emissiveIntensity = (c.ledK ?? 1.15) * (1 + td * (0.75 + 0.35 * Math.sin(t * 14)));
        muroMat.emissive.set(td > .05 ? '#a8ffdf' : '#ffffff');
      });
      // [Neon 21-dic-2026] Ronda 5: Segundo y tercer ribbon board LED en fascias más bajas (visibles en contrapicado 3D)
      for (const [dRib, y0Rib, y1Rib] of [[12.5, 6.4, 7.6], [23.5, 13.0, 14.3]]) {
        const p2 = perimetro(dRib, .9); p2.push(p2[0]);
        const pos2 = [], uv2 = [], idx2 = [];
        p2.forEach(([x, z], i) => { pos2.push(x, y0Rib, z, x, y1Rib, z); uv2.push(i / (p2.length - 1), 0, i / (p2.length - 1), 1); if (i) { const a = (i - 1) * 2; idx2.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } });
        const gm2 = new THREE.BufferGeometry(); gm2.setAttribute('position', new THREE.Float32BufferAttribute(pos2, 3)); gm2.setAttribute('uv', new THREE.Float32BufferAttribute(uv2, 2)); gm2.setIndex(idx2); gm2.computeVertexNormals();
        S.add(new THREE.Mesh(gm2, muroMat));
      }
    }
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
  const grisG = new THREE.MeshStandardMaterial({ color: CIN ? '#0b0f18' : (DIA ? '#5a606a' : '#16181e'), roughness: .94 });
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
    const VIVO = c.publico && c.publico.vivo, n = ocupa.length, geo = VIVO ? V3.geoAficionado() : new THREE.BoxGeometry(.42, .72, .3); if (!VIVO) geo.translate(0, .36, 0);
    const cab = new THREE.SphereGeometry(.13, 8, 6); cab.translate(0, .86, 0);
    const mat = new THREE.MeshLambertMaterial({ color: '#ffffff' }), matC = new THREE.MeshLambertMaterial({ color: '#c79a7a' });
    if (VIVO) V3.publicoVivo([[mat, true], [matC, false]], c.publico.euforia);
    const I = new THREE.InstancedMesh(geo, mat, n), Ic = new THREE.InstancedMesh(cab, matC, n);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), col = new THREE.Color(), pieles = ['#8a5a3c', '#c79a7a', '#e0b896', '#5e3b26', '#a87454'];
    ocupa.forEach(([x, y, z, nx, nz], i) => {
      e.set(0, Math.atan2(-nx, -nz) + (rP() - .5) * .5, 0); q.setFromEuler(e);
      const s = .9 + rP() * .25; m4.compose(new THREE.Vector3(x + (rP() - .5) * .2, y, z + (rP() - .5) * .2), q, new THREE.Vector3(s, s * (rP() < .25 ? 1.25 : 1), s));
      I.setMatrixAt(i, m4); Ic.setMatrixAt(i, m4);
      // [Neon 21-dic-2026] Ronda 2: gradas nocturnas en penumbra profunda (adiós efecto Roblox claro) para resaltar luces y flashes
      I.setColorAt(i, col.set(colorAzar()).multiplyScalar(CIN ? (.14 + rP() * .12) : (DIA ? .8 + rP() * .3 : .5 + rP() * .25)));
      Ic.setColorAt(i, col.set(pieles[Math.floor(rP() * pieles.length)]).multiplyScalar(CIN ? .22 : 1));
    });
    S.add(I, Ic);
    // destellos de teléfonos / flashes (en TD se intensifican estroboscópicamente [Neon 21-dic-2026])
    if ((c.publico && c.publico.flashes) ?? (!DIA || CIN)) {
      const nf = Math.min(CIN ? 4200 : 1600, n), pf = new Float32Array(nf * 3), fa = new Float32Array(nf);
      for (let i = 0; i < nf; i++) { const o = ocupa[Math.floor(rP() * n)]; pf.set([o[0], o[1] + 1.1, o[2]], i * 3); fa[i] = rP() * 100; }
      const gf = new THREE.BufferGeometry(); gf.setAttribute('position', new THREE.BufferAttribute(pf, 3)); gf.setAttribute('fase', new THREE.BufferAttribute(fa, 1));
      const tdT = c.tdEn ?? 9999;
      const mf = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 }, uH: { value: 1080 }, uTd: { value: tdT } },
        vertexShader: 'attribute float fase; uniform float uT, uH, uTd; varying float vA; void main(){ vec4 mv = modelViewMatrix * vec4(position,1.); gl_Position = projectionMatrix * mv;'
          + ' float boost = smoothstep(uTd - .08, uTd + .22, uT); float rate = mix(5.5, 16.0, boost); float thr = mix(.85, .58, boost);'
          + ' float k = fract(sin(floor(uT * rate + fase) * 12.9898 + fase) * 43758.5453); vA = step(thr, k) * (.65 + .45 * k) * mix(.95, 1.85, boost); gl_PointSize = uH * mix(.0048, .0085, boost) * (60. / max(-mv.z, 1.)) + 1.8; }',
        fragmentShader: 'varying float vA; void main(){ vec2 d = gl_PointCoord - .5; float a = exp(-dot(d, d) * 14.) * vA; gl_FragColor = vec4(vec3(1., .96, .88) * a, a); }' });
      const pts = new THREE.Points(gf, mf); pts.frustumCulled = false; S.add(pts);
      A.actualizables.push(t => { mf.uniforms.uT.value = t; mf.uniforms.uH.value = A.H; });
    }
  }
  // techo: plano oscuro + cerchas arquitectónicas + Jumbotron gigante animado en endzone + anillo de focos + haces volumétricos [Neon Ronda 4]
  const YT = c.techoY || 58;
  const techo = new THREE.Mesh(new THREE.PlaneGeometry(320, 240), TARDE ? V3.techoAtardecer() : DIA ? techoETFE() : new THREE.MeshBasicMaterial({ color: c.techoColor || (CIN ? '#060a12' : '#07090e'), side: THREE.DoubleSide }));
  techo.rotation.x = Math.PI / 2; techo.position.y = YT + 6; S.add(techo);
  if (CIN) {
    const mTruss = new THREE.MeshStandardMaterial({ color: '#1b2330', roughness: .55, metalness: .65 });
    for (let x = -70; x <= 70; x += 28) {
      const viga = new THREE.Mesh(new THREE.BoxGeometry(1.4, 2.2, 165), mTruss); viga.position.set(x, YT + 2, 0); S.add(viga);
    }
    for (const vz of [-48, 0, 48]) {
      const longV = new THREE.Mesh(new THREE.BoxGeometry(180, 1.6, 1.6), mTruss); longV.position.set(0, YT + 3.2, vz); S.add(longV);
    }
    const mVom = new THREE.MeshBasicMaterial({ color: '#ffcf86', transparent: true, opacity: .68, fog: true });
    const pVom = perimetro(14, 1);
    for (let i = 0; i < 16; i++) {
      const [vx, vz, nx, nz] = pVom[Math.floor(i / 16 * pVom.length)];
      const vm = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 2.5), mVom);
      vm.position.set(vx, 8.6, vz); vm.lookAt(vx - nx * 10, 8.6, vz - nz * 10); S.add(vm);
    }
    // [Neon 21-dic-2026] Ronda 5: Anillo de palcos iluminados de 2.º nivel (visibles en contrapicado detrás del endzone y bandas)
    {
      const pcL = document.createElement('canvas'); pcL.width = 256; pcL.height = 64; const gpl = pcL.getContext('2d');
      gpl.fillStyle = '#080c14'; gpl.fillRect(0, 0, 256, 64);
      for (let wx = 8; wx < 248; wx += 32) {
        const wgr = gpl.createLinearGradient(0, 12, 0, 52);
        wgr.addColorStop(0, '#ffe3a8'); wgr.addColorStop(1, '#d98c38');
        gpl.fillStyle = wgr; gpl.fillRect(wx, 12, 22, 38);
      }
      const ptL = new THREE.CanvasTexture(pcL); ptL.wrapS = THREE.RepeatWrapping; ptL.colorSpace = THREE.SRGBColorSpace;
      const mPalcoL = new THREE.MeshBasicMaterial({ map: ptL, side: THREE.DoubleSide, fog: true });
      for (const [dP, yP] of [[15.5, 8.4], [25.5, 14.8]]) {
        const pL = perimetro(dP, 2.0); pL.push(pL[0]);
        const posL = [], uvL = [], idxL = [];
        pL.forEach(([x, z], i) => { posL.push(x, yP, z, x, yP + 2.1, z); uvL.push(i * .45, 0, i * .45, 1); if (i) { const a = (i - 1) * 2; idxL.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } });
        const gL = new THREE.BufferGeometry(); gL.setAttribute('position', new THREE.Float32BufferAttribute(posL, 3)); gL.setAttribute('uv', new THREE.Float32BufferAttribute(uvL, 2)); gL.setIndex(idxL);
        S.add(new THREE.Mesh(gL, mPalcoL));
      }
    }
    // [Neon 21-dic-2026] Ronda 6: Jumbotrons encuadrados COMPLETOS (nunca cortados arriba ni chocando con el scorebug 2D)
    const jW = 1024, jH = 384, jCv = document.createElement('canvas'); jCv.width = jW; jCv.height = jH; const jg = jCv.getContext('2d');
    const jTex = new THREE.CanvasTexture(jCv); jTex.colorSpace = THREE.SRGBColorSpace; jTex.anisotropy = 8;
    const jMatScr = new THREE.MeshBasicMaterial({ map: jTex, fog: false });
    const crearJumbotron = (px, py, pz, ry, an, al) => {
      const grp = new THREE.Group(); grp.position.set(px, py, pz); grp.rotation.y = ry;
      grp.add(new THREE.Mesh(new THREE.PlaneGeometry(an, al), jMatScr));
      const frm = new THREE.Mesh(new THREE.BoxGeometry(an + 1.4, al + 1.4, 1.2), mTruss); frm.position.z = -.75; grp.add(frm);
      for (const sx of [-an * .34, an * .34]) { const sup = new THREE.Mesh(new THREE.BoxGeometry(.9, 26, .9), mTruss); sup.position.set(sx, al * .5 + 13, -.8); grp.add(sup); }
      S.add(grp);
    };
    crearJumbotron(72.0, 6.8, 12.2, -Math.PI / 2 - .16, 23, 7.6);    // endzone derecha: entra COMPLETO en tercio superior izquierdo del TD
    crearJumbotron(49.0, 7.6, -39.2, 0, 22, 7.2);                    // lateral norte (visible en freeze sin chocar HUD)
    crearJumbotron(49.0, 7.6, 39.2, Math.PI, 22, 7.2);               // lateral sur
    const tdT_jb = c.tdEn ?? 9999;
    let jUlt = -1;
    const dibJumbotron = t => {
      const esTd = t >= tdT_jb, phase = esTd ? Math.floor((t - tdT_jb) * 6) % 2 : 0;
      const key = (esTd ? 10 : 0) + phase;
      if (key === jUlt) return; jUlt = key;
      jg.fillStyle = esTd ? (phase ? '#042d23' : '#081f2e') : '#060f1e'; jg.fillRect(0, 0, jW, jH);
      const grJ = jg.createLinearGradient(0, 0, jW, 0);
      if (esTd) { grJ.addColorStop(0, '#00e6a8'); grJ.addColorStop(.5, '#ffd24a'); grJ.addColorStop(1, '#00e6a8'); }
      else { grJ.addColorStop(0, '#006872'); grJ.addColorStop(.5, '#29d3ff'); grJ.addColorStop(1, '#0d2b57'); }
      jg.fillStyle = grJ; jg.fillRect(0, 0, jW, 20); jg.fillRect(0, jH - 20, jW, 20);
      jg.textAlign = 'center'; jg.textBaseline = 'middle';
      if (esTd) {
        jg.shadowColor = '#ffd24a'; jg.shadowBlur = 24; jg.fillStyle = phase ? '#ffd24a' : '#00f0b5';
        jg.font = '900 132px Bahnschrift, "Arial Black", sans-serif'; jg.fillText('TOUCHDOWN!', jW / 2, 152);
        jg.shadowBlur = 0; jg.fillStyle = '#ffffff'; jg.font = '700 62px Bahnschrift, Arial, sans-serif';
        jg.fillText('PHILLY SPECIAL  ·  PHI 21  -  NE 12', jW / 2, 276);
      } else {
        jg.fillStyle = '#29d3ff'; jg.font = '700 54px Bahnschrift, Arial, sans-serif'; jg.fillText('SUPER BOWL LII  ·  4TH & GOAL', jW / 2, 92);
        jg.fillStyle = '#ffffff'; jg.font = '900 118px Bahnschrift, "Arial Black", sans-serif'; jg.fillText('PHI 15   ·   NE 12', jW / 2, 206);
        jg.fillStyle = '#ffd24a'; jg.font = '700 50px Bahnschrift, Arial, sans-serif'; jg.fillText('2ND QTR  0:38   |   MINNEAPOLIS', jW / 2, 308);
      }
      jg.fillStyle = 'rgba(0,0,0,.25)'; for (let y = 0; y < jH; y += 6) jg.fillRect(0, y, jW, 2);
      jTex.needsUpdate = true;
    };
    dibJumbotron(0);
    A.actualizables.push(dibJumbotron);
    // [Neon 21-dic-2026] Ronda 6: 3 fuentes verticales de pirotecnia brillante junto a los postes del endzone al entrar el Touchdown
    {
      const nPy = 300, pPos = new Float32Array(nPy * 3), pCol = new Float32Array(nPy * 3), pSem = [], rPy = A.rnd(521), ccP = new THREE.Color();
      const origs = [[59.6, -4.4], [59.6, 4.4], [59.6, 14.5]];
      for (let i = 0; i < nPy; i++) {
        const o = origs[i % 3], ang = rPy() * 6.283, spr = .35 + rPy() * 1.45;
        ccP.set(rPy() < .62 ? '#ffd24a' : (rPy() < .86 ? '#fff6d4' : '#00f0b5'));
        pCol.set([ccP.r, ccP.g, ccP.b], i * 3);
        pSem.push([o[0], o[1], Math.cos(ang) * spr, 11.5 + rPy() * 10.5, Math.sin(ang) * spr, rPy() * 1.2, .95 + rPy() * .85]);
      }
      const gPy = new THREE.BufferGeometry(); gPy.setAttribute('position', new THREE.BufferAttribute(pPos, 3)); gPy.setAttribute('color', new THREE.BufferAttribute(pCol, 3));
      const mPy = new THREE.PointsMaterial({ size: .58, vertexColors: true, map: glowFicha(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false });
      const ptsPy = new THREE.Points(gPy, mPy); ptsPy.frustumCulled = false; S.add(ptsPy);
      A.actualizables.push(t => {
        const tau0 = t - tdT_jb; ptsPy.visible = tau0 >= 0 && tau0 < 3.6; if (!ptsPy.visible) return;
        for (let i = 0; i < nPy; i++) {
          const [ox, oz, vx, vy, vz, dl, dur] = pSem[i];
          const tt = ((tau0 - dl) % dur + dur) % dur;
          if (tau0 < dl) { pPos.set([0, -50, 0], i * 3); continue; }
          pPos.set([ox + vx * tt, Math.max(.2, .4 + vy * tt - 4.6 * tt * tt), oz + vz * tt], i * 3);
        }
        gPy.attributes.position.needsUpdate = true;
        mPy.opacity = cl(1 - (tau0 - 2.6));
      });
    }
  }
  const focos = [], nF = c.focos ?? (DIA ? 0 : (CIN ? 36 : 28));
  const halo = (() => { const k = document.createElement('canvas'); k.width = k.height = 128; const q = k.getContext('2d'); const r = q.createRadialGradient(64, 64, 0, 64, 64, 64);
    r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.18, 'rgba(225,238,255,.55)'); r.addColorStop(1, 'rgba(200,220,255,0)'); q.fillStyle = r; q.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(k); })();
  const pF = perimetro(48, 1);
  for (let i = 0; i < nF; i++) {
    const [x, z] = pF[Math.floor(i / nF * pF.length)];
    const cuerpo = new THREE.Mesh(new THREE.BoxGeometry(3.2, .8, 1.2), new THREE.MeshBasicMaterial({ color: '#f4f8ff' }));
    cuerpo.position.set(x * .78, YT, z * .78); cuerpo.lookAt(0, 0, 0); S.add(cuerpo);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo, color: '#e8f0ff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .9, fog: false }));
    sp.position.copy(cuerpo.position); sp.scale.setScalar(c.haloFoco ?? (CIN ? 6.2 : 4.5)); S.add(sp);
    focos.push(cuerpo.position.clone());
  }
  const hacesOp = c.haces ?? (DIA ? 0 : (CIN ? .092 : .045));
  if (hacesOp > 0) {
    // suma SOLO color: el alfa del destino no se toca (con AdditiveBlending el alfa > 1 salía como líneas NEGRAS tras el desenfoque)
    const mh = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
      uniforms: { uOp: { value: hacesOp }, uC: { value: new THREE.Color(c.hacesColor || '#cfe0ff') } },
      vertexShader: 'varying float vL; varying vec3 vN, vV; void main(){ vL = uv.y; vec4 w = modelMatrix * vec4(position, 1.); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - w.xyz); gl_Position = projectionMatrix * viewMatrix * w; }',
      fragmentShader: 'uniform float uOp; uniform vec3 uC; varying float vL; varying vec3 vN, vV; void main(){ float f = pow(max(abs(dot(normalize(vN), normalize(vV))), .0001), 1.8); float a = uOp * f * pow(clamp(vL, 0., 1.), 1.35); gl_FragColor = vec4(uC * a, 1.); }' });
    focos.forEach((p, i) => {
      const dst = new THREE.Vector3((rP() - .5) * 70, 0, (rP() - .5) * 34);
      const L = p.distanceTo(dst), cono = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 9, L, 24, 1, true), mh);
      cono.position.copy(p).add(dst).multiplyScalar(.5); cono.lookAt(dst); cono.rotateX(-Math.PI / 2); S.add(cono);
    });
    // [Neon 21-dic-2026] Ronda 6: 8 haces volumétricos heroicos + light show esmeralda/oro en el TD (visibles desde t=10.0s hasta 25.0s)
    if (CIN) {
      const raySrcs = [[74, 29, -18, 46, 0, -4], [74, 29, -4, 50, 0, 2], [74, 29, 10, 52, 0, 8], [74, 29, 24, 51, 0, 12],
                       [62, 30, -34, 48, 0, -2], [62, 30, 34, 50, 0, 8], [32, 30, -34, 46, 0, -2], [32, 30, 34, 48, 0, 4]];
      const sweepMats = [];
      for (const [sx, sy, sz, dx, dy, dz] of raySrcs) {
        const p0 = new THREE.Vector3(sx, sy, sz), p1 = new THREE.Vector3(dx, dy, dz);
        const L = p0.distanceTo(p1), mSw = mh.clone();
        mSw.uniforms = THREE.UniformsUtils.clone(mh.uniforms);
        const cn = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 7.6, L, 24, 1, true), mSw);
        cn.position.copy(p0).add(p1).multiplyScalar(.5); cn.lookAt(p1); cn.rotateX(-Math.PI / 2); S.add(cn);
        sweepMats.push([mSw, cn, cn.rotation.z]);
        const lamp = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo, color: '#e6f2ff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .88, fog: false }));
        lamp.position.copy(p0); lamp.scale.set(12, 3.2, 1); S.add(lamp);
      }
      const tdT_sw = c.tdEn ?? 9999;
      const cBaseR = new THREE.Color(c.hacesColor || '#cfe0ff'), cEmR = new THREE.Color('#00f0b5'), cGoR = new THREE.Color('#ffd24a');
      A.actualizables.push(t => {
        const td = cl((t - tdT_sw) / .35);
        sweepMats.forEach(([mSw, cn, r0], idx) => {
          const w = .5 + .5 * Math.sin(t * 5.2 + idx * 1.1);
          const cTd = cEmR.clone().lerp(cGoR, w);
          mSw.uniforms.uC.value.copy(cBaseR).lerp(cTd, td);
          mSw.uniforms.uOp.value = hacesOp * (1 + td * (.65 + .25 * w));
          if (td > .01) cn.rotation.z = r0 + Math.sin(t * 2.4 + idx) * .12 * td;
        });
      });
    }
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
  S.fog = new THREE.FogExp2(c.niebla?.color || (CIN ? '#09111e' : (DIA ? '#c9d5df' : '#0b111b')), c.niebla?.densidad ?? (CIN ? .0058 : (DIA ? .0011 : .0065)));
  if (TARDE) { V3.muroAtardecer(c, new THREE.Vector3(...(c.solDirRayos || A.E.sol)).normalize()); A.scene.traverse(o => { if (o.material && o.material.isMeshStandardMaterial) o.material.envMapIntensity = c.entornoK ?? .55; }); }
  else if (DIA) cieloDia(c);
  if (c.camaraViva) V3.camaraViva(c.camaraViva);
  if (CIN) cieloNoche(c);   // [Neon 21-dic-2026] PMREM nocturno de estadio para reflejos metálicos ricos en cascos y bases
  if (DIA && !c.exterior) luzYAire(c);      // 20-dic: rayos por el techo, polvo en el aire, destello leve del sol
  const extra = [];
  for (const [x, y, z, k, colL] of (c.lucesExtra || (CIN ? [[55, 52, -48, .75, '#76b4ff'], [-45, 45, -55, .45, '#ffd7a3'], [80, 38, 18, .35, '#8ec5ff']] : (DIA ? [[50, 60, -40, .12, '#e6efff']] : [[60, 70, 40, .55, '#e6efff'], [-60, 70, -40, .45, '#e6efff'], [0, 60, -70, .35, '#e6efff']])))) {
    const l = new THREE.DirectionalLight(colL || '#e6efff', k); l.position.set(x, y, z); S.add(l); extra.push([l, k]);
  }
  A.posCamara.push(t => {
    const k = K(c.luz, t, 1);
    A.sol.color.set(c.solColor || (CIN ? '#fff2dc' : (DIA ? '#fff1dc' : '#f2f6ff'))); A.sol.intensity = (c.solK ?? (CIN ? 2.85 : (DIA ? 4.2 : 2.1))) * k;
    A.cielo.color.set(c.cieloColor ? c.cieloColor : CIN ? '#4f7cb5' : (DIA ? '#d6e6ff' : '#9fb4d8')); A.cielo.groundColor.set(c.sueloColor ? c.sueloColor : CIN ? '#102418' : (DIA ? '#55733f' : '#1d3a22')); A.cielo.intensity = (c.rellenoK ?? (CIN ? .28 : (DIA ? .3 : .38))) * k;
    for (const [l, kk] of extra) l.intensity = kk * k;
    A.scene.background = new THREE.Color(c.fondo || (CIN ? '#060c16' : (DIA ? '#cfdbe6' : '#04060a')));
    // (sin tone mapping: el desenfoque de atlas.js compone a pantalla con su propio shader y no lo aplicaría)
  });
}

// [Neon 21-dic-2026] Ronda 5: Entorno PMREM nocturno ultra-suave (cero fireflies/chispitas especulares en cascos plateados)
function cieloNoche(c) {
  const es = new THREE.Scene();
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: {},
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying vec3 vP; void main(){ float h = vP.y; vec3 g = vec3(.06, .16, .10), hz = vec3(.09, .16, .26), tp = vec3(.04, .07, .14);'
      + ' vec3 col = h < 0. ? mix(hz, g, clamp(-h * 3., 0., 1.)) : mix(hz, tp, clamp(h * 1.4, 0., 1.));'
      + ' col += vec3(1., .95, .86) * pow(max(dot(vP, normalize(vec3(-.5, .65, .4))), 0.), 4.) * .72;'
      + ' col += vec3(.45, .82, 1.) * pow(max(dot(vP, normalize(vec3(.55, .55, -.5))), 0.), 4.) * .62;'
      + ' gl_FragColor = vec4(col, 1.); }' });
  es.add(new THREE.Mesh(new THREE.SphereGeometry(10, 48, 24), m));
  const pm = new THREE.PMREMGenerator(A.renderer); A.scene.environment = pm.fromScene(es, .04).texture;
  A.scene.traverse(o => { if (o.material && o.material.isMeshStandardMaterial) o.material.envMapIntensity = c.entornoK ?? .45; });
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
  // [Neon 21-dic-2026] Ronda 5: Césped fotorrealista con anisotropía real por franja de corte + Fresnel rasante bajo reflectores + desgaste en LOS
  const { alb, nor } = texturasPasto(), TILE = 2.2;
  nor.repeat.set(ancho / TILE, largo / TILE); m.normalMap = nor; m.normalScale = new THREE.Vector2(.16, .16);
  m.roughness = .78;
  m.onBeforeCompile = sh => {
    sh.uniforms.uDet = { value: alb }; sh.uniforms.uRep = { value: new THREE.Vector2(ancho / TILE, largo / TILE) };
    sh.vertexShader = 'varying vec3 vWpC;\n' + sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n vWpC = (modelMatrix * vec4(transformed, 1.)).xyz;');
    if (V3.PISO.on) Object.assign(sh.uniforms, V3.PISO.u);
    sh.fragmentShader = 'varying vec3 vWpC; uniform sampler2D uDet; uniform vec2 uRep;\n' + (V3.PISO.on ? V3.GLSL_PISO : '') + sh.fragmentShader
      .replace('#include <map_fragment>',
        '#include <map_fragment>\n float dd = texture2D(uDet, vMapUv * uRep).r; float dl = texture2D(uDet, vMapUv * uRep * .19 + .37).r;\n'
        + ' float stp = mod(floor((vWpC.x + 50.) / 5.), 2.); float enCampo = step(abs(vWpC.x), 50.) * step(abs(vWpC.z), 26.67);\n'
        + ' vec3 vDirC = normalize(cameraPosition - vWpC); float fresC = pow(1. - clamp(vDirC.y, 0., 1.), 2.8);\n'
        + ' float wear = exp(-pow((vWpC.x - 49.0) / 2.2, 2.) - pow(vWpC.z / 5.5, 2.));\n'
        + ' diffuseColor.rgb *= mix(.90, 1.09, dd) * mix(.94, 1.06, dl) * (1. - wear * .11);\n'
        + ' diffuseColor.rgb += vec3(.09, .15, .07) * fresC * enCampo * mix(.45, 1.05, stp);'
        + (V3.PISO.on ? '\n vec2 uvp = (vWpC.xz - uReg.xy) / uReg.zw; if (uvp.x > 0. && uvp.x < 1. && uvp.y > 0. && uvp.y < 1.) { diffuseColor.rgb *= 1. - .22 * min(texture2D(uPis, uvp).b, 1.); vec4 pin = texture2D(uPin, uvp); diffuseColor.rgb = mix(diffuseColor.rgb, pin.rgb, pin.a); }' : ''))
      .replace('#include <roughnessmap_fragment>',
        '#include <roughnessmap_fragment>\n float stpR = mod(floor((vWpC.x + 50.) / 5.), 2.); float inF = step(abs(vWpC.x), 50.) * step(abs(vWpC.z), 26.67);\n'
        + ' roughnessFactor = mix(roughnessFactor, mix(.56, .84, stpR), inF);');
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
    fragmentShader: 'varying vec3 vP; void main(){ float h = max(vP.y, 0.); vec3 b = ' + (c.atardecer ? 'vec3(1., .84, .62), t = vec3(.27, .50, .88)' : 'vec3(.93, .94, .95), t = vec3(.42, .62, .92)') + '; vec3 col = mix(b, t, clamp(pow(h, .6) * 1.2, 0., 1.));'
      + ' col += vec3(1., .93, .78) * pow(max(dot(vP, normalize(vec3(' + (c.solDir || '-.55, .32, -.6') + '))), 0.), 24.) * 1.6; gl_FragColor = vec4(col, 1.); }' });
  const cielo = new THREE.Mesh(new THREE.SphereGeometry(400, 48, 24), cm); cielo.renderOrder = -1; A.posCamara.push(() => cielo.position.copy(A.camera.position)); S.add(cielo);
  // silueta lejana del estadio (anillo de fachada con columnas) para dar escala al contraluz
  const fc = document.createElement('canvas'); fc.width = 4096; fc.height = 512; const fg = fc.getContext('2d');      // [Tlacuache 22-dic] fachada con niveles de cristal, vigas y accesos (antes: cilindro liso)
  fg.fillStyle = '#c9c4b8'; fg.fillRect(0, 0, 4096, 512);
  for (const [y, h] of [[60, 120], [220, 110], [365, 147]]) { fg.fillStyle = '#4e6a7c'; fg.fillRect(0, y, 4096, h); for (let x = 0; x < 4096; x += 32) { fg.fillStyle = r() < .3 ? '#ffe2a8' : r() < .5 ? '#6f8fa3' : '#3b5262'; fg.fillRect(x + 3, y + 5, 26, h - 10); } }
  for (let x = 0; x < 4096; x += 128) { fg.fillStyle = '#e6e1d5'; fg.fillRect(x, 0, 18, 512); }
  for (let x = 64; x < 4096; x += 512) { fg.fillStyle = '#0d5a60'; fg.fillRect(x, 40, 70, 300); }
  const ft = new THREE.CanvasTexture(fc); ft.colorSpace = THREE.SRGBColorSpace; ft.anisotropy = 8;
  const mF = new THREE.MeshStandardMaterial({ map: ft, roughness: .8, metalness: .1, side: THREE.DoubleSide });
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
  if (c.pieza === 'busto') await V3.cargarCasco(c.casco);
  let GLB = null; const FICHAS = c.fichas !== false;
  if (c.modelo && !FICHAS) GLB = await new A.GLTFLoader().loadAsync(c.modelo);
  for (const j of (c.jugadores || [])) {
    const eq = equipos[j.eq] || {};
    const J = construirJugador(j, eq);
    if (FICHAS && (!j.bronce || c.pieza === 'busto')) fichaJugador(J, j, eq, c);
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
  const patadas = FICHAS && c.patadas !== false ? patadasPasto(c.jugadores || []) : null, anillos = FICHAS && c.anillos !== false ? anillosAtrapada(segs) : null;
  const huella = V3.PISO.on ? V3.pisadas(Object.values(JUG), c.ondas) : null, pinta = V3.PISO.on && c.pintura ? V3.pintura(c.pintura) : null;
  if (c.estela === false) estela.m.material.visible = false;
  if (c.balonNFL) V3.costuraBalon(bal);
  if (c.balonNFL) bal.g.traverse(o => { if (o.isPointLight || (o.isMesh && o.geometry.type === 'TorusGeometry')) o.visible = false; });   // el balón de la NFL no lleva aros blancos (los del colegial sí)
  BALON_EN = tj => { for (const q of segs) for (const id of [q.de, q.a]) if (id && JUG[id]) JUG[id].poner(tj); ponerBalon(bal, segs, tj, estela); return bal.g.position.clone(); };
  A.actualizables.push(t => {
    const tj = RELOJ(t);
    for (const J of Object.values(JUG)) { J.poner(J.relojPropio ? lineal(J.relojPropio, t) : tj); if (J.aparicion) J.aparicion(t); }
    if (patadas) patadas(tj); if (anillos) anillos(tj);
    ponerBalon(bal, segs, tj, estela);
    if (huella) huella(t, tj); if (pinta) pinta(t);
    if (c.pieza === 'busto') for (const J of Object.values(JUG)) {      // v3: cada casco sigue al balón con la mirada
      if (!J.cascoV3) continue; const p = bal.g.position, q = J.raiz.position, dx = p.x - q.x, dz = p.z - q.z, d = Math.hypot(dx, dz);
      let a = Math.atan2(dx, dz) - J.raiz.rotation.y - J.ficha.rotation.y; a = Math.atan2(Math.sin(a), Math.cos(a));
      const f = sst((d - .7) / 1.6) * sst((Math.PI - Math.abs(a)) / .9); J.cascoV3.rotation.y = cl(a, -1.15, 1.15) * f; J.cascoV3.rotation.x = cl(-(p.y - 1.4) / Math.max(d, 2), -.3, .3) * f;
    }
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
    let q = null, q0 = null; for (const m of MIRA) if (t >= m[0]) { q0 = q; q = m; }
    const ang = (m, tt = t) => { if (!m || m[1] === null) return null; if (Array.isArray(m[1])) { const p = pos(tt); return Math.atan2(m[1][0] - p[0], m[1][1] - p[1]); } return m[1] * Math.PI / 180; };
    const sv = J.suaveMira || 0;                 // bustos: el giro entre una mirada y la siguiente dura .3 s, no un cuadro (22-dic)
    if (sv && q0 && t - q[0] < sv) {
      const env = x => Math.atan2(Math.sin(x), Math.cos(x)), dif = tt => { const ru = muestra(rumbo, tt); return (ang(q, tt) ?? ru) - (ang(q0, tt) ?? ru); };
      const d0 = env(dif(q[0])), d = d0 + env(dif(t) - d0);      // el sentido del giro se decide al empezar: si no, al pasar de 180° se volteaba en un cuadro
      return (ang(q0) ?? muestra(rumbo, t)) + d * sst((t - q[0]) / sv);
    }
    return ang(q);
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
  // [Neon 21-dic-2026] Ronda 5: Balón heroico UE5 (cuero granulado profundo, costuras blancas nítidas + rim light dorado en vuelo/freeze)
  const g = new THREE.Group();
  const K = 1.54, L = .142 * M * K, Rr = .086 * M * K, pts = [];
  for (let i = 0; i <= 28; i++) { const y = -L + 2 * L * i / 28, u = Math.abs(y / L); pts.push(new THREE.Vector2(Math.max(.001, Rr * Math.pow(1 - u * u, .72)), y)); }
  const geo = new THREE.LatheGeometry(pts, 44); geo.rotateX(Math.PI / 2);
  const cv = document.createElement('canvas'); cv.width = cv.height = 512; const gx = cv.getContext('2d'), rr = A.rnd(77);
  gx.fillStyle = '#808080'; gx.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 8500; i++) { const v = 70 + rr() * 145 | 0; gx.fillStyle = `rgb(${v},${v},${v})`; gx.fillRect(rr() * 512, rr() * 512, 2.5, 2.5); }
  for (const u of [0, .25, .5, .75]) { gx.fillStyle = '#252525'; gx.fillRect(u * 512 - 2, 0, 4, 512); }
  const bump = new THREE.CanvasTexture(cv); bump.wrapS = bump.wrapT = THREE.RepeatWrapping;
  const cuero = new THREE.MeshPhysicalMaterial({ color: '#783412', roughness: .36, metalness: .05, bumpMap: bump, bumpScale: 1.5, clearcoat: .48, clearcoatRoughness: .26, emissive: '#381504', emissiveIntensity: .36 });
  const b = new THREE.Mesh(geo, cuero); b.castShadow = true; g.add(b);
  const cord = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .32, emissive: '#fff4df', emissiveIntensity: .55 });
  for (const sz of [-1, 1]) {
    const zPos = sz * L * .58, u = .58, rTip = Rr * Math.pow(1 - u * u, .72);
    const band = new THREE.Mesh(new THREE.TorusGeometry(rTip, .0095 * M * K, 10, 32), cord);
    band.position.z = zPos; g.add(band);
  }
  const tira = new THREE.Mesh(new THREE.BoxGeometry(.016 * M * K, .013 * M * K, .104 * M * K), cord); tira.position.y = Rr * .99; g.add(tira);
  for (let i = -3; i <= 3; i++) { const l = new THREE.Mesh(new THREE.BoxGeometry(.046 * M * K, .013 * M * K, .011 * M * K), cord); l.position.set(0, Rr * 1.01, i * .0145 * M * K); g.add(l); }
  const rim = new THREE.PointLight('#ffd47a', 2.4, 5.5, 1.8); rim.position.set(0, .35, -.25); g.add(rim);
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
    if (J) { g.rotation.set(0, J.raiz.rotation.y + (J.cascoV3 ? (s.mano === 'dos' ? -.95 : .5) : 0), 0); g.rotateX(s.mano === 'dos' ? 0 : -.5); }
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
  const n = 28, pts = [];
  for (let i = 0; i < n; i++) { const uu = Math.max(0, u - (n - 1 - i) / (n - 1) * .38 / (s.t1 - s.t0)); pts.push(arc(uu)); }
  estela.poner(pts); estela.m.visible = true;
}
function crearEstela(color) {
  // [Neon 21-dic-2026] Estela volumétrica dorada-blanca de alto impacto para snap, reversa y pase
  const n = 28, pos = new Float32Array(n * 2 * 3), al = new Float32Array(n * 2), uv = new Float32Array(n * 2 * 2), idx = [];
  for (let i = 0; i < n - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  for (let i = 0; i < n; i++) { al[i * 2] = al[i * 2 + 1] = i / (n - 1); uv[i * 4] = i / (n - 1); uv[i * 4 + 1] = 0; uv[i * 4 + 2] = i / (n - 1); uv[i * 4 + 3] = 1; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('al', new THREE.BufferAttribute(al, 1)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx);
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { uC: { value: new THREE.Color(color || '#ffd25a') } },
    vertexShader: 'attribute float al; varying float vA; varying vec2 vUv; void main(){ vA = al; vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'uniform vec3 uC; varying float vA; varying vec2 vUv; void main(){ float lat = 1. - abs(vUv.y - .5) * 2.; float core = pow(clamp(lat, 0., 1.), 3.); float a = pow(vA, 1.45) * (.35 * lat + .95 * core); vec3 col = mix(uC, vec3(1., .98, .92), core * vA); gl_FragColor = vec4(col * a * 1.15, a); }' }));
  m.frustumCulled = false;
  return { m, poner(pts) {
    const cam = A.camera.position;
    for (let i = 0; i < n; i++) {
      const p = pts[i], q = pts[Math.min(i + 1, n - 1)], r = pts[Math.max(i - 1, 0)];
      const tg = q.clone().sub(r).normalize(), vv = cam.clone().sub(p).normalize(), ld = tg.clone().cross(vv).normalize().multiplyScalar(.24 * (.25 + .75 * i / (n - 1)));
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
      // [Neon 21-dic-2026] Marcas O/X neón más grandes, gruesas y con pulso táctico de alto impacto
      const g = new THREE.Group(); S.add(g); const tam = (it.tam || 1) * 1.32;
      if (it.simbolo === 'X') {
        for (const r of [Math.PI / 4, -Math.PI / 4]) { const b = new THREE.Mesh(new THREE.PlaneGeometry(1.7 * tam, .26 * tam), basic(col)); b.rotation.set(-Math.PI / 2, 0, r); g.add(b); }
        const an = new THREE.Mesh(new THREE.RingGeometry(.82 * tam, .92 * tam, 48), basic(col, { opacity: .6 })); an.rotation.x = -Math.PI / 2; g.add(an);
      } else { const r = new THREE.Mesh(new THREE.RingGeometry(.54 * tam, .76 * tam, 48), basic(col)); r.rotation.x = -Math.PI / 2; g.add(r); }
      const gl = new THREE.Mesh(new THREE.PlaneGeometry(3.8 * tam, 3.8 * tam), basic(col, { map: glow, opacity: .45 })); gl.rotation.x = -Math.PI / 2; g.add(gl);
      g.position.y = .035;
      lista.push(t => { const v = vida(it, t); g.visible = v > .01; if (!g.visible) return;
        const k = (A.rebote ? A.rebote(cl((t - it.t0) / .4)) : 1) * (1 + .05 * Math.sin((t - it.t0) * 6)); g.scale.setScalar(Math.max(.001, k));
        g.children.forEach((m, i) => m.material.opacity = v * (i === g.children.length - 1 ? .42 : .98));
        if (it.sigue && tSig(it.sigue)) { const [x, z] = tSig(it.sigue).posEn(tJ(tSig(it.sigue), t)); g.position.set(x, .035, z); } else g.position.set(it.x, .035, it.z); });
    }
    else if (it.tipo === 'ruta') lista.push(rutaHolo(it, col, basic));
    else if (it.tipo === 'hilo') lista.push(V3.hiloBalon(it, col, tj => BALON_EN(tj), t => RELOJ(t)));
    else if (it.tipo === 'lectura') {
      const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uC: { value: new THREE.Color(col) }, uT: { value: 0 }, uO: { value: 0 }, uL: { value: 1 } },
        vertexShader: 'varying float vY; void main(){ vY = uv.y; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: 'uniform vec3 uC; uniform float uT, uO, uL; varying float vY; void main(){ float d = step(.45, fract(vY * uL / .7 - uT * 2.5)); float a = uO * (.35 + .65 * d); gl_FragColor = vec4(uC * a, a); }' });
      const m = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, 1, 8, 1, true), mat); m.frustumCulled = false; S.add(m);
      const ojo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow, color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false })); S.add(ojo);
      lista.push(t => { const v = vida(it, t); m.visible = ojo.visible = v > .01; if (!m.visible) return;
        const A1 = tSig(it.de), B1 = tSig(it.a); if (!A1 || !B1) return; A1.poner(tJ(A1, t)); B1.poner(tJ(B1, t));
        // [Neon 21-dic-2026] Ronda 6: Sin orbe verde radioactivo sobre el casco de Foles (anclado sutil al pecho/retícula limpia)
        const a = A1.pechoMundo(), b = B1.pechoMundo(); const crece = cl((t - it.t0) / .5);
        b.lerpVectors(a, b, crece); const L = a.distanceTo(b);
        m.position.lerpVectors(a, b, .5); m.scale.set(1, Math.max(L, .01), 1); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize());
        mat.uniforms.uT.value = t; mat.uniforms.uO.value = v * .78; mat.uniforms.uL.value = L; ojo.position.copy(b); ojo.scale.setScalar(.36); ojo.material.opacity = v * .52; });
    }
    else if (it.tipo === 'zona') {
      // [Neon 21-dic-2026] Zona holográfica 3D con cilindro de escaneo vertical + retícula táctica en el césped
      const g = new THREE.Group(); S.add(g);
      const fill = new THREE.Mesh(new THREE.CircleGeometry(1, 64), new THREE.ShaderMaterial({
        transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false,
        uniforms: { uC: { value: new THREE.Color(col) }, uT: { value: 0 }, uO: { value: 0 } },
        vertexShader: 'varying vec2 vP; void main(){ vP = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: 'uniform vec3 uC; uniform float uT, uO; varying vec2 vP; void main(){ float r = length(vP); float ang = atan(vP.y, vP.x); float seg = step(.35, fract(ang / 6.28318 * 16. - uT * .4)); float ring = smoothstep(.86, .95, r) * (1. - smoothstep(.95, 1., r)); float grid = (1. - smoothstep(.0, .04, abs(fract(vP.x * 4.) - .5))) + (1. - smoothstep(.0, .04, abs(fract(vP.y * 4.) - .5))); float a = uO * (.10 + .16 * r + .14 * clamp(grid, 0., 1.) * (1. - r * .3) + .75 * ring * (.4 + .6 * seg)); gl_FragColor = vec4(uC * a, a); }'
      })); fill.rotation.x = -Math.PI / 2; g.add(fill);
      const borde = new THREE.Mesh(new THREE.RingGeometry(.94, 1.0, 96), basic(col)); borde.rotation.x = -Math.PI / 2; g.add(borde);
      const late = new THREE.Mesh(new THREE.RingGeometry(.92, 1.0, 96), basic(col)); late.rotation.x = -Math.PI / 2; g.add(late);
      const altoCil = it.altoCil ?? .85;
      const cilMat = new THREE.ShaderMaterial({
        transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false,
        blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
        uniforms: { uC: { value: new THREE.Color(col) }, uT: { value: 0 }, uO: { value: 0 } },
        vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        // [Neon 21-dic-2026] Ronda 2 FIX: edge0 < edge1 en smoothstep + max(..., .0001) en pow -> 0 NaN, 0 anillos negros
        fragmentShader: 'uniform vec3 uC; uniform float uT, uO; varying vec2 vUv; void main(){ float fade = pow(max(1. - vUv.y, .0001), 2.1) * (1. - smoothstep(.78, .99, vUv.y)); float scan = .65 + .35 * sin(vUv.y * 34. - uT * 5.); float a = uO * fade * scan * .32; gl_FragColor = vec4(uC * a, 1.); }'
      });
      const cil = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, altoCil, 72, 1, true), cilMat); cil.position.y = altoCil / 2; g.add(cil);
      g.position.y = .028;
      lista.push(t => { const v = vida(it, t); g.visible = v > .01; if (!g.visible) return;
        const r = (it.r || 4) * sst(cl((t - it.t0) / .45));
        if (it.sigue && tSig(it.sigue)) { const [x, z] = tSig(it.sigue).posEn(tJ(tSig(it.sigue), t)); g.position.set(x, .028, z); } else g.position.set(it.x, .028, it.z);
        g.scale.set(Math.max(r, .001), 1, Math.max(r, .001));
        fill.material.uniforms.uT.value = t; fill.material.uniforms.uO.value = v;
        cilMat.uniforms.uT.value = t; cilMat.uniforms.uO.value = it.cil === false ? 0 : v;
        borde.material.opacity = .95 * v;
        const f = ((t - it.t0) % 1.15) / 1.15; late.scale.setScalar(1 + f * .38); late.material.opacity = v * .65 * (1 - f); });
    }
    else if (it.tipo === 'arco') {
      // [Neon 21-dic-2026] Ronda 5: Arco de pase limpio (NUNCA atraviesa el balón congelado: gapU abre hueco exacto + proyección punteada adelante)
      const n = 96, pts = [], a = new THREE.Vector3(...it.de), b = new THREE.Vector3(...it.a);
      for (let i = 0; i <= n; i++) { const u = i / n, p = a.clone().lerp(b, u); p.y += 4 * (it.alto ?? 1.5) * u * (1 - u); pts.push(p); }
      const curva = new THREE.CatmullRomCurve3(pts);
      const grp = new THREE.Group(); S.add(grp);
      const gapU = it.gapU ?? -1.0, gapR = it.gapR ?? .085;
      const mkMat = (cHex, kOp, kFlow) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false,
        blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
        uniforms: { uC: { value: new THREE.Color(cHex) }, uP: { value: 0 }, uO: { value: 0 }, uT: { value: 0 }, uF: { value: kFlow }, uK: { value: kOp }, uGapU: { value: gapU }, uGapR: { value: gapR } },
        vertexShader: 'varying float vU; void main(){ vU = uv.x; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: 'uniform vec3 uC; uniform float uP, uO, uT, uF, uK, uGapU, uGapR; varying float vU; void main(){ if (vU > uP) discard;'
          + ' float gapMask = 1.; float projDash = 1.;'
          + ' if (uGapU > 0.) { if (abs(vU - uGapU) < uGapR) discard; if (vU > uGapU) { projDash = step(.38, fract(vU * 22. - uT * 2.2)); gapMask = .78; } }'
          + ' float flow = .78 + .22 * sin(vU * 26. - uT * 8. * uF); float tip = smoothstep(max(0., uP - .09), max(.001, uP), vU);'
          + ' float a = uO * uK * flow * gapMask * projDash * (.75 + .55 * tip); gl_FragColor = vec4(uC * a, 1.); }' });
      const mCore = mkMat(it.colorCore || '#fff9e0', .84, 1.0);
      const mOuter = mkMat(col || '#ffb830', .22, 1.5);
      const core = new THREE.Mesh(new THREE.TubeGeometry(curva, 128, .038, 12, false), mCore); core.frustumCulled = false; grp.add(core);
      const outer = new THREE.Mesh(new THREE.TubeGeometry(curva, 128, .072, 12, false), mOuter); outer.frustumCulled = false; grp.add(outer);
      // líneas verticales de proyección al pasto + puntos de base luminosos
      const dropPos = [];
      const dropDots = new THREE.Group(); grp.add(dropDots);
      const dotMat = basic(col || '#ffd25a', { opacity: 0 });
      for (let i = 1; i <= 7; i++) {
        const uu = i / 8; if (gapU > 0 && Math.abs(uu - gapU) < .07) continue;
        const p = pts[Math.round(uu * n)]; dropPos.push(p.x, p.y, p.z, p.x, .04, p.z);
        const dt = new THREE.Mesh(new THREE.RingGeometry(.07, .14, 16), dotMat); dt.rotation.x = -Math.PI / 2; dt.position.set(p.x, .038, p.z); dropDots.add(dt);
      }
      const dropGeo = new THREE.BufferGeometry(); dropGeo.setAttribute('position', new THREE.Float32BufferAttribute(dropPos, 3));
      const dropMat = new THREE.LineBasicMaterial({ color: col || '#ffd25a', transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false });
      grp.add(new THREE.LineSegments(dropGeo, dropMat));
      let apexSp = null, apexPos = null;
      if (it.tag) {
        // [Neon 21-dic-2026] Ronda 6: Posicionar 1.2s AIR · 18 MPH limpio junto al balón (izquierda), JAMÁS pisando la tarjeta de NICK FOLES
        apexPos = curva.getPointAt(it.tagU ?? .22).clone(); apexPos.y -= .55;
        const cv = document.createElement('canvas'); cv.width = 420; cv.height = 76; const gx = cv.getContext('2d');
        gx.fillStyle = 'rgba(5,12,22,.95)'; gx.beginPath(); gx.roundRect(3, 3, 414, 70, 8); gx.fill();
        gx.strokeStyle = col || '#ffd25a'; gx.lineWidth = 4; gx.stroke();
        gx.fillStyle = '#fff5cf'; gx.font = '700 36px Bahnschrift, "Arial Black", sans-serif'; gx.textAlign = 'center'; gx.textBaseline = 'middle';
        gx.fillText(it.tag, 210, 39);
        const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
        apexSp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, transparent: true, depthTest: false, depthWrite: false, fog: false }));
        apexSp.renderOrder = 51; (A.trasRender ? escenaHUD() : S).add(apexSp);
      }
      // [Neon 21-dic-2026] Ronda 6: 3 anillos helicoidales de aire comprimido girando en ultra-slow-mo alrededor del balón en el bullet-time
      const vortexGrp = it.espiralU != null ? new THREE.Group() : null;
      const vMats = [];
      if (vortexGrp) {
        const bp = curva.getPointAt(it.espiralU), tgB = curva.getTangentAt(it.espiralU).normalize();
        vortexGrp.position.copy(bp);
        vortexGrp.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), tgB);
        for (const [oz, rad, op0, cV] of [[.26, .24, .58, '#fff7d6'], [.04, .34, .44, '#ffd25a'], [-.20, .28, .36, '#29d3ff']]) {
          const vm = new THREE.MeshBasicMaterial({ color: cV, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
          const vr = new THREE.Mesh(new THREE.TorusGeometry(rad, .012, 8, 36, Math.PI * 1.45), vm);
          vr.position.z = oz; vortexGrp.add(vr); vMats.push([vr, vm, op0]);
        }
        grp.add(vortexGrp);
      }
      const fnA = t => { const v = vida(it, t); grp.visible = v > .01; const pr = sst(cl((t - it.t0) / (it.dur || .85)));
        mCore.uniforms.uO.value = mOuter.uniforms.uO.value = v; mCore.uniforms.uP.value = mOuter.uniforms.uP.value = pr;
        mCore.uniforms.uT.value = mOuter.uniforms.uT.value = t; dropMat.opacity = v * pr * .62; dotMat.opacity = v * pr * .70;
        if (vortexGrp) {
          vMats.forEach(([vr, vm, op0], k) => { vr.rotation.z = t * (1.8 + k * .55) + k * 2.1; vm.opacity = v * op0; });
        }
        const tagV = it.tagT1 != null ? (1 - cl((t - it.tagT1) / .16)) : 1;
        if (apexSp) { apexSp.visible = v * tagV > .01 && pr > .65; if (apexSp.visible) {
          apexSp.position.copy(apexPos);
          const d = A.camera.position.distanceTo(apexPos), sc = d * Math.tan(A.camera.fov * Math.PI / 360) * 2 * .036;
          apexSp.scale.set(sc * 420 / 76, sc, 1); apexSp.material.opacity = v * tagV * cl((pr - .65) / .20); } } };
      if (A.trasRender && apexSp) { HUD_FNS.push(fnA); lista.push(() => {}); } else lista.push(fnA);
    }
    else if (it.tipo === 'cono') {
      // [Neon 21-dic-2026] Ronda 2: Abanico radar holográfico AAA (arcos de distancia nítidos, radios angulares, haz de barrido)
      const radio = it.radio || 15, ang = (it.angulo || 46) * Math.PI / 180;
      const geo = new THREE.CircleGeometry(radio, 64, -ang / 2, ang); geo.rotateX(-Math.PI / 2);
      const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false,
        blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
        uniforms: { uC: { value: new THREE.Color(col) }, uT: { value: 0 }, uO: { value: 0 }, uR: { value: radio }, uAng: { value: ang } },
        vertexShader: 'varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: 'uniform vec3 uC; uniform float uT, uO, uR, uAng; varying vec3 vP; void main(){'
          + ' float r = length(vP.xz) / uR; float th = atan(-vP.z, vP.x);'
          + ' float rings = 1. - smoothstep(.0, .016, abs(fract(r * 4.) - .5));'
          + ' float spokes = 1. - smoothstep(.0, .018, abs(fract((th / uAng + .5) * 4.) - .5));'
          + ' float border = smoothstep(.96, 1., r) + smoothstep(uAng * .47, uAng * .5, abs(th));'
          + ' float sweepA = sin(uT * 2.8) * uAng * .42; float sweep = exp(-pow((th - sweepA) / .08, 2.));'
          + ' float pulse = exp(-pow(fract(r * 1.8 - uT * 1.6) - .5, 2.) * 48.);'
          + ' float a = uO * (1. - r * .45) * (.07 + .35 * rings + .22 * spokes + .48 * clamp(border, 0., 1.) + .45 * sweep + .25 * pulse);'
          + ' gl_FragColor = vec4(uC * a, 1.); }' });
      const m = new THREE.Mesh(geo, mat); m.position.y = .045; m.frustumCulled = false; S.add(m);
      lista.push(t => { const v = vida(it, t); m.visible = v > .01; if (!m.visible) return;
        const J = it.sigue ? tSig(it.sigue) : null;
        if (J) { const [x, z] = J.posEn(tJ(J, t)); m.position.set(x, .045, z); } else m.position.set(it.x || 0, .045, it.z || 0);
        const dir = K(it.dir, t, 0) * Math.PI / 180; m.rotation.y = dir;
        mat.uniforms.uT.value = t; mat.uniforms.uO.value = v; });
    }
    else if (it.tipo === 'medida') {
      // [Neon 21-dic-2026] Ronda 5: Cota táctica láser 3D graduada en yardas conectando anillo rojo del defensor (#53) con anillo cian de #9 + pin vertical al dato
      const grp = new THREE.Group(); S.add(grp);
      const cM = col || '#00f0b5';
      const lMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false,
        blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
        uniforms: { uC: { value: new THREE.Color(cM) }, uO: { value: 0 }, uT: { value: 0 }, uL: { value: 1 } },
        vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: 'uniform vec3 uC; uniform float uO, uT, uL; varying vec2 vUv; void main(){ float core = 1. - smoothstep(.0, .24, abs(vUv.y - .5)); float tick = 1. - smoothstep(.0, .06, abs(fract(vUv.x * uL) - .5)); float dash = .68 + .32 * sin(vUv.x * uL * 6.28 - uT * 4.5); float a = uO * (core * .95 * dash + tick * .72); gl_FragColor = vec4(uC * a, 1.); }' });
      const strip = new THREE.Mesh(new THREE.PlaneGeometry(1, .52), lMat); strip.rotation.x = -Math.PI / 2; grp.add(strip);
      const capA = new THREE.Mesh(new THREE.PlaneGeometry(.16, 1.35), basic('#ff4d24')); capA.rotation.x = -Math.PI / 2; grp.add(capA);
      const capB = new THREE.Mesh(new THREE.PlaneGeometry(.16, 1.35), basic(cM)); capB.rotation.x = -Math.PI / 2; grp.add(capB);
      const defRing = new THREE.Mesh(new THREE.RingGeometry(.85, 1.15, 48), basic('#ff3b1f')); defRing.rotation.x = -Math.PI / 2; grp.add(defRing);
      const pinGeo = new THREE.CylinderGeometry(.028, .028, 1.1, 8); pinGeo.translate(0, .55, 0);
      const pinM = new THREE.Mesh(pinGeo, basic(cM)); grp.add(pinM);
      const cv = document.createElement('canvas'); cv.width = 480; cv.height = 92; const gx = cv.getContext('2d');
      gx.fillStyle = 'rgba(4,11,20,.96)'; gx.beginPath(); gx.roundRect(4, 4, 472, 84, 10); gx.fill();
      gx.strokeStyle = cM; gx.lineWidth = 5; gx.stroke();
      gx.fillStyle = '#ffffff'; gx.font = '700 42px Bahnschrift, "Arial Black", sans-serif'; gx.textAlign = 'center'; gx.textBaseline = 'middle';
      gx.fillText(it.texto || '4.5 YDS SEPARATION', 240, 48);
      const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, transparent: true, depthTest: false, depthWrite: false, fog: false }));
      sp.renderOrder = 52; (A.trasRender ? escenaHUD() : S).add(sp);
      const fnM = t => {
        const v = vida(it, t); grp.visible = sp.visible = v > .01; if (!grp.visible) return;
        const J1 = tSig(it.de), J2 = tSig(it.a); if (!J1 || !J2) return;
        const p1 = J1.posEn(tJ(J1, t)), p2 = J2.posEn(tJ(J2, t));
        const ddx = p2[0] - p1[0], ddz = p2[1] - p1[1], dTot = Math.max(1.5, Math.hypot(ddx, ddz));
        const ux = ddx / dTot, uz = ddz / dTot;
        const ax = p1[0] + ux * .95, az = p1[1] + uz * .95, ex = p2[0] - ux * .85, ez = p2[1] - uz * .85;
        const pr = sst(cl((t - it.t0) / .38));
        const bx = lerp(ax, ex, pr), bz = lerp(az, ez, pr);
        const dx = bx - ax, dz = bz - az, L = Math.max(.05, Math.hypot(dx, dz)), ang = Math.atan2(-dz, dx);
        const mx = (ax + bx) / 2, mz = (az + bz) / 2;
        strip.position.set(mx, .075, mz); strip.rotation.set(-Math.PI / 2, 0, ang); strip.scale.set(L, 1, 1);
        capA.position.set(ax, .08, az); capA.rotation.set(-Math.PI / 2, 0, ang); capA.material.opacity = v;
        capB.position.set(bx, .08, bz); capB.rotation.set(-Math.PI / 2, 0, ang); capB.material.opacity = v;
        defRing.position.set(p1[0], .07, p1[1]); defRing.scale.setScalar(1 + .12 * Math.sin(t * 7)); defRing.material.opacity = v * .95;
        pinM.position.set(mx, .08, mz); pinM.scale.set(1, pr, 1); pinM.material.opacity = v * .9;
        lMat.uniforms.uO.value = v; lMat.uniforms.uT.value = t; lMat.uniforms.uL.value = L;
        const mp = new THREE.Vector3(mx, 1.38, mz);
        sp.position.copy(mp);
        const d = A.camera.position.distanceTo(mp), sc = d * Math.tan(A.camera.fov * Math.PI / 360) * 2 * .044;
        sp.scale.set(sc * 480 / 92, sc, 1); sp.material.opacity = v * pr;
      };
      if (A.trasRender) { HUD_FNS.push(fnM); lista.push(() => {}); } else lista.push(fnM);
    }
    else if (it.tipo === 'endzone_td') {
      // [Neon 21-dic-2026] Ronda 5: Tipografía TOUCHDOWN integrada al césped (pintura blanca/oro con grano de fibra, cero verde neón chillón)
      const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 320; const gx = cv.getContext('2d'), rrE = A.rnd(91);
      gx.clearRect(0, 0, 1024, 320);
      gx.font = '900 132px Bahnschrift, "Arial Black", sans-serif'; gx.textAlign = 'center'; gx.textBaseline = 'middle';
      gx.strokeStyle = '#d4a336'; gx.lineWidth = 10; gx.strokeText('TOUCHDOWN', 512, 160);
      gx.fillStyle = '#edf3ee'; gx.fillText('TOUCHDOWN', 512, 160);
      gx.globalCompositeOperation = 'destination-out';
      for (let i = 0; i < 14000; i++) { gx.fillStyle = `rgba(0,0,0,${.12 + rrE() * .26})`; gx.fillRect(rrE() * 1024, rrE() * 320, 2, 4); }
      gx.globalCompositeOperation = 'source-over';
      const txtTex = new THREE.CanvasTexture(cv); txtTex.colorSpace = THREE.SRGBColorSpace; txtTex.anisotropy = 8;
      const matBg = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false,
        blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
        uniforms: { uT: { value: 0 }, uO: { value: 0 }, uC1: { value: new THREE.Color('#00b889') }, uC2: { value: new THREE.Color('#ffd24a') } },
        vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: 'uniform float uT, uO; uniform vec3 uC1, uC2; varying vec2 vUv; void main(){ float diag = fract((vUv.x * 3. + vUv.y * 8.) - uT * 1.6); float bar = smoothstep(.65, .85, diag) * (1. - smoothstep(.85, .98, diag)); float edge = 1. - smoothstep(.0, .05, min(min(vUv.x, 1. - vUv.x), min(vUv.y, 1. - vUv.y))); vec3 col = mix(uC1, uC2, bar); float a = uO * (.12 + .22 * bar + .36 * edge); gl_FragColor = vec4(col * a, 1.); }' });
      const bg = new THREE.Mesh(new THREE.PlaneGeometry(9.8, 53.0), matBg); bg.rotation.x = -Math.PI / 2; bg.position.set(55.0, .034, 0); S.add(bg);
      const mTxt = new THREE.MeshBasicMaterial({ map: txtTex, transparent: true, opacity: 0, depthWrite: false, fog: true });
      const txtP = new THREE.Mesh(new THREE.PlaneGeometry(13.2, 4.1), mTxt);
      txtP.rotation.set(-Math.PI / 2, 0, -Math.PI / 2);
      txtP.position.set(56.2, .042, it.z ?? 5.5); S.add(txtP);
      lista.push(t => { const v = vida(it, t); bg.visible = txtP.visible = v > .01; if (!bg.visible) return;
        matBg.uniforms.uT.value = t; matBg.uniforms.uO.value = v;
        mTxt.opacity = v * .88; });
    }
    else if (it.tipo === 'foco') {
      // [Neon 21-dic-2026] Ronda 5: Spotlight teatral Prime Vision + piscina de luz proyectada en el pasto + partículas 3D suspendidas para paralaje en órbita
      const Hc = it.alto || 32, rTop = it.rTop || .75, rBot = it.rBot || 4.2;
      const geo = new THREE.CylinderGeometry(rTop, rBot, Hc, 48, 1, true); geo.translate(0, Hc / 2, 0);
      const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false,
        blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
        uniforms: { uC: { value: new THREE.Color(col || '#b8f4ff') }, uO: { value: 0 } },
        vertexShader: 'varying float vY; varying vec3 vN, vV; void main(){ vY = uv.y; vec4 w = modelMatrix * vec4(position, 1.); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - w.xyz); gl_Position = projectionMatrix * viewMatrix * w; }',
        fragmentShader: 'uniform vec3 uC; uniform float uO; varying float vY; varying vec3 vN, vV; void main(){ float fres = pow(max(abs(dot(normalize(vN), normalize(vV))), .0001), 2.5); float grad = (1. - smoothstep(.18, .92, vY)) * smoothstep(.02, .12, vY); float a = uO * fres * grad * .16; gl_FragColor = vec4(uC * a, 1.); }' });
      const cono = new THREE.Mesh(geo, mat); cono.frustumCulled = false; S.add(cono);
      const pool = new THREE.Mesh(new THREE.PlaneGeometry(rBot * 2.5, rBot * 2.5), new THREE.MeshBasicMaterial({ map: glow, color: col || '#b8f4ff', transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
      pool.rotation.x = -Math.PI / 2; pool.position.y = .026; S.add(pool);
      const spot = new THREE.PointLight(col || '#e6f9ff', 0, 28, 1.4); S.add(spot);
      // partículas 3D suspendidas en el aire alrededor de la jugada durante el bullet-time (paralaje de cámara)
      const nFr = 320, fPos = new Float32Array(nFr * 3), fCol = new Float32Array(nFr * 3), fBase = [], rFr = A.rnd(707), ccF = new THREE.Color();
      for (let i = 0; i < nFr; i++) {
        const bx = 40 + rFr() * 16, by = .35 + rFr() * 5.8, bz = -1 + rFr() * 16;
        fBase.push([bx, by, bz, rFr() * 6.28]);
        ccF.set(rFr() < .65 ? '#d8f4ff' : '#ffe299'); fCol.set([ccF.r, ccF.g, ccF.b], i * 3);
      }
      const gFr = new THREE.BufferGeometry(); gFr.setAttribute('position', new THREE.BufferAttribute(fPos, 3)); gFr.setAttribute('color', new THREE.BufferAttribute(fCol, 3));
      const mFr = new THREE.PointsMaterial({ size: .16, vertexColors: true, map: glow, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false });
      const ptsFr = new THREE.Points(gFr, mFr); ptsFr.frustumCulled = false; S.add(ptsFr);
      lista.push(t => { const v = vida(it, t); cono.visible = pool.visible = ptsFr.visible = v > .01; spot.intensity = (it.luzK ?? 16.0) * v; if (!cono.visible) return;
        const J = it.sigue ? tSig(it.sigue) : null;
        const [x, z] = J ? J.posEn(tJ(J, t)) : [it.x || 0, it.z || 0];
        cono.position.set(x, 0, z); pool.position.set(x, .026, z); pool.material.opacity = .36 * v; spot.position.set(x, 5.5, z); mat.uniforms.uO.value = v;
        const ts = (t - it.t0) * .12;
        for (let i = 0; i < nFr; i++) { const [bx, by, bz, ph] = fBase[i]; fPos.set([bx + Math.sin(ts + ph) * .25, by + Math.cos(ts * .7 + ph) * .18, bz + Math.cos(ts + ph) * .25], i * 3); }
        gFr.attributes.position.needsUpdate = true; mFr.opacity = .78 * v; });
    }
    else if (it.tipo === 'pilares_td') {
      // [Neon 21-dic-2026] Ronda 3: Chorros cónicos suaves de luz/pirotecnia abriéndose hacia el cielo (adiós barras rectangulares planas)
      const grp = new THREE.Group(); S.add(grp);
      const cols = it.colores || ['#00e6a8', '#ffd24a'];
      const pilPos = it.puntos || [[59.5, -24.0], [59.5, 24.0], [61.0, -10.0], [61.0, 10.0]];
      const mats = [];
      pilPos.forEach(([px, pz], idx) => {
        const cP = cols[idx % cols.length];
        const geo = new THREE.CylinderGeometry(3.4, .22, 34, 32, 1, true); geo.translate(0, 17, 0);
        const mm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false,
          blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
          uniforms: { uC: { value: new THREE.Color(cP) }, uO: { value: 0 }, uT: { value: 0 } },
          vertexShader: 'varying float vY; varying vec3 vN, vV; void main(){ vY = uv.y; vec4 w = modelMatrix * vec4(position, 1.); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - w.xyz); gl_Position = projectionMatrix * viewMatrix * w; }',
          fragmentShader: 'uniform vec3 uC; uniform float uO, uT; varying float vY; varying vec3 vN, vV; void main(){ float f = pow(max(abs(dot(normalize(vN), normalize(vV))), .0001), 2.4); float a = uO * f * pow(max(1. - vY, .0001), 1.9) * (1. - smoothstep(.82, .99, vY)) * smoothstep(.0, .06, vY) * (.8 + .2 * sin(uT * 8. + vY * 12.)) * .30; gl_FragColor = vec4(uC * a, 1.); }' });
        const m = new THREE.Mesh(geo, mm); m.position.set(px, 0, pz); grp.add(m); mats.push(mm);
      });
      lista.push(t => { const v = vida(it, t); grp.visible = v > .01; if (!grp.visible) return;
        const h = sst(cl((t - it.t0) / .38)); grp.scale.set(1, Math.max(.01, h), 1);
        for (const mm of mats) { mm.uniforms.uO.value = v; mm.uniforms.uT.value = t; } });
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
      fg.visible = fg.visible && pr > .09;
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
  // [Neon 21-dic-2026] Ronda 2: Tarjeta AR glassmorphic compacta con leader-line fina, retrato procesado y cero estorbo sobre el balón
  const CON = !!it.sub && it.foto !== false;
  const cv = document.createElement('canvas'); const g0 = cv.getContext('2d');
  const FT = CON ? 54 : 50, FS = it.fs || (CON ? 34 : 36);
  g0.font = `700 ${FT}px Bahnschrift, "Arial Black", sans-serif`; const tw0 = g0.measureText(it.titulo || '').width;
  g0.font = `600 ${FS}px Bahnschrift, "Segoe UI", sans-serif`; const sw0 = it.sub ? g0.measureText(it.sub).width : 0;
  const D = CON ? 186 : 0, BH = it.sub ? (CON ? 114 : 110) : 76, TM = CON ? 14 : 8, LEAD = CON ? 96 : 36;
  const PW = Math.round(Math.min(680, Math.max(it.fs && !it.sub && (it.titulo || '').length <= 3 ? 84 : 220, (CON ? D + 36 : 0) + Math.max(tw0, sw0) + 64)));
  const CW = PW + 24, CH = TM + Math.max(BH, D) + LEAD + 16, X0 = 12, BY = TM + (CON ? (D - BH) / 2 : 0);
  cv.width = CW; cv.height = CH; const g = cv.getContext('2d');
  // Placa angular AR semitransparente oscura
  g.fillStyle = 'rgba(6,13,24,.93)';
  g.beginPath(); g.moveTo(X0 + 18, BY); g.lineTo(X0 + PW, BY); g.lineTo(X0 + PW - 14, BY + BH); g.lineTo(X0, BY + BH); g.closePath(); g.fill();
  g.strokeStyle = col; g.lineWidth = 4; g.stroke();
  // Barra de acento vertical derecha + línea guía (leader line) con punto de ancla abajo
  g.fillStyle = col; g.fillRect(X0 + PW - 10, BY, 8, BH);
  const lx = it.guia === undefined ? CW / 2 : X0 + 18 + (PW - 50) * it.guia, ly0 = BY + BH      /* it.guia 0..1: de qué lado de la placa baja la guía (la placa se corre al otro lado y no tapa al vecino) */, ly1 = CH - 12;
  g.strokeStyle = col; g.lineWidth = 4; g.beginPath(); g.moveTo(lx, ly0); g.lineTo(lx, ly1 - 6); g.stroke();
  g.fillStyle = '#ffffff'; g.beginPath(); g.arc(lx, ly1 - 4, 7, 0, 7); g.fill();
  g.strokeStyle = col; g.lineWidth = 3; g.stroke();
  const TX = CON ? X0 + D + 24 : X0 + 28;
  g.fillStyle = '#ffffff'; g.font = `700 ${FT}px Bahnschrift, "Arial Black", sans-serif`; g.textBaseline = 'middle'; g.textAlign = 'left';
  const maxTW = PW - (CON ? D + 50 : 54), tw = g.measureText(it.titulo || '').width;
  g.save(); g.translate(TX, it.sub ? BY + 40 : BY + BH / 2); g.scale(Math.min(1, maxTW / Math.max(tw, 1)), 1); g.fillText(it.titulo || '', 0, 0); g.restore();
  if (it.sub) {
    g.fillStyle = col; g.font = `700 ${FS}px Bahnschrift, "Segoe UI", sans-serif`;
    const sw = g.measureText(it.sub).width;
    g.save(); g.translate(TX, BY + 84); g.scale(Math.min(1, maxTW / Math.max(sw, 1)), 1); g.fillText(it.sub, 0, 0); g.restore();
  }
  if (CON) {
    const cx = X0 + D / 2 + 10, cy = TM + D / 2, R = D / 2 - 8;
    g.save(); g.beginPath(); g.arc(cx, cy, R, 0, 7); g.closePath(); g.fillStyle = '#091522'; g.fill(); g.clip();
    if (foto) {
      // recorte centrado ligeramente hacia arriba (rostro) + tratamiento de contraste broadcast + viñeta de estudio
      const k = Math.max(2 * R / foto.width, 2 * R / foto.height) * 1.12;
      g.filter = 'contrast(1.12) saturate(1.06)';
      g.drawImage(foto, cx - foto.width * k / 2, cy - foto.height * k * .44, foto.width * k, foto.height * k);
      g.filter = 'none';
      const vg = g.createRadialGradient(cx, cy, R * .55, cx, cy, R);
      vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(4,12,24,.58)');
      g.fillStyle = vg; g.fillRect(cx - R, cy - R, 2 * R, 2 * R);
    } else {
      const m = /#\s*(\d+)/.exec(it.sub || ''); g.fillStyle = '#ffffff'; g.font = `700 ${Math.round(R * 1.1)}px Bahnschrift, Arial, sans-serif`; g.textAlign = 'center';
      g.fillText(m ? m[1] : '', cx, cy + 4); g.textAlign = 'left';
    }
    g.restore();
    g.beginPath(); g.arc(cx, cy, R + 3, 0, 7); g.strokeStyle = aroEq || col; g.lineWidth = 10; g.stroke();
    g.beginPath(); g.arc(cx, cy, R + 9, 0, 7); g.strokeStyle = col; g.lineWidth = 3; g.stroke();
  }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false, fog: false })); sp.renderOrder = 50;
  sp.center.set(it.guia === undefined ? .5 : lx / CW, 0); (A.trasRender ? escenaHUD() : A.scene).add(sp);
  const kAlto = CON ? (it.altoFoto || .145) / (it.alto || .085) * CH / (D + LEAD) : CH / 168;
  const fn = t => {
    const e = cl((t - it.t0) / .14), s = it.t1 !== undefined ? 1 - cl((t - it.t1) / .14) : 1, v = Math.min(e, s);
    sp.visible = v > .01 && (it._G ? it._G.foto : it._plano ? false : true); if (!sp.visible) return;
    const J = JUG[it.sigue]; if (!J) return; J.poner(tJ(J, t));
    // [Neon 21-dic-2026] Ronda 3: anclaje milimétrico sobre el casco del totem (sin desplazamiento lateral que apunte al vacío)
    const p = J.cabezaMundo(); p.y += (it.sobre ?? .08) + (it.sube || 0); sp.position.copy(p);      // it.sobre: altura de la punta sobre la cabeza (−.1 = toca el casco)
    const d = A.camera.position.distanceTo(p), k = d * Math.tan(A.camera.fov * Math.PI / 360) * 2 * (it.alto || .085) * kAlto, rb = A.rebote ? A.rebote(e) : 1;
    const ndcTop = p.clone().addScaledVector(A.camera.up, k * rb).project(A.camera);
    if (ndcTop.y > 0.87) {
      const ndcBase = p.clone().project(A.camera);
      ndcBase.y -= (ndcTop.y - 0.87);
      sp.position.copy(ndcBase.unproject(A.camera));
    }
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
    : new THREE.PointsMaterial({ color: col, size: it.tam || .38, map: glow, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
  m.frustumCulled = false; A.scene.add(m);
  const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow, color: '#ffffff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); A.scene.add(flash);
  return t => {
    const tl = t - it.t0; m.visible = flash.visible = tl > 0 && tl < 1.4; if (it.pasto) flash.visible = false; if (!m.visible) return;
    let o; if (it.sigue && JUG[it.sigue]) { const J = JUG[it.sigue]; J.poner(tJ(J, t)); o = J.manosMundo(); } else o = new THREE.Vector3(it.x, it.y ?? 1, it.z);
    for (let i = 0; i < n; i++) { const [vx, vy, vz] = dir[i]; pos.set([o.x + vx * tl * .5, Math.max(.05, o.y + vy * tl * .5 - 4.9 * tl * tl * .5), o.z + vz * tl * .5], i * 3); }
    g.attributes.position.needsUpdate = true; m.material.opacity = 1 - cl(tl / 1.4);
    // [Neon 21-dic-2026] Ronda 2: flash sutil (sin bola blanca quemada detrás de Foles)
    flash.visible = !it.pasto && !it.sinFlash && tl < .22;
    if (flash.visible) { flash.position.copy(o); flash.scale.setScalar(1.6 * (1 - cl(tl / .22)) + .01); flash.material.opacity = .45 * (1 - cl(tl / .22)); }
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
  if (it.espiral) {                             // [Tlacuache 22-dic] v3: agujetas que siguen la curva del cuero, centradas y hundidas
    const R = y => Rr * Math.pow(1 - (y / L) ** 2, .72), tubo = (p, r) => { const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p), 24, r, 10), cord); m.castShadow = true; cuerpo.add(m); }, Z = L * .34;
    tubo([...Array(13)].map((_, i) => { const y = -Z + 2 * Z * i / 12; return new THREE.Vector3(0, y, R(y)); }), Rr * .028);
    for (let i = 0; i < 8; i++) { const y = -Z * .86 + 1.72 * Z * i / 7; tubo([-1, -.5, 0, .5, 1].map(k => new THREE.Vector3(Math.sin(k * .22) * R(y), y, Math.cos(k * .22) * R(y) * (1.012 - .02 * k * k))), Rr * .03); }
  }
  const costura = new THREE.Mesh(new THREE.BoxGeometry(.012 * M, .085 * M, .006 * M), cord); costura.position.z = Rr * .985; if (!it.espiral) cuerpo.add(costura);
  if (!it.espiral) for (let i = -3; i <= 3; i++) { const l = new THREE.Mesh(new THREE.BoxGeometry(.034 * M, .0075 * M, .008 * M), cord); l.position.set(0, i * .0125 * M, Rr * .99); cuerpo.add(l); }
  cuerpo.rotation.x = Math.PI / 2;                            // eje largo a lo largo de z local
  if (it.espiral) { cuero.color.set('#4f2410'); cuero.roughness = .62; cuero.clearcoat = .14; cuero.bumpScale = 2.2; }      // [Tlacuache 21-dic] v3: cuero oscuro que no se quema al sol, gira en ESPIRAL y enseña las agujetas
  const k = it.escala || 1; grp.scale.setScalar(k);
  const [x, y, z] = it.pos || [0, 1, 0], e = it.eje || [0, 0, 0]; grp.rotation.set(e[0] * Math.PI / 180, e[1] * Math.PI / 180, e[2] * Math.PI / 180); S.add(grp);
  const d = it.desliza || [0, 0, 0];
  return t => { grp.position.set(x + d[0] * t, y + d[1] * t, z + d[2] * t); if (it.espiral) cuerpo.rotation.y = Math.PI + t * it.espiral * Math.PI * 2; else cuerpo.rotation.z = t * (it.giroVel ?? .35) * Math.PI * 2; };
}
function confeti(it, S) {
  // [Neon 21-dic-2026] Ronda 6: Confeti 3D metálico foil en 3 profundidades (incluyendo piezas grandes de primer plano con bokeh `escala`)
  const n = it.n || 2400, esc = it.escala || 1.0, cols = (it.colores || ['#00e6a8', '#ffd24a', '#ffffff']).map(h => new THREE.Color(h)), r = A.rnd(it.semilla || 9);
  const geo = new THREE.PlaneGeometry(.13 * esc, .065 * esc);
  const mat = new THREE.MeshPhysicalMaterial({ color: '#ffffff', side: THREE.DoubleSide, roughness: .16, metalness: .88, clearcoat: .9, clearcoatRoughness: .12, envMapIntensity: 1.6 });
  const I = new THREE.InstancedMesh(geo, mat, n); I.castShadow = false; I.frustumCulled = false;
  const P = []; const [cx, cy, cz] = it.centro || [0, 0, 0], rad = it.radio || 20, al = it.alto || 25;
  for (let i = 0; i < n; i++) { I.setColorAt(i, cols[i % cols.length].clone().multiplyScalar(.9 + r() * .25));
    P.push([cx + (r() - .5) * 2 * rad, cy + r() * al, cz + (r() - .5) * 2 * rad, r() * 6.28, r() * 6.28, .55 + r() * .95, r() * 6.28, .65 + r() * .85]); }
  S.add(I);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3(1, 1, 1);
  return t => {
    const tt = Math.max(0, t - (it.t0 || 0)), cae = it.caida || 1.1;
    for (let i = 0; i < n; i++) { const p = P[i];
      let y = p[1] - tt * cae * p[5]; y = ((y - cy) % al + al) % al + cy;
      v.set(p[0] + Math.sin(tt * 2.1 * p[5] + p[6]) * .75, y, p[2] + Math.cos(tt * 1.6 * p[5] + p[6]) * .75);
      e.set(p[3] + tt * 4.2 * p[5], p[4] + tt * 3.1, tt * 2.4 + p[6]); q.setFromEuler(e); sc.setScalar(p[7]); m4.compose(v, q, sc); I.setMatrixAt(i, m4); }
    I.instanceMatrix.needsUpdate = true; I.visible = t >= (it.t0 || 0) - .01;
  };
}

function servilleta(it, S) {
  const N = 1024, base = document.createElement('canvas'); base.width = base.height = N; const b = base.getContext('2d'), r = A.rnd(31);
  b.fillStyle = '#f4f0e6'; b.fillRect(0, 0, N, N);
  for (let i = 0; i < 16000; i++) { const v = 222 + r() * 30 | 0; b.fillStyle = `rgba(${v},${v - 4},${v - 12},.45)`; b.fillRect(r() * N, r() * N, 2, 2); }
  b.strokeStyle = 'rgba(176,166,148,.6)'; b.lineWidth = 3;                    // relieve del borde (dos cuadros + rombitos)
  if (!it.v3) for (const m of [30, 46]) b.strokeRect(m, m, N - 2 * m, N - 2 * m);
  if (!it.v3) for (let k = 60; k < N - 60; k += 26) for (const [x, y] of [[k, 38], [k, N - 38], [38, k], [N - 38, k]]) { b.beginPath(); b.arc(x, y, 4, 0, 7); b.stroke(); }
  for (const vert of [true, false]) {                                           // pliegues en cruz
    const gr = vert ? b.createLinearGradient(N / 2 - 26, 0, N / 2 + 26, 0) : b.createLinearGradient(0, N / 2 - 26, 0, N / 2 + 26);
    gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.48, 'rgba(100,88,64,.2)'); gr.addColorStop(.52, 'rgba(255,255,255,.4)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    b.fillStyle = gr; vert ? b.fillRect(N / 2 - 26, 0, 52, N) : b.fillRect(0, N / 2 - 26, N, 52);
  }
  let rel = null;
  if (it.v3) {                                    // [Tlacuache 21-dic] v3: gofrado en rombos + borde repujado como relieve, tono crema que no se quema al sol
    b.globalCompositeOperation = 'multiply'; b.fillStyle = '#c3b69c'; b.fillRect(0, 0, N, N);
    for (const v of [0, 1]) { const q = v ? b.createLinearGradient(N / 2 - 70, 0, N / 2 + 70, 0) : b.createLinearGradient(0, N / 2 - 70, 0, N / 2 + 70); q.addColorStop(0, '#ffffff'); q.addColorStop(.47, '#c9bda6'); q.addColorStop(.5, '#8f8265'); q.addColorStop(.53, '#d8cfbc'); q.addColorStop(1, '#ffffff'); b.fillStyle = q; v ? b.fillRect(N / 2 - 70, 0, 140, N) : b.fillRect(0, N / 2 - 70, N, 140); }      // pliegues marcados
    b.globalCompositeOperation = 'source-over'; b.strokeStyle = 'rgba(96,82,58,.13)'; b.lineWidth = 1.6; for (let k = -N; k < N; k += 16) { b.beginPath(); b.moveTo(k, 0); b.lineTo(k + N, N); b.moveTo(k + N, 0); b.lineTo(k, N); b.stroke(); }      // gofrado
    const rc = document.createElement('canvas'); rc.width = rc.height = 2048; const q = rc.getContext('2d'); q.fillStyle = '#808080'; q.fillRect(0, 0, 2048, 2048);
    q.strokeStyle = 'rgba(40,40,40,.55)'; q.lineWidth = 3; for (let k = -2048; k < 2048; k += 26) { q.beginPath(); q.moveTo(k, 0); q.lineTo(k + 2048, 2048); q.moveTo(k + 2048, 0); q.lineTo(k, 2048); q.stroke(); }
    q.fillStyle = '#808080'; q.fillRect(0, 0, 2048, 170); q.fillRect(0, 1878, 2048, 170); q.fillRect(0, 0, 170, 2048); q.fillRect(1878, 0, 170, 2048);
    q.strokeStyle = '#1c1c1c'; q.lineWidth = 9; for (const m of [44, 150]) q.strokeRect(m, m, 2048 - 2 * m, 2048 - 2 * m);
    q.fillStyle = '#1c1c1c'; for (let k = 78; k < 2000; k += 38) for (const [x, y] of [[k, 97], [k, 1951], [97, k], [1951, k]]) { q.beginPath(); q.ellipse(x, y, 13, 13, 0, 0, 7); q.fill(); }
    rel = new THREE.CanvasTexture(rc); rel.anisotropy = 8;
    b.strokeStyle = 'rgba(96,80,54,.55)'; b.lineWidth = 3; for (const m of [22, 75]) b.strokeRect(m, m, N - 2 * m, N - 2 * m);
    b.fillStyle = 'rgba(96,80,54,.42)'; for (let k = 39; k < 1000; k += 19) for (const [x, y] of [[k, 48], [k, 975], [48, k], [975, k]]) { b.beginPath(); b.arc(x, y, 6, 0, 7); b.fill(); }
  }
  const cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d');
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const SG = it.v3 ? 120 : 30, an = it.ancho || 10, geo = new THREE.PlaneGeometry(an, an, SG, SG), pa = geo.attributes.position;
  for (let i = 0; i < pa.count; i++) {                                         // papel no del todo plano: esquinas levantadas, ondita
    const x = pa.getX(i) / an, y = pa.getY(i) / an, e = Math.pow(Math.max(Math.abs(x), Math.abs(y)) * 2, 6);
    pa.setZ(i, e * an * .018 + Math.sin(x * 9 + y * 5) * an * .002 + (Math.abs(x) < .012 || Math.abs(y) < .012 ? an * .0015 : 0) + an * .003);
    if (it.v3) { const cr = v => Math.exp(-((v / .012) ** 2)), cu = (1 - Math.cos(Math.min(Math.abs(x), .5) * 6.283 * 2)) * (1 - Math.cos(Math.min(Math.abs(y), .5) * 6.283 * 2));      // cada cuarto abombado, el pliegue en valle
      pa.setZ(i, pa.getZ(i) + an * (.0042 * cu - .0050 * Math.max(cr(x), cr(y)) + .006 + .0022 * Math.sin(x * 31 + y * 13) * Math.sin(y * 27))); }
  }
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, roughness: .92, side: THREE.DoubleSide, bumpMap: rel, bumpScale: rel ? 2.4 : 1 }));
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
        const w = g.measureText(q.txt).width; g.beginPath(); g.rect(q.x * N - 4, q.y * N - N * .1, w * u + 8, N * .2); g.clip(); g.fillText(q.txt, q.x * N, q.y * N); if (it.v3) { g.lineWidth = .0046 * N; g.strokeText(q.txt, q.x * N, q.y * N); } g.restore(); return; }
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
const FICHA_COL = { PHI: ['#005c64', '#a5b4bc', '#ffffff'], NE: ['#c9d2dc', '#0b2347', '#0b2347'], CHI: ['#0b162a', '#c83803', '#ffffff'],
                    MIN: ['#4f2683', '#ffc62f', '#ffffff'], REF: ['#1c1c1c', '#f2f2f2', '#f2f2f2'] };   // [Neon 21-dic-2026] NE satinado (cero bloom quemado) + PHI esmeralda más rico
const AGACHA = { stance3: .78, centro: .8, stance2: .9, listo: .92, manosRodillas: .9, escopeta: .93 };
const RESORTE = (() => { const w = 15, z = .32, wd = w * Math.sqrt(1 - z * z);       // respuesta a escalón, subamortiguada
  return tau => 1 - Math.exp(-z * w * tau) * (Math.cos(wd * tau) + z / Math.sqrt(1 - z * z) * Math.sin(wd * tau)); })();
function resorte(f, t, N = 24, dt = .025) {        // f filtrada por el resorte (convolución de sus saltos con la respuesta)
  let y = f(t - N * dt);
  for (let k = 0; k < N; k++) { const a = f(t - k * dt), b = f(t - (k + 1) * dt); if (a !== b) y += (a - b) * RESORTE(k * dt + dt / 2); }
  return y;
}
function texFicha(num, cC, cN, cA, v0, v1, rayas) {
  // [Neon 21-dic-2026] Textura de totem táctico pro: franjas metálicas de hombro, textura sutil y números dorsales de alto contraste
  const W = 1024, H = 1024, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
  g.fillStyle = cC; g.fillRect(0, 0, W, H);
  if (rayas) { g.fillStyle = rayas; for (let x = 0; x < W; x += 64) g.fillRect(x, 0, 32, H); }
  // banda lateral oscura / sombreado vertical para dar volumen táctico al totem
  for (const u of [0, .5, 1]) {
    const gr = g.createLinearGradient((u - .08) * W, 0, (u + .08) * W, 0);
    gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.5, 'rgba(0,0,0,.22)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect((u - .08) * W, 0, .16 * W, H);
  }
  // yugo superior de hombro con franjas de uniforme + TV numbers laterales [Neon Ronda 4]
  const yYugo = (1 - v1) * H;
  g.fillStyle = cA; g.globalAlpha = .38; g.fillRect(0, Math.max(0, yYugo - 54), W, 18); g.fillRect(0, Math.max(0, yYugo - 28), W, 10); g.globalAlpha = 1;
  const r = A.rnd(9); for (let i = 0; i < 4000; i++) { g.fillStyle = `rgba(255,255,255,${r() * .03})`; g.fillRect(r() * W, r() * H, 3, 3); }
  const y0 = (1 - v1) * H, y1 = (1 - v0) * H, hh = y1 - y0;
  g.font = `700 ${Math.round(hh * .92)}px Bahnschrift, "Arial Black", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const u of [.25, .75]) {
    const x = u * W, s = String(num ?? '');
    // [Neon 21-dic-2026] Ronda 6: Compactar ancho de dorsales de 2 dígitos para 100% legibilidad en ángulos 3/4 (nunca envueltos)
    const sxN = s.length >= 2 ? .54 : .72;
    g.lineWidth = hh * .11; g.strokeStyle = cN === '#ffffff' ? 'rgba(0,0,0,.78)' : 'rgba(255,255,255,.68)'; g.lineJoin = 'round';
    g.save(); g.translate(x, y0 + hh * .52); g.scale(sxN, 1.0); g.strokeText(s, 0, 0); g.fillStyle = cN; g.fillText(s, 0, 0); g.restore();
  }
  g.font = `700 ${Math.round(hh * .36)}px Bahnschrift, "Arial Black", sans-serif`;
  for (const u of [.02, .50, .98]) {
    const s = String(num ?? '');
    g.save(); g.translate(u * W, Math.max(40, yYugo - 24)); g.scale(.85, 1.0);
    g.fillStyle = cN; g.fillText(s, 0, 0); g.restore();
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
  // [Neon 21-dic-2026] TOTEM TÁCTICO NFL PRO: base metálica biselada + LED empotrado + torso atlético + casco con visor oscuro (sin oblea flotante)
  const [cC, cA, cN] = (c.fichaColores || {})[j.eq] || FICHA_COL[j.eq] || FICHA_COL[String(j.eq).split('_')[0]] || [eq.casco || eq.camiseta || '#888888', eq.numero || '#ffffff', eq.numero || '#ffffff'];
  const esOf = String(j.eq).split('_')[0] === (c.ofensiva || 'PHI');
  const colHolo = new THREE.Color(esOf ? CIAN : (j.eq === 'REF' ? '#ffffff' : NARANJA));
  const raiz = J.raiz; raiz.traverse(o => { if (o.isMesh) o.visible = false; });
  const F = new THREE.Group(); raiz.add(F);
  const sh = m => { m.castShadow = true; m.receiveShadow = true; return m; };
  // [Neon 21-dic-2026] Ronda 6: Totem Pro definitivo — linieros sin solaparse (0.76), contact shadow PRIORITARIA sobre halos de TD, color selectivo en #9 durante freeze
  const esLinea = j.pos === 'OL' || j.pos === 'DL';
  const kLin = esLinea ? .76 : 1.0;
  const esFolesHero = j.id === 'qb' && esOf;
  const laca = (map, col) => new THREE.MeshPhysicalMaterial({ color: map ? '#ffffff' : col, map: map || null, bumpMap: map ? MALLA() : null, bumpScale: map ? .42 : 0, roughness: .78, metalness: .02, clearcoat: .03, clearcoatRoughness: .70,
    emissive: esFolesHero ? '#006e75' : '#000000', emissiveIntensity: esFolesHero ? .28 : 0 });
  const metalBase = new THREE.MeshPhysicalMaterial({ color: '#1b222c', roughness: .32, metalness: .80, clearcoat: .26, clearcoatRoughness: .28 });
  const visorMat = new THREE.MeshPhysicalMaterial({ color: esOf ? '#16e2ff' : '#ff7a2b', emissive: esOf ? '#0b7890' : '#8a340b', emissiveIntensity: .68, roughness: .22, metalness: .72, clearcoat: .45, clearcoatRoughness: .24 });
  const maskMat = new THREE.MeshStandardMaterial({ color: esOf ? '#1a222b' : '#0b2347', roughness: .38, metalness: .68 });
  const aoTex = (() => {
    const ac = document.createElement('canvas'); ac.width = ac.height = 128; const ag = ac.getContext('2d');
    const rg = ag.createRadialGradient(64, 64, 8, 64, 64, 64);
    rg.addColorStop(0, 'rgba(0,0,0,.95)'); rg.addColorStop(.52, 'rgba(0,0,0,.62)'); rg.addColorStop(1, 'rgba(0,0,0,0)');
    ag.fillStyle = rg; ag.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(ac);
  })();
  // Sombra real de contacto con prioridad sobre aros aditivos de TD (y=0.052, renderOrder=6 -> anclaje físico real incluso sobre el brillo del TD)
  const aoMat = new THREE.MeshBasicMaterial({ map: aoTex, transparent: true, opacity: .94, depthWrite: false });
  const aoDisc = new THREE.Mesh(new THREE.PlaneGeometry(1.92 * kLin, 1.92 * kLin), aoMat);
  aoDisc.rotation.x = -Math.PI / 2; aoDisc.position.y = .052; aoDisc.renderOrder = 6; raiz.add(aoDisc);
  const baseP = [[0, 0], [.50 * kLin, 0], [.53 * kLin, .03], [.49 * kLin, .10], [.42 * kLin, .14], [.35 * kLin, .16], [0, .16]];
  const baseM = sh(new THREE.Mesh(new THREE.LatheGeometry(baseP.map(([r, y]) => new THREE.Vector2(r, y)), 48), metalBase));
  F.add(baseM);
  const ledMat = new THREE.MeshBasicMaterial({ color: colHolo });
  const ledRing = new THREE.Mesh(new THREE.TorusGeometry(.48 * kLin, .022, 10, 48), ledMat); ledRing.rotation.x = Math.PI / 2; ledRing.position.y = .085; F.add(ledRing);
  const chSh = new THREE.Shape(); chSh.moveTo(0, .74 * kLin); chSh.lineTo(.20 * kLin, .50 * kLin); chSh.lineTo(0, .57 * kLin); chSh.lineTo(-.20 * kLin, .50 * kLin); chSh.closePath();
  const chev = new THREE.Mesh(new THREE.ShapeGeometry(chSh), new THREE.MeshBasicMaterial({ color: colHolo, transparent: true, opacity: .9, side: THREE.DoubleSide, depthWrite: false, fog: false }));
  chev.rotation.x = Math.PI / 2; chev.position.y = .024; F.add(chev);
  const P = [[0, .15], [.29, .16], [.28, .34], [.32, .56], [.38, .82], [.43, .98], [.44, 1.07], [.36, 1.14], [.22, 1.18], [.15, 1.22]];
  const n = P.length - 1, v0 = 1.7 / n, v1 = 5.9 / n;
  const cuerpo = sh(new THREE.Mesh(new THREE.LatheGeometry(P.map(([r, y]) => new THREE.Vector2(r, y)), 48, Math.PI / 2), laca(texFicha(j.num, cC, cN, cA, v0, v1, j.eq === 'REF' ? '#f2f2f2' : null))));
  cuerpo.scale.set(1.10 * kLin, 1, .78);
  F.add(cuerpo);
  // Hombreras laterales limpias (sin aro saliente que ensucie la silueta en ángulos traseros)
  const padMat = new THREE.MeshPhysicalMaterial({ color: cC, roughness: .56, metalness: .14, clearcoat: .14, emissive: esFolesHero ? '#006e75' : '#000000', emissiveIntensity: esFolesHero ? .24 : 0 });
  const mA = new THREE.MeshPhysicalMaterial({ color: cA, roughness: .38, metalness: .45, clearcoat: .24 });
  for (const sx of [-1, 1]) {
    const shPad = sh(new THREE.Mesh(new THREE.SphereGeometry(.175, 20, 14), padMat));
    shPad.scale.set(.78, .54, .66); shPad.position.set(sx * .41 * kLin, 1.03, -.04); F.add(shPad);
  }
  const cuelloAro = sh(new THREE.Mesh(new THREE.TorusGeometry(.21, .025, 10, 40), mA)); cuelloAro.rotation.x = Math.PI / 2; cuelloAro.position.y = 1.18; F.add(cuelloAro);
  const cascoGrp = new THREE.Group(); cascoGrp.position.y = 1.38; F.add(cascoGrp);
  // Casco satinado-lacado SIN fireflies + color selectivo esmeralda vivo en Foles #9 durante freeze
  const cascoMat = new THREE.MeshPhysicalMaterial({ color: esOf ? '#00565f' : '#aeb8c4', roughness: .36, metalness: esOf ? .28 : .34, clearcoat: .32, clearcoatRoughness: .34, envMapIntensity: .40,
    emissive: esFolesHero ? '#007a82' : '#000000', emissiveIntensity: esFolesHero ? .30 : 0 });
  const cab = sh(new THREE.Mesh(new THREE.SphereGeometry(.24, 36, 24), cascoMat)); cab.scale.set(1.0, 1.02, 1.15); cascoGrp.add(cab);
  const fr = sh(new THREE.Mesh(new THREE.TorusGeometry(.242, .015, 8, 40, Math.PI * 1.04), mA)); fr.rotation.set(0, Math.PI / 2, Math.PI * -.02); fr.scale.set(1, 1.02, 1.15); cascoGrp.add(fr);
  const visor = sh(new THREE.Mesh(new THREE.SphereGeometry(.238, 28, 16, -Math.PI * .34, Math.PI * .68, Math.PI * .34, Math.PI * .25), visorMat));
  visor.scale.set(1.02, 1.02, 1.17); visor.rotation.y = Math.PI / 2; cascoGrp.add(visor);
  for (const [vy, rr] of [[.015, .235], [-.04, .24], [-.095, .225]]) {
    const bar = sh(new THREE.Mesh(new THREE.TorusGeometry(rr, .012, 8, 24, Math.PI * .68), maskMat));
    bar.rotation.set(Math.PI / 2, 0, Math.PI * .16); bar.position.set(0, vy, .062); cascoGrp.add(bar);
  }
  for (const sx of [-1, 1]) {
    const vbar = sh(new THREE.Mesh(new THREE.CylinderGeometry(.010, .010, .14, 8), maskMat));
    vbar.position.set(sx * .065, -.04, .295); cascoGrp.add(vbar);
    const ear = sh(new THREE.Mesh(new THREE.CylinderGeometry(.032, .032, .02, 12), mA));
    ear.rotation.z = Math.PI / 2; ear.position.set(sx * .238, -.01, -.02); cascoGrp.add(ear);
  }
  if (eq.gorra) {           // entrenadores / staff: visera de gorra al frente
    const vis = sh(new THREE.Mesh(new THREE.CylinderGeometry(.27, .27, .025, 40, 1, false, -Math.PI / 2, Math.PI), mA));
    vis.position.set(0, .06, .06); cascoGrp.add(vis);
  }
  if (c.pieza === 'busto') J.cascoV3 = V3.piezaBusto(F, j, MALLA(), c.coloresV3, eq);
  // aro de base que brilla (y halo en el pasto)
  const aroM = new THREE.MeshBasicMaterial({ color: colHolo, transparent: true, opacity: .88, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
  const aro = new THREE.Mesh(new THREE.RingGeometry(.52 * kLin, .58 * kLin, 64), aroM); aro.rotation.x = -Math.PI / 2; aro.position.y = .016; F.add(aro);
  const haloM = new THREE.MeshBasicMaterial({ map: glowFicha(), color: colHolo, transparent: true, opacity: .34, depthWrite: false, blending: THREE.AdditiveBlending, fog: false });
  const halo = new THREE.Mesh(new THREE.PlaneGeometry(2.15 * kLin, 2.15 * kLin), haloM); halo.rotation.x = -Math.PI / 2; halo.position.y = .012; F.add(halo); if (j.bronce) { F.remove(halo); F.remove(aro); }
  // estela en el pasto (cinta de las últimas posiciones)
  const NE_ = 16, ep = new Float32Array(NE_ * 2 * 3), ea = new Float32Array(NE_ * 2), idx = [];
  for (let i = 0; i < NE_ - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  const eg = new THREE.BufferGeometry(); eg.setAttribute('position', new THREE.BufferAttribute(ep, 3)); eg.setAttribute('aA', new THREE.BufferAttribute(ea, 1)); eg.setIndex(idx);
  const em = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uC: { value: colHolo } },
    vertexShader: 'attribute float aA; varying float vA; void main(){ vA = aA; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'uniform vec3 uC; varying float vA; void main(){ gl_FragColor = vec4(uC * vA, vA); }' });
  const estela = new THREE.Mesh(eg, em); estela.frustumCulled = false; A.scene.add(estela);
  // [Neon 21-dic-2026] Ronda 4: Física deportiva expresiva (lean agresivo en cortes, wind-up/whip al lanzar, salto de atrapada + giro TD, frenado defensivo)
  const pos = J.posEn, h = 1 / 30;
  const acel = tt => { const a = pos(tt - h), b = pos(tt), d = pos(tt + h); return [(d[0] - 2 * b[0] + a[0]) / (h * h), (d[1] - 2 * b[1] + a[1]) / (h * h)]; };
  const velo = tt => { const a = pos(tt - h), d = pos(tt + h); return Math.hypot(d[0] - a[0], d[1] - a[1]) / (2 * h); };
  const KL = .052, TOPE = .40;
  const lx = tt => cl(acel(tt)[0] * KL, -TOPE, TOPE), lz = tt => cl(acel(tt)[1] * KL, -TOPE, TOPE);
  const agacha = tt => AGACHA[J.poseNom(tt)] ?? 1;
  const ponerOrig = J.poner;
  if (c.pieza === 'busto') J.suaveMira = .3;
  // peso 0..1 de una pose con entrada y salida suaves (busto): sin esto la inclinación saltaba en UN cuadro al cambiar de pose y el obturador pintaba dos cascos (22-dic, Burton y Brady)
  const pesoPose = (tt, n) => { if (c.pieza !== 'busto') return J.poseNom(tt) === n ? 1 : 0; let s = 0; for (let i = -6; i <= 6; i++) s += (J.poseNom(tt + i * .022) === n ? 1 : 0) * (7 - Math.abs(i)); return s / 49; };
  J.poner = tt => {
    ponerOrig(tt);
    const ry = raiz.rotation.y, wx = resorte(lx, tt), wz = resorte(lz, tt);
    const loX = wx * Math.cos(ry) - wz * Math.sin(ry), loZ = wx * Math.sin(ry) + wz * Math.cos(ry);
    const v = velo(tt), vf = resorte(velo, tt), rb = cl((vf - v) * .026, -.12, .12);
    const poseN = J.poseNom(tt);
    const leanVel = cl(v / 6.8, 0, 1) * .23;
    const wB = pesoPose(tt, 'bloquea'), wL = pesoPose(tt, 'lanza'), wA = pesoPose(tt, 'atrapa'), wC = pesoPose(tt, 'celebra');
    const empuje = wB * (.20 + Math.sin(tt * 24 + j.num) * .075);
    const lanzaTwist = wL * Math.sin(tt * 9.5) * .32;
    const lanzaPitch = wL * (-.12 + Math.sin(tt * 9.5) * .16);
    let saltoY = 0, celGiro = 0, celLean = 0;
    if (poseN === 'atrapa') { saltoY = Math.max(0, Math.sin(cl((tt - 7.7) / .75) * Math.PI)) * .38; }
    else if (poseN === 'celebra') { saltoY = Math.abs(Math.sin(tt * 7.5)) * .22; }
    celGiro = wC * Math.sin(tt * 5.0) * .35; celLean = -.14 * wA - .12 * wC;
    if (c.pieza === 'busto' && poseN === 'atrapa') saltoY = Math.sin(cl((tt - (c.saltoAtrapa || 8.08)) / .4) * Math.PI) * .24;     // v3: salto corto, justo en la atrapada (en cámara lenta el largo parecía levitar)
    if (c.pieza === 'busto' && poseN === 'celebra') saltoY = 0;            // en cámara lenta el brinquito parecía levitar: festeja girando
    F.position.y = saltoY;
    // Sombra de contacto proyectada en el césped: permanece en el suelo y se ensancha/suaviza al saltar [Neon Ronda 5]
    aoDisc.scale.setScalar(1 + saltoY * .62);
    aoMat.opacity = .90 / (1 + saltoY * 1.15);
    const tension = (poseN === 'stance3' || poseN === 'stance2' || poseN === 'listo') ? Math.sin(tt * 4.2 + j.num) * .016 : 0;
    F.rotation.set(cl(loZ + leanVel + empuje + lanzaPitch + celLean, c.pieza === 'busto' ? -.20 : -.40, c.pieza === 'busto' ? .30 : .42), lanzaTwist + celGiro, c.pieza === 'busto' ? cl(-loX, -.26, .26) : -loX);
    const ag = resorte(agacha, tt), ag0 = agacha(tt);
    const AF = c.fichaAncho ?? .8;
    F.scale.set(AF * (1 + (1 - ag) * .3 - rb * .5), (ag + tension) * (1 + rb), AF * (1 + (1 - ag) * .3 - rb * .5));
    const pulso = cl(Math.abs(ag - ag0) * 7);
    aroM.opacity = .62 + .38 * pulso; haloM.opacity = .24 + .5 * pulso; halo.scale.setScalar(1 + pulso * .6);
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
  J.manoMundo = (lado = 'R') => enF(lado === 'L' ? .11 : -.11, .94, .32);
  J.manosMundo = () => enF(0, .94, .34);
  if (c.pieza === 'busto') { J.manoMundo = (lado = 'R') => enF(lado === 'L' ? .50 : -.50, 1.12, .20); J.manosMundo = () => enF(.55, .70, .20); }   // v3: el balón al costado, el número siempre libre
  J.cabezaMundo = () => enF(0, 1.62, 0);
  J.pechoMundo = () => enF(0, 1.0, .28);
  J.ficha = F;
}
// [Neon 21-dic-2026] Ronda 6: Motas limpias de caucho y pasto (CERO ruido "sal y pimienta" blanco; solo en cortes fuertes de corredores)
function patadasPasto(js) {
  const ev = [];
  for (const j of js) {
    if (j.pos === 'OL' || j.pos === 'DL') continue;
    const J = JUG[j.id]; if (!J || !J.ficha || !j.ruta || j.ruta.length < 2) continue;
    const t0 = j.ruta[0][0], t1 = j.ruta[j.ruta.length - 1][0], h = 1 / 30, pos = J.posEn;
    let ult = -9, vPrev = 0;
    for (let t = t0; t <= t1; t += 1 / 60) {
      const a = pos(t - h), b = pos(t), d = pos(t + h), ax = (d[0] - 2 * b[0] + a[0]) / (h * h), az = (d[1] - 2 * b[1] + a[1]) / (h * h), am = Math.hypot(ax, az);
      const v = Math.hypot(d[0] - a[0], d[1] - a[1]) / (2 * h);
      if ((am > 14.0 || (vPrev < 2.2 && v >= 2.2)) && t - ult > .45) { ev.push({ t, x: b[0], z: b[1], ax: am ? ax / am : 0, az: am ? az / am : 0 }); ult = t; }
      vPrev = v;
    }
  }
  if (!ev.length) return null;
  const P = 18, n = ev.length * P, pos = new Float32Array(n * 3), col = new Float32Array(n * 3), sem = [], r = A.rnd(404), cc = new THREE.Color();
  for (let i = 0; i < n; i++) {
    cc.set(V3.PISO.on ? (r() < .75 ? '#3f8a34' : '#6fae4a') : r() < .72 ? '#14171a' : '#265e2d');
    col.set([cc.r, cc.g, cc.b], i * 3);
    sem.push([(r() - .5) * 1.8, 2.4 + r() * 3.2, (r() - .5) * 1.8, r() * .05, .75 + r() * .35]);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const m = new THREE.Points(g, new THREE.PointsMaterial({ size: .24, vertexColors: true, map: glowFicha(), alphaTest: .35, transparent: true, depthWrite: true }));
  m.frustumCulled = false; A.scene.add(m);
  return tj => {
    for (let e = 0; e < ev.length; e++) {
      const E_ = ev[e];
      for (let k = 0; k < P; k++) {
        const i = e * P + k, [sx, sy, sz, dl, vida] = sem[i], tau = tj - E_.t - dl;
        if (tau <= 0 || tau > vida) { pos.set([0, -50, 0], i * 3); continue; }
        const vx = -E_.ax * 2.8 + sx, vz = -E_.az * 2.8 + sz;
        pos.set([E_.x + vx * tau * .72, Math.max(.03, .12 + sy * tau - 5.4 * tau * tau), E_.z + vz * tau * .72], i * 3);
      }
    }
    g.attributes.position.needsUpdate = true;
  };
}
// anillo de impacto y destello cuando una ficha atrapa el balón (fin de cada segmento en vuelo)
// [Neon 21-dic-2026] Reemplaza la mancha blanca quemada por doble onda expansiva limpia (oro + esmeralda)
function anillosAtrapada(segs) {
  const lst = [];
  for (const s of segs) {
    if (!s.a || s.t1 > 90 || segs.some(q => q.cae && Math.abs(q.t0 - s.t1) < .05)) continue;      // se le cayó: sin destello
    const fuerte = (s.alto || 0) >= .5;
    const mR = new THREE.MeshBasicMaterial({ color: fuerte ? '#ffd24a' : '#29d3ff', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
    const ring = new THREE.Mesh(new THREE.RingGeometry(.86, 1.0, 72), mR); ring.rotation.x = -Math.PI / 2; A.scene.add(ring);
    const mR2 = new THREE.MeshBasicMaterial({ color: fuerte ? '#00e6a8' : '#ffd24a', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
    const ring2 = new THREE.Mesh(new THREE.RingGeometry(.90, 1.0, 72), mR2); ring2.rotation.x = -Math.PI / 2; A.scene.add(ring2);
    lst.push(tj => {
      const dur = fuerte ? 1.35 : .85, tau = tj - s.t1, on = tau >= 0 && tau < dur; ring.visible = ring2.visible = on; if (!on) return;
      const J = JUG[s.a]; if (!J) return; const [x, z] = J.posEn(tj);
      const u = tau / dur, k = 1 - Math.pow(1 - u, 2.5), R = (fuerte ? 7.5 : 2.6) * k + .45;
      ring.position.set(x, .045, z); ring.scale.set(R, R, 1); mR.opacity = (fuerte ? .95 : .65) * (1 - u);
      const u2 = cl((tau - .12) / (dur - .12)), R2 = (fuerte ? 5.2 : 1.8) * (1 - Math.pow(1 - u2, 2.2)) + .35;
      ring2.visible = tau > .12 && on; ring2.position.set(x, .05, z); ring2.scale.set(R2, R2, 1); mR2.opacity = (fuerte ? .85 : .45) * (1 - u2);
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
  A.actualizables.push(t => { u.uT.value = t; if (V3.PISO.on) V3.PISO.u.uSolD.value.set(...(A.E.sol || [0, 1, 0])).normalize(); });
  const geo = new THREE.PlaneGeometry(X1 - X0, Z1 - Z0); geo.rotateX(-Math.PI / 2);
  for (let i = 1; i <= N; i++) {
    const hf = i / N, m = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .9, metalness: 0 });
    m.onBeforeCompile = sh => {
      const PV = V3.PISO.on; Object.assign(sh.uniforms, u, PV ? V3.PISO.u : {}); sh.uniforms.uH = { value: hf };
      sh.vertexShader = 'varying vec3 vWp;\n' + sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n vWp = (modelMatrix * vec4(transformed, 1.)).xyz;');
      sh.fragmentShader = `varying vec3 vWp; uniform sampler2D uMap; uniform float uT, uDens, uLejos, uH; uniform vec4 uTam; ${PV ? V3.GLSL_PISO : ''}
        float hs(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
        vec2 hs2(vec2 p){ return vec2(hs(p), hs(p + 17.3)); }\n` + sh.fragmentShader.replace('#include <map_fragment>', `
        float dc = distance(cameraPosition, vWp);
        if (dc > uLejos) discard;
        vec2 w = vWp.xz + vec2(sin(uT * 1.7 + vWp.x * .35 + vWp.z * .21), cos(uT * 1.3 + vWp.z * .29)) * .012 * uH * uH;   // viento
        ${PV ? 'vec2 uvp = (vWp.xz - uReg.xy) / uReg.zw; vec4 pis = texture2D(uPis, uvp), pin = texture2D(uPin, uvp); if (uvp.x < 0. || uvp.x > 1. || uvp.y < 0. || uvp.y > 1.) { pis = vec4(0.); pin = vec4(0.); } w -= pis.rg * .16 * uH * (.4 + .6 * uH);' : ''}
        vec2 q = w * uDens, ce = floor(q); vec2 fq = fract(q) - .5;
        float best = 9., hb = 0.; vec2 idb = ce;
        for (int a = -1; a <= 1; a++) for (int b = -1; b <= 1; b++) {
          vec2 id = ce + vec2(a, b), of = hs2(id) - .5; float an = hs(id + 7.7) * 6.283; vec2 dr = vec2(cos(an), sin(an));
          vec2 dd = fq - vec2(a, b) - of * .8 - dr * uH * uH * .55;                       // cada hoja se inclina a su lado
          float d = length(vec2(dot(dd, dr) * .75, dot(dd, vec2(-dr.y, dr.x)) * 2.6));     // hoja plana y delgada
          if (d < best) { best = d; hb = .45 + .55 * hs(id + 3.1); idb = id; }
        }
        ${PV ? 'hb *= 1. - .82 * min(pis.b, 1.);' : ''}
        float rad = .42 * (1. - uH / hb);
        float lejos = smoothstep(uLejos * .55, uLejos, dc);
        if (uH > hb || best > rad || hs(idb + 9.7) < lejos) discard;
        vec2 uvC = vec2((vWp.x - uTam.x) / (uTam.y - uTam.x), (-vWp.z - uTam.z) / (uTam.w - uTam.z));
        vec3 base = texture2D(uMap, uvC).rgb;
        float vt = .82 + .36 * hs(idb + 5.5);
        ${PV ? 'base = mix(base * mix(vec3(1.), vec3(1.10, 1.02, .78), hs(idb + 2.2) * .7) * (1. - .2 * min(pis.b, 1.)), pin.rgb, pin.a);' : ''}
        diffuseColor.rgb = base * vt * mix(${PV ? 'mix(.42, .8, pin.a)' : '.42'}, 1.12, uH);`);
      // contraluz: la hoja deja pasar el sol (v3)
      if (PV) sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += diffuseColor.rgb * vec3(1.15, 1., .42) * uContra * uH * uH * pow(max(dot(normalize(vWp - cameraPosition), uSolD), 0.), 2.5) * (1. - pin.a) + pin.rgb * pin.a * .16;');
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
