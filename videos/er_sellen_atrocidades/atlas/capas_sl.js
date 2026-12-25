// CAPAS PROPIAS de «5 atrocidades de Sellen» (Runa Caída, 24-dic-2026, Gavilán). Módulo: E.modulos = ['…/atlas/capas_sl.js'] ANTES de capas_pro.js.
// No toca nucleo/atlas3d/atlas.js (otras sesiones lo tienen con cambios sin commit). Tiempos locales; todo lo animable acepta claves.
//   figura_sl    lámina recortada (Elden Ring no tiene modelos 3D en la fábrica) de PIE en el mundo: gira solo en vertical hacia la
//                cámara, con luz de la escena, PROFUNDIDAD y SOMBRA. Los Sprite de siempre no escriben profundidad y la niebla de `pro` los
//                pintaba como fondo. imagen, u, v, dy (0), alto (1), escala (1), ladeo (0, grados), t0, t1, entra (.6), entrada 'crece' |
//                'sube' (sale del suelo) | 'nada', op, luzPropia (.18), espejo, mancha (.55), aura {color, op}, ancla.
//   geoda_sl     T1 «el suelo de una cueva»: corona de cristales de Sellia que revienta el suelo de dentro afuera; `barras` = cristales en
//                fila que crecen uno tras otro («subía el DAÑO»). u, v, r0, r1, n, alto [a,b], hueco (grados libres hacia la cámara), t0, dur, t1,
//                color, brillo, barras [{pts:[u,v], alto, t0}], luz (int), semilla, ancla.
//   escala_sl    la misma función con n = 0 y solo `barras` (entra en otro momento: «subía el DAÑO»).
//   estrellas_sl T1 «te había REGALADO uno de los mejores hechizos»: estrellas que saltan de la mano y caen en arco lejos, con estela y
//                chispazo al tocar. de [u,v,dy], a [[u,v]…], t0, cada, vuelo, arco, color, tam.
//   sombra_sl    T1 «alguien necesitaba su CUERPO»: la sombra larguísima de una silueta avanza por el relieve. imagen, pie [u,v] (claves en
//                `avance` 0-1 hacia `hasta` [u,v]), largo, ancho, op, color.
//   baliza_sl    T1 «tú le dijiste DÓNDE estaba»: la baliza de luz que pone el jugador en el mapa de Elden Ring. u, v, alto, t0, t1, color, ancla.
export function utiles(api) {          // herramientas comunes de los tres módulos de Sellen (capas_sl, capas_sl2, capas_sl3)
  const { THREE, claves, suave, suave5, rebote, clamp, rnd, P, suelo, MAPA, actualizables, anclasDef } = api;
  const V = (x, y, z) => new THREE.Vector3(x, y, z), D = () => api.D;
  const cargar = async u => { const t = await new THREE.TextureLoader().loadAsync(u); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t; };
  const lienzo = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const radial = (...p) => lienzo(128, 128, g => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); p.forEach(([k, s]) => r.addColorStop(k, s)); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
  let _m, _h; const mancha = () => _m ||= radial([0, 'rgba(255,255,255,1)'], [.45, 'rgba(255,255,255,.55)'], [1, 'rgba(255,255,255,0)']);
  const halo = () => _h ||= radial([0, 'rgba(255,255,255,1)'], [.12, 'rgba(255,255,255,.75)'], [.4, 'rgba(255,255,255,.16)'], [1, 'rgba(255,255,255,0)']);
  const luzMat = (color, extra = {}) => new THREE.MeshBasicMaterial({ map: halo(), color, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, ...extra });
  const vive = (c, t, dt = .4) => (t >= (c.t0 ?? -1) ? 1 : 0) * (1 - suave((t - (c.t1 ?? 1e9)) / dt)) * claves(c.op, t, 1);

  // puntos de luz instanciados (chispas, estelas): pon(i, pos, tam, k) y listo(); siempre de cara a la cámara
  function chispas(n, color, orden = 9) {
    const m = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), luzMat(color), n), O = new THREE.Object3D(); m.frustumCulled = false; m.renderOrder = orden; m.castShadow = false; api.scene.add(m);
    const col = new THREE.Color(), base = new THREE.Color('#ffffff'); for (let i = 0; i < n; i++) m.setColorAt(i, base);
    return { m, pon(i, p, s, k = 1) { O.position.copy(p); O.quaternion.copy(api.camera.quaternion); O.scale.setScalar(Math.max(s * (k > 0 ? 1 : 0), 1e-5)); O.updateMatrix(); m.setMatrixAt(i, O.matrix); m.setColorAt(i, col.setScalar(clamp(k, 0, 4))); },
      listo() { m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true; } };
  }

  return { V, D, cargar, lienzo, radial, mancha, halo, luzMat, vive, chispas };
}
export function registrar(api) {
  const { THREE, claves, suave, suave5, rebote, clamp, rnd, P, suelo, MAPA, actualizables, anclasDef } = api;
  const { V, D, cargar, lienzo, mancha, luzMat, vive, chispas } = utiles(api);

  async function figura(c) {
    const tex = await cargar(c.imagen), h = c.alto ?? 1, w = h * tex.image.width / tex.image.height, k = c.luzPropia ?? .18;
    const geo = new THREE.PlaneGeometry(w, h); geo.translate(0, h / 2, 0);
    const n = geo.attributes.normal; for (let i = 0; i < n.count; i++) n.setXYZ(i, 0, .55, .835);      // la luz del cielo también le pega
    if (c.espejo) { const q = geo.attributes.uv; for (let i = 0; i < q.count; i++) q.setX(i, 1 - q.getX(i)); }
    const mat = new THREE.MeshStandardMaterial({ map: tex, alphaTest: .5, roughness: 1, metalness: 0, side: THREE.DoubleSide, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: typeof k === 'number' ? k : .18 });
    const g = new THREE.Group(), m = new THREE.Mesh(geo, mat); m.castShadow = true; g.add(m); api.scene.add(g);
    const s = new THREE.Mesh(new THREE.PlaneGeometry(w * 1.5, w * .8).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: mancha(), color: '#0d0a08', transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -6 }));
    s.renderOrder = 3; api.scene.add(s);
    let au = null; if (c.aura) { au = new THREE.Mesh(new THREE.PlaneGeometry(h * 2.6, h * 2.6), luzMat(c.aura.color || '#b79cff')); au.renderOrder = 2; au.position.set(0, h / 2, -.06 * h); g.add(au); }
    if (c.ancla) anclasDef[c.ancla] = () => P(claves(c.u, tU, c.u), claves(c.v, tU, c.v), claves(c.dy, tU, 0) + h * 1.05);
    let tU = 0;
    actualizables.push(t => {
      tU = t; const e = suave((t - (c.t0 ?? -1)) / (c.entra ?? .6)) * (1 - suave((t - (c.t1 ?? 1e9)) / .4)) * claves(c.op, t, 1), ent = c.entrada || 'crece';
      g.visible = s.visible = e > .01 && t >= (c.t0 ?? -1); if (!g.visible) return;
      const b = P(claves(c.u, t, .5), claves(c.v, t, .5), 0), dy = claves(c.dy, t, 0), cam = api.camera.position, z = claves(c.escala, t, 1);
      g.position.copy(b); g.position.y += dy + (ent === 'sube' ? -(1 - e) * h * 1.02 : 0); g.rotation.set(0, Math.atan2(cam.x - b.x, cam.z - b.z), 0);
      m.rotation.z = claves(c.ladeo, t, 0) * Math.PI / 180; g.scale.set(z, z * (ent === 'crece' ? e : 1), z); if (typeof k !== 'number') mat.emissiveIntensity = claves(k, t, .18);
      if (au) au.material.opacity = claves(c.aura.op, t, .5) * e;
      s.position.copy(b).y += .02; s.rotation.y = g.rotation.y; s.scale.setScalar(z * (1 + dy * .35)); s.material.opacity = (c.mancha ?? .55) * e / (1 + dy * 1.6);
    });
  }

  // ---------- cristales de verdad: prisma de 6 caras desiguales con punta, facetas planas, borde claro y corazón encendido
  function geoCristal(r) {
    const n = 6, abajo = [], arriba = [], cuello = .66 + r() * .16; for (let i = 0; i < n; i++) { const a = (i + r() * .35) / n * Math.PI * 2, q = .8 + r() * .4; abajo.push([Math.cos(a) * q * .8, -.12, Math.sin(a) * q * .8]); arriba.push([Math.cos(a) * q, cuello + (r() - .5) * .16, Math.sin(a) * q]); }
    const pico = [(r() - .5) * .5, 1, (r() - .5) * .5], v = []; for (let i = 0; i < n; i++) { const j = (i + 1) % n; v.push(...abajo[i], ...arriba[i], ...arriba[j], ...abajo[i], ...arriba[j], ...abajo[j], ...arriba[i], ...pico, ...arriba[j]); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.computeVertexNormals(); return g;
  }
  function matCristal(color, claro, U) {
    const m = new THREE.MeshStandardMaterial({ color, roughness: .22, metalness: .05, flatShading: true });
    m.onBeforeCompile = sh => {
      sh.uniforms.uSlB = U.b; sh.uniforms.uSlC = { value: new THREE.Color(claro) };
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying float vSlY; varying vec3 vSlP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvSlY = position.y; vSlP = position;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vSlY; varying vec3 vSlP; uniform float uSlB; uniform vec3 uSlC;')
        .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
          float slF = pow(1. - abs(dot(normalize(normal), normalize(vViewPosition))), 2.2);
          float slV = .5 + .5 * sin(vSlP.x * 7. + vSlP.y * 11. + sin(vSlP.z * 9.) * 1.7);            // vetas de dentro
          totalEmissiveRadiance += diffuse * (.25 + .5 * smoothstep(.9, .0, vSlY) + .22 * slV) * uSlB + uSlC * (slF * .55 + smoothstep(.72, 1., vSlY) * .30) * uSlB;`);
    }; m.customProgramCacheKey = () => 'cristal_sl'; return m;
  }
  async function geoda(c) {
    const r = rnd(c.semilla || 7), U = { b: { value: 1 } }, A = c.alto || [.35, 1.1], VAR = 5, n = c.n ?? 60, geos = Array.from({ length: VAR }, () => geoCristal(r));
    const mats = [matCristal(c.color || '#6a3fb0', c.claro || '#e6d4ff', U), matCristal(c.color2 || '#8f62d8', c.claro || '#e6d4ff', U)], O = new THREE.Object3D(), G = [];
    const hueco = (c.hueco ?? 70) * Math.PI / 360, cx = [];
    for (let i = 0; i < n; i++) { let a = r() * Math.PI * 2; const q = Math.pow(r(), .75), R = c.r0 + (c.r1 - c.r0) * q, da = Math.abs(((a - Math.PI / 2 + Math.PI * 3) % (Math.PI * 2)) - Math.PI);   // +z = hacia la cámara
      const f = da < hueco ? .22 : 1, h = (A[0] + (A[1] - A[0]) * Math.pow(r(), 1.6)) * (1 - q * .35) * f, inc = .12 + q * .42 + r() * .2;
      cx.push({ du: Math.cos(a) * R / MAPA, dv: Math.sin(a) * R / D(), h, g: h * (.13 + r() * .10), inc, a, gy: r() * 6.3, t0: (c.t0 ?? 0) + q * (c.dur ?? 1.1) + r() * .22, v: i % VAR, mt: i % 3 ? 0 : 1 }); }
    for (const b of c.barras || []) { cx.push({ abs: b.pts, h: b.alto, g: b.alto * .10 + .055, inc: .03, a: r() * 6.3, gy: r() * 6.3, t0: b.t0, v: cx.length % VAR, mt: 1, barra: true });
      for (let k = 0; k < 4; k++) { const a = r() * 6.3; cx.push({ abs: [b.pts[0] + Math.cos(a) * .0014, b.pts[1] + Math.sin(a) * .0014], h: b.alto * (.18 + r() * .16), g: .04 + b.alto * .035, inc: .35, a, gy: r() * 6, t0: b.t0 + .05 + r() * .1, v: k, mt: 0 }); } }
    for (let v = 0; v < VAR; v++) for (let q = 0; q < 2; q++) { const L = cx.filter(x => x.v === v && x.mt === q); if (!L.length) continue; const m = new THREE.InstancedMesh(geos[v], mats[q], L.length); m.castShadow = true; m.receiveShadow = true; m.frustumCulled = false; api.scene.add(m); G.push([m, L]); }
    const luz = new THREE.PointLight(c.luzColor || '#a77bff', 0, 7, 1.3); api.scene.add(luz);
    const ch = chispas(cx.length * 3, c.claro || '#e6d4ff'), dir = cx.flatMap(x => [0, 1, 2].map(() => [r() * 6.3, .5 + r() * 1.3, .9 + r() * 1.5, r()]));
    if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, A[1] * 1.1);
    actualizables.push(t => {
      const e = vive(c, t, .7), on = e > .01; for (const [m] of G) m.visible = on; ch.m.visible = on; luz.intensity = 0; if (!on) return;
      U.b.value = claves(c.brillo, t, 1);
      const pos = x => x.abs ? P(x.abs[0], x.abs[1], 0) : P(c.u + x.du, c.v + x.dv, 0);
      for (const [m, L] of G) { L.forEach((x, i) => { const k = t < x.t0 ? 0 : rebote((t - x.t0) / (x.barra ? .7 : .85)) * e; O.position.copy(pos(x)); O.position.y -= .03;
        O.rotation.set(0, 0, 0); O.rotateOnWorldAxis(V(Math.sin(x.a), 0, -Math.cos(x.a)), x.inc * k); O.rotateY(x.gy); O.scale.set(x.g * (.4 + .6 * k), Math.max(x.h * k, 1e-4), x.g * (.4 + .6 * k)); if (k < .005) O.scale.setScalar(1e-5); O.updateMatrix(); m.setMatrixAt(i, O.matrix); }); m.instanceMatrix.needsUpdate = true; }
      cx.forEach((x, i) => { for (let j = 0; j < 3; j++) { const q = dir[i * 3 + j], w = (t - x.t0) / .75, p = pos(x); if (w > 0 && w < 1) { p.x += Math.cos(q[0]) * q[1] * w * .5; p.z += Math.sin(q[0]) * q[1] * w * .5; p.y += q[2] * w * (1 - w) * 2.2 + .05; } ch.pon(i * 3 + j, p, .05 + q[3] * .05, w > 0 && w < 1 ? (1 - w) * 1.2 : 0); } }); ch.listo();
      const L = P(c.u, c.v, A[1] * .8); luz.position.copy(L); luz.intensity = (c.luz ?? 5) * e * suave((t - (c.t0 ?? 0)) / 1.2) * U.b.value;
    });
  }

  async function estrellas(c) {
    const r = rnd(c.semilla || 3), n = c.a.length, EST = 26, ch = chispas(n * EST, c.color || '#c9a6ff', 10), nu = chispas(n * 2, '#ffffff', 11), gp = chispas(n * 8, c.color || '#c9a6ff', 9), an = c.a.map(() => [r() * 2 - 1, r()]), ang = Array.from({ length: n * 8 }, () => [r() * 6.3, .4 + r()]);
    const luz = new THREE.PointLight(c.color || '#c9a6ff', 0, 9, 1.2); api.scene.add(luz);
    actualizables.push(t => {
      const vuelo = c.vuelo ?? 1.5, on = t >= c.t0 && t < c.t0 + n * (c.cada ?? .09) + vuelo + 1; ch.m.visible = nu.m.visible = gp.m.visible = on; luz.intensity = 0; if (!on) return;
      const A = P(c.de[0], c.de[1], c.de[2] ?? .6);
      c.a.forEach((q, i) => {
        const B = P(q[0], q[1], .05), t0 = c.t0 + i * (c.cada ?? .09), lado = V(-(B.z - A.z), 0, B.x - A.x).normalize();
        const pt = k => { k = clamp(k); const e = k * k * (1.6 - .6 * k), p = A.clone().lerp(B, e); p.y += (c.arco ?? 3) * (.75 + an[i][1] * .5) * 4 * e * (1 - e) * .5 + Math.sin(k * Math.PI) * .3; p.addScaledVector(lado, an[i][0] * Math.sin(e * Math.PI) * (c.abre ?? 1.6)); return p; };
        const k = (t - t0) / vuelo, T = c.tam ?? .16;
        for (let j = 0; j < EST; j++) { const kk = k - j * .0125; ch.pon(i * EST + j, pt(kk), T * (1 - j / EST * .8), k > 0 && k < 1.32 && kk > 0 && kk < 1 ? Math.pow(1 - j / EST, 1.6) * .9 : 0); }
        const viva = k > 0 && k < 1; nu.pon(i * 2, pt(k), T * .9, viva ? 1.6 : 0); nu.pon(i * 2 + 1, pt(k), T * 3, viva ? .35 : 0);
        for (let j = 0; j < 8; j++) { const w = (k - 1) * vuelo / .55, a = ang[i * 8 + j], p = B.clone(); if (w > 0 && w < 1) { p.x += Math.cos(a[0]) * a[1] * w * .7; p.z += Math.sin(a[0]) * a[1] * w * .7; p.y += w * (1 - w) * 1.6 * a[1]; } gp.pon(i * 8 + j, p, T * .7, w > 0 && w < 1 ? 1 - w : 0); }
      }); ch.listo(); nu.listo(); gp.listo(); luz.position.copy(A); luz.intensity = 5 * suave((t - c.t0) / .15) * (1 - suave((t - c.t0 - n * (c.cada ?? .09)) / .6));
    });
  }

  async function sombra(c) {
    // silueta "mano" (24-dic): mujer con el brazo estirado hacia el blanco; el vestido solo, tumbado en el mapa, se leía como una mancha
    const mano = (g, w, h) => { const X = x => x * w, Y = y => y * h; g.fillStyle = '#fff'; g.strokeStyle = '#fff'; g.lineCap = g.lineJoin = 'round'; g.filter = 'blur(2px)';
      g.beginPath(); g.moveTo(X(.12), Y(1)); g.bezierCurveTo(X(.24), Y(.84), X(.33), Y(.74), X(.36), Y(.64)); g.bezierCurveTo(X(.30), Y(.58), X(.27), Y(.52), X(.31), Y(.475)); g.lineTo(X(.42), Y(.455)); g.lineTo(X(.54), Y(.455)); g.lineTo(X(.66), Y(.47)); g.bezierCurveTo(X(.69), Y(.53), X(.62), Y(.58), X(.59), Y(.64)); g.bezierCurveTo(X(.64), Y(.74), X(.72), Y(.84), X(.84), Y(1)); g.fill();
      g.beginPath(); g.ellipse(X(.475), Y(.375), X(.095), Y(.052), 0, 0, 7); g.fill(); g.fillRect(X(.435), Y(.41), X(.08), Y(.06)); for (const [x, y, q] of [[.38, .355, .055], [.57, .355, .055], [.40, .335, .05], [.55, .335, .05], [.475, .322, .06], [.37, .385, .045], [.58, .385, .045]]) { g.beginPath(); g.ellipse(X(x), Y(y), X(q), Y(q * .52), 0, 0, 7); g.fill(); }
      g.lineWidth = X(.105); g.beginPath(); g.moveTo(X(.63), Y(.49)); g.lineTo(X(.80), Y(.36)); g.stroke(); g.lineWidth = X(.075); g.beginPath(); g.moveTo(X(.80), Y(.36)); g.lineTo(X(.70), Y(.17)); g.stroke(); g.beginPath(); g.ellipse(X(.685), Y(.142), X(.062), Y(.032), -.25, 0, 7); g.fill();
      for (const [x, y, x2, y2] of [[.635, .125, .575, .062], [.665, .118, .635, .030], [.700, .118, .705, .018], [.730, .125, .775, .038], [.725, .155, .815, .112]]) { g.lineWidth = X(.027); g.beginPath(); g.moveTo(X(x), Y(y)); g.lineTo(X(x2), Y(y2)); g.stroke(); }
      g.lineWidth = X(.085); g.beginPath(); g.moveTo(X(.335), Y(.49)); g.lineTo(X(.235), Y(.60)); g.lineTo(X(.27), Y(.71)); g.stroke(); g.filter = 'none'; };
    const im = c.imagen ? (await cargar(c.imagen)).image : null, tex = lienzo(768, 1536, (g, w, h) => { if (!im) mano(g, w, h); else { g.filter = 'blur(2px)'; g.drawImage(im, 40, 30, w - 80, h - 60); g.filter = 'none'; } g.globalCompositeOperation = 'source-in'; g.fillStyle = '#fff'; g.fillRect(0, 0, w, h);
      g.globalCompositeOperation = 'destination-in'; const q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, 'rgba(0,0,0,.92)'); q.addColorStop(.66, 'rgba(0,0,0,1)'); q.addColorStop(.98, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(0, 0, w, h); });
    const tex2 = c.filo ? lienzo(768, 1536, (g, w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; const x = k.getContext('2d'); x.drawImage(tex.image, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = c.color || '#150a22'; x.fillRect(0, 0, w, h); g.filter = `drop-shadow(0 0 5px ${c.filo}) drop-shadow(0 0 12px ${c.filo})`; g.drawImage(k, 0, 0); g.filter = 'none'; g.globalCompositeOperation = 'destination-in'; const q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, 'rgba(0,0,0,1)'); q.addColorStop(.68, 'rgba(0,0,0,1)'); q.addColorStop(.93, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(0, 0, w, h); }) : null;
    const NX = 24, NY = 72, geo = new THREE.PlaneGeometry(1, 1, NX, NY), pos = geo.attributes.position, uv = geo.attributes.uv;
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex2 || tex, color: tex2 ? '#ffffff' : c.color || '#150a22', transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 })); m.renderOrder = 4; m.frustumCulled = false; api.scene.add(m);
    actualizables.push(t => {
      const o = claves(c.op, t, .8) * (t >= (c.t0 ?? -1) ? 1 : 0); m.visible = o > .01; if (!m.visible) return; m.material.opacity = o;
      const [au, av] = c.pie, [bu, bv] = c.hasta, k = claves(c.avance, t, 1), du = bu - au, dv = bv - av, L = Math.hypot(du * MAPA, dv * D()) || 1, nx = -dv * D() / L, nz = du * MAPA / L, W2 = c.ancho ?? 2;
      for (let i = 0; i < pos.count; i++) { const s = uv.getX(i) - .5, q = uv.getY(i) * k, an = W2 * (.55 + .75 * uv.getY(i)), u = au + du * q + nx * s * an / MAPA, v = av + dv * q + nz * s * an / D(); pos.setXYZ(i, (u - .5) * MAPA, suelo(u, v) + .035, (v - .5) * D()); } pos.needsUpdate = true;
    });
  }

  async function baliza(c) {
    const h = c.alto ?? 7, col = c.color || '#ffe6b0', tex = lienzo(64, 256, (g, w, hh) => { const a = g.createLinearGradient(0, 0, w, 0); [[0, 0], [.32, .10], [.46, .8], [.5, 1], [.54, .8], [.68, .10], [1, 0]].forEach(([k, o]) => a.addColorStop(k, `rgba(255,255,255,${o})`)); g.fillStyle = a; g.fillRect(0, 0, w, hh); g.globalCompositeOperation = 'destination-in'; const q = g.createLinearGradient(0, 0, 0, hh); q.addColorStop(0, 'rgba(0,0,0,0)'); q.addColorStop(.45, 'rgba(0,0,0,.55)'); q.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = q; g.fillRect(0, 0, w, hh); });
    const G = new THREE.Group(), hz = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).translate(0, .5, 0), luzMat(col, { map: tex, side: THREE.DoubleSide })), pie = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), luzMat(col, { polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 }));
    const aro = [0, 1].map(() => new THREE.Mesh(new THREE.RingGeometry(.94, 1, 96).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 })));
    [hz, pie, ...aro].forEach(o => { o.renderOrder = 10; G.add(o); }); api.scene.add(G); const luz = new THREE.PointLight(col, 0, 12, 1.2); G.add(luz); const ch = chispas(26, col, 10), r = rnd(9), q = Array.from({ length: 26 }, () => [r() * 6.3, r(), r()]);
    if (c.ancla) anclasDef[c.ancla] = () => P(c.u, c.v, h * .55);
    actualizables.push(t => {
      const w = t - c.t0, e = vive(c, t); G.visible = ch.m.visible = e > .01 && w >= 0; if (!G.visible) return; const b = P(c.u, c.v, .03), cam = api.camera.position, cae = suave5(w / .28); G.position.copy(b);
      hz.rotation.y = Math.atan2(cam.x - b.x, cam.z - b.z); hz.scale.set((c.ancho ?? .9) * (1 + 1.6 * Math.exp(-Math.max(w - .28, 0) * 6) * cae), h * 1.5, 1); hz.position.y = (1 - cae) * h * 1.6; hz.material.opacity = e * (.85 + .1 * Math.sin(t * 5));
      const k = Math.max(w - .24, 0); pie.scale.setScalar((c.ancho ?? .9) * 2.6); pie.material.opacity = e * suave(k / .2) * .8; aro.forEach((a, i) => { const z = ((k * .75 + i * .5) % 1); a.scale.setScalar(.25 + z * 2.4); a.material.opacity = k > 0 && k * .75 + i * .5 > i * .5 ? e * (1 - z) * .75 : 0; });
      luz.position.y = .8; luz.intensity = e * suave(k / .15) * (5 + 22 * Math.exp(-k * 5));
      q.forEach((x, i) => { const z = (x[1] + t * (.18 + x[2] * .2)) % 1, p = b.clone(); p.x += Math.cos(x[0] + t * .6) * .34; p.z += Math.sin(x[0] + t * .6) * .34; p.y += z * h * .6; ch.pon(i, p, .07, k > 0 ? e * Math.sin(z * Math.PI) * .9 : 0); }); ch.listo();
    });
  }
  return { figura_sl: figura, geoda_sl: geoda, escala_sl: geoda, estrellas_sl: estrellas, sombra_sl: sombra, baliza_sl: baliza };
}
