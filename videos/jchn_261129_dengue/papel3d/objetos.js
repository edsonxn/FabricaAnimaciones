// Objetos de papel del reel del dengue (29-nov-2026): mosco Aedes, casas, árboles, pitayas, cerros de papel doblado,
// banderitas de casos, letreros, objetos del patio y figuras recortadas. Todo con textura de papel y canto visible.
import { THREE, lienzo, grano, matPapel, azar, clamp, rebote, suave } from './base.js';

const LETRA = '"Segoe Print", "Ink Free", cursive';
const NEGRA = '"Poppins Black", "Segoe UI Black", "Arial Black", sans-serif';

// ------------------------------------------------------------------ util
export function cartaRecortada(tex, ancho, alto, op = {}) {
  // figura recortada (alfa) con canto blanco: plano de doble cara + pie de cartón
  const g = new THREE.PlaneGeometry(ancho, alto); g.translate(0, alto / 2, 0);
  const m = matPapel(tex, { alphaTest: .5, side: THREE.DoubleSide, bumpScale: .3 });
  const malla = new THREE.Mesh(g, m); malla.castShadow = true; malla.receiveShadow = true;
  malla.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, alphaTest: .5 });
  const grupo = new THREE.Group(); grupo.add(malla);
  if (op.pie !== false) {
    const pie = new THREE.Mesh(new THREE.BoxGeometry(ancho * .5, alto * .02, alto * .12), matPapel(null, { color: 0xd9c9a8 }));
    pie.position.set(0, alto * .01, 0); pie.castShadow = true; grupo.add(pie);
  }
  grupo.rotation.order = 'YXZ';
  return grupo;
}

function contorno(g, dibuja, grosor = 14) {
  // dibuja la figura dos veces: primero engordada en blanco (canto de papel), luego normal
  g.save(); g.shadowColor = 'rgba(0,0,0,0)';
  g.globalCompositeOperation = 'source-over';
  g.lineJoin = 'round'; g.lineCap = 'round';
  g.strokeStyle = '#fbf7ee'; g.fillStyle = '#fbf7ee'; g.lineWidth = grosor;
  dibuja(true);
  g.restore();
  dibuja(false);
}

// ------------------------------------------------------------------ MOSCO Aedes aegypti (negro con rayas blancas)
export function mosco() {
  const g = new THREE.Group();
  const rayas = lienzo(256, 64, (c, w, h) => {
    c.fillStyle = '#1d1c22'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#f4f1e8';
    for (let k = 0; k < 7; k++) c.fillRect(18 + k * 34, 0, 9, h);
    grano(c, w, h, .08, 5);
  });
  const lira = lienzo(128, 128, (c, w, h) => {     // la «lira» blanca del tórax, marca del Aedes aegypti
    c.fillStyle = '#25242b'; c.fillRect(0, 0, w, h);
    c.strokeStyle = '#f2efe6'; c.lineWidth = 7; c.lineCap = 'round';
    c.beginPath(); c.moveTo(40, 20); c.quadraticCurveTo(22, 64, 44, 108); c.stroke();
    c.beginPath(); c.moveTo(88, 20); c.quadraticCurveTo(106, 64, 84, 108); c.stroke();
    c.lineWidth = 4; c.beginPath(); c.moveTo(58, 30); c.lineTo(58, 100); c.moveTo(70, 30); c.lineTo(70, 100); c.stroke();
    grano(c, w, h, .08, 6);
  });
  const oscuro = matPapel(null, { color: 0x232229, flatShading: true });
  const torax = new THREE.Mesh(new THREE.IcosahedronGeometry(.16, 1), matPapel(lira, { flatShading: true }));
  torax.scale.set(1, .9, 1.15); torax.position.set(0, .05, 0);
  const cabeza = new THREE.Mesh(new THREE.IcosahedronGeometry(.085, 1), oscuro); cabeza.position.set(0, .07, -.2);
  const ojo = new THREE.Mesh(new THREE.SphereGeometry(.05, 10, 8), matPapel(null, { color: 0x3a3440, roughness: .5 }));
  ojo.position.set(0, .085, -.235); ojo.scale.set(1.25, 1, .8);
  const abd = new THREE.Mesh(new THREE.CylinderGeometry(.075, .035, .62, 10, 1), matPapel(rayas, { flatShading: true }));
  abd.rotation.x = Math.PI / 2 + .35; abd.position.set(0, -.04, .38);
  const trompa = new THREE.Mesh(new THREE.CylinderGeometry(.008, .004, .32, 5), oscuro);
  trompa.rotation.x = Math.PI / 2 + .55; trompa.position.set(0, -.04, -.36);
  g.add(torax, cabeza, ojo, abd, trompa);
  for (const s of [-1, 1]) {   // antenas
    const an = new THREE.Mesh(new THREE.CylinderGeometry(.006, .003, .22, 4), oscuro);
    an.position.set(s * .04, .16, -.27); an.rotation.set(-.9, 0, s * .4); g.add(an);
  }
  // patas: 3 por lado, con anillos blancos
  const pataTex = lienzo(16, 128, (c, w, h) => { c.fillStyle = '#1d1c22'; c.fillRect(0, 0, w, h); c.fillStyle = '#f4f1e8'; for (let k = 0; k < 6; k++) c.fillRect(0, 10 + k * 20, w, 6); });
  const pataM = matPapel(pataTex);
  const patas = [];
  for (const s of [-1, 1]) for (let k = 0; k < 3; k++) {
    const p = new THREE.Group(); p.position.set(s * .07, -.02, -.06 + k * .09);
    const a = new THREE.Mesh(new THREE.CylinderGeometry(.009, .007, .34, 5), pataM); a.position.y = -.17; a.rotation.z = 0;
    const pa = new THREE.Group(); pa.add(a); pa.rotation.z = s * 1.05; pa.rotation.x = (k - 1) * .5;
    const b = new THREE.Mesh(new THREE.CylinderGeometry(.006, .004, .42, 5), pataM); b.position.y = -.21;
    const pb = new THREE.Group(); pb.add(b); pb.position.set(s * .29, -.18, (k - 1) * .16); pb.rotation.z = -s * .35;
    p.add(pa, pb); g.add(p); patas.push(p);
  }
  // alas de papel de china (translúcidas, con venas)
  const alaTex = lienzo(256, 96, (c, w, h) => {
    c.clearRect(0, 0, w, h);
    c.fillStyle = 'rgba(236,240,244,.62)';
    c.beginPath(); c.ellipse(w / 2, h / 2, w / 2 - 4, h / 2 - 6, 0, 0, 6.3); c.fill();
    c.strokeStyle = 'rgba(70,70,80,.55)'; c.lineWidth = 2;
    for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(6, h / 2); c.quadraticCurveTo(w * .5, h * (.18 + k * .16), w - 8, h / 2 + (k - 2) * 6); c.stroke(); }
  });
  const alaM = new THREE.MeshStandardMaterial({ map: alaTex, transparent: true, side: THREE.DoubleSide, roughness: .6, depthWrite: false });
  const alas = [];
  for (const s of [-1, 1]) {
    const geo = new THREE.PlaneGeometry(.62, .2); geo.translate(.31, 0, 0);
    const a = new THREE.Mesh(geo, alaM); a.rotation.x = -Math.PI / 2;
    const piv = new THREE.Group(); piv.add(a); piv.position.set(s * .06, .14, .02); piv.scale.x = s; piv.rotation.y = s * -.35;
    g.add(piv); alas.push(piv);
  }
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; } });
  g.userData.aleteo = (t, fuerza = 1) => {
    const a = Math.sin(t * 2 * Math.PI * 7.5) * .75 * fuerza;     // 7.5 Hz a 30 cuadros: se ve como aleteo, no como parpadeo
    alas.forEach((w, i) => { w.rotation.z = (i ? -1 : 1) * (.25 + a); });
    patas.forEach((p, i) => { p.rotation.x = Math.sin(t * 3 + i) * .06; });
  };
  return g;
}

// ------------------------------------------------------------------ casas del pueblo (fachadas de papel pintado)
const COLORES_CASA = ['#e7a3a0', '#efc46a', '#9cc3d8', '#f2ebdc', '#d98563', '#b7cf8e', '#c7b0d9', '#f0d7a6'];
export function texturasCasa(k) {
  const col = COLORES_CASA[k % COLORES_CASA.length];
  const r = azar(40 + k);
  const fachada = lienzo(256, 192, (c, w, h) => {
    c.fillStyle = col; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(255,255,255,.18)'; c.fillRect(0, h - 26, w, 26);               // guardapolvo
    c.fillStyle = 'rgba(90,50,40,.22)'; c.fillRect(0, h - 30, w, 4);
    c.fillStyle = '#f7f1e3'; c.fillRect(0, 0, w, 14); c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(0, 14, w, 3);  // pretil
    const puerta = r() < .5 ? 40 : 150;
    c.fillStyle = '#6b3b2a'; c.beginPath(); c.roundRect(puerta, 78, 52, h - 78, [22, 22, 0, 0]); c.fill();
    c.strokeStyle = '#f7f1e3'; c.lineWidth = 5; c.stroke();
    c.fillStyle = 'rgba(255,230,160,.25)'; c.fillRect(puerta + 24, 90, 4, h - 96);
    for (const x of puerta < 100 ? [128, 196] : [26, 88]) {
      c.fillStyle = '#3d4a5a'; c.fillRect(x, 70, 40, 54);
      c.strokeStyle = '#f7f1e3'; c.lineWidth = 5; c.strokeRect(x, 70, 40, 54);
      c.strokeStyle = '#2a2a2a'; c.lineWidth = 2; for (let j = 1; j < 4; j++) { c.beginPath(); c.moveTo(x + j * 10, 70); c.lineTo(x + j * 10, 124); c.stroke(); }
    }
    // greca de papel picado bajo el pretil
    c.fillStyle = ['#d94b3a', '#2e8b8a', '#e2a72e', '#7a4fa0'][k % 4];
    for (let x = 0; x < w; x += 16) { c.beginPath(); c.moveTo(x, 17); c.lineTo(x + 8, 27); c.lineTo(x + 16, 17); c.fill(); }
    grano(c, w, h, .07, 50 + k);
  });
  const luz = lienzo(256, 192, (c, w, h) => {      // ventanas encendidas de noche (mapa de emisión)
    c.fillStyle = '#000'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#ffcf7a';
    for (const x of [26, 88, 128, 196]) c.fillRect(x + 3, 73, 34, 48);
  });
  const muro = lienzo(64, 64, (c, w, h) => { c.fillStyle = col; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(0, 0, w, h); grano(c, w, h, .08, 70 + k); });
  const azotea = lienzo(64, 64, (c, w, h) => { c.fillStyle = '#e9dcc4'; c.fillRect(0, 0, w, h); c.strokeStyle = '#c9b48f'; c.lineWidth = 6; c.strokeRect(0, 0, w, h); grano(c, w, h, .1, 90 + k); });
  return { fachada, luz, muro, azotea };
}
export function tejaTex() {
  return lienzo(128, 128, (c, w, h) => {
    c.fillStyle = '#b5523a'; c.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 16) for (let x = (y / 16) % 2 ? -8 : 0; x < w; x += 16) {
      c.fillStyle = 'rgba(255,190,150,.35)'; c.beginPath(); c.arc(x + 8, y + 16, 8, Math.PI, 0); c.fill();
      c.strokeStyle = 'rgba(90,30,20,.5)'; c.lineWidth = 2; c.beginPath(); c.arc(x + 8, y + 16, 8, Math.PI, 0); c.stroke();
    }
    grano(c, w, h, .08, 99);
  });
}

// ------------------------------------------------------------------ árboles y pitayas recortados (dos planos cruzados)
export function texArbol(k) {
  return lienzo(256, 320, (c, w, h) => {
    const r = azar(200 + k);
    const tronco = () => { c.fillStyle = '#6e4a2f'; c.beginPath(); c.moveTo(w / 2 - 12, h); c.lineTo(w / 2 - 6, h * .55); c.lineTo(w / 2 + 6, h * .55); c.lineTo(w / 2 + 12, h); c.fill(); };
    const copa = (blanco) => {
      c.fillStyle = blanco ? '#fbf7ee' : ['#5f9a3e', '#78a843', '#4d8a45'][k % 3];
      if (k % 3 === 1) {    // cono (huizache/pino)
        c.beginPath(); c.moveTo(w / 2, 8); c.lineTo(w - 26, h * .74); c.lineTo(26, h * .74); c.closePath(); c.fill(); if (blanco) c.stroke();
      } else {
        for (const [x, y, rr] of [[w / 2, h * .36, 92], [w * .32, h * .5, 62], [w * .68, h * .5, 62], [w / 2, h * .2, 60]]) {
          c.beginPath(); c.arc(x, y, rr, 0, 6.3); c.fill(); if (blanco) c.stroke();
        }
      }
    };
    contorno(c, b => { if (b) { c.lineWidth = 14; tronco(); c.stroke(); copa(true); } else { tronco(); copa(false); } });
    // estampado: florecitas/hojas bordadas
    for (let i = 0; i < 40; i++) {
      const x = 40 + r() * (w - 80), y = 20 + r() * h * .6;
      const d = c.getImageData(x | 0, y | 0, 1, 1).data; if (d[3] < 200 || d[0] > 240) continue;
      c.fillStyle = ['#f0c84e', '#e0604a', '#f7efdc', '#3e7a33'][i % 4];
      c.beginPath(); c.arc(x, y, 4 + r() * 4, 0, 6.3); c.fill();
    }
    grano(c, w, h, .06, 300 + k);
  });
}
export function texPitaya() {
  return lienzo(256, 320, (c, w, h) => {
    const brazos = [[w / 2, 40, 30], [w / 2 - 50, 90, 24], [w / 2 + 52, 70, 24], [w / 2 - 88, 150, 20], [w / 2 + 90, 140, 20]];
    const dib = b => {
      c.fillStyle = b ? '#fbf7ee' : '#4f8a4a';
      for (const [x, y, a] of brazos) { c.beginPath(); c.roundRect(x - a, y, a * 2, h - y - 10, a); c.fill(); if (b) c.stroke(); }
      c.beginPath(); c.roundRect(w / 2 - 95, h - 90, 190, 70, 30); c.fill(); if (b) c.stroke();
    };
    contorno(c, b => { if (b) c.lineWidth = 14; dib(b); });
    c.strokeStyle = 'rgba(30,70,30,.6)'; c.lineWidth = 3;
    for (const [x, y, a] of brazos) for (let j = -1; j <= 1; j++) { c.beginPath(); c.moveTo(x + j * a * .45, y + 12); c.lineTo(x + j * a * .45, h - 30); c.stroke(); }
    c.fillStyle = '#d8365a'; for (const [x, y] of brazos.slice(0, 3)) { c.beginPath(); c.arc(x, y + 4, 9, 0, 6.3); c.fill(); }   // pitayas
    grano(c, w, h, .06, 333);
  });
}
export function geoCruzada(ancho, alto) {
  const a = new THREE.PlaneGeometry(ancho, alto); a.translate(0, alto / 2, 0);
  const b = a.clone(); b.rotateY(Math.PI / 2);
  const pos = [...a.attributes.position.array, ...b.attributes.position.array];
  const nor = [...a.attributes.normal.array, ...b.attributes.normal.array];
  const uv = [...a.attributes.uv.array, ...b.attributes.uv.array];
  const idx = [...a.index.array, ...b.index.array.map(i => i + 4)];
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx);
  return g;
}

// ------------------------------------------------------------------ cerros de papel doblado (como casita de campaña) con estampado
export function texCerro(k) {
  const fondos = ['#7fae4c', '#a9b552', '#d7b062', '#58834a'];
  return lienzo(512, 256, (c, w, h) => {
    c.fillStyle = fondos[k % 4]; c.fillRect(0, 0, w, h);
    const r = azar(500 + k);
    // franjas de bordado
    for (let y = 30; y < h; y += 46) {
      c.strokeStyle = 'rgba(255,248,230,.55)'; c.lineWidth = 3; c.setLineDash([10, 7]);
      c.beginPath(); c.moveTo(0, y); for (let x = 0; x <= w; x += 32) c.lineTo(x, y + ((x / 32) % 2 ? 8 : -8)); c.stroke();
      c.setLineDash([]);
      for (let x = 16; x < w; x += 44) {
        c.fillStyle = ['#f1c84d', '#e05c48', '#f8f0dc', '#2f6f4e'][(x / 44 + y / 46 + k) % 4 | 0];
        for (let p = 0; p < 5; p++) { const a = p * 1.257; c.beginPath(); c.arc(x + Math.cos(a) * 6, y + 20 + Math.sin(a) * 6, 4.5, 0, 6.3); c.fill(); }
        c.fillStyle = '#f9e7a0'; c.beginPath(); c.arc(x, y + 20, 3, 0, 6.3); c.fill();
      }
    }
    c.fillStyle = 'rgba(0,0,0,.0)';
    grano(c, w, h, .07, 600 + k);
  });
}
export function geoCerro() {
  // casita: dos faldas que se juntan en la cresta (largo 1 en x, ancho 1 en z, alto 1), con la cresta ondulada
  const n = 12, pos = [], uv = [], idx = [];
  for (const lado of [-1, 1]) {
    const base = pos.length / 3;
    for (let i = 0; i <= n; i++) {
      const x = -.5 + i / n, onda = .12 * Math.sin(i / n * Math.PI * 2.0 + lado) * Math.sin(i / n * Math.PI);
      const altura = Math.sin(i / n * Math.PI) * .75 + .25 + onda;
      pos.push(x, 0, lado * .5, x, altura, 0);
      uv.push(i / n, 0, i / n, 1);
    }
    for (let i = 0; i < n; i++) {
      const a = base + i * 2;
      if (lado > 0) idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); else idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals();
  return g;
}

// ------------------------------------------------------------------ banderita de caso (palito + bandera de papel)
export function banderita(color = '#d23b2f') {
  const tex = lienzo(128, 96, (c, w, h) => {
    c.fillStyle = color; c.beginPath(); c.moveTo(0, 0); c.lineTo(w, h * .1); c.lineTo(w * .82, h / 2); c.lineTo(w, h * .9); c.lineTo(0, h); c.fill();
    c.fillStyle = 'rgba(255,255,255,.9)'; c.beginPath(); c.arc(w * .38, h / 2, 14, 0, 6.3); c.fill();
    c.fillStyle = color; c.beginPath(); c.arc(w * .38, h / 2, 7, 0, 6.3); c.fill();
    grano(c, w, h, .07, 700);
  });
  const g = new THREE.Group();
  const palo = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, 1, 5), matPapel(null, { color: 0xe8dcc2 }));
  palo.position.y = .5; g.add(palo);
  const geo = new THREE.PlaneGeometry(.42, .3); geo.translate(.21, 0, 0);
  const band = new THREE.Mesh(geo, matPapel(tex, { side: THREE.DoubleSide, transparent: false, alphaTest: .5 }));
  band.position.set(.012, .84, 0); g.add(band);
  const bola = new THREE.Mesh(new THREE.SphereGeometry(.035, 8, 6), matPapel(null, { color: 0xf2e9d6 })); bola.position.y = 1.0; g.add(bola);
  g.traverse(o => { if (o.isMesh) o.castShadow = true; });
  g.userData.bandera = band;
  return g;
}

// ------------------------------------------------------------------ letrero de papel en dos palitos (nombre + número)
export function letrero(texto, numero, color = '#d23b2f') {
  const ancho = 640, alto = 220;
  const tex = lienzo(ancho, alto, (c, w, h) => {
    c.fillStyle = '#fbf6ea'; c.beginPath(); c.roundRect(6, 6, w - 12, h - 12, 18); c.fill();
    c.strokeStyle = '#2d2b30'; c.lineWidth = 5; c.setLineDash([14, 9]); c.beginPath(); c.roundRect(20, 20, w - 40, h - 40, 12); c.stroke(); c.setLineDash([]);
    c.fillStyle = '#2d2b30'; c.font = `bold 92px ${LETRA}`; c.textBaseline = 'middle';
    const conNum = numero !== undefined && numero !== null;
    c.textAlign = conNum ? 'left' : 'center';
    c.fillText(texto, conNum ? 48 : w / 2, h / 2 + 4);
    if (conNum) {
      c.fillStyle = color; c.beginPath(); c.arc(w - 112, h / 2, 78, 0, 6.3); c.fill();
      c.fillStyle = '#fff'; c.font = `900 96px ${NEGRA}`; c.textAlign = 'center'; c.fillText(String(numero), w - 112, h / 2 + 6);
    }
    grano(c, w, h, .05, 800);
  });
  const g = new THREE.Group();
  const a = 1.0, b = a * alto / ancho;
  const geo = new THREE.PlaneGeometry(a, b); geo.translate(0, .55 + b / 2, 0);
  const cara = new THREE.Mesh(geo, matPapel(tex, { side: THREE.DoubleSide })); cara.castShadow = true; g.add(cara);
  for (const s of [-1, 1]) {
    const p = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, .62, 5), matPapel(null, { color: 0xd8c8a6 }));
    p.position.set(s * a * .36, .31, -.005); p.castShadow = true; g.add(p);
  }
  g.rotation.order = 'YXZ';
  return g;
}

// ------------------------------------------------------------------ objetos del patio (en metros)
export function cubeta() {
  const g = new THREE.Group();
  const azul = lienzo(256, 64, (c, w, h) => { c.fillStyle = '#2f73c4'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(255,255,255,.25)'; c.fillRect(0, 8, w, 6); c.fillRect(0, h - 12, w, 4); grano(c, w, h, .07, 901); });
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(.24, .19, .34, 20, 1, true), matPapel(azul, { side: THREE.DoubleSide }));
  cuerpo.position.y = .17;
  const fondo = new THREE.Mesh(new THREE.CircleGeometry(.19, 20), matPapel(null, { color: 0x2a64ad })); fondo.rotation.x = -Math.PI / 2; fondo.position.y = .005;
  const asa = new THREE.Mesh(new THREE.TorusGeometry(.24, .008, 5, 20, Math.PI), matPapel(null, { color: 0xd9d4c8 }));
  asa.position.y = .34; asa.rotation.y = .4;
  g.add(cuerpo, fondo, asa);
  g.userData.agua = agua(.225, .27); g.add(g.userData.agua);
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g;
}
export function tapa() {
  const t = new THREE.Mesh(new THREE.CylinderGeometry(.26, .26, .035, 22), matPapel(null, { color: 0x24558f }));
  const p = new THREE.Mesh(new THREE.BoxGeometry(.18, .025, .05), matPapel(null, { color: 0x1d4677 })); p.position.y = .03;
  const g = new THREE.Group(); g.add(t, p); g.traverse(o => { if (o.isMesh) o.castShadow = true; }); return g;
}
export function llanta() {
  const huella = lienzo(512, 64, (c, w, h) => { c.fillStyle = '#2b2a2e'; c.fillRect(0, 0, w, h); c.fillStyle = '#45434a'; for (let x = 0; x < w; x += 18) { c.save(); c.translate(x, 0); c.transform(1, 0, .5, 1, 0, 0); c.fillRect(0, 8, 8, h - 16); c.restore(); } grano(c, w, h, .07, 902); });
  huella.wrapS = THREE.RepeatWrapping;
  const g = new THREE.Group();
  const t = new THREE.Mesh(new THREE.TorusGeometry(.3, .12, 10, 28), matPapel(huella, { flatShading: true }));
  t.rotation.x = Math.PI / 2; t.position.y = .12;
  g.add(t);
  g.userData.agua = agua(.19, .1); g.add(g.userData.agua);
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g;
}
export function maceta() {
  const barro = lienzo(256, 64, (c, w, h) => { c.fillStyle = '#c0663f'; c.fillRect(0, 0, w, h); c.fillStyle = '#e2b04a'; for (let x = 0; x < w; x += 24) { c.beginPath(); c.moveTo(x, 20); c.lineTo(x + 12, 34); c.lineTo(x + 24, 20); c.lineTo(x + 12, 28); c.fill(); } grano(c, w, h, .08, 903); });
  const g = new THREE.Group();
  const plato = new THREE.Group();
  const pl = new THREE.Mesh(new THREE.CylinderGeometry(.3, .26, .05, 24), matPapel(null, { color: 0xb75e3a })); pl.position.y = .025;
  plato.add(pl);
  plato.userData.agua = agua(.275, .052); plato.add(plato.userData.agua);
  const pot = new THREE.Group();
  const cuerpo = new THREE.Mesh(new THREE.CylinderGeometry(.22, .16, .34, 18), matPapel(barro)); cuerpo.position.y = .17 + .05;
  const hojaTex = lienzo(256, 256, (c, w, h) => {
    const dib = b => { c.fillStyle = b ? '#fbf7ee' : '#3f8a3e'; for (let k = 0; k < 7; k++) { c.save(); c.translate(w / 2, h - 10); c.rotate(-1.2 + k * .4); c.beginPath(); c.ellipse(0, -80, 22, 80, 0, 0, 6.3); c.fill(); if (b) c.stroke(); c.restore(); } };
    contorno(c, b => { if (b) c.lineWidth = 12; dib(b); });
    c.fillStyle = '#e8486b'; for (const [x, y] of [[70, 60], [180, 52], [128, 30]]) { c.beginPath(); c.arc(x, y, 14, 0, 6.3); c.fill(); }
    grano(c, w, h, .06, 904);
  });
  const planta = new THREE.Mesh(geoCruzada(.55, .55), matPapel(hojaTex, { alphaTest: .5, side: THREE.DoubleSide })); planta.position.y = .36;
  pot.add(cuerpo, planta);
  g.add(plato, pot);
  g.userData.plato = plato; g.userData.pot = pot; g.userData.agua = plato.userData.agua;
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g;
}
export function bebedero() {
  const g = new THREE.Group();
  const b = new THREE.Mesh(new THREE.CylinderGeometry(.24, .2, .11, 22, 1, true), matPapel(null, { color: 0xd8463a, side: THREE.DoubleSide }));
  b.position.y = .055;
  const f = new THREE.Mesh(new THREE.CircleGeometry(.2, 20), matPapel(null, { color: 0xb93a30 })); f.rotation.x = -Math.PI / 2; f.position.y = .004;
  g.add(b, f);
  g.userData.agua = agua(.225, .085); g.add(g.userData.agua);
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g;
}
const AGUA_TEX = lienzo(256, 256, (c, w, h) => {
  const gr = c.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, w / 2); gr.addColorStop(0, '#7fd0e6'); gr.addColorStop(1, '#2e8fb0');
  c.fillStyle = gr; c.fillRect(0, 0, w, h);
  c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 4;
  for (const r of [40, 70, 100]) { c.beginPath(); c.arc(w / 2, h / 2, r, .3, 2.2); c.stroke(); }
});
export function agua(r, y) {
  const m = new THREE.Mesh(new THREE.CircleGeometry(r, 28), new THREE.MeshStandardMaterial({ map: AGUA_TEX, roughness: .25, metalness: 0 }));
  m.rotation.x = -Math.PI / 2; m.position.y = y; m.receiveShadow = true;
  const g = new THREE.Group(); g.add(m);
  // huevecillos en la orilla
  const hm = new THREE.InstancedMesh(new THREE.SphereGeometry(.011, 6, 4), matPapel(null, { color: 0x15141a }), 22);
  const r0 = azar(Math.round(r * 1000)), M = new THREE.Matrix4();
  for (let i = 0; i < 22; i++) { const a = r0() * 6.283, rr = r * (.86 + r0() * .1); M.makeTranslation(Math.cos(a) * rr, y + .006, Math.sin(a) * rr); hm.setMatrixAt(i, M); }
  hm.visible = false; g.add(hm);
  g.userData.huevos = hm; g.userData.disco = m;
  return g;
}
export function bolsa() {
  const t = lienzo(256, 256, (c, w, h) => { c.fillStyle = '#26252b'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 6; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(20 + k * 40, h); c.quadraticCurveTo(40 + k * 36, h / 2, 60 + k * 30, 20); c.stroke(); } });
  const m = new THREE.Mesh(new THREE.SphereGeometry(.34, 14, 10), matPapel(t, { flatShading: true }));
  m.scale.set(1, 1.25, 1); m.position.y = .4;
  const nudo = new THREE.Mesh(new THREE.ConeGeometry(.08, .18, 8), matPapel(null, { color: 0x26252b, flatShading: true })); nudo.position.y = .86;
  const g = new THREE.Group(); g.add(m, nudo); g.traverse(o => { if (o.isMesh) o.castShadow = true; }); return g;
}
export function espuma() {
  const g = new THREE.Group(); const r = azar(55);
  const mat = matPapel(null, { color: 0xffffff, transparent: true, opacity: .92 });
  for (let i = 0; i < 26; i++) {
    const b = new THREE.Mesh(new THREE.SphereGeometry(.03 + r() * .045, 10, 8), mat);
    b.position.set((r() - .5) * .45, .1 + r() * .14, (r() - .5) * .45); b.userData.v = [(r() - .5) * .3, .3 + r() * .5, (r() - .5) * .3];
    g.add(b);
  }
  return g;
}

// ------------------------------------------------------------------ figuras recortadas dibujadas (personas, perro, termómetro, pastillas)
export function texPersona(tipo) {
  // tipo: vecino | vecina | brigadista | abuela
  return lienzo(256, 512, (c, w, h) => {
    const piel = '#c98d64', ropa = { vecino: '#3e6fa8', vecina: '#c2476a', brigadista: '#6d6a62', abuela: '#5c4a7a' }[tipo];
    const dib = b => {
      const f = (col) => { c.fillStyle = b ? '#fbf7ee' : col; };
      // piernas
      f(tipo === 'vecina' || tipo === 'abuela' ? piel : '#2f3e5c');
      c.beginPath(); c.roundRect(w / 2 - 40, 300, 34, 190, 14); c.fill(); if (b) c.stroke();
      c.beginPath(); c.roundRect(w / 2 + 6, 300, 34, 190, 14); c.fill(); if (b) c.stroke();
      f('#3b2c22'); c.beginPath(); c.roundRect(w / 2 - 46, 478, 44, 22, 8); c.fill(); if (b) c.stroke(); c.beginPath(); c.roundRect(w / 2 + 4, 478, 44, 22, 8); c.fill(); if (b) c.stroke();
      // cuerpo
      f(ropa);
      if (tipo === 'vecina' || tipo === 'abuela') { c.beginPath(); c.moveTo(w / 2 - 50, 150); c.lineTo(w / 2 + 50, 150); c.lineTo(w / 2 + 74, 380); c.lineTo(w / 2 - 74, 380); c.closePath(); c.fill(); if (b) c.stroke(); }
      else { c.beginPath(); c.roundRect(w / 2 - 54, 148, 108, 170, 24); c.fill(); if (b) c.stroke(); }
      // brazos
      f(ropa); c.beginPath(); c.roundRect(w / 2 - 80, 156, 30, 150, 14); c.fill(); if (b) c.stroke(); c.beginPath(); c.roundRect(w / 2 + 50, 156, 30, 150, 14); c.fill(); if (b) c.stroke();
      f(piel); c.beginPath(); c.arc(w / 2 - 65, 312, 15, 0, 6.3); c.fill(); if (b) c.stroke(); c.beginPath(); c.arc(w / 2 + 65, 312, 15, 0, 6.3); c.fill(); if (b) c.stroke();
      // cabeza
      f(piel); c.beginPath(); c.arc(w / 2, 100, 46, 0, 6.3); c.fill(); if (b) c.stroke();
      if (tipo === 'brigadista') { f('#2d2c33'); c.beginPath(); c.ellipse(w / 2, 66, 56, 22, 0, 0, 6.3); c.fill(); if (b) c.stroke(); f('#e2c140'); c.beginPath(); c.arc(w / 2, 60, 40, Math.PI, 0); c.fill(); if (b) c.stroke(); }
      else if (tipo === 'vecino') { f('#e9d8a6'); c.beginPath(); c.ellipse(w / 2, 70, 82, 18, 0, 0, 6.3); c.fill(); if (b) c.stroke(); c.beginPath(); c.ellipse(w / 2, 52, 40, 30, 0, Math.PI, 0); c.fill(); if (b) c.stroke(); }
      else { f(tipo === 'abuela' ? '#d9d4cc' : '#2b1d16'); c.beginPath(); c.arc(w / 2, 88, 50, Math.PI * .95, Math.PI * 2.05); c.fill(); if (b) c.stroke(); }
    };
    contorno(c, b => { if (b) c.lineWidth = 16; dib(b); });
    // detalles
    c.fillStyle = '#2a2a2a'; c.beginPath(); c.arc(w / 2 - 15, 102, 4.5, 0, 6.3); c.arc(w / 2 + 15, 102, 4.5, 0, 6.3); c.fill();
    c.strokeStyle = '#7a3b2c'; c.lineWidth = 3; c.beginPath(); c.arc(w / 2, 114, 12, .3, 2.8); c.stroke();
    if (tipo === 'brigadista') {
      c.fillStyle = '#f0e34a'; c.fillRect(w / 2 - 54, 200, 108, 18); c.fillStyle = '#fff'; c.font = `900 22px ${NEGRA}`; c.textAlign = 'center'; c.fillText('VECTORES', w / 2, 260);
    }
    if (tipo === 'vecina' || tipo === 'abuela') { c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 4; for (let y = 200; y < 380; y += 26) { c.beginPath(); c.moveTo(w / 2 - 60, y); c.lineTo(w / 2 + 60, y); c.stroke(); } }
    grano(c, w, h, .05, 1000 + tipo.length);
  });
}
export function texMochila() {
  return lienzo(128, 192, (c, w, h) => {
    contorno(c, b => { c.fillStyle = b ? '#fbf7ee' : '#c7cbd1'; if (b) c.lineWidth = 12; c.beginPath(); c.roundRect(20, 20, 88, 150, 30); c.fill(); if (b) c.stroke(); });
    c.fillStyle = '#e25a3c'; c.fillRect(20, 60, 88, 14); grano(c, w, h, .05, 1100);
  });
}
export function texPerro() {
  return lienzo(384, 320, (c, w, h) => {
    const dib = b => {
      c.fillStyle = b ? '#fbf7ee' : '#c48a4f';
      c.beginPath(); c.ellipse(190, 200, 110, 62, 0, 0, 6.3); c.fill(); if (b) c.stroke();                 // cuerpo
      c.beginPath(); c.ellipse(300, 120, 56, 50, 0, 0, 6.3); c.fill(); if (b) c.stroke();                  // cabeza
      c.beginPath(); c.ellipse(345, 138, 32, 22, 0, 0, 6.3); c.fill(); if (b) c.stroke();                  // hocico
      for (const x of [110, 150, 230, 270]) { c.beginPath(); c.roundRect(x - 14, 220, 28, 90, 12); c.fill(); if (b) c.stroke(); }
      c.beginPath(); c.moveTo(85, 180); c.quadraticCurveTo(30, 120, 50, 90); c.lineTo(66, 96); c.quadraticCurveTo(56, 130, 98, 170); c.fill(); if (b) c.stroke();  // cola
      c.fillStyle = b ? '#fbf7ee' : '#8a5a32'; c.beginPath(); c.ellipse(282, 82, 18, 34, -.5, 0, 6.3); c.fill(); if (b) c.stroke();     // oreja
    };
    contorno(c, b => { if (b) c.lineWidth = 16; dib(b); });
    c.fillStyle = '#1d1c20'; c.beginPath(); c.arc(312, 112, 7, 0, 6.3); c.arc(372, 132, 9, 0, 6.3); c.fill();
    c.fillStyle = '#d8463a'; c.fillRect(250, 150, 60, 12);
    grano(c, w, h, .05, 1200);
  });
}
export function texTermometro() {
  return lienzo(128, 512, (c, w, h) => {
    contorno(c, b => { c.fillStyle = b ? '#fbf7ee' : '#f2f4f6'; if (b) c.lineWidth = 14; c.beginPath(); c.roundRect(40, 16, 48, 420, 24); c.fill(); if (b) c.stroke(); c.beginPath(); c.arc(64, 450, 46, 0, 6.3); c.fill(); if (b) c.stroke(); });
    c.fillStyle = '#d92b2b'; c.beginPath(); c.arc(64, 450, 32, 0, 6.3); c.fill();
    c.strokeStyle = '#555'; c.lineWidth = 3; for (let y = 60; y < 400; y += 24) { c.beginPath(); c.moveTo(70, y); c.lineTo(84, y); c.stroke(); }
    grano(c, w, h, .04, 1300);
  });
}
export function texPastillas() {
  return lienzo(384, 256, (c, w, h) => {
    contorno(c, b => { c.fillStyle = b ? '#fbf7ee' : '#d4dbe3'; if (b) c.lineWidth = 14; c.beginPath(); c.roundRect(20, 20, w - 40, h - 40, 22); c.fill(); if (b) c.stroke(); });
    for (let j = 0; j < 2; j++) for (let i = 0; i < 4; i++) {
      c.fillStyle = 'rgba(255,255,255,.9)'; c.beginPath(); c.ellipse(70 + i * 82, 88 + j * 82, 30, 26, 0, 0, 6.3); c.fill();
      c.fillStyle = '#f0f0f0'; c.strokeStyle = '#9aa3ad'; c.lineWidth = 3; c.beginPath(); c.ellipse(70 + i * 82, 88 + j * 82, 22, 16, .4, 0, 6.3); c.fill(); c.stroke();
    }
    grano(c, w, h, .04, 1400);
  });
}
export function texEquis() {
  return lienzo(256, 256, (c, w, h) => {
    const d = b => { c.strokeStyle = b ? '#fbf7ee' : '#d1262b'; c.lineWidth = b ? 70 : 46; c.lineCap = 'round'; c.beginPath(); c.moveTo(50, 50); c.lineTo(w - 50, h - 50); c.moveTo(w - 50, 50); c.lineTo(50, h - 50); c.stroke(); };
    d(true); d(false); grano(c, w, h, .05, 1500);
  });
}
export function texPalomita() {
  return lienzo(256, 256, (c, w, h) => {
    contorno(c, b => { c.fillStyle = b ? '#fbf7ee' : '#2f9a5a'; if (b) c.lineWidth = 16; c.beginPath(); c.arc(w / 2, h / 2, 100, 0, 6.3); c.fill(); if (b) c.stroke(); });
    c.strokeStyle = '#fff'; c.lineWidth = 30; c.lineCap = 'round'; c.lineJoin = 'round';
    c.beginPath(); c.moveTo(78, 132); c.lineTo(114, 168); c.lineTo(182, 92); c.stroke(); grano(c, w, h, .04, 1600);
  });
}
export function texRayo() {
  return lienzo(128, 128, (c, w, h) => {
    contorno(c, b => { c.fillStyle = b ? '#fbf7ee' : '#f1c232'; if (b) c.lineWidth = 12; c.beginPath(); c.moveTo(70, 6); c.lineTo(26, 72); c.lineTo(60, 72); c.lineTo(44, 122); c.lineTo(102, 50); c.lineTo(68, 50); c.closePath(); c.fill(); if (b) c.stroke(); });
  });
}

// ------------------------------------------------------------------ fachadas grandes del patio y del centro de salud (en metros)
export function texFachadaCasa() {
  return lienzo(1024, 448, (c, w, h) => {
    c.fillStyle = '#e8a59c'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#f6efe0'; c.fillRect(0, 0, w, 34); c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(0, 34, w, 5);
    c.fillStyle = '#2e8b8a'; for (let x = 0; x < w; x += 28) { c.beginPath(); c.moveTo(x, 39); c.lineTo(x + 14, 58); c.lineTo(x + 28, 39); c.fill(); }
    c.fillStyle = 'rgba(255,255,255,.2)'; c.fillRect(0, h - 60, w, 60); c.fillStyle = 'rgba(120,60,50,.3)'; c.fillRect(0, h - 64, w, 5);
    // puerta y ventanas con reja
    c.fillStyle = '#6b3b2a'; c.beginPath(); c.roundRect(430, 150, 150, h - 150, [70, 70, 0, 0]); c.fill(); c.strokeStyle = '#f6efe0'; c.lineWidth = 10; c.stroke();
    for (const x of [120, 760]) {
      c.fillStyle = '#41506a'; c.fillRect(x, 150, 150, 160); c.strokeStyle = '#f6efe0'; c.lineWidth = 12; c.strokeRect(x, 150, 150, 160);
      c.strokeStyle = '#26252b'; c.lineWidth = 5; for (let j = 1; j < 6; j++) { c.beginPath(); c.moveTo(x + j * 25, 150); c.lineTo(x + j * 25, 310); c.stroke(); }
      c.beginPath(); c.arc(x + 75, 150, 75, Math.PI, 0); c.stroke();
    }
    // bugambilia
    const r = azar(77);
    for (let i = 0; i < 260; i++) { const x = 860 + r() * 160, y = 40 + r() * 300 * r(); c.fillStyle = ['#d43f86', '#e85aa0', '#b8306e', '#3f8a3e'][i % 4]; c.beginPath(); c.arc(x, y, 6 + r() * 9, 0, 6.3); c.fill(); }
    // lavadero de cemento pintado a la izquierda
    c.fillStyle = '#c9c4b8'; c.fillRect(20, 300, 80, 90);
    grano(c, w, h, .06, 1700);
  });
}
export function texClinica() {
  return lienzo(1024, 448, (c, w, h) => {
    c.fillStyle = '#f4f1e8'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#2f8a5f'; c.fillRect(0, h - 70, w, 70); c.fillRect(0, 0, w, 26);
    // letrero
    c.fillStyle = '#2f8a5f'; c.beginPath(); c.roundRect(150, 52, 724, 104, 14); c.fill();
    c.fillStyle = '#fff'; c.font = `900 70px ${NEGRA}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('CENTRO DE SALUD', w / 2, 106);
    // cruz
    c.fillStyle = '#d33a35'; c.fillRect(64, 70, 24, 72); c.fillRect(40, 94, 72, 24);
    c.fillRect(936, 70, 24, 72); c.fillRect(912, 94, 72, 24);
    // puerta de vidrio y ventanas
    c.fillStyle = '#7fb3c8'; c.fillRect(436, 200, 152, h - 270); c.strokeStyle = '#3d5c6b'; c.lineWidth = 10; c.strokeRect(436, 200, 152, h - 270); c.beginPath(); c.moveTo(512, 200); c.lineTo(512, h - 70); c.stroke();
    for (const x of [110, 240, 700, 830]) { c.fillStyle = '#9cc6d6'; c.fillRect(x, 210, 90, 110); c.strokeStyle = '#3d5c6b'; c.lineWidth = 8; c.strokeRect(x, 210, 90, 110); }
    grano(c, w, h, .05, 1800);
  });
}
export function fachada(tex, ancho, alto, fondo = .22, colorCanto = 0xf1e8d6) {
  const g = new THREE.Group();
  const lado = matPapel(null, { color: colorCanto });
  const caja = new THREE.Mesh(new THREE.BoxGeometry(ancho, alto, fondo), [lado, lado, lado, lado, matPapel(tex), lado]);
  caja.position.y = alto / 2; caja.castShadow = true; caja.receiveShadow = true;
  g.add(caja); g.rotation.order = 'YXZ';
  return g;
}
