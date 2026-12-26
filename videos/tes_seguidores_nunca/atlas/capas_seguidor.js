// CAPAS PROPIAS de tes_seguidores_nunca (25-dic-2026, Gavilán): LAS DOS HUELLAS. E.modulos = ['/videos/tes_seguidores_nunca/atlas/capas_seguidor.js'].
//   ficha          pieza de mesa que camina a saltitos y deja PISADAS de su color: tú (figura de hierro, base de oro) o el seguidor (moneda con su cara, base de hueso)
//   ojo_sigilo     el ojo de sigilo del HUD de Skyrim, dibujado, que se abre y se cierra sobre una ficha
//   cartel_2x1     letrero de taberna colgado de cadenas que se parte por la mitad
//   hechizos_cero  orbes de fuego, hielo y rayo que intentan encender y se apagan en humo
//   notas_flauta   pentagrama que sale en espiral de la flauta, con las notas viajando por él
//   camino_vivo    camino sobre el mapa con flechas que corren hacia donde va la caravana
//   peajes         barreras de peaje que se levantan al pagar, con lluvia de monedas
//   contador       cifra grande que corre
//   lazo           arco de luz de una ficha a otra con su etiqueta (árbol de familia, distancia)
//   marea          columna de mar que sube con el nivel, con regla de marcas
//   tormenta_hielo nube de ventisca que avanza y atraviesa a todos, con esquirlas y escarcha en el suelo
//   correa         correa de cuero elástica entre el poste y el perro
//   onda_voz       barras de voz entre dos fichas (la tuya vibra; la suya, plana)
//   hitos          mojones de piedra con el nivel tallado
export function registrar(api) {
  const { THREE, GLTFLoader, SkeletonUtils, claves, rnd, suave, rebote, clamp, P, actualizables, cargarImg } = api;
  const FAM = '"Bahnschrift SemiCondensed", "Bahnschrift", "Arial Narrow", sans-serif', ADD = THREE.AdditiveBlending;
  const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V3(0, 1, 0), RAD = Math.PI / 180;
  const COL = { oro: ['#d8a233', '#ffd873', '#8a5f14'], hueso: ['#cfc4a8', '#f4ecd6', '#7d7058'], negra: ['#26211c', '#6b6259', '#0d0b09'], rojo: ['#7c1f16', '#ff6a4e', '#3a0c08'], verde: ['#4e7a3a', '#b7f08c', '#23401a'] };
  const _tx = {};
  function radial(a, b) {
    const k = a + b; if (_tx[k]) return _tx[k];
    const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d'), q = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    q.addColorStop(0, a); q.addColorStop(.3, a.replace(/[\d.]+\)$/, '.5)')); q.addColorStop(1, b); g.fillStyle = q; g.fillRect(0, 0, 128, 128);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return (_tx[k] = t);
  }
  const lienzoTx = (w, h, fn) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; fn(cv.getContext('2d'), w, h); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const sprite = (tex, orden, o = {}) => { const s = new THREE.Sprite(new THREE.SpriteMaterial(Object.assign({ map: tex, transparent: true, depthWrite: false }, o)));
    s.renderOrder = orden; s.visible = false; s.frustumCulled = false; api.scene.add(s); return s; };
  const malla = (geo, mat, orden, padre) => { const m = new THREE.Mesh(geo, mat); m.renderOrder = orden || 0; m.frustumCulled = false; (padre || api.scene).add(m); return m; };
  function lienzo(w, h, orden = 20) {
    const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
    return { cv, g: cv.getContext('2d'), tx, sp: sprite(tx, orden, { depthTest: false, fog: false }), firma: '' };
  }
  function texto(g, s, x, y, px, color, max, peso = 800) {
    g.font = `${peso} ${px}px ${FAM}`; if (max) { const w = g.measureText(s).width; if (w > max) { px *= max / w; g.font = `${peso} ${px}px ${FAM}`; } }
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = px * .16; g.strokeStyle = 'rgba(6,5,4,.97)'; g.strokeText(s, x, y); g.fillStyle = color; g.fillText(s, x, y);
  }
  function caja(g, x, y, w, h, r, fondo, borde, ancho = 8) { g.fillStyle = fondo; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); if (borde) { g.lineWidth = ancho; g.strokeStyle = borde; g.stroke(); } }
  const puntos = (n, color, tam, orden, op = {}) => { const pos = new Float32Array(n * 3), geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const m = new THREE.Points(geo, new THREE.PointsMaterial(Object.assign({ color, size: tam, map: radial('rgba(255,255,255,1)', 'rgba(255,255,255,0)'), transparent: true, depthWrite: false, blending: ADD }, op)));
    m.visible = false; m.frustumCulled = false; m.renderOrder = orden; api.scene.add(m); return { m, pos, geo, pon: () => { geo.attributes.position.needsUpdate = true; } }; };
  const madera = (w, h, tono = '#6d4a2b', sem = 3) => lienzoTx(w, h, g => { const r = rnd(sem); g.fillStyle = tono; g.fillRect(0, 0, w, h);
    for (let i = 0; i < h / 3; i++) { g.strokeStyle = `rgba(${r() < .5 ? '20,10,4' : '190,140,90'},${.05 + r() * .13})`; g.lineWidth = 1 + r() * 3; const y = r() * h; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + (r() - .5) * 16, w * .7, y + (r() - .5) * 16, w, y + (r() - .5) * 10); g.stroke(); }
    for (let i = 1; i < 4; i++) { g.fillStyle = 'rgba(12,6,2,.55)'; g.fillRect(0, h * i / 4 - 2, w, 4); } });

  // recorrido [[t, u, v]…] → posición suave que no frena en cada clave (Fritsch-Carlson), con distancia recorrida
  function ruta(K) {
    const ts = K.map(q => q[0]), n = ts.length;
    const curva = ys => { const d = [], m = new Array(n).fill(0); for (let i = 0; i < n - 1; i++) d.push((ys[i + 1] - ys[i]) / Math.max(ts[i + 1] - ts[i], 1e-6));
      for (let i = 1; i < n - 1; i++) { if (d[i - 1] * d[i] <= 0) continue; const h0 = ts[i] - ts[i - 1], h1 = ts[i + 1] - ts[i], a = 2 * h1 + h0, b = h1 + 2 * h0; m[i] = (a + b) / (a / d[i - 1] + b / d[i]); }
      return t => { if (n === 1 || t <= ts[0]) return ys[0]; if (t >= ts[n - 1]) return ys[n - 1]; let i = 0; while (i < n - 2 && t > ts[i + 1]) i++; const h = ts[i + 1] - ts[i], s = (t - ts[i]) / h, s2 = s * s, s3 = s2 * s;
        return (2 * s3 - 3 * s2 + 1) * ys[i] + (s3 - 2 * s2 + s) * h * m[i] + (-2 * s3 + 3 * s2) * ys[i + 1] + (s3 - s2) * h * m[i + 1]; }; };
    const U = curva(K.map(q => q[1])), V = curva(K.map(q => q[2])), M = 900, A = ts[0], B = ts[n - 1], acu = [0], T = [A];
    for (let i = 1; i <= M; i++) { const t = A + (B - A) * i / M, p = A + (B - A) * (i - 1) / M; T.push(t); acu.push(acu[i - 1] + Math.hypot((U(t) - U(p)) * 100, (V(t) - V(p)) * api.D)); }
    const dist = t => { if (t <= A || B <= A) return 0; if (t >= B) return acu[M]; const x = (t - A) / (B - A) * M, i = Math.floor(x); return acu[i] + (acu[Math.min(i + 1, M)] - acu[i]) * (x - i); };
    const cuando = d => { let a = 0, b = M; while (a < b) { const m = (a + b) >> 1; if (acu[m] < d) a = m + 1; else b = m; } return T[a]; };
    const rumbo = t => { for (const e of [.05, .2, .6]) { const du = (U(t + e) - U(t - e)) * 100, dv = (V(t + e) - V(t - e)) * api.D; if (Math.hypot(du, dv) > .01) return Math.atan2(du, dv); } return null; };
    return { U, V, dist, cuando, rumbo, total: acu[M], A, B };
  }
  const _pis = {};
  function pisada(tipo, col) { const k = tipo + col; return _pis[k] || (_pis[k] = lienzoTx(128, 192, g => {      // punta hacia arriba (−z)
    const f = (gr, c) => { g.fillStyle = c; g.strokeStyle = c; g.lineWidth = gr; g.lineJoin = 'round';
      const e = (x, y, a, b) => { g.beginPath(); g.ellipse(x, y, a, b, 0, 0, 6.2832); g.fill(); if (gr) g.stroke(); };
      if (tipo === 'pata') { e(64, 128, 34, 28); e(24, 78, 14, 20); e(50, 50, 14, 21); e(80, 50, 14, 21); e(106, 78, 14, 20); }
      else { g.beginPath(); g.moveTo(38, 108); g.bezierCurveTo(14, 60, 34, 14, 66, 14); g.bezierCurveTo(100, 14, 108, 62, 88, 108); g.closePath(); g.fill(); if (gr) g.stroke(); e(63, 148, 25, 28); } };
    f(16, 'rgba(20,12,5,.92)'); f(0, col); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(20,12,5,.28)'; for (let y = 34; y < 104; y += 17) if (tipo !== 'pata') g.fillRect(20, y, 90, 5); })); }
  const cacheG = {}; const glb = u => cacheG[u] || (cacheG[u] = new GLTFLoader().loadAsync(u));

  // ------------------------------------------------------------------ FICHA
  // c: camina [[t,u,v]] · color (oro|hueso|negra|rojo) · A (diámetro de la moneda) · imagen | gltf (+ altoG, frente, clip [[t, nombre, vel]]) · nombre · sub · dorso (cifra del reverso)
  //    t0 · t1 · dy · agacha · rojo · hielo · hunde (tinte de agua) · voltea [[t,°]] · mira [[t,°]] (0 = a la cámara) · tumba [[t,°]] · tam [[t,k]]
  //    huellas (false) · pisada ('bota'|'pata') · corta [[ta,tb]] · dejan [[t, op]] · placa (px extra de escala, 0 = sin placa) · placaDy · paso
  async function capaFicha(c) {
    const A = c.A || 2, C = COL[c.color || 'hueso'], R = ruta(c.camina), t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, G = new THREE.Group(), cuerpo = new THREE.Group(); api.scene.add(G); G.add(cuerpo); G.visible = false;
    const perf = [[0, 0], [.50, 0], [.52, .03], [.50, .07], [.43, .085], [.42, .12], [.36, .135], [.34, .17], [0, .17]].map(([x, y]) => new THREE.Vector2(x * A, y * A));
    const mBase = new THREE.MeshStandardMaterial({ color: C[0], emissive: C[0], emissiveIntensity: .16, roughness: .38, metalness: c.color === 'oro' ? .55 : .1 }), base = malla(new THREE.LatheGeometry(perf, 48), mBase, 0, G); base.castShadow = base.receiveShadow = true;
    const mAro = new THREE.MeshStandardMaterial({ color: C[1], emissive: C[1], emissiveIntensity: .22, roughness: .3, metalness: c.color === 'oro' ? .6 : .15 });
    let mezc = null, clip = null, fig = null, piel = [];
    if (c.gltf) {
      const g = await glb(c.gltf); fig = SkeletonUtils.clone(g.scene); const re = c.oculta ? new RegExp(c.oculta, 'i') : null, fuera = []; fig.updateMatrixWorld(true);
      fig.traverse(o => { if (o.isMesh) { if (re && re.test(o.name)) fuera.push(o); else { o.castShadow = o.receiveShadow = true; o.frustumCulled = false; o.material = o.material.clone(); const m = o.material; if (m.map) m.map.colorSpace = THREE.SRGBColorSpace; m.alphaTest = c.alfa ? .4 : 0; m.transparent = false; m.metalness = Math.min(m.metalness ?? 0, .3); m.side = THREE.DoubleSide;
        if (m.map && m.emissive) { m.emissive = new THREE.Color('#ffffff'); m.emissiveMap = m.map; m.emissiveIntensity = c.realce ?? .8; } piel.push(m); } } }); fuera.forEach(o => o.parent.remove(o));
      const b = new THREE.Box3().setFromObject(fig), H = (c.altoG || 1.35) * A, k = H / (b.max.y - b.min.y || 1); fig.scale.setScalar(k); fig.position.set(-(b.min.x + b.max.x) / 2 * k, -b.min.y * k + .17 * A, -(b.min.z + b.max.z) / 2 * k);
      if (c.centro) { fig.position.x = -c.centro[0] * k; fig.position.z = -c.centro[1] * k; }
      if (c.pies) { fig.position.x = -c.pies[0] * k; fig.position.z = -c.pies[1] * k; } const piv = new THREE.Group(); piv.rotation.y = (c.frente || 0) * RAD; piv.add(fig); cuerpo.add(piv);
      if (g.animations.length) { mezc = new THREE.AnimationMixer(fig); clip = {}; for (const a of g.animations) { const x = mezc.clipAction(a); x.play(); x.weight = 0; x.paused = true; clip[a.name] = x; } }
    } else {
      const im = await cargarImg(c.imagen).catch(() => null), r = .5 * A, gr = .1 * A, mon = new THREE.Group(); mon.position.y = .13 * A + r; cuerpo.add(mon); cuerpo.userData.mon = mon;
      const canto = malla(new THREE.CylinderGeometry(r, r, gr, 72).rotateX(Math.PI / 2), mAro, 0, mon); canto.castShadow = true;
      for (const s of [1, -1]) { const t = malla(new THREE.TorusGeometry(r * .93, .045 * A, 14, 80), mAro, 0, mon); t.position.z = s * gr / 2; t.castShadow = true; }
      const cara = lienzoTx(512, 512, g => { g.fillStyle = '#17120e'; g.fillRect(0, 0, 512, 512); if (im) g.drawImage(im, 0, 0, 512, 512); else { g.fillStyle = '#0c0a08'; g.fillRect(0, 0, 512, 512); }
        const q = g.createRadialGradient(256, 256, 170, 256, 256, 262); q.addColorStop(0, 'rgba(0,0,0,0)'); q.addColorStop(1, 'rgba(0,0,0,.6)'); g.fillStyle = q; g.fillRect(0, 0, 512, 512);
        if (c.signo) { texto(g, c.signo, 256, 270, 330, c.color === 'negra' ? '#fff3d6' : C[1]); } });
      const mC = new THREE.MeshStandardMaterial({ map: cara, emissive: '#ffffff', emissiveMap: cara, emissiveIntensity: .5, roughness: .75 }); piel.push(mC);
      const f = malla(new THREE.CircleGeometry(r * .92, 64), mC, 1, mon); f.position.z = gr / 2 + .012 * A;
      const dor = lienzoTx(512, 512, g => { g.fillStyle = '#1b1510'; g.fillRect(0, 0, 512, 512); g.strokeStyle = C[1]; g.lineWidth = 10; g.beginPath(); g.arc(256, 256, 222, 0, 6.2832); g.stroke();
        texto(g, 'TOPE', 256, 122, 92, '#f8efd8', 330); texto(g, String(c.dorso ?? ''), 256, 300, 268, c.dorsoColor || '#ff8a6a', 400); });
      const mD = new THREE.MeshStandardMaterial({ map: dor, emissive: '#ffffff', emissiveMap: dor, emissiveIntensity: .62, roughness: .8 }); piel.push(mD); const d = malla(new THREE.CircleGeometry(r * .92, 64), mD, 1, mon); d.position.z = -gr / 2 - .012 * A; d.rotation.y = Math.PI;
    }
    // sombra de contacto y halo rojo del defecto
    const som = malla(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: radial('rgba(0,0,0,.95)', 'rgba(0,0,0,0)'), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }), 3); som.visible = false;
    const alerta = malla(new THREE.RingGeometry(.86, 1, 80).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ff3a22', transparent: true, depthWrite: false, side: THREE.DoubleSide }), 7); alerta.visible = false;
    // pisadas
    const paso = c.paso || .46 * A, N = c.huellas === false ? 0 : Math.min(420, Math.floor(R.total / paso)), H = [];
    for (let i = 0; i < N; i++) { const d = (i + .5) * paso, t = R.cuando(d); if (c.corta && c.corta.some(([a, b]) => t >= a && t < b)) continue; const ru = R.rumbo(t) ?? 0, l = (i % 2 ? 1 : -1) * .17 * A, u = R.U(t), v = R.V(t); H.push({ t, u: u + Math.cos(ru) * l / 100, v: v - Math.sin(ru) * l / api.D, ru }); }
    const hm = H.length ? new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1.5).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: pisada(c.pisada || 'bota', c.colorPisada || C[1]), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 }), H.length) : null;
    if (hm) { hm.renderOrder = 4; hm.frustumCulled = false; api.scene.add(hm); }
    // placa: nombre + tope
    const L = c.nombre || c.sub ? lienzo(640, c.sub && c.nombre ? 268 : 150, 22) : null, pk = c.placa ?? 1;
    const pinta = rojo => { const g = L.g, dos = c.sub && c.nombre; g.clearRect(0, 0, 640, 268); const b = rojo ? '#ff5a40' : C[1]; caja(g, 10, 10, 620, dos ? 248 : 130, 30, 'rgba(14,11,8,.97)', b, 10);
      if (c.nombre) texto(g, c.nombre, 320, 78, 104, '#fbf4e2', 570); if (c.sub) texto(g, c.sub, 320, dos ? 188 : 78, dos ? 100 : 104, c.subColor || '#ff9a78', 570); L.tx.needsUpdate = true; };
    const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = V3(), cRojo = new THREE.Color('#ff3a22'), cHielo = new THREE.Color('#9fdcff'), cAro = new THREE.Color(C[1]), tmp = new THREE.Color();
    actualizables.push(t => {
      const sal = 1 - suave((t - t1) / .4), vis = t >= t0 && sal > .01; G.visible = som.visible = vis; if (L) L.sp.visible = vis; alerta.visible = false;
      if (hm) { const op = claves(c.dejan, t, 1) * (c.quedan ? 1 : sal); hm.visible = op > .01 && t >= t0; if (hm.visible) { H.forEach((h, i) => { const e = t - h.t, k = e < 0 ? 1e-4 : (1 + .6 * Math.exp(-e * 9)) * clamp(e / .06) * (c.tamPisada || .46) * A; Q.setFromAxisAngle(UP, h.ru + Math.PI); S.set(k, k, k); M4.compose(P(h.u, h.v, c.pisDy ?? .05), Q, S); hm.setMatrixAt(i, M4); }); hm.instanceMatrix.needsUpdate = true; hm.material.opacity = op; } }
      if (!vis) return;
      const en = c.entra === 'nada' ? 1 : rebote((t - t0) / .5), cae = c.entra === 'cae' ? 5 * (1 - suave((t - t0) / .32)) : 0, d = R.dist(t), mov = clamp((R.dist(t + .06) - R.dist(t - .06)) / (.12 * .5 * A)), salto = Math.abs(Math.sin(Math.PI * d / (paso * 2))) * (c.brinco ?? .2) * A * mov;
      const pos = P(R.U(t), R.V(t), claves(c.dy, t, 0)), piso = pos.y; pos.y += salto + cae; G.position.copy(pos); const lejos = api.camera.position.distanceTo(pos) * .63, crece = Math.max(1, (c.minF ?? .078) * lejos / A), tk = claves(c.tam, t, 1) * en * sal * crece; G.scale.setScalar(Math.max(.001, tk));
      const ag = claves(c.agacha, t, 0), cam = api.camera.position, yawC = Math.atan2(cam.x - pos.x, cam.z - pos.z), pit = Math.atan2(cam.y - pos.y, Math.hypot(cam.x - pos.x, cam.z - pos.z));
      const ru = R.rumbo(clamp(t, R.A, R.B)); let yaw = yawC;
      if (fig) { const mi = c.mira ? yawC + claves(c.mira, t, 0) * RAD : null; yaw = mi ?? (ru === null ? yawC : ru); }
      cuerpo.rotation.set(0, yaw, 0); cuerpo.scale.setScalar(1 - .26 * ag); if (fig) cuerpo.rotateX(.3 * ag); cuerpo.position.y = fig ? .17 * A * .26 * ag : 0;
      const tb = claves(c.tumba, t, 0) * RAD; cuerpo.rotateZ(tb + .09 * Math.sin(Math.PI * d / paso) * mov);
      const mon = cuerpo.userData.mon; if (mon) { mon.rotation.set(-Math.min(pit, 1.1) * (c.inclina ?? .55), 0, 0); mon.rotateY(claves(c.voltea, t, 0) * RAD); }
      if (mezc && c.clip) { let k = null; for (const q of c.clip) if (t >= q[0]) k = q; k = k || c.clip[0]; for (const n in clip) { const x = clip[n]; x.weight = n === k[1] ? 1 : 0; if (n === k[1]) x.time = clamp((t - k[0]) * k[2] + (k[3] || 0), 0, x.getClip().duration - .001); } mezc.update(0); }
      const rj = claves(c.rojo, t, 0), hi = claves(c.hielo, t, 0), hu = claves(c.hunde, t, 0), late = .5 + .5 * Math.sin(t * 7);
      mAro.color.copy(cAro).lerp(cRojo, rj).lerp(cHielo, hi * .8); mAro.emissive.copy(mAro.color); mAro.emissiveIntensity = .22 + .55 * rj * late + .4 * hi; if (fig) { mBase.color.set(C[0]).lerp(cRojo, rj * .8).lerp(cHielo, hi * .8); }
      piel.forEach(m => { if (m.color) m.color.set('#ffffff').lerp(tmp.set('#7fc6f2'), hi * .85).lerp(tmp.set('#4e8296'), hu * .75); if (m.emissive) m.emissive.set('#ffffff').lerp(tmp.set('#5ab4ea'), hi * .8).lerp(tmp.set('#2d6d86'), hu * .8); });
      som.position.set(pos.x, piso + .03, pos.z); som.scale.setScalar(A * 1.75 * tk * (1 - .35 * clamp((salto + cae) / A))); som.material.opacity = .75 * clamp(1 - (salto + cae) / (2 * A));
      if (rj > .02) { alerta.visible = true; const e = (t * .9) % 1; alerta.position.set(pos.x, piso + .07, pos.z); alerta.scale.setScalar(A * (.6 + .55 * e)); alerta.material.opacity = rj * (1 - e) * .95; }
      if (L) { const f = rj > .4 ? 'r' : 'n'; if (f !== L.firma) { L.firma = f; pinta(f === 'r'); } const h = Math.max(.56 * A * pk * (L.cv.height / 268), (c.minP ?? .078) * lejos * (L.cv.height / 268)), kP = suave((t - t0 - .15) / .3) * sal; L.sp.center.set(.5, c.placaArriba ? 0 : 1); L.sp.position.copy(pos); L.sp.position.y += c.placaArriba ? ((fig ? (c.altoG || 1.35) + .2 : 1.2) * A * (1 - .35 * ag)) * tk + (c.placaDy || 0) : (c.placaDy ?? .02 * A) * crece;
        if (!c.placaArriba) { const q = V3(cam.x - pos.x, 0, cam.z - pos.z).normalize(); L.sp.position.addScaledVector(q, .56 * A * crece); }
        L.sp.scale.set(h * L.cv.width / L.cv.height * Math.max(.01, kP), h, 1); L.sp.material.opacity = kP; }
    });
  }

  // ------------------------------------------------------------------ OJO_SIGILO   c: camina · dy · A (ancho) · abre [[t,0-1]] · t0 · t1 · color · rojo [[t,k]]
  function capaOjoSigilo(c) {
    const R = ruta(c.camina), A = c.A || 2.4, L = lienzo(640, 360, 23), t0 = c.t0, t1 = c.t1 ?? 1e9;
    const pinta = (k, rj) => { const g = L.g, col = rj > .5 ? '#ff5a40' : c.color || '#f6f1e2', h = 18 + 118 * k; g.clearRect(0, 0, 640, 360); g.lineCap = 'round'; g.lineJoin = 'round';
      const ojo = () => { g.beginPath(); g.moveTo(70, 180); g.quadraticCurveTo(320, 180 - h * 1.75, 570, 180); g.quadraticCurveTo(320, 180 + h * 1.75, 70, 180); g.closePath(); };
      ojo(); g.fillStyle = 'rgba(10,8,6,.9)'; g.fill(); g.lineWidth = 46; g.strokeStyle = 'rgba(8,6,4,.95)'; ojo(); g.stroke(); g.lineWidth = 22; g.strokeStyle = col; ojo(); g.stroke();
      if (k > .08) { g.save(); ojo(); g.clip(); g.fillStyle = col; g.beginPath(); g.arc(320, 180, 74, 0, 6.2832); g.fill(); g.fillStyle = '#0b0806'; g.beginPath(); g.ellipse(320, 180, 24, 60, 0, 0, 6.2832); g.fill(); g.restore(); }
      for (const [x, a] of [[70, 1], [570, -1]]) { g.lineWidth = 40; g.strokeStyle = 'rgba(8,6,4,.95)'; g.beginPath(); g.moveTo(x, 180); g.lineTo(x - a * 40, 180); g.stroke(); g.lineWidth = 18; g.strokeStyle = col; g.stroke(); } L.tx.needsUpdate = true; };
    actualizables.push(t => { const env = suave((t - t0) / .3) * (1 - suave((t - t1) / .35)), vis = env > .01 && t >= t0; L.sp.visible = vis; if (!vis) return; const k = clamp(claves(c.abre, t, 1)), rj = claves(c.rojo, t, 0), f = `${k.toFixed(2)}|${rj > .5}`;
      if (f !== L.firma) { L.firma = f; pinta(k, rj); } const p = P(R.U(t), R.V(t), claves(c.dy, t, 2.6)); L.sp.position.copy(p); const s = A * (1 + .05 * Math.sin(t * 5) * rj) * (.6 + .4 * env); L.sp.scale.set(s, s * .5625, 1); L.sp.material.opacity = env; });
  }

  // ------------------------------------------------------------------ CARTEL_2X1   c: u, v, dy (altura del travesaño) · A (ancho 4.6) · izq, der, arriba (textos) · t0 · t1 · rompe (t) · giro
  function capaCartel2x1(c) {
    const A = c.A || 4.6, B = A * .62, t0 = c.t0, t1 = c.t1 ?? 1e9, G = new THREE.Group(), col = new THREE.Group(); api.scene.add(G); G.add(col); G.visible = false;
    const tab = lienzoTx(1200, 744, (g, w, h) => { g.drawImage(madera(w, h, '#7a5230', 9).image, 0, 0); g.strokeStyle = '#e2b75c'; g.lineWidth = 18; g.strokeRect(30, 30, w - 60, h - 60); g.strokeStyle = 'rgba(30,16,6,.9)'; g.lineWidth = 6; g.strokeRect(46, 46, w - 92, h - 92);
      texto(g, c.arriba || '2 × 1', w / 2, 216, 300, '#ffe19a', 820); g.fillStyle = 'rgba(226,183,92,.95)'; g.fillRect(90, 398, w - 180, 9); texto(g, c.izq || 'ESPADA', w * .27, 560, 150, '#fbf2dc', 440); texto(g, '+', w / 2, 556, 130, '#ffe19a'); texto(g, c.der || 'HECHIZO', w * .73, 560, 150, '#fbf2dc', 440); });
    const lado = madera(256, 256, '#4c331d', 4), mk = i => { const g = new THREE.BoxGeometry(A / 2, B, A * .035), uv = g.attributes.uv; for (let q = 16; q < 24; q++) uv.setX(q, uv.getX(q) / 2 + (q < 20 ? i : 1 - i) / 2);
      const mt = new THREE.MeshStandardMaterial({ map: tab, emissive: '#ffffff', emissiveMap: tab, emissiveIntensity: .38, roughness: .8 }), ml = new THREE.MeshStandardMaterial({ map: lado, roughness: .9 }); const m = malla(g, [ml, ml, ml, ml, mt, mt], 0, col); m.castShadow = true; return m; };
    const m0 = mk(0), m1 = mk(1), hierro = new THREE.MeshStandardMaterial({ color: '#4a4640', metalness: .5, roughness: .45, emissive: '#2a2723', emissiveIntensity: .5 }), palo = new THREE.MeshStandardMaterial({ map: lado, roughness: .9 });
    const y0 = c.dy || 4.4, tr = malla(new THREE.BoxGeometry(A * 1.16, .18, .22), palo, 0, G); tr.position.y = y0; tr.castShadow = true; for (const s of [-1, 1]) { const p = malla(new THREE.CylinderGeometry(.11, .14, y0 + .3, 12), palo, 0, G); p.position.set(s * A * .56, (y0 + .3) / 2, 0); p.castShadow = true; }
    const cad = [-1, 1].map(s => { const g = new THREE.Group(); col.add(g); for (let i = 0; i < 5; i++) { const e = malla(new THREE.TorusGeometry(.085, .026, 8, 14), hierro, 0, g); e.position.set(s * A * .36, -.07 - i * .13, 0); e.rotation.y = i % 2 ? Math.PI / 2 : 0; } return g; });
    const r = rnd(8), ast = Array.from({ length: 26 }, () => { const m = malla(new THREE.BoxGeometry(.05 + r() * .1, .1 + r() * .3, .05), palo, 6); m.visible = false; m.userData.v = [(r() - .5) * 3, 1 + r() * 2.6, (r() - .2) * 2.4, r() * 9, (r() - .5) * B]; return m; });
    actualizables.push(t => { const sal = 1 - suave((t - t1) / .4), vis = t >= t0 && sal > .01; G.visible = vis; ast.forEach(m => { m.visible = false; }); if (!vis) return;
      const O = P(c.u, c.v, 0), en = rebote((t - t0) / .6); G.position.copy(O); G.scale.setScalar(Math.max(.001, en * sal)); G.rotation.y = claves(c.giro, t, 0) * RAD; const e = t - t0, rt = c.rompe ? t - c.rompe : -1;
      col.position.y = y0 - .1; col.rotation.x = .12 * Math.exp(-e * .9) * Math.sin(e * 4.2) + .015 * Math.sin(t * 1.3); m0.position.set(-A / 4, -.72 - B / 2, 0); m1.position.set(A / 4, -.72 - B / 2, 0); m0.rotation.set(0, 0, 0); m1.rotation.set(0, 0, 0); cad[1].visible = true; col.rotation.z = 0;
      if (rt >= 0) { const suelo = y0 - .1 - .2, yy = Math.min(suelo - .72 - B / 2 + B * .35, 4.9 * rt * rt * 1.4), golpe = Math.sqrt((suelo - .72 - B * .15) / 6.9), q = suave(rt / Math.max(.2, golpe)); m1.position.y -= yy; m1.position.x -= .15 * q; m1.position.z += 1.35 * q; m1.rotation.set(-1.18 * q, 0, -.38 * q); m1.position.y = Math.max(m1.position.y, -suelo + .16);
        col.rotation.z = -.16 * Math.exp(-rt * 1.1) * Math.cos(rt * 5) + .1; ast.forEach(m => { const w = m.userData.v; if (rt < 1.1) { m.visible = true; m.position.set(O.x + w[0] * rt, O.y + y0 - .9 - B / 2 + w[4] + w[1] * rt - 5 * rt * rt, O.z + .2 + w[2] * rt); m.rotation.set(w[3] * rt, w[3] * 1.3 * rt, 0); if (m.position.y < O.y + .05) m.visible = false; } }); } });
  }

  // ------------------------------------------------------------------ HECHIZOS_CERO   c: items [{u, v, dy, tipo: fuego|hielo|rayo, t, apaga}] · A (1.5) · t1
  function capaHechizosCero(c) {
    const A = c.A || 1.5, T = { fuego: ['#ff8a2a', 'rgba(255,240,180,1)', 'rgba(255,90,10,0)'], hielo: ['#9fe0ff', 'rgba(240,252,255,1)', 'rgba(90,180,255,0)'], rayo: ['#c9a2ff', 'rgba(250,240,255,1)', 'rgba(140,90,255,0)'] }, t1 = c.t1 ?? 1e9;
    const X = lienzoTx(256, 256, g => { for (const [w, k] of [[62, 'rgba(12,8,6,.96)'], [36, '#ff4a32']]) { g.lineCap = 'round'; g.lineWidth = w; g.strokeStyle = k; g.beginPath(); g.moveTo(58, 58); g.lineTo(198, 198); g.moveTo(198, 58); g.lineTo(58, 198); g.stroke(); } });
    const M = c.items.map((q, i) => { const r = rnd(31 + i), z = T[q.tipo]; const lz = new THREE.PointLight(z[0], 0, 9, 1.7); api.scene.add(lz);
      return { q, lz, nuc: sprite(radial(z[1], z[2]), 16, { blending: ADD }), hal: sprite(radial(z[2].replace(/0\)$/, '.8)'), z[2]), 15, { blending: ADD }), pt: puntos(70, z[0], .26 * A, 17), S: Array.from({ length: 70 }, () => [r() * 6.28, r() * 3.14, .5 + r() * .5, 1 + r() * 2]), hu: Array.from({ length: 7 }, () => sprite(radial('rgba(120,114,108,.85)', 'rgba(70,66,62,0)'), 18)), vh: Array.from({ length: 7 }, () => [r() - .5, .5 + r(), .6 + r()]), x: sprite(X, 24, { depthTest: false }) }; });
    actualizables.push(t => { const sal = 1 - suave((t - t1) / .35); for (const o of M) { const q = o.q, e = t - q.t, a = t - q.apaga, on = suave(e / .35) * (1 - suave(a / .3)), titila = a > -.7 && a < 0 ? .45 + .55 * Math.abs(Math.sin(t * 31)) : 1, k = on * titila * sal, p = P(q.u, q.v, (q.dy || 2) + .1 * Math.sin(t * 2.2 + q.dy));
      o.nuc.visible = o.hal.visible = o.pt.m.visible = k > .01; o.lz.intensity = 16 * k; o.lz.position.copy(p); o.nuc.position.copy(p); o.nuc.scale.setScalar(A * .8 * k); o.hal.position.copy(p); o.hal.scale.setScalar(A * 2.3 * k); o.hal.material.opacity = .75;
      if (k > .01) { o.S.forEach((s, i) => { const w = s[0] + t * s[3] * 2.2, f = s[1] + t * .7, d = A * .55 * s[2] * (q.tipo === 'rayo' ? (.6 + .6 * Math.abs(Math.sin(t * 17 + i))) : 1); o.pt.pos.set([p.x + Math.cos(w) * Math.sin(f) * d, p.y + Math.cos(f) * d + (q.tipo === 'fuego' ? .25 * A * ((t * s[2] + s[0]) % 1) : 0), p.z + Math.sin(w) * Math.sin(f) * d], i * 3); }); o.pt.pon(); o.pt.m.material.opacity = k; }
      o.hu.forEach((h, i) => { const v = o.vh[i], z = a - i * .05; h.visible = z > 0 && z < 1.5 && sal > .1; if (h.visible) { h.position.set(p.x + v[0] * A * .8 * z, p.y + v[1] * A * .7 * z, p.z + .1); h.scale.setScalar(A * (.5 + z * v[2])); h.material.opacity = .85 * (1 - z / 1.5); } });
      o.x.visible = a > .12 && sal > .01; if (o.x.visible) { o.x.position.copy(p); o.x.scale.setScalar(A * .95 * rebote((a - .12) / .35) * sal); } } });
  }

  // ------------------------------------------------------------------ NOTAS_FLAUTA   c: u, v, dy · t0 · t1 · r (1.6 → radio de salida) · alto (3) · vueltas (1.6) · n (9) · para (t: se rompe) · color
  function capaNotasFlauta(c) {
    const V = c.vueltas || 1.6, r0 = c.r0 || .5, r1 = c.r || 2.6, H = c.alto || 3.2, col = c.color || '#ffe6a4', t0 = c.t0, t1 = c.t1 ?? 1e9, f0 = (c.fase || 0) * RAD;
    const punto = (s, k, o = V3()) => { const a = f0 + s * V * 6.2832, r = r0 + (r1 - r0) * s; return o.set(Math.cos(a) * r, H * Math.pow(s, .8) + k * (.1 + .13 * s), Math.sin(a) * r); };
    const G = new THREE.Group(); api.scene.add(G); const lin = [-2, -1, 0, 1, 2].map(k => { class Q extends THREE.Curve { getPoint(s, o) { return punto(s, k, o); } } const g = new THREE.TubeGeometry(new Q(), 200, .04, 6, false); const m = malla(g, new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false }), 14, G); m.userData.n = g.index.count; return m; });
    const nota = d => lienzoTx(192, 256, g => { const p = (w, k) => { g.fillStyle = k; g.strokeStyle = k; g.lineWidth = w; g.lineJoin = g.lineCap = 'round'; const cab = (x, y) => { g.save(); g.translate(x, y); g.rotate(-.35); g.beginPath(); g.ellipse(0, 0, 32, 23, 0, 0, 6.2832); g.fill(); g.lineWidth = w - 12 > 0 ? w - 12 : .1; g.stroke(); g.restore(); };
        g.lineWidth = w; if (d) { cab(48, 206); cab(136, 186); g.beginPath(); g.moveTo(76, 200); g.lineTo(76, 62); g.lineTo(164, 42); g.lineTo(164, 180); g.stroke(); g.beginPath(); g.moveTo(76, 84); g.lineTo(164, 64); g.stroke(); } else { cab(66, 204); g.beginPath(); g.moveTo(94, 198); g.lineTo(94, 46); g.quadraticCurveTo(104, 88, 146, 104); g.stroke(); } }; p(30, 'rgba(14,9,4,.96)'); p(13, '#fff1c4'); });
    const tx = [nota(true), nota(false)], n = c.n || 10, N = Array.from({ length: n }, (_, i) => sprite(tx[i % 2], 21, { depthTest: false })), r = rnd(6), hu = Array.from({ length: n }, () => [Math.floor(r() * 5) - 2, r()]), hal = sprite(radial('rgba(255,226,150,.9)', 'rgba(255,190,80,0)'), 13, { blending: ADD });
    actualizables.push(t => { const env = suave((t - t0) / .3) * (1 - suave((t - t1) / .35)), vis = env > .01 && t >= t0; G.visible = hal.visible = vis; N.forEach(s => { s.visible = false; }); if (!vis) return; const B = P(c.u, c.v, c.dy || 1.5), k = clamp((t - t0) / (c.crece || 1.3)); G.position.copy(B); hal.position.copy(B); hal.scale.setScalar(1.3 + .3 * Math.sin(t * 8)); hal.material.opacity = .45 * env;
      lin.forEach((m, i) => { m.geometry.setDrawRange(0, Math.floor(m.userData.n * k / 36) * 36); m.material.opacity = .9 * env; });
      N.forEach((s, i) => { const x = (t - t0) * .24 - i / n * 1.0; const q = x < 0 ? -1 : x % 1; if (q < 0 || q > k) return; s.visible = true; const p = punto(q, hu[i][0]).add(B); p.y += .12 * Math.sin(t * 6 + i); s.position.copy(p); s.center.set(.4, .2); const e = (c.tam || 1.05) * (.55 + .7 * q) * env; s.scale.set(e * .75, e, 1); s.material.opacity = env * clamp(q * 9) * clamp((1 - q) * 6); }); });
  }

  // ------------------------------------------------------------------ CAMINO_VIVO   c: pts [[u,v]…] · ancho (.7) · color · t0 · crece (1) · t1 · corre [[t, vueltas]] (las flechas siguen la derivada) · fondo
  function capaCaminoVivo(c) {
    const cur = new THREE.CatmullRomCurve3(c.pts.map(([u, v]) => V3(u, 0, v)), false, 'centripetal'), NN = 320, an = c.ancho || .7, Q = Array.from({ length: NN + 1 }, (_, i) => cur.getPointAt(i / NN)), idx = []; for (let i = 0; i < NN; i++) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2);
    let largo = 0; const s = [0]; for (let i = 1; i <= NN; i++) { largo += Math.hypot((Q[i].x - Q[i - 1].x) * 100, (Q[i].z - Q[i - 1].z) * api.D); s.push(largo); }
    const tex = lienzoTx(256, 128, g => { g.clearRect(0, 0, 256, 128); g.lineCap = g.lineJoin = 'round'; for (const [w, k] of [[50, 'rgba(20,11,4,.95)'], [26, c.color || '#f3e6c4']]) { g.lineWidth = w; g.strokeStyle = k; g.beginPath(); g.moveTo(90, 30); g.lineTo(150, 64); g.lineTo(90, 98); g.stroke(); } }); tex.wrapS = THREE.RepeatWrapping; tex.repeat.x = Math.round(largo / (an * 2.1));
    const mk = (w, mat, orden, dy) => { const pos = new Float32Array((NN + 1) * 6), uv = new Float32Array((NN + 1) * 4), g = new THREE.BufferGeometry(); for (let i = 0; i <= NN; i++) uv.set([s[i] / largo, 0, s[i] / largo, 1], i * 4); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx); const m = malla(g, mat, orden); m.visible = false; return { m, g, pos, w, dy }; };
    const tierra = lienzoTx(2048, 128, g => { const rr = rnd(31), W = 2048, H = 128; g.clearRect(0, 0, W, H); g.fillStyle = c.fondo || '#5d3f22'; g.beginPath(); for (let x = 0; x <= W; x += 8) { const y = 9 + 6 * Math.sin(x * .021) + 7 * rr(); x ? g.lineTo(x, y) : g.moveTo(x, y); } for (let x = W; x >= 0; x -= 8) g.lineTo(x, H - 9 - 6 * Math.sin(x * .027 + 2) - 7 * rr()); g.closePath(); g.fill(); g.globalCompositeOperation = 'source-atop';
      for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${rr() < .55 ? '22,12,5' : '226,196,150'},${.05 + rr() * .13})`; g.beginPath(); g.ellipse(rr() * W, rr() * H, 2 + rr() * 9, 1 + rr() * 2.6, 0, 0, 6.2832); g.fill(); } for (const y of [44, 84]) { g.strokeStyle = 'rgba(20,11,4,.30)'; g.lineWidth = 9; g.beginPath(); for (let x = 0; x <= W; x += 24) g.lineTo(x, y + 5 * Math.sin(x * .013 + y)); g.stroke(); }
      g.globalCompositeOperation = 'destination-in'; const q = g.createLinearGradient(0, 0, W, 0); q.addColorStop(0, 'rgba(0,0,0,0)'); q.addColorStop(.05, 'rgba(0,0,0,1)'); q.addColorStop(.95, 'rgba(0,0,0,1)'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(0, 0, W, H); });
    const bajo = mk(an * 1.45, new THREE.MeshBasicMaterial({ map: tierra, transparent: true, depthWrite: false, side: THREE.DoubleSide }), 4, .06), fl = mk(an, new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, side: THREE.DoubleSide }), 5, .09), t0 = c.t0, t1 = c.t1 ?? 1e9;
    actualizables.push(t => { const env = 1 - suave((t - t1) / .4), vis = t >= t0 && env > .01; bajo.m.visible = fl.m.visible = vis; if (c.liso) fl.m.visible = false; if (!vis) return; const k = suave((t - t0) / (c.crece || 1)); { let vu = 1; for (let q = t; q > t0; q -= .1) { const d = claves(c.corre, q + .05, 0) - claves(c.corre, q - .05, 0); if (Math.abs(d) > .002) { vu = d > 0 ? 1 : -1; break; } } tex.repeat.x = vu * Math.abs(tex.repeat.x); tex.offset.x = -vu * claves(c.corre, t, 0); }
      for (const b of [bajo, fl]) { for (let i = 0; i <= NN; i++) { const a = P(Q[i].x, Q[i].z, b.dy), j = Math.min(i + 1, NN), h = Math.max(j - 1, 0), dx = (Q[j].x - Q[h].x) * 100, dz = (Q[j].z - Q[h].z) * api.D, m = Math.hypot(dx, dz) || 1, nx = -dz / m * b.w / 2, nz = dx / m * b.w / 2; b.pos.set([a.x + nx, a.y, a.z + nz, a.x - nx, a.y, a.z - nz], i * 6); } b.g.attributes.position.needsUpdate = true; b.g.setDrawRange(0, Math.floor(k * NN) * 6); b.m.material.opacity = env * (b === bajo ? .93 : 1); } });
  }

  // ------------------------------------------------------------------ PEAJES   c: items [{u, v, t (se paga y abre), t0 (sale), cierra (t)}] · giro (° del travesaño) · A (ancho 3) · precio ('500') · t1 · gratis (true = siempre abierto)
  function capaPeajes(c) {
    const A = c.A || 3, t1 = c.t1 ?? 1e9, palo = new THREE.MeshStandardMaterial({ map: madera(128, 256, '#5a3c22', 12), roughness: .9 }), raya = lienzoTx(512, 64, g => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? '#efe6cf' : c.gratis ? '#3f7d3a' : '#b3281a'; g.fillRect(i * 64, 0, 64, 64); } g.fillStyle = 'rgba(20,10,4,.18)'; for (let y = 6; y < 64; y += 9) g.fillRect(0, y, 512, 2); }), mr = new THREE.MeshStandardMaterial({ map: raya, emissive: '#ffffff', emissiveMap: raya, emissiveIntensity: .3, roughness: .7 }), oro = new THREE.MeshStandardMaterial({ color: '#f2bd45', emissive: '#c98a1c', emissiveIntensity: .45, metalness: .5, roughness: .3 });
    const M = c.items.map((q, k) => { const G = new THREE.Group(); api.scene.add(G); G.visible = false; const r = rnd(70 + k); for (const s of [-1, 1]) { const p = malla(new THREE.CylinderGeometry(.13, .17, 1.7, 10), palo, 0, G); p.position.set(s * A / 2, .85, 0); p.castShadow = true; const b = malla(new THREE.CylinderGeometry(.22, .22, .12, 10), palo, 0, G); b.position.set(s * A / 2, 1.72, 0); }
      const piv = new THREE.Group(); piv.position.set(-A / 2, 1.3, .22); G.add(piv); const bar = malla(new THREE.BoxGeometry(A * 1.02, .2, .14), mr, 0, piv); bar.position.x = A * .51; bar.castShadow = true; const pl = lienzo(400, 170, 22), im = new THREE.InstancedMesh(new THREE.CylinderGeometry(.13, .13, .04, 16), oro, 34); im.frustumCulled = false; im.castShadow = true; im.visible = false; api.scene.add(im);
      return { q, G, piv, pl, im, S: Array.from({ length: 34 }, () => [(r() - .5) * 2.4, 2.4 + r() * 2.8, (r() - .3) * 2.2, r() * 9, r() * .35]) }; }), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), S1 = V3(1, 1, 1), Eu = new THREE.Euler();
    actualizables.push(t => { const sal = 1 - suave((t - t1) / .4); for (const o of M) { const q = o.q, vis = t >= q.t0 && sal > .01; o.G.visible = o.pl.sp.visible = vis; o.im.visible = false; if (!vis) continue; const B = P(q.u, q.v, 0), en = rebote((t - q.t0) / .45) * sal; o.G.position.copy(B); o.G.scale.setScalar(Math.max(.001, en)); o.G.rotation.y = (q.giro ?? c.giro ?? 0) * RAD;
        const ab = c.gratis ? 1 : suave((t - q.t) / .3) * (q.cierra ? 1 - suave((t - q.cierra) / .25) : 1); o.piv.rotation.z = 1.28 * ab + (ab > .5 ? .05 * Math.sin((t - q.t) * 18) * Math.exp(-(t - q.t) * 5) : 0); const f = t >= q.t && !c.gratis ? 'p' : 'n';
        if (f !== o.pl.firma) { o.pl.firma = f; const g = o.pl.g; g.clearRect(0, 0, 400, 170); caja(g, 8, 8, 384, 154, 26, 'rgba(14,11,8,.97)', c.gratis ? '#8fe07a' : f === 'p' ? '#ff5a40' : '#e2b75c', 9); texto(g, c.gratis ? 'GRATIS' : f === 'p' ? `−${c.precio || 500}` : `${c.precio || 500}`, 200, 88, 112, c.gratis ? '#b8f7a0' : f === 'p' ? '#ff8a6a' : '#ffe19a', 350); o.pl.tx.needsUpdate = true; }
        o.pl.sp.center.set(.5, 0); o.pl.sp.position.copy(B); o.pl.sp.position.y += 2.0 + (c.sube || 0); const h = (c.placa || .8) * en * (1 + .3 * Math.exp(-Math.max(0, t - q.t) * 6) * (t >= q.t ? 1 : 0)); o.pl.sp.scale.set(h * 2.35, h, 1);
        const e = t - q.t; if (!c.gratis && e >= 0 && e < 1.6) { o.im.visible = true; o.S.forEach((s, i) => { const z = Math.max(0, e - s[4]), y = Math.max(.05, 1.4 + s[1] * z - 6.2 * z * z), v = y <= .051 ? 1 : 0; Q.setFromEuler(Eu.set(v ? 0 : s[3] * z * 3, 0, v ? 0 : s[3] * z * 2)); M4.compose(V3(B.x + s[0] * Math.min(z, .9), B.y + y, B.z + .3 + s[2] * Math.min(z, .9)), Q, S1.setScalar(e > 1.25 ? 1 - (e - 1.25) / .35 : 1)); o.im.setMatrixAt(i, M4); }); o.im.instanceMatrix.needsUpdate = true; } } });
  }

  // ------------------------------------------------------------------ CONTADOR   c: u, v, dy · A (alto) · valor [[t, n]] (escalones: salta en cada clave) · sub · color · corre (true = interpola) · t0 · t1
  function capaContador(c) {
    const L = lienzo(900, 380, 24), A = c.A || 2, t0 = c.t0, t1 = c.t1 ?? 1e9; let ult = -9;
    actualizables.push(t => { const env = suave((t - t0) / .25) * (1 - suave((t - t1) / .35)), vis = env > .01 && t >= t0; L.sp.visible = vis; if (!vis) return; let n; if (c.corre) n = Math.round(claves(c.valor, t, 0)); else { n = c.valor[0][1]; ult = -9; for (const [a, b] of c.valor) if (t >= a) { n = b; ult = a; } }
      const f = String(n); if (f !== L.firma) { L.firma = f; const g = L.g; g.clearRect(0, 0, 900, 380); caja(g, 12, 12, 876, 356, 44, 'rgba(14,11,8,.97)', c.borde || '#e2b75c', 14); texto(g, (c.antes || '') + f.replace(/\B(?=(\d{3})+$)/g, ' ') + (c.despues || ''), 450, c.sub ? 142 : 196, c.sub ? 220 : 260, c.color || '#ffd46a', 810); if (c.sub) texto(g, c.sub, 450, 302, 92, '#fbf4e2', 800); L.tx.needsUpdate = true; }
      const s = A * (1 + .22 * Math.exp(-(t - ult) * 7) * (t >= ult ? 1 : 0)) * (.5 + .5 * env); L.sp.center.set(.5, .5); L.sp.position.copy(P(c.u, c.v, claves(c.dy, t, 3))); L.sp.scale.set(s * 2.368, s, 1); L.sp.material.opacity = env; });
  }

  // ------------------------------------------------------------------ LAZO   c: a [u,v,dy] · b [u,v,dy] · arco (2.5) · color · t0 · dur (.6) · t1 · grosor (.07) · texto · px (alto de la placa .9) · colorT · rompe (t)
  function capaLazo(c) {
    const t0 = c.t0, t1 = c.t1 ?? 1e9, dur = c.dur || .6, NS = 60, gr = c.grosor || .07, col = c.color || '#ffd873'; const m = malla(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ color: col, transparent: true }), 12), ha = malla(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false, blending: ADD, opacity: .3 }), 11), cab = sprite(radial('rgba(255,255,255,1)', 'rgba(255,210,120,0)'), 13, { blending: ADD }), L = c.texto ? lienzo(720, 170, 23) : null; let hecho = '', curva = null;
    m.visible = ha.visible = false; if (L) { const g = L.g; g.font = `800 112px ${FAM}`; const w = Math.min(700, g.measureText(c.texto).width + 70); caja(g, 360 - w / 2, 8, w, 154, 30, 'rgba(14,11,8,.97)', col, 9); texto(g, c.texto, 360, 88, 112, c.colorT || '#fbf4e2', 640); L.tx.needsUpdate = true; }
    actualizables.push(t => { const env = 1 - suave((t - t1) / .35), vis = t >= t0 && env > .01; m.visible = ha.visible = vis; cab.visible = vis && t < t0 + dur + .3; if (L) L.sp.visible = vis && t > t0 + dur * .5; if (!vis) return; const a = P(c.a[0], c.a[1], c.a[2] || 1), b = P(c.b[0], c.b[1], c.b[2] || 1), f = [a.x, a.y, b.x, b.y].map(x => x.toFixed(2)).join();
      if (f !== hecho) { hecho = f; const md = a.clone().lerp(b, .5); md.y = Math.max(a.y, b.y) + (c.arco ?? 2.5) * 1.6; curva = new THREE.QuadraticBezierCurve3(a, md, b); m.geometry.dispose(); ha.geometry.dispose(); m.geometry = new THREE.TubeGeometry(curva, NS, gr, 10, false); ha.geometry = new THREE.TubeGeometry(curva, NS, gr * 3, 10, false); }
      const k = suave((t - t0) / dur), n = Math.floor(NS * k) * 60; m.geometry.setDrawRange(0, n); ha.geometry.setDrawRange(0, n); m.material.opacity = env; ha.material.opacity = (.26 + .1 * Math.sin(t * 6)) * env; cab.position.copy(curva.getPoint(k)); cab.scale.setScalar(gr * 14);
      if (L && L.sp.visible) { const e = rebote((t - t0 - dur * .5) / .4) * env, h = (c.px || .9) * Math.max(.001, e); L.sp.center.set(.5, .5); L.sp.position.copy(curva.getPoint(c.donde ?? .5)); L.sp.scale.set(h * 4.235, h, 1); } });
  }

  // ------------------------------------------------------------------ MAREA   c: u, v, r (6) · nivel [[t, n]] · k (alto por nivel .09) · base (altura del nivel 0) · marcas [10,…] · fija (25: marca roja) · t0 · t1 · ru, rv (dónde va la regla) · A (tamaño de cifras)
  function capaMarea(c) {
    const K = c.k || .09, RR = c.r || 6, t0 = c.t0, t1 = c.t1 ?? 1e9, uT = { value: 0 }, B0 = c.base || .1, NA = 72, forma = a => RR * (1 + .06 * Math.sin(a * 3 + 1) + .04 * Math.sin(a * 5 + 2.2));
    const sh = new THREE.Shape(); for (let i = 0; i <= NA; i++) { const a = i / NA * 6.2832, d = forma(a); i ? sh.lineTo(Math.cos(a) * d, Math.sin(a) * d) : sh.moveTo(Math.cos(a) * d, Math.sin(a) * d); }
    const agua = (color, op) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uT, uC: { value: new THREE.Color(color) }, uO: { value: op }, uH: { value: 1 } }, vertexShader: 'varying vec3 vP; varying vec3 vL; void main(){ vL = position; vec4 w = modelMatrix * vec4(position,1.); vP = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
      fragmentShader: `uniform float uT, uO, uH; uniform vec3 uC; varying vec3 vP; varying vec3 vL; float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5); } float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
        void main(){ vec2 q = vP.xz*1.5; float a = n(q+vec2(uT*.5,uT*.32)), b = n(q*1.9-vec2(uT*.42,uT*.27)); float cr = pow(1.-abs(a-b)*1.6, 9.); vec3 col = uC*(.72+.5*a) + vec3(.62,.86,.92)*cr*.55; gl_FragColor = vec4(col, uO + cr*.16); #include <colorspace_fragment> }`.replace('#include <colorspace_fragment> }', '\n#include <colorspace_fragment>\n}') });
    const top = malla(new THREE.ShapeGeometry(sh, 1).rotateX(-Math.PI / 2), agua('#2f86a6', .52), 9), par = (() => { const g = new THREE.BufferGeometry(), p = [], ix = []; for (let i = 0; i <= NA; i++) { const a = i / NA * 6.2832, d = forma(a); p.push(Math.cos(a) * d, 0, -Math.sin(a) * d, Math.cos(a) * d, 1, -Math.sin(a) * d); if (i < NA) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); } g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); return malla(g, agua('#1f6484', .34), 8); })();
    const esp = (() => { const p = []; for (let i = 0; i <= NA; i++) { const a = i / NA * 6.2832, d = forma(a); p.push(V3(Math.cos(a) * d, 0, -Math.sin(a) * d)); } return malla(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p, true), 200, .07, 8, true), new THREE.MeshBasicMaterial({ color: '#e9f8fb', transparent: true, opacity: .95 }), 10); })();
    // regla: tablón vertical con marcas
    const MX = Math.max(...c.marcas), Hr = (MX + 8) * K, G = new THREE.Group(); api.scene.add(G); const AN = c.A || 1.5, reg = lienzoTx(256, 1024, g => { g.drawImage(madera(256, 1024, '#8a6338', 21).image, 0, 0); g.strokeStyle = '#e2b75c'; g.lineWidth = 10; g.strokeRect(6, 6, 244, 1012); const y = n => 1024 * (1 - n * K / Hr); for (let n = 0; n <= MX + 5; n += 5) { g.fillStyle = '#fff3d0'; g.fillRect(0, y(n) - 4, n % 10 ? 60 : 110, 8); } g.fillStyle = '#ff4a32'; g.fillRect(0, y(c.fija) - 10, 256, 20); });
    const tb = malla(new THREE.BoxGeometry(.62, Hr, .2), [0, 1, 2, 3].map(() => new THREE.MeshStandardMaterial({ map: madera(64, 256, '#5a3c22', 5) })).concat([new THREE.MeshStandardMaterial({ map: reg, emissive: '#fff', emissiveMap: reg, emissiveIntensity: .35 }), new THREE.MeshStandardMaterial({ map: reg })]), 0, G); tb.position.y = Hr / 2; tb.castShadow = true; const pata = malla(new THREE.BoxGeometry(.4, 1.8, .16), new THREE.MeshStandardMaterial({ map: madera(64, 256, '#5a3c22', 5) }), 0, G); pata.position.y = -.9; pata.castShadow = true;
    const cif = [...c.marcas, c.fija].map((n, i, a) => { const l = lienzo(230, 150, 23), fj = i === a.length - 1; caja(l.g, 6, 6, 218, 138, 24, 'rgba(14,11,8,.96)', fj ? '#ff5a40' : '#e2b75c', 8); texto(l.g, String(n), 115, 80, 112, fj ? '#ff8a6a' : '#fbf4e2'); l.tx.needsUpdate = true; return { n, l }; });
    const esq = puntos(120, '#dff6ff', .2, 12), r = rnd(19), S = Array.from({ length: 120 }, () => [r() * 6.28, r(), r()]);
    actualizables.push(t => { const env = suave((t - t0) / .5) * (1 - suave((t - t1) / .45)), vis = env > .01 && t >= t0; [top, par, esp, G, esq.m].forEach(o => { o.visible = vis; }); cif.forEach(o => { o.l.sp.visible = vis; }); if (!vis) return; uT.value = t; const O = V3((c.u - .5) * 100, 0, (c.v - .5) * api.D), n = claves(c.nivel, t, 0), h = Math.max(.02, n * K + .03 * Math.sin(t * 2)) * env, y0 = P(c.u, c.v, .06).y;
      top.position.set(O.x, y0 + h, O.z); esp.position.copy(top.position); par.position.set(O.x, y0 - .1, O.z); par.scale.y = h + .1; G.position.set((c.ru - .5) * 100, y0, (c.rv - .5) * api.D); G.scale.y = Math.max(.001, env); const cam = api.camera.position; G.rotation.y = Math.atan2(cam.x - G.position.x, cam.z - G.position.z) * .8;
      cif.forEach(o => { const s = o.l.sp; s.center.set(o.n === c.fija ? 1.1 : -.1, .5); s.position.set(G.position.x + (o.n === c.fija ? -.4 : .4), y0 + o.n * K * env, G.position.z + .1); const hh = AN * .55 * (o.n === c.fija ? 1.25 : 1) * env; s.scale.set(hh * 1.533, hh, 1); });
      S.forEach((s, i) => { const d = forma(s[0]) * (.98 + .06 * s[2]), e = (t * .8 + s[1]) % 1; esq.pos.set([O.x + Math.cos(s[0]) * d, y0 + h + .45 * e * (1 - e) * 3, O.z - Math.sin(s[0]) * d], i * 3); }); esq.pon(); esq.m.material.opacity = .7 * env; });
  }

  // ------------------------------------------------------------------ TORMENTA_HIELO   c: camina [[t,u,v]] · r (1.8) · dy (1.6) · t0 · t1 · n (240 copos) · rastro (true)
  function capaTormentaHielo(c) {
    const Rr = ruta(c.camina), RR = c.r || 1.8, n = c.n || 300, r = rnd(44), t0 = c.t0, t1 = c.t1 ?? 1e9, pt = puntos(n, '#e6f7ff', .2, 15), S = Array.from({ length: n }, () => [r() * 6.28, Math.acos(2 * r() - 1), .35 + .75 * r(), 3 + r() * 5]);
    const nub = Array.from({ length: 18 }, () => ({ s: sprite(radial('rgba(214,240,255,.75)', 'rgba(150,205,240,0)'), 14), v: [r() * 6.28, (r() - .5) * 1.5, .3 + r() * .6, 1.4 + r() * 1.4, .8 + r() * .7] })), hal = sprite(radial('rgba(200,238,255,1)', 'rgba(70,150,230,0)'), 13, { blending: ADD }), lz = new THREE.PointLight('#a8dcff', 0, 13, 1.5); api.scene.add(lz);
    const esq = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1), new THREE.MeshStandardMaterial({ color: '#c8ecff', emissive: '#5fb4ea', emissiveIntensity: .7, roughness: .1, metalness: .1, transparent: true, opacity: .92 }), 54); esq.frustumCulled = false; esq.renderOrder = 12; esq.castShadow = true; api.scene.add(esq); const Z = Array.from({ length: 54 }, () => [r() * 6.28, (r() - .5) * 2, .5 + r() * .65, 2.5 + r() * 3, .05 + r() * .06, .3 + r() * .4]);
    const EC = Math.floor(Rr.total / (RR * .32)), es = Array.from({ length: EC }, (_, i) => ({ t: Rr.cuando((i + .5) * RR * .32), x: (r() - .5), z: (r() - .5), k: .8 + r() * .6 })), tE = lienzoTx(256, 256, g => { const q = g.createRadialGradient(128, 128, 0, 128, 128, 126); q.addColorStop(0, 'rgba(214,238,250,.34)'); q.addColorStop(.6, 'rgba(180,220,244,.2)'); q.addColorStop(1, 'rgba(190,225,245,0)'); g.fillStyle = q; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(255,255,255,.8)'; g.lineWidth = 2.4; for (let i = 0; i < 26; i++) { let a = r() * 6.28, x = 128, y = 128; g.beginPath(); g.moveTo(x, y); for (let s = 0; s < 6; s++) { a += (r() - .5) * .9; x += Math.cos(a) * 18; y += Math.sin(a) * 18; g.lineTo(x, y); } g.stroke(); } });
    const pl = es.map(() => { const m = malla(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tE, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -5 }), 5); m.visible = false; m.rotation.y = r() * 6; return m; }), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), Eu = new THREE.Euler();
    actualizables.push(t => { const env = suave((t - t0) / .45) * (1 - suave((t - t1) / .5)), vis = env > .01 && t >= t0; pt.m.visible = hal.visible = esq.visible = vis; nub.forEach(o => { o.s.visible = vis; }); lz.intensity = 40 * env; es.forEach((e, i) => { const k = t - e.t; pl[i].visible = k > 0 && t >= t0; if (pl[i].visible) { pl[i].position.copy(P(Rr.U(e.t), Rr.V(e.t), .07)); pl[i].position.x += e.x * RR * .6; pl[i].position.z += e.z * RR * .6; pl[i].scale.setScalar(RR * 1.5 * e.k * suave(k / .4)); pl[i].material.opacity = .85 * (1 - suave((t - (c.tFin ?? 1e9)) / .5)); } }); if (!vis) return;
      const p = P(Rr.U(t), Rr.V(t), c.dy || 1.6); lz.position.copy(p); hal.position.copy(p); hal.scale.setScalar(RR * 3.2 * env); hal.material.opacity = .42;
      S.forEach((s, i) => { const a = s[0] + t * s[3], d = RR * s[2] * env; pt.pos.set([p.x + Math.cos(a) * Math.sin(s[1]) * d, p.y + Math.cos(s[1]) * d * .85, p.z + Math.sin(a) * Math.sin(s[1]) * d], i * 3); }); pt.pon(); pt.m.material.opacity = env;
      nub.forEach(o => { const v = o.v, a = v[0] + t * v[3]; o.s.position.set(p.x + Math.cos(a) * RR * v[2], p.y + v[1] * RR * .45, p.z + Math.sin(a) * RR * v[2]); o.s.scale.setScalar(RR * v[4] * 1.15 * env); o.s.material.opacity = .4 * env; o.s.material.rotation = a; });
      Z.forEach((z, i) => { const a = z[0] + t * z[3], d = RR * z[2] * env; Q.setFromEuler(Eu.set(t * 4 + i, a, 1.2)); M4.compose(V3(p.x + Math.cos(a) * d, p.y + z[1] * RR * .55, p.z + Math.sin(a) * d), Q, V3(z[4], z[5], z[4]).multiplyScalar(env * RR * .62)); esq.setMatrixAt(i, M4); }); esq.instanceMatrix.needsUpdate = true; });
  }

  // ------------------------------------------------------------------ CORREA   c: poste [u,v,dy] · camina (la del perro) · dy2 · largo (se tensa) · t0 · t1 · grosor
  function capaCorrea(c) {
    const Rr = ruta(c.camina), t0 = c.t0, t1 = c.t1 ?? 1e9, NS = 40, gr = c.grosor || .07, mt = new THREE.MeshStandardMaterial({ color: '#7a4a22', emissive: '#5a2f12', emissiveIntensity: .5, roughness: .7 }), m = malla(new THREE.BufferGeometry(), mt, 6); m.castShadow = true; m.visible = false; const cR = new THREE.Color('#ff3a22'), cB = new THREE.Color('#7a4a22');
    actualizables.push(t => { const vis = t >= t0 && t < t1; m.visible = vis; if (!vis) return; const a = P(c.poste[0], c.poste[1], c.poste[2]), b = P(Rr.U(t), Rr.V(t), c.dy2 || .8), op = 1 - suave((t - (t1 - .4)) / .4); mt.transparent = op < .999; mt.opacity = op; if (c.cuello) { const cam = api.camera.position, ru = Rr.rumbo(clamp(t, Rr.A, Rr.B)) ?? Math.atan2(cam.x - b.x, cam.z - b.z); b.x += Math.sin(ru) * c.cuello; b.z += Math.cos(ru) * c.cuello; } const d = a.distanceTo(b), k = clamp(d / (c.largo || 8)), flo = (1 - k) * (1 - k) * (c.comba ?? 2.2); const pts = []; for (let i = 0; i <= 12; i++) { const s = i / 12, p = a.clone().lerp(b, s); p.y -= Math.sin(Math.PI * s) * flo; p.y = Math.max(p.y, P(p.x / 100 + .5, p.z / api.D + .5, .08).y); p.x += k > .85 ? Math.sin(t * 60 + s * 9) * .025 * Math.sin(Math.PI * s) : 0; pts.push(p); }
      m.geometry.dispose(); m.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), NS, gr * (1.25 - .5 * k), 8, false); const z = suave((k - (c.desdeRojo ?? .7)) / (1 - (c.desdeRojo ?? .7))); mt.color.copy(cB).lerp(cR, z); mt.emissive.copy(mt.color); mt.emissiveIntensity = .3 + .5 * z; });
  }

  // ------------------------------------------------------------------ ONDA_VOZ   c: a [u,v,dy] · b [u,v,dy] · fuerza [[t, 0-1]] · avance [[t, 0-1]] · color · n (44) · alto (1.6) · t0 · t1 · ancho (.12)
  function capaOndaVoz(c) {
    const n = c.n || 44, H = c.alto || 1.6, an = c.ancho || .12, mt = new THREE.MeshStandardMaterial({ color: c.color, emissive: c.color, emissiveIntensity: .75, roughness: .4 }), im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), mt, n), bo = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: '#120d08' }), n), r = rnd(c.semilla || 5), F = Array.from({ length: n }, () => [r() * 6.28, 5 + r() * 9, .35 + r() * .65]), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = V3(); [im, bo].forEach(o => { o.frustumCulled = false; o.visible = false; api.scene.add(o); }); im.castShadow = true;
    actualizables.push(t => { const env = suave((t - c.t0) / .3) * (1 - suave((t - (c.t1 ?? 1e9)) / .35)), vis = env > .01 && t >= c.t0; im.visible = bo.visible = vis; if (!vis) return; const a = P(...c.a), b = P(...c.b), k = claves(c.avance, t, 1), fz = claves(c.fuerza, t, 1); Q.setFromAxisAngle(UP, -Math.atan2(b.z - a.z, b.x - a.x));
      for (let i = 0; i < n; i++) { const s = (i + .5) / n, on = suave((k - s) * 9) * env, h = Math.max(.07, H * fz * Math.sin(Math.PI * s) ** .5 * F[i][2] * (.35 + .65 * Math.abs(Math.sin(t * F[i][1] + F[i][0])))) * on + .001, p = a.clone().lerp(b, s); S.set(an * on + .001, h, an * on + .001); M4.compose(p, Q, S); im.setMatrixAt(i, M4); S.set((an + .07) * on + .001, h + .09 * on, (an - .03) * on + .001); p.y -= .0; M4.compose(p, Q, S); bo.setMatrixAt(i, M4); } im.instanceMatrix.needsUpdate = bo.instanceMatrix.needsUpdate = true; });
  }

  // ------------------------------------------------------------------ HITOS   c: items [{u, v, n, t, rojo (t)}] · A (alto 2.2) · t1 · giro
  function capaHitos(c) {
    const A = c.A || 2.2, w = A * .62, sh = new THREE.Shape(); sh.moveTo(-w / 2, 0); sh.lineTo(-w * .46, A * .66); sh.quadraticCurveTo(-w * .42, A, 0, A); sh.quadraticCurveTo(w * .42, A, w * .46, A * .66); sh.lineTo(w / 2, 0); sh.closePath(); const t1 = c.t1 ?? 1e9;
    const pinta = (n, col) => lienzoTx(512, 824, (g, W, H) => { const r = rnd(n + 3); g.fillStyle = '#8d887d'; g.fillRect(0, 0, W, H); for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${r() < .5 ? '40,38,34' : '205,200,188'},${.04 + r() * .13})`; g.beginPath(); g.arc(r() * W, r() * H, 2 + r() * 22, 0, 6.2832); g.fill(); } g.strokeStyle = 'rgba(30,27,23,.75)'; g.lineWidth = 5; for (let i = 0; i < 4; i++) { let x = r() * W, y = r() * H; g.beginPath(); g.moveTo(x, y); for (let s = 0; s < 6; s++) { x += (r() - .5) * 90; y += r() * 60; g.lineTo(x, y); } g.stroke(); }
      texto(g, 'NIVEL', W / 2, 250, 108, '#f4ead0', 350); texto(g, String(n), W / 2, 450, 285, col, 400); });
    const M = c.items.map(q => { const g = new THREE.ExtrudeGeometry(sh, { depth: A * .2, bevelEnabled: true, bevelThickness: .05, bevelSize: .05, bevelSegments: 2, curveSegments: 12 }), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + .5, p.getY(i) / A); const T = [pinta(q.n, '#ffe19a'), pinta(q.n, '#ff6a4e')], mt = new THREE.MeshStandardMaterial({ map: T[0], emissive: '#ffffff', emissiveMap: T[0], emissiveIntensity: .28, roughness: .95 }), m = malla(g, mt, 0); m.castShadow = m.receiveShadow = true; m.visible = false; return { q, m, T, mt }; });
    actualizables.push(t => { const sal = 1 - suave((t - t1) / .4); for (const o of M) { const q = o.q, vis = t >= q.t && sal > .01; o.m.visible = vis; if (!vis) continue; const k = rebote((t - q.t) / .5), B = P(q.u, q.v, 0); o.m.position.set(B.x, B.y - A * (1 - Math.min(k, 1)) - A * (1 - sal), B.z); o.m.rotation.y = (q.giro ?? c.giro ?? 0) * RAD; const x = o.T[q.rojo && t >= q.rojo ? 1 : 0]; if (o.mt.map !== x) { o.mt.map = o.mt.emissiveMap = x; } o.mt.emissiveIntensity = .28 + (q.rojo && t >= q.rojo ? .45 * Math.exp(-(t - q.rojo) * 2) + .12 : 0); } });
  }

  // ------------------------------------------------------------------ MAS_PAPEL   papel en blanco alrededor del mapa (tapa el espejo del motor y el filo negro del horizonte) · orla (1.2 por lado)
  async function capaMasPapel(c) {
    const O = c.orla || 1.2, tx = await new THREE.TextureLoader().loadAsync(c.textura); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 16; const k = 1 + 2 * O;
    const m = malla(new THREE.PlaneGeometry(100 * k, api.D * k).rotateX(-Math.PI / 2), new THREE.MeshLambertMaterial({ map: tx, transparent: true, depthWrite: false }), -8); m.position.y = .015; m.receiveShadow = true;
  }

  // ------------------------------------------------------------------ SIN_PUNTO   apaga el puntito aditivo que el motor pone al pie de cada letrero (sobre el papel se corta recto y parece un cuadrito roto)
  function capaSinPunto(cfg = {}) {
    let n = 0; actualizables.push(() => { if (n++ > 3) return; api.scene.traverse(o => { if (cfg.solidos && o.isMesh) for (const m of [].concat(o.material)) if (m && !m.transparent && m.depthWrite === false && m.colorWrite !== false) { m.depthWrite = true; m.needsUpdate = true; } if (o.isSprite && o.renderOrder === 19 && o.material.blending === ADD) o.material.colorWrite = false; }); });
  }

  return { sin_punto: capaSinPunto, mas_papel: capaMasPapel, huella_ficha: capaFicha, ojo_sigilo: capaOjoSigilo, cartel_2x1: capaCartel2x1, hechizos_cero: capaHechizosCero, notas_flauta: capaNotasFlauta, camino_vivo: capaCaminoVivo, peajes: capaPeajes, contador: capaContador, lazo: capaLazo, marea: capaMarea, tormenta_hielo: capaTormentaHielo, correa: capaCorrea, onda_voz: capaOndaVoz, hitos: capaHitos };
}
