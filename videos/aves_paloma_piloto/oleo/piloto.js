// PILOTO «Aves conscientes» · la paloma blanca cuenta cómo ve (30-nov-2026). Óleo por código (muestra D).
// Todas las tomas se anclan a palabras de ../timeline.json (la voz manda): w('campo_2', 13) = inicio de «30».
import * as THREE from 'three';
import { V3, suave, tramo, lerp, clamp, azar, salida, ruido1, lienzo } from './comun.js';
import { Paloma } from './paloma.js';
import { Pintura } from './pintura.js';
import { crearMundo, Persona, Gato, Halcon, texCuadros, lam, HP, FAROL, BANCA1, BANCA2, JARDIN } from './mundo.js';

const TL = await (await fetch('../timeline.json')).json();
export const DUR = Math.round(TL.total * 30) / 30;
const FR = {}, ES = {};
for (const e of TL.escenas) { ES[e.id] = e; for (const f of e.frases) FR[f.key] = f; }
const w = (k, i) => FR[k].words[i].s, we = (k, i) => FR[k].words[i].e;
const B = 0.4, R2D = Math.PI / 180;
const DA = V3(Math.sin(-75 * R2D), 0, Math.cos(-75 * R2D));     // fóvea del ojo izquierdo (lado −x): 75° del frente
const CHASER_H = 7, CHASER_P = 7 * 1.25;

const TOMAS = [
  ['gancho', 0], ['reloj', w('gancho_1', 0) - 0.15], ['ojo', w('gancho_1', 7) - 0.1], ['pasante', w('gancho_1', 9) - 0.05],
  ['domo', ES.campo.t0], ['nino', w('campo_1', 10) - 0.1], ['bino', w('campo_2', 0) - 0.1], ['usted', w('campo_3', 0) - 0.1],
  ['zonas', ES.zonas.t0], ['lejos', w('zonas_0', 6) - 0.1], ['cerca', w('zonas_1', 0) - 0.1],
  ['flores', ES.uv.t0], ['paletas', w('uv_1', 0) - 0.15], ['plazaUV', w('uv_2', 0) - 0.1], ['pena', w('uv_2', 16) - 0.12],
  ['camina', ES.cabeceo.t0], ['lenta', w('cabeceo_1', 0) - 0.1], ['pov', w('cabeceo_2', 0) - 0.1], ['caminadora', w('cabeceo_2', 7) - 0.1],
  ['foco', ES.parpadeo.t0], ['mentira', w('parpadeo_0', 9) - 0.12], ['tablero', w('parpadeo_1', 0) - 0.1], ['aburre', w('parpadeo_1', 9) - 0.1],
  ['acuerdo', ES.memoria.t0], ['corretea', w('memoria_1', 0) - 0.1], ['manana', w('memoria_1', 8) - 0.1], ['sabe', w('memoria_1', 15) - 0.1],
  ['atras', ES.cierre.t0], ['oigo', w('cierre_0', 7) - 0.1],
].map(([id, t0], i, a) => ({ id, t0, t1: i + 1 < a.length ? a[i + 1][1] : 1e9 }));
const toma = t => { let k = 0; while (k + 1 < TOMAS.length && t >= TOMAS[k + 1].t0) k++; return TOMAS[k]; };

// sector plano (abanico) en XZ centrado en +Z local
function sector(R, semi, n = 48) {
  const p = [0, 0, 0];
  for (let i = 0; i <= n; i++) { const a = -semi + 2 * semi * i / n; p.push(Math.sin(a) * R, 0, Math.cos(a) * R); }
  const idx = []; for (let i = 1; i <= n; i++) idx.push(0, i, i + 1);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(idx); return g;
}

export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const post = new Pintura(renderer, W, H, { radio: 6 });
  const hud = post.conHud(W, H), ctx = hud.ctx;
  const U = post.matF.uniforms;
  const esc = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(40, W / H, 0.05, 400);
  const M = crearMundo(esc);
  const relleno = new THREE.DirectionalLight(0xffe6c8, 1.1); relleno.position.set(8, 14, 40); esc.add(relleno);   // la blanca a contraluz se veía gris
  const r = azar(7);
  const camUlt = V3(0, 2, 20);

  // ---- la blanca y su parvada de suelo ----
  const P = new Paloma(esc, { paleta: 'blanca', x: HP.x, z: HP.z, yaw: 0, g: 0, semilla: 4, escala: B });
  let hT = 0, hK = 1;                                  // reloj propio de la blanca (cámara lenta del cabeceo)
  const grupo = ['bravia', 'cafe', 'oscura', 'pinta', 'bravia', 'oscura', 'cafe', 'bravia', 'pinta'].map((pal, i) =>
    ({ P: new Paloma(esc, { paleta: pal, x: 0, z: 0, yaw: r() * 6, g: 0, semilla: 11 + i, escala: 0.36 + 0.05 * r() }), prox: r() * 2, vuela: null }));
  const fwd = () => V3(Math.sin(P.yaw), 0, Math.cos(P.yaw));
  const lado = s => V3(s * Math.cos(P.yaw), 0, -s * Math.sin(P.yaw));
  const ojo = s => P.ojos[s < 0 ? 0 : 1].o.getWorldPosition(V3());
  function colocar(Q, x, z, yaw, suelo = 0) {
    Q.modo = 'suelo'; Q.salto = null; Q.y = 0; Q.vel = 0; Q.suelo = suelo; Q.balanceo = 0;
    Q.pos.set(x, 0, z); Q.meta.set(x, 0, z); Q.yaw = yaw; Q.yawMeta = null;
    Q.rYaw.fijar(yaw); Q.hYaw.fijar(yaw); Q.hPitch.fijar(0.1); Q.hRoll.fijar(0); Q.ladeo = 0;
    Q.abrirMeta = 0; Q.abrir.fijar(0); Q.aleteo = 0; Q.empuje = false; Q.picoteo = []; Q.mirarA = null; Q.mirarLado = 0;
    Q.parpadoBase = 0; Q.pupila = 1; Q.tic = 0; Q.picoAbre = 0; Q.off.set(0, 0, 0); Q.sqMeta = 1; Q.sq.fijar(1); Q.lean.fijar(0);
    Q.raiz.position.set(x, suelo, z); Q.raiz.rotation.set(0, yaw, 0); Q.raiz.updateMatrixWorld(true);
    Q.cabezaW.copy(Q.raiz.localToWorld(V3(0, 1.48, 0.62))); Q.rCab.fijar(Q.cabezaW); Q.aterrizar();
  }
  function repartir(c, R, evitar = [], Rmin = 0) {
    for (const b of grupo) { b.vuela = null; b.mirar = null; let x, z, k = 0;
      do { const a = r() * 6.283, d = Rmin + (R - Rmin) * Math.sqrt(r()); x = c.x + Math.cos(a) * d; z = c.z + Math.sin(a) * d; k++; }
      while (k < 40 && (evitar.some(e => Math.hypot(e.x - x, e.z - z) < (e.r || 1.3)) || grupo.some(o => o !== b && o.P.pos.distanceTo(V3(x, 0, z)) < 0.8)));
      colocar(b.P, x, z, r() * 6.283); b.c = c.clone(); b.R = R; b.Rmin = Rmin; b.evitar = evitar; b.prox = r() * 1.2; }
  }
  function volar(Q, desde, vel = 3) {
    const d = V3(Q.pos.x - desde.x, 0, Q.pos.z - desde.z).normalize();
    Q.volarExterno(true); Q.abrirMeta = 1; Q.aleteo = 1; Q.alaFrec = 9;
    return { v: d.multiplyScalar(vel * (0.8 + 0.4 * r())).setY(2.4 + r() * 1.5) };
  }
  function pasoGrupo(t, dt) {
    for (const b of grupo) {
      const Q = b.P;
      if (b.vuela) { Q.pos.x += b.vuela.v.x * dt; Q.pos.z += b.vuela.v.z * dt; Q.y += b.vuela.v.y * dt; Q.yaw = Math.atan2(b.vuela.v.x, b.vuela.v.z); }
      else if (b.mirar) { Q.mirarA = b.mirar(); Q.meta.copy(Q.pos); }
      else if (t > b.prox && b.c) {
        if (r() < 0.55) Q.picar(t + 0.05);
        else { let x, z, k = 0;
          do { const a = r() * 6.283, d = b.Rmin + (b.R - b.Rmin) * Math.sqrt(r()); x = b.c.x + Math.cos(a) * d; z = b.c.z + Math.sin(a) * d; k++; }
          while (k < 30 && b.evitar.some(e => Math.hypot(e.x - x, e.z - z) < (e.r || 1.3)));
          Q.ir(x, z, 0.45 + r() * 0.4); }
        b.prox = t + 0.7 + r() * 1.8;
      }
      Q.paso(t, dt);
    }
  }

  // ---- personas, gato, halcón ----
  const pasante = new Persona(esc, { torso: 0x3f6f9a, pantalon: 0x34384a, pelo: 0x3a2a1e }).conCelular();
  const nino = new Persona(esc, { h: 2.2, torso: 0xc8483a, pantalon: 0x3a5a8a, zapato: 0xeeeeee, gorra: 0x2a5aa0, piel: 0xc98f68 });
  const barrendero = new Persona(esc, { torso: 0xe0782a, pantalon: 0x4a4a52, sombrero: 0xd9c08a, piel: 0xb98060 }).conEscoba();
  const senor = new Persona(esc, { torso: 0x3e8a48, pantalon: 0x3b3b44, sombrero: 0x3a2e26, bigote: true, piel: 0xc48a64, ancho: 1.12 });
  const personas = [pasante, nino, barrendero, senor];
  const verde = senor.mT.color.getHex(), cuadros = texCuadros();
  const gato = new Gato(esc, V3(BANCA2.x, 0.95, BANCA2.z), Math.atan2(HP.x - BANCA2.x, HP.z - BANCA2.z));
  const halcon = new Halcon(esc, HP.clone().addScaledVector(DA, 7), 2.0, 13);
  barrendero.pos.copy(HP).addScaledVector(DA, 11.5); barrendero.yaw = Math.atan2(-DA.x, -DA.z) + 0.6;

  // ---- utilería del guion ----
  const mk = (geo, mat, vis = false) => { const m = new THREE.Mesh(geo, mat); m.visible = vis; esc.add(m); return m; };
  const trans = (c, o = 0.35) => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false, side: THREE.DoubleSide });
  // campo visual: domo + piso con el mismo shader
  const uD = { semi: { value: 0 }, gap: { value: 0 }, bino: { value: 0 }, binoC: { value: 0 }, arriba: { value: 0 }, alfa: { value: 1 }, tt: { value: 0 } };
  const matD = new THREE.ShaderMaterial({ uniforms: uD, transparent: true, depthWrite: false, side: THREE.DoubleSide,
    vertexShader: `varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform float semi, gap, bino, binoC, arriba, alfa, tt; varying vec3 vP;
      void main(){ vec3 p = normalize(vP + vec3(0.0, 1e-4, 0.0)); float az = atan(p.x, p.z), a = abs(az), ed = 0.025;
        float dentro = smoothstep(semi + ed, semi - ed, a);
        vec3 col = vec3(1.0, 0.86, 0.45); float al = 0.16 * dentro + arriba * 0.3 * smoothstep(0.5, 0.95, p.y) * dentro;
        al += 0.45 * dentro * smoothstep(0.07, 0.0, abs(a - semi + 0.03));
        float bh = 0.2618;
        float om = smoothstep(semi + ed, semi - ed, az) * smoothstep(-bh - ed, -bh + ed, az);
        float on = smoothstep(-semi - ed, -semi + ed, az) * smoothstep(bh + ed, bh - ed, az);
        float ov = om * on;
        vec3 cb = vec3(1.0, 0.74, 0.3) * om * (1.0 - ov) + vec3(0.45, 0.7, 1.0) * on * (1.0 - ov) + vec3(1.0, 1.0, 0.8) * ov;
        float ab = 0.22 * max(om, on) + ov * (0.25 + 0.4 * binoC) + 0.5 * ov * smoothstep(0.05, 0.0, abs(a - bh));
        col = mix(col, cb, bino); al = mix(al, ab, bino);
        float g = (1.0 - dentro) * gap; col = mix(col, vec3(0.85, 0.18, 0.12), g); al = mix(al, 0.42 * (0.75 + 0.25 * sin(tt * 7.0)), g);
        gl_FragColor = vec4(col, al * alfa); }` });
  const domo = new THREE.Group(); esc.add(domo); domo.visible = false;
  const gDomo = new THREE.SphereGeometry(3.2, 72, 24, 0, Math.PI * 2, 0, Math.PI / 2);
  const gPiso = new THREE.CircleGeometry(3.2, 96); gPiso.rotateX(-Math.PI / 2);
  const mDomo = new THREE.Mesh(gDomo, matD); domo.add(mDomo); const mPiso = new THREE.Mesh(gPiso, matD); mPiso.position.y = 0.02; domo.add(mPiso);
  mDomo.renderOrder = 5; mPiso.renderOrder = 4;
  // campo de la persona
  const campoH = mk(sector(5, Math.PI / 2), trans(0xffe08a, 0.3)); campoH.renderOrder = 4;
  // haces de las dos zonas finas
  const cono = new THREE.ConeGeometry(1, 1, 32, 1, true);
  const hazA = mk(cono, trans(0xffe39a, 0.32)), hazB = mk(cono, trans(0xff9a7a, 0.38));
  const mancha = mk(new THREE.CircleGeometry(0.42, 40).rotateX(-Math.PI / 2), trans(0xffb08a, 0.45));
  const apuntar = (m, de, a, rad) => { const d = V3().subVectors(a, de), L = d.length(); d.normalize();
    m.quaternion.setFromUnitVectors(V3(0, 1, 0), d.clone().negate()); m.position.copy(de).addScaledVector(d, L / 2); m.scale.set(rad, L, rad); };
  const migas = Array.from({ length: 9 }, () => mk(new THREE.SphereGeometry(0.035, 8, 6), lam(0xe8c27a)));
  // destello de conciencia
  const aro = mk(new THREE.TorusGeometry(1, 0.045, 8, 72), trans(0xffe9a8, 0.9));
  // paletas de pintor (conos)
  const forma = new THREE.Shape(); forma.absellipse(0, 0, 0.62, 0.42, 0, Math.PI * 2);
  const hueco = new THREE.Path(); hueco.absellipse(-0.38, -0.12, 0.08, 0.06, 0, Math.PI * 2); forma.holes.push(hueco);
  const gPal = new THREE.ExtrudeGeometry(forma, { depth: 0.03, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.01, bevelSegments: 2 }); gPal.rotateX(-Math.PI / 2);
  const paletas = [0, 1].map(i => { const g = new THREE.Group(); g.visible = false; esc.add(g);
    const m = new THREE.Mesh(gPal, lam(0xc89a62)); m.castShadow = m.receiveShadow = true; g.add(m); return g; });
  const gotas = [];
  const gota = (pal, x, z, col, brillo = false) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.11, 16, 10), brillo ? new THREE.MeshBasicMaterial({ color: col }) : lam(col));
    m.position.set(x, 0.05, z); m.scale.setScalar(0.001); paletas[pal].add(m); gotas.push(m); return m; };
  const gH = [[-0.05, -0.18, 0x3a5cd9], [0.22, -0.02, 0x3fae4a], [0.05, 0.2, 0xd94a3a]].map(([x, z, c]) => gota(0, x, z, c));
  const gP = [[-0.22, -0.2, 0x9b4dff, true], [0.08, -0.22, 0x3a5cd9], [0.3, 0.02, 0x3fae4a], [0.1, 0.24, 0xd94a3a]].map(([x, z, c, b]) => gota(1, x, z, c, b));
  const g5 = gota(1, -0.2, 0.18, 0xbfb6c8); g5.material = trans(0xd8d0e8, 0.45);
  // caminadora
  const cami = new THREE.Group(); cami.visible = false; esc.add(cami); cami.position.set(-0.8, 0, 17.4);
  const texBanda = lienzo(256, 64, (c, w2, h2) => { c.fillStyle = '#2b2b2e'; c.fillRect(0, 0, w2, h2); c.fillStyle = '#4a4a50'; for (let i = 0; i < 8; i++) c.fillRect(i * 32, 0, 8, h2); });
  texBanda.wrapS = THREE.RepeatWrapping; texBanda.repeat.set(3, 1);
  { const mg = lam(0x5a5f66), mo = lam(0x2a2c30);
    const base = new THREE.Mesh(new THREE.BoxGeometry(2.8, 0.22, 1.1), mg); base.position.y = 0.11; cami.add(base);
    const banda = new THREE.Mesh(new THREE.BoxGeometry(2.5, 0.06, 0.82), [mo, mo, new THREE.MeshLambertMaterial({ map: texBanda }), mo, mo, mo]); banda.position.y = 0.26; cami.add(banda);
    for (const z of [-0.5, 0.5]) { const pa = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.9, 8), mg); pa.position.set(1.3, 0.95, z); cami.add(pa);
      const ba = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.4, 8), mg); ba.rotation.z = Math.PI / 2; ba.position.set(0.6, 1.3, z); cami.add(ba); }
    const con = new THREE.Mesh(new THREE.BoxGeometry(0.25, 0.5, 1.15), mo); con.position.set(1.35, 1.95, 0); con.rotation.z = 0.35; cami.add(con);
    const pan = new THREE.Mesh(new THREE.PlaneGeometry(0.4, 0.95), new THREE.MeshBasicMaterial({ color: 0x5ad06a })); pan.position.set(1.2, 1.98, 0); pan.rotation.y = -Math.PI / 2; pan.rotation.x = 0; pan.rotateX(-0.35); cami.add(pan); }
  const TOPE_CAMI = 0.29;
  // tablero de focos (parpadeo)
  const tab = new THREE.Group(); tab.visible = false; esc.add(tab); tab.position.set(0, 0, 17);
  tab.add(new THREE.Mesh(new THREE.BoxGeometry(4.6, 1.7, 0.2), lam(0x5a3a26)).translateY(2.3));
  for (const x of [-1.9, 1.9]) tab.add(new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 1.5, 8), lam(0x3a2a1e)).translateX(x).translateY(0.75));
  const focosT = [0, 1].map(fila => Array.from({ length: 10 }, (_, i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.12, 12, 8), new THREE.MeshBasicMaterial({ color: 0x3a2a20 }));
    m.position.set(-1.25 + i * 0.36, fila ? 1.95 : 2.65, 0.12); tab.add(m); return m; }));
  const TOPE_TAB = 3.15;
  // estela del cabeceo
  const NE = 240, estela = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), new THREE.MeshBasicMaterial({ color: 0xfff1c8 }), NE); estela.count = 0; esc.add(estela);
  let nE = 0, proxE = 0; const _m4 = new THREE.Matrix4();
  const clavo = mk(new THREE.CylinderGeometry(0.008, 0.008, 0.55, 6), new THREE.MeshBasicMaterial({ color: 0xffe08a }));
  // ondas de sonido (cierre)
  const ondas = Array.from({ length: 4 }, () => { const m = mk(new THREE.TorusGeometry(1, 0.07, 6, 128), trans(0xfff0d0, 0.5)); m.rotation.x = Math.PI / 2; return m; });
  const ORIGEN_OIDO = V3(-34, 0.3, -30);

  // ---- tiempo y cámara ----
  let actual = null;
  const ev = new Set(); const una = (k, t, t0) => { if (t >= t0 && !ev.has(k)) { ev.add(k); return true; } return false; };
  const cielo0 = { a: M.cielo.a.value.clone(), b: M.cielo.b.value.clone(), c: M.cielo.c.value.clone() };
  const manana = (on) => { M.cielo.a.value.set(on ? '#7fa6d9' : cielo0.a); M.cielo.b.value.set(on ? '#c4dcf0' : cielo0.b); M.cielo.c.value.set(on ? '#f6ead0' : cielo0.c);
    M.sol.color.set(on ? 0xfff0dc : 0xffb878); M.hemi.color.set(on ? 0xe8f0ff : 0xffd9b0); esc.fog.color.set(on ? 0xdfe6ee : 0xf0b98a); };
  let uvMeta = 0;

  function iniToma(T, t) {
    for (const p of personas) p.raiz.visible = false;
    barrendero.raiz.visible = true;
    domo.visible = false; campoH.visible = false; hazA.visible = hazB.visible = mancha.visible = false; migas.forEach(m => m.visible = false);
    paletas.forEach(p => p.visible = false); cami.visible = false; tab.visible = false; estela.count = 0; nE = 0; clavo.visible = false; aro.visible = false;
    ondas.forEach(o => o.visible = false); hK = 1; uvMeta = 0; M.luzP.intensity = 0; M.focoP.material.color.set(0xffe2a8); U.expo.value = 1;
    const evH = [HP, { x: FAROL.x, z: FAROL.z }, { x: BANCA1.x, z: BANCA1.z, r: 2 }, { x: JARDIN.x, z: JARDIN.z, r: 2.2 }];
    switch (T.id) {
      case 'gancho': colocar(P, HP.x, HP.z, 0); repartir(HP, 5, evH, 1.2); manana(false); break;
      case 'pasante': pasante.raiz.visible = true; pasante.pos.set(-6.8, 0, 19.2); pasante.yaw = Math.PI / 2; pasante.vel = 1.05; pasante.mirar(null); break;
      case 'domo': colocar(P, HP.x, HP.z, 0); P.mirarA = HP.clone().add(V3(0, 0.55, 4)); repartir(HP, 8, evH, 4.2); domo.visible = true; break;
      case 'nino': domo.visible = true; nino.raiz.visible = true; nino.pos.set(HP.x + 0.15, 0, HP.z - 4.2); nino.yaw = 0; nino.vel = 1.3; repartir(HP.clone().add(V3(5, 0, 3)), 3, evH); break;
      case 'bino': domo.visible = true; repartir(HP, 8, evH, 4.2); P.mirarA = HP.clone().add(V3(0, 0.55, 4)); break;
      case 'usted': P.mirarA = null; break;
      case 'zonas': colocar(P, HP.x, HP.z, 0); P.mirarA = HP.clone().add(V3(0, 0.6, 6)); repartir(HP.clone().add(V3(3, 0, -2)), 2.5, evH); break;
      case 'cerca': P.mirarA = HP.clone().addScaledVector(fwd(), 0.6); break;
      case 'flores': { const p = V3(4.0, 0, 14.6), y = Math.atan2(JARDIN.x - p.x, JARDIN.z - p.z); colocar(P, p.x, p.z, y); P.mirarA = JARDIN.clone().setY(1.1); repartir(HP, 3.5, evH); break; }
      case 'paletas': { paletas.forEach(p => p.visible = true); const sq = BANCA1.clone().setY(0.95);
        paletas[0].position.copy(sq).add(V3(-1.05, 0.0, 0.02)); paletas[1].position.copy(sq).add(V3(0.25, 0, 0.02)); paletas[0].rotation.y = 0.15; paletas[1].rotation.y = -0.1;
        colocar(P, BANCA1.x + 1.35, BANCA1.z + 0.05, -Math.PI / 2 - 0.25, 0.95); P.mirarA = paletas[1].position.clone(); gotas.forEach(g => g.scale.setScalar(0.001)); break; }
      case 'plazaUV': colocar(P, HP.x, HP.z, 0.5); P.mirarA = null; pasante.raiz.visible = true; pasante.pos.set(-5, 0, 19.5); pasante.yaw = Math.PI / 2; pasante.vel = 1.0; repartir(HP, 5, evH, 1.2); uvMeta = 3; break;
      case 'pena': uvMeta = 3; break;
      case 'camina': colocar(P, -3.6, 14.8, Math.PI / 2); P.ir(4.6, 14.8, 0.95); repartir(V3(0, 0, 10.2), 2.6, evH); break;
      case 'lenta': hK = 0.2; T.x0 = P.pos.x + 0.35; break;
      case 'pov': hK = 0.55; break;
      case 'caminadora': cami.visible = true; colocar(P, cami.position.x - 0.2, cami.position.z, Math.PI / 2, TOPE_CAMI); break;
      case 'foco': colocar(P, FAROL.x + 0.85, FAROL.z + 1.0, Math.atan2(-0.85, -1.0)); P.mirarA = FAROL.clone().setY(4.4); repartir(HP, 4, evH, 1.5); break;
      case 'mentira': break;
      case 'tablero': tab.visible = true; colocar(P, tab.position.x + 1.45, tab.position.z, -0.25, TOPE_TAB); break;
      case 'aburre': colocar(P, FAROL.x + 0.8, FAROL.z + 1.3, 0.3); pasante.raiz.visible = true; pasante.celular.visible = false; pasante.celular = null;
        pasante.pos.set(FAROL.x - 1.1, 0, FAROL.z + 1.7); pasante.yaw = 0.4; pasante.vel = 0; pasante.mirar(null); pasante.cabezaPitch = 0.1; break;
      case 'acuerdo': colocar(P, HP.x, HP.z, 0); repartir(HP, 5, evH, 1.5); break;
      case 'corretea': repartir(V3(-1.5, 0, 15.8), 3.2, [], 0); colocar(P, 2.4, 13.4, -0.6); senor.raiz.visible = true; senor.pose = 'corre';
        senor.mT.map = null; senor.mT.color.setHex(verde); senor.mT.needsUpdate = true; senor.pos.set(-8.8, 0, 15.0); senor.yaw = Math.PI / 2 + 0.03; senor.vel = 3.4; break;
      case 'manana': manana(true); repartir(V3(-1.5, 0, 15.2), 3.4, [], 0); colocar(P, 2.3, 12.9, -0.9); senor.raiz.visible = true; senor.pose = 'camina';
        senor.mT.map = cuadros; senor.mT.color.setHex(0xffffff); senor.mT.needsUpdate = true; senor.pos.set(-6.6, 0, 18.4); senor.yaw = Math.PI / 2; senor.vel = 0.95; senor.mirar(null); break;
      case 'sabe': senor.raiz.visible = true; break;
      case 'atras': manana(false); colocar(P, HP.x, HP.z, 0); repartir(HP, 5, evH, 1.3); break;
      case 'oigo': break;
    }
  }

  function paso(t, dt) {
    const T = toma(t);
    if (T !== actual) { actual = T; iniToma(T, t); }
    const id = T.id;
    uD.tt.value = t;
    // ---------- guion de la blanca ----------
    if (id === 'gancho') {
      if (una('g1', t, 0.5)) P.picar(hT + 0.0); if (una('g2', t, 1.15)) P.picar(hT);
      if (t > w('gancho_0', 2)) P.mirarA = camUlt.clone();
      if (una('g3', t, w('gancho_0', 5))) P.sq.yd = -3;
    }
    if (id === 'reloj') P.mirarA = M.relojW.clone();
    if (id === 'ojo') {
      P.mirarA = P.cabezaW.clone().addScaledVector(fwd(), 3); P.mirarLado = 0;
      if (una('o1', t, w('gancho_1', 7) + 0.1)) P.parpadear(hT, 0.18);
      if (una('o2', t, w('gancho_1', 8))) { P.pupila = 1.6; P.sq.yd = -5; P.off.set(0, 0.06, -0.05); aro.visible = true; aro.t0 = t; }
      if (una('o3', t, w('gancho_1', 8) + 0.35)) P.off.set(0, 0, 0);
    }
    if (aro.visible) { const u = (t - aro.t0) / 0.9; aro.position.copy(P.cabezaW); aro.lookAt(camUlt); aro.scale.setScalar(0.15 + 2.6 * salida(u)); aro.material.opacity = 0.85 * (1 - u); if (u >= 1) aro.visible = false; }
    if (id === 'pasante') {
      P.mirarA = pasante.cabezaW(); P.mirarLado = 1.35; P.pupila = 1;
      campoH.visible = t > w('gancho_1', 16) - 0.1;
      campoH.position.set(pasante.pos.x, 0.03, pasante.pos.z); campoH.rotation.y = pasante.yaw + pasante.cabeza.rotation.y;
      const k = suave(tramo(t, w('gancho_1', 16) - 0.1, w('gancho_1', 16) + 0.4)), enc = lerp(1, 0.55, suave(tramo(t, w('gancho_1', 18), w('gancho_1', 18) + 0.5)));
      campoH.scale.setScalar(k * enc); campoH.material.opacity = 0.32 * k;
    }
    if (id === 'domo' || id === 'nino' || id === 'bino') {
      const s1 = suave(tramo(t, w('campo_0', 1), w('campo_0', 4) + 0.3)), s2 = suave(tramo(t, w('campo_0', 10), w('campo_0', 12) + 0.2)), s3 = suave(tramo(t, w('campo_0', 13), we('campo_0', 15)));
      uD.semi.value = (110 * s1 + 25 * s2 + 25 * s3) * R2D;
      uD.arriba.value = Math.exp(-Math.pow((t - w('campo_0', 9) - 0.5) / 0.7, 2));
      uD.gap.value = suave(tramo(t, w('campo_1', 4), w('campo_1', 6)));
      uD.bino.value = suave(tramo(t, w('campo_2', 3), w('campo_2', 4)));
      uD.binoC.value = suave(tramo(t, w('campo_2', 8), w('campo_2', 9))) * (0.75 + 0.25 * Math.sin(t * 5));
      uD.alfa.value = id === 'bino' ? 1 : 1;
      mDomo.visible = id === 'domo';
      domo.position.set(P.pos.x, P.suelo, P.pos.z); domo.rotation.y = P.yaw;
      if (id === 'bino') uD.gap.value *= 1 - uD.bino.value;
    }
    if (id === 'nino') {
      if (nino.pos.z > HP.z - 1.55) nino.vel = Math.max(0, nino.vel - dt * 4);
      if (t > w('campo_1', 16)) nino.mirar(P.cabezaW); else nino.mirar(null);
      if (una('n1', t, w('campo_1', 12))) P.picar(hT); if (una('n2', t, w('campo_1', 15))) P.picar(hT);
    }
    if (id === 'usted') {
      if (t > w('campo_3', 8)) { P.mirarA = camUlt.clone(); P.mirarLado = -1.3; } else { P.mirarA = camUlt.clone(); P.mirarLado = 0.25; }
      if (una('u1', t, w('campo_3', 18))) P.parpadoBase = 0.42;
      if (una('u2', t, w('campo_3', 22))) { P.tic = 1; P.off.set(0, 0.02, -0.08); }
      if (una('u3', t, w('campo_3', 22) + 0.45)) { P.tic = 0; }
    }
    if (id === 'zonas' || id === 'lejos' || id === 'cerca') {
      const o = ojo(-1);
      const kA = id === 'zonas' ? suave(tramo(t, w('zonas_0', 3), w('zonas_0', 4))) * 3 : id === 'lejos' ? lerp(3, 26, suave(tramo(t, w('zonas_0', 6), w('zonas_0', 8) + 0.4))) : 0;
      hazA.visible = kA > 0.01; if (hazA.visible) apuntar(hazA, o, o.clone().addScaledVector(DA, kA), 0.04 * kA + 0.02);
      const pB = HP.clone().addScaledVector(fwd(), 0.55).add(V3(-0.05, 0.02, 0));
      const kB = id === 'zonas' ? suave(tramo(t, w('zonas_0', 4), w('zonas_0', 5))) : id === 'cerca' ? 1 : 0;
      hazB.visible = mancha.visible = kB > 0.01;
      if (hazB.visible) { apuntar(hazB, o, o.clone().lerp(pB, kB), 0.36 * kB + 0.01); mancha.position.copy(pB); mancha.scale.setScalar(kB); }
      if (id === 'cerca') {
        P.mirarA = pB.clone(); P.mirarLado = -0.5;
        const tm = w('zonas_1', 12);
        migas.forEach((m, i) => { const a = i * 2.4, d = 0.07 + 0.12 * ((i * 7) % 5) / 5; m.position.set(pB.x + Math.cos(a) * d, 0.03, pB.z + Math.sin(a) * d);
          m.visible = t > tm + i * 0.04 && t < w('zonas_1', 16) + 0.25 + Math.floor(i / 3) * 0.62; });
        [0, 0.62, 1.24, 1.86].forEach((d, i) => { if (una('pk' + i, t, w('zonas_1', 16) + d)) P.picar(hT); });
      }
    }
    if (id === 'flores') {
      if (una('f1', t, w('uv_0', 9) - 0.2)) uvMeta = 3;
    }
    if (id === 'paletas') {
      const pop = (g, t0) => g.scale.setScalar(t < t0 ? 0.001 : Math.max(0.001, salida(tramo(t, t0, t0 + 0.25)) + 0.25 * Math.sin(Math.PI * tramo(t, t0 + 0.1, t0 + 0.45))));
      gH.forEach((g, i) => pop(g, w('uv_1', 3) + i * 0.12));
      gP.slice(1).forEach((g, i) => pop(g, w('uv_1', 7) + i * 0.13));
      pop(gP[0], w('uv_1', 9) - 0.05); gP[0].material.color.setHSL(0.77, 1.0, 0.5 + 0.1 * Math.sin(t * 9));
      pop(g5, w('uv_1', 11)); g5.material.opacity = 0.35 + 0.12 * Math.sin(t * 4);
      if (una('p1', t, w('uv_1', 9))) { P.sqMeta = 1.12; P.sq.yd = -3; }
      if (una('p2', t, w('uv_1', 11))) { P.sqMeta = 1; P.mirarA = camUlt.clone(); P.mirarLado = 1.2; }
    }
    if (id === 'plazaUV') P.mirarA = null;
    if (id === 'pena') {
      if (una('pe0', t, w('uv_2', 16))) uvMeta = 0;
      P.mirarA = camUlt.clone(); P.mirarLado = 0; P.parpadoBase = 0.5; P.pupila = 0.8;
      if (una('pe1', t, w('uv_2', 18))) P.sq.yd = -2.5;
    }
    if (id === 'lenta' || id === 'pov' || (id === 'camina' && t > w('cabeceo_0', 0))) {
      if (id === 'lenta' && hT >= proxE && nE < NE) { proxE = hT + 0.035; _m4.compose(P.cabezaW, new THREE.Quaternion(), V3(0.034, 0.034, 0.034)); estela.setMatrixAt(nE++, _m4); estela.count = nE; estela.instanceMatrix.needsUpdate = true; }
    }
    if (id === 'lenta') {
      const quieta = P.vel > 0.12 && !P.empuje;
      clavo.visible = quieta && t > w('cabeceo_1', 7) - 0.2; clavo.position.copy(P.cabezaW).add(V3(0, 0.42, 0));
    }
    if (id === 'caminadora') {
      texBanda.offset.x = (texBanda.offset.x + dt * 0.55 / 2.5 * 3) % 1;
    }
    if (id === 'foco' || id === 'mentira') {
      const est = id === 'foco' && t > w('parpadeo_0', 7) - 0.1;
      const on = !est || Math.sin(t * 2 * Math.PI * 7) > 0;
      M.focoP.material.color.set(on ? 0xfff6d8 : 0x3a3024); M.luzP.intensity = est ? (on ? 26 : 0) : 14; U.expo.value = est ? (on ? 1.06 : 0.8) : 1;
      if (est) { P.pupila = 1.5 + 0.2 * Math.sin(t * 40); P.off.set(0.02 * Math.sin(t * 31), 0, 0); }
      if (id === 'mentira') { P.mirarA = camUlt.clone(); P.pupila = 0.85; P.parpadoBase = 0.5; P.off.set(0, 0, 0); }
    }
    if (id === 'tablero') { P.mirarA = camUlt.clone(); P.mirarLado = 0.9;
      // dos cadenas de focos: la de la paloma corre un poquito más rápido (no el doble)
      [CHASER_H, CHASER_P].forEach((v, fila) => { const x = (t - actual.t0) * v;
        focosT[fila].forEach((m, i) => { const d = ((x - i) % 10 + 10) % 10, b = d < 1 ? 1 : Math.max(0, 1 - (d - 1) * 0.45);
          m.material.color.setRGB(lerp(0.23, 1.0, b), lerp(0.16, fila ? 0.93 : 0.86, b), lerp(0.12, fila ? 0.55 : 0.62, b)); }); }); }
    if (id === 'aburre') {
      M.luzP.intensity = 10; P.mirarA = FAROL.clone().setY(4.4);
      const ta = w('parpadeo_1', 15);
      P.picoAbre = t > ta && t < ta + 0.9 ? 1 : 0; if (una('a1', t, ta + 0.9)) { P.parpadoBase = 0.45; P.mirarA = null; }
      pasante.bostezo = Math.sin(Math.PI * tramo(t, ta + 0.5, ta + 2.3));
    }
    if (id === 'acuerdo') {
      P.mirarA = camUlt.clone();
      if (una('m1', t, w('memoria_0', 4))) { P.parpadoBase = 0.4; P.ladeo = 0.25; P.mirarLado = 0.9; }
    }
    if (id === 'corretea') {
      for (const b of [...grupo, { P, heroe: true }]) { if ((b.heroe ? P.vuelaH : b.vuela) || b.P.pos.distanceTo(senor.pos) > 4.3) continue; b.vuela = volar(b.P, senor.pos, 3.2); if (b.heroe) P.vuelaH = b.vuela; }
      if (P.vuelaH) { P.pos.x += P.vuelaH.v.x * dt; P.pos.z += P.vuelaH.v.z * dt; P.y += P.vuelaH.v.y * dt; P.yaw = Math.atan2(P.vuelaH.v.x, P.vuelaH.v.z); }
    } else if (P.vuelaH) P.vuelaH = null;
    if (id === 'manana' || id === 'sabe') {
      P.mirarA = senor.cabezaW();
      if (id === 'sabe') {
        if (t > w('memoria_1', 15) + 0.3) senor.vel = Math.max(0, senor.vel - dt * 1.5);
        if (t > w('memoria_1', 16)) senor.mirar(P.cabezaW);
        grupo.forEach((b, i) => { if (!b.mirar && t > w('memoria_1', 15) + i * 0.06) { b.mirar = () => senor.cabezaW(); b.P.picoteo = []; } });
        if (una('s1', t, w('memoria_1', 17))) { P.parpadoBase = 0.45; P.sq.yd = -2; }
      }
    }
    if (id === 'oigo') {
      const t0 = w('cierre_0', 8) - 0.05;
      if (t > t0) { P.mirarA = ORIGEN_OIDO.clone().setY(2); P.mirarLado = 1.4; P.ladeo = 0.3; P.pupila = 1.35; }
      ondas.forEach((o, i) => { const u = t - (t0 - 0.6 + i * 0.75); o.visible = u > 0; if (!o.visible) return;
        o.position.copy(ORIGEN_OIDO); const R = 4 + u * 9; o.scale.set(R, R, 1 + u * 0.4); o.material.opacity = 0.42 * Math.exp(-u * 0.18); });
    }
    // ---------- uv ----------
    const uvR = U.uvR.value; U.uvR.value = uvR + (uvMeta - uvR) * (1 - Math.exp(-dt * (uvMeta > uvR ? 2.6 : 4.5)));
    if (uvMeta === 0 && U.uvR.value < 0.01) U.uvR.value = 0;
    for (const m of M.dianas) m.opacity = clamp(U.uvR.value * 2, 0, 1) * (m.color.r > 0.5 ? 0.85 : 0.92);
    // ---------- caminadora: la paloma camina en su lugar, la cabeza no cabecea ----------
    hT += dt * hK;
    if (id === 'caminadora') {
      P.paso(hT, dt * hK);
      const f = fwd(), cad = P.raiz.localToWorld(V3(0, 0, 0.05));
      let enAire = P.patas.some(p => p.u < 1);
      for (const p of P.patas) if (p.u >= 1) p.pos.addScaledVector(f, -0.55 * dt);
      if (!enAire) { const atras = P.patas.reduce((a, p) => (V3().subVectors(p.pos, cad).dot(f) < V3().subVectors(a.pos, cad).dot(f) ? p : a));
        if (V3().subVectors(atras.pos, cad).dot(f) < -0.09) P.moverPie(atras, cad.clone().addScaledVector(f, 0.09).addScaledVector(lado(atras.s), 0.065), 0.12); }
      P.actualizarMallas();
    } else P.paso(hT, dt * hK);
    pasoGrupo(t, dt);
    for (const p of personas) if (p.raiz.visible) p.paso(dt);
    gato.paso(dt, t > w('zonas_0', 13) - 0.3 && t < ES.uv.t0 ? 0.4 : 0);
    halcon.paso(dt);
  }

  // ---------- cámaras por toma ----------
  const LC = V3();
  function camara(t) {
    const T = actual || toma(t), id = T.id, u = tramo(t, T.t0, T.t1);
    const hd = P.cabezaW.clone(), f = fwd();
    switch (id) {
      case 'gancho': { const k = suave(tramo(t, 0, 3.1));
        return { p: V3(0.5, 12, 36).lerp(HP.clone().add(V3(0.7, 0.75, 2.3)), k), l: V3(0, 3, 4).lerp(hd, k), f: lerp(40, 30, k), rad: lerp(8.5, 5.5, k) }; }
      case 'reloj': return { p: V3(-6.5, 3.2, 16.5), l: M.relojW, f: lerp(7.2, 6.2, u), rad: 5 };
      case 'ojo': { const s = 1; return { p: hd.clone().addScaledVector(lado(s), 1.05).addScaledVector(f, 0.3).add(V3(0, 0.08, 0)), l: hd, f: lerp(30, 24, u), rad: 4.5 }; }
      case 'pasante': return { p: HP.clone().add(V3(1.6, 1.0, -2.3)), l: V3(-1.5, 1.2, 18.5), f: 38, rad: 6.5 };
      case 'domo': { const a = lerp(0.55, Math.PI - 0.35, suave(tramo(t, w('campo_0', 13), w('campo_1', 5)))), y = lerp(7, 3.6, Math.exp(-Math.pow((t - w('campo_0', 9) - 0.4) / 1.2, 2)));
        return { p: HP.clone().add(V3(Math.sin(a) * 6.8, y * 0.8, Math.cos(a) * 6.8)), l: HP.clone().add(V3(0, 0.6, 0)), f: 38, rad: 6.5 }; }
      case 'nino': return { p: HP.clone().add(V3(5.0, 1.0, -0.6)), l: HP.clone().add(V3(0, 0.95, -0.85)), f: 40, rad: 6 };
      case 'bino': return { p: HP.clone().add(V3(0.0, 8.2, 2.6)), l: HP.clone().add(V3(0, 0, 1.1)), f: 36, rad: 6 };
      case 'usted': { const p0 = HP.clone().addScaledVector(f, 2.4).add(V3(0.5, 2.3, 0)), e = ojo(1);
        const p1 = e.clone().add(V3().subVectors(p0, e).normalize().multiplyScalar(0.95)); const k = suave(tramo(t, w('campo_3', 10), w('campo_3', 17)));
        return { p: p0.lerp(p1, k), l: HP.clone().add(V3(0, 0.45, 0)).lerp(e, k), f: lerp(34, 28, k), rad: lerp(6, 4.5, k) }; }
      case 'zonas': return { p: HP.clone().addScaledVector(lado(-1), 2.0).addScaledVector(f, 1.6).add(V3(0, 1.3, 0)), l: hd.clone().addScaledVector(lado(-1), 0.4).add(V3(0, -0.15, 0)), f: 34, rad: 5 };
      case 'lejos': {
        const pts = [[T.t0, HP.clone().addScaledVector(DA, 4).setY(0.8)], [w('zonas_0', 8), HP.clone().addScaledVector(DA, 14).setY(2.0)],
          [w('zonas_0', 12) - 0.2, halcon.g.position.clone()], [w('zonas_0', 13) - 0.15, gato.g.position.clone().add(V3(0, 0.6, 0))],
          [w('zonas_0', 14) - 0.1, barrendero.pos.clone().setY(2.5)]];
        let l = pts[0][1].clone();
        for (let i = 1; i < pts.length; i++) l.lerp(pts[i][1], suave(tramo(t, pts[i][0], pts[i][0] + 0.45)));
        const fo = lerp(34, 20, suave(tramo(t, w('zonas_0', 8), w('zonas_0', 12))));
        return { p: HP.clone().addScaledVector(f, -1.3).addScaledVector(lado(1), 0.7).add(V3(0, 1.25, 0)), l, f: fo, rad: 6 }; }
      case 'cerca': return { p: HP.clone().addScaledVector(f, 1.9).addScaledVector(lado(-1), 1.25).add(V3(0, 0.6, 0)), l: HP.clone().addScaledVector(f, 0.45).add(V3(0, 0.28, 0)), f: 34, rad: 4.8 };
      case 'flores': { const k = suave(u); return { p: V3(7.6, 1.5, 11.9).lerp(V3(7.0, 1.3, 12.6), k), l: V3(4.9, 0.75, 15.6), f: 36, rad: 5.5 }; }
      case 'paletas': return { p: BANCA1.clone().add(V3(-0.15, 4.0, 1.7)), l: BANCA1.clone().add(V3(-0.15, 0.95, 0)), f: 36, rad: 5 };
      case 'plazaUV': { const k = suave(u); return { p: V3(-2, 3.0, 22.5).lerp(V3(-1, 6.0, 26.5), k), l: V3(3, 0.8, 14.5), f: 36, rad: 7 }; }
      case 'pena': return { p: hd.clone().addScaledVector(f, 1.25).add(V3(0.15, 0.12, 0)), l: hd, f: 30, rad: 4.8 };
      case 'camina': { const x = lerp(P.pos.x, -2.2 + 1.6 * u, 0.5); return { p: V3(x, 0.8, 14.8 + 3.4), l: V3(x, 0.45, 14.8), f: 34, rad: 5.5 }; }
      case 'lenta': { const x = P.pos.x + 0.1; return { p: V3(x, 0.6, 14.8 + 2.6), l: V3(x, 0.5, 14.8), f: 30, rad: 4.5 }; }
      case 'pov': { const yv = P.cabeza.rotation.y; const d = V3(Math.sin(yv), -0.12, Math.cos(yv)); return { p: hd.clone().addScaledVector(d, 0.17).add(V3(0, 0.07, 0)), l: hd.clone().addScaledVector(d, 3).add(V3(0, 0.07, 0)), f: 50, rad: 5 }; }
      case 'caminadora': return { p: cami.position.clone().add(V3(0.1, 1.05, 3.2)), l: cami.position.clone().add(V3(0, 0.6, 0)), f: 34, rad: 5 };
      case 'foco': return { p: V3(5.6, 0.95, 15.6), l: V3(2.65, 2.0, 11.4), f: 50, rad: 5.5 };
      case 'mentira': return { p: hd.clone().add(V3(0.9, 0.12, 0.85)), l: hd, f: 30, rad: 4.8 };
      case 'tablero': return { p: tab.position.clone().add(V3(0.25, 2.6, 6.2)), l: tab.position.clone().add(V3(0.25, 2.55, 0)), f: 36, rad: 5 };
      case 'aburre': return { p: V3(-0.8, 1.75, 21.5), l: V3(2.0, 1.55, 12.4), f: 36, rad: 6 };
      case 'acuerdo': { const k = suave(u); return { p: hd.clone().addScaledVector(f, lerp(1.7, 1.15, k)).add(V3(0.1, 0.12, 0)), l: hd, f: 30, rad: 4.8 }; }
      case 'corretea': return { p: V3(0.5, 2.4, 24.0), l: V3(-2.5, 1.3, 15.0), f: 40, rad: 7 };
      case 'manana': return { p: V3(6.2, 2.3, 23.0), l: V3(-3, 1.8, 16.6), f: 36, rad: 6.5 };
      case 'sabe': { const m = senor.cabezaW(), dir = V3(P.pos.x - m.x, 0, P.pos.z - m.z).normalize();
        return { p: hd.clone().addScaledVector(dir, 1.5).add(V3(0, 0.55, 0)).addScaledVector(V3(-dir.z, 0, dir.x), 0.55), l: m.clone().lerp(hd, 0.25), f: 30, rad: 5.5 }; }
      case 'atras': { const k = suave(u); return { p: HP.clone().add(V3(0.8, 0.8, 2.3)).lerp(V3(-1.2, 12, 38), k), l: hd.clone().lerp(V3(0, 2.5, 6), k), f: lerp(30, 40, k), rad: lerp(5.5, 8.5, k) }; }
      case 'oigo': return { p: HP.clone().add(V3(3.0, 1.5, 4.6)), l: HP.clone().add(V3(-2.5, 1.0, -3.0)), f: 40, rad: 6.5 };
    }
    return { p: V3(0, 5, 30), l: V3(0, 2, 0), f: 40, rad: 7 };
  }

  // ---------- rótulos a mano (nítidos, encima del óleo) ----------
  const FUENTE = t => `bold ${t}px "Ink Free", "Segoe Print", cursive`;
  const ap = (t, a, b, f = 0.25) => clamp(Math.min((t - a) / f, (b - t) / f), 0, 1);
  function rot(txt, x, y, { tam = 64, col = '#fff3d6', borde = '#3b2416', alfa = 1, ang = 0 } = {}) {
    if (alfa <= 0) return;
    ctx.save(); ctx.globalAlpha = alfa; ctx.translate(x, y); ctx.rotate(ang); ctx.font = FUENTE(tam); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.lineJoin = 'round'; ctx.lineWidth = tam * 0.16; ctx.strokeStyle = borde; ctx.strokeText(txt, 0, 0); ctx.fillStyle = col; ctx.fillText(txt, 0, 0); ctx.restore();
  }
  const pant = p => { const v = p.clone().project(cam); return [(v.x * 0.5 + 0.5) * W, (-v.y * 0.5 + 0.5) * H, v.z < 1]; };
  function rot3(txt, p, o = {}) { const [x, y, ok] = pant(p); if (ok) rot(txt, x, y, o); }
  function sello(txt, t0, t) { const u = tramo(t, t0, t0 + 0.18); if (u <= 0) return;
    const s = lerp(1.6, 1, salida(u)); ctx.save(); ctx.globalAlpha = 0.92 * Math.min(1, u * 2); ctx.translate(W * 0.5, H * 0.42); ctx.rotate(-0.12); ctx.scale(s, s);
    ctx.lineWidth = 12; ctx.strokeStyle = '#b8231c'; ctx.strokeRect(-260, -95, 520, 190); ctx.font = FUENTE(150); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#c8281f'; ctx.fillText(txt, 0, 8); ctx.restore(); }

  function dibujarHud(t) {
    ctx.clearRect(0, 0, W, H);
    const id = actual ? actual.id : '';
    if (id === 'domo') rot3('punto ciego', P.raiz.position.clone().addScaledVector(fwd(), -2.4).add(V3(0, 1.2, 0)), { tam: 58, col: '#ffd2c4', alfa: ap(t, w('campo_1', 5), actual.t1) });
    if (id === 'bino') rot3('30°', HP.clone().addScaledVector(fwd(), 2.5).add(V3(0, 0.1, 0)), { tam: 84, alfa: ap(t, w('campo_2', 13) - 0.1, actual.t1) });
    if (id === 'cerca') rot3('menos de 50 cm', HP.clone().addScaledVector(fwd(), 0.55).add(V3(0.0, 0.55, 0)), { tam: 52, alfa: ap(t, w('zonas_1', 8), actual.t1) });
    if (id === 'flores') rot('ULTRAVIOLETA', W * 0.5, H * 0.14, { tam: 92, col: '#e9d2ff', borde: '#2a1240', alfa: ap(t, w('uv_0', 9), actual.t1 + 1) });
    if (id === 'paletas') {
      rot3('ustedes: 3 conos', paletas[0].position.clone().add(V3(0, 0.05, 0.62)), { tam: 54, alfa: ap(t, w('uv_1', 0), actual.t1 + 1) });
      rot3('yo: 4', paletas[1].position.clone().add(V3(0, 0.05, 0.62)), { tam: 58, col: '#ead6ff', alfa: ap(t, w('uv_1', 8), actual.t1 + 1) });
      rot3('¿5?', paletas[1].position.clone().add(V3(-0.2, 0.15, 0.18)), { tam: 46, col: '#ece6f4', alfa: ap(t, w('uv_1', 11), actual.t1 + 1) });
    }
    if (id === 'lenta') {
      if (clavo.visible) rot3('quieta', P.cabezaW.clone().add(V3(-0.1, 0.38, 0)), { tam: 54 });
      if (t > w('cabeceo_1', 19)) rot3('¡empujón!', P.cabezaW.clone().add(V3(0.25, 0.4, 0)), { tam: 56, alfa: ap(t, w('cabeceo_1', 19), w('cabeceo_1', 20) + 1.2) });
    }
    if (id === 'mentira') sello('MITO', w('parpadeo_0', 9), t);
    if (id === 'tablero') { const b = tab.position.clone();
      rot3('usted', b.clone().add(V3(-1.85, 2.65, 0.15)), { tam: 62, alfa: ap(t, actual.t0 + 0.1, actual.t1 + 1) });
      rot3('yo', b.clone().add(V3(-1.85, 1.95, 0.15)), { tam: 62, col: '#fff0a8', alfa: ap(t, actual.t0 + 0.4, actual.t1 + 1) }); }
    if (id === 'manana') rot('al día siguiente', W * 0.24, H * 0.12, { tam: 60, alfa: ap(t, w('memoria_1', 9), actual.t1 + 1) });
    if (id === 'oigo') { const a = ap(t, w('cierre_0', 11), DUR + 1, 0.5);
      rot('AVES CONSCIENTES', W * 0.5, H * 0.2, { tam: 110, alfa: a }); rot('1 · la paloma', W * 0.5, H * 0.3, { tam: 58, col: '#ffe8c2', alfa: a }); }
    hud.tex.needsUpdate = true;
  }

  function pintar(t, s) {
    const c = camara(t);
    c.p.x += ruido1(t * 0.5, 3) * 0.02; c.p.y += ruido1(t * 0.5, 4) * 0.02;
    cam.position.copy(c.p); camUlt.copy(c.p); window._dbg = { cam: c.p.toArray().map(v => +v.toFixed(2)), mira: c.l.toArray().map(v => +v.toFixed(2)), heroe: [P.pos.x, P.y, P.pos.z].map(v => +v.toFixed(2)), senor: senor.pos.toArray().map(v => +v.toFixed(2)) }; cam.fov = c.f; cam.updateProjectionMatrix(); cam.lookAt(c.l);
    cam.updateMatrixWorld(true);
    // centro de la cortinilla UV: el ojo de la blanca
    const [ex, ey] = pant(ojo(1)); U.uvC.value.set(clamp(ex / W, 0, 1), clamp(1 - ey / H, 0, 1));
    U.expo.value = t > DUR - 1.0 ? Math.max(0, (DUR - t) / 1.0) : (U.expo.value > 0 ? U.expo.value : 1);
    dibujarHud(t);
    post.pintar(esc, cam, Math.floor(t * 30), c.rad);
  }
  return { paso, pintar, blanca: P };
}
