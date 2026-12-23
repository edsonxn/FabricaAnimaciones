// Plató «Feria» del kit Face 3D (Ajolote, 21-dic-2026): noche de feria genérica (NO es un lugar real de Juchipila) y utilería
// que explica: cartel del que salen los artistas, gente de barro, martillo de fuerza (calificación), monedas, plaza de toros.
import { THREE, azar, cl, mez, eo, eio, rebote, pr, lienzo, silueta, COL, TIT, TXT } from './face.js';
const V3 = (x, y, z) => new THREE.Vector3(x, y, z), C = c => new THREE.Color(c);
export const barro = (c, r = .78) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: .02 });
const luz = (c, k = 2.2) => new THREE.MeshBasicMaterial({ color: C(c).multiplyScalar(k) });
const malla = (g, m, x = 0, y = 0, z = 0, p = null, s = true) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = s; p && p.add(o); return o; };
const caja = (w, h, d, m, x, y, z, p, s) => malla(new THREE.BoxGeometry(w, h, d), m, x, y, z, p, s);
const FOCOS = ['#ffd36b', '#ff5a7d', '#5ad7ff', '#ffe9b0', '#b07bff'];

// ------------------------------------------------------------------ noche, piso, rueda, puestos, papel picado, focos
export function feria(esc, o = {}) {
  const G = new THREE.Group(); esc.add(G);
  esc.fog = new THREE.Fog('#3a1c55', 24, 62);
  const cielo = new THREE.Mesh(new THREE.SphereGeometry(70, 32, 20), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { t: { value: 0 } }, vertexShader: 'varying vec3 p; void main(){p=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `varying vec3 p; uniform float t; float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5);}
    void main(){ float y=p.y; vec3 c=mix(vec3(.62,.16,.26),vec3(.20,.06,.27),smoothstep(-.02,.22,y)); c=mix(c,vec3(.035,.03,.13),smoothstep(.16,.62,y)); c+=vec3(.5,.2,.05)*exp(-max(y,0.)*16.);
    vec2 q=vec2(atan(p.x,p.z)*46.,y*46.), i=floor(q); float r=h(i); float s=smoothstep(.09,.0,length(fract(q)-.5))*step(.93,r)*(.6+.4*sin(t*2.+r*90.)); c+=s*smoothstep(.12,.4,y)*1.1; gl_FragColor=vec4(c,1.);}` }));
  G.add(cielo);
  G.add(new THREE.HemisphereLight('#a99cff', '#5a2a30', .9));
  const sol = new THREE.DirectionalLight('#ffe2b8', 2.1); sol.position.set(-6, 13, 11); sol.target.position.set(0, 2, 0); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -13, right: 13, top: 13, bottom: -9, near: 1, far: 42 }); sol.shadow.bias = -.0006; sol.shadow.normalBias = .03; sol.shadow.radius = 5; G.add(sol, sol.target);
  const contra = new THREE.DirectionalLight('#ff4f9a', 1.1); contra.position.set(9, 6, -10); G.add(contra);
  // adoquín tibio
  const piso = lienzo(1024, 1024, (g, w, h) => {
    g.fillStyle = '#5d3a34'; g.fillRect(0, 0, w, h); const a = 64;
    for (let y = 0; y < 16; y++) for (let x = -1; x < 16; x++) { const s = azar(x * 7 + y * 131), l = 34 + s * 13; g.fillStyle = `hsl(${12 + s * 14},${26 + s * 10}%,${l}%)`; g.beginPath(); g.roundRect(x * a + (y % 2 ? a / 2 : 0) + 2, y * a + 2, a - 4, a - 4, 9); g.fill(); }
  }); piso.wrapS = piso.wrapT = THREE.RepeatWrapping; piso.repeat.set(16, 16);
  const suelo = malla(new THREE.PlaneGeometry(130, 130), new THREE.MeshStandardMaterial({ map: piso, roughness: .7 }), 0, 0, 0, G); suelo.rotation.x = -Math.PI / 2; suelo.castShadow = false;
  // rueda de la fortuna
  const rueda = new THREE.Group(); rueda.position.set(6.6, 8.3, -17); G.add(rueda); const giro = new THREE.Group(); rueda.add(giro); const ac = barro('#e8e2f2', .5), R = 7;
  for (const z of [-.5, .5]) { malla(new THREE.TorusGeometry(R, .11, 8, 72), ac, 0, 0, z, giro, false); malla(new THREE.TorusGeometry(R * .62, .07, 8, 60), ac, 0, 0, z, giro, false); }
  const cab = []; const nb = 60, focos = new THREE.InstancedMesh(new THREE.SphereGeometry(.13, 8, 6), new THREE.MeshBasicMaterial(), nb * 2); giro.add(focos); const M = new THREE.Matrix4();
  for (let i = 0; i < nb; i++) for (const j of [0, 1]) { const a = i / nb * Math.PI * 2, r = j ? R : R * .62; focos.setMatrixAt(i * 2 + j, M.makeTranslation(Math.cos(a) * r, Math.sin(a) * r, .66)); focos.setColorAt(i * 2 + j, C('#000')); }
  for (let i = 0; i < 12; i++) {
    const a = i / 12 * Math.PI * 2, ry = caja(.1, R, .1, ac, Math.cos(a) * R / 2, Math.sin(a) * R / 2, 0, giro, false); ry.rotation.z = a - Math.PI / 2;
    const b = new THREE.Group(); caja(1.25, .55, .9, barro(['#e8283c', '#ffc93c', '#12c9c0', '#e01e79'][i % 4]), 0, -.95, 0, b, false); caja(1.35, .12, 1, barro('#fff4dc'), 0, -.1, 0, b, false); caja(.07, .8, .07, ac, -.55, -.5, 0, b, false); caja(.07, .8, .07, ac, .55, -.5, 0, b, false); rueda.add(b); cab.push([b, a]);
  }
  for (const s of [-1, 1]) { const p = caja(.32, 9.6, .3, ac, s * 2.1, -4.2, 0, rueda, false); p.rotation.z = s * .46; }
  // puestos con toldo a rayas
  const toldo = (a, b) => lienzo(512, 128, (g, w, h) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? a : b; g.fillRect(i * 64, 0, 64, h); } });
  const puesto = (x, z, ry, col, rot) => {
    const p = new THREE.Group(); p.position.set(x, 0, z); p.rotation.y = ry; G.add(p); const ma = barro('#7a4a2c');
    caja(3, 1.1, 1.2, barro(col), 0, .55, 0, p); caja(3.2, .12, 1.4, ma, 0, 1.14, 0, p); for (const s of [-1.45, 1.45]) caja(.1, 3, .1, ma, s, 1.5, -.5, p);
    const tl = caja(3.6, .1, 2.1, new THREE.MeshStandardMaterial({ map: toldo(col, '#fff4dc'), roughness: .8 }), 0, 3, .25, p); tl.rotation.x = .28;
    const l = caja(2.6, .6, .1, new THREE.MeshBasicMaterial({ map: lienzo(512, 118, (g, w, h) => { g.fillStyle = '#2a1020'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffd36b'; g.font = `80px ${TIT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(rot, w / 2, h / 2 + 8); }) }), 0, 3.75, .3, p); l.castShadow = false;
    for (let i = 0; i < 9; i++) { malla(new THREE.SphereGeometry(.07, 8, 6), luz(FOCOS[i % 5], 2.6), -1.6 + i * .4, 2.72, 1.32, p, false); }
    const pl = new THREE.PointLight('#ffb765', 9, 6, 1.8); pl.position.set(0, 2.3, .7); p.add(pl);
  };
  puesto(-7.4, -4.2, .62, '#e8283c', 'ELOTES'); puesto(7.6, -4.6, -.62, '#1f6fd6', 'CHURROS'); if (!o.sinTiro) puesto(-10.4, .8, 1.05, '#19a75b', 'TIRO AL BLANCO'); puesto(14, -3.4, -.5, '#e01e79', 'BUÑUELOS');
  // fondo largo: hilera de carpas y focos para las estaciones a los lados (o.ancho = media anchura)
  for (let x = -(o.ancho ?? 0), i = 0; x <= (o.ancho ?? -1); x += 5.2, i++) { if (Math.abs(x) < 9) continue; const c = ['#e8283c', '#1f6fd6', '#19a75b', '#e01e79', '#ff8a3c'][i % 5], z = -9 - 2 * azar(i), h = 2.6 + azar(i + 4); caja(4, h, 2.4, barro(c), x, h / 2, z, G); const te = malla(new THREE.ConeGeometry(3.3, 1.7, 4), new THREE.MeshStandardMaterial({ map: toldo(c, '#fff4dc'), roughness: .8 }), x, h + .85, z, G); te.rotation.y = Math.PI / 4; for (let j = 0; j < 7; j++) malla(new THREE.SphereGeometry(.09, 8, 6), luz(FOCOS[(i + j) % 5], 2.4), x - 2 + j * .66, h + .05, z + 1.75, G, false); }
  // papel picado: hileras de lado a lado que ondean
  const pic = (c, s) => lienzo(192, 224, (g, w, h) => {
    g.fillStyle = c; g.beginPath(); g.moveTo(0, 0); g.lineTo(w, 0); g.lineTo(w, h - 30); for (let i = 6; i > 0; i--) { g.lineTo(w * (i - .5) / 6, h); g.lineTo(w * (i - 1) / 6, h - 30); } g.fill(); g.globalCompositeOperation = 'destination-out';
    const n = 6 + Math.floor(s * 3); for (let i = 0; i < n; i++) { const a = i / n * 6.283; g.beginPath(); g.ellipse(w / 2 + Math.cos(a) * 42, 92 + Math.sin(a) * 42, 17, 9, a, 0, 7); g.fill(); } g.beginPath(); g.arc(w / 2, 92, 14, 0, 7); g.fill();
    for (let i = 0; i < 5; i++) for (const y of [20, 168]) { g.beginPath(); g.arc(22 + i * 37, y, 7, 0, 7); g.fill(); }
  });
  const mats = ['#e01e79', '#ffc93c', '#12c9c0', '#e8283c', '#7b3fe4', '#19a75b'].map((c, i) => new THREE.MeshStandardMaterial({ map: pic(c, azar(i)), side: 2, alphaTest: .5, roughness: .9, emissive: c, emissiveIntensity: .22 }));
  const pg = new THREE.PlaneGeometry(.86, 1); pg.translate(0, -.5, 0); const papeles = [];
  const cable = (a, b, cai, n, fn) => { const p = []; for (let i = 0; i <= n; i++) { const u = i / n, v = a.clone().lerp(b, u); v.y -= cai * 4 * u * (1 - u); p.push(v); fn && fn(v, i, u); } const l = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p), 40, .018, 5), barro('#2a1a26')); G.add(l); };
  [[9.7, -1.4], [10.6, .6], [9.2, -4.4], [11.5, 2.6]].forEach(([y, z], k) => cable(V3(-8.5, y, z), V3(8.5, y + (k % 2 ? .5 : -.3), z), 1.3, 17, (v, i) => { const m = new THREE.Mesh(pg, mats[(i + k * 2) % 6]); m.position.copy(v); m.castShadow = false; G.add(m); papeles.push([m, i * .7 + k * 2]); }));
  // hilos de focos
  const bom = []; [[V3(-9, 7.6, -3), V3(5, 9.4, -8)], [V3(9, 7.4, -3), V3(-5, 9.2, -8)], [V3(-9.5, 6.4, 3), V3(-6, 8.6, -7)], [V3(9.5, 6.4, 3), V3(6, 8.6, -7)]].forEach(([a, b], k) => cable(a, b, 1.1, 20, (v, i) => { const m = malla(new THREE.SphereGeometry(.1, 8, 6), new THREE.MeshBasicMaterial(), v.x, v.y - .12, v.z, G, false); bom.push([m, FOCOS[(i + k) % 5], i]); }));
  const c1 = new THREE.Color();
  // xCam: el cielo y el adoquín acompañan a la cámara (sin él, a más de ~60 de x se acaba el mundo)
  return { G, sol, mueve(t, xCam = 0) {
    cielo.position.x = xCam; suelo.position.x = Math.round(xCam / 8.125) * 8.125; cielo.material.uniforms.t.value = t; giro.rotation.z = t * .16;
    cab.forEach(([b, a]) => b.position.set(Math.cos(a + t * .16) * R, Math.sin(a + t * .16) * R, 0));
    for (let i = 0; i < nb; i++) for (const j of [0, 1]) focos.setColorAt(i * 2 + j, c1.set(FOCOS[(i + (j ? 0 : 2)) % 5]).multiplyScalar(.5 + 2.4 * Math.max(0, Math.sin(i * .63 - t * 4.2 + j * 2)) ** 2)); focos.instanceColor.needsUpdate = true;
    papeles.forEach(([m, f]) => { m.rotation.x = .16 * Math.sin(t * 1.7 + f); m.rotation.y = .1 * Math.sin(t * 1.1 + f * 1.3); });
    bom.forEach(([m, c, i]) => m.material.color.set(c).multiplyScalar(1.5 + .8 * Math.sin(t * 3 + i)));
  } };
}

// ------------------------------------------------------------------ cartel físico: marco, postes, faroles y efectos por celda
export function cartel(tex, o = {}) {
  const G = new THREE.Group(), an = o.an ?? 4, pw = o.pw ?? tex.image.width, ph = o.ph ?? tex.image.height, al = an * ph / pw, ma = barro(o.marco ?? '#8a4f2a', .6);
  G.userData = { an, al };
  const hoja = new THREE.Group(); G.add(hoja); const mp = new THREE.MeshBasicMaterial({ map: tex }); const pl = malla(new THREE.PlaneGeometry(an, al), mp, 0, 0, 0, hoja, false); mp.color.setScalar(o.brillo ?? .93);
  caja(an, al, .05, barro('#efe3cf'), 0, 0, -.03, hoja);
  if (o.marco !== null) { const g = .17; for (const s of [-1, 1]) { caja(g, al + g * 2, .22, ma, s * (an / 2 + g / 2), 0, -.02, G); caja(an, g, .22, ma, 0, s * (al / 2 + g / 2), -.02, G); caja(.22, o.pata ?? 3, .22, ma, s * (an / 2 - .35), -al / 2 - (o.pata ?? 3) / 2, -.16, G); }
    const n = 13, m = 17; for (let i = 0; i <= n; i++) for (const s of [-1, 1]) malla(new THREE.SphereGeometry(.05, 8, 6), luz('#ffd36b', 2.4), mez(-an / 2, an / 2, i / n), s * (al / 2 + g / 2), .13, G, false); for (let i = 1; i < m; i++) for (const s of [-1, 1]) malla(new THREE.SphereGeometry(.05, 8, 6), luz('#ffd36b', 2.4), s * (an / 2 + g / 2), mez(-al / 2, al / 2, i / m), .13, G, false); }
  const X = px => (px / pw - .5) * an, Y = py => (.5 - py / ph) * al;
  const cel = b => { const x0 = X(b[0]), x1 = X(b[2]), y0 = Y(b[3]), y1 = Y(b[1]); return { x: (x0 + x1) / 2, y: (y0 + y1) / 2, w: x1 - x0, h: y1 - y0 }; };
  const som = {}, mar = {}, vol = {};
  /** apaga una celda (k 0-1): queda en penumbra morada */
  const apaga = (id, b, k) => { let m = som[id]; if (!m) { const c = cel(b); m = som[id] = malla(new THREE.PlaneGeometry(c.w, c.h), new THREE.MeshBasicMaterial({ color: '#1b0f2c', transparent: true, depthWrite: false }), c.x, c.y, .006, hoja, false); m.renderOrder = 1; } m.visible = k > .01; m.material.opacity = k * .8; };
  /** marco luminoso alrededor de una celda */
  const marca = (id, b, k, col = COL.oro) => { let m = mar[id]; if (!m) { const c = cel(b), s = new THREE.Shape(), r = .06, w = c.w / 2, h = c.h / 2, g = .035; const rr = (p, w, h, r) => { p.moveTo(-w + r, -h); p.lineTo(w - r, -h); p.quadraticCurveTo(w, -h, w, -h + r); p.lineTo(w, h - r); p.quadraticCurveTo(w, h, w - r, h); p.lineTo(-w + r, h); p.quadraticCurveTo(-w, h, -w, h - r); p.lineTo(-w, -h + r); p.quadraticCurveTo(-w, -h, -w + r, -h); }; rr(s, w, h, r); const q = new THREE.Path(); rr(q, w - g, h - g, r * .7); s.holes.push(q); m = mar[id] = malla(new THREE.ShapeGeometry(s, 6), new THREE.MeshBasicMaterial({ transparent: true }), c.x, c.y, .02, hoja, false); m.renderOrder = 2; } m.visible = k > .01; m.material.color.set(col).multiplyScalar(1.5); m.material.opacity = cl(k); m.scale.setScalar(1 + .25 * (1 - eo(k))); };
  /** la celda se despega del cartel y viene hacia la cámara: k 0-1; z = cuánto sale; e = escala final; dx, dy = a dónde se va */
  const saca = (id, b, k, { z = 1.1, e = 1.35, dx = 0, dy = 0, ry = 0, rz = 0 } = {}) => { let m = vol[id]; if (!m) { const c = cel(b), g = new THREE.PlaneGeometry(c.w, c.h), uv = g.attributes.uv; for (let i = 0; i < 4; i++) uv.setXY(i, mez(b[0] / pw, b[2] / pw, uv.getX(i)), 1 - mez(b[3] / ph, b[1] / ph, uv.getY(i)));
      m = vol[id] = new THREE.Group(); const f = new THREE.Mesh(g, mp); f.position.z = .036; m.add(f); caja(c.w + .06, c.h + .06, .06, barro('#fffaf0', .9), 0, 0, 0, m); m.userData = c; hoja.add(m); }
    const c = m.userData, q = rebote(k); m.visible = k > .001; m.position.set(c.x + dx * eio(k), c.y + dy * eio(k), .05 + z * q); m.scale.setScalar(mez(1, e, q)); m.rotation.set(0, ry * eio(k), rz * eio(k)); return m; };
  return Object.assign(G, { hoja, plano: pl, cel, apaga, marca, saca, X, Y });
}

// ------------------------------------------------------------------ gente de barro (sombreros incluidos), por instancias
export function gente(n, sitio, o = {}) {
  const G = new THREE.Group(), cu = new THREE.CapsuleGeometry(.2, .55, 4, 10), ca = new THREE.SphereGeometry(.17, 12, 10), al = new THREE.CylinderGeometry(.33, .35, .035, 18), co = new THREE.CylinderGeometry(.13, .19, .2, 14), br = new THREE.CapsuleGeometry(.055, .42, 3, 6);
  const I = (g, c, m) => { const x = new THREE.InstancedMesh(g, barro('#fff'), m); x.castShadow = true; x.receiveShadow = true; x.frustumCulled = false; G.add(x); return x; };
  const pelo = new THREE.SphereGeometry(.185, 12, 8, 0, 7, 0, 1.75), L = I(pelo, 0, n), cab = ['#1c1210', '#2b1a12', '#3d2414', '#8d8580']; for (let i = 0; i < n; i++) L.setColorAt(i, C(cab[Math.floor(azar(i + 120) * 3.4)]));
  const A = I(cu, 0, n), B = I(ca, 0, n), S = I(al, 0, n), T = I(co, 0, n), D = I(br, 0, n * 2), ropa = ['#e8283c', '#1f6fd6', '#ffc93c', '#19a75b', '#e01e79', '#f3efe6', '#7b3fe4', '#ff8a3c'], piel = ['#c98a5e', '#a9683f', '#dba57c', '#8b5533'], som = ['#e9d3a2', '#5b3620', '#2b2230', '#c9a468'];
  for (let i = 0; i < n; i++) { A.setColorAt(i, C(ropa[Math.floor(azar(i + 1) * 8)])); B.setColorAt(i, C(piel[Math.floor(azar(i + 40) * 4)])); const s = C(som[Math.floor(azar(i + 80) * 4)]); S.setColorAt(i, s); T.setColorAt(i, s); for (const j of [0, 1]) D.setColorAt(i * 2 + j, C(ropa[Math.floor(azar(i + 1) * 8)])); }
  const P = new THREE.Object3D(), Q = new THREE.Object3D(); P.add(Q);
  const pon = (m, i, x, y, z, rx = 0, rz = 0, e = 1) => { Q.position.set(x, y, z); Q.rotation.set(rx, 0, rz); Q.scale.setScalar(e); P.updateMatrixWorld(true); m.setMatrixAt(i, Q.matrixWorld); };
  /** sitio(i, t) → {x, z, ry, br: brinco 0-1, e: escala, brazos: 0-1} */
  G.mueve = t => { for (let i = 0; i < n; i++) {
    const s = sitio(i, t), f = azar(i + 7) * 6.28, e = (s.e ?? 1) * (.9 + .22 * azar(i + 21)), y = Math.abs(Math.sin(t * 5.2 + f)) * .17 * (s.br ?? 0), b = s.brazos ?? 0; P.position.set(s.x, y, s.z); P.rotation.set(0, (s.ry ?? 0) + .12 * Math.sin(t * 2 + f), .05 * Math.sin(t * 2.6 + f)); P.scale.setScalar(Math.max(e, .0001));
    pon(A, i, 0, .48, 0); pon(B, i, 0, 1.08, 0); pon(L, i, 0, 1.1, -.02, -.35); const h = azar(i + 5) < (o.sombrero ?? .55) ? 1 : .0001; pon(S, i, 0, 1.19, 0, 0, 0, h); pon(T, i, 0, 1.29, 0, 0, 0, h);
    for (const j of [0, 1]) { const q = j ? 1 : -1, an = mez(.35, 2.75 + .3 * Math.sin(t * 6 + f + j), b); pon(D, i * 2 + j, q * (.2 + .22 * Math.sin(an)), .72 - .24 * Math.cos(an), 0, 0, q * an); } }
    for (const m of [A, B, S, T, D, L]) { m.instanceMatrix.needsUpdate = true; } };
  G.mueve(0); return G;
}

// ------------------------------------------------------------------ martillo de fuerza: la calificación se gana de un golpe
export function martillo(o = {}) {
  const G = new THREE.Group(), al = 7.4, tx = lienzo(512, 2560, (g, w, h) => {
    const d = g.createLinearGradient(0, h, 0, 0); d.addColorStop(0, '#3b5bdb'); d.addColorStop(.35, '#12b5a5'); d.addColorStop(.62, '#ffc93c'); d.addColorStop(1, '#e8283c'); g.fillStyle = d; g.fillRect(0, 0, w, h);
    g.fillStyle = 'rgba(20,8,24,.8)'; g.fillRect(w / 2 - 38, 60, 76, h - 120); g.textBaseline = 'middle'; g.textAlign = 'center'; g.lineJoin = 'round';
    for (let i = 0; i <= 10; i++) { const y = h - 130 - i * (h - 330) / 10; g.fillStyle = '#fff'; g.fillRect(30, y - 4, 42, 8); g.fillRect(w - 72, y - 4, 42, 8); g.font = `118px ${TIT}`; g.strokeStyle = '#1a0d1e'; g.lineWidth = 18; g.strokeText(i, i % 2 ? w - 135 : 135, y + 10); g.fillText(i, i % 2 ? w - 135 : 135, y + 10); }
  });
  caja(1.5, al, .3, [barro('#7a2038'), barro('#7a2038'), barro('#7a2038'), barro('#7a2038'), new THREE.MeshStandardMaterial({ map: tx, roughness: .6, emissive: '#fff', emissiveMap: tx, emissiveIntensity: .35 }), barro('#7a2038')], 0, al / 2 + .4, 0, G);
  caja(2.4, .5, 1.7, barro('#7a2038'), 0, .25, .2, G); const cojin = malla(new THREE.CylinderGeometry(.42, .46, .22, 28), barro('#e8283c', .5), 0, .62, .75, G);
  const focos = []; for (let i = 0; i <= 18; i++) for (const s of [-1, 1]) focos.push([malla(new THREE.SphereGeometry(.07, 8, 6), new THREE.MeshBasicMaterial(), s * .82, .7 + i * (al - .5) / 18, .2, G, false), i / 18]);
  const campana = malla(new THREE.SphereGeometry(.5, 24, 14, 0, 7, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#ffc93c', metalness: .75, roughness: .25, emissive: '#7a4a00', emissiveIntensity: .6 }), 0, al + .5, .1, G);
  const disco = malla(new THREE.CylinderGeometry(.24, .24, .16, 24), luz('#fff1c4', 1.8), 0, 1, .24, G, false); disco.rotation.x = Math.PI / 2;
  const mz = new THREE.Group(); G.add(mz); caja(.12, 2.1, .12, barro('#c98a4a'), 0, 1.05, 0, mz); const cb = malla(new THREE.CylinderGeometry(.32, .32, .85, 22), barro('#5b3620'), 0, 2.1, 0, mz); cb.rotation.x = Math.PI / 2;
  const yDe = v => .4 + al * (130 + v * (2560 - 330) / 10) / 2560;
  /** t = tiempo; tg = segundo del golpe; nota 0-10 */
  G.mueve = (t, tg, nota) => {
    const a = pr(t, tg - .75, .5), b = pr(t, tg - .16, .16); mz.position.set(1.9, .55, .75); mz.rotation.z = mez(mez(-.15, -.75, eio(a)), 1.42, b * b); mz.visible = t > tg - 1.4 && t < tg + 1.1; if (t > tg) mz.rotation.z = mez(1.42, .6, eo(pr(t, tg + .25, .7)));
    cojin.scale.y = 1 - .55 * Math.max(0, 1 - Math.abs(t - tg - .04) / .14);
    const s = t - tg, d = .95; let v = 0; if (s > 0) v = s < d ? nota * 1.12 * (1 - (1 - s / d) ** 2.4) : nota * (1 + .12 * Math.exp(-5 * (s - d)) * Math.cos((s - d) * 12)); v = cl(v, 0, 10); disco.position.y = yDe(v);
    focos.forEach(([m, u], i) => m.material.color.set(u * 10 <= v + .2 ? (v > 6 ? '#ffd36b' : '#5ad7ff') : '#3a2030').multiplyScalar(u * 10 <= v + .2 ? 2.4 + .8 * Math.sin(t * 16 + i) : .7)); return v; };
  G.userData = { yDe, al }; return G;
}

// ------------------------------------------------------------------ torre de monedas (cada una = `vale`) que cae una por una
export function monedas(n, colores, o = {}) {
  const G = new THREE.Group(), g = new THREE.CylinderGeometry(.62, .62, .17, 36), L = [];
  const cara = lienzo(256, 256, (c, w) => { c.fillStyle = '#ffc93c'; c.fillRect(0, 0, w, w); c.strokeStyle = '#a86a00'; c.lineWidth = 12; c.beginPath(); c.arc(128, 128, 104, 0, 7); c.stroke(); c.fillStyle = '#a86a00'; c.font = `150px ${TIT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('$', 128, 140); });
  for (let i = 0; i < n; i++) { const c = colores(i), m = new THREE.MeshStandardMaterial({ color: c, roughness: .35, metalness: .35, emissive: c, emissiveIntensity: .12 }), f = new THREE.MeshStandardMaterial({ map: cara, color: c === COL.oro ? '#fff' : c, roughness: .35, metalness: .3 }); const x = malla(g, [m, f, f], 0, 0, 0, G); L.push(x); }
  G.mueve = (t, ta, paso = .07) => L.forEach((m, i) => { const k = pr(t, ta + i * paso, .32), y = .09 + i * .172; m.visible = k > 0; m.position.set((azar(i + 3) - .5) * .09, y + (1 - k * k) * 5, (azar(i + 9) - .5) * .09); m.rotation.y = azar(i) * 6; });
  return G;
}

// ------------------------------------------------------------------ plaza de toros genérica: ruedo, barrera y gradas
export function ruedo() {
  const G = new THREE.Group(); const ar = malla(new THREE.CylinderGeometry(4.6, 4.6, .12, 60), barro('#d9a25e', .95), 0, .06, 0, G); ar.receiveShadow = true;
  const aro = (r, h, y, c, a = 0) => { const m = malla(new THREE.CylinderGeometry(r, r, h, 60, 1, true, a, Math.PI * 2 - a * 2), new THREE.MeshStandardMaterial({ color: c, side: 2, roughness: .8 }), 0, y, 0, G); return m; };
  aro(4.65, 1.05, .52, '#b3202c'); aro(4.66, .14, 1.05, '#fff4dc'); for (let i = 0; i < 4; i++) { const r = 5.3 + i * .75; const a = malla(new THREE.RingGeometry(r - .05, r + .75, 60, 1, 0, Math.PI), barro(i % 2 ? '#c9774a' : '#e0935d'), 0, 1.1 + i * .55, 0, G); a.rotation.x = -Math.PI / 2; const f = malla(new THREE.CylinderGeometry(r, r, .55, 60, 1, true, Math.PI / 2, Math.PI), new THREE.MeshStandardMaterial({ color: '#a9552f', side: 2 }), 0, .83 + i * .55, 0, G); f.castShadow = false; }
  return G;
}

// ------------------------------------------------------------------ teatro genérico: tarima, armazón, pantalla y haces de luz
export function teatro(rot = 'TEATRO DEL PUEBLO') {
  const G = new THREE.Group(), fe = barro('#4a4560', .5), an = 6.4; caja(an, 1.1, 3.6, barro('#3a1230'), 0, .55, -1.8, G); caja(an + .1, .1, 3.7, barro('#7a4a2c'), 0, 1.13, -1.8, G);
  for (const x of [-an / 2, an / 2]) for (const z of [-.2, -3.4]) caja(.22, 6, .22, fe, x, 3, z, G); for (const z of [-.2, -3.4]) caja(an + .3, .26, .26, fe, 0, 6, z, G); caja(an + .5, .12, 4, barro('#e01e79'), 0, 6.2, -1.8, G);
  const pan = caja(an - .3, 3.6, .1, new THREE.MeshBasicMaterial({ map: lienzo(1024, 604, (g, w, h) => { const d = g.createLinearGradient(0, 0, w, h); d.addColorStop(0, '#5a1f8a'); d.addColorStop(.5, '#e01e79'); d.addColorStop(1, '#ff8a3c'); g.fillStyle = d; g.fillRect(0, 0, w, h); g.globalAlpha = .18; g.fillStyle = '#fff'; for (let i = 0; i < 16; i++) { g.beginPath(); g.moveTo(w / 2, h); const a = i / 16 * Math.PI; g.lineTo(w / 2 - Math.cos(a) * 1200, h - Math.sin(a) * 1200); g.lineTo(w / 2 - Math.cos(a + .1) * 1200, h - Math.sin(a + .1) * 1200); g.fill(); } g.globalAlpha = 1; g.font = `98px ${TIT}`; g.textAlign = 'center'; g.fillStyle = '#fff'; g.strokeStyle = '#2a0d2a'; g.lineWidth = 16; g.lineJoin = 'round'; g.strokeText(rot, w / 2, 170, w - 60); g.fillText(rot, w / 2, 170, w - 60); }) }), 0, 3.5, -3.3, G, false); pan.material.color.setScalar(.8);
  const haz = []; for (let i = 0; i < 5; i++) { const g = new THREE.ConeGeometry(.75, 6, 20, 1, true); g.translate(0, -3, 0); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: FOCOS[i], transparent: true, opacity: .13, blending: THREE.AdditiveBlending, depthWrite: false, side: 2 })); m.position.set(-2.6 + i * 1.3, 5.85, -.4); G.add(m); haz.push(m); malla(new THREE.SphereGeometry(.13, 10, 8), luz(FOCOS[i], 3), -2.6 + i * 1.3, 5.8, -.35, G, false); }
  for (const x of [-an / 2 - .75, an / 2 + .75]) for (let i = 0; i < 3; i++) { caja(1, 1, .9, barro('#1d1826'), x, .5 + i * 1.02, -.6, G); const c = malla(new THREE.CylinderGeometry(.36, .3, .06, 24), barro('#554e66'), x, .5 + i * 1.02, -.13, G); c.rotation.x = Math.PI / 2; }
  // micrófono solo, para cuando falta alguien
  const mic = new THREE.Group(); mic.position.set(0, 1.18, -.9); G.add(mic); malla(new THREE.CylinderGeometry(.3, .33, .06, 24), fe, 0, .03, 0, mic); malla(new THREE.CylinderGeometry(.03, .03, 1.5, 10), barro('#cfc8dc', .3), 0, .78, 0, mic); const cab = malla(new THREE.SphereGeometry(.12, 16, 12), barro('#cfc8dc', .3), .08, 1.62, .1, mic); cab.scale.y = 1.25;
  G.mueve = (t, solo = 0) => { haz.forEach((m, i) => { m.rotation.z = mez(.38 * Math.sin(t * .9 + i * 1.3), -(m.position.x) * -.16, solo); m.rotation.x = -.12 + .1 * Math.sin(t * .7 + i); m.material.opacity = mez(.13, i === 2 ? .34 : .015, solo); }); pan.material.color.setScalar(mez(.8, .1, solo)); };
  G.userData = { mic, pan }; return G;
}
/** mesa redonda con cuatro bancos y mantel dorado */
export function mesa() { const G = new THREE.Group(); malla(new THREE.CylinderGeometry(.62, .66, .72, 26), barro('#ffc93c', .6), 0, .36, 0, G); malla(new THREE.CylinderGeometry(.66, .66, .05, 26), barro('#fff4dc'), 0, .74, 0, G); malla(new THREE.CylinderGeometry(.07, .09, .32, 12), barro('#19a75b', .3), .1, .92, 0, G); for (let i = 0; i < 4; i++) { const a = i / 4 * 6.283 + .78; malla(new THREE.CylinderGeometry(.2, .2, .46, 16), barro('#7a2038'), Math.cos(a) * 1, .23, Math.sin(a) * 1, G); } return G; }
/** boleto que cuelga y se mece */
export function boleto(l1, l2, o = {}) { const G = new THREE.Group(), tx = lienzo(1024, 512, (g, w, h) => { g.fillStyle = o.col ?? '#ffc93c'; g.fillRect(0, 0, w, h); g.strokeStyle = '#7a2038'; g.lineWidth = 12; g.setLineDash([26, 18]); g.strokeRect(34, 34, w - 68, h - 68); g.setLineDash([]); g.textAlign = 'center'; g.fillStyle = '#7a2038'; g.font = `92px ${TIT}`; g.fillText(l1, w / 2, 160, w - 130); g.font = `250px ${TIT}`; g.fillStyle = '#e8283c'; g.fillText(l2, w / 2, 410, w - 130); }); const m = new THREE.MeshBasicMaterial({ map: tx }); caja(3, 1.5, .06, [m, m, m, m, m, m].map((x, i) => i === 4 ? x : barro('#c98a1a')), 0, 0, 0, G); return G; }
/** hoja de calendario: mes, número y nota */
export function hojaCal(mes, num, nota, col = '#e8283c') { const G = new THREE.Group(), tx = lienzo(512, 600, (g, w, h) => { g.fillStyle = '#fffaf0'; g.fillRect(0, 0, w, h); g.fillStyle = col; g.fillRect(0, 0, w, 140); g.textAlign = 'center'; g.fillStyle = '#fff'; g.font = `84px ${TIT}`; g.fillText(mes, w / 2, 104, w - 40); g.fillStyle = '#241228'; g.font = `290px ${TIT}`; g.fillText(num, w / 2, 420); g.fillStyle = col; g.font = `800 58px ${TXT}`; g.fillText(nota, w / 2, 540, w - 40); }); const m = new THREE.MeshBasicMaterial({ map: tx }); m.color.setScalar(.95); caja(1.28, 1.5, .08, [0, 1, 2, 3, 4, 5].map(i => i === 4 ? m : barro('#e9dcc4')), 0, 0, 0, G); return G; }

// ------------------------------------------------------------------ cohetes y confeti (deterministas: solo dependen de t)
export function cohetes(lista) {   // [{t, x, y, z, c}]
  const G = new THREE.Group(), n = 110, L = lista.map((l, j) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); const p = new THREE.Points(g, new THREE.PointsMaterial({ size: .2, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); p.frustumCulled = false; G.add(p); return { ...l, p, j }; });
  G.mueve = t => L.forEach(l => { const s = t - l.t; l.p.visible = s > -.55 && s < 1.7; if (!l.p.visible) return; const a = l.p.geometry.attributes.position; for (let i = 0; i < n; i++) { const u = azar(i + l.j * 50) * 2 - 1, f = azar(i * 3 + l.j * 11) * 6.283, r = Math.sqrt(1 - u * u), v = 3.4 * (1 - Math.exp(-2.6 * Math.max(s, 0))) * (.85 + .3 * azar(i + 5)); if (s < 0) a.setXYZ(i, l.x, l.y + s * 9 - azar(i) * .9, l.z); else a.setXYZ(i, l.x + r * Math.cos(f) * v, l.y + u * v - .9 * s * s, l.z + r * Math.sin(f) * v * .4); } a.needsUpdate = true; l.p.material.color.set(l.c).multiplyScalar(2.6); l.p.material.opacity = s < 0 ? .5 : cl(1.25 - s / 1.4); });
  return G;
}
export function confeti(n = 220) {
  const m = new THREE.InstancedMesh(new THREE.PlaneGeometry(.12, .2), new THREE.MeshBasicMaterial({ side: 2 }), n), O = new THREE.Object3D(), c = ['#e01e79', '#ffc93c', '#12c9c0', '#e8283c', '#fff']; m.frustumCulled = false; for (let i = 0; i < n; i++) m.setColorAt(i, C(c[i % 5]));
  m.mueve = (t, ta, x = 0, y = 9, z = 3, an = 7) => { const s = t - ta; m.visible = s > 0 && s < 6; if (!m.visible) return; for (let i = 0; i < n; i++) { const d = azar(i + 9) * 1.2, q = Math.max(0, s - d); O.position.set(x + (azar(i) - .5) * an + .4 * Math.sin(q * 3 + i), q <= 0 ? -5 : y - q * (1.9 + azar(i + 4)), z + (azar(i + 2) - .5) * 4); O.rotation.set(q * 5 + i, q * 3, i); O.updateMatrix(); m.setMatrixAt(i, O.matrix); } m.instanceMatrix.needsUpdate = true; };
  return m;
}
export { luz, malla, caja, V3 };
