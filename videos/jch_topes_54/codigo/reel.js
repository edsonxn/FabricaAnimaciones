// REEL completo (vertical, ~98 s) «Más de 50 topes en la 54: lo que nos cuestan» (3-dic-2026).
// Acabado prueba 1 de jch_poda_arboles (arcilla al óleo suave). Tiempos de cada palabra: tiempos.json (codigo/tiempos.py).
// Escenas: valle real con la 54 y los topes (conteo a palitos) → serrucho (frenas, brincas, aceleras + gráfica) →
// desgaste en rayos X (tablero) → gasolina (probeta + monedas) → tiempo (reloj, tráfico, tambos) → ambulancia (mapa al
// hospital, cronómetro y monitor) → la norma (escritorio + checklist en el tope; topes sin pintar y a su modo + perfiles) →
// solución (paso peatonal elevado en la escuela, cojines que deja pasar a la ambulancia) → petición art. 8 a la SICT (la
// hoja se escribe, firmas que se suman + báscula) → cierre al atardecer («comenta yo firmo»).
// La física de la suspensión corre en paso() (Viaje + Suspension de mundo.js); tiempo() frena el reloj en el golpe del tope.
import * as THREE from 'three';
import { Acabado } from './estilos.js';
import { V3, azar, suave, salida, tramo, lerp, clamp, ruido1 } from './comun.js';
import { arcillaFab, lienzo, texFranjas, crearValle, crearCarretera, crearCarro, crearAmbulancia, Suspension } from './mundo.js';

const TI = window.TIEMPOS;
export const DUR = TI.dur;
const ES = TI.escenas;
const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
function w(k, pal, n = 0) {
  const f = TI.frases[k]; let c = 0;
  for (const [p, s] of f.palabras) if (norm(p) === norm(pal)) { if (c === n) return s; c++; }
  console.error('palabra no encontrada', k, pal); return f.t0;
}
const fin = k => TI.frases[k].t1;
const ini = k => ES[k][0], ter = k => ES[k][1];

// cámara lenta en el golpe del tope mal hecho (desgaste): s = tiempo de la simulación
const MA = w('desgaste_0', 'golpea') - 0.3, MB = ter('desgaste') + 0.25, MK = 0.33;
export const tiempo = t => (t < MA || t >= MB) ? t : MA + (t - MA) * MK;
const DT = 1 / 120;

// ---------------------------------------------------------------- rótulos (capa nítida encima de la pintura)
const FUENTE = t => `${t}px "Luckiest Guy", "Segoe UI Symbol", sans-serif`;
const hexRGB = h => { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
const mezcla = (a, b, f) => { const A = hexRGB(a), B = hexRGB(b); return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * f)).join(',')})`; };
const hash = tx => { let h = 2166136261; for (const c of tx) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; };
const azarT = sem => () => ((sem = Math.imul(sem ^ (sem >>> 15), 2246822507) + 0x9e3779b9 >>> 0) / 4294967296);
const ESPACIO = (tam, esp) => `${Math.round(tam * (esp ? 0.22 : 0.025))}px`;
function anchoTexto(g, l) { g.font = FUENTE(l.tam); g.letterSpacing = ESPACIO(l.tam, l.esp); return g.measureText(l.txt).width; }
function letraArcilla(g, tx, x, y, tam, color, borde, esp) {
  g.save();
  g.font = FUENTE(tam); g.letterSpacing = ESPACIO(tam, esp); g.textAlign = 'center'; g.textBaseline = 'top'; g.lineJoin = 'round'; g.miterLimit = 2;
  const D = Math.max(3, Math.round(tam * 0.09)), lw = tam * 0.16, fondo = mezcla(borde, '#000000', 0.35);
  g.shadowColor = 'rgba(30,14,6,0.55)'; g.shadowBlur = tam * 0.2; g.shadowOffsetY = tam * 0.12;
  g.lineWidth = lw; g.strokeStyle = fondo; g.fillStyle = fondo; g.strokeText(tx, x, y + D); g.fillText(tx, x, y + D);
  g.shadowColor = 'transparent';
  for (let d = D; d >= 1; d--) { g.strokeStyle = d > D * 0.45 ? fondo : borde; g.strokeText(tx, x, y + d); }
  g.strokeStyle = borde; g.strokeText(tx, x, y);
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
// panel de plastilina café (fondo de los gráficos)
function panel(g, x, y, w, h, r = 40) {
  g.save(); g.shadowColor = 'rgba(20,10,4,0.5)'; g.shadowBlur = 30; g.shadowOffsetY = 14;
  g.fillStyle = '#2e1a10'; rRect(g, x, y, w, h, r); g.fill(); g.restore();
  g.fillStyle = '#5a3a26'; rRect(g, x, y, w, h - 14, r); g.fill();
  g.fillStyle = 'rgba(255,240,220,0.10)'; rRect(g, x + 14, y + 10, w - 28, (h - 14) * 0.38, r - 10); g.fill();
}
// trazo de plastilina (rollito) entre puntos
function rollito(g, pts, ancho, color) {
  g.save(); g.lineCap = g.lineJoin = 'round';
  g.strokeStyle = '#2e1a10'; g.lineWidth = ancho + 10; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y + 4) : g.moveTo(x, y + 4)); g.stroke();
  g.strokeStyle = color; g.lineWidth = ancho; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke();
  g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = ancho * 0.3; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y - ancho * 0.22) : g.moveTo(x, y - ancho * 0.22)); g.stroke();
  g.restore();
}
const miles = n => Math.round(n).toLocaleString('en-US');

export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const acab = new Acabado(renderer, W, H, 1);
  const arcilla = arcillaFab();
  const ASP = W / H;
  const capas = [];
  const malla = (tex, cw, ch, ancho) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false }));
    m.userData.base = [ancho, ancho * ch / cw * ASP]; m.frustumCulled = false; m.visible = false; acab.escT.add(m); capas.push(m); return m;
  };
  const PXS = 0.95;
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
        g.fillStyle = o.chipC ? mezcla(o.chipC, '#000000', 0.45) : '#2e1a10'; rRect(g, 30, 24, cw - 60, ch - 48, 44); g.fill(); g.restore();
        g.fillStyle = o.chipC || '#5a3a26'; rRect(g, 30, 24, cw - 60, ch - 60, 44); g.fill();
        g.fillStyle = 'rgba(255,240,220,0.10)'; rRect(g, 44, 34, cw - 88, (ch - 60) * 0.42, 34); g.fill();
      }
      dibTexto(g, cw, lineas, arriba, o);
    });
    const ancho = Math.min(1.86, cw * PXS / 540) * (o.k || 1);
    return malla(tex, cw, ch, ancho);
  };
  const din = (cw, ch, ancho, fn) => {
    const tex = lienzo(cw, ch, () => {}); const c = tex.userData.canvas, g = c.getContext('2d');
    const m = malla(tex, cw, ch, ancho); let clave = null;
    m.userData.dib = (k, ...a) => { if (k === clave) return; clave = k; g.clearRect(0, 0, cw, ch); fn(g, cw, ch, ...a); tex.needsUpdate = true; };
    return m;
  };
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
  const ZESC = -470;
  const ca = crearCarretera(arcilla, { huecos: [[1, ZESC + 13, ZESC - 13], [-1, -228, -266]] }); ca.cam.aspect = ASP; ca.cam.updateProjectionMatrix();

  // ---- reductores de la carretera (z en m; el carro avanza hacia -z)
  const ZT = [-40, -85, -130, -175, -220, -265, -310, -355, -400];
  // cada tope «a su modo» (Edson, 3-dic): unos pintados, otros grises, de alturas distintas (factor sobre el perfil base)
  const ALT = { [-40]: 1.0, [-85]: 1.3, [-130]: 1.15, [-175]: 0.85, [-220]: 1.4, [-265]: 1.0, [-310]: 1.5, [-355]: 0.8, [-400]: 1.25 };
  const GRIS = [-85, -130, -220, -310, -400];
  const red = {}; ZT.forEach(z => { red[z] = ca.ponerReductor(z, GRIS.includes(z) ? 'gris' : 'tope'); });
  const cojines = [-40, -85, -130].map(z => ca.ponerReductor(z, 'cojin'));
  const grisEsc = ca.ponerReductor(ZESC, 'gris'), meseta = ca.ponerReductor(ZESC, 'meseta');
  // el tope gris de -130 se pinta en la escena de la norma (capa con franjas que crece de lado a lado)
  const pintado = new THREE.Mesh(red[-130].mesh.geometry, arcilla(0xffffff, { map: (() => { const t = texFranjas(); t.repeat.set(1.5, 1); return t; })(), huella: 0.3 }));
  pintado.position.set(0, 0.004, -130); pintado.receiveShadow = true; ca.esc.add(pintado);
  // señales de la norma (junto al tope de -130) y de la escuela
  const senLey = [ca.senal(-124.5, 'SP41', 1), ca.senal(-124.5, 'SR9', -1)];
  const senEsc = [ca.senal(ZESC + 5, 'ESC', 1), ca.senal(ZESC + 8.5, 'SP41', 1)];
  ca.escuela(ZESC, 1);
  const ninos = [0xf2c21b, 0x3f8fd8, 0xe86a9a, 0x6cbf4a].map(c => ca.nino(c));
  // tambos de 200 L que se apilan en el lote vacío (miles de litros al mes)
  const NTAMB = 38;
  const tambos = (() => {
    const g = new THREE.CylinderGeometry(0.29, 0.29, 0.88, 18); g.translate(0, 0.44, 0);
    const im = new THREE.InstancedMesh(g, arcilla(0xffffff, { sheen: 0.7 }), NTAMB); im.castShadow = im.receiveShadow = true; im.frustumCulled = false;
    const cols = [0x2f6db0, 0xd0452a, 0x2f6db0, 0x3a8a4a]; const c = new THREE.Color(), pos = [];
    let k = 0;
    for (let piso = 0; piso < 4 && k < NTAMB; piso++) for (let i = 0; i < 4 - piso && k < NTAMB; i++) for (let j = 0; j < 4 - piso && k < NTAMB; j++) {
      pos.push(V3(-9.2 - i * 0.62 - piso * 0.31, piso * 0.88, -238 - j * 0.62 - piso * 0.31)); im.setColorAt(k, c.setHex(cols[k % 4])); k++;
    }
    for (let j = 0; k < NTAMB; j++, k++) { pos.push(V3(-12.2 - (j % 4) * 0.62, 0, -244 - Math.floor(j / 4) * 0.62)); im.setColorAt(k, c.setHex(cols[k % 4])); }
    ca.esc.add(im); return { im, pos };
  })();
  // gotas de gasolina que salen del escape en cada tope
  const gotas = Array.from({ length: 6 }, () => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.3, 16, 12), arcilla(0xf0a020, { emis: 0x502800, sheen: 0.9, rug: 0.3 })); m.scale.set(1, 1.35, 1); m.visible = false; ca.esc.add(m); return m; });

  // ---- vehículos
  const carro = crearCarro(arcilla, 0xd8452e); ca.esc.add(carro.g);
  const amb = crearAmbulancia(arcilla); ca.esc.add(amb.g);
  const COLF = [0x3f6fb0, 0xf2ece1, 0x6a6a72, 0xd8a03a, 0x2f8a6a, 0xb83a3a, 0xe8e0d0, 0x445566, 0x9a6ad8, 0xd86a3a, 0x3a3a40, 0xc8c8c0, 0x5a8ad0, 0xe0b080];
  const flota = COLF.map(c => crearCarro(arcilla, c)); flota.forEach(f => { ca.esc.add(f.g); f.g.visible = false; });

  // estado de los reductores en función del tiempo de simulación s (hundir, pintar, cojines, meseta)
  const tHund = w('solucion_1', 'demas') - 0.1, tCoj = w('solucion_1', 'reductores'), tBien = w('solucion_0', 'bien') - 0.1;
  const tAmar = w('ley_0', 'amarillo') - 0.1, tSen = w('ley_0', 'senales') - 0.1;
  const fijarH = (o, f, alt = 1) => { o.h = f * alt; o.mesh.visible = f > 0.003; o.mesh.scale.y = Math.max(f * alt, 0.001); o.mesh.position.y = -(1 - f) * 0.1; };
  ZT.forEach(z => fijarH(red[z], 1, ALT[z]));
  const estadoRed = s => {
    [-40, -85, -130].forEach((z, k) => fijarH(red[z], 1 - suave(tramo(s, tHund + k * 0.22, tHund + k * 0.22 + 0.55)), ALT[z]));
    cojines.forEach((o, k) => fijarH(o, salida(tramo(s, tCoj + k * 0.2, tCoj + k * 0.2 + 0.45))));
    fijarH(grisEsc, 1 - suave(tramo(s, tBien, tBien + 0.45))); fijarH(meseta, salida(tramo(s, tBien + 0.25, tBien + 0.8)));
    const p = salida(tramo(s, tAmar, tAmar + 0.55));
    pintado.visible = p > 0.01 && red[-130].h > 0.01; pintado.scale.set(Math.max(p, 0.001), red[-130].mesh.scale.y, 1); pintado.position.y = red[-130].mesh.position.y + 0.004;
  };

  // ---------------------------------------------------------------- manejo: física en paso()
  class Viaje {
    constructor(veh, o) {
      Object.assign(this, { veh, x: 1.8, dir: 1, vmax: 13.9, vmin: 1.4, frena: 6.5, acel: 2.6, ignora: [], velT: null, v0: null, lider: null, exag: 1.6 }, o);
      this.susp = new Suspension(veh.EJE_D, veh.EJE_T, veh.VIA, o.f || 1.5, o.zeta || 0.3);
      this.hLl = [0, 0, 0, 0]; this.activo = false; this.ev = [];
    }
    get u() { return -this.dir * this.z; }
    reset() { this.z = this.z0; this.v = this.v0 ?? this.vmax; this.giro = 0; this.susp.fijar(); this.ev = []; this.freno = 0; this.calor = 0; this.inc = 0; this.hLl = [0, 0, 0, 0]; this.activo = true; }
    objetivo(s) {
      if (this.velT) return this.velT(s, this);
      let tg = this.vmax; const uF = this.u - this.veh.EJE_D + 0.4, uR = this.u - this.veh.EJE_T - 0.4;
      for (const r of ca.red) {
        if (r.h < 0.3 || this.ignora.includes(r) || Math.abs(r.mesh.position.x) > 0.01) continue;
        const ur = -this.dir * r.z;
        if (ur <= uF + 0.6 && ur >= uR - 0.6) tg = Math.min(tg, this.vmin);
        else if (ur > uF) tg = Math.min(tg, Math.sqrt(this.vmin ** 2 + 2 * this.frena * Math.max(0, ur - uF - 0.8)));
      }
      if (this.lider) tg = Math.min(tg, Math.sqrt(2 * this.frena * Math.max(0, this.lider.u - this.u - 7.5)));
      return tg;
    }
    paso(s, dt, conSusp = true) {
      const tg = this.objetivo(s), v0 = this.v;
      this.v = tg < this.v ? Math.max(tg, this.v - this.frena * 1.25 * dt) : Math.min(tg, this.v + this.acel * dt);
      const fr = this.v < v0 - 1e-5 ? 1 : 0, ac = this.v > v0 + 1e-5 ? 1 : 0;
      this.freno += (fr - this.freno) * Math.min(1, dt * 18);
      this.inc += ((ac ? 0.022 : 0) - fr * 0.04 - this.inc) * Math.min(1, dt * 6);
      this.calor = clamp(this.calor + (fr * 0.9 - 0.22) * dt, 0, 1);
      const uF0 = this.u - this.veh.EJE_D;
      this.z -= this.dir * this.v * dt; this.giro += this.v * dt;
      const uF1 = this.u - this.veh.EJE_D;
      for (const r of ca.red) { const ur = -this.dir * r.z; if (r.h > 0.3 && ur > uF0 && ur <= uF1 && Math.abs(r.mesh.position.x) < 0.01) this.ev.push({ t: s, r, v: this.v }); }
      if (conSusp) {
        this.veh.ruedas.forEach((rd, i) => { this.hLl[i] = ca.piso(this.x + rd.s * this.veh.VIA * this.dir, this.z + rd.zEje * this.dir); });
        this.susp.paso(this.hLl, dt);
      }
    }
    posar(t, extra = {}) {
      const e = this.susp.estado, k = this.exag;
      this.veh.g.visible = true;
      // pitch > 0 = la trompa sube (rotation.x); al frenar se clava un poco, al acelerar se sienta
      this.veh.pose({ x: this.x, z: this.z, giro: this.giro, hLl: this.hLl, heave: e.heave * k, pitch: e.pitch * k + this.inc, roll: e.roll * k, freno: this.freno, calor: this.calor, t, yaw: this.dir === 1 ? 0 : Math.PI, ...extra });
      this.veh.ruedas.forEach(r => { r.w.rotation.y = 0; });
    }
    pos(dy = 0) { return V3(this.x, dy, this.z); }
  }
  // ajusta z0 para que el eje delantero cruce zObj en el tiempo de simulación sObj
  // (secante sobre z0: si cruza tarde, arranca más adelante en su sentido de marcha)
  const sincronizar = (V, sObj, zObj) => {
    let prev = null, err = 99;
    for (let it = 0; it < 24; it++) {
      V.reset(); let s = V.t0, sc = null;
      const uObj = -V.dir * zObj, uF = () => V.u - V.veh.EJE_D;
      if (uF() >= uObj) { V.z0 += V.dir * 25; prev = null; continue; }
      while (s < V.t1 + 8 && sc === null) { estadoRed(s); const a = uF(); V.paso(s, DT, false); s += DT; if (a < uObj && uF() >= uObj) sc = s; }
      if (sc === null) { V.z0 -= V.dir * 25; prev = null; continue; }
      err = sc - sObj; if (Math.abs(err) < 0.01) break;
      let dz = -V.dir * err * Math.max(2, V.vmax * 0.6);
      if (prev && Math.abs(err - prev.err) > 1e-4) dz = -err * (V.z0 - prev.z0) / (err - prev.err);
      prev = { z0: V.z0, err }; V.z0 += clamp(dz, -40, 40);
    }
    if (Math.abs(err) > 0.05) console.error('sincronizar: no converge', zObj, err);
    V.activo = false; V.ev = [];
  };
  const S = tiempo;
  const viajes = [];
  // 2. serrucho: frena, brinca el tope de -40 en «brincas», acelera
  const P1 = new Viaje(carro, { t0: ini('serrucho') - 0.6, t1: ter('serrucho') + 0.25, z0: 30, frena: 7.5, vmin: 1.6 }); viajes.push(P1);
  // 3a. desgaste: frenada fuerte (balatas)
  const P2a = new Viaje(carro, { t0: ter('serrucho') + 0.25, t1: w('desgaste_0', 'y') + 0.05, z0: 36, frena: 8,
    velT: (s) => s < w('desgaste_0', 'frenada') - 0.05 ? 13.9 : 1.2 }); viajes.push(P2a);
  // 3b. desgaste: el tope mal hecho pasado rápido (golpe en «golpea», en cámara lenta)
  const tGol = S(w('desgaste_0', 'golpea') - 0.02);
  const P2b = new Viaje(carro, { t0: w('desgaste_0', 'y') + 0.05, t1: MB, z0: -95, frena: 7, f: 1.35, zeta: 0.22, exag: 1.9,
    velT: (s) => s < tGol + 0.35 ? 11 : s < tGol + 1.4 ? 0.5 : 0.5 }); viajes.push(P2b);
  // 4-5. gasolina y minutos: topes de -175 en adelante; el primero en «seis»
  const P3 = new Viaje(carro, { t0: MB, t1: fin('tiempo_0') + 0.35, z0: -140, frena: 7, vmin: 1.6, vmax: 12.5 }); viajes.push(P3);
  // 5b. tráfico: 14 carros en los dos carriles
  const tF0 = ini('tiempo') + (w('tiempo_1', 'pasan') - ini('tiempo')) - 0.45, tF1 = ter('tiempo') + 0.3;
  const flotaV = flota.map((f, k) => {
    const carril = k < 8 ? 1 : -1, i = carril === 1 ? k : k - 8;
    return new Viaje(f, { t0: tF0 - 3, t1: tF1, x: 1.8 * carril, dir: carril, z0: carril === 1 ? -150 - i * 21 : -420 + i * 26, frena: 6.5, vmin: 1.6, vmax: 12.5 });
  });
  flotaV.forEach((V, k) => { if (k % 8 !== 0) V.lider = flotaV[k - 1]; viajes.push(V); });
  // 6. ambulancia con paciente: topes de -40 en adelante, al atardecer
  const P6 = new Viaje(amb, { t0: ini('ambulancia') + (fin('ambulancia_0') - ini('ambulancia')) - 0.4, t1: ter('ambulancia') + 0.25, z0: 40, vmax: 19, vmin: 1.6, frena: 6, acel: 2.4, f: 1.25, zeta: 0.28 }); viajes.push(P6);
  // 9b. solución: la ambulancia pasa los cojines casi sin frenar (las llantas quedan a los lados del cojín)
  const P7 = new Viaje(amb, { t0: fin('solucion_0') + 0.1, t1: ter('solucion') + 0.25, z0: 10, vmax: 11, vmin: 9.5, frena: 3, acel: 2, f: 1.25, zeta: 0.28,
    ignora: cojines }); viajes.push(P7);
  // carros que esperan su turno (ninguno en P2a/P2b: el carro está solo)
  sincronizar(P1, w('serrucho_0', 'brincas') - 0.12, -40);
  sincronizar(P2b, tGol, -130);
  sincronizar(P3, w('gasolina_0', 'seis') - 0.15, -175);
  sincronizar(P6, w('ambulancia_1', 'pierde') + 0.15, -40);
  sincronizar(P7, w('solucion_1', 'ambulancia') + 0.1, -85);
  estadoRed(0);

  // ================================================================ estudio: el escritorio de la norma y de la solicitud
  const mesa = (() => {
    const esc = new THREE.Scene(); esc.background = new THREE.Color(0xe9dcc6);
    const cam = new THREE.PerspectiveCamera(40, ASP, 0.05, 60);
    esc.add(new THREE.HemisphereLight(0xfff6ea, 0x8a6a52, 1.1));
    const sol = new THREE.DirectionalLight(0xffefd6, 2.2); sol.position.set(-2.5, 6, 3); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
    Object.assign(sol.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: 0.5, far: 20 }); sol.shadow.bias = -0.0005; esc.add(sol);
    const tabla = new THREE.Mesh(new THREE.BoxGeometry(10, 0.2, 10), arcilla(0x9b6b45, { huella: 0.6 })); tabla.position.y = -0.1; tabla.receiveShadow = true; esc.add(tabla);
    const SANS = (p, s = 600) => `${s} ${p}px "Segoe UI", sans-serif`;
    const texNorma = lienzo(1024, 1448, (g, w, h) => {
      g.fillStyle = '#fbf3e2'; g.fillRect(0, 0, w, h);
      g.fillStyle = '#5a3a22'; g.textAlign = 'center'; g.textBaseline = 'top';
      g.font = SANS(34, 700); g.fillStyle = '#8a6a4a'; g.fillText('NORMA OFICIAL MEXICANA', w / 2, 80);
      g.font = FUENTE(64); g.fillStyle = '#5a3a22'; g.fillText('NOM-034-SCT2/', w / 2, 140); g.fillText('SEDATU-2022', w / 2, 214);
      g.font = SANS(32); g.fillStyle = '#8a6a4a'; g.fillText('Señalización y dispositivos viales', w / 2, 310); g.fillText('para calles y carreteras · DOF 19-sep-2023', w / 2, 352);
      g.fillStyle = '#c9b79a'; g.fillRect(120, 420, w - 240, 6);
      g.textAlign = 'left'; g.fillStyle = '#5a3a22'; g.font = FUENTE(46); g.fillText('7.10 Reductores de velocidad', 120, 470);
      const arts = [['En carreteras:', 'solo en casos excepcionales'], ['Antes:', 'estudio de ingeniería de tránsito'], ['Señales:', 'SP-41 y SR-9'], ['Pintura:', 'marca amarilla y botones']];
      arts.forEach(([a, b], i) => { g.font = FUENTE(38); g.fillText(a, 120, 580 + i * 120); g.font = SANS(36); g.fillText(b, 120, 628 + i * 120); });
      g.fillStyle = '#d9c8aa'; for (let k = 0; k < 6; k++) g.fillRect(120, 1100 + k * 40, w - 240 - (k % 3) * 120, 14);
    });
    // PETICIÓN (art. 8 constitucional) al Centro SICT Zacatecas: texto que se escribe y firmas que se suman (garabatos, sin nombres)
    const PET = ['que se revise uno por uno cada tope', 'de la carretera federal 54, de El', 'Remolino a El Tule: estudio, permiso,', 'señales y pintura.'];
    const NPET = PET.join('').length, NFIR = 12;
    const garabato = (g, x, y, sem) => {
      const r = azarT(sem); g.save(); g.strokeStyle = r() < 0.5 ? '#23407a' : '#2a2a30'; g.lineWidth = 4; g.lineCap = g.lineJoin = 'round';
      g.beginPath(); let px = x, py = y; g.moveTo(px, py);
      for (let k = 0; k < 7; k++) { const nx = px + 28 + r() * 26, ny = y - 30 + r() * 44; g.bezierCurveTo(px + 10, py - 50 * r(), nx - 14, ny + 40 * r(), nx, ny); px = nx; py = ny; }
      g.stroke(); g.beginPath(); g.moveTo(x - 6, y + 14); g.lineTo(px + 10, y + 8 + r() * 8); g.stroke(); g.restore();
    };
    const texPet = lienzo(1024, 1448, () => {});
    const dibPet = (nCar, nFir) => {
      const g = texPet.userData.canvas.getContext('2d'), w = 1024, h = 1448;
      g.fillStyle = '#fbf3e2'; g.fillRect(0, 0, w, h);
      g.textAlign = 'center'; g.textBaseline = 'top'; g.fillStyle = '#5a3a22';
      g.font = FUENTE(76); g.fillText('PETICIÓN', w / 2, 70);
      g.font = SANS(30); g.fillStyle = '#8a6a4a'; g.fillText('Artículo 8 de la Constitución', w / 2, 168);
      g.fillStyle = '#c9b79a'; g.fillRect(120, 228, w - 240, 6);
      g.textAlign = 'left'; g.fillStyle = '#5a3a22'; g.font = FUENTE(40); g.fillText('Para:', 120, 262);
      g.font = SANS(34); g.fillText('Titular del Centro SICT Zacatecas', 250, 266);
      g.font = SANS(28); g.fillStyle = '#8a6a4a'; g.fillText('c.c.p. Ayuntamientos de Juchipila y de Apozol', 250, 312);
      g.fillStyle = '#5a3a22'; g.font = FUENTE(40); g.fillText('Pedimos, con respeto:', 120, 380);
      g.font = '500 42px "Segoe Print", "Comic Sans MS", cursive'; g.fillStyle = '#23407a';
      let resta = nCar; PET.forEach((l, i) => { if (resta <= 0) return; g.fillText(l.slice(0, resta), 120, 446 + i * 70); resta -= l.length; });
      g.fillStyle = '#5a3a22'; g.font = FUENTE(40); g.fillText('Firmas de los vecinos:', 120, 760);
      for (let k = 0; k < NFIR; k++) {
        const c = k % 2, f = Math.floor(k / 2), x = 120 + c * 420, y = 880 + f * 88;
        g.fillStyle = '#c9b79a'; g.fillRect(x, y + 22, 360, 4);
        if (k < nFir) garabato(g, x + 20, y, 1000 + k * 77);
      }
      texPet.needsUpdate = true;
    };
    // coordenadas de la hoja (2.1 × 2.97) desde píxeles de su textura
    const enHoja = (px, py) => [-1.05 + px / 1024 * 2.1, -1.485 + py / 1448 * 2.97];
    dibPet(0, 0);
    const hojaM = (tex) => [null, null, arcilla(0xffffff, { map: tex, huella: 0.12, rug: 0.8 }), null, null, null].map(m => m || arcilla(0xf3ead6));
    const hojaN = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.012, 2.97), hojaM(texNorma)); hojaN.receiveShadow = true; esc.add(hojaN);
    const hojaS = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.012, 2.97), hojaM(texPet)); hojaS.receiveShadow = true; esc.add(hojaS);
    // pluma
    const pluma = new THREE.Group(); esc.add(pluma);
    { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.3, 14), arcilla(0x23407a, { sheen: 0.8 })); c.position.y = 0.65; pluma.add(c);
      const p = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.16, 14), arcilla(0xc9c9c9)); p.rotation.x = Math.PI; p.position.y = -0.08; pluma.add(p);
      pluma.traverse(o => { if (o.isMesh) o.castShadow = true; }); pluma.rotation.set(0.5, 0, -0.55); }
    const sello = (txt, color) => {
      const g = new THREE.Group(); esc.add(g);
      const mango = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.09, 0.45, 14), arcilla(0x8a5a36)); mango.position.y = 0.42; g.add(mango);
      const bola = new THREE.Mesh(new THREE.SphereGeometry(0.12, 16, 12), arcilla(0x8a5a36)); bola.position.y = 0.7; g.add(bola);
      const base = new THREE.Mesh(new THREE.BoxGeometry(1.25, 0.12, 0.46), arcilla(0x6a3a26)); base.position.y = 0.14; g.add(base);
      const hule = new THREE.Mesh(new THREE.BoxGeometry(1.22, 0.06, 0.44), arcilla(color)); hule.position.y = 0.05; g.add(hule);
      g.traverse(o => { if (o.isMesh) o.castShadow = true; });
      const lineas = txt.split('|');
      const tex = lienzo(1280, 470, (c, w, h) => { const col = '#' + color.toString(16).padStart(6, '0'); c.strokeStyle = col; c.lineWidth = 22; rRect(c, 20, 20, w - 40, h - 40, 30); c.stroke(); c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
        const tam = lineas.length > 1 ? 118 : 150; c.font = FUENTE(tam); lineas.forEach((l, i) => c.fillText(l, w / 2, h / 2 + 8 + (i - (lineas.length - 1) / 2) * tam * 1.05)); });
      const marca = new THREE.Mesh(new THREE.PlaneGeometry(1.22, 0.45), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false }));
      marca.rotation.x = -Math.PI / 2; marca.visible = false; esc.add(marca);
      return { g, marca };
    };
    const sFed = sello('CARRETERA|FEDERAL', 0x2f6b3a), sExc = sello('SOLO CASOS|EXCEPCIONALES', 0xc4231c), sEnv = sello('TIENEN QUE|CONTESTAR', 0x2f6db0);
    return { esc, cam, hojaN, hojaS, dibPet, NPET, NFIR, PET, enHoja, pluma, sFed, sExc, sEnv };
  })();
  const esconder = s => { s.g.visible = s.marca.visible = false; };
  const golpe = (s, t, t0, x, z, giro) => {
    const e = t - t0;
    s.g.position.set(x + lerp(1.8, 0, salida(tramo(e, -0.5, -0.12))) + lerp(0, 1.6, suave(tramo(e, 0.3, 0.8))), lerp(1.6, 0.0, salida(tramo(e, -0.5, 0))) + lerp(0, 1.3, suave(tramo(e, 0.25, 0.7))), z);
    s.g.rotation.y = giro; s.g.visible = e > -0.6 && e < 0.9;
    s.marca.visible = e >= 0; s.marca.position.set(x, 0.015, z); s.marca.rotation.z = -giro;
  };

  // ---- mini ambulancia sobre el mapa del valle (exagerada ×25)
  const ambMapa = crearAmbulancia(arcilla); ambMapa.g.scale.setScalar(7); ambMapa.g.visible = false; valle.esc.add(ambMapa.g);
  // cruz del hospital sobre Juchipila
  const hosp = (() => {
    const g = new THREE.Group(); valle.esc.add(g); g.visible = false;
    const base = new THREE.Mesh(new THREE.CylinderGeometry(5, 5, 1.2, 28), arcilla(0xfaf6ee)); g.add(base);
    const cr = arcilla(0xd0281e, { emis: 0x300000 });
    const a = new THREE.Mesh(new THREE.BoxGeometry(6, 1.6, 2), cr); a.position.y = 0.6; g.add(a);
    const b = new THREE.Mesh(new THREE.BoxGeometry(2, 1.6, 6), cr); b.position.y = 0.6; g.add(b);
    const palo = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 18, 8), arcilla(0x3a2a22)); palo.position.y = -9; g.add(palo);
    g.traverse(o => { if (o.isMesh) o.castShadow = true; });
    return g;
  })();

  // ================================================================ rótulos
  const NAR = '#ffcf8a', ROJO = '#ff8a7a', VERDE = '#9ff07a', AMA = '#ffd23a';
  const R_ = {
    remolino: rot([{ txt: 'EL REMOLINO', tam: 92 }], 1),
    tule: rot([{ txt: 'EL TULE', tam: 92 }], 1),
    juchi: rot([{ txt: 'JUCHIPILA', tam: 100 }], 1),
    apozol: rot([{ txt: 'APOZOL', tam: 110, color: NAR }], 1),
    carr54: rot([{ txt: 'CARRETERA 54', tam: 120 }, { txt: 'ZACATECAS', tam: 64, color: '#ffd9a0', esp: true }], 1.6),
    ilus: rot([{ txt: 'UBICACIÓN DE LOS TOPES: ILUSTRATIVA', tam: 46, color: '#ffe9c8' }], 1.0, { chip: 1, k: 0.62 }),
    km18: rot([{ txt: '18 KM', tam: 130, color: NAR }], 1),
    frenas: rot([{ txt: 'FRENAS', tam: 130, color: ROJO }], 1),
    brincas: rot([{ txt: 'BRINCAS', tam: 130, color: AMA }], 1),
    aceleras: rot([{ txt: 'ACELERAS', tam: 130, color: VERDE }], 1),
    veces: rot([{ txt: '× 50 VECES', tam: 150, color: NAR }], 1.3),
    balatas: rot([{ txt: 'BALATAS', tam: 130, color: ROJO }], 1.1),
    malHecho: rot([{ txt: 'MAL HECHO', tam: 120 }], 1.2, { sello: '#d22a1e' }),
    rapido: rot([{ txt: 'O PASADO RÁPIDO', tam: 100, color: AMA }], 1.4),
    golpe: rot([{ txt: 'LLANTAS +', tam: 105, color: ROJO }, { txt: 'SUSPENSIÓN', tam: 115, color: ROJO }], 1.4),
    desal: rot([{ txt: 'TE DESALINEA', tam: 110, color: NAR }, { txt: 'EL CARRO', tam: 110, color: NAR }], 1.4),
    unTope: rot([{ txt: '1 TOPE', tam: 120 }], 1),
    pasada: rot([{ txt: 'POR PASADA', tam: 120, color: NAR }], 1.3),
    nomas: rot([{ txt: 'NOMÁS POR', tam: 110 }, { txt: 'LOS TOPES', tam: 130, color: NAR }], 1.4),
    sict: rot([{ txt: 'DATOS VIALES SICT · EST. APOZOL', tam: 44, color: '#ffe9c8' }], 1.0, { chip: 1, k: 0.62 }),
    litros: rot([{ txt: 'MILES DE LITROS', tam: 110 }, { txt: 'AL MES', tam: 120, color: NAR }], 1.5),
    tirados: rot([{ txt: 'TIRADOS', tam: 140 }], 1.2, { sello: '#d22a1e' }),
    hosp: rot([{ txt: 'HOSPITAL COMUNITARIO', tam: 62, color: '#ffe9c8' }, { txt: 'JUCHIPILA', tam: 90 }], 1.3, { chip: 1, chipC: '#8a2a1e' }),
    zac: rot([{ txt: '↑ ZACATECAS · 190 KM', tam: 86 }], 1.5, { chip: 1 }),
    ags: rot([{ txt: '↑ AGUASCALIENTES', tam: 86 }], 1.3, { chip: 1 }),
    estaCarr: rot([{ txt: 'POR ESTA', tam: 110 }, { txt: 'CARRETERA', tam: 130, color: NAR }], 1.4),
    graves: rot([{ txt: 'CASOS GRAVES', tam: 120, color: ROJO }], 1.4),
    cuenta: rot([{ txt: 'CADA MINUTO', tam: 110 }, { txt: 'CUENTA', tam: 150, color: ROJO }], 1.5),
    norma: rot([{ txt: 'LA NORMA', tam: 140 }], 1.2),
    excep: rot([{ txt: 'SOLO EN CASOS', tam: 100 }, { txt: 'EXCEPCIONALES', tam: 110, color: NAR }], 1.5),
    pintados: rot([{ txt: 'MUCHOS', tam: 100 }, { txt: 'NI PINTADOS', tam: 120, color: AMA }], 1.4),
    aSuModo: rot([{ txt: 'CADA UNO', tam: 100 }, { txt: 'A SU MODO', tam: 130, color: NAR }], 1.4),
    propongo: rot([{ txt: 'PROPONGO ALGO', tam: 120, color: NAR }], 1.4),
    aSict: rot([{ txt: 'CENTRO SICT ZACATECAS', tam: 62, color: '#ffe9c8' }, { txt: 'LA 54 ES FEDERAL', tam: 84 }], 1.4, { chip: 1, chipC: '#2f6b3a' }),
    escrito: rot([{ txt: 'POR ESCRITO', tam: 110 }, { txt: 'Y CON RESPETO', tam: 110, color: VERDE }], 1.5),
    unoXuno: rot([{ txt: 'UNO POR UNO', tam: 130, color: NAR }], 1.4),
    sinMin: rot([{ txt: 'SIN MÍNIMO', tam: 110 }, { txt: 'DE FIRMAS', tam: 130, color: NAR }], 1.4),
    sinP: [0, 1, 2].map(() => rot([{ txt: '✘ SIN PINTAR', tam: 70, color: '#ffe9c8' }], 1.0, { chip: 1, chipC: '#6a6a72', k: 0.5 })),
    noQuites: rot([{ txt: '⚠ NO LOS QUITES TÚ: ES INFRACCIÓN', tam: 50, color: '#ffe9c8' }], 1.0, { chip: 1, chipC: '#8a2a1e', k: 0.66 }),
    todos: rot([{ txt: '✘ QUITAR TODOS', tam: 120, color: ROJO }], 1.4),
    ninos: rot([{ txt: 'DONDE CRUZAN', tam: 100 }, { txt: 'NIÑOS', tam: 150, color: AMA }], 1.4),
    queden: rot([{ txt: '✔ QUE SE QUEDEN', tam: 110, color: VERDE }], 1.4),
    elevado: rot([{ txt: 'PASO PEATONAL', tam: 95 }, { txt: 'ELEVADO Y SEÑALADO', tam: 95, color: VERDE }], 1.6),
    cojines: rot([{ txt: 'COJINES', tam: 150, color: NAR }], 1.2),
    pasaAmb: rot([{ txt: 'LA AMBULANCIA', tam: 100 }, { txt: 'PASA ENTRE ELLOS', tam: 100, color: VERDE }], 1.6),
    sinFrenar: rot([{ txt: '✔ CASI SIN FRENAR', tam: 105, color: VERDE }], 1.5),
    opinas: rot([{ txt: '¿TÚ QUÉ', tam: 150 }, { txt: 'OPINAS?', tam: 170, color: NAR }], 1.5),
    yoFirmo: rot([{ txt: 'SI ESTÁS DE ACUERDO', tam: 84 }, { txt: 'COMENTA', tam: 100 }, { txt: '"YO FIRMO"', tam: 160, color: NAR }], 1.6),
    comenta: rot([{ txt: 'TE LEO EN LOS', tam: 90 }, { txt: 'COMENTARIOS', tam: 120 }], 1.45),
  };
  // ---- gráficos dinámicos
  const D = {
    // conteo a palitos: un palito por cada tope que brota en el mapa
    conteo: din(1400, 620, 1.75, (g, cw, ch, n) => {
      panel(g, 40, 30, cw - 80, ch - 60);
      const lleno = n >= 50;
      dibTexto(g, cw, [{ txt: lleno ? 'MÁS DE 50 TOPES' : `${n} TOPES`, tam: 92, color: lleno ? NAR : '#fff1d6' }], 58);
      const r = azarT(54);
      for (let k = 0; k < Math.min(n, 50); k++) {
        const grupo = Math.floor(k / 5), j = k % 5, fila = Math.floor(grupo / 5), col = grupo % 5;
        const gx = 120 + col * 240, gy = 250 + fila * 170;
        const a = r() * 8 - 4, b = r() * 8 - 4;
        if (j < 4) rollito(g, [[gx + j * 38 + a, gy], [gx + j * 38 + b, gy + 125]], 20, '#fff1d6');
        else rollito(g, [[gx - 18, gy + 110 + a], [gx + 150, gy + 18 + b]], 20, AMA);
      }
    }),
    // velocidad en serrucho a lo largo de los 18 km
    grafica: din(1400, 820, 1.8, (g, cw, ch, p) => {
      panel(g, 40, 30, cw - 80, ch - 60);
      dibTexto(g, cw, [{ txt: 'TU VELOCIDAD', tam: 80 }], 54);
      const x0 = 150, x1 = cw - 110, y0 = 230, y1 = ch - 150;
      g.fillStyle = 'rgba(255,240,220,0.16)'; g.fillRect(x0, y0, x1 - x0, y1 - y0);
      const yv = v => lerp(y1, y0, v / 55);
      g.setLineDash([18, 16]); g.strokeStyle = 'rgba(255,207,138,0.8)'; g.lineWidth = 6; g.beginPath(); g.moveTo(x0, yv(5)); g.lineTo(x1, yv(5)); g.stroke(); g.setLineDash([]);
      letraArcilla(g, '5 KM/H', x0 + 120, yv(5) + 12, 44, NAR, '#3a2216');
      const N = 50, pts = [];
      for (let i = 0; i <= 2400 * p; i++) {
        const u = i / 2400, ph = (u * N) % 1;
        const v = ph < 0.12 ? lerp(50, 5, suave(ph / 0.12)) : ph < 0.2 ? 5 : lerp(5, 50, salida((ph - 0.2) / 0.5));
        pts.push([lerp(x0, x1, u), yv(v)]);
      }
      if (pts.length > 1) { g.save(); g.lineJoin = 'round'; g.strokeStyle = '#2e1a10'; g.lineWidth = 9; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y + 2) : g.moveTo(x, y + 2)); g.stroke(); g.strokeStyle = '#ff6a3a'; g.lineWidth = 5; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); g.restore(); }
      letraArcilla(g, 'EL REMOLINO', x0 + 150, y1 + 26, 44, '#fff1d6', '#3a2216');
      letraArcilla(g, 'EL TULE', x1 - 90, y1 + 26, 44, '#fff1d6', '#3a2216');
    }),
    // tablero del desgaste en rayos X
    desgaste: din(1400, 700, 1.8, (g, cw, ch, vals, malo) => {
      panel(g, 40, 30, cw - 80, ch - 60);
      const nombres = ['BALATAS', 'LLANTAS', 'SUSPENSIÓN', 'ALINEACIÓN'];
      nombres.forEach((nm, i) => {
        const y = 80 + i * 145, x0 = 620, x1 = cw - 110, v = vals[i];
        g.save(); g.font = FUENTE(64); g.textAlign = 'right'; g.textBaseline = 'top'; g.restore();
        letraArcilla(g, nm, 330, y + 4, 66, malo === i ? ROJO : '#fff1d6', '#3a2216');
        g.fillStyle = '#2e1a10'; rRect(g, x0 - 10, y - 4, x1 - x0 + 20, 96, 30); g.fill();
        g.fillStyle = '#fff1d6'; rRect(g, x0, y + 6, x1 - x0, 76, 22); g.fill();
        const c = v > 0.85 ? '#6cbf4a' : v > 0.7 ? '#f2b630' : '#e2402e';
        if (v > 0.01) { g.fillStyle = c; rRect(g, x0, y + 6, (x1 - x0) * v, 76, 22); g.fill(); }
        letraArcilla(g, `${Math.round(v * 100)} %`, (x0 + x1) / 2, y + 12, 58, '#ffffff', '#3a2216');
      });
    }),
    // probeta de gasolina
    probeta: din(900, 1160, 0.9, (g, cw, ch, v, titulo, marcas) => {
      dibTexto(g, cw, [{ txt: titulo, tam: 96, color: NAR }], 10);
      const cx = cw / 2, x0 = cx - 150, x1 = cx + 150, y0 = 180, y1 = ch - 60;
      g.fillStyle = '#2e1a10'; rRect(g, x0 - 22, y0 - 10, x1 - x0 + 44, y1 - y0 + 30, 50); g.fill();
      g.fillStyle = 'rgba(235,245,255,0.92)'; rRect(g, x0, y0, x1 - x0, y1 - y0, 36); g.fill();
      const yv = lerp(y1 - 10, y0 + 20, clamp(v, 0, 1));
      if (v > 0.002) { const gr = g.createLinearGradient(0, yv, 0, y1); gr.addColorStop(0, '#ffc23a'); gr.addColorStop(1, '#d9781a'); g.fillStyle = gr; rRect(g, x0 + 10, yv, x1 - x0 - 20, y1 - 10 - yv, 26); g.fill();
        g.fillStyle = 'rgba(255,255,255,0.45)'; g.fillRect(x0 + 30, yv + 6, 18, Math.max(0, y1 - yv - 30)); }
      for (let k = 1; k < 10; k++) { const y = lerp(y1 - 10, y0 + 20, k / 10); g.fillStyle = '#3a2216'; g.fillRect(x1 - 70, y - 3, k % 5 ? 40 : 70, 6); }
      for (const [f, tx] of marcas) { const y = lerp(y1 - 10, y0 + 20, f); g.fillStyle = '#3a2216'; g.fillRect(x0 - 40, y - 5, 80, 10); letraArcilla(g, tx, x0 - 170, y - 34, 62, '#fff1d6', '#3a2216'); }
    }),
    // monedas apiladas
    pesos: din(900, 900, 0.9, (g, cw, ch, n, tx) => {
      for (let k = 0; k < n; k++) {
        const pila = k % 3, h = Math.floor(k / 3), x = cw / 2 + (pila - 1) * 230, y = ch - 120 - h * 46;
        g.fillStyle = '#7a5a10'; g.beginPath(); g.ellipse(x, y + 16, 100, 38, 0, 0, 6.3); g.fill();
        g.fillStyle = '#e8b830'; g.beginPath(); g.ellipse(x, y, 100, 38, 0, 0, 6.3); g.fill();
        g.strokeStyle = '#b8860b'; g.lineWidth = 6; g.beginPath(); g.ellipse(x, y, 74, 26, 0, 0, 6.3); g.stroke();
      }
      if (tx) dibTexto(g, cw, [{ txt: tx, tam: 150, color: AMA }], 30);
    }),
    // reloj de minutos perdidos (0 a 20 min)
    reloj: din(1000, 1100, 1.0, (g, cw, ch, m, tx) => {
      const cx = cw / 2, cy = 470, R = 360;
      g.fillStyle = '#2e1a10'; g.beginPath(); g.arc(cx, cy + 14, R + 34, 0, 6.3); g.fill();
      g.fillStyle = '#fff1d6'; g.beginPath(); g.arc(cx, cy, R + 20, 0, 6.3); g.fill();
      if (m > 0) { g.fillStyle = 'rgba(226,64,46,0.85)'; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, R, -Math.PI / 2, -Math.PI / 2 + m / 20 * 6.283); g.closePath(); g.fill(); }
      for (let k = 0; k < 20; k++) { const a = -Math.PI / 2 + k / 20 * 6.283; g.strokeStyle = '#3a2216'; g.lineWidth = k % 5 ? 8 : 16; g.beginPath(); g.moveTo(cx + Math.cos(a) * (R - (k % 5 ? 26 : 50)), cy + Math.sin(a) * (R - (k % 5 ? 26 : 50))); g.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); g.stroke(); }
      const a = -Math.PI / 2 + m / 20 * 6.283; rollito(g, [[cx, cy], [cx + Math.cos(a) * (R - 60), cy + Math.sin(a) * (R - 60)]], 26, '#3a2216');
      g.fillStyle = '#3a2216'; g.beginPath(); g.arc(cx, cy, 30, 0, 6.3); g.fill();
      dibTexto(g, cw, [{ txt: tx, tam: 120, color: NAR }], cy + R + 70);
    }),
    // contador de vehículos al día
    vehic: din(1400, 460, 1.8, (g, cw, ch, n) => {
      panel(g, 40, 30, cw - 80, ch - 60);
      dibTexto(g, cw, [{ txt: miles(n), tam: 170, color: NAR }, { txt: 'VEHÍCULOS AL DÍA', tam: 84 }], 50);
    }),
    // cronómetro de la ambulancia
    crono: din(1200, 560, 1.5, (g, cw, ch, tx, sub) => {
      panel(g, 40, 30, cw - 80, ch - 60);
      const cx = 230, cy = ch / 2;
      g.fillStyle = '#2e1a10'; g.beginPath(); g.arc(cx, cy + 10, 150, 0, 6.3); g.fill(); g.fillRect(cx - 30, cy - 200, 60, 50);
      g.fillStyle = '#fff1d6'; g.beginPath(); g.arc(cx, cy, 138, 0, 6.3); g.fill();
      g.fillStyle = '#e2402e'; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, 120, -Math.PI / 2, -Math.PI / 2 + 2.2); g.closePath(); g.fill();
      letraArcilla(g, tx, 760, 120, 150, AMA, '#3a2216');
      letraArcilla(g, sub, 760, 320, 74, '#fff1d6', '#3a2216');
    }),
    // monitor cardiaco: el trazo brinca en cada tope
    ecg: din(1400, 440, 1.8, (g, cw, ch, t, golpes, alarma) => {
      g.fillStyle = '#2e1a10'; rRect(g, 30, 20, cw - 60, ch - 40, 40); g.fill();
      g.fillStyle = alarma > 0 ? mezcla('#0e2a1a', '#6a1010', alarma) : '#0e2a1a'; rRect(g, 56, 44, cw - 112, ch - 88, 26); g.fill();
      g.strokeStyle = 'rgba(120,255,160,0.12)'; g.lineWidth = 2; for (let x = 80; x < cw - 60; x += 60) { g.beginPath(); g.moveTo(x, 50); g.lineTo(x, ch - 50); g.stroke(); }
      const pts = [], x0 = 70, x1 = cw - 200, y0 = ch / 2 + 30;
      for (let i = 0; i <= 400; i++) {
        const u = i / 400, tt = t - (1 - u) * 3.2, ph = (tt * 1.6) % 1;
        let y = ph > 0.1 && ph < 0.13 ? -110 : ph >= 0.13 && ph < 0.16 ? 70 : ph > 0.3 && ph < 0.4 ? -24 * Math.sin((ph - 0.3) / 0.1 * Math.PI) : 0;
        for (const gt of golpes) { const e = tt - gt; if (e > 0 && e < 0.5) y += Math.sin(e * 60) * 70 * (1 - e / 0.5); }
        pts.push([lerp(x0, x1, u), y0 + y]);
      }
      g.save(); g.shadowColor = '#5aff8a'; g.shadowBlur = 18; g.strokeStyle = '#7dffa0'; g.lineWidth = 8; g.lineJoin = 'round'; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); g.restore();
      letraArcilla(g, '♥', cw - 130, 120, 110, '#ff5a5a', '#3a1010');
    }),
    // lista de la norma en el tope
    check: din(1300, 640, 1.65, (g, cw, ch, n) => {
      panel(g, 40, 30, cw - 80, ch - 60);
      ['ESTUDIO DE TRÁNSITO', 'SEÑALES SP-41 Y SR-9', 'PINTADO DE AMARILLO'].forEach((tx, i) => {
        const y = 80 + i * 175, x = 130;
        g.fillStyle = '#2e1a10'; rRect(g, x - 10, y, 120, 120, 26); g.fill(); g.fillStyle = '#fff1d6'; rRect(g, x, y + 4, 100, 100, 20); g.fill();
        if (i < n) rollito(g, [[x + 18, y + 56], [x + 46, y + 86], [x + 110, y + 10]], 22, '#6cbf4a');
        letraArcilla(g, tx, 740, y + 22, 74, i < n ? '#fff1d6' : 'rgb(190,170,150)', '#3a2216');
      });
    }),
    // perfiles de los topes de la 54: cada uno a su modo (alto, ancho, pintado o no; ilustrativo, sin medidas)
    perfiles: din(1400, 700, 1.8, (g, cw, ch, n, altos) => {
      panel(g, 40, 30, cw - 80, ch - 60);
      dibTexto(g, cw, [{ txt: 'CADA TOPE, A SU MODO', tam: 70 }], 50);
      const P = [[1.0, 1.0, 1], [1.3, 0.7, 0], [0.85, 1.3, 1], [1.5, 0.6, 0], [1.1, 0.9, 0], [0.8, 1.1, 1]];   // [alto, ancho, pintado]
      const y0 = ch - 150, franjas = (x, a) => { g.save(); g.clip(); for (let k = -4; k < 12; k++) { g.fillStyle = k % 2 ? '#22201c' : '#f2c21b'; g.fillRect(x + k * 26 - a, 0, 26, ch); } g.restore(); };
      P.forEach(([al, an, pin], i) => {
        const e = clamp(n - i, 0, 1); if (e <= 0) return;
        const cx = 180 + i * 208, w2 = 80 * an, hh = 150 * al * (altos ? 1 : 0.65 + 0.35 * e) * salida(e);
        g.save(); g.beginPath(); g.moveTo(cx - w2, y0); g.bezierCurveTo(cx - w2 * 0.5, y0, cx - w2 * 0.45, y0 - hh, cx, y0 - hh); g.bezierCurveTo(cx + w2 * 0.45, y0 - hh, cx + w2 * 0.5, y0, cx + w2, y0); g.closePath();
        g.shadowColor = 'rgba(20,10,4,0.5)'; g.shadowBlur = 12; g.shadowOffsetY = 6; g.fillStyle = pin ? '#f2c21b' : '#8f8a83'; g.fill(); g.shadowColor = 'transparent';
        if (pin) franjas(cx - w2, 0); g.lineWidth = 6; g.strokeStyle = '#2e1a10'; g.stroke(); g.restore();
        letraArcilla(g, pin ? '✔' : '✘', cx, y0 + 18, 56, pin ? '#9ff07a' : '#ff8a7a', '#3a2216');
        if (altos) { g.save(); g.setLineDash([10, 10]); g.strokeStyle = 'rgba(255,240,220,0.7)'; g.lineWidth = 4; g.beginPath(); g.moveTo(cx - 70, y0 - hh); g.lineTo(cx + 70, y0 - hh); g.stroke(); g.restore(); }
      });
      g.fillStyle = '#2e1a10'; g.fillRect(90, y0, cw - 180, 10);
    }),
    // báscula de firmas: entre más hojas firmadas, más pesa
    bascula: din(1100, 980, 1.5, (g, cw, ch, n) => {
      panel(g, 40, 30, cw - 80, ch - 60);
      dibTexto(g, cw, [{ txt: 'ENTRE MÁS SEAMOS', tam: 70 }, { txt: 'MÁS PESA', tam: 110, color: NAR }], 50);
      const cx = cw / 2, cy = 560, R = 190, f = clamp(n / 12, 0, 1);
      g.fillStyle = '#2e1a10'; g.beginPath(); g.arc(cx, cy + 10, R + 24, Math.PI, 0); g.fill();
      g.fillStyle = '#fff1d6'; g.beginPath(); g.arc(cx, cy, R + 10, Math.PI, 0); g.fill();
      const cols = ['#6cbf4a', '#f2b630', '#e86a3a'];
      for (let k = 0; k < 3; k++) { g.strokeStyle = cols[k]; g.lineWidth = 34; g.beginPath(); g.arc(cx, cy, R - 30, Math.PI + k * Math.PI / 3, Math.PI + (k + 1) * Math.PI / 3); g.stroke(); }
      const a = Math.PI + 0.12 + f * (Math.PI - 0.24);
      rollito(g, [[cx, cy], [cx + Math.cos(a) * (R - 40), cy + Math.sin(a) * (R - 40)]], 22, '#3a2216');
      g.fillStyle = '#3a2216'; g.beginPath(); g.arc(cx, cy, 26, 0, 6.3); g.fill();
      // plato con la pila de hojas firmadas
      g.fillStyle = '#2e1a10'; rRect(g, cx - 260, cy + 60, 520, 40, 16); g.fill(); g.fillStyle = '#7a5a40'; rRect(g, cx - 250, cy + 54, 500, 34, 14); g.fill();
      for (let k = 0; k < n; k++) { const x = cx - 170 + (k % 2) * 14 - 7, y = cy + 40 - k * 16; g.fillStyle = '#c9b79a'; g.fillRect(x - 4, y + 4, 352, 14); g.fillStyle = '#fbf3e2'; g.fillRect(x, y, 340, 14); g.fillStyle = '#23407a'; g.fillRect(x + 220, y + 5, 90, 3); }
    }),
  };

  // ================================================================ cámaras y luz
  const camC = (ojo, mira, fov = 50) => { const c = ca.cam; if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); } c.position.copy(ojo); c.lookAt(mira); c.updateMatrixWorld(); ca.apuntarSol(mira); return c; };
  const camV = (ojo, mira, fov = 42) => { const c = valle.cam; if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); } c.position.copy(ojo); c.lookAt(mira); c.updateMatrixWorld(); valle.apuntarSol(mira); return c; };
  const luzDia = () => {
    ca.esc.background = ca.cielos.dia; ca.esc.fog.color.set(0xe4e6e2); ca.esc.fog.near = 90; ca.esc.fog.far = 480;
    ca.sol.color.set(0xffeccc); ca.sol.intensity = 2.7; ca.hemi.color.set(0xd6e6ff); ca.hemi.intensity = 1.0;
  };
  const luzTarde = () => {
    ca.esc.background = ca.cielos.tarde; ca.esc.fog.color.set(0xf0c8a0);
    ca.sol.color.set(0xffb070); ca.sol.intensity = 2.4; ca.hemi.color.set(0xffd6b0); ca.hemi.intensity = 0.85;
  };
  const valleLuz = (tarde) => {
    valle.sol.color.set(tarde ? 0xffb37a : 0xfff0d8); valle.hemi.color.set(tarde ? 0xffd2b0 : 0xdfeeff);
    valle.esc.background.set(tarde ? 0xf0c09a : 0xcfe0ea); valle.esc.fog.color.set(tarde ? 0xf0c8a8 : 0xd9e2e4);
  };
  const nieblaV = (d) => { valle.esc.fog.near = d * 1.3; valle.esc.fog.far = d * 4.5; };
  const kmTopes = valle.topes.map(t => t.km);
  const L = valle.lugares;
  const pRem = L['El Remolino'].p, pTule = L['El Tule'].p, pJu = L['Juchipila'].p, pApo = L['Apozol'].p;
  const centro = pRem.clone().lerp(pTule, 0.5);
  const sinVehiculos = () => { carro.g.visible = amb.g.visible = false; flota.forEach(f => f.g.visible = false); gotas.forEach(m => m.visible = false); };
  const posarNinos = (t) => {
    ninos.forEach((n, k) => {
      const e = t - (w('solucion_0', 'donde') - 0.4) - k * 0.35;
      n.g.visible = e > 0 && e < 6;
      const x = lerp(4.4, -3.4, clamp(e / 4.6, 0, 1)), z = ZESC + (k - 1.5) * 0.55;
      n.g.position.set(x, ca.piso(x, z), z); n.g.rotation.y = -Math.PI / 2;
      n.pi.forEach((p, i) => { p.rotation.x = Math.sin(e * 9 + i * Math.PI) * 0.5 * (e < 4.6 ? 1 : 0); });
    });
  };
  const verSenales = (lista, t0) => lista.forEach((g, k) => { const a = salida(tramo(sT, t0 + k * 0.15, t0 + k * 0.15 + 0.4)); g.visible = a > 0.01; g.scale.setScalar(Math.max(a, 0.001)); });
  let sT = 0;

  return {
    paso(s, dt) {
      estadoRed(s);
      for (const V of viajes) if (s >= V.t0 && s < V.t1) { if (!V.activo) V.reset(); V.paso(s, dt); }
    },
    pintar(t, s) {
      sT = s;
      const cuadro = Math.round(t * 30);
      for (const m of capas) m.visible = false;
      estadoRed(s); sinVehiculos(); luzDia();
      ambMapa.g.visible = hosp.visible = false;
      verSenales(senLey, tSen); verSenales(senEsc, tBien + 0.2);
      tambos.im.count = 0;

      // ================================================= 1. GANCHO: el valle real y los topes
      if (t < ter('gancho') + 0.25) {
        valleLuz(false);
        const kmT = t < 0.7 ? 0 : t < w('gancho_0', 'juchipila') ? lerp(0, 6.6, suave(tramo(t, 0.7, w('gancho_0', 'juchipila'))))
          : t < w('gancho_0', 'apozol') ? lerp(6.6, 14.6, tramo(t, w('gancho_0', 'juchipila'), w('gancho_0', 'apozol'))) : lerp(14.6, valle.kmFin, salida(tramo(t, w('gancho_0', 'apozol'), w('gancho_0', 'hay'))));
        valle.progreso(kmT);
        const tHay = w('gancho_0', 'hay'), tYo = w('gancho_0', 'yo') - 0.1;
        const u = suave(tramo(t, 0.2, tHay + 0.1)), z2 = suave(tramo(t, tYo, ter('gancho') + 0.4));
        const mira = pRem.clone().lerp(centro, u).lerp(pApo, z2 * 0.85);
        const dist = lerp(lerp(420, 2350, u), 780, z2);
        const ojo = mira.clone().add(V3(-dist * 0.06, dist * 0.93, dist * 0.36));
        nieblaV(dist); const c = camV(ojo, mira, 40);
        // topes que brotan en orden de km (palitos del conteo)
        const tP0 = tHay + 0.05, tP1 = w('gancho_0', 'yo') - 0.2, alf = lerp(6.5, 3.2, z2);
        let n = 0;
        kmTopes.forEach((km, k) => {
          const tk = lerp(tP0, tP1, k / (kmTopes.length - 1)); const x = tramo(t, tk, tk + 0.35);
          if (x > 0) n++;
          valle.ponerTope(k, salida(x) * (1 + 0.45 * Math.sin(x * Math.PI)), alf, 12);
        });
        valle.listoTopes();
        const lab = (m, p, t0, dy = 0.07) => { const q = pant(p.clone().add(V3(0, 10, 0)), c); ver(m, t, t0, ter('gancho') + 0.25, clamp(q[0], -0.62, 0.62), clamp(q[1] + dy, -0.9, 0.9)); };
        { const q = pant(pRem.clone().add(V3(0, 10, 0)), c); ver(R_.remolino, t, w('gancho_0', 'remolino') - 0.1, tHay + 0.1, clamp(q[0], -0.62, 0.62), clamp(q[1] - 0.07, -0.9, 0.9)); }
        lab(R_.tule, pTule, w('gancho_0', 'tule') - 0.1);
        lab(R_.juchi, pJu, w('gancho_0', 'juchipila') - 0.1);
        lab(R_.apozol, pApo, w('gancho_0', 'apozol') - 0.1);
        ver(R_.carr54, t, 0.2, w('gancho_0', 'juchipila') - 0.2, 0, 0.72);
        D.conteo.userData.dib('n' + n, n); ver(D.conteo, t, tHay, ter('gancho') + 0.25, 0, -0.62);
        ver(R_.ilus, t, tHay + 0.6, ter('gancho') + 0.25, 0, -0.9);
        acab.pintar(valle.esc, valle.cam, cuadro, dist * 0.7, dist * 2.6); return;
      }
      // valle con todos los topes (para ambulancia_0 y cierre)
      const topesValle = (alf, golpeKm = null) => {
        kmTopes.forEach((km, k) => { let e = 1; if (golpeKm !== null) { const d = golpeKm - km; if (d > 0 && d < 0.6) e = 1 + 0.6 * Math.sin(d / 0.6 * Math.PI); } valle.ponerTope(k, e, alf, 12); });
        valle.listoTopes(); valle.progreso(99);
      };

      // ================================================= 2. SERRUCHO
      if (t < ter('serrucho') + 0.25) {
        P1.posar(t);
        const zc = P1.z, tV = w('serrucho_0', 'cincuenta') - 0.2;
        const a = suave(tramo(t, tV, ter('serrucho') + 0.3));
        const ojo0 = V3(-2.8, 1.05, -47.5), mira0 = V3(1.6, 0.55, clamp(zc, -46, 10) + 0.0);
        const ojo1 = V3(-7, 24, zc + 16), mira1 = V3(0.5, 0, zc - 46);
        camC(ojo0.lerp(ojo1, a), mira0.lerp(mira1, a), lerp(46, 52, a));
        ver(R_.km18, t, w('serrucho_0', 'dieciocho') - 0.1, w('serrucho_0', 'frenas') - 0.1, 0, 0.74);
        ver(R_.frenas, t, w('serrucho_0', 'frenas') - 0.05, tV, 0, 0.78);
        ver(R_.brincas, t, w('serrucho_0', 'brincas') - 0.05, tV, 0, 0.6);
        ver(R_.aceleras, t, w('serrucho_0', 'aceleras') - 0.05, tV, 0, 0.42);
        ver(R_.veces, t, w('serrucho_0', 'cincuenta') - 0.05, ter('serrucho') + 0.25, 0, 0.78);
        const pG = salida(tramo(t, tV, ter('serrucho') + 0.1));
        D.grafica.userData.dib('g' + Math.round(pG * 300), pG); ver(D.grafica, t, tV, ter('serrucho') + 0.25, 0, -0.5);
        acab.pintar(ca.esc, ca.cam, cuadro, 9, 40); return;
      }

      // ================================================= 3. DESGASTE (rayos X)
      if (t < ter('desgaste') + 0.25) {
        const tY = w('desgaste_0', 'y');
        const golpe = t >= w('desgaste_0', 'golpea') - 0.3;
        const vBal = 1 - 0.14 * salida(tramo(t, w('desgaste_0', 'frenada'), w('desgaste_0', 'balatas') + 0.4));
        const vLl = 1 - 0.2 * salida(tramo(t, w('desgaste_0', 'golpea'), w('desgaste_0', 'llantas') + 0.2));
        const vSu = 1 - 0.24 * salida(tramo(t, w('desgaste_0', 'golpea') + 0.2, w('desgaste_0', 'suspension') + 0.2));
        const vAl = 1 - 0.32 * salida(tramo(t, w('desgaste_0', 'desalinea'), w('desgaste_0', 'carro') + 0.2));
        const malo = t < tY ? 0 : t < w('desgaste_0', 'golpea') ? -1 : t < w('desgaste_0', 'suspension') ? 1 : t < w('desgaste_0', 'desalinea') ? 2 : 3;
        D.desgaste.userData.dib([vBal, vLl, vSu, vAl].map(v => Math.round(v * 100)).join('_') + malo, [vBal, vLl, vSu, vAl], malo);
        ver(D.desgaste, t, ini('desgaste') + 0.1, ter('desgaste') + 0.25, 0, -0.6);
        carro.rayosX(true);
        if (t < tY + 0.05) {
          P2a.posar(t);
          const c = P2a.pos();
          camC(c.clone().add(V3(-6.2, 2.7, -6.8)), c.clone().add(V3(0, -0.7, 0.4)), 44);
          ver(R_.balatas, t, w('desgaste_0', 'balatas') - 0.15, tY + 0.05, 0, 0.7);
        } else {
          const tD = w('desgaste_0', 'desalinea') - 0.2, dz = suave(tramo(t, tD, tD + 0.8));
          const yaw = 0.1 * dz * Math.sin(Math.min(1, (t - tD) / 1.2) * Math.PI * 0.5);
          P2b.posar(t, { aplasta: golpe ? 1 : 0, yaw });
          if (dz > 0) { carro.ruedas[0].w.rotation.y = 0.18 * dz; carro.ruedas[1].w.rotation.y = 0.32 * dz; }
          const c = P2b.pos();
          const sac = golpe ? Math.max(0, 1 - (t - (w('desgaste_0', 'golpea') - 0.05)) / 0.6) * 0.09 : 0;
          const ojoA = V3(-4.6, 0.95, -134.5), miraA = V3(1.8, 0.5, clamp(c.z, -132, -100));
          const ojoB = c.clone().add(V3(-2.2, 6.2, 2.6)), miraB = c.clone().add(V3(0, 0.3, -0.5));
          const o = ojoA.lerp(ojoB, dz).add(V3(ruido1(t * 30, 1) * sac, ruido1(t * 30, 2) * sac, 0));
          camC(o, miraA.lerp(miraB, dz), lerp(44, 40, dz));
          ver(R_.malHecho, t, w('desgaste_0', 'mal') - 0.1, w('desgaste_0', 'golpea') - 0.15, 0, 0.72, { sello: 1, giro: -0.05 });
          ver(R_.rapido, t, w('desgaste_0', 'pasado') - 0.1, w('desgaste_0', 'golpea') - 0.15, 0, 0.5);
          ver(R_.golpe, t, w('desgaste_0', 'golpea') - 0.05, tD, 0, 0.7);
          ver(R_.desal, t, tD + 0.1, ter('desgaste') + 0.25, 0, 0.72);
        }
        acab.pintar(ca.esc, ca.cam, cuadro, 6, 30); return;
      }
      carro.rayosX(false);

      // ================================================= 4. GASOLINA
      if (t < ter('gasolina') + 0.25) {
        P3.posar(t);
        const c = P3.pos();
        camC(c.clone().add(V3(-3.6, 3.3, 8.8)), c.clone().add(V3(0.2, 0.6, -6)), 48);
        // una gota del escape en cada tope
        P3.ev.forEach((e, k) => { const m = gotas[k % gotas.length], a = s - e.t; if (a < 0 || a > 1.5) return; m.visible = true; m.position.set(c.x - 0.5, 0.45 + salida(a / 1.5) * 3.2, c.z + 2.3 + a * 0.8); m.scale.set(1, 1.35, 1).multiplyScalar(salida(tramo(a, 0, 0.2)) * (1 - tramo(a, 1.1, 1.5)) + 0.001); });
        const tS = w('gasolina_0', 'seis'), t24 = w('gasolina_0', 'veinticuatro'), tL = w('gasolina_0', 'gasolina') + 0.2, t7 = w('gasolina_0', 'siete');
        let v, tit, marcas;
        if (t < tL) { v = t < tS ? 0 : t < t24 ? 0.25 * salida(tramo(t, tS, tS + 0.3)) : lerp(0.25, 1, salida(tramo(t, t24, t24 + 0.4))); tit = '1 TOPE'; marcas = t >= tS ? [[0.25, '6 mL'], ...(t >= t24 ? [[1, '24 mL']] : [])] : []; }
        else { v = lerp(0.04, 1, salida(tramo(t, tL, t7 - 0.1))); tit = '50 TOPES'; marcas = [[0.25, '0.3 L'], [1, '1.2 L']]; }
        D.probeta.userData.dib(tit + Math.round(v * 120) + marcas.length, v, tit, marcas);
        ver(D.probeta, t, ini('gasolina') + 0.2, ter('gasolina') + 0.25, -0.42, -0.4);
        const nM = t < t7 ? 0 : t < w('gasolina_0', 'veintinueve') ? Math.round(3 * tramo(t, t7, t7 + 0.3)) : 3 + Math.round(9 * tramo(t, w('gasolina_0', 'veintinueve'), w('gasolina_0', 'pesos')));
        const txP = t < t7 ? '' : t < w('gasolina_0', 'veintinueve') ? '$7' : '$7 A $29';
        D.pesos.userData.dib('p' + nM + txP, nM, txP); ver(D.pesos, t, t7 - 0.05, ter('gasolina') + 0.25, 0.42, -0.42);
        ver(R_.pasada, t, w('gasolina_0', 'por') - 0.05, ter('gasolina') + 0.25, 0, 0.74);
        acab.pintar(ca.esc, ca.cam, cuadro, 9, 40); return;
      }

      // ================================================= 5. TIEMPO
      const tFl = w('tiempo_1', 'pasan') - 0.25;
      if (t < tFl) {
        P3.posar(t);
        const c = P3.pos(), u = suave(tramo(t, ini('tiempo') - 0.3, tFl));
        camC(c.clone().add(V3(lerp(-6, -9, u), lerp(7, 14, u), lerp(10, 16, u))), c.clone().add(V3(0.5, 0, -14)), 50);
        const m = t < w('tiempo_0', 'ocho') ? 0 : t < w('tiempo_0', 'quince') ? 8 * salida(tramo(t, w('tiempo_0', 'ocho'), w('tiempo_0', 'ocho') + 0.3)) : lerp(8, 15, salida(tramo(t, w('tiempo_0', 'quince'), w('tiempo_0', 'quince') + 0.4)));
        D.reloj.userData.dib('r' + Math.round(m * 10), m, m < 0.1 ? '' : m < 8.5 ? `+${Math.round(m)} MIN` : `+8 A ${Math.round(m)} MIN`);
        ver(D.reloj, t, ini('tiempo'), tFl, 0, 0.3);
        ver(R_.nomas, t, w('tiempo_0', 'nomas') - 0.1, tFl, 0, -0.55);
        acab.pintar(ca.esc, ca.cam, cuadro, 12, 60); return;
      }
      if (t < ter('tiempo') + 0.3) {
        flotaV.forEach(V => { if (V.activo) V.posar(t); });
        const tM = w('tiempo_1', 'miles') - 0.1;
        // tráfico desde arriba de la carretera → de cerca al lote donde se apilan los tambos
        const u = suave(tramo(t, tFl, tM)), k = suave(tramo(t, tM - 0.3, tM + 1.0));
        const ojo = V3(lerp(1.5, 0.5, u), lerp(13, 15, u), lerp(-196, -202, u)).lerp(V3(-2.3, 5.5, -233.5), k);
        const mira = V3(lerp(-2, -4, u), 0, lerp(-246, -248, u)).lerp(V3(-10.6, 0.9, -243.5), k);
        camC(ojo, mira, 50);
        const nT = Math.round(NTAMB * salida(tramo(t, tM, w('tiempo_1', 'tirados'))));
        tambos.im.count = nT; const mm = new THREE.Matrix4();
        for (let k = 0; k < nT; k++) { const e = salida(tramo(t, tM + k * 0.045, tM + k * 0.045 + 0.3)); const p = tambos.pos[k].clone(); p.y += (1 - e) * 3; mm.compose(p, new THREE.Quaternion(), V3(1, 1, 1).multiplyScalar(Math.max(e, 0.01))); tambos.im.setMatrixAt(k, mm); }
        tambos.im.instanceMatrix.needsUpdate = true;
        const nV = 4251 * salida(tramo(t, w('tiempo_1', 'cuatro') - 0.1, w('tiempo_1', 'vehiculos') + 0.3));
        D.vehic.userData.dib('v' + Math.round(nV), nV); ver(D.vehic, t, tFl + 0.1, tM, 0, 0.66);   // clave exacta: la de cada 7 dejaba 4,246 (3-dic)
        ver(R_.sict, t, w('tiempo_1', 'vehiculos'), tM, 0, 0.42);
        ver(R_.litros, t, tM, ter('tiempo') + 0.3, 0, 0.66);
        ver(R_.tirados, t, w('tiempo_1', 'tirados') - 0.05, ter('tiempo') + 0.3, 0, 0.42, { sello: 1, giro: -0.06 });
        acab.pintar(ca.esc, ca.cam, cuadro, 14, 70); return;
      }

      // ================================================= 6. AMBULANCIA
      const tA1 = ini('ambulancia') + (fin('ambulancia_0') - ini('ambulancia')) + 0.15;
      if (t < tA1) {
        valleLuz(false); topesValle(3.2, null);
        const tAq = w('ambulancia_0', 'aqui') - 0.15, tSal = w('ambulancia_0', 'trasladan');
        const kmA = lerp(6.6, valle.kmFin - 0.05, suave(tramo(t, tSal, tA1 + 0.2)));
        topesValle(3.2, t > tSal ? kmA : null);
        const pa = valle.enKm(kmA, 1.2), pb = valle.enKm(Math.min(kmA + 0.08, valle.kmFin), 1.2), d = pb.clone().sub(pa);
        ambMapa.g.visible = t > tSal - 0.2; ambMapa.g.position.copy(pa); ambMapa.g.rotation.y = Math.atan2(-d.x, -d.z); ambMapa.pose({ z: 0, x: 0, t, sirena: 1 });
        ambMapa.g.position.copy(pa);
        hosp.visible = true; hosp.position.copy(pJu.clone().add(V3(0, 60, 0))); hosp.scale.setScalar(3.5 * salida(tramo(t, tAq, tAq + 0.4)) + 0.001);
        const u = suave(tramo(t, ini('ambulancia'), tA1));
        const mira = pJu.clone().lerp(valle.enKm(13.5), u), dist = lerp(520, 1500, u);
        nieblaV(dist); const c = camV(mira.clone().add(V3(-dist * 0.12, dist * 0.8, dist * 0.62)), mira, 42);
        const q = pant(hosp.position, c);
        ver(R_.graves, t, w('ambulancia_0', 'casos') - 0.1, tAq, 0, 0.72);
        ver(R_.hosp, t, tAq, w('ambulancia_0', 'zacatecas') - 0.1, clamp(q[0], -0.5, 0.5), clamp(q[1] + 0.13, -0.6, 0.7));
        ver(R_.zac, t, w('ambulancia_0', 'zacatecas') - 0.1, tA1, 0, 0.84);
        ver(R_.ags, t, w('ambulancia_0', 'aguascalientes') - 0.1, tA1, 0, 0.7);
        ver(R_.estaCarr, t, w('ambulancia_0', 'esta') - 0.1, tA1, 0, -0.62);
        acab.pintar(valle.esc, valle.cam, cuadro, dist * 0.7, dist * 2.6); return;
      }
      if (t < ter('ambulancia') + 0.25) {
        luzTarde(); ca.esc.fog.near = 50; ca.esc.fog.far = 220;
        P6.posar(t, { sirena: 1 });
        const c = P6.pos(), u = suave(tramo(t, tA1, w('ambulancia_1', 'hasta')));
        const ojoA = V3(-3.4, 1.4, -49), miraA = V3(1.6, 1.0, clamp(c.z, -47, 20));
        const ojoB = c.clone().add(V3(-6.5, 4.5, 11)), miraB = c.clone().add(V3(0.3, 1, -8));
        const k2 = suave(tramo(t, w('ambulancia_1', 'hasta') - 0.3, w('ambulancia_1', 'hasta') + 0.6));
        camC(ojoA.lerp(ojoB, k2), miraA.lerp(miraB, k2), 46);
        const golpes = P6.ev.map(e => e.t);
        const nG = golpes.filter(g => g <= s).length;
        const tH = w('ambulancia_1', 'hasta');
        const tx = t < tH ? (nG ? `+${(9.6 * nG).toFixed(1)} S` : '+0 S') : t < w('ambulancia_1', 'ocho') ? '× 50' : '8 MIN';
        const sub = t < tH ? 'CASI 10 S POR TOPE' : 'EN TODO EL TRAMO';
        D.crono.userData.dib(tx + sub, tx, sub); ver(D.crono, t, w('ambulancia_1', 'pierde') - 0.1, ter('ambulancia') + 0.25, 0, 0.66);
        const al = tramo(t, w('ambulancia_1', 'cuando'), w('ambulancia_1', 'cuando') + 0.3) * (0.5 + 0.5 * Math.sin(t * 9));
        D.ecg.userData.dib('e' + cuadro, t, golpes, al); ver(D.ecg, t, w('ambulancia_1', 'paciente') - 0.1, ter('ambulancia') + 0.25, 0, -0.66);
        ver(R_.cuenta, t, w('ambulancia_1', 'cada') - 0.1, ter('ambulancia') + 0.25, 0, 0.3);
        acab.pintar(ca.esc, ca.cam, cuadro, 9, 40); return;
      }

      // ================================================= 7. LA NORMA
      const tChk = w('ley_0', 'con') - 0.1;
      if (t < tChk) {
        const M = mesa; M.hojaS.visible = false; M.hojaN.visible = true; M.pluma.visible = false;
        const caer = salida(tramo(t, ini('ley'), ini('ley') + 0.45));
        M.hojaN.position.set(0, 0.006 + (1 - caer) * 1.2, (1 - caer) * -0.6); M.hojaN.rotation.set((1 - caer) * -0.5, 0.05, 0);
        const u = suave(tramo(t, ini('ley'), tChk));
        M.cam.position.set(lerp(0.15, 0, u), lerp(4.4, 3.5, u), lerp(2.6, 2.0, u)); M.cam.lookAt(0, 0, lerp(-0.1, 0.05, u)); M.cam.updateMatrixWorld();
        golpe(M.sFed, t, w('ley_0', 'federal') + 0.05, -0.2, -0.95, 0.1);
        golpe(M.sExc, t, w('ley_0', 'excepcionales') + 0.15, 0.15, 0.95, -0.08);
        esconder(M.sEnv);
        ver(R_.norma, t, w('ley_0', 'norma') - 0.1, w('ley_0', 'cincuenta') - 0.1, 0, 0.74);
        ver(R_.excep, t, w('ley_0', 'solo') - 0.1, tChk, 0, -0.62);
        acab.pintar(M.esc, M.cam, cuadro, 3, 10); return;
      }
      const tL1 = w('ley_1', 'y') - 0.15;
      if (t < tL1) {
        const u = suave(tramo(t, tChk, tL1 + 0.05));
        camC(V3(lerp(0.4, 0, u), lerp(2.6, 2.0, u), lerp(-106, -110, u)), V3(0, 0.6, -131), 62);
        const n = t < w('ley_0', 'estudio') - 0.05 ? 0 : t < w('ley_0', 'senales') - 0.05 ? 1 : t < w('ley_0', 'amarillo') - 0.05 ? 2 : 3;
        D.check.userData.dib('c' + n, n); ver(D.check, t, tChk + 0.05, tL1, 0, -0.62);
        acab.pintar(ca.esc, ca.cam, cuadro, 8, 40); return;
      }
      // ley_1 (Edson): muchos ni pintados, cada uno a su modo, unos más altos → la carretera de -175 a -310 y los perfiles
      if (t < ter('ley') + 0.25) {
        ca.esc.fog.near = 140; ca.esc.fog.far = 620;
        const u = suave(tramo(t, tL1, ter('ley') + 0.3));
        // del tope pintado de -175 al gris de -220, que queda grande al frente (el que «ni pintado está»)
        const c = camC(V3(lerp(2.5, 1.9, u), lerp(2.2, 1.0, u), lerp(-166, -211, u)), V3(-0.4, 0, lerp(-226, -236, u)), 46);
        const tP = w('ley_1', 'pintados') - 0.25, tCada = w('ley_1', 'cada') - 0.1, tUnos = w('ley_1', 'unos') - 0.1;
        ver(R_.pintados, t, tL1 + 0.05, tCada, 0, 0.74);
        ver(R_.aSuModo, t, tCada, tUnos, 0, 0.74);
        [-220, -310].forEach((z, k) => {
          const q = pant(V3(0, 0.5, z), c);
          if (q[1] < 0.9 && q[1] > -0.95) ver(R_.sinP[k], t, tP + k * 0.35, ter('ley') + 0.25, clamp(q[0], -0.62, 0.62), q[1] + (k ? 0.08 : 0.2), { esc: k ? 0.9 : 1.5 });
        });
        const nP = Math.round(6 * tramo(t, tCada, tUnos + 0.2));
        D.perfiles.userData.dib('p' + nP + (t > tUnos ? 'a' : ''), nP, t > tUnos); ver(D.perfiles, t, tCada + 0.05, ter('ley') + 0.25, 0, -0.6);
        acab.pintar(ca.esc, ca.cam, cuadro, 14, 120); return;
      }

      // ================================================= 8. SOLUCIÓN
      const tEsc = w('solucion_0', 'donde') - 0.15;
      if (t < tEsc) {
        const u = suave(tramo(t, ini('solucion'), tEsc));
        camC(V3(lerp(-9, -9.5, u), lerp(16, 17, u), lerp(-20, -24, u)), V3(0.5, 0, lerp(-80, -84, u)), 50);
        ver(R_.todos, t, w('solucion_0', 'quiten') - 0.1, tEsc, 0, 0.7);
        acab.pintar(ca.esc, ca.cam, cuadro, 14, 70); return;
      }
      if (t < fin('solucion_0') + 0.15) {
        posarNinos(t);
        const u = suave(tramo(t, tEsc, fin('solucion_0') + 0.2));
        camC(V3(lerp(-2.2, -1.6, u), lerp(3.4, 3.9, u), lerp(ZESC + 25, ZESC + 22, u)), V3(1.6, 0.6, ZESC - 1), 50);
        ver(R_.ninos, t, tEsc + 0.05, w('solucion_0', 'que', 1) - 0.1, 0, 0.72);
        ver(R_.queden, t, w('solucion_0', 'que', 1) - 0.1, tBien, 0, 0.72);
        ver(R_.elevado, t, tBien + 0.1, fin('solucion_0') + 0.15, 0, 0.72);
        acab.pintar(ca.esc, ca.cam, cuadro, 8, 40); return;
      }
      if (t < ter('solucion') + 0.25) {
        P7.posar(t, { sirena: 1 });
        const c = P7.pos(), u = suave(tramo(t, fin('solucion_0'), w('solucion_1', 'ambulancia') - 0.4));
        const ojoA = V3(-9, 16, -22), miraA = V3(0.5, 0, -82);
        const ojoB = V3(-3.6, 1.5, -97), miraB = V3(1.6, 0.7, clamp(c.z, -88, -40));
        camC(ojoA.lerp(ojoB, u), miraA.lerp(miraB, u), 48);
        ver(R_.cojines, t, tCoj - 0.05, w('solucion_1', 'ambulancia') - 0.3, 0, 0.72);
        ver(R_.pasaAmb, t, w('solucion_1', 'ambulancia') - 0.3, w('solucion_1', 'casi') - 0.1, 0, 0.72);
        ver(R_.sinFrenar, t, w('solucion_1', 'casi') - 0.1, ter('solucion') + 0.25, 0, 0.72);
        acab.pintar(ca.esc, ca.cam, cuadro, 8, 40); return;
      }

      // ================================================= 9. PETICIÓN (art. 8): la hoja se escribe y se llenan las firmas
      if (t < ter('peticion') + 0.25) {
        const M = mesa; M.hojaN.visible = false; M.hojaS.visible = true; M.pluma.visible = true;
        const caer = salida(tramo(t, ini('peticion') - 0.1, ini('peticion') + 0.35));
        M.hojaS.position.set(0, 0.006 + (1 - caer) * 1.2, 0); M.hojaS.rotation.set((1 - caer) * 0.4, -0.04, 0);
        // texto: se escribe entre «escrito» y el final de peticion_0; firmas: de «firmas» a «tienen»
        const tE = w('peticion_0', 'escrito') - 0.1, tE1 = fin('peticion_0');
        const nC = Math.round(M.NPET * tramo(t, tE, tE1));
        const tF = w('peticion_1', 'firmas') - 0.3, tF1 = w('peticion_1', 'tienen') - 0.2;
        const fF = tramo(t, tF, tF1) * M.NFIR, nF = Math.floor(fF);
        M.dibPet(nC, nF);
        let px, py, escribe;
        if (t < tF) {   // la pluma sigue la letra que va escribiendo
          let r = nC, i = 0; while (i < M.PET.length - 1 && r > M.PET[i].length) { r -= M.PET[i].length; i++; }
          px = 120 + Math.min(r, M.PET[i].length) * 21; py = 446 + i * 70 + 30; escribe = t > tE && t < tE1;
        } else {        // firma tras firma en su renglón
          const k = Math.min(nF, M.NFIR - 1), fr = fF - nF;
          px = 140 + (k % 2) * 420 + fr * 300; py = 880 + Math.floor(k / 2) * 88 + 10; escribe = t < tF1;
        }
        const [hx, hz] = M.enHoja(px, py);
        M.pluma.position.set(hx + 0.05, 0.02 + (escribe ? Math.abs(Math.sin(t * 22)) * 0.03 : 0.25), hz + 0.05);
        esconder(M.sFed); esconder(M.sExc);
        golpe(M.sEnv, t, w('peticion_1', 'tienen') + 0.1, 0.0, 0.5, -0.08);
        const u = suave(tramo(t, ini('peticion'), fin('peticion_0'))), v = suave(tramo(t, fin('peticion_0') - 0.2, tF + 0.6));
        M.cam.position.set(lerp(0.1, 0.0, u), lerp(3.9, 3.4, u) + v * 0.1, lerp(2.2, 1.6, u) + v * 0.75); M.cam.lookAt(0, 0, lerp(-0.25, -0.05, u) + v * 0.75); M.cam.updateMatrixWorld();
        ver(R_.propongo, t, ini('peticion') - 0.05, w('peticion_0', 'pedirle') - 0.1, 0, 0.76);
        ver(R_.aSict, t, w('peticion_0', 'pedirle') - 0.1, w('peticion_0', 'escrito') - 0.35, 0, 0.74);
        ver(R_.escrito, t, w('peticion_0', 'escrito') - 0.35, w('peticion_0', 'que') - 0.1, 0, 0.76);
        ver(R_.unoXuno, t, w('peticion_0', 'que') - 0.1, fin('peticion_0') + 0.1, 0, 0.76);
        ver(R_.noQuites, t, w('peticion_0', 'respeto'), fin('peticion_0') + 0.1, 0, -0.88);
        ver(R_.sinMin, t, fin('peticion_0') + 0.1, w('peticion_1', 'pero') - 0.1, 0, 0.76);
        D.bascula.userData.dib('b' + nF, nF); ver(D.bascula, t, w('peticion_1', 'pero') - 0.1, w('peticion_1', 'tienen') - 0.05, 0, 0.45);
        acab.pintar(M.esc, M.cam, cuadro, 3, 10); return;
      }

      // ================================================= 10. CIERRE (atardecer en el valle)
      {
        valleLuz(true); topesValle(3.0);
        const u = suave(tramo(t, ini('cierre') - 0.25, DUR));
        const mira = pJu.clone().lerp(pApo, lerp(0.2, 0.55, u)), dist = lerp(900, 1500, u);
        nieblaV(dist); camV(mira.clone().add(V3(lerp(-dist * 0.45, -dist * 0.2, u), dist * 0.55, dist * 0.7)), mira, 42);
        ver(R_.opinas, t, ini('cierre') - 0.1, w('cierre_0', 'si') - 0.05, 0, 0.62);
        ver(R_.yoFirmo, t, w('cierre_0', 'si') - 0.05, w('cierre_0', 'te') - 0.05, 0, 0.6);
        ver(R_.comenta, t, w('cierre_0', 'te') - 0.05, DUR + 1, 0, 0.62);
        acab.pintar(valle.esc, valle.cam, cuadro, dist * 0.7, dist * 2.6);
        valleLuz(false);
      }
    },
  };
}
