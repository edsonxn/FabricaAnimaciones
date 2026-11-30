// Paloma procedural con rig propio (30-nov-2026): cabeceo real «hold-and-thrust» (la cabeza se queda fija en el
// mundo y luego da el empujón), pasos sincronizados con el cabeceo, resortes en cabeza/cola/cuerpo, squash & stretch,
// alas con bisagra (plegada ⇄ abierta + aleteo), párpados (parpadeo, mirada de «ni modo», tic), pupilas que se dilatan
// y apuntan a un punto. Adelante = +Z local, arriba = +Y. 1 unidad ≈ 18 cm.
import * as THREE from 'three';
import { Resorte, Resorte3, toon, conContorno, elip, entre, GEO, V3, clamp, lerp, salida, azar } from './comun.js';

export const PALETAS = {
  bravia: { cuerpo: 0x8e97ad, cabeza: 0x7f889f, cuello: 0x5c9b8b, pecho: 0x8b78aa, ala: 0xa3acbf, barra: 0x2b2e3b,
    punta: 0x3b4050, cola: 0x8a93a9, banda: 0x30343f, pata: 0xe46f7d, pico: 0x3e3839, cera: 0xefede4, iris: 0xf28a1e },
  blanca: { cuerpo: 0xeeeae2, cabeza: 0xf3f0ea, cuello: 0xe6e2da, pecho: 0xe9e4dc, ala: 0xf5f2ec, barra: 0xd8d2c8,
    punta: 0xcfc8bd, cola: 0xeae6de, banda: 0xd6d0c6, pata: 0xe46f7d, pico: 0xe2b9a8, cera: 0xffffff, iris: 0xd9661a },
  cafe: { cuerpo: 0x9b6f55, cabeza: 0x8a6049, cuello: 0x7a8e5e, pecho: 0xa77a5e, ala: 0xb48466, barra: 0x5a3a2a,
    punta: 0x4d3426, cola: 0x8c644d, banda: 0x4a3124, pata: 0xd9707a, pico: 0x4a3a33, cera: 0xefe6da, iris: 0xe9861f },
  oscura: { cuerpo: 0x4b4f5e, cabeza: 0x3f4352, cuello: 0x3f7d72, pecho: 0x6a4f86, ala: 0x5a5f70, barra: 0x1d1f27,
    punta: 0x23252e, cola: 0x494d5c, banda: 0x1c1e25, pata: 0xd8616f, pico: 0x2c2829, cera: 0xd9d6cc, iris: 0xf0a020 },
  pinta: { cuerpo: 0xc9c3ba, cabeza: 0x8d8478, cuello: 0x6f8f80, pecho: 0xb3a8a0, ala: 0xd8d2ca, barra: 0x6a5f55,
    punta: 0x5b5148, cola: 0x9c9388, banda: 0x4f463e, pata: 0xe46f7d, pico: 0x463d3a, cera: 0xefede4, iris: 0xf28a1e },
  cuervo: { cuerpo: 0x3a4255, cabeza: 0x343b4d, cuello: 0x3d4659, pecho: 0x3b4356, ala: 0x434c61, barra: 0x434c61,
    punta: 0x2a2f3c, cola: 0x343a49, banda: 0x2c313d, pata: 0x2a2b30, pico: 0x1e1f25, cera: 0x343b4d, iris: 0xe3dcc8 },
  zanate: { cuerpo: 0x2c2748, cabeza: 0x2e2c55, cuello: 0x3a3478, pecho: 0x302b5a, ala: 0x262a4c, barra: 0x262a4c,
    punta: 0x1c1e33, cola: 0x24264a, banda: 0x1e2040, pata: 0x1c1c22, pico: 0x16161c, cera: 0x2e2c55, iris: 0xf7e35a },
};

const NEGRO = new THREE.MeshBasicMaterial({ color: 0x0b0a0f });
const BLANCO = new THREE.MeshBasicMaterial({ color: 0xffffff });
const LADOS = [-1, 1];
const _a = V3(), _b = V3(), _c = V3(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _m = new THREE.Matrix4();
const Z = V3(0, 0, 1);

export class Paloma {
  constructor(escena, { paleta = 'bravia', x = 0, z = 0, yaw = 0, g = 0.0032, semilla = 1, escala = 1, picoL = 0.25, picoR = 0.065, cera = true, colaL = 1 } = {}) {
    const P = typeof paleta === 'string' ? PALETAS[paleta] : paleta;
    const m = c => toon(c);
    this.escena = escena; this.g = g; this.rnd = azar(semilla); this.esc = escala;
    this.raiz = new THREE.Group(); escena.add(this.raiz);
    this.cuerpoG = new THREE.Group(); this.raiz.add(this.cuerpoG);
    this.raiz.scale.setScalar(escala);
    // cuerpo y pecho
    elip(this.cuerpoG, m(P.cuerpo), [0.62, 0.55, 0.85], [0, 0.75, -0.05], g);
    elip(this.cuerpoG, m(P.pecho), [0.5, 0.44, 0.45], [0, 0.84, 0.45], g);
    // alas
    this.alas = LADOS.map(s => {
      const piv = new THREE.Group(); piv.position.set(0.5 * s, 1.0, 0.26); piv.rotation.order = 'ZYX'; this.cuerpoG.add(piv);
      const inn = new THREE.Group(); piv.add(inn);
      elip(inn, m(P.ala), [0.14, 0.36, 0.8], [0, -0.08, -0.5], g);
      for (const [zb, yb] of [[-0.5, -0.1], [-0.74, -0.13]]) {
        const b = elip(inn, m(P.barra), [0.05, 0.34, 0.042], [0.098 * s, yb, zb], 0); b.rotation.x = -0.55; }
      elip(inn, m(P.punta), [0.11, 0.25, 0.4], [0, -0.13, -1.12], g);
      return { piv, inn, s };
    });
    // cola
    this.cola = new THREE.Group(); this.cola.position.set(0, 0.82, -0.75); this.cuerpoG.add(this.cola);
    this.colaM = new THREE.Group(); this.cola.add(this.colaM);
    elip(this.colaM, m(P.cola), [0.27, 0.06, 0.45 * colaL], [0, -0.02, -0.38 * colaL], g);
    elip(this.colaM, m(P.banda), [0.28, 0.065, 0.11], [0, -0.02, -0.74 * colaL], 0);
    // cabeza (vive en el mundo: así puede quedarse fija mientras el cuerpo avanza)
    this.cabeza = new THREE.Group(); escena.add(this.cabeza); this.cabeza.scale.setScalar(escala);
    this.cabezaM = new THREE.Group(); this.cabeza.add(this.cabezaM); this.cabeza.rotation.order = 'YXZ';
    elip(this.cabezaM, m(P.cabeza), [0.27, 0.28, 0.33], [0, 0, 0], g);
    this.picoG = new THREE.Group(); this.picoG.position.set(0, -0.04, 0.25); this.cabezaM.add(this.picoG);
    const pico = new THREE.Mesh(GEO.cono, m(P.pico)); pico.scale.set(picoR, picoL, picoR * 0.8); pico.rotation.x = Math.PI / 2;
    pico.position.set(0, 0.012, picoL * 0.5); pico.castShadow = true; conContorno(pico, g); this.picoG.add(pico);
    this.picoInf = new THREE.Group(); this.picoInf.position.set(0, -0.006, 0); this.picoG.add(this.picoInf);
    const inf = new THREE.Mesh(GEO.cono, m(P.pico)); inf.scale.set(picoR * 0.85, picoL * 0.85, picoR * 0.5); inf.rotation.x = Math.PI / 2;
    inf.position.set(0, -0.01, picoL * 0.42); inf.castShadow = true; conContorno(inf, g * 0.8); this.picoInf.add(inf);
    this.picoSup = pico;
    if (cera) elip(this.cabezaM, m(P.cera), [0.055, 0.032, 0.06], [0, 0.0, 0.3], g * 0.6);
    this.ojos = LADOS.map(s => {
      const o = new THREE.Group(); o.position.set(0.155 * s, 0.075, 0.15); o.rotation.y = s * 0.78;
      this.cabezaM.add(o);
      elip(o, m(P.iris), [0.105, 0.105, 0.105], [0, 0, 0], g * 0.8, false);
      const pg = new THREE.Group(); o.add(pg);
      const pu = new THREE.Mesh(GEO.esfera, NEGRO); pu.scale.set(0.05, 0.05, 0.04); pu.position.set(0, 0, 0.07); pg.add(pu);
      const br = new THREE.Mesh(GEO.esfera, BLANCO); br.scale.setScalar(0.013); br.position.set(0.028 * s, 0.034, 0.088); o.add(br);
      const lid = new THREE.Mesh(new THREE.SphereGeometry(0.115, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2),
        toon(P.cabeza, { side: THREE.DoubleSide }));
      o.add(lid);
      const lidB = new THREE.Mesh(lid.geometry, lid.material); lidB.rotation.x = Math.PI; o.add(lidB);   // párpado de abajo
      return { o, pg, pu, lid, lidB, s };
    });
    // cuello (cápsula estirable)
    this.cuello = new THREE.Mesh(GEO.capsula, m(P.cuello)); this.cuello.castShadow = true; conContorno(this.cuello, g);
    escena.add(this.cuello);
    // patas y dedos
    const mp = m(P.pata);
    this.patas = LADOS.map(s => {
      const pata = new THREE.Mesh(GEO.capsula, mp); pata.castShadow = true; conContorno(pata, g * 0.8); escena.add(pata);
      const pie = new THREE.Group(); escena.add(pie); pie.scale.setScalar(escala);
      for (const [ang, L] of [[-0.55, 0.17], [0, 0.2], [0.55, 0.17], [Math.PI, 0.11]]) {
        const d = new THREE.Mesh(GEO.capsula, mp); d.castShadow = true;
        d.scale.set(0.028, L / 3, 0.028); d.rotation.order = 'YXZ'; d.rotation.set(Math.PI / 2, ang, 0);
        d.position.set(Math.sin(ang) * L * 0.5, 0.025, Math.cos(ang) * L * 0.5); conContorno(d, g * 0.7); pie.add(d);
      }
      return { s, pata, pie, pos: V3(), de: V3(), a: V3(), u: 1, dur: 0.11, yaw: 0, alzar: 0.12 };
    });
    // ---- estado ----
    this.pos = V3(x, 0, z); this.yaw = yaw; this.vel = 0; this.y = 0;
    this.meta = V3(x, 0, z); this.velMax = 1.2; this.yawMeta = null; this.modo = 'suelo';
    this.rYaw = new Resorte(3.2, 0.75, 0, yaw);
    this.sq = new Resorte(3.2, 0.28, 0, 1); this.sqMeta = 1;
    this.lean = new Resorte(2.5, 0.5, 0, 0);
    this.colaR = new Resorte(4, 0.25, 0, 0);
    this.abrir = new Resorte(5, 0.6, 0, 0); this.abrirMeta = 0; this.aleteo = 0; this.fase = 0; this.alaFrec = 9;
    this.mirarA = null; this.mirarLado = 0; this.ladeo = 0;
    this.hYaw = new Resorte(7, 0.62, 0, yaw); this.hPitch = new Resorte(7, 0.62, 0, 0); this.hRoll = new Resorte(5, 0.5, 0, 0);
    this.off = V3(); this.offR = new Resorte3(9, 0.7, 0, V3());
    this.pupila = 1; this.rPup = new Resorte(5, 0.4, 0, 1); this.mirarOjo = null;
    this.parpadoBase = 0; this.tic = 0; this.parpProx = 1 + this.rnd() * 2; this.parpT = -9; this.parpForz = [];
    this.picoteo = []; this.empuje = false; this.empT = 0; this.empDe = V3(); this.pieSig = 0;
    this.salto = null; this.feliz = 0; this.parpado = 0; this.suelo = 0; this.balanceo = 0; this.picoAbre = 0; this.rPico = new Resorte(9, 0.5, 0, 0); this.rBal = new Resorte(3, 0.2, 0, 0); this.t = 0; this.erizo = 0;
    this.raiz.position.copy(this.pos); this.raiz.rotation.y = yaw; this.raiz.updateMatrixWorld(true);
    this.cabezaW = this.raiz.localToWorld(V3(0, 1.48, 0.62)); this.rCab = new Resorte3(6, 0.6, 0, this.cabezaW);
    for (const p of this.patas) { p.pos.copy(this.raiz.localToWorld(V3(0.17 * p.s, 0, 0.05))); p.pos.y = 0; p.yaw = yaw; }
    this.actualizarMallas();
  }

  // ---------- órdenes del director ----------
  ir(x, z, vel = 1.2) { this.meta.set(x, 0, z); this.velMax = vel; this.modo = 'suelo'; }
  picar(t) { this.picoteo.push(t); }
  parpadear(t, dur = 0.16) { this.parpForz.push([t, dur]); }
  saltar(t, a, b, altura, dur, sueloFin) { this.salto = { t0: t, a: a.clone(), b: b.clone(), h: altura, dur, s0: this.suelo, s1: sueloFin ?? this.suelo }; this.modo = 'salto'; }
  volarExterno(on) { this.modo = on ? 'externo' : 'suelo'; if (!on) { this.meta.copy(this.pos); this.meta.y = 0; this.rYaw.fijar(this.yaw); this.aterrizar(); } }

  adelante(v = V3()) { return v.set(Math.sin(this.yaw), 0, Math.cos(this.yaw)); }

  paso(t, dt) {
    this.t = t;
    const fwd = this.adelante(_a.clone());
    let enSuelo = true;
    // ---- locomoción ----
    if (this.modo === 'suelo') {
      const dx = this.meta.x - this.pos.x, dz = this.meta.z - this.pos.z, d = Math.hypot(dx, dz);
      const deseada = d > 0.03 ? Math.min(this.velMax, d * 2.6 + 0.25) : 0;
      const ac = deseada > this.vel ? 9 : 14;
      this.vel += clamp(deseada - this.vel, -ac * dt, ac * dt);
      let yawObj = this.rYaw.y;
      if (d > 0.15) yawObj = Math.atan2(dx, dz); else if (this.yawMeta !== null) yawObj = this.yawMeta;
      while (yawObj - this.rYaw.y > Math.PI) yawObj -= 2 * Math.PI;
      while (yawObj - this.rYaw.y < -Math.PI) yawObj += 2 * Math.PI;
      this.yaw = this.rYaw.paso(yawObj, dt);
      this.adelante(fwd);
      const giro = Math.abs(yawObj - this.yaw);
      this.pos.addScaledVector(fwd, this.vel * dt * (giro > 1.2 ? 0.3 : 1));
      this.y = Math.max(0, this.y - dt * 6);
    } else if (this.modo === 'salto') {
      const S = this.salto, u = clamp((t - S.t0) / S.dur, 0, 1);
      this.pos.lerpVectors(S.a, S.b, u); this.suelo = lerp(S.s0, S.s1, u); this.y = 4 * S.h * u * (1 - u); enSuelo = false;
      this.vel = 0;
      if (u >= 1) { this.modo = 'suelo'; this.y = 0; this.meta.copy(this.pos); this.sq.yd = -9; this.aterrizar(); }
    } else { enSuelo = this.y < 0.02; this.vel = 0; }
    // ---- cuerpo: squash/stretch, inclinación, rebote ----
    const vy = this.modo === 'salto' ? (4 * this.salto.h * (1 - 2 * clamp((t - this.salto.t0) / this.salto.dur, 0, 1))) / this.salto.dur : 0;
    const sqM = this.modo === 'salto' ? 1 + clamp(Math.abs(vy) * 0.05, 0, 0.22) : this.sqMeta;
    const s = clamp(this.sq.paso(sqM, dt), 0.55, 1.5);
    this.cuerpoG.scale.set(1 / Math.sqrt(s), s, 1 / Math.sqrt(s));
    const lean = this.lean.paso(clamp(this.vel * 0.09, 0, 0.3) + (this.modo === 'salto' ? -0.25 : 0), dt);
    const bob = this.empuje ? 0.035 * Math.sin(Math.PI * clamp(this.empT / 0.075, 0, 1)) : 0;
    this.raiz.position.set(this.pos.x, this.suelo + this.y + bob, this.pos.z);
    this.raiz.rotation.set(lean, this.yaw, this.rBal.paso(this.balanceo, dt), 'YXZ');
    const ap = this.rPico.paso(this.picoAbre, dt); this.picoInf.rotation.x = ap * 0.65; this.picoSup.rotation.x = Math.PI / 2 - ap * 0.12;
    this.raiz.updateMatrixWorld(true);
    this.cola.rotation.x = -0.12 + (this.colaArriba || 0) + this.colaR.paso(-vy * 0.04 + (this.empuje ? 0.12 : 0), dt);
    this.colaM.rotation.y = this.feliz * 0.35 * Math.sin(t * 22);
    this.colaM.scale.x = 1 + this.abrir.y * 0.7;
    // ---- alas ----
    const a = clamp(this.abrir.paso(this.modo === 'salto' ? 1 : this.abrirMeta, dt), 0, 1.1);
    this.fase += dt * 2 * Math.PI * this.alaFrec;
    for (const w of this.alas) {
      const fl = a * (0.25 + (0.5 + this.aleteo) * Math.sin(this.fase)) + this.erizo * 0.12 * Math.sin(t * 60 + w.s);
      w.piv.rotation.set(0, w.s * 0.06 - w.s * a * 1.45, w.s * (-0.05 + fl));
      w.inn.rotation.z = w.s * a * 1.35; w.inn.scale.z = 1 + 0.35 * a;
    }
    // ---- cabeza ----
    const pk = this.picoteoAhora(t);
    const offL = V3(0, -pk * 1.05 + (s - 1) * 1.2, pk * 0.42 + (1 - s) * 0.25).add(this.offR.paso(this.off, dt));
    const reposo = this.raiz.localToWorld(V3(0, 1.48, 0.62).add(offL));
    const caminando = this.modo === 'suelo' && this.vel > 0.12 && !pk;
    if (caminando) {
      const lead = 0.1 + this.vel * 0.035, lag = 0.09 + this.vel * 0.04;
      const rel = _b.subVectors(this.cabezaW, reposo), adel = rel.dot(fwd);
      if (!this.empuje && adel < -lag) { this.empuje = true; this.empT = 0; this.empDe.copy(this.cabezaW); this.darPaso(fwd); }
      if (this.empuje) {
        this.empT += dt; const u = clamp(this.empT / 0.075, 0, 1);
        this.cabezaW.lerpVectors(this.empDe, _c.copy(reposo).addScaledVector(fwd, lead), salida(u));
        if (u >= 1) this.empuje = false;
      } else this.cabezaW.copy(reposo).addScaledVector(fwd, adel);
      this.rCab.fijar(this.cabezaW);
    } else {
      this.empuje = false;
      this.cabezaW.copy(this.rCab.paso(reposo, dt));
    }
    // orientación: mirar a un punto (con un ojo si mirarLado ≠ 0)
    let yawObj = this.yaw, pitObj = 0.1 + pk * 1.1;
    if (this.mirarA) {
      const d = _b.subVectors(this.mirarA, this.cabezaW);
      let rel = Math.atan2(d.x, d.z) + this.mirarLado - this.yaw;
      while (rel > Math.PI) rel -= 2 * Math.PI; while (rel < -Math.PI) rel += 2 * Math.PI;
      yawObj = this.yaw + clamp(rel, -1.9, 1.9);
      pitObj = clamp(-Math.atan2(d.y, Math.hypot(d.x, d.z)), -0.7, 0.9) + pk * 1.1;
    }
    while (yawObj - this.hYaw.y > Math.PI) yawObj -= 2 * Math.PI; while (yawObj - this.hYaw.y < -Math.PI) yawObj += 2 * Math.PI;
    this.cabeza.position.copy(this.cabezaW);
    this.cabeza.rotation.set(this.hPitch.paso(pitObj, dt), this.hYaw.paso(yawObj, dt), this.hRoll.paso(this.ladeo, dt));
    // ---- pies ----
    for (const p of this.patas) {
      if (!enSuelo || this.modo === 'externo' && this.y > 0.05) {
        p.pos.copy(this.raiz.localToWorld(V3(0.15 * p.s, 0.3, -0.12))); p.u = 1; p.yaw = this.yaw; continue;
      }
      if (p.u < 1) {
        p.u = clamp(p.u + dt / p.dur, 0, 1);
        p.pos.lerpVectors(p.de, p.a, salida(p.u)); p.pos.y = this.suelo + p.alzar * Math.sin(Math.PI * p.u);
        if (p.u >= 1) p.yaw = this.yaw;
      } else if (!caminando && this.otroPie(p).u >= 1) {
        const des = this.raiz.localToWorld(V3(0.17 * p.s, 0, 0.05)); des.y = this.suelo;
        if (Math.abs(p.pos.y - this.suelo) > 0.02) p.pos.y = this.suelo;
        if (des.distanceTo(p.pos) > 0.16 || Math.abs(this.yaw - p.yaw) > 0.5) this.moverPie(p, des, 0.1);
      }
    }
    // ---- ojos ----
    this.rPup.paso(this.pupila, dt);
    if (t > this.parpProx) { this.parpForz.push([t, 0.14]); this.parpProx = t + 1.8 + this.rnd() * 3; }
    let pp = this.parpadoBase;
    for (const [t0, d] of this.parpForz) { const u = (t - t0) / d; if (u > 0 && u < 1) pp = Math.max(pp, Math.sin(Math.PI * u)); }
    if (this.tic) pp = clamp(pp + this.tic * (0.5 + 0.5 * Math.sin(t * 95)) * (Math.sin(t * 13) > 0 ? 1 : 0.2), 0, 1);
    this.parpado = pp;
    this.actualizarMallas();
  }

  picoteoAhora(t) {
    let v = 0;
    for (const t0 of this.picoteo) { const u = (t - t0) / 0.26; if (u > 0 && u < 1) v = Math.max(v, u < 0.35 ? salida(u / 0.35) : 1 - (u - 0.35) / 0.65); }
    return v;
  }
  otroPie(p) { return this.patas[p === this.patas[0] ? 1 : 0]; }
  moverPie(p, a, dur = 0.11) { p.de.copy(p.pos); p.de.y = this.suelo; p.a.copy(a); p.a.y = this.suelo; p.u = 0; p.dur = dur; }
  darPaso(fwd) {
    const p = this.patas[this.pieSig]; this.pieSig ^= 1;
    const des = this.raiz.localToWorld(V3(0.17 * p.s, 0, 0.05)); des.y = 0;
    des.addScaledVector(fwd, 0.1 + this.vel * 0.12);
    this.moverPie(p, des, clamp(0.16 - this.vel * 0.02, 0.07, 0.14));
  }
  aterrizar() {
    for (const p of this.patas) { const d = this.raiz.localToWorld(V3(0.17 * p.s, 0, 0.05)); p.pos.set(d.x, this.suelo, d.z); p.u = 1; p.yaw = this.yaw; }
  }

  actualizarMallas() {
    // cuello: de la base (en el cuerpo) a la nuca
    const base = this.raiz.localToWorld(V3(0, 1.02, 0.38));
    _q.setFromEuler(this.cabeza.rotation);
    const nuca = V3(0, -0.1, -0.06).multiplyScalar(this.esc).applyQuaternion(_q).add(this.cabezaW);
    entre(this.cuello, base, nuca, 0.235 * this.esc, 0.25 * this.esc);
    // patas
    for (const p of this.patas) {
      const cadera = this.raiz.localToWorld(V3(0.17 * p.s, 0.5, 0.06));
      const tobillo = _b.copy(p.pos); tobillo.y += 0.05 * this.esc;
      entre(p.pata, cadera, tobillo, 0.048 * this.esc, 0.1 * this.esc);
      p.pie.position.copy(p.pos); p.pie.rotation.y = p.yaw;
    }
    // ojos: dilatación, párpados, mirada
    const sp = clamp(this.rPup.y, 0.35, 1.5);
    this.cabeza.updateMatrixWorld(true);
    for (const o of this.ojos) {
      o.pu.scale.set(0.05 * sp, 0.05 * sp, 0.04);
      o.lid.rotation.x = -Math.PI / 2 + this.parpado * Math.PI * 0.62;
      o.lidB.rotation.x = Math.PI + Math.PI / 2 - this.parpado * Math.PI * 0.38;
      if (this.mirarOjo) {
        o.o.updateMatrixWorld(true);
        const loc = o.o.worldToLocal(_c.copy(this.mirarOjo)).normalize();
        const ang = Math.acos(clamp(loc.z, -1, 1)), lim = 0.55;
        if (ang > lim) { const k = Math.sin(lim) / Math.max(1e-4, Math.hypot(loc.x, loc.y)); loc.set(loc.x * k, loc.y * k, Math.cos(lim)); }
        o.pg.quaternion.setFromUnitVectors(Z, loc);
      } else o.pg.quaternion.identity();
    }
  }
}
