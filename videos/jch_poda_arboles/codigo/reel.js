// REEL completo (vertical, ~99.7 s) «Juchipila: así dejan nuestros árboles cada año» (1-dic-2026).
// Acabado prueba 1 (arcilla al óleo suave). Tiempos de cada palabra: tiempos.json (codigo/tiempos.py).
// Escenas: valle → calle pelona (gancho) → rebobinado + flor con reloj de sol → desmoche → herida en corte →
// rebrotes en cámara rápida → reservas y años → cables (poda selectiva) → sombra y calor → ley → poda bien hecha → cierre.
import * as THREE from 'three';
import { Acabado } from './estilos.js';
import { V3, azar, suave, salida, tramo, lerp, clamp, ruido1 } from './comun.js';
import { arcillaFab, lienzo, crearValle, crearCalle, crearMajagua, geoHoja, hongoRepisa, COL_FLOR } from './mundo.js';

const TI = window.TIEMPOS;
export const DUR = TI.dur;
const ES = TI.escenas;
const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
// tiempo (s) en que empieza la n-ésima aparición de una palabra en una frase
function w(k, pal, n = 0) {
  const f = TI.frases[k]; let c = 0;
  for (const [p, s] of f.palabras) if (norm(p) === norm(pal)) { if (c === n) return s; c++; }
  console.error('palabra no encontrada', k, pal); return f.t0;
}
const fin = k => TI.frases[k].t1;

// ---------------------------------------------------------------- rótulos (capa nítida encima de la pintura)
const FUENTE = t => `${t}px "Luckiest Guy", "Segoe UI Symbol", sans-serif`;
const hexRGB = h => { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
const mezcla = (a, b, f) => { const A = hexRGB(a), B = hexRGB(b); return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * f)).join(',')})`; };
const hash = tx => { let h = 2166136261; for (const c of tx) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; };
const azarT = sem => () => ((sem = Math.imul(sem ^ (sem >>> 15), 2246822507) + 0x9e3779b9 >>> 0) / 4294967296);
const ESPACIO = (tam, esp) => `${Math.round(tam * (esp ? 0.22 : 0.025))}px`;
function anchoTexto(g, l) { g.font = FUENTE(l.tam); g.letterSpacing = ESPACIO(l.tam, l.esp); return g.measureText(l.txt).width; }
// una línea de letras de plastilina centrada en x, con la parte de arriba de la letra en y
function letraArcilla(g, tx, x, y, tam, color, borde, esp) {
  g.save();
  g.font = FUENTE(tam); g.letterSpacing = ESPACIO(tam, esp); g.textAlign = 'center'; g.textBaseline = 'top'; g.lineJoin = 'round'; g.miterLimit = 2;
  const D = Math.max(3, Math.round(tam * 0.09)), lw = tam * 0.16, fondo = mezcla(borde, '#000000', 0.35);
  // sombra suave en el piso
  g.shadowColor = 'rgba(30,14,6,0.55)'; g.shadowBlur = tam * 0.2; g.shadowOffsetY = tam * 0.12;
  g.lineWidth = lw; g.strokeStyle = fondo; g.fillStyle = fondo; g.strokeText(tx, x, y + D); g.fillText(tx, x, y + D);
  g.shadowColor = 'transparent';
  // relieve (el grosor de la plastilina)
  for (let d = D; d >= 1; d--) { g.strokeStyle = d > D * 0.45 ? fondo : borde; g.strokeText(tx, x, y + d); }
  g.strokeStyle = borde; g.strokeText(tx, x, y);
  // cara: degradado + brillo en el borde de arriba + grano de huella
  const pad = Math.ceil(tam * 0.45), w = Math.ceil(g.measureText(tx).width + tam), h = Math.ceil(tam * 1.5) + pad;
  const mk = () => { const c = document.createElement('canvas'); c.width = w; c.height = h; const o = c.getContext('2d'); o.font = g.font; o.letterSpacing = g.letterSpacing; o.textAlign = 'center'; o.textBaseline = 'top'; return [c, o]; };
  const [cf, o] = mk();
  const gr = o.createLinearGradient(0, pad, 0, pad + tam * 0.9);
  gr.addColorStop(0, mezcla(color, '#ffffff', 0.28)); gr.addColorStop(0.5, color); gr.addColorStop(1, mezcla(color, '#7a3412', 0.22));
  o.fillStyle = gr; o.fillText(tx, w / 2, pad);
  o.globalCompositeOperation = 'source-atop';
  const [cb, ob] = mk(); ob.fillStyle = '#ffffff'; ob.fillText(tx, w / 2, pad); ob.globalCompositeOperation = 'destination-out'; ob.fillText(tx, w / 2 + tam * 0.02, pad + tam * 0.07);
  o.globalAlpha = 0.55; o.drawImage(cb, 0, 0);
  const r = azarT(hash(tx) + tam);
  for (let k = 0; k < w * h / 260; k++) { o.globalAlpha = 0.05 + r() * 0.06; o.fillStyle = r() < 0.5 ? '#ffffff' : '#3a1a08'; o.beginPath(); o.arc(r() * w, r() * h, 1 + r() * tam * 0.025, 0, 6.3); o.fill(); }
  g.drawImage(cf, x - w / 2, y - pad);
  g.restore();
}
function dibTexto(g, cw, lineas, y0 = 50, o = {}) {
  let y = y0;
  for (const l of lineas) {
    if (o.sello) {
      g.save(); g.font = FUENTE(l.tam); g.letterSpacing = ESPACIO(l.tam, l.esp); g.textAlign = 'center'; g.textBaseline = 'top';
      g.fillStyle = o.sello; g.fillText(l.txt, cw / 2, y); g.restore();
    } else letraArcilla(g, l.txt, cw / 2, y, l.tam, l.color || '#fff1d6', l.borde || '#3a2216', l.esp);
    y += l.tam * 1.12;
  }
  return y;
}
function rRect(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }

export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const acab = new Acabado(renderer, W, H, 1);
  const arcilla = arcillaFab();
  const ASP = W / H;
  const capas = [];                       // todos los rótulos (se ocultan cada cuadro)
  const malla = (tex, cw, ch, ancho) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false }));
    m.userData.base = [ancho, ancho * ch / cw * ASP]; m.frustumCulled = false; m.visible = false; acab.escT.add(m); capas.push(m); return m;
  };
  // rótulo fijo
  const PXS = 0.95;                       // px de pantalla por px de lienzo (mismo tamaño de letra en todo el video)
  const medir = document.createElement('canvas').getContext('2d');
  const rot = (lineas, _ancho, o = {}) => {
    const tMax = Math.max(...lineas.map(l => l.tam)), mw = Math.max(...lineas.map(l => anchoTexto(medir, l)));
    const marco = o.sello || o.chip ? 120 : 0;
    const cw = Math.ceil(mw + tMax * 0.6 + 80 + marco * 2);
    const arriba = Math.ceil(tMax * 0.32) + marco * 0.55, abajo = Math.ceil(tMax * 0.3) + marco * 0.45;
    const ch = Math.ceil(arriba + lineas.reduce((a, l) => a + l.tam * 1.12, 0) + abajo);
    const tex = lienzo(cw, ch, (g) => {
      if (o.sello) {
        g.fillStyle = 'rgba(255,244,225,0.86)'; rRect(g, 30, 20, cw - 60, ch - 40, 34); g.fill();
        g.lineWidth = 18; g.strokeStyle = o.sello; rRect(g, 30, 20, cw - 60, ch - 40, 34); g.stroke();
        g.lineWidth = 6; rRect(g, 56, 46, cw - 112, ch - 92, 22); g.stroke();
      } else if (o.chip) {
        g.save(); g.shadowColor = 'rgba(20,10,4,0.5)'; g.shadowBlur = 30; g.shadowOffsetY = 16;
        g.fillStyle = '#2e1a10'; rRect(g, 30, 24, cw - 60, ch - 48, 44); g.fill(); g.restore();
        g.fillStyle = '#5a3a26'; rRect(g, 30, 24, cw - 60, ch - 60, 44); g.fill();
        g.fillStyle = 'rgba(255,240,220,0.10)'; rRect(g, 44, 34, cw - 88, (ch - 60) * 0.42, 34); g.fill();
      }
      dibTexto(g, cw, lineas, arriba, o);
    });
    const ancho = Math.min(1.86, cw * PXS / 540) * (o.k || 1);
    return malla(tex, cw, ch, ancho);
  };
  // rótulo dinámico (se redibuja solo si cambia la clave)
  const din = (cw, ch, ancho, fn) => {
    const tex = lienzo(cw, ch, () => {}); const c = tex.userData.canvas, g = c.getContext('2d');
    const m = malla(tex, cw, ch, ancho); let clave = null;
    m.userData.dib = (k, ...a) => { if (k === clave) return; clave = k; g.clearRect(0, 0, cw, ch); fn(g, cw, ch, ...a); tex.needsUpdate = true; };
    return m;
  };
  // mostrar: aparece en t0 con rebote, se va en t1
  const ver = (m, t, t0, t1, x, y, o = {}) => {
    if (t < t0 || t > t1) return 0;
    const a = salida(tramo(t, t0, t0 + 0.22)) * (1 - tramo(t, t1 - 0.2, t1));
    if (a <= 0) return 0;
    const pop = o.sello ? lerp(1.9, 1, salida(tramo(t, t0, t0 + 0.18))) : lerp(1.25, 1, salida(tramo(t, t0, t0 + 0.3)));
    const s = (o.esc || 1) * pop;
    m.visible = true; m.material.opacity = a * (o.op ?? 1);
    m.scale.set(m.userData.base[0] * s, m.userData.base[1] * s, 1); m.position.set(x, y, 0); m.rotation.z = o.giro || 0;
    return a;
  };
  const pant = (v, cam) => { const p = v.clone().project(cam); return [p.x, p.y]; };

  // ================================================================ mundos
  const valle = crearValle(arcilla); valle.cam.aspect = ASP; valle.cam.updateProjectionMatrix();
  const calle = crearCalle(arcilla); calle.cam.aspect = ASP; calle.cam.updateProjectionMatrix();
  const T = V3(1.1, 0, -7);
  const A = crearMajagua(calle.esc, T, 42, arcilla, { hojas: 88, flores: 4 });
  const B = crearMajagua(calle.esc, V3(1.1, 0, -19), 17, arcilla, { hojas: 80, flores: 3, giro: 1.3 });
  const C = crearMajagua(calle.esc, V3(1.1, 0, -31), 23, arcilla, { hojas: 70, flores: 3, giro: 2.6 });
  const E = crearMajagua(calle.esc, V3(1.1, 0, -43), 31, arcilla, { hojas: 60, flores: 3, giro: 0.7 });
  calle.esc.updateMatrixWorld(true);
  const PELON = [99, 99, 99, 99];
  const cablesA = A.cercaDeCables(calle.cableY, 4);
  const pctCables = A.pctHojas(cablesA);
  // ramitas que se quitan en la poda bien hecha: las dos más bajas del lado de la cámara que no son de cables
  const bajasA = A.ramitas.map((r, i) => [r.P.y - r.P.z * 0.3, i]).filter(([, i]) => !cablesA.includes(i)).sort((a, b) => a[0] - b[0]).slice(0, 2).map(x => x[1]);
  // la flor de la majagua más cercana a la cámara del rebobinado (para entrar a la flor)
  const ojoMaj = T.clone().add(V3(-2.8, 1.8, 11.0));
  const florCerca = (() => {
    let mejor = null, d0 = 1e9;
    A.grupo.updateMatrixWorld(true);
    for (const f of A.flores) { const p = f.mf.getWorldPosition(V3()); const d = p.distanceTo(ojoMaj) + Math.abs(p.y - 4.6) * 2; if (d < d0) { d0 = d; mejor = p; } }
    return mejor;
  })();
  // el chupón que se troncha: el más largo del brazo que mira a la cámara
  const brazoCam = (() => { let k0 = 0, b0 = 9; A.brazos.forEach((b, k) => { const d = Math.abs(Math.atan2(Math.sin(b.az - 1.82), Math.cos(b.az - 1.82))); if (d < b0) { b0 = d; k0 = k; } }); return k0; })();
  const rotoI = (() => { let i0 = 0, L0 = 0; A.brotes.forEach((b, i) => { if (b.brazo === brazoCam && b.L > L0) { L0 = b.L; i0 = i; } }); return i0; })();

  // hojas sueltas que caen en el desmoche (solo la majagua A)
  const sueltas = (() => {
    const n = 180, im = new THREE.InstancedMesh(geoHoja, A.hojaM, n), r = azar(77), dat = [];
    for (let k = 0; k < n; k++) {
      const b = k % 4, p = V3((r() - 0.5) * 5, 3.2 + r() * 2.8, (r() - 0.5) * 5).add(T);
      dat.push({ b, p, w: 1.5 + r() * 2, f: r() * 6.28, vy: 0.9 + r() * 0.8, sc: 0.2 + r() * 0.08 });
      im.setColorAt(k, new THREE.Color().setHSL(0.27 + r() * 0.05, 0.45, 0.25 + r() * 0.1));
    }
    im.castShadow = true; im.visible = false; calle.esc.add(im); return { im, dat };
  })();
  const mm = new THREE.Matrix4(), qq = new THREE.Quaternion(), ss = new THREE.Vector3();
  const posarSueltas = (t, cortes) => {
    sueltas.im.visible = true;
    sueltas.dat.forEach((d, k) => {
      const e = t - cortes[d.b];
      if (e <= 0 || e > 6) { mm.compose(V3(0, -50, 0), qq.identity(), ss.set(0.001, 0.001, 0.001)); sueltas.im.setMatrixAt(k, mm); return; }
      const y = Math.max(0.18, d.p.y - d.vy * e);
      const p = V3(d.p.x + Math.sin(e * d.w + d.f) * 0.35 + e * 0.2, y, d.p.z + Math.cos(e * d.w * 0.8 + d.f) * 0.3);
      qq.setFromEuler(new THREE.Euler(y > 0.2 ? e * d.w + d.f : -Math.PI / 2, d.f, y > 0.2 ? Math.sin(e * 3 + d.f) : 0));
      mm.compose(p, qq, ss.set(d.sc, d.sc, d.sc)); sueltas.im.setMatrixAt(k, mm);
    });
    sueltas.im.instanceMatrix.needsUpdate = true;
  };

  // rayos de sol (escena del hambre)
  const rayos = [];
  { const r = azar(12); const mat = new THREE.MeshBasicMaterial({ color: 0xffe27a, transparent: true, opacity: 0.0, depthWrite: false });
    for (let k = 0; k < 7; k++) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 1, 8), mat); m.userData.p = V3((r() - 0.5) * 4.5, 0, (r() - 0.5) * 3.5); m.visible = false; calle.esc.add(m); rayos.push(m); } }
  // charcos de calor / frescura en el piso (escena de la sombra)
  const manchaCalor = new THREE.Mesh(new THREE.CircleGeometry(4.2, 40), new THREE.MeshBasicMaterial({ color: 0xff5a1f, transparent: true, opacity: 0, depthWrite: false }));
  manchaCalor.rotation.x = -Math.PI / 2; manchaCalor.position.set(2.5, 0.2, -19); calle.esc.add(manchaCalor);
  const manchaFresca = new THREE.Mesh(new THREE.CircleGeometry(3.6, 40), new THREE.MeshBasicMaterial({ color: 0x3f8fd8, transparent: true, opacity: 0, depthWrite: false }));
  manchaFresca.rotation.x = -Math.PI / 2; manchaFresca.position.set(2.8, 0.2, -7.4); calle.esc.add(manchaFresca);

  // el podador (arborista) con escalera y pértiga
  const podador = (() => {
    const g = new THREE.Group(); calle.esc.add(g); g.visible = false;
    const piel = arcilla(0xc58a62), chal = arcilla(0xff7a1a, { sheen: 0.6 }), pan = arcilla(0x2f3e5c), cas = arcilla(0xfff2c2, { sheen: 0.8 }), al = arcilla(0xb9b9b9, { rug: 0.4 });
    const ent = (a, b, r, mat, p = g) => { const d = V3().subVectors(b, a), L = d.length(); const m = new THREE.Mesh(new THREE.CapsuleGeometry(r, Math.max(L - 2 * r, 0.01), 6, 12), mat); m.position.addVectors(a, b).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(V3(0, 1, 0), d.normalize()); m.castShadow = true; p.add(m); return m; };
    const base = T.clone().add(V3(-1.25, 0, 1.55)), tope = T.clone().add(V3(-0.25, 2.5, 0.2));
    const lado = V3(0.28, 0, 0.18);
    ent(base.clone().add(lado), tope.clone().add(lado), 0.03, al); ent(base.clone().sub(lado), tope.clone().sub(lado), 0.03, al);
    for (let k = 1; k < 8; k++) { const p = base.clone().lerp(tope, k / 8); ent(p.clone().add(lado), p.clone().sub(lado), 0.02, al); }
    const pie = base.clone().lerp(tope, 0.42); pie.y += 0.03;
    const cad = pie.clone().add(V3(0.0, 0.85, 0.12));
    ent(pie.clone().add(V3(0.12, 0, 0.05)), cad.clone().add(V3(0.1, 0, 0)), 0.075, pan); ent(pie.clone().add(V3(-0.12, 0, 0.05)), cad.clone().add(V3(-0.1, 0, 0)), 0.075, pan);
    const hom = cad.clone().add(V3(0, 0.6, 0.02));
    ent(cad, hom, 0.2, chal);
    const cab = new THREE.Mesh(new THREE.SphereGeometry(0.13, 18, 14), piel); cab.position.copy(hom).add(V3(0, 0.27, 0.02)); cab.castShadow = true; g.add(cab);
    const ca = new THREE.Mesh(new THREE.SphereGeometry(0.155, 18, 10, 0, 6.29, 0, 1.7), cas); ca.position.copy(cab.position).add(V3(0, 0.03, 0)); g.add(ca);
    const ala = new THREE.Mesh(new THREE.CylinderGeometry(0.19, 0.19, 0.02, 20), cas); ala.position.copy(cab.position).add(V3(0, 0.02, 0)); g.add(ala);
    // la pértiga apunta a la primera ramita que se quita
    const r0 = A.ramitas[bajasA[0]]; const blanco = r0.B.clone().applyMatrix4(A.grupo.matrixWorld);
    const mano = hom.clone().add(V3(0, 0.25, -0.15));
    const dir = V3().subVectors(blanco, mano).normalize(), Lp = mano.distanceTo(blanco) - 0.1;
    const brazoI = ent(hom.clone().add(V3(0.18, 0, 0)), mano.clone().add(V3(0.04, 0, 0)), 0.05, chal); const brazoD = ent(hom.clone().add(V3(-0.18, 0, 0)), mano.clone().add(V3(-0.04, -0.1, 0)), 0.05, chal);
    const pg = new THREE.Group(); g.add(pg);
    const pert = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, Lp, 8), arcilla(0xe8c63a)); pert.position.y = Lp / 2 - 0.3; pg.add(pert);
    const sie = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.35, 0.08), al); sie.position.y = Lp - 0.15; sie.rotation.z = 0.5; pg.add(sie);
    pg.position.copy(mano); pg.quaternion.setFromUnitVectors(V3(0, 1, 0), dir);
    return { g, pg, mano, dir, cabeza: cab.position.clone() };
  })();

  // ================================================================ estudio: la flor y el reloj de sol
  const flor = (() => {
    const esc = new THREE.Scene(); esc.background = new THREE.Color(0xf6dcb4);
    const cam = new THREE.PerspectiveCamera(36, ASP, 0.05, 80);
    const hemi = new THREE.HemisphereLight(0xffffff, 0x9a7a5c, 1.0); esc.add(hemi);
    const sol = new THREE.DirectionalLight(0xfff0d0, 2.6); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
    Object.assign(sol.shadow.camera, { left: -3, right: 3, top: 3, bottom: -3, near: 0.5, far: 30 }); esc.add(sol, sol.target);
    const g = new THREE.Group(); esc.add(g);
    // pétalo: forma de abanico, ahuecado y rizado; ojo granate en la base (colores por vértice)
    const forma = new THREE.Shape();
    forma.moveTo(0, 0); forma.bezierCurveTo(-0.12, 0.15, -0.62, 0.45, -0.56, 0.82); forma.bezierCurveTo(-0.5, 1.12, -0.12, 1.12, 0, 1.04);
    forma.bezierCurveTo(0.12, 1.12, 0.5, 1.12, 0.56, 0.82); forma.bezierCurveTo(0.62, 0.45, 0.12, 0.15, 0, 0);
    const gP = new THREE.ShapeGeometry(forma, 16); const P = gP.attributes.position, col = [];
    for (let k = 0; k < P.count; k++) {
      const x = P.getX(k), y = P.getY(k);
      P.setZ(k, 0.42 * y * y - 0.28 * x * x + 0.035 * Math.sin(x * 15 + y * 4) * y);
      const o = clamp((y - 0.12) / 0.22, 0, 1), v = 0.18 + 0.82 * o * o * (3 - 2 * o);
      col.push(lerp(0.55, 1, v), lerp(0.08, 1, v), lerp(0.12, 1, v));
    }
    gP.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); gP.computeVertexNormals();
    const matP = arcilla(0xf5c518, { vc: true, lados: THREE.DoubleSide, huella: 0.22, sheen: 0.7, rug: 0.55 });
    const petalos = [];
    for (let k = 0; k < 5; k++) {
      const piv = new THREE.Group(); piv.rotation.y = k * 1.2566 + 0.2; g.add(piv);
      const m = new THREE.Mesh(gP, matP); m.rotation.x = -(Math.PI / 2 - 0.42); m.position.y = 0.02; m.castShadow = m.receiveShadow = true; piv.add(m);
      petalos.push(m);
    }
    const col0 = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.045, 0.78, 10), arcilla(0xf0d58a)); col0.position.y = 0.39; g.add(col0);
    const ant = arcilla(0xf2c230);
    for (let k = 0; k < 26; k++) { const a = k * 2.4, y = 0.4 + (k / 26) * 0.32; const m = new THREE.Mesh(new THREE.SphereGeometry(0.022, 8, 6), ant); m.position.set(Math.cos(a) * 0.05, y, Math.sin(a) * 0.05); g.add(m); }
    for (let k = 0; k < 5; k++) { const a = k * 1.2566; const m = new THREE.Mesh(new THREE.SphereGeometry(0.03, 8, 6), arcilla(0x9b1d2a)); m.position.set(Math.cos(a) * 0.055, 0.8, Math.sin(a) * 0.055); g.add(m); }
    const cal = new THREE.Mesh(new THREE.ConeGeometry(0.2, 0.32, 10, 1, true), arcilla(0x5e8a3a, { lados: THREE.DoubleSide })); cal.rotation.x = Math.PI; cal.position.y = -0.1; g.add(cal);
    const verde = arcilla(0x4e7a34, { huella: 0.4 }), cor = arcilla(0x8a7466, { huella: 0.6 });
    const tallo = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.05, 1.2, 10), verde); tallo.position.set(0, -0.8, 0); g.add(tallo);
    const ramaF = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.11, 6, 12), cor); ramaF.rotation.z = 1.25; ramaF.position.set(0.1, -1.45, -0.6); ramaF.castShadow = ramaF.receiveShadow = true; esc.add(ramaF);
    const hojaM = arcilla(0x4f7a3a, { lados: THREE.DoubleSide, huella: 0.3 });
    for (const [x, y, z, rx, ry, rz, s] of [[-0.9, -1.15, -0.5, -0.5, 0.3, 0.9, 1.6], [0.95, -1.3, -0.3, -0.7, -0.4, -1.0, 1.5], [-0.3, -1.6, 0.35, -1.1, 0.2, 0.3, 1.3], [1.4, -0.6, -1.2, -0.2, 0.2, -0.6, 1.7]]) {
      const m = new THREE.Mesh(geoHoja, hojaM); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.scale.setScalar(s); m.castShadow = m.receiveShadow = true; esc.add(m);
    }
    const boton = new THREE.Mesh(new THREE.SphereGeometry(0.13, 14, 10), arcilla(0xb9d36a)); boton.scale.set(1, 1.7, 1); boton.position.set(-0.75, -0.25, -0.2); boton.rotation.z = 0.5; esc.add(boton);
    const solM = new THREE.Mesh(new THREE.SphereGeometry(0.45, 24, 16), new THREE.MeshBasicMaterial({ color: 0xffe9a0 })); esc.add(solM);
    g.rotation.x = 0.9; g.position.set(0, 0.05, 0);
    return { esc, cam, sol, hemi, solM, g, matP, petalos };
  })();
  const colorFlor = t => {
    const c = COL_FLOR[0].clone();
    c.lerp(COL_FLOR[1], suave(tramo(t, w('majagua_0', 'ponen') - 0.2, w('majagua_0', 'naranjas') + 0.25)));
    c.lerp(COL_FLOR[3], suave(tramo(t, w('majagua_0', 'tarde') - 0.1, w('majagua_0', 'rojas') + 0.3)));
    c.lerp(COL_FLOR[4], 0.5 * suave(tramo(t, w('majagua_0', 'rojas') + 0.4, ES.majagua[1] + 0.4)));
    return c;
  };
  const cieloFlor = p => {
    const a = new THREE.Color(0xf7d9b0), b = new THREE.Color(0x9cc6ea), c = new THREE.Color(0xf09a6a);
    return p < 0.5 ? a.lerp(b, suave(p / 0.5)) : b.lerp(c, suave((p - 0.5) / 0.5));
  };

  // ================================================================ estudio: la herida en corte
  const herida = (() => {
    const esc = new THREE.Scene(); esc.background = new THREE.Color(0xeadcc4);
    const cam = new THREE.PerspectiveCamera(40, ASP, 0.05, 60);
    esc.add(new THREE.HemisphereLight(0xfff6ea, 0x8a6a52, 1.1));
    const sol = new THREE.DirectionalLight(0xffefd6, 2.4); sol.position.set(-3, 5, 4); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
    Object.assign(sol.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: 0.5, far: 20 }); sol.shadow.bias = -0.0005; esc.add(sol);
    const mesa = new THREE.Mesh(new THREE.BoxGeometry(12, 0.2, 8), arcilla(0xc9a27a, { huella: 0.5 })); mesa.position.set(0, -0.1, -1.5); mesa.receiveShadow = true; esc.add(mesa);
    const corteza = arcilla(0x8a7466, { huella: 0.7 });
    // cara del corte (anillos + pudrición dinámica)
    const cara = (pud) => (g, w, h) => {
      const cx = w / 2, cy = h / 2, R = w / 2;
      g.fillStyle = '#5a4436'; g.beginPath(); g.arc(cx, cy, R, 0, 6.3); g.fill();
      g.fillStyle = '#ecd3a2'; g.beginPath(); g.arc(cx, cy, R * 0.93, 0, 6.3); g.fill();
      const r = azar(3);
      for (let k = 1; k < 14; k++) { g.strokeStyle = `rgba(150,100,60,${0.25 + r() * 0.25})`; g.lineWidth = 3 + r() * 4; g.beginPath(); g.arc(cx + (r() - 0.5) * 6, cy + (r() - 0.5) * 6, R * 0.93 * k / 14, 0, 6.3); g.stroke(); }
      if (pud > 0) {
        g.fillStyle = '#4a2a18'; g.beginPath();
        for (let k = 0; k <= 64; k++) { const a = k / 64 * 6.283, rr = R * 0.8 * pud * (0.82 + 0.18 * Math.sin(a * 5 + 1) + 0.08 * Math.sin(a * 11)); g.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); }
        g.fill(); g.fillStyle = 'rgba(30,15,8,0.6)'; g.beginPath(); g.arc(cx, cy, R * 0.35 * pud, 0, 6.3); g.fill();
      }
      g.fillStyle = '#6a4a30'; g.beginPath(); g.arc(cx, cy, 6, 0, 6.3); g.fill();
    };
    const texChica = lienzo(512, 512, cara(0));
    const texGrande = lienzo(512, 512, cara(0)); texGrande.userData.pud = 0;
    const matChica = arcilla(0xffffff, { map: texChica, huella: 0.3 }), matGrande = arcilla(0xffffff, { map: texGrande, huella: 0.3 });
    // tronco chico entero
    const r1 = 0.17, L1 = 0.9;
    const chico = new THREE.Mesh(new THREE.CylinderGeometry(r1, r1, L1, 36), [corteza, matChica, matChica]);
    chico.rotation.x = Math.PI / 2; chico.position.set(-0.85, r1, -L1 / 2); chico.castShadow = chico.receiveShadow = true; esc.add(chico);
    const calloM = arcilla(0xd2b77c, { huella: 0.6, sheen: 0.6 });
    const calloChico = new THREE.Mesh(new THREE.TorusGeometry(r1, 0.01, 10, 40), calloM); calloChico.position.set(-0.85, r1, 0.0); esc.add(calloChico);
    // tronco grueso en dos mitades (para abrirlo y ver la pudrición por dentro)
    const R2 = 0.55, L2 = 1.5;
    const grande = new THREE.Group(); grande.position.set(0.42, R2, -L2 / 2); esc.add(grande);
    const abajo = new THREE.Group(), arriba = new THREE.Group(); grande.add(abajo, arriba);
    const mitad = (ini, p) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(R2, R2, L2, 48, 1, false, ini, Math.PI), [corteza, matGrande, matGrande]); m.rotation.x = Math.PI / 2; m.castShadow = m.receiveShadow = true; p.add(m); };
    mitad(-Math.PI / 2, abajo); mitad(Math.PI / 2, arriba);
    const vetas = (pud) => (g, w, h) => {
      g.fillStyle = '#e8cd9c'; g.fillRect(0, 0, w, h); const r = azar(8);
      for (let k = 0; k < 40; k++) { const x = r() * w; g.strokeStyle = `rgba(150,100,60,${0.2 + r() * 0.25})`; g.lineWidth = 2 + r() * 3; g.beginPath(); g.moveTo(x, 0); g.bezierCurveTo(x + 10, h * 0.3, x - 10, h * 0.6, x + 4, h); g.stroke(); }
      g.fillStyle = '#5a4436'; g.fillRect(0, 0, w * 0.035, h); g.fillRect(w * 0.965, 0, w * 0.035, h);
      if (pud > 0) {
        const L = h * 0.85 * pud; g.fillStyle = '#4a2a18'; g.beginPath(); g.moveTo(w * 0.12, h);
        for (let k = 0; k <= 30; k++) { const u = k / 30, y = h - L * u, ww = w * 0.38 * (1 - u * 0.85) * (0.9 + 0.1 * Math.sin(u * 17)); g.lineTo(w / 2 - ww, y); }
        for (let k = 30; k >= 0; k--) { const u = k / 30, y = h - L * u, ww = w * 0.38 * (1 - u * 0.85) * (0.9 + 0.1 * Math.sin(u * 13 + 2)); g.lineTo(w / 2 + ww, y); }
        g.closePath(); g.fill();
      }
    };
    const texVeta = lienzo(256, 512, vetas(0)); texVeta.userData.pud = 0;
    const matVeta = arcilla(0xffffff, { map: texVeta, huella: 0.3, lados: THREE.DoubleSide });
    const planoAb = new THREE.Mesh(new THREE.PlaneGeometry(2 * R2, L2), matVeta); planoAb.rotation.x = -Math.PI / 2; planoAb.position.y = 0.001; abajo.add(planoAb);
    const planoAr = new THREE.Mesh(new THREE.PlaneGeometry(2 * R2, L2), matVeta); planoAr.rotation.x = Math.PI / 2; planoAr.position.y = -0.001; arriba.add(planoAr);
    const calloAr = new THREE.Mesh(new THREE.TorusGeometry(R2, 0.01, 10, 40, Math.PI), calloM), calloAb = new THREE.Mesh(new THREE.TorusGeometry(R2, 0.01, 10, 40, Math.PI), calloM);
    calloAr.position.z = L2 / 2; arriba.add(calloAr); calloAb.position.z = L2 / 2; calloAb.rotation.z = Math.PI; abajo.add(calloAb);
    const callo = (m, R, c, arco = Math.PI * 2) => { const ri = R * (1 - c), tubo = Math.max((R - ri) / 2, 0.006); m.geometry.dispose(); m.geometry = new THREE.TorusGeometry((R + ri) / 2 + tubo * 0.1, tubo * 1.05, 10, 48, arco); m.scale.z = 0.55; };
    // hongos de repisa: en la cara y el costado del tronco grueso
    const hongos = [[-2.5, 0.72, 0.13], [-1.6, 0.62, 0.16], [-0.7, 0.75, 0.12], [-2.0, 0.35, 0.09], [-1.15, 0.3, 0.1], [2.6, 0.7, 0.1]].map(([a, r, sz]) => {
      const h = hongoRepisa(arcilla, sz); h.position.set(Math.cos(a) * R2 * r, Math.sin(a) * R2 * r, L2 / 2 + 0.005);
      h.visible = false; (Math.sin(a) > 0 ? arriba : abajo).add(h); return h;
    });
    return { esc, cam, chico, calloChico, r1, R2, L2, grande, abajo, arriba, calloAr, calloAb, callo, hongos, texGrande, texVeta, cara, vetas };
  })();

  // ================================================================ estudio: la ley sobre el escritorio
  const ley = (() => {
    const esc = new THREE.Scene(); esc.background = new THREE.Color(0xe9dcc6);
    const cam = new THREE.PerspectiveCamera(40, ASP, 0.05, 60);
    esc.add(new THREE.HemisphereLight(0xfff6ea, 0x8a6a52, 1.1));
    const sol = new THREE.DirectionalLight(0xffefd6, 2.2); sol.position.set(-2.5, 6, 3); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
    Object.assign(sol.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: 0.5, far: 20 }); sol.shadow.bias = -0.0005; esc.add(sol);
    const mesa = new THREE.Mesh(new THREE.BoxGeometry(10, 0.2, 10), arcilla(0x9b6b45, { huella: 0.6 })); mesa.position.y = -0.1; mesa.receiveShadow = true; esc.add(mesa);
    const texHoja = lienzo(1024, 1448, (g, w, h) => {
      g.fillStyle = '#fbf3e2'; g.fillRect(0, 0, w, h);
      g.fillStyle = '#5a3a22'; g.textAlign = 'center'; g.textBaseline = 'top';
      g.font = FUENTE(60); ['LEY DE', 'ARBOLADO URBANO', 'DEL ESTADO', 'DE ZACATECAS'].forEach((l, i) => g.fillText(l, w / 2, 90 + i * 74));
      g.font = '700 34px "Segoe UI", sans-serif'; g.fillStyle = '#8a6a4a'; g.fillText('Periódico Oficial · 30 de septiembre de 2023', w / 2, 410);
      g.fillStyle = '#c9b79a'; g.fillRect(120, 470, w - 240, 6);
      g.textAlign = 'left'; g.fillStyle = '#5a3a22';
      const arts = [['Art. 6', 'Poda excesiva: más del 30 % del follaje'], ['Art. 31', 'Dictamen técnico para podar'], ['Art. 61', 'Infracción: podar de más sin permiso'], ['Art. 63', 'Multa de 5 a 100 UMA por cada árbol'], ['Art. 3', 'Aplica a personas y autoridades']];
      arts.forEach(([a, b], i) => { g.font = FUENTE(40); g.fillText(a, 120, 530 + i * 120); g.font = '600 36px "Segoe UI", sans-serif'; g.fillText(b, 120, 580 + i * 120); });
      g.fillStyle = '#d9c8aa'; for (let k = 0; k < 6; k++) g.fillRect(120, 1150 + k * 40, w - 240 - (k % 3) * 120, 14);
    });
    const hoja = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.012, 2.97), [null, null, arcilla(0xffffff, { map: texHoja, huella: 0.12, rug: 0.8 }), null, null, null].map(m => m || arcilla(0xf3ead6)));
    hoja.position.set(0, 0.006, 0); hoja.rotation.y = 0.05; hoja.receiveShadow = true; esc.add(hoja);
    const sello = (txt, color) => {
      const g = new THREE.Group(); esc.add(g);
      const mango = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.09, 0.45, 14), arcilla(0x8a5a36)); mango.position.y = 0.42; g.add(mango);
      const bola = new THREE.Mesh(new THREE.SphereGeometry(0.12, 16, 12), arcilla(0x8a5a36)); bola.position.y = 0.7; g.add(bola);
      const base = new THREE.Mesh(new THREE.BoxGeometry(0.95, 0.12, 0.42), arcilla(0x6a3a26)); base.position.y = 0.14; g.add(base);
      const hule = new THREE.Mesh(new THREE.BoxGeometry(0.92, 0.06, 0.4), arcilla(color)); hule.position.y = 0.05; g.add(hule);
      g.traverse(o => { if (o.isMesh) o.castShadow = true; });
      const tex = lienzo(1024, 448, (c, w, h) => { c.strokeStyle = '#c4231c'; c.lineWidth = 22; rRect(c, 20, 20, w - 40, h - 40, 30); c.stroke(); c.fillStyle = '#c4231c'; c.font = FUENTE(txt.length > 9 ? 92 : 130); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, w / 2, h / 2 + 6); });
      const marca = new THREE.Mesh(new THREE.PlaneGeometry(0.92, 0.4), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false }));
      marca.rotation.x = -Math.PI / 2; marca.visible = false; esc.add(marca);
      return { g, marca };
    };
    const s1 = sello('PERMISO', 0xc4231c), s2 = sello('DICTAMEN TÉCNICO', 0xc4231c);
    return { esc, cam, hoja, s1, s2 };
  })();
  const golpe = (s, t, t0, x, z, giro) => {           // sello que baja, marca y se va
    const e = t - t0;
    s.g.position.set(x + lerp(1.8, 0, salida(tramo(e, -0.5, -0.12))) + lerp(0, 1.6, suave(tramo(e, 0.3, 0.8))), lerp(1.6, 0.0, salida(tramo(e, -0.5, 0))) + lerp(0, 1.3, suave(tramo(e, 0.25, 0.7))) + (e > -0.12 && e < 0.25 ? 0 : 0), z);
    s.g.rotation.y = giro; s.g.visible = e > -0.6 && e < 0.9;
    s.marca.visible = e >= 0; s.marca.position.set(x, 0.015, z); s.marca.rotation.z = -giro;
  };

  // ================================================================ rótulos
  const R_ = {
    juchi: rot([{ txt: 'JUCHIPILA', tam: 210 }, { txt: 'ZACATECAS', tam: 70, color: '#ffd9a0', esp: true }], 1.8),
    asi: rot([{ txt: '¿ASÍ DEJAN', tam: 130 }, { txt: 'NUESTROS ÁRBOLES', tam: 105 }], 1.55),
    cada: rot([{ txt: 'CADA AÑO?', tam: 170, color: '#ffcf8a' }], 1.35),
    rebob: rot([{ txt: '◀◀ ANTES', tam: 110, color: '#ffffff' }], 1.0),
    majagua: rot([{ txt: 'MAJAGUA', tam: 190 }, { txt: '«ÁRBOL ARCOÍRIS»', tam: 70, color: '#ffd9a0' }], 1.7),
    amarilla: rot([{ txt: 'AMARILLA', tam: 150, color: '#ffd23a' }], 1.45),
    naranja: rot([{ txt: 'NARANJA', tam: 150, color: '#ff9a2a' }], 1.45),
    roja: rot([{ txt: 'ROJA', tam: 150, color: '#ff4a3a' }], 1.1),
    sinRama: rot([{ txt: 'SIN UNA', tam: 120 }, { txt: 'SOLA RAMA', tam: 120 }], 1.4),
    desmoche: rot([{ txt: 'DESMOCHE', tam: 170 }], 1.3, { sello: '#d22a1e' }),
    chico: rot([{ txt: 'CORTE CHICO', tam: 90 }], 0.95),
    grueso: rot([{ txt: 'CORTE GRUESO', tam: 90 }], 1.05),
    cierra: rot([{ txt: '✔ LO ENCIERRA', tam: 90, color: '#9ff07a' }], 1.0),
    noCierra: rot([{ txt: '✘ NO LO ALCANZA', tam: 90, color: '#ff8a7a' }, { txt: 'A CERRAR', tam: 90, color: '#ff8a7a' }], 1.1),
    hongos: rot([{ txt: 'HONGOS', tam: 130, color: '#ffd9a0' }], 1.1),
    pudre: rot([{ txt: 'LO PUDREN', tam: 120, color: '#ff9a7a' }, { txt: 'POR DENTRO', tam: 120, color: '#ff9a7a' }], 1.35),
    meses: rot([{ txt: 'MESES DESPUÉS…', tam: 90, color: '#ffffff' }], 1.15),
    debiles: rot([{ txt: 'MUCHAS RAMITAS', tam: 100 }, { txt: 'DÉBILES', tam: 130, color: '#ffcf8a' }], 1.5),
    pegadas: rot([{ txt: 'MAL PEGADAS', tam: 120, color: '#ff9a7a' }], 1.35),
    alto: rot([{ txt: 'MÁS RÁPIDO', tam: 110 }, { txt: 'Y MÁS ALTO', tam: 110 }], 1.3),
    peligro: rot([{ txt: '⚠ MÁS PELIGROSO', tam: 110, color: '#ffcf4a' }, { txt: 'QUE ANTES', tam: 110, color: '#ffcf4a' }], 1.6),
    muere: rot([{ txt: 'SE ENFERMA', tam: 120, color: '#ff9a7a' }, { txt: 'Y SE MUERE', tam: 120, color: '#ff9a7a' }], 1.4),
    aguanta: rot([{ txt: 'LA MAJAGUA', tam: 100 }, { txt: 'AGUANTA MÁS', tam: 110, color: '#9ff07a' }], 1.35),
    tocan: rot([{ txt: 'RAMAS QUE', tam: 100 }, { txt: 'TOCAN LOS CABLES', tam: 100, color: '#ffcf4a' }], 1.55),
    esas: rot([{ txt: '✔ ESAS SÍ', tam: 130, color: '#9ff07a' }], 1.2),
    bienCables: rot([{ txt: '✔ QUITAR', tam: 110, color: '#9ff07a' }, { txt: 'ESAS RAMAS', tam: 110, color: '#9ff07a' }], 1.25),
    pelon: rot([{ txt: '✘ DEJARLO', tam: 110, color: '#ff8a7a' }, { txt: 'PELÓN', tam: 150, color: '#ff8a7a' }], 1.2),
    sombra: rot([{ txt: 'PERDEMOS', tam: 110 }, { txt: 'LA SOMBRA', tam: 130 }], 1.4),
    calor: rot([{ txt: 'SIN ÁRBOLES', tam: 100 }, { txt: '+2 A +5 °C', tam: 150, color: '#ff9a6a' }], 1.45),
    canon: rot([{ txt: 'CAÑÓN DE', tam: 110 }, { txt: 'JUCHIPILA', tam: 150 }], 1.45),
    leyT: rot([{ txt: 'LA LEY', tam: 120 }, { txt: 'DE ZACATECAS', tam: 110, color: '#ffd9a0' }], 1.45),
    excesiva: rot([{ txt: 'PODA EXCESIVA', tam: 130 }, { txt: 'ART. 6', tam: 80 }], 1.3, { sello: '#d22a1e' }),
    permiso: rot([{ txt: 'PERMISO + DICTAMEN', tam: 92 }, { txt: 'TÉCNICO · ART. 31', tam: 80, color: '#ffd9a0' }], 1.6, { chip: 1 }),
    multa: rot([{ txt: 'MULTA', tam: 120, color: '#ffd9a0' }, { txt: '5 A 100 UMA', tam: 150 }], 1.5, { chip: 1 }),
    porArbol: rot([{ txt: 'POR CADA ÁRBOL', tam: 120, color: '#ffcf8a' }], 1.55),
    gobierno: rot([{ txt: 'TAMBIÉN', tam: 110 }, { txt: 'AL GOBIERNO', tam: 130 }, { txt: 'ART. 3', tam: 70 }], 1.25, { sello: '#d22a1e' }),
    podaSi: rot([{ txt: 'PODAR', tam: 110 }, { txt: '✔ SÍ', tam: 150, color: '#9ff07a' }], 1.0),
    podarMal: rot([{ txt: '✘ PODAR MAL', tam: 120, color: '#ff8a7a' }], 1.35),
    necesario: rot([{ txt: 'SOLO LO', tam: 110 }, { txt: 'NECESARIO', tam: 140, color: '#9ff07a' }], 1.4),
    sepa: rot([{ txt: 'CON ALGUIEN', tam: 110 }, { txt: 'QUE SEPA', tam: 140, color: '#ffd9a0' }], 1.35),
    opinas: rot([{ txt: '¿TÚ QUÉ', tam: 150 }, { txt: 'OPINAS?', tam: 170, color: '#ffcf8a' }], 1.5),
    otroAno: rot([{ txt: '¿LOS DEJAMOS PELONES', tam: 82 }, { txt: 'OTRO AÑO?', tam: 120, color: '#ffcf8a' }], 1.7),
    comenta: rot([{ txt: 'TE LEO EN LOS', tam: 90 }, { txt: 'COMENTARIOS', tam: 120 }], 1.45),
    etiquetas: [0, 1, 2, 3].map(() => rot([{ txt: '5 A 100 UMA', tam: 120, color: '#ffffff', borde: '#9a1a12' }], 0, { k: 0.62 })),
  };
  // dinámicos
  const D = {
    reloj: din(1400, 560, 1.7, (g, cw, ch, p, nombre) => {
      const cx = cw / 2, cy = 330, R = 270;
      g.lineCap = 'round'; g.strokeStyle = '#3a2216'; g.lineWidth = 34; g.beginPath(); g.arc(cx, cy, R, Math.PI, 0); g.stroke();
      g.strokeStyle = '#fff1d6'; g.lineWidth = 18; g.beginPath(); g.arc(cx, cy, R, Math.PI, 0); g.stroke();
      const a = Math.PI + p * Math.PI, sx = cx + Math.cos(a) * R, sy = cy + Math.sin(a) * R;
      g.fillStyle = '#3a2216'; g.beginPath(); g.arc(sx, sy, 62, 0, 6.3); g.fill();
      g.fillStyle = '#ffd23a'; g.beginPath(); g.arc(sx, sy, 50, 0, 6.3); g.fill();
      for (let k = 0; k < 8; k++) { const b = k / 8 * 6.283; g.strokeStyle = '#ffd23a'; g.lineWidth = 10; g.beginPath(); g.moveTo(sx + Math.cos(b) * 66, sy + Math.sin(b) * 66); g.lineTo(sx + Math.cos(b) * 88, sy + Math.sin(b) * 88); g.stroke(); }
      dibTexto(g, cw, [{ txt: nombre, tam: 96 }], 360);
    }),
    pct: din(1400, 380, 1.9, (g, cw, ch, v, titulo, lim) => {
      dibTexto(g, cw, [{ txt: titulo, tam: 70 }], 10);
      const x0 = 140, x1 = cw - 140, y0 = 150, hh = 90;
      g.fillStyle = '#3a2216'; rRect(g, x0 - 12, y0 - 12, x1 - x0 + 24, hh + 24, 30); g.fill();
      g.fillStyle = '#fff1d6'; rRect(g, x0, y0, x1 - x0, hh, 22); g.fill();
      const malo = lim != null && v > lim + 1e-3;
      g.fillStyle = malo ? '#e2402e' : '#6cbf4a'; if (v > 0.005) { rRect(g, x0, y0, (x1 - x0) * v, hh, 22); g.fill(); }
      if (lim != null) { const xl = x0 + (x1 - x0) * lim; g.fillStyle = '#3a2216'; g.fillRect(xl - 7, y0 - 34, 14, hh + 68); dibTexto(g, 2 * xl, [{ txt: 'LÍMITE 30 %', tam: 48, color: '#ffd9a0' }], y0 + hh + 34); }
      dibTexto(g, cw, [{ txt: `${Math.round(v * 100)} %`, tam: 74, color: malo ? '#ff8a7a' : '#ffffff' }], y0 + 4);
    }),
    bateria: din(1400, 480, 1.85, (g, cw, ch, v, ano) => {
      dibTexto(g, cw, [{ txt: ano, tam: 110, color: '#ffcf8a' }], 40);
      const x0 = 260, x1 = cw - 300, y0 = 240, hh = 160;
      g.fillStyle = '#3a2216'; rRect(g, x0 - 16, y0 - 16, x1 - x0 + 32, hh + 32, 34); g.fill(); g.fillRect(x1 + 14, y0 + 40, 46, hh - 80);
      g.fillStyle = '#fff1d6'; rRect(g, x0, y0, x1 - x0, hh, 24); g.fill();
      const c = v > 0.5 ? '#6cbf4a' : v > 0.25 ? '#f2b630' : '#e2402e';
      if (v > 0.01) { g.fillStyle = c; rRect(g, x0 + 8, y0 + 8, (x1 - x0 - 16) * v, hh - 16, 18); g.fill(); }
      dibTexto(g, cw - 40, [{ txt: 'RESERVAS', tam: 70, color: '#ffffff' }], y0 + 42);
    }),
    pictos: din(1400, 520, 1.85, (g, cw, ch, cruz) => {
      const y = 170;
      g.fillStyle = '#3a2216'; g.beginPath(); g.arc(260, y, 98, 0, 6.3); g.fill(); g.fillStyle = '#ffd23a'; g.beginPath(); g.arc(260, y, 84, 0, 6.3); g.fill();
      dibTexto(g, 960, [{ txt: '+', tam: 150 }], y - 95);
      g.save(); g.translate(700, y + 70); g.rotate(-0.5); g.scale(1.25, 1.25);
      g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-40, -20, -95, -60, -80, -120); g.bezierCurveTo(-60, -170, -10, -175, 0, -190); g.bezierCurveTo(10, -175, 60, -170, 80, -120); g.bezierCurveTo(95, -60, 40, -20, 0, 0);
      g.lineWidth = 16; g.strokeStyle = '#3a2216'; g.stroke(); g.fillStyle = '#6cbf4a'; g.fill(); g.restore();
      if (cruz > 0) { g.lineCap = 'round'; g.strokeStyle = '#3a2216'; g.lineWidth = 46; const k = cruz;
        g.beginPath(); g.moveTo(600, y - 100); g.lineTo(600 + 200 * k, y - 100 + 200 * k); g.stroke(); g.beginPath(); g.moveTo(800, y - 100); g.lineTo(800 - 200 * k, y - 100 + 200 * k); g.stroke();
        g.strokeStyle = '#e2402e'; g.lineWidth = 28; g.beginPath(); g.moveTo(600, y - 100); g.lineTo(600 + 200 * k, y - 100 + 200 * k); g.stroke(); g.beginPath(); g.moveTo(800, y - 100); g.lineTo(800 - 200 * k, y - 100 + 200 * k); g.stroke(); }
      dibTexto(g, 2 * 1030, [{ txt: '=', tam: 150 }], y - 95);
      dibTexto(g, 2 * 1200, [{ txt: cruz > 0 ? '0' : '✔', tam: 150, color: cruz > 0 ? '#ff8a7a' : '#9ff07a' }], y - 95);
      dibTexto(g, cw, [{ txt: 'SIN HOJAS, SIN ALIMENTO', tam: 80 }], 360);
    }),
    termo: [0, 1].map(() => din(420, 900, 0.42, (g, cw, ch, v, txt, color) => {
      const cx = cw / 2, y0 = 170, y1 = 700, r = 50, rb = 95;
      g.fillStyle = '#3a2216'; rRect(g, cx - r - 14, y0 - 14, 2 * r + 28, y1 - y0 + 28, r + 14); g.fill(); g.beginPath(); g.arc(cx, y1 + 60, rb + 14, 0, 6.3); g.fill();
      g.fillStyle = '#fff1d6'; rRect(g, cx - r, y0, 2 * r, y1 - y0, r); g.fill();
      g.fillStyle = color; g.beginPath(); g.arc(cx, y1 + 60, rb, 0, 6.3); g.fill();
      const yv = lerp(y1, y0 + 20, v); g.fillRect(cx - r + 14, yv, 2 * r - 28, y1 - yv + 40);
      dibTexto(g, cw, [{ txt, tam: 92, color: '#ffffff' }], 20);
    })),
  };

  // ================================================================ luz de la calle
  const ojoT = (x, y, z) => T.clone().add(V3(x, y, z));
  const luzDia = () => {
    calle.esc.background = calle.cielos.dia; calle.esc.fog.color.set(0xe4e6e2);
    calle.sol.position.copy(ojoT(-14, 16, 0)); calle.sol.target.position.copy(ojoT(0, 0, -6)); calle.sol.intensity = 2.7; calle.sol.color.set(0xffeccc);
    calle.hemi.intensity = 1.0; calle.hemi.color.set(0xd6e6ff);
    calle.cableM.emissive.set(0x000000);
  };
  const camC = (ojo, mira, fov = 52) => { const c = calle.cam; if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); } c.up.set(0, 1, 0); c.position.copy(ojo); c.lookAt(mira); c.updateMatrixWorld(); return c; };
  const sinExtras = () => {
    sueltas.im.visible = false; rayos.forEach(r => r.visible = false); podador.g.visible = false;
    manchaCalor.material.opacity = 0; manchaFresca.material.opacity = 0;
  };
  const poseOtros = (st, t) => { for (const X of [B, C, E]) X.pose({ ...st, t }); };

  const ini = k => ES[k][0], ter = k => ES[k][1];
  const corteDes = [w('desmoche_0', 'dejan'), w('desmoche_0', 'sin'), w('desmoche_0', 'una'), w('desmoche_0', 'sola')];

  return {
    paso() {},
    pintar(t) {
      const cuadro = Math.round(t * 30);
      for (const m of capas) m.visible = false;
      sinExtras(); luzDia();
      const cortar = (tA) => tA.map(x => t - x);

      // ================================================= 1. GANCHO: el valle
      const tCalle = w('gancho_0', 'arboles') - 0.05;
      if (t < tCalle) {
        const u = suave(tramo(t, 0, tCalle + 0.4)), wv = salida(tramo(t, 0, tCalle + 0.4));
        const az = lerp(-0.35, 0.2, u), dist = lerp(520, 60, wv), alto = lerp(300, 50, wv);
        valle.cam.position.set(Math.sin(az) * dist, alto, Math.cos(az) * dist);
        valle.cam.lookAt(0, lerp(-8, 0, u), lerp(-80, -2, wv));
        const tt = R_.juchi; ver(tt, t, 0.3, tCalle + 0.05, 0, 0.45);
        acab.pintar(valle.esc, valle.cam, cuadro, 25, 160); return;
      }
      // ================================================= 1b. GANCHO: la calle pelona
      if (t < ini('majagua')) {
        const u = suave(tramo(t, tCalle, ini('majagua') + 1));
        camC(ojoT(lerp(-2.6, -2.1, u), lerp(1.9, 1.6, u), lerp(9.0, 7.4, u)), ojoT(0.2, 3.1, 0));
        A.pose({ corte: [2, 2, 2, 2], t }); poseOtros({ corte: PELON }, t);
        ver(R_.asi, t, tCalle, ini('majagua'), 0, 0.7);
        ver(R_.cada, t, w('gancho_0', 'cada'), ini('majagua'), 0, 0.34);
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 26); return;
      }
      // ================================================= 2. MAJAGUA: rebobinado y la flor
      const tFlor = w('majagua_0', 'sus') + 0.05;
      if (t < tFlor) {
        const rb = suave(tramo(t, ini('majagua'), ini('majagua') + 0.85));
        const e = 2 * (1 - rb);
        A.pose({ corte: e > 0.001 ? [e, e, e, e] : null, abre: rb, t }); poseOtros({ corte: null, abre: 1 }, t);
        const ojo0 = ojoT(-2.8, 2.3, 14.5);
        const ent = suave(tramo(t, tFlor - 0.3, tFlor));
        const ojo = ojo0.clone().lerp(florCerca.clone().add(V3(-0.2, -0.2, 1.3)), ent * 0.92);
        const mira = ojoT(0.0, 4.0, 0).lerp(florCerca, ent);
        camC(ojo, mira, 56);
        ver(R_.rebob, t, ini('majagua'), ini('majagua') + 0.9, 0, 0.75);
        ver(R_.majagua, t, w('majagua_0', 'majagua') - 0.15, tFlor - 0.15, 0, 0.6);
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 26); return;
      }
      if (t < ter('majagua') + 0.25) {
        const p = suave(tramo(t, tFlor - 0.3, ter('majagua') + 0.4));
        const F = flor;
        F.esc.background.copy(cieloFlor(p));
        const a = Math.PI * (1 - p);
        F.solM.position.set(Math.cos(a) * 5.2, -1.2 + Math.sin(a) * 5.4, -9);
        F.solM.material.color.set(p < 0.5 ? 0xffe9a0 : 0xffb36a);
        F.sol.position.set(Math.cos(a) * 6, 0.5 + Math.sin(a) * 6, 3); F.sol.target.position.set(0, 0, 0);
        F.sol.color.setHSL(0.1 - 0.04 * Math.abs(p - 0.5) * 2, 0.5 + 0.4 * Math.abs(p - 0.5) * 2, 0.75);
        F.matP.color.copy(colorFlor(t));
        const cierra = tramo(t, w('majagua_0', 'rojas'), ter('majagua') + 0.3);
        F.petalos.forEach((m, k) => { m.rotation.x = -(Math.PI / 2 - 0.42) - 0.12 * Math.sin(t * 1.3 + k) * 0.2 + cierra * 0.25; });
        F.g.rotation.y = t * 0.08;
        const ent = salida(tramo(t, tFlor, tFlor + 0.6));
        F.cam.position.set(Math.sin(t * 0.05) * 0.4, lerp(0.3, 0.7, ent), lerp(3.4, 5.9, ent)); F.cam.lookAt(0, 0.15, 0);
        const nombre = p < 0.36 ? 'MAÑANA' : p < 0.66 ? 'MEDIODÍA' : 'TARDE';
        D.reloj.userData.dib(nombre + Math.round(p * 60), p, nombre); ver(D.reloj, t, tFlor + 0.1, ter('majagua') + 0.25, 0, 0.56);
        ver(R_.amarilla, t, w('majagua_0', 'amarillas'), w('majagua_0', 'ponen') + 0.2, 0, -0.32);
        ver(R_.naranja, t, w('majagua_0', 'naranjas'), w('majagua_0', 'tarde'), 0, -0.32);
        ver(R_.roja, t, w('majagua_0', 'rojas') - 0.05, ter('majagua') + 0.25, 0, -0.32);
        acab.pintar(F.esc, F.cam, cuadro, 3, 12); return;
      }
      // ================================================= 3. DESMOCHE
      if (t < ter('desmoche') + 0.25) {
        const ce = cortar(corteDes);
        A.pose({ corte: ce, abre: 1, t, aviso: corteDes.map(x => (t > x - 0.45 && t < x) ? 0.5 + 0.5 * Math.sin(t * 40) : 0) });
        poseOtros({ corte: null, abre: 1 }, t);
        posarSueltas(t, corteDes);
        let sac = 0; for (const x of corteDes) { const e = t - x; if (e > 0 && e < 0.35) sac += (1 - e / 0.35) * 0.06; }
        const u = suave(tramo(t, ter('majagua'), corteDes[3] + 0.6)), v = suave(tramo(t, w('desmoche_0', 'a') - 0.2, ter('desmoche')));
        const ojo = ojoT(lerp(-3.0, -2.6, u) + 0.5 * v, lerp(2.4, 2.1, u) - 0.3 * v, lerp(15.5, 14.0, u) - 5.6 * v).add(V3(ruido1(t * 25, 1) * sac, ruido1(t * 25, 2) * sac, 0));
        camC(ojo, ojoT(0.1, lerp(4.0, 3.0, v), 0), 56);
        ver(R_.sinRama, t, w('desmoche_0', 'sin'), w('desmoche_0', 'a') + 0.3, 0, 0.62);
        ver(R_.desmoche, t, w('desmoche_0', 'desmoche') - 0.05, ter('desmoche') + 0.25, 0, 0.6, { sello: 1, giro: -0.05 });
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 26); return;
      }
      // ================================================= 4. HERIDA (corte transversal)
      if (t < ter('herida') + 0.25) {
        const Hh = herida;
        const cChico = suave(tramo(t, w('herida_0', 'encierra'), w('herida_0', 'heridas') + 0.4));
        Hh.callo(Hh.calloChico, Hh.r1, cChico);
        const cG = 0.24 * suave(tramo(t, w('herida_0', 'encierra') + 0.3, w('herida_1', 'cerrar')));
        Hh.callo(Hh.calloAr, Hh.R2, cG, Math.PI); Hh.callo(Hh.calloAb, Hh.R2, cG, Math.PI);
        const pud = Math.round(20 * salida(tramo(t, w('herida_1', 'hongos'), fin('herida_1') + 0.2))) / 20;
        if (pud !== Hh.texGrande.userData.pud) {
          const g = Hh.texGrande.userData.canvas.getContext('2d'); Hh.cara(pud)(g, 512, 512); Hh.texGrande.needsUpdate = true; Hh.texGrande.userData.pud = pud;
          const g2 = Hh.texVeta.userData.canvas.getContext('2d'); Hh.vetas(pud)(g2, 256, 512); Hh.texVeta.needsUpdate = true; Hh.texVeta.userData.pud = pud;
        }
        Hh.hongos.forEach((h, i) => { const a = salida(tramo(t, w('herida_1', 'hongos') + i * 0.12, w('herida_1', 'hongos') + i * 0.12 + 0.35)); h.visible = a > 0; h.scale.setScalar(Math.max(a, 1e-3)); });
        const ab = suave(tramo(t, w('herida_1', 'pudren') - 0.1, w('herida_1', 'dentro') + 0.2));
        Hh.arriba.position.set(0, ab * 0.95, -ab * 0.55); Hh.arriba.rotation.x = -ab * 0.95;
        // cámara: los dos troncos → acercarse al grueso → mirar por dentro
        const a1 = suave(tramo(t, ini('herida') , w('herida_0', 'encierra') + 0.4)), a2 = suave(tramo(t, ini('herida') + 4.4, w('herida_1', 'grueso') + 0.4)), a3 = suave(tramo(t, w('herida_1', 'pudren') - 0.2, w('herida_1', 'dentro') + 0.3));
        let ojo = V3(lerp(-0.25, -0.55, a1), lerp(1.5, 0.85, a1), lerp(4.4, 2.3, a1)), mira = V3(lerp(-0.1, -0.62, a1), lerp(0.4, 0.2, a1), lerp(-0.6, -0.1, a1));
        ojo.lerp(V3(0.3, 1.15, 2.9), a2); mira.lerp(V3(0.38, 0.5, -0.3), a2);
        ojo.lerp(V3(0.5, 2.6, 1.35), a3); mira.lerp(V3(0.42, 0.45, -0.75), a3);
        Hh.cam.position.copy(ojo); Hh.cam.lookAt(mira); Hh.cam.updateMatrixWorld();
        const pc = pant(V3(-0.85, 0.5, 0), Hh.cam), pg = pant(V3(0.42, 1.45, 0), Hh.cam);
        ver(R_.chico, t, ini('herida') + 0.3, w('herida_1', 'pero'), clamp(pc[0], -0.32, 0.32), clamp(pc[1] + 0.12, -0.3, 0.75));
        ver(R_.cierra, t, w('herida_0', 'encierra') + 0.4, w('herida_1', 'pero'), clamp(pc[0], -0.32, 0.32), clamp(pc[1] - 0.3, -0.4, 0.5));
        ver(R_.grueso, t, ini('herida') + 0.6, w('herida_1', 'hongos') - 0.1, clamp(pg[0], -0.32, 0.32), clamp(pg[1] + 0.1, -0.3, 0.75));
        ver(R_.noCierra, t, w('herida_1', 'no'), w('herida_1', 'hongos') - 0.1, 0, -0.3);
        ver(R_.hongos, t, w('herida_1', 'hongos'), w('herida_1', 'pudren') - 0.1, 0, 0.62);
        ver(R_.pudre, t, w('herida_1', 'pudren'), ter('herida') + 0.25, 0, 0.62);
        acab.pintar(Hh.esc, Hh.cam, cuadro, 2.5, 9); return;
      }
      // ================================================= 5. REBROTE (cámara rápida)
      if (t < ter('rebrote') + 0.25) {
        const t0 = w('rebrote_0', 'rebrota') - 0.1, t1 = w('rebrote_0', 'alto') + 0.3;
        const gB = salida(tramo(t, t0, t1));
        const lapso = tramo(t, t0, t1), ang = lapso * 6.283 * 3;
        if (lapso > 0 && lapso < 1) {
          calle.sol.position.copy(ojoT(Math.cos(ang) * 16, 6 + Math.abs(Math.sin(ang)) * 12, Math.sin(ang) * 8));
          calle.sol.intensity = 2.7 * (0.45 + 0.55 * Math.abs(Math.cos(ang * 0.5)));
        }
        const viento = 3.0 * suave(tramo(t, w('rebrote_1', 'el') - 0.2, w('rebrote_1', 'peligroso')));
        const roto = { i: rotoI, e: t - (w('rebrote_1', 'peligroso') + 0.1) };
        A.pose({ corte: PELON, brotes: gB, viento, t, roto, aviso: A.brazos.map((b, k) => k === brazoCam ? 0.85 * (tramo(t, w('rebrote_0', 'mal') - 0.1, w('rebrote_0', 'mal') + 0.1) * (1 - tramo(t, w('rebrote_0', 'que') + 0.1, w('rebrote_0', 'que') + 0.3))) : 0) });
        poseOtros({ corte: PELON, brotes: gB * 0.9, viento, t }, t);
        const Ck = A.brazos[brazoCam].C.clone().applyMatrix4(A.grupo.matrixWorld);
        const z1 = suave(tramo(t, w('rebrote_0', 'mal') - 0.35, w('rebrote_0', 'mal') + 0.1)), z2 = suave(tramo(t, w('rebrote_0', 'que') - 0.1, w('rebrote_0', 'alto')));
        let ojo = ojoT(-2.2, 2.0, 7.4), mira = ojoT(0.1, 3.3, 0);
        ojo.lerp(Ck.clone().add(V3(-0.5, 0.05, 1.5)), z1 * (1 - z2)); mira.lerp(Ck.clone().add(V3(0, 0.25, 0)), z1 * (1 - z2));
        ojo.lerp(ojoT(-3.0, 1.8, 11.5), z2); mira.lerp(ojoT(0.2, 3.6, 0), z2);
        const sac = viento * 0.012; ojo.add(V3(ruido1(t * 3, 5) * sac, ruido1(t * 3, 6) * sac, 0));
        camC(ojo, mira);
        ver(R_.meses, t, ini('rebrote') + 0.05, w('rebrote_0', 'muchas') + 0.4, 0, 0.78);
        ver(R_.debiles, t, w('rebrote_0', 'muchas'), w('rebrote_0', 'mal') - 0.3, 0, 0.6);
        ver(R_.pegadas, t, w('rebrote_0', 'mal'), w('rebrote_0', 'que') + 0.1, 0, 0.62);
        ver(R_.alto, t, w('rebrote_0', 'crecen'), fin('rebrote_0') + 0.25, 0, 0.62);
        ver(R_.peligro, t, w('rebrote_1', 'peligroso'), ter('rebrote') + 0.25, 0, 0.62);
        acab.pintar(calle.esc, calle.cam, cuadro, 6, 24); return;
      }
      // ================================================= 6. HAMBRE (reservas y años)
      if (t < ter('hambre') + 0.25) {
        const y0 = w('hambre_1', 'ano') - 0.05, y1 = w('hambre_1', 'anos') + 0.15, nA = 10, per = (y1 - y0) / nA;
        let gB = 0, ano = 0, aviso = [0, 0, 0, 0];
        if (t >= y0 && t < y1) { const k = Math.floor((t - y0) / per), f = (t - y0) / per - k; ano = k + 1; gB = 0.75 * salida(tramo(f, 0, 0.8)); if (f > 0.8) { gB = 0; aviso = [1, 1, 1, 1]; } }
        else if (t >= y1) { ano = 10; gB = 0.55 * salida(tramo(t, y1, y1 + 0.35)); }
        const seco = suave(tramo(t, w('hambre_1', 'enferma') - 0.1, fin('hambre_1')));
        A.pose({ corte: PELON, brotes: gB, secos: seco, seco, hongos: seco, t, aviso, viento: 0.6 });
        poseOtros({ corte: PELON, brotes: t > y0 ? gB : 0, t }, t);
        const ray = tramo(t, ini('hambre'), ini('hambre') + 0.3) * (1 - tramo(t, fin('hambre_0'), fin('hambre_0') + 0.3));
        rayos.forEach((r, k) => { r.visible = ray > 0.01; r.material.opacity = 0.45 * ray; const p = T.clone().add(r.userData.p); const top = p.clone().add(V3(-4, 14, 2)); const bot = p.clone().add(V3(0, 4.2 + (k % 3) * 0.6, 0)); r.position.addVectors(top, bot).multiplyScalar(0.5); r.scale.set(1, top.distanceTo(bot), 1); r.quaternion.setFromUnitVectors(V3(0, 1, 0), V3().subVectors(top, bot).normalize()); });
        const u = suave(tramo(t, ini('hambre'), ter('hambre')));
        camC(ojoT(lerp(-3.4, -2.8, u), lerp(2.2, 1.8, u), lerp(12.8, 11.2, u)), ojoT(0.2, lerp(3.6, 3.0, u), 0));
        D.pictos.userData.dib('p' + (t > w('hambre_0', 'hojas') ? 1 : 0), t > w('hambre_0', 'hojas') ? 1 : 0);
        ver(D.pictos, t, ini('hambre') + 0.05, fin('hambre_0') + 0.25, 0, 0.42);
        const nivel = t < y0 ? 1 : t < y1 ? 1 - 0.085 * ((t - y0) / per) : lerp(0.15, 0, seco);
        D.bateria.userData.dib(`${ano}_${Math.round(nivel * 50)}`, nivel, ano ? `AÑO ${ano}` : '');
        ver(D.bateria, t, y0, w('hambre_1', 'enferma') + 0.15, 0, 0.56);
        ver(R_.muere, t, w('hambre_1', 'enferma'), ter('hambre') + 0.25, 0, 0.6);
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 26); return;
      }
      // ================================================= 7. CABLES (poda selectiva vs pelón)
      const tComp = w('cables_1', 'pero') - 0.1;
      if (t < tComp) {
        const brillo = suave(tramo(t, w('cables_0', 'hay'), w('cables_0', 'cables'))) * (1 - suave(tramo(t, w('cables_0', 'quitarlas') + 0.3, tComp)));
        calle.cableM.emissive.setRGB(1.0 * brillo * (0.7 + 0.3 * Math.sin(t * 9)), 0.75 * brillo, 0.1 * brillo);
        const marca = {}; const mI = suave(tramo(t, w('cables_0', 'ramas'), w('cables_0', 'tocan')));
        if (mI > 0) cablesA.forEach(i => marca[i] = mI);
        const quitar = {}; cablesA.forEach((i, j) => quitar[i] = t - (w('cables_0', 'quitarlas') + j * 0.25));
        A.pose({ corte: null, abre: 1, marca, quitar, t, viento: 0.5 });
        poseOtros({ corte: null, abre: 1, t }, t);
        const u = suave(tramo(t, ini('cables'), w('cables_0', 'hay')));
        camC(V3(lerp(-9.5, -8.6, u), lerp(2.2, 3.4, u), lerp(1.5, -1.0, u)), V3(lerp(0.2, -1.4, u), lerp(4.2, 5.8, u), -7.6), 56);
        ver(R_.aguanta, t, w('cables_0', 'majagua'), w('cables_0', 'hay') - 0.1, 0, 0.6);
        ver(R_.tocan, t, w('cables_0', 'ramas'), w('cables_0', 'esas') - 0.05, 0, 0.62);
        ver(R_.esas, t, w('cables_0', 'esas'), tComp, 0, 0.66);
        D.pct.userData.dib('c' + Math.round(pctCables * 100 * tramo(t, w('cables_0', 'quitarlas'), w('cables_0', 'quitarlas') + 0.7)), pctCables * tramo(t, w('cables_0', 'quitarlas'), w('cables_0', 'quitarlas') + 0.7), 'SE QUITA', 0.3);
        ver(D.pct, t, w('cables_0', 'quitarlas'), tComp, 0, -0.22);
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 26); return;
      }
      if (t < ter('cables') + 0.25) {
        const quitar = {}; cablesA.forEach(i => quitar[i] = 99);
        A.pose({ corte: null, abre: 1, quitar, t, viento: 0.5 }); B.pose({ corte: PELON, t }); C.pose({ corte: PELON, t }); E.pose({ corte: PELON, t });
        const p = suave(tramo(t, w('cables_1', 'esas') + 0.2, w('cables_1', 'otra') + 0.2));
        const ojo = V3(10.0, lerp(2.6, 2.3, p), lerp(-6.0, -18.0, p));
        const mira = V3(1.1, lerp(4.0, 3.3, p), lerp(-7, -19, p));
        camC(ojo, mira, 60);
        ver(R_.bienCables, t, w('cables_1', 'quitar'), w('cables_1', 'otra') - 0.15, 0, 0.62);
        ver(R_.pelon, t, w('cables_1', 'dejarlo') - 0.15, ter('cables') + 0.25, 0, 0.62);
        D.pct.userData.dib('p' + Math.round((p > 0.5 ? 1 : pctCables) * 100), p > 0.5 ? 1 : pctCables, 'SE QUITA', 0.3);
        ver(D.pct, t, tComp, ter('cables') + 0.25, 0, -0.22);
        acab.pintar(calle.esc, calle.cam, cuadro, 6, 30); return;
      }
      // ================================================= 8. SOMBRA y calor
      const tCanon = w('sombra_0', 'aqui') - 0.05;
      if (t < tCanon) {
        const quitar = {}; cablesA.forEach(i => quitar[i] = 99);
        A.pose({ corte: null, abre: 1, quitar, t, viento: 0.4 }); B.pose({ corte: PELON, t }); C.pose({ corte: PELON, t }); E.pose({ corte: null, abre: 1, t });
        calle.esc.background = calle.cielos.calor;
        calle.sol.position.set(-5, 26, -11); calle.sol.target.position.set(1, 0, -13); calle.sol.intensity = 3.1; calle.sol.color.set(0xfff3dc);
        const tDonde = w('sombra_0', 'donde') - 0.1;
        const cal = tramo(t, tDonde, w('sombra_0', 'grados'));
        const grados = t < w('sombra_0', '2') ? 0 : t < w('sombra_0', '5') ? 2 : 2 + Math.min(3, Math.floor(1 + (t - w('sombra_0', '5')) / 0.12));
        let c;
        if (t < tDonde) {
          const u = suave(tramo(t, ini('sombra'), tDonde));
          c = camC(V3(lerp(8.0, 7.2, u), lerp(9.5, 8.0, u), lerp(1.5, 0.0, u)), V3(1.6, 0.6, -8.2), 54);
          manchaFresca.material.opacity = 0.22 * tramo(t, ini('sombra') + 0.4, ini('sombra') + 1.0);
          ver(R_.sombra, t, ini('sombra') + 0.1, tDonde, 0, 0.66);
          const pA = pant(V3(4.0, 1.0, -6.5), c);
          D.termo[0].userData.dib('a', 0.3, 'SOMBRA', '#3f8fd8'); ver(D.termo[0], t, ini('sombra') + 0.5, tDonde, -0.55, -0.12);
        } else {
          const u = suave(tramo(t, tDonde, tCanon));
          c = camC(V3(lerp(8.6, 7.8, u), lerp(5.4, 4.4, u), lerp(-11.0, -12.5, u)), V3(1.4, 1.6, -19.5), 54);
          manchaCalor.material.opacity = 0.34 * cal * (0.85 + 0.15 * Math.sin(t * 6));
          const pB = pant(V3(4.2, 1.2, -18.5), c);
          D.termo[1].userData.dib('b' + grados, 0.3 + grados * 0.13, grados ? `+${grados}°` : 'SOL', '#e2402e'); ver(D.termo[1], t, tDonde + 0.1, tCanon, 0.55, -0.12);
          ver(R_.calor, t, w('sombra_0', '2') - 0.05, tCanon, 0, 0.64);
        }
        acab.pintar(calle.esc, calle.cam, cuadro, 12, 40); return;
      }
      if (t < ter('sombra') + 0.25) {
        const u = suave(tramo(t, tCanon, ter('sombra') + 0.5));
        valle.cam.position.set(lerp(-180, -120, u), lerp(70, 55, u), lerp(-40, 10, u)); valle.cam.lookAt(lerp(60, 40, u), lerp(5, 0, u), lerp(-20, -5, u));
        valle.sol.color.set(0xffd9a8); valle.esc.background.set(0xf2dcc0); valle.esc.fog.color.set(0xf0dcc4);
        ver(R_.canon, t, tCanon + 0.05, ter('sombra') + 0.25, 0, 0.62);
        acab.pintar(valle.esc, valle.cam, cuadro, 25, 160);
        valle.sol.color.set(0xfff0d8); valle.esc.background.set(0xcfe0ea); valle.esc.fog.color.set(0xd9e2e4); return;
      }
      // ================================================= 9. LEY
      const t30 = w('ley_0', 'quitarle') - 0.1, tSel = w('ley_1', 'se') - 0.15, tCalleM = w('ley_1', 'por') - 0.1;
      if (t < t30 || (t >= tSel && t < tCalleM)) {
        const L = ley;
        const u = suave(tramo(t, t < t30 ? ini('ley') : tSel, t < t30 ? t30 : tCalleM));
        if (t < t30) { L.cam.position.set(lerp(0.2, 0, u), lerp(4.6, 3.6, u), lerp(2.6, 1.9, u)); L.cam.lookAt(0, 0, lerp(-0.2, -0.3, u)); }
        else { L.cam.position.set(0.1, lerp(3.4, 3.8, u), lerp(1.8, 2.3, u)); L.cam.lookAt(0, 0, 0.2); }
        golpe(L.s1, t, w('ley_1', 'permiso') + 0.15, -0.35, 0.55, 0.12);
        golpe(L.s2, t, w('ley_1', 'dictamen') + 0.2, 0.25, 1.05, -0.1);
        if (t < tSel) { L.s1.g.visible = L.s2.g.visible = L.s1.marca.visible = L.s2.marca.visible = false; }
        ver(R_.permiso, t, w('ley_1', 'permiso'), w('ley_1', 'multa') - 0.1, 0, 0.7);
        ver(R_.multa, t, w('ley_1', 'multa'), tCalleM, 0, 0.62);
        acab.pintar(L.esc, L.cam, cuadro, 3, 10); return;
      }
      if (t < tSel) {
        const subir = tramo(t, w('ley_0', 'quitarle'), w('ley_0', '30') + 0.25) * 0.3 + tramo(t, w('ley_0', 'es', 1) - 0.1, w('ley_0', 'excesiva') + 0.2) * 0.17;
        A.pose({ corte: null, abre: 1, tinte: subir, t, viento: 0.4 }); poseOtros({ corte: PELON, t }, t);
        const u = suave(tramo(t, t30, tSel));
        camC(ojoT(lerp(-3.0, -2.7, u), lerp(2.0, 1.8, u), lerp(15.5, 14.2, u)), ojoT(0.0, 4.6, 0), 56);
        D.pct.userData.dib('l' + Math.round(subir * 100), subir, 'FOLLAJE QUITADO', 0.3);
        ver(D.pct, t, t30, tSel, 0, 0.62);
        ver(R_.excesiva, t, w('ley_0', 'poda') - 0.05, tSel, 0, -0.08, { sello: 1, giro: -0.05 });
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 26); return;
      }
      if (t < ter('ley') + 0.25) {
        for (const X of [A, B, C, E]) X.pose({ corte: PELON, t });
        const u = suave(tramo(t, tCalleM, ter('ley') + 0.3));
        camC(V3(lerp(5.0, 5.4, u), lerp(1.4, 1.7, u), lerp(1.0, 2.2, u)), V3(-0.5, 2.8, -20), 60);
        [A, B].forEach((X, k) => {
          const p = pant(X.grupo.position.clone().add(V3(0, 2.5, 0)), calle.cam);
          ver(R_.etiquetas[k], t, w('ley_1', 'cada') + k * 0.2, ter('ley') + 0.25, clamp(p[0], -0.58, 0.58), p[1] + 0.04, { esc: 1.05 - k * 0.2 });
        });
        ver(R_.porArbol, t, w('ley_1', 'por'), w('ley_1', 'eso') - 0.05, 0, 0.7);
        ver(R_.gobierno, t, w('ley_1', 'tambien') - 0.1, ter('ley') + 0.25, 0, 0.58, { sello: 1, giro: -0.05 });
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 40); return;
      }
      // ================================================= 10. BIEN HECHO
      const tMal = w('bien_0', 'estoy', 1) - 0.1, tBien = w('bien_0', 'hay') - 0.1;
      if (t >= tMal && t < tBien) {
        A.pose({ corte: null, abre: 1, t }); B.pose({ corte: PELON, t }); C.pose({ corte: PELON, t }); E.pose({ corte: PELON, t });
        const u = suave(tramo(t, tMal, tBien));
        camC(V3(lerp(7.4, 7.0, u), 2.0, lerp(-14.0, -14.8, u)), V3(1.1, 3.2, -19));
        ver(R_.podarMal, t, tMal + 0.1, tBien, 0, 0.62);
        acab.pintar(calle.esc, calle.cam, cuadro, 6, 26); return;
      }
      if (t < ter('bien') + 0.25) {
        const quitar = {}; cablesA.forEach(i => quitar[i] = 99);
        const marca = {}; bajasA.forEach((i, j) => { const tq = w('bien_0', 'quitar') + 0.35 + j * 0.45; quitar[i] = t - tq; marca[i] = -suave(tramo(t, tq - 0.6, tq - 0.2)); });
        A.pose({ corte: null, abre: 1, quitar, marca, t, viento: 0.4 }); poseOtros({ corte: PELON, t }, t);
        podador.g.visible = true;
        podador.pg.position.copy(podador.mano).addScaledVector(podador.dir, Math.sin(t * 13) * 0.05 * (t > tBien ? 1 : 0.3));
        const u = suave(tramo(t, t < tMal ? ini('bien') : tBien, t < tMal ? tMal : w('bien_0', 'alguien')));
        let ojo, mira;
        if (t < tMal) { ojo = ojoT(lerp(-3.0, -2.6, u), lerp(2.2, 2.0, u), lerp(15.5, 14.5, u)); mira = ojoT(0.0, 4.0, 0); }
        else { const s = suave(tramo(t, w('bien_0', 'alguien') - 0.3, ter('bien'))); ojo = ojoT(lerp(-2.9, -2.6, u), 2.1, lerp(14.8, 14.0, u)).lerp(podador.cabeza.clone().add(V3(-2.2, 0.6, 6.0)), s); mira = ojoT(0.0, 4.0, 0).lerp(podador.cabeza.clone().add(V3(0.2, 0.9, 0)), s); }
        camC(ojo, mira, 56);
        ver(R_.podaSi, t, w('bien_0', 'poda') - 0.1, tMal, 0, 0.62);
        ver(R_.necesario, t, w('bien_0', 'necesario') - 0.3, w('bien_0', 'alguien') - 0.05, 0, 0.64);
        ver(R_.sepa, t, w('bien_0', 'alguien') - 0.05, ter('bien') + 0.25, 0, 0.64);
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 26); return;
      }
      // ================================================= 11. CIERRE (atardecer, todas floreadas)
      {
        for (const X of [A, B, C, E]) X.pose({ corte: null, abre: 1, t, viento: 0.5 });
        calle.esc.background = calle.cielos.tarde; calle.esc.fog.color.set(0xf0c8a0);
        calle.sol.position.copy(ojoT(-18, 6, -14)); calle.sol.intensity = 2.6; calle.sol.color.set(0xffb070); calle.hemi.color.set(0xffd6b0); calle.hemi.intensity = 0.85;
        const u = suave(tramo(t, ini('cierre'), DUR));
        camC(V3(lerp(8.0, 10.2, u), lerp(9.0, 12.5, u), lerp(2.0, 7.0, u)), V3(1.1, lerp(4.8, 3.8, u), lerp(-9, -13, u)), 56);
        ver(R_.opinas, t, ini('cierre'), w('cierre_0', 'los') - 0.05, 0, 0.62);
        ver(R_.otroAno, t, w('cierre_0', 'los'), w('cierre_0', 'te') - 0.05, 0, 0.62);
        ver(R_.comenta, t, w('cierre_0', 'te'), DUR + 1, 0, 0.62);
        acab.pintar(calle.esc, calle.cam, cuadro, 9, 34);
      }
    },
  };
}
