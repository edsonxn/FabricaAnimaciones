// Personajes de WoW bailando «La Clika Acelerada» como stickers de comentario. window.cuadro(t) → JPEG del segundo t.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { clone } from 'three/addons/utils/SkeletonUtils.js';
const FIRMA = 'Video hecho por Edson Jair Iñiguez';            // '' = sin cartel de firma
const TITULO = ['¿Cómo se baila', 'esta canción?'], SUB = '(a ver, con stickers)', FINAL = ['¡Así', 'se baila!'];
const W = 1080, H = 1920;
const G = await (await fetch('golpes.json')).json(), DUR = G.fin - G.inicio;
const { ELENCO, SOLOS, GRUPO, CAM } = await import('./elenco.js');

const sua = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const lin = (x, a, b) => Math.min(1, Math.max(0, (x - a) / (b - a)));
const rebote = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.4 * Math.pow(x - 1, 3) + 1.4 * Math.pow(x - 1, 2);   // se pasa un poco y regresa
const mez = (a, b, k) => a + (b - a) * k;
// segundo del video → golpe (con decimales); el golpe 0 es G.golpes[2]
function golpe(t) { const g = G.golpes; let i = 0; while (i < g.length - 2 && t > g[i + 1]) i++; return i - 2 + (t - g[i]) / (g[i + 1] - g[i]); }

const gl = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true, premultipliedAlpha: true });
gl.setPixelRatio(1); gl.setSize(W, H); gl.outputColorSpace = THREE.SRGBColorSpace; gl.toneMapping = THREE.NoToneMapping;
gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFSoftShadowMap; gl.setClearColor(0, 0);
const lienzo = document.createElement('canvas'); lienzo.width = W; lienzo.height = H; document.body.append(lienzo); const c2 = lienzo.getContext('2d');
const aux = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c.getContext('2d'); };
const carga = new GLTFLoader(), glb = {};
await Promise.all([...new Set(['ventormenta', ...Object.keys(ELENCO)])].map(async k => { glb[k] = await carga.loadAsync(`modelos/${k}.glb`); }));

function arregla(o) { o.traverse(m => { if (!m.isMesh) return; m.frustumCulled = false; m.castShadow = m.receiveShadow = true;
  const f = x => { const n = new THREE.MeshLambertMaterial({ map: x.map, transparent: x.transparent, alphaTest: x.alphaTest || (x.transparent ? .35 : 0), side: THREE.DoubleSide, color: x.color });
    if (n.map) { n.map.colorSpace = THREE.SRGBColorSpace; n.map.anisotropy = 8; } if (n.transparent) { n.transparent = false; } return n; };
  m.material = Array.isArray(m.material) ? m.material.map(f) : f(m.material); }); return o; }

class Bailarin {
  constructor(k) { const d = ELENCO[k]; this.k = k; this.d = d; this.raiz = new THREE.Group(); this.obj = arregla(clone(glb[k].scene)); this.raiz.add(this.obj);
    const fuera = []; this.obj.traverse(m => { if (m.isMesh && /_Item\d/.test(m.name)) fuera.push(m); }); fuera.forEach(m => m.removeFromParent());   // hombreras y armas que el .glb trae tiradas en el origen
    this.mix = new THREE.AnimationMixer(this.obj); const an = glb[k].animations; this.clip = an.find(a => a.name.startsWith(d.anim || 'EmoteDance')) || an[0]; this.mix.clipAction(this.clip).play();
    this.obj.rotation.y = -Math.PI / 2 + (d.giro || 0) * Math.PI / 180;                 // los modelos del juego miran a +X
    // tamaño y piso medidos sobre el baile entero (no la pose de reposo): así los pies tocan el suelo y no se sale del cuadro
    const cj = new THREE.Box3(), p = new THREE.Vector3(); let piso = [];
    for (let i = 0; i < 12; i++) { this.mix.setTime(this.clip.duration * i / 12); this.raiz.updateMatrixWorld(true); const b = new THREE.Box3();
      this.obj.traverse(m => { if (!m.isSkinnedMesh && !m.isMesh) return; const a = m.geometry.attributes.position, paso = Math.max(1, Math.floor(a.count / 500));
        if (m.isSkinnedMesh) m.skeleton.update();
        for (let j = 0; j < a.count; j += paso) { m.getVertexPosition(j, p); p.applyMatrix4(m.matrixWorld); b.expandByPoint(p); } });
      cj.union(b); piso.push(b.min.y); }
    piso.sort((a, b) => a - b); this.piso = piso[Math.floor(piso.length / 2)]; this.alto = cj.max.y - this.piso; this.caja = cj; this.esc = d.alto / this.alto; this.obj.scale.setScalar(this.esc);
    this.obj.position.set(-(cj.min.x + cj.max.x) / 2 * this.esc, -this.piso * this.esc, -(cj.min.z + cj.max.z) / 2 * this.esc); }
  pose(B) { const d = this.d, n = d.golpes || 4;            // n = golpes de música que dura una vuelta del baile
    this.mix.setTime((((B / n + (d.fase || 0)) % 1 + 1) % 1) * this.clip.duration * .9999);
    if (d.brinca) { const f = ((B % 1) + 1) % 1, h = 4 * f * (1 - f), ap = Math.exp(-f * 9) + Math.exp(-(1 - f) * 9);      // la rana no trae baile: brinca y se aplasta en cada golpe
      this.raiz.scale.set(1 + .22 * ap, 1 - .28 * ap + .1 * h, 1 + .22 * ap); this.obj.position.y = -this.piso * this.esc + h * d.brinca; this.raiz.rotation.y = Math.sin(B * Math.PI / 2) * .7 + (this.g0 || 0); } }
}
function luces(s, k = 1) { s.add(new THREE.HemisphereLight('#dcebff', '#8a7355', 1.9 * k)); const a = new THREE.DirectionalLight('#fff0d2', 2.6 * k); a.position.set(-14, 26, 20); s.add(a, a.target);
  const b = new THREE.DirectionalLight('#8fc4ff', 1.1 * k); b.position.set(18, 12, -14); s.add(b); return a; }

// ---------- 1) stickers: un personaje a la vez sobre fondo transparente ----------
const escS = new THREE.Scene(); luces(escS); gl.shadowMap.autoUpdate = true;
const camS = new THREE.PerspectiveCamera(20, 1, .1, 200), solos = {};
for (const s of SOLOS) if (!solos[s.k]) { solos[s.k] = new Bailarin(s.k); solos[s.k].raiz.visible = false; escS.add(solos[s.k].raiz); }
const PX = 900, capa = aux(PX, PX), sil = aux(PX, PX), pega = aux(PX, PX);
function sticker(k, B, borde) {                              // → lienzo PX×PX con el personaje recortado y su orilla blanca
  const b = solos[k], h = b.d.alto; b.pose(B); for (const x in solos) solos[x].raiz.visible = x === k;
  const alt = Math.max(h, b.d.marco || 0) * 1.18; camS.position.set(0, h * .62, alt / 2 / Math.tan(Math.PI / 18)); camS.lookAt(0, alt * .4, 0); camS.updateProjectionMatrix();
  gl.setViewport(0, H - PX, PX, PX); gl.setScissor(0, H - PX, PX, PX); gl.setScissorTest(true); gl.setClearColor(0, 0); gl.clear(); gl.render(escS, camS); gl.setScissorTest(false);
  capa.clearRect(0, 0, PX, PX); capa.drawImage(gl.domElement, 0, 0, PX, PX, 0, 0, PX, PX);
  sil.globalCompositeOperation = 'source-over'; sil.clearRect(0, 0, PX, PX); sil.drawImage(capa.canvas, 0, 0); sil.globalCompositeOperation = 'source-in'; sil.fillStyle = '#fff'; sil.fillRect(0, 0, PX, PX);
  pega.clearRect(0, 0, PX, PX); for (let i = 0; i < 20; i++) pega.drawImage(sil.canvas, Math.cos(i / 20 * 6.2832) * borde, Math.sin(i / 20 * 6.2832) * borde);
  pega.drawImage(capa.canvas, 0, 0); return pega.canvas; }

// ---------- 2) lugar: la entrada de Ventormenta, con todos ----------
const escV = new THREE.Scene(); const sol = luces(escV, 1.0); sol.castShadow = true; sol.shadow.mapSize.set(4096, 4096); sol.shadow.bias = -.0006; sol.shadow.normalBias = .04;
escV.background = null; escV.fog = new THREE.Fog('#bcd9f2', 120, 700);
const vt = arregla(glb.ventormenta.scene); escV.add(vt); vt.updateMatrixWorld(true);
const camV = new THREE.PerspectiveCamera(CAM.fov, W / H, .3, 3000), grupo = new THREE.Group(); escV.add(grupo); grupo.position.set(...CAM.piso); grupo.rotation.y = CAM.giro * Math.PI / 180;
sol.target = grupo; { const s = sol.shadow.camera; s.left = s.bottom = -26; s.right = s.top = 26; s.far = 160; }
sol.position.copy(new THREE.Vector3(...CAM.sol).add(grupo.position));
const ray = new THREE.Raycaster(); grupo.updateMatrixWorld(true);
const bailan = GRUPO.map(([k, x, z, g]) => { const b = new Bailarin(k); b.g0 = (g || 0) * Math.PI / 180; b.raiz.rotation.y = b.g0;
  ray.set(grupo.localToWorld(new THREE.Vector3(x, 4, z)), new THREE.Vector3(0, -1, 0)); const q = ray.intersectObject(vt, true)[0];
  b.x = x; b.z = z; b.y = q ? grupo.worldToLocal(q.point.clone()).y : 0; b.raiz.position.set(x, b.y, z); grupo.add(b.raiz); return b; });
if (FIRMA) {                                                 // cartel de madera al fondo
  const [x, z, g, an] = CAM.cartel, c = aux(1024, 420); c.fillStyle = '#6b431f'; c.fillRect(0, 0, 1024, 420);
  for (let i = 0; i < 60; i++) { c.fillStyle = `rgba(${i % 2 ? '30,14,4' : '190,130,70'},.10)`; c.fillRect(0, i * 7 + Math.sin(i * 9) * 3, 1024, 3); }
  c.strokeStyle = '#d9a441'; c.lineWidth = 16; c.strokeRect(16, 16, 992, 388); c.textAlign = 'center'; c.lineJoin = 'round'; c.strokeStyle = '#2a1504'; c.lineWidth = 14; c.fillStyle = '#ffe9b0';
  await document.fonts.load('100px Friz'); const p = FIRMA.split(' por '); [[p[0] + ' por', 92, 165], [p[1], 84, 300]].forEach(([s, n, y]) => { c.font = `${n}px Friz`; c.strokeText(s, 512, y, 940); c.fillText(s, 512, y, 940); });
  const tx = new THREE.CanvasTexture(c.canvas); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 16; const al = an * .41, gr = new THREE.Group(), mad = new THREE.MeshLambertMaterial({ color: '#5a3717' });
  const t = new THREE.Mesh(new THREE.BoxGeometry(an, al, .12), [mad, mad, mad, mad, new THREE.MeshBasicMaterial({ map: tx }), mad]); t.position.y = CAM.cartelY; gr.add(t);
  for (const l of [-1, 1]) { const q = new THREE.Mesh(new THREE.BoxGeometry(.16, CAM.cartelY + al * .4, .16), mad); q.position.set(l * an * .42, (CAM.cartelY + al * .4) / 2, -.12); gr.add(q); }
  gr.traverse(m => m.castShadow = true); ray.set(grupo.localToWorld(new THREE.Vector3(x, 4, z)), new THREE.Vector3(0, -1, 0)); const q = ray.intersectObject(vt, true)[0];
  gr.position.set(x, q ? grupo.worldToLocal(q.point.clone()).y : 0, z); gr.rotation.y = g * Math.PI / 180; grupo.add(gr); }
const NG = 32, NT = 48;                                      // 32 golpes de stickers + 16 todos juntos
function lugar(t, B, conGrupo) {
  const k = sua(lin(B, NG - .5, NG + 5)), v = sua(lin(B, NT - 1.6, NT)), ac = k * (1 - v), pul = Math.exp(-(((B % 1) + 1) % 1) * 5);
  const a = CAM.lejos, b = CAM.cerca, dr = Math.sin(B / NT * 6.2832) * .25, m = i => mez(a[i], b[i], ac);
  const p = grupo.localToWorld(new THREE.Vector3(m(0) + dr + Math.sin((B - NG) * Math.PI / 8) * .55 * ac, m(1), m(2) - pul * .18 * ac)), q = grupo.localToWorld(new THREE.Vector3(m(3), m(4), m(5)));
  camV.position.copy(p); camV.lookAt(q); camV.updateMatrixWorld();
  bailan.forEach((b, i) => { const e = rebote(lin(B, NG - .35 + i * .12, NG + .5 + i * .12)) * (1 - sua(lin(B, NT - 1.5 + i * .04, NT - .8 + i * .04))); b.raiz.visible = conGrupo && e > .01; if (b.raiz.visible) { if (!b.d.brinca) b.raiz.scale.setScalar(1); b.pose(B); b.raiz.scale.multiplyScalar(e); } });
  gl.setViewport(0, 0, W, H); gl.setClearColor(0, 0); gl.clear(); gl.render(escV, camV); return pul; }

// ---------- 3) textos ----------
await Promise.all(['100px Gorda', '100px Friz'].map(f => document.fonts.load(f)));
function rotulo(s, x, y, n, col, bor, gr) { c2.font = `${n}px Gorda`; c2.textAlign = 'center'; c2.textBaseline = 'alphabetic'; c2.lineJoin = 'round'; c2.strokeStyle = bor; c2.lineWidth = gr; c2.strokeText(s, x, y); c2.fillStyle = col; c2.fillText(s, x, y); }
function globo(s, x, y, k, giro) { if (k < .2) return; c2.save(); c2.translate(x, y); c2.rotate(giro); c2.scale(k, k); c2.font = '56px Gorda'; const w = c2.measureText(s).width + 76;
  c2.shadowColor = 'rgba(0,0,0,.45)'; c2.shadowBlur = 22; c2.shadowOffsetY = 8; c2.fillStyle = '#fff'; c2.beginPath(); c2.roundRect(-w / 2, -54, w, 104, 50); c2.moveTo(-34, 44); c2.lineTo(6, 92); c2.lineTo(34, 44); c2.fill();
  c2.shadowColor = 'transparent'; c2.fillStyle = '#17181c'; c2.textAlign = 'center'; c2.textBaseline = 'alphabetic'; c2.fillText(s, 0, 20); c2.restore(); }
function disco(x, y, r, col) { c2.fillStyle = 'rgba(0,0,0,.35)'; c2.beginPath(); c2.ellipse(x, y + r * .07, r * 1.03, r * .33, 0, 0, 7); c2.fill();
  c2.fillStyle = '#fff'; c2.beginPath(); c2.ellipse(x, y, r * 1.035, r * .335, 0, 0, 7); c2.fill(); c2.fillStyle = col; c2.beginPath(); c2.ellipse(x, y, r, r * .3, 0, 0, 7); c2.fill(); }
const CX = W / 2, PIE = 1318;
window.pintar = t => {
  const B = golpe(t), todos = B >= NG - .4, pul = lugar(t, B, todos);
  // cielo + lugar; borroso mientras mandan los stickers
  const bo = 13 * (1 - sua(lin(B, NG - .4, NG + .9))) + 13 * sua(lin(B, NT - 1.1, NT - .1)), z = 1 + .035 * (bo > 3 ? 1 : 0);
  const ci = c2.createLinearGradient(0, 0, 0, H); ci.addColorStop(0, '#3f8fe0'); ci.addColorStop(.6, '#bfe0f7'); ci.addColorStop(1, '#e8f2f5'); c2.fillStyle = ci; c2.fillRect(0, 0, W, H);
  c2.save(); if (bo > .3) c2.filter = `blur(${bo.toFixed(1)}px)`; c2.translate(CX, H / 2); c2.scale(mez(1, 1.06, bo / 13), mez(1, 1.06, bo / 13)); c2.drawImage(gl.domElement, -CX, -H / 2); c2.restore();
  if (bo > .3) { c2.fillStyle = `rgba(16,20,46,${.34 * bo / 13})`; c2.fillRect(0, 0, W, H); }
  // stickers: el de turno en grande; los que ya pasaron se quedan bailando en la fila de abajo
  const regreso = B > NT - 1.2, sale = sua(lin(B, NG - .6, NG + .25));
  let ini = 0; SOLOS.forEach((s, i) => { s.i = ini; ini += s.n; s.fin = ini; });
  SOLOS.forEach((s, i) => { if ((i && B < s.i - .02) || (todos && B > NG + .3)) return;
    const u = lin(B, s.fin - .5, s.fin + .25), k = sua(u), ent = i === 0 ? 1 : rebote(lin(B, s.i - .02, s.i + .75));
    if (i === SOLOS.length - 1 && B >= s.fin - .01 && !todos) return;
    const paso = 176, x1 = CX + (i - (SOLOS.length - 1) / 2) * paso, r = mez(345, 82, k) * (1 + .035 * pul), x = mez(CX, x1, k), y = mez(PIE, 1618, k) - Math.sin(k * Math.PI) * 90, tam = mez(895, 210, k) * ent * (1 - sale), rr = r * ent * (1 - sale);
    if (rr < 2) return; disco(x, y, rr, s.col); const im = sticker(s.k, B, 9); c2.drawImage(im, x - tam / 2, y - tam * .9 + rr * .06, tam, tam);
    if (k < .02) { const y0 = PIE - 895 * .9 * Math.min(1, (s.alza || 1)) - 34; globo(s.dice, CX + (i % 2 ? 40 : -40), Math.max(528, y0), rebote(lin(B, s.i + (i ? .35 : -1), s.i + (i ? 1 : 0))) * (1 - lin(B, s.fin - .8, s.fin - .5)), (i % 2 ? 1 : -1) * .035); } });
  if (regreso) { const s = SOLOS[0], e = rebote(lin(B, NT - 1.1, NT - .1)); disco(CX, PIE, 345 * (1 + .035 * pul) * e, s.col); const tam = 895 * e; c2.drawImage(sticker(s.k, B, 9), CX - tam / 2, PIE - tam * .9 + 345 * .06, tam, tam); globo(s.dice, CX - 40, 528, sua(lin(B, NT - .7, NT - .05)), -.035); }
  // título
  const cam = B >= NG && B < NT - 1, sT = (1 + .025 * pul) * (cam ? .6 + .4 * rebote(lin(B, NG - .3, NG + .6)) : 1), T = cam ? FINAL : TITULO; c2.save(); c2.translate(CX, 300); c2.scale(sT, sT); c2.shadowColor = 'rgba(0,0,0,.5)'; c2.shadowBlur = 18;
  rotulo(T[0], 0, -70, cam ? 140 : 116, '#fff', '#14162a', 24); rotulo(T[1], 0, cam ? 70 : 46, cam ? 140 : 116, '#ffd91c', '#14162a', 24); if (!cam) rotulo(SUB, 0, 122, 54, '#fff', '#e0244e', 16); c2.restore();
};
window.cuadro = t => { window.pintar(t); return lienzo.toDataURL('image/jpeg', .95); };
// para medir el baile: altura media y velocidad de los huesos a lo largo de una vuelta
window.medir = (k, n = 240) => { const b = new Bailarin(k), hs = []; b.obj.traverse(o => o.isBone && hs.push(o)); const v = new THREE.Vector3(), Y = [], V = [], X = []; let an = null;
  for (let i = 0; i <= n; i++) { b.mix.setTime(b.clip.duration * i / n * .9999); b.raiz.updateMatrixWorld(true); const P = hs.map(h => h.getWorldPosition(v).clone()); Y.push(P.reduce((s, p) => s + p.y, 0) / P.length); X.push(P.reduce((s, p) => s + p.x, 0) / P.length); V.push(an ? P.reduce((s, p, j) => s + p.distanceTo(an[j]), 0) / P.length : 0); an = P; }
  return { dur: b.clip.duration, Y, X, V, caja: [b.caja.min.toArray(), b.caja.max.toArray(), b.piso] }; };
window.DUR = DUR; window.info = { ventormenta: (() => { const b = new THREE.Box3().setFromObject(vt); return [b.min.toArray(), b.max.toArray()]; })() };
window.camara = (p, q, fov) => { camV.fov = fov || 50; camV.position.set(...p); camV.lookAt(new THREE.Vector3(...q)); camV.updateProjectionMatrix(); grupo.visible = true; bailan.forEach(b => { b.raiz.visible = true; b.raiz.scale.setScalar(1); }); gl.setViewport(0, 0, W, H); gl.clear(); gl.render(escV, camV); c2.fillStyle = '#7ab4e6'; c2.fillRect(0, 0, W, H); c2.drawImage(gl.domElement, 0, 0); camV.fov = CAM.fov; camV.updateProjectionMatrix(); return lienzo.toDataURL('image/jpeg', .9); };
window.piso = (x, z) => { ray.set(new THREE.Vector3(x, 500, z), new THREE.Vector3(0, -1, 0)); return ray.intersectObject(vt, true).slice(0, 4).map(q => +q.point.y.toFixed(2)); };
window.Bailarin = Bailarin; window.LISTO = true;
