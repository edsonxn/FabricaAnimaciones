// CAPAS PROPIAS de tes_nivel_mal (24-dic-2026, Gavilán). Módulo del Kit Atlas: E.modulos = ['/videos/tes_nivel_mal/atlas/capas_nivel.js'].
//   barra_ruta    una RUTA sobre el mapa que es la barra de subida de nivel: marco de hierro y relleno de luz; el nivel sube en la cabeza
//   portal_inv    portal violeta de Conjuración (esfera oscura, aros que giran, chispas que caen dentro) que se abre y se cierra
//   colada        moldes de piedra en el mapa que se llenan de metal fundido hasta su cifra (el largo de la colada = la experiencia)
//   techos_nivel  medallones de seguidores que suben por una columna de luz y CHOCAN con un techo de cristal en su nivel máximo
//   espiral_tubo  espiral de líquido que da una vuelta por minuto (1 contra 5)
//   remolino_cura torbellino de motas doradas y aros de luz que suben alrededor de quien se cura (hechizo de curación de Skyrim)
//   aro_maestro   medallón de un entrenador con el aro de la habilidad: se llena hasta 90 y ahí se atasca (el resto, rojo)
//   impacto_xp    golpe: onda en el papel, astillas y chispas doradas de experiencia que suben (o grises que se apagan)
export function registrar(api) {
  const { THREE, claves, rnd, suave, rebote, clamp, P, actualizables, cargarImg } = api;
  const FAM = '"Bahnschrift SemiCondensed", "Bahnschrift", "Arial Narrow", sans-serif', ADD = THREE.AdditiveBlending;
  const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
  const _tx = {};
  function radial(a, b) {
    const k = a + b; if (_tx[k]) return _tx[k];
    const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d'), q = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    q.addColorStop(0, a); q.addColorStop(.3, a.replace(/[\d.]+\)$/, '.5)')); q.addColorStop(1, b); g.fillStyle = q; g.fillRect(0, 0, 128, 128);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return (_tx[k] = t);
  }
  const sprite = (tex, orden, o = {}) => { const s = new THREE.Sprite(new THREE.SpriteMaterial(Object.assign({ map: tex, transparent: true, depthWrite: false }, o)));
    s.renderOrder = orden; s.visible = false; s.frustumCulled = false; api.scene.add(s); return s; };
  const malla = (geo, mat, orden) => { const m = new THREE.Mesh(geo, mat); m.renderOrder = orden || 0; m.visible = false; m.frustumCulled = false; api.scene.add(m); return m; };
  function lienzo(w, h, orden = 20) {
    const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
    return { cv, g: cv.getContext('2d'), tx, sp: sprite(tx, orden, { depthTest: false, fog: false }), firma: '' };
  }
  function texto(g, s, x, y, px, color, peso = 800) {
    g.font = `${peso} ${px}px ${FAM}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
    g.lineWidth = px * .16; g.strokeStyle = 'rgba(6,5,4,.97)'; g.strokeText(s, x, y); g.fillStyle = color; g.fillText(s, x, y);
  }
  function caja(g, x, y, w, h, r, fondo, borde, ancho = 8) { g.fillStyle = fondo; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); if (borde) { g.lineWidth = ancho; g.strokeStyle = borde; g.stroke(); } }
  const polvoPts = (n, color, tam, orden, tex) => { const pos = new Float32Array(n * 3), geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const m = new THREE.Points(geo, new THREE.PointsMaterial({ color, size: tam, map: tex || radial('rgba(255,255,255,1)', 'rgba(255,255,255,0)'), transparent: true, depthWrite: false, blending: ADD }));
    m.visible = false; m.frustumCulled = false; m.renderOrder = orden; api.scene.add(m); return { m, pos, geo }; };

  // ------------------------------------------------------------------ BARRA_RUTA
  // c: pts [[u,v]…] · avance claves [[t, 0-1]] · nivel claves [[t, n]] · ancho (.75) · color · t0 · t1 · alto (placa del nivel, 1.9)
  function capaBarraRuta(c) {
    const N = 260, an = c.ancho || .75, t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, cur = new THREE.CatmullRomCurve3(c.pts.map(([u, v]) => V3(u, 0, v)), false, 'centripetal');
    const Q = Array.from({ length: N + 1 }, (_, i) => cur.getPointAt(i / N));
    const cinta = (w, color, orden, dy, o = {}) => {
      const pos = new Float32Array((N + 1) * 6), idx = []; for (let i = 0; i < N; i++) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2);
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setIndex(idx);
      const m = malla(g, new THREE.MeshBasicMaterial(Object.assign({ color, transparent: true, depthWrite: false, side: THREE.DoubleSide }, o)), orden);
      return { m, pos, g, w, dy };
    };
    const hierro = cinta(an * 1.75, '#c9c2b2', 6, .10), fondo = cinta(an * 1.35, '#0d0c0b', 7, .12), luz = cinta(an, c.color || '#eaf6ff', 8, .15), halo = cinta(an * 3.2, c.halo || '#7fc4ff', 5, .13, { blending: ADD });
    const cab = sprite(radial('rgba(255,255,255,1)', 'rgba(120,200,255,0)'), 12, { blending: ADD }), L = lienzo(420, 300, 21), pt = polvoPts(90, '#cfeaff', .34, 13), r = rnd(5);
    const sem = Array.from({ length: 90 }, () => [r(), r() * 6.28, r(), .4 + r()]);
    actualizables.push(t => {
      const env = suave((t - t0) / .35) * (1 - suave((t - t1) / .4)), k = clamp(claves(c.avance, t, 0)), vis = env > .01 && t >= t0;
      [hierro.m, fondo.m, luz.m, halo.m, cab, L.sp, pt.m].forEach(o => { o.visible = vis; }); if (!vis) return;
      for (const b of [hierro, fondo, luz, halo]) {
        const hasta = b === hierro || b === fondo ? clamp((t - t0) / .9) : k, n = Math.floor(hasta * N);
        for (let i = 0; i <= N; i++) { const s = Math.min(i, n), a = P(Q[s].x, Q[s].z, b.dy), q = P(Q[Math.min(s + 1, N)].x, Q[Math.min(s + 1, N)].z, b.dy), p = s === N ? P(Q[N - 1].x, Q[N - 1].z, b.dy) : a;
          const d = q.clone().sub(p); d.y = 0; d.normalize(); const nx = -d.z * b.w / 2, nz = d.x * b.w / 2;
          b.pos.set([a.x + nx, a.y, a.z + nz, a.x - nx, a.y, a.z - nz], i * 6); }
        b.g.attributes.position.needsUpdate = true; b.m.material.opacity = env * (b === halo ? .22 + .06 * Math.sin(t * 5) : 1);
      }
      const h = cur.getPointAt(k), H = P(h.x, h.z, .5); cab.position.copy(H); cab.scale.setScalar(3.4 + .5 * Math.sin(t * 9)); cab.material.opacity = env;
      sem.forEach((q, i) => { const e = (t * q[3] + q[0]) % 1, s = Math.max(0, k - e * .05), z = cur.getPointAt(s), B = P(z.x, z.z, .3 + e * 1.6);
        pt.pos.set([B.x + Math.cos(q[1]) * e * .9, B.y, B.z + Math.sin(q[1]) * e * .9], i * 3); });
      pt.geo.attributes.position.needsUpdate = true; pt.m.material.opacity = env * .9;
      const nv = Math.round(claves(c.nivel, t, 1)), f = '' + nv;
      if (f !== L.firma) { L.firma = f; const g = L.g; g.clearRect(0, 0, 420, 300); caja(g, 30, 20, 360, 230, 26, 'rgba(10,10,12,.96)', '#d8d2c2', 9);
        texto(g, 'NIVEL', 210, 68, 58, '#cfc8b6', 600); texto(g, f, 210, 166, 142, '#ffffff'); g.fillStyle = 'rgba(10,10,12,.96)'; g.beginPath(); g.moveTo(180, 252); g.lineTo(240, 252); g.lineTo(210, 292); g.fill(); L.tx.needsUpdate = true; L.salta = t; }
      const A = (c.alto || 2.6) * (1 + .12 * Math.exp(-Math.max(0, t - (L.salta || 0)) * 9)); L.sp.center.set(.5, 0); L.sp.position.copy(H).y += .4; L.sp.scale.set(A * 1.4, A, 1); L.sp.material.opacity = env;
    });
  }

  // ------------------------------------------------------------------ PORTAL_INV
  // c: u, v, dy (1.8), r (1.7), t0, t1 (cierre), color ('#a45cff')
  function capaPortalInv(c) {
    const R = c.r || 1.7, t0 = c.t0, t1 = c.t1 ?? 1e9, col = c.color || '#a45cff';
    const nucleo = sprite(radial('rgba(24,4,46,1)', 'rgba(60,10,110,0)'), 10), halo = sprite(radial('rgba(190,120,255,1)', 'rgba(110,40,220,0)'), 9, { blending: ADD });
    const flash = sprite(radial('rgba(245,230,255,1)', 'rgba(150,80,255,0)'), 14, { blending: ADD });
    const aros = [0, 1, 2, 3].map(i => malla(new THREE.TorusGeometry(R * (.72 + i * .13), .05 + .02 * i, 8, 90, 4.2 + i * .5), new THREE.MeshBasicMaterial({ color: i % 2 ? col : '#e6ccff', transparent: true, depthWrite: false, blending: ADD }), 11 + i % 2));
    const suelo = malla(new THREE.RingGeometry(.86, 1, 80).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false, blending: ADD, side: THREE.DoubleSide }), 7);
    const N = 160, pt = polvoPts(N, '#c99bff', .3, 13), r = rnd(9), S = Array.from({ length: N }, () => [r() * 6.28, r(), .5 + r(), r() * 2 - 1]);
    const lz = new THREE.PointLight(col, 0, 12, 1.5); api.scene.add(lz);
    actualizables.push(t => {
      const ab = rebote((t - t0) / .7), ci = suave((t - t1) / .45), k = t < t0 ? 0 : ab * (1 - ci), vis = k > .005; const B = P(c.u, c.v, c.dy ?? 1.8);
      [nucleo, halo, suelo, pt.m, ...aros].forEach(o => { o.visible = vis; }); const fl = Math.max(0, 1 - Math.abs(t - (t1 + .4)) / .28, 1 - Math.abs(t - t0 - .12) / .22);
      flash.visible = fl > .01; flash.position.copy(B); flash.scale.setScalar(R * 5 * fl); flash.material.opacity = fl; lz.position.copy(B); lz.intensity = 60 * k + 120 * fl;
      if (!vis) return;
      nucleo.position.copy(B); nucleo.scale.setScalar(R * 2.7 * k); halo.position.copy(B); halo.scale.setScalar(R * (4.4 + .3 * Math.sin(t * 6)) * k); halo.material.opacity = .75 * k;
      aros.forEach((a, i) => { a.position.copy(B); a.quaternion.copy(api.camera.quaternion); a.rotateX(.5 * Math.sin(t * .9 + i)); a.rotateY(.6 * Math.cos(t * .7 + i * 2)); a.rotateZ((i % 2 ? -1 : 1) * t * (2.2 + i * .7)); a.scale.setScalar(k); a.material.opacity = k; });
      const s = P(c.u, c.v, .06); suelo.position.copy(s); suelo.scale.setScalar(R * (1.1 + .06 * Math.sin(t * 7)) * k); suelo.material.opacity = k * .9;
      S.forEach((q, i) => { const e = (t * q[2] * .8 + q[1]) % 1, d = R * 2.3 * (1 - e) * k, a = q[0] + e * 5 + t; pt.pos.set([B.x + Math.cos(a) * d, B.y + q[3] * d * .7, B.z + Math.sin(a) * d], i * 3); });
      pt.geo.attributes.position.needsUpdate = true; pt.m.material.opacity = k;
    });
  }

  // ------------------------------------------------------------------ COLADA
  // c: moldes [{u, v, largo, ancho (1.1), llena [[t, 0-1]], valor, color}] (se extiende hacia +u) · caldero {u, v, dy} · chorros [[t0, t1, i]] · t0, t1
  function capaColada(c) {
    const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, U = { uT: { value: 0 } };
    const lava = () => new THREE.ShaderMaterial({ transparent: true, uniforms: { uT: U.uT, uL: { value: 0 }, uO: { value: 1 }, uW: { value: 1 } }, vertexShader: 'varying vec2 q; void main(){ q = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `uniform float uT, uL, uO, uW; varying vec2 q; float h(vec2 p){ p = fract(p * vec2(.1031, .1030)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y) * p.x); }
        float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
        void main(){ float borde = uL + .012 * sin(q.y * 9. + uT * 5.) + .01 * (n(q * 9. + uT) - .5); if (q.x > borde) discard; vec2 p = vec2(q.x * uW, q.y) * 3.2; float a = n(p - vec2(uT * 1.1, 0.)) * .6 + n(p * 2.3 + vec2(uT * .8, uT * .3)) * .4;
          float cos_ = smoothstep(.62, .78, a) * .75; vec3 c = mix(vec3(1., .86, .42), vec3(1., .42, .06), smoothstep(.2, .62, a)); c = mix(c, vec3(.42, .07, .02), cos_); c += vec3(1., .8, .4) * smoothstep(.05, 0., borde - q.x) * .9; c *= .82 + .35 * sin(q.y * 3.14159);
          gl_FragColor = vec4(c, uO);
          #include <colorspace_fragment>
        }` });
    const piedra = new THREE.MeshStandardMaterial({ color: '#4d463e', roughness: .95 });
    const M = c.moldes.map(m => {
      const an = m.ancho || 1.1, g = new THREE.Group(), b = .22, al = .42; const box = (w, h, d, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), piedra); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; g.add(o); };
      box(m.largo + b * 2, al, b, m.largo / 2, al / 2, -an / 2 - b / 2); box(m.largo + b * 2, al, b, m.largo / 2, al / 2, an / 2 + b / 2); box(b, al, an, -b / 2, al / 2, 0); box(b, al, an, m.largo + b / 2, al / 2, 0); box(m.largo, .08, an, m.largo / 2, .04, 0);
      const mt = lava(); mt.uniforms.uW.value = m.largo / an; const pl = new THREE.Mesh(new THREE.PlaneGeometry(m.largo - .06, an - .04).rotateX(-Math.PI / 2), mt); pl.position.set(m.largo / 2, al * .82, 0); pl.renderOrder = 4; g.add(pl); g.visible = false; api.scene.add(g);
      // crisol en su soporte de hierro (de ahí sale el chorro; se inclina al vaciar)
      const hy = c.caldero?.dy ?? 2.6, hie = new THREE.MeshStandardMaterial({ color: '#3b3a3c', roughness: .62, metalness: .55, side: THREE.DoubleSide }), caja = (w, h, d, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), hie); o.position.set(x, y, z); o.castShadow = true; g.add(o); };
      for (const z of [-.78, .78]) { caja(.16, hy + .25, .16, -.25, (hy + .25) / 2, z); caja(.9, .12, .2, -.25, .06, z); } caja(.1, .1, 1.6, -.25, hy, 0);
      const cri = new THREE.Group(), cu = new THREE.Mesh(new THREE.LatheGeometry([[.02, -.5], [.32, -.5], [.46, -.3], [.52, .1], [.5, .42], [.58, .46], [.58, .52], [.46, .5], [.42, .1], [.3, -.36], [.02, -.4]].map(q => new THREE.Vector2(...q)), 26), hie), me = new THREE.Mesh(new THREE.CircleGeometry(.45, 24).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffb347' }));
      cu.castShadow = true; me.position.y = .34; cri.add(cu, me); cri.position.set(-.25, hy, 0); g.add(cri);
      const halo = sprite(radial('rgba(255,190,90,1)', 'rgba(255,90,10,0)'), 6, { blending: ADD }), lz = new THREE.PointLight('#ff8a2a', 0, 7, 1.6); api.scene.add(lz);
      return { m, g, mt, pl, cri, me, halo, lz, L: lienzo(360, 200, 22), an };
    });
    const ch = malla(new THREE.CylinderGeometry(.2, .1, 1, 14, 1, true), new THREE.MeshBasicMaterial({ color: '#ffc766' }), 8), chh = sprite(radial('rgba(255,220,140,1)', 'rgba(255,110,20,0)'), 9, { blending: ADD });
    const N = 80, pt = polvoPts(N, '#ffbe66', .22, 12), r = rnd(3), S = Array.from({ length: N }, () => [r() * 6.28, .3 + r(), r(), .6 + r()]);
    actualizables.push(t => {
      U.uT.value = t; const env = suave((t - t0) / .5) * (1 - suave((t - t1) / .4));
      for (const o of M) {
        const e = rebote((t - (o.m.t0 ?? t0)) / .6) * (1 - suave((t - t1) / .4)), vis = e > .01 && t >= (o.m.t0 ?? t0); o.g.visible = o.L.sp.visible = o.halo.visible = vis; o.lz.intensity = 0; if (!vis) continue;
        const B = P(o.m.u, o.m.v, 0), k = clamp(claves(o.m.llena, t, 0)); o.g.position.copy(B); o.g.position.y += (e - 1) * .6; o.mt.uniforms.uL.value = k; o.mt.uniforms.uO.value = env; o.pl.visible = k > .002;
        const f = V3(B.x + o.m.largo * k, B.y + .5, B.z); o.halo.position.copy(f); o.halo.scale.setScalar(2.6 * (k > 0 ? 1 : 0) + .001); o.halo.material.opacity = .55 * env; o.lz.position.copy(f).y += 1; o.lz.intensity = k > .01 ? 14 * env : 0;
        const n = Math.round(o.m.valor * k), F = '' + n; if (F !== o.L.firma) { o.L.firma = F; const g = o.L.g; g.clearRect(0, 0, 360, 200); texto(g, '+' + F, 180, 100, 150, o.m.color || '#ffdf9a'); o.L.tx.needsUpdate = true; }
        const A = (o.m.cifra || 1.7) * (k >= .999 ? 1.12 + .03 * Math.sin(t * 6) : 1); o.L.sp.center.set(0, .5); o.L.sp.position.copy(f); o.L.sp.position.x = B.x + Math.max(o.m.largo * k, .4) + .45; o.L.sp.position.y += .55; o.L.sp.scale.set(A * 1.8, A, 1); o.L.sp.material.opacity = k > .005 ? env : 0;
      }
      let j = null; for (const q of c.chorros || []) { if (t >= q[0] && t <= q[1]) j = q; M[q[2]].cri.rotation.z = -1.25 * suave((t - q[0] + .45) / .45) * (1 - suave((t - q[1]) / .5)); M[q[2]].me.visible = t < q[1] + .1; } ch.visible = chh.visible = pt.m.visible = !!j; if (!j) return;
      const o = M[j[2]], a = P(o.m.u, o.m.v, .35); a.x += .3; const hy = (c.caldero?.dy ?? 2.6) - .62, alto = hy * suave((t - j[0]) / .18), baja = 1 - suave((t - j[1] + .2) / .2);
      ch.position.set(a.x, a.y + hy - alto / 2 - (1 - baja) * hy * .5, a.z); ch.scale.set(1 + .12 * Math.sin(t * 30), Math.max(.01, alto * baja), 1); chh.position.copy(a); chh.scale.setScalar(2.4 + .3 * Math.sin(t * 22));
      S.forEach((q, i) => { const e = (t * 1.4 * q[3] + q[2]) % 1; pt.pos.set([a.x + Math.cos(q[0]) * q[1] * e * 1.6, a.y + q[1] * 2.4 * e - 3.4 * e * e, a.z + Math.sin(q[0]) * q[1] * e * 1.6], i * 3); }); pt.geo.attributes.position.needsUpdate = true;
    });
  }

  // ------------------------------------------------------------------ TECHOS_NIVEL
  // c: items [{u, v, imagen, nombre, tope, t (sale), aro, rompe (t), tuyo}] · k (altura por nivel, .1) · alto (medallón, 1.9) · t1
  async function capaTechosNivel(c) {
    const K = c.k || .1, A = c.alto || 1.9, t1 = c.t1 ?? 1e9, r = rnd(17);
    const M = []; for (const it of c.items) {
      const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512; const g = cv.getContext('2d'), im = await cargarImg(it.imagen).catch(() => null);
      g.save(); g.beginPath(); g.arc(256, 256, 226, 0, 6.2832); g.clip(); g.fillStyle = '#1a1613'; g.fillRect(0, 0, 512, 512); if (im) g.drawImage(im, 26, 26, 460, 460); g.restore();
      g.lineWidth = 30; g.strokeStyle = '#15110d'; g.beginPath(); g.arc(256, 256, 232, 0, 6.2832); g.stroke(); g.lineWidth = 16; g.strokeStyle = it.aro || '#d9d2c0'; g.beginPath(); g.arc(256, 256, 232, 0, 6.2832); g.stroke();
      const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
      const cr = document.createElement('canvas'); cr.width = cr.height = 512; const q = cr.getContext('2d'); q.fillStyle = 'rgba(170,220,240,.34)'; q.beginPath(); q.arc(256, 256, 240, 0, 6.2832); q.fill(); q.strokeStyle = 'rgba(235,250,255,1)'; q.lineWidth = 16; q.beginPath(); q.arc(256, 256, 240, 0, 6.2832); q.stroke();
      const liso = new THREE.CanvasTexture(cr); liso.colorSpace = THREE.SRGBColorSpace; const c2 = document.createElement('canvas'); c2.width = c2.height = 512; const w = c2.getContext('2d'); w.drawImage(cr, 0, 0); w.strokeStyle = 'rgba(255,255,255,.95)'; w.lineWidth = 6;
      for (let i = 0; i < 11; i++) { let a = i * .571 + r() * .3, x = 256, y = 256; w.beginPath(); w.moveTo(x, y); for (let s = 0; s < 4; s++) { a += (r() - .5) * .6; x += Math.cos(a) * 60; y += Math.sin(a) * 60; w.lineTo(x, y); } w.stroke(); }
      const roto = new THREE.CanvasTexture(c2); roto.colorSpace = THREE.SRGBColorSpace;
      const vidrio = malla(new THREE.CircleGeometry(A * .62, 48).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: liso, transparent: true, depthWrite: false, side: THREE.DoubleSide }), 12);
      const col = malla(new THREE.CylinderGeometry(A * .2, A * .34, 1, 24, 1, true), new THREE.MeshBasicMaterial({ color: it.aro || '#ffe2a8', transparent: true, depthWrite: false, blending: ADD, side: THREE.DoubleSide }), 8);
      const trozos = it.rompe ? Array.from({ length: 34 }, () => { const o = malla(new THREE.CircleGeometry(.1 + r() * .2, 3), new THREE.MeshBasicMaterial({ color: '#d6f2ff', transparent: true, depthWrite: false, side: THREE.DoubleSide }), 15); o.userData.v = [r() * 6.28, .8 + r() * 2.4, 1 + r() * 2.6, r() * 9]; return o; }) : [];
      const pl = lienzo(560, 210, 22), pg = pl.g; const txt = it.rompe ? '?' : it.tope ? `${it.tope}` : '∞';
      const pinta = libre => { pg.clearRect(0, 0, 560, 210); caja(pg, 8, 8, 544, 90, 22, 'rgba(12,10,8,.96)', it.aro || '#d9d2c0', 6); texto(pg, it.nombre, 280, 54, Math.min(66, 66 * 500 / Math.max(1, (pg.font = `800 66px ${FAM}`, pg.measureText(it.nombre).width))), '#f8f1e0');
        caja(pg, 100, 108, 360, 94, 20, 'rgba(12,10,8,.92)'); texto(pg, libre ? 'SIN TOPE' : `TOPE ${txt}`, 280, 154, 76, libre ? '#8dffb0' : '#ff8a6a'); pl.tx.needsUpdate = true; }; pinta(false);
      M.push({ it, sp: sprite(tx, 18, { fog: false }), vidrio, col, trozos, pl, pinta, liso, roto, libre: false, golpe: sprite(radial('rgba(255,255,255,1)', 'rgba(170,225,255,0)'), 16, { blending: ADD }) });
    }
    actualizables.push(t => {
      const sal = 1 - suave((t - t1) / .4);
      for (const o of M) {
        const it = o.it, e = t - it.t, vis = e >= 0 && sal > .01; [o.sp, o.vidrio, o.col, o.pl.sp].forEach(m => { m.visible = vis; }); o.golpe.visible = false; o.trozos.forEach(m => { m.visible = false; }); if (!vis) continue;
        const B = P(it.u, it.v, .1), tope = (it.tope || 30) * K, sube = it.sube || .75, x = clamp((e - .25) / sube), choque = it.t + .25 + sube;
        let h = tope * (1 - Math.pow(1 - x, 1.6)); if (t > choque) { const d = t - choque; h = tope - .5 * Math.exp(-d * 3.2) * Math.abs(Math.sin(d * 8)); }
        const libre = it.rompe && t >= it.rompe; if (libre) h = tope + (it.vuela || 3.2) * suave((t - it.rompe) / 1.5) + .08 * Math.sin(t * 3); if (libre !== o.libre) { o.libre = !!libre; o.pinta(o.libre); }
        const en = rebote(e / .4) * sal; o.sp.position.copy(B); o.sp.position.y += h - (libre ? 0 : A * .5) + A * .02; if (h < A * .5 && !libre) o.sp.position.y = B.y + A * .02 + Math.max(0, h - A * .5); o.sp.center.set(.5, .5); o.sp.position.y = Math.max(o.sp.position.y, B.y + A * .5); o.sp.scale.set(A * en + .001, A * en + .001, 1);
        const cima = B.y + Math.max(tope, A) + .06; o.vidrio.position.set(B.x, cima, B.z); o.vidrio.visible = !libre; const kv = suave((e - .1) / .3); o.vidrio.scale.setScalar(Math.max(.01, kv)); o.vidrio.material.map = t > choque ? o.roto : o.liso; o.vidrio.material.opacity = sal;
        const H = Math.max(.05, o.sp.position.y - B.y); o.col.position.set(B.x, B.y + H / 2, B.z); o.col.scale.set(1, H, 1); o.col.material.opacity = .28 * sal;
        const d = t - (libre ? it.rompe : choque); if (d >= 0 && d < .4) { o.golpe.visible = true; o.golpe.position.set(B.x, cima, B.z); o.golpe.scale.setScalar(A * (libre ? 5 : 2.6) * (1 - d / .4 * .4)); o.golpe.material.opacity = 1 - d / .4; }
        if (libre && d < 1.6) o.trozos.forEach(m => { const q = m.userData.v; m.visible = true; m.position.set(B.x + Math.cos(q[0]) * q[1] * d, cima + q[2] * d - 3.2 * d * d, B.z + Math.sin(q[0]) * q[1] * d); m.rotation.set(q[3] * d, q[3] * 1.4 * d, 0); m.material.opacity = 1 - d / 1.6; });
        o.pl.sp.center.set(.5, 1); o.pl.sp.position.copy(o.sp.position); o.pl.sp.position.y -= A * .5; const s = A * .52 * en; o.pl.sp.scale.set(s * 2.667 + .001, s + .001, 1); o.pl.sp.material.opacity = suave((e - .2) / .3) * sal;
      }
    });
  }

  // ------------------------------------------------------------------ ESPIRAL_TUBO
  // c: u, v, dy (.4), r (1.6), vueltas, paso (.55), grosor (.1), color, avance [[t, 0-1]], fase, gira (rad/s), t0, t1, marca (true = cuenta «1 MIN»), alto
  function capaEspiralTubo(c) {
    const V = c.vueltas || 1, R = c.r || 1.6, paso = c.paso ?? .55, seg = Math.round(90 * V), t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, col = c.color || '#ff4a3a';
    class Esp extends THREE.Curve { getPoint(s, o = V3()) { const a = s * V * 6.28318 + (c.fase || 0); return o.set(Math.cos(a) * R, s * V * paso, Math.sin(a) * R); } }
    const cur = new Esp(), geo = new THREE.TubeGeometry(cur, seg, c.grosor || .1, 10, false), total = geo.index.count;
    const tubo = malla(geo, new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: c.brillo ?? .9, roughness: .25, transparent: true }), 9);
    const fant = c.vidrio === false ? null : malla(new THREE.TubeGeometry(cur, seg, (c.grosor || .1) * 1.5, 10, false), new THREE.MeshStandardMaterial({ color: '#cfd8dc', transparent: true, opacity: .16, depthWrite: false, roughness: .1 }), 10);
    const cab = sprite(radial('rgba(255,255,255,1)', c.halo || 'rgba(255,80,50,0)'), 13, { blending: ADD }), L = c.marca ? lienzo(420, 170, 22) : null;
    actualizables.push(t => {
      const env = suave((t - t0) / .35) * (1 - suave((t - t1) / .4)), vis = env > .01 && t >= t0; tubo.visible = cab.visible = vis; if (fant) fant.visible = vis; if (L) L.sp.visible = vis; if (!vis) return;
      const k = clamp(claves(c.avance, t, 1)), B = P(c.u, c.v, claves(c.dy, t, .4)), gi = (c.gira || 0) * (t - t0);
      geo.setDrawRange(0, Math.floor(total * k / 60) * 60); [tubo, fant].forEach(m => { if (m) { m.position.copy(B); m.rotation.y = gi; } }); tubo.material.opacity = env; if (fant) fant.material.opacity = .16 * env;
      const h = cur.getPoint(k).applyAxisAngle(V3(0, 1, 0), gi).add(B); cab.position.copy(h); cab.scale.setScalar((c.grosor || .1) * (9 + 2 * Math.sin(t * 12))); cab.material.opacity = env * (k < .999 ? 1 : .35);
      if (L) { const m = Math.max(1, Math.ceil(k * V - .001)), f = `${m} MIN`; if (f !== L.firma) { L.firma = f; L.g.clearRect(0, 0, 420, 170); texto(L.g, f, 210, 88, 128, c.letra || '#ffe3dc'); L.tx.needsUpdate = true; L.s = t; }
        const A = (c.alto || 1.5) * (1 + .25 * Math.exp(-(t - L.s) * 8)); L.sp.center.set(.5, 0); L.sp.position.copy(B); L.sp.position.y += Math.max(V * paso + .25, c.marcaDy ?? 0); L.sp.scale.set(A * 2.47, A, 1); L.sp.material.opacity = env; }
    });
  }

  // ------------------------------------------------------------------ ARO_MAESTRO
  // c: u, v, dy, alto (3), imagen, nombre, habilidad, t0, llena [[t, n]] (0-100), t1, color
  async function capaAroMaestro(c) {
    const im = await cargarImg(c.imagen).catch(() => null), L = lienzo(640, 820, 18), A = c.alto || 3, t0 = c.t0, t1 = c.t1 ?? 1e9, col = c.color || '#f0c465';
    const pinta = n => { const g = L.g; g.clearRect(0, 0, 640, 820); g.fillStyle = 'rgba(12,10,8,.97)'; g.beginPath(); g.arc(320, 320, 312, 0, 6.2832); g.fill();
      g.save(); g.beginPath(); g.arc(320, 320, 214, 0, 6.2832); g.clip(); if (im) g.drawImage(im, 106, 106, 428, 428); g.restore();
      for (let i = 0; i < 100; i++) { const a = -Math.PI / 2 + (i + .5) / 100 * 6.28318, rojo = i >= 90, on = i < n; g.save(); g.translate(320 + Math.cos(a) * 264, 320 + Math.sin(a) * 264); g.rotate(a);
        g.fillStyle = rojo ? '#c22a1c' : on ? col : '#4a4238'; g.fillRect(-34, -5.6, 68, 11.2); if (rojo) { g.fillStyle = '#2a0805'; g.fillRect(-34, -1.4, 68, 2.8); } g.restore(); }
      g.lineWidth = 8; g.strokeStyle = '#e6dcc4'; g.beginPath(); g.arc(320, 320, 220, 0, 6.2832); g.stroke();
      caja(g, 40, 634, 560, 178, 28, 'rgba(12,10,8,.97)', col, 7); texto(g, c.nombre, 320, 682, 72, '#fbf4e2'); texto(g, `${c.habilidad} · ${Math.round(n)}`, 320, 762, Math.min(62, 62 * 520 / (g.font = `800 62px ${FAM}`, g.measureText(`${c.habilidad} · 90`).width)), n >= 90 ? '#ff8f70' : col); L.tx.needsUpdate = true; };
    actualizables.push(t => {
      const e = t - t0, env = 1 - suave((t - t1) / .4), vis = e >= 0 && env > .01; L.sp.visible = vis; if (!vis) return; const n = claves(c.llena, t, 0), f = n.toFixed(1); if (f !== L.firma) { L.firma = f; pinta(n); }
      const tT = c.llena[c.llena.length - 1][0], q = t - tT, tiembla = q > 0 && q < .7 ? Math.sin(q * 60) * .05 * (1 - q / .7) : 0, k = rebote(e / .55); L.sp.center.set(.5, 0); L.sp.position.copy(P(c.u, c.v, claves(c.dy, t, .3))); L.sp.position.x += tiembla * A;
      L.sp.scale.set(A * .78 * k + .001, A * k + .001, 1); L.sp.material.opacity = env;
    });
  }

  // ------------------------------------------------------------------ IMPACTO_XP
  // c: golpes [{u, v, dy, t, tam (1), color, n (70), alto (3), xp (true = chispas suben y se quedan flotando)}]
  function capaImpactoXp(c) {
    const r = rnd(c.semilla || 21); const M = c.golpes.map(q => { const n = q.n || 70, tm = q.tam || 1;
      return { q, tm, onda: malla(new THREE.RingGeometry(.82, 1, 90).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: q.onda || '#fff0c8', transparent: true, depthWrite: false, blending: ADD, side: THREE.DoubleSide }), 9),
        fl: sprite(radial('rgba(255,250,230,1)', 'rgba(255,190,90,0)'), 14, { blending: ADD, depthTest: false }), pt: polvoPts(n, q.color || '#ffd46a', .3 * tm, 13), S: Array.from({ length: n }, () => [r() * 6.28, .4 + r() * 1.6, .5 + r(), r()]) }; });
    actualizables.push(t => { for (const o of M) { const e = t - o.q.t; o.onda.visible = o.fl.visible = o.pt.m.visible = false; if (e < 0 || e > 3) continue; const B = P(o.q.u, o.q.v, .06), C = P(o.q.u, o.q.v, o.q.dy ?? .4);
      if (e < 1.1) { o.onda.visible = true; o.onda.position.copy(B); o.onda.scale.setScalar(o.tm * (.4 + 6 * suave(e / 1.1))); o.onda.material.opacity = 1 - e / 1.1; }
      if (e < .3) { o.fl.visible = true; o.fl.position.copy(C); o.fl.scale.setScalar(o.tm * 3.6 * (1 - e)); o.fl.material.opacity = 1 - e / .3; }
      o.pt.m.visible = true; const H = o.q.alto || 3; o.S.forEach((s, i) => { const k = 1 - Math.exp(-e * 2.2 * s[2]), a = s[0] + e * .8, d = s[1] * o.tm * (.35 + .9 * k); o.pt.pos.set([C.x + Math.cos(a) * d, C.y + (o.q.cae ? Math.max(-.3, 1.4 * e * s[2] - 2.6 * e * e) : H * k * (.4 + s[3])), C.z + Math.sin(a) * d], i * 3); });
      o.pt.geo.attributes.position.needsUpdate = true; o.pt.m.material.opacity = (1 - suave((e - 1.6) / 1.4)); } });
  }

  // ------------------------------------------------------------------ REMOLINO_CURA
  // c: u, v, dy (base), r (1.8), alto (4.5), t0, t1, n (46 estelas), color · hechizo de curación: estelas de motas que giran hacia arriba y aros que suben
  function capaRemolinoCura(c) {
    const n = c.n || 46, K = 9, R = c.r || 1.8, H = c.alto || 4.5, t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, r = rnd(c.semilla || 33), col = c.color || '#ffd86a';
    const S = Array.from({ length: n }, () => [r() * 6.28, r(), .5 + r() * .7, .75 + r() * .5]), pt = polvoPts(n * K, col, .24, 14);
    const aros = [0, 1, 2].map(() => malla(new THREE.RingGeometry(.9, 1, 80).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#fff0b0', transparent: true, depthWrite: false, blending: ADD, side: THREE.DoubleSide }), 13));
    const hal = sprite(radial('rgba(255,236,160,1)', 'rgba(255,190,60,0)'), 11, { blending: ADD }), lz = new THREE.PointLight('#ffdc80', 0, 12, 1.6); api.scene.add(lz);
    actualizables.push(t => { const env = suave((t - t0) / .45) * (1 - suave((t - t1) / .4)), vis = env > .002, B = P(c.u, c.v, c.dy ?? .3); pt.m.visible = hal.visible = vis; aros.forEach(o => { o.visible = vis; }); lz.intensity = 26 * env; lz.position.set(B.x - 1.2, B.y + H * .75, B.z + 3.2); if (!vis) return;      // la luz va DELANTE del cuerpo (dentro lo dejaba negro)
      S.forEach((q, i) => { for (let j = 0; j < K; j++) { const e = ((t - j * .028) * .55 * q[2] + q[1]) % 1, a = q[0] + e * 8.5, d = R * q[3] * (1 - .55 * e) * env; pt.pos.set([B.x + Math.cos(a) * d, B.y + H * e, B.z + Math.sin(a) * d], (i * K + j) * 3); } });
      pt.geo.attributes.position.needsUpdate = true; pt.m.material.opacity = .95 * env; hal.position.set(B.x, B.y + H * .3, B.z - 2.4); hal.scale.set(R * 3.6, H * 1.4, 1); hal.material.opacity = .30 * env;      // el halo va DETRÁS (a media profundidad partía el cuerpo en dos)
      aros.forEach((o, i) => { const e = ((t - t0) * .62 + i / 3) % 1; o.position.copy(B).y += H * .9 * e; o.scale.setScalar(R * (1.15 - .35 * e)); o.material.opacity = env * Math.sin(Math.PI * e) * .9; }); });
  }

  return { barra_ruta: capaBarraRuta, portal_inv: capaPortalInv, colada: capaColada, techos_nivel: capaTechosNivel, espiral_tubo: capaEspiralTubo, aro_maestro: capaAroMaestro, impacto_xp: capaImpactoXp, remolino_cura: capaRemolinoCura };
}
