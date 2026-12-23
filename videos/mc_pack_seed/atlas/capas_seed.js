// mc_pack_seed · capas propias del video (Gavilán, 23-dic-2026). Módulo opcional: E.modulos = ['/videos/mc_pack_seed/atlas/capas_seed.js']
// No toca atlas.js ni capas_mc.js. Coordenadas en bloques del MAPA de la capa voxel `mundo` (por defecto la primera).
export function registrar(api) {
  const { THREE, MAPA, claves, rnd, clamp, actualizables, anclasDef, suave, rebote } = api;
  const RAIZ = '/videos/_kit_atlas3d/modelos_mc/', TX = RAIZ + 'textures/', PA = RAIZ + 'programmer_art/assets/minecraft/textures/';
  const ruta = r => r.startsWith('/') ? r : (r.startsWith('pa:') ? PA + r.slice(3) : TX + r);
  const carga = new THREE.TextureLoader(), cache = {};
  const tex = async r => { const k = ruta(r); if (cache[k]) return cache[k]; const t = await carga.loadAsync(k); t.colorSpace = THREE.SRGBColorSpace;
    t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return cache[k] = t; };
  const pixeles = im => { const k = document.createElement('canvas'); k.width = im.width; k.height = im.height;
    const g = k.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0); return g.getImageData(0, 0, im.width, im.height); };
  const mundos = {};
  async function mundo(c) {                                        // origen y tamaño de bloque de la capa voxel
    const v = api.E.capas.find(k => k.tipo === 'voxel' && (!c.mundo || k.id === c.mundo));
    if (!v || (api.E.marcoMC && !c.mundo)) { const { b, O } = api.E.marcoMC; return { b, O, p: q => new THREE.Vector3(O[0] + q[0] * b, O[1] + q[1] * b, O[2] + q[2] * b) }; }      // toma sin capa voxel
    const J = mundos[v.datos] = mundos[v.datos] || await (await fetch(v.datos)).json();
    const m = J.mapa, b = v.bloque ?? m.bloque, O = v.origen || [(m.u0 - .5) * MAPA, v.y0 ?? .002, (m.v0 - .5) * api.D];
    return { b, O, J, p: q => new THREE.Vector3(O[0] + q[0] * b, O[1] + q[1] * b, O[2] + q[2] * b) };
  }
  const lin = h => new THREE.Color(h);

  // ------------------------------------------------- letra del juego en un canvas (px GUI)
  let F = null;
  async function letra() { if (F) return F; const im = (await tex('font/ascii.png')).image, d = pixeles(im), cw = im.width / 16;
    const an = ch => { if (ch === ' ') return 3; const k = ch.charCodeAt(0); let w = 0; for (let x = 0; x < cw; x++) for (let y = 0; y < cw; y++)
      if (d.data[((Math.floor(k / 16) * cw + y) * im.width + (k % 16) * cw + x) * 4 + 3] > 99) w = x + 1; return w; };
    F = { im, cw, an, ancho: s => [...s].reduce((q, ch) => q + an(ch) + 1, 0),
      pinta(g, s, x, y, col = '#ffffff', esc = 1, sombra = true) {
        const una = (dx, cc) => { let X = x + dx * esc; const t = document.createElement('canvas'); t.width = cw; t.height = cw; const h = t.getContext('2d');
          for (const ch of s) { const k = ch.charCodeAt(0); h.globalCompositeOperation = 'source-over'; h.clearRect(0, 0, cw, cw); h.drawImage(im, (k % 16) * cw, Math.floor(k / 16) * cw, cw, cw, 0, 0, cw, cw);
            h.globalCompositeOperation = 'source-in'; h.fillStyle = cc; h.fillRect(0, 0, cw, cw); g.imageSmoothingEnabled = false; g.drawImage(t, 0, 0, cw, cw, X, y + dx * esc, 8 * esc, 8 * esc); X += (an(ch) + 1) * esc; } };
        if (sombra) { const c = lin(col).convertLinearToSRGB(); const o = new THREE.Color(col); una(1, '#' + new THREE.Color().setRGB(o.r, o.g, o.b).multiplyScalar(.05).getHexString()); }
        una(0, col); } };
    return F; }
  const lienzo = (w, h, f) => { const k = document.createElement('canvas'); k.width = w; k.height = h; const g = k.getContext('2d'); g.imageSmoothingEnabled = false; f(g); const t = new THREE.CanvasTexture(k);
    t.colorSpace = THREE.SRGBColorSpace; t.magFilter = THREE.NearestFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 8; return t; };

  // ------------------------------------------------- ICONO DE CUBOS: una imagen del juego hecha de cubos (1 por píxel) que se
  // hincha según su brillo y luego estalla hacia la cámara. c: png, ojo [x,y,z] (mapa), dir {giro, incl}, dist, medio (tan del
  // semiángulo vertical), relieve claves, tv (s en que vuelan), dur, color ('gris'|null)
  async function iconoCubos(c) {
    const w = await mundo(c), px = pixeles((await tex(c.png)).image), n = px.width, h = px.height, N = n * h, r = rnd(c.semilla || 5);
    const lado = 2 * c.dist * c.medio / h, gm = new THREE.BoxGeometry(1, 1, 1), g = new THREE.InstancedBufferGeometry(); g.index = gm.index; g.attributes.position = gm.attributes.position; g.attributes.normal = gm.attributes.normal;
    const P = new Float32Array(N * 3), C = new Float32Array(N * 3), R = new Float32Array(N * 4), col = new THREE.Color();
    for (let j = 0; j < h; j++) for (let i = 0; i < n; i++) { const k = j * n + i; P.set([(i - n / 2 + .5) * lado, (h / 2 - j - .5) * lado, 0], k * 3);
      const o = k * 4; col.setRGB(px.data[o] / 255, px.data[o + 1] / 255, px.data[o + 2] / 255, THREE.SRGBColorSpace); C.set([col.r, col.g, col.b], k * 3); R.set([r(), r(), r(), (px.data[o] + px.data[o + 1] + px.data[o + 2]) / 765], k * 4); }
    g.setAttribute('iP', new THREE.InstancedBufferAttribute(P, 3)); g.setAttribute('iC', new THREE.InstancedBufferAttribute(C, 3)); g.setAttribute('iR', new THREE.InstancedBufferAttribute(R, 4)); g.instanceCount = N;
    const U = { uT: { value: 0 }, uV: { value: c.tv }, uD: { value: c.dur || 1.5 }, uL: { value: lado }, uRe: { value: 0 }, uH: { value: h * lado } };
    const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: U, vertexShader: `attribute vec3 iP, iC; attribute vec4 iR; uniform float uT, uV, uD, uL, uRe, uH; varying vec3 vC;
      mat3 rot(vec3 a) { vec3 s = sin(a), c = cos(a); return mat3(c.y*c.z, c.y*s.z, -s.y, s.x*s.y*c.z-c.x*s.z, s.x*s.y*s.z+c.x*c.z, s.x*c.y, c.x*s.y*c.z+s.x*s.z, c.x*s.y*s.z-s.x*c.z, c.x*c.y); }
      void main() { float onda = length(iP.xy) / uH; float t = clamp((uT - uV - onda * .55 - iR.x * .22) / uD, 0., 1.5);
        float z = uRe * iR.w * uL * 9. + .0; vec3 q = position * vec3(uL, uL, uL * (1. + uRe * iR.w * 9.)); float esc = 1. - smoothstep(.55, 1., t);
        q = rot((iR.xyz - .5) * 11. * t) * q * esc; vec2 dd = normalize(iP.xy + (iR.xy - .5) * uH * .25 + 1e-5);
        vec3 p = iP + vec3(dd * (t * uH * (.55 + iR.y * .8)), z * .5 + t * uH * (.35 + iR.z * .9)); p.y -= t * t * uH * .85;
        vec3 nn = rot((iR.xyz - .5) * 11. * t) * normal; float l = nn.z > .5 ? 1. : (.62 + .25 * nn.y + .1 * nn.x);
        vC = iC * l; gl_Position = projectionMatrix * modelViewMatrix * vec4(p + q, 1.); if (esc <= 0.) gl_Position = vec4(2., 2., 2., 1.); }`,
      fragmentShader: `varying vec3 vC; void main() { gl_FragColor = vec4(vC, 1.); }` }));
    const ri = c.incl * Math.PI / 180, rg = c.giro * Math.PI / 180, atras = new THREE.Vector3(Math.cos(ri) * Math.sin(rg), Math.sin(ri), Math.cos(ri) * Math.cos(rg));
    const G = new THREE.Group(); G.position.copy(w.p(c.ojo)).addScaledVector(atras, -c.dist * w.b); G.lookAt(w.p(c.ojo)); G.scale.setScalar(w.b); m.frustumCulled = false; G.add(m); api.scene.add(G);
    actualizables.push(t => { U.uT.value = t; U.uRe.value = claves(c.relieve, t, 0); G.visible = t < c.tv + (c.dur || 1.5) * 1.6 + 1; });
  }

  // ------------------------------------------------- PANTALLA: panel del juego (canvas) plantado en el mundo. c: filas/pinta por
  // `clase` ('servidor'|'paquete'|'menu'|'foto'), en, ancho (bloques), giro, incl, t0 (se levanta), t1 (cae), op
  async function pintaPanel(c) {
    const f = await letra();
    if (c.clase === 'servidor' || c.clase === 'paquete') { const ic = (await tex(c.icono || 'pa:misc/unknown_pack.png')).image;
      const barras = c.clase === 'servidor' ? (await tex('gui/sprites/server_list/ping_' + (c.ping || 5) + '.png')).image : null;
      return [270, 36, lienzo(270 * 3, 36 * 3, g => { g.scale(3, 3); g.fillStyle = '#0b0b0b'; g.fillRect(0, 0, 270, 36); g.fillStyle = '#8a8a8a'; g.fillRect(0, 0, 270, 1); g.fillRect(0, 35, 270, 1); g.fillRect(0, 0, 1, 36); g.fillRect(269, 0, 1, 36);
        g.drawImage(ic, 2, 2, 32, 32); f.pinta(g, c.titulo, 38, 4, '#ffffff'); f.pinta(g, c.sub, 38, 15, '#aaaaaa'); if (c.sub2) f.pinta(g, c.sub2, 38, 25, '#aaaaaa');
        if (barras) { g.drawImage(barras, 256, 4, 10, 8); f.pinta(g, c.gente, 252 - f.ancho(c.gente), 4, '#aaaaaa'); } })]; }
    if (c.clase === 'semilla') { const una = cur => lienzo(310 * 4, 66 * 4, g => { g.scale(4, 4); g.fillStyle = '#1b1410'; g.fillRect(0, 0, 310, 66); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, 0, 310, 66);
        f.pinta(g, 'Seed for the world generator', 10, 7, '#a0a0a0'); g.fillStyle = '#ffffff'; g.fillRect(9, 21, 292, 22); g.fillStyle = '#000000'; g.fillRect(10, 22, 290, 20); f.pinta(g, (c.texto || '') + (cur ? '_' : ''), 15, 28, '#e0e0e0'); f.pinta(g, 'Leave blank for a random seed', 10, 50, '#a0a0a0'); });
      const A = una(true); A.userData = { otra: una(false) }; return [310, 66, A]; }
    if (c.clase === 'foto') { const im = (await tex(c.png)).image; return [im.width, im.height, await tex(c.png)]; }
    throw new Error('panel_mc: clase ' + c.clase);
  }
  async function panel(c) {
    const w = await mundo(c), [pw, ph, t] = await pintaPanel(c), W = c.ancho * w.b, H = W * ph / pw, esp = (c.espesor ?? .5) * w.b;
    const mt = new THREE.MeshBasicMaterial({ map: t }), lado = new THREE.MeshLambertMaterial({ color: lin(c.canto || '#2c2c2c') });
    const m = new THREE.Mesh(new THREE.BoxGeometry(W, H, esp), [lado, lado, lado, lado, mt, lado]); m.castShadow = true; m.receiveShadow = true;
    const G = new THREE.Group(); m.position.y = H / 2; G.add(m); G.position.copy(w.p(c.en)); G.rotation.y = (c.giro || 0) * Math.PI / 180; api.scene.add(G);
    if (c.ancla) anclasDef[c.ancla] = () => G.visible ? G.localToWorld(new THREE.Vector3(0, H, 0)) : null;
    const y0 = G.position.y, t1 = t, t2 = t.userData && t.userData.otra;
    actualizables.push(t => { const a = clamp((t - c.t0) / .55, 0, 1), k = c.t1 === undefined ? 0 : clamp((t - c.t1) / .5, 0, 1); G.visible = a > 0 && k < 1; if (!G.visible) return;
      if (t2) mt.map = Math.floor(t * 1.7) % 2 ? t2 : t1;
      const e = a >= 1 ? 1 : 1 - Math.pow(1 - a, 3) * Math.cos(a * 5.5); G.rotation.x = (c.incl || 0) * Math.PI / 180 - (1 - e) * 1.35 + k * k * 1.4; G.position.y = y0 - (1 - Math.min(e, 1)) * H * .6 - k * k * H; });
  }

  // ------------------------------------------------- BRÚJULA del juego (32 cuadros) que gira loca: extruida del png de 16 px
  async function brujula(c) {
    const w = await mundo(c), fr = []; for (let i = 0; i < 32; i++) fr.push(pixeles((await tex('item/compass_' + String(i).padStart(2, '0') + '.png')).image));
    const mat = new THREE.MeshLambertMaterial(), im = new THREE.InstancedMesh(new THREE.BoxGeometry(1 / 16, 1 / 16, 1 / 16), mat, 256); im.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(768), 3); im.castShadow = true; im.frustumCulled = false;
    const G = new THREE.Group(); G.add(im); G.position.copy(w.p(c.en)); api.scene.add(G); const M = new THREE.Matrix4(), K = new THREE.Color();
    if (c.ancla) anclasDef[c.ancla] = () => G.visible ? G.position.clone() : null;
    actualizables.push(t => { const a = clamp((t - c.t0) / .4, 0, 1); G.visible = a > 0 && claves(c.op, t, 1) > .02; if (!G.visible) return;
      const d = fr[((Math.floor(claves(c.aguja, t, 0) * 32) % 32) + 32) % 32]; for (let j = 0; j < 16; j++) for (let i = 0; i < 16; i++) { const o = (j * 16 + i) * 4, si = d.data[o + 3] > 100; M.makeScale(si ? 1 : 0, si ? 1 : 0, si ? 1 : 0); M.setPosition((i - 7.5) / 16, (7.5 - j) / 16, 0); im.setMatrixAt(j * 16 + i, M);
        K.setRGB(d.data[o] / 255, d.data[o + 1] / 255, d.data[o + 2] / 255, THREE.SRGBColorSpace); im.setColorAt(j * 16 + i, K); }
      im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; G.scale.setScalar(rebote(a) * (c.tam || 8) * w.b * claves(c.op, t, 1)); G.rotation.set((c.incl || 0) * Math.PI / 180, (c.giro || 0) * Math.PI / 180 + Math.sin(t * 1.3) * .18, 0);
      G.position.copy(w.p(c.en)); G.position.y += Math.sin(t * 1.9) * .35 * w.b; });
  }

  // ------------------------------------------------- ISLAS-MUNDO instanciadas (islas.py): cada una, el mismo sitio en otra semilla.
  // c: datos (islas.json), en [x,y,z] (mapa) del centro de la rejilla, paso (bloques), esc, radio (celdas), cerca (celdas con malla
  // fina), t0/vel (brotan del centro hacia fuera, celdas/s), centro (tipo de la isla central), tipos [..], lista [{x,y,z,tipo,t0,gris,fuera,rot,oro}]
  // (en vez de rejilla), op, y altR (desnivel). gris = s en que se apaga por descartada; fuera = s en que cae al vacío.
  const CARAS = [[[1,0,0],[[1,0,1],[1,0,0],[1,1,0],[1,1,1]],.62], [[-1,0,0],[[0,0,0],[0,0,1],[0,1,1],[0,1,0]],.62], [[0,1,0],[[0,1,1],[1,1,1],[1,1,0],[0,1,0]],1], [[0,-1,0],[[0,0,0],[1,0,0],[1,0,1],[0,0,1]],.5], [[0,0,1],[[0,0,1],[1,0,1],[1,1,1],[0,1,1]],.82], [[0,0,-1],[[1,0,0],[0,0,0],[0,1,0],[1,1,0]],.82]];
  let atlasI = null;
  async function atlasIslas() { if (atlasI) return atlasI;
    const L = ['grass_block_top', 'grass_block_side', 'dirt', 'stone', 'sand', 'water', 'gravel', 'sandstone', 'oak_log', 'oak_leaves', 'white', 'snow'], k = document.createElement('canvas'); k.width = 256; k.height = 128; const g = k.getContext('2d'); g.imageSmoothingEnabled = false;
    for (let i = 0; i < L.length; i++) { const x = (i % 8) * 32, y = Math.floor(i / 8) * 32; g.fillStyle = L[i] === 'white' ? '#ffffff' : '#3f76e4'; g.fillRect(x, y, 32, 32); if (L[i] === 'water' || L[i] === 'white') { if (L[i] === 'water') { g.fillStyle = '#5a8df0'; for (let q = 0; q < 9; q++) g.fillRect(x + (q * 11) % 28, y + (q * 7) % 30, 6, 2); } continue; }
      let im = null; for (const r of ['pa:block/', 'block/']) try { im = (await tex(r + L[i] + '.png')).image; break; } catch (e) { }
      const t = document.createElement('canvas'); t.width = t.height = 16; const h = t.getContext('2d'); h.drawImage(im, 0, 0, 16, 16, 0, 0, 16, 16);
      if (L[i] === 'grass_block_top' || L[i] === 'oak_leaves') { h.globalCompositeOperation = 'multiply'; h.fillStyle = L[i] === 'oak_leaves' ? '#48b518' : '#8ccf5a'; h.fillRect(0, 0, 16, 16); }
      if (L[i] === 'oak_leaves') { h.globalCompositeOperation = 'destination-over'; h.fillStyle = '#1f4a12'; h.fillRect(0, 0, 16, 16); }
      g.drawImage(t, 0, 0, 16, 16, x + 8, y + 8, 16, 16); for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) g.drawImage(t, a > 0 ? 0 : a < 0 ? 8 : 0, b > 0 ? 0 : b < 0 ? 8 : 0, a ? 8 : 16, b ? 8 : 16, x + (a < 0 ? 0 : a > 0 ? 24 : 8), y + (b < 0 ? 0 : b > 0 ? 24 : 8), a ? 8 : 16, b ? 8 : 16); }
    const t = new THREE.CanvasTexture(k); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = THREE.NearestFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4;
    return atlasI = { t, uv: (i, u, v) => [((i % 8) * 32 + 8 + u * 16) / 256, 1 - (Math.floor(i / 8) * 32 + 8 + (1 - v) * 16) / 128] }; }
  const baldosa = (id, ca) => id === 2 ? (ca === 2 ? 0 : ca === 3 ? 2 : 1) : ({ 3: 2, 1: 3, 7: 3, 12: 4, 9: 5, 13: 6, 24: 7, 17: 8, 18: 9, 80: 11 })[id] ?? 3;
  function mallaIsla(A, off, n, h, k, at) {                         // k = tamaño de celda (1 = bloque a bloque; 5 = lejos)
    const M = Math.ceil(n / k), HH = Math.ceil(h / k), V = new Uint8Array(M * M * HH), g = (x, z, y) => x < 0 || z < 0 || y < 0 || x >= M || z >= M || y >= HH ? 0 : V[(x * M + z) * HH + y];
    for (let x = 0; x < M; x++) for (let z = 0; z < M; z++) for (let y = 0; y < HH; y++) { let id = 0;
      if (k === 1) id = A[off + (x * n + z) * h + y]; else { let c = 0; for (let yy = Math.min(h, (y + 1) * k) - 1; yy >= y * k; yy--) { const q = A[off + (Math.min(x * k + 2, n - 1) * n + Math.min(z * k + 2, n - 1)) * h + yy]; if (q) { c++; if (!id) id = q; } } if (c < k / 2) id = 0; }
      V[(x * M + z) * HH + y] = id; }
    const P = [], N = [], U = [], C = [], I = []; const r = rnd(9);
    for (let x = 0; x < M; x++) for (let z = 0; z < M; z++) for (let y = 0; y < HH; y++) { const id = g(x, z, y); if (!id) continue; const tono = .92 + r() * .16;
      CARAS.forEach(([d, v, s], ca) => { if (g(x + d[0], z + d[2], y + d[1])) return; const b = P.length / 3, ti = baldosa(id, ca);
        [[0, 0], [1, 0], [1, 1], [0, 1]].forEach(([a, e], q) => { P.push((x + v[q][0]) * k - n / 2, (y + v[q][1]) * k, (z + v[q][2]) * k - n / 2); N.push(...d); U.push(...at.uv(ti, a, e));
          let ao = 1; if (ca === 2 && k === 1) { const dx = v[q][0] * 2 - 1, dz = v[q][2] * 2 - 1; ao = 1 - .17 * ((g(x + dx, z, y + 1) ? 1 : 0) + (g(x, z + dz, y + 1) ? 1 : 0) + (g(x + dx, z + dz, y + 1) ? 1 : 0)); }
          const q2 = Math.pow(s * tono * ao, 1.6); C.push(q2, q2, q2); }); I.push(b, b + 1, b + 2, b, b + 2, b + 3); }); }
    const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); G.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); G.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); G.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); G.setIndex(I); return G; }
  async function islas(c) {
    const w = await mundo(c), J = await (await fetch(c.datos)).json(), A = new Uint8Array(await (await fetch(c.datos.replace('.json', '.bin'))).arrayBuffer()), at = await atlasIslas(), r = rnd(c.semilla || 3), V = J.n * J.n * J.h;
    const tipos = c.tipos || [...Array(J.tipos).keys()], porTipo = {}, e = c.esc || 1;
    const mete = o => { const k = o.tipo + (o.fina ? 'f' : 'l'); (porTipo[k] = porTipo[k] || []).push(o); };
    if (c.lista) c.lista.forEach(o => mete({ rot: 0, t0: -9, gris: 1e9, fuera: 1e9, oro: 1e9, fina: true, ...o }));
    else { const Rr = c.radio || 30, desc = {}, caen = {}; (c.descarta || []).forEach(d => desc[d[0] + ',' + d[1]] = d[2]); (c.caen || []).forEach(d => caen[d[0] + ',' + d[1]] = d[2]); let ult = -1;
      for (let i = -Rr; i <= Rr; i++) for (let j = -Rr; j <= Rr; j++) { const d = Math.hypot(i, j); if (d > Rr || (c.sinCentro && d < .5)) continue; let t; do t = tipos[Math.floor(r() * tipos.length)]; while (t === ult && tipos.length > 2); ult = t;
        const fija = (c.fijas || []).find(q => q[0] === i && q[1] === j); if (fija) t = fija[2];
        mete({ x: c.en[0] + i * c.paso, y: c.en[1] + (d < .5 ? 0 : (r() - .5) * (c.altR ?? 14)), z: c.en[2] + j * c.paso, tipo: t, rot: fija ? 0 : Math.floor(r() * 4), t0: c.t0 + d / (c.vel || 8) + r() * .25, gris: desc[i + ',' + j] ?? 1e9, fuera: caen[i + ',' + j] ?? 1e9, oro: fija && fija[3] !== undefined ? fija[3] : 1e9, fina: d <= (c.cerca ?? 5) }); } }
    const U = { uT: { value: 0 }, uCae: { value: c.cae ?? 60 }, uOp: { value: 1 } };
    const inj = (mat, clave) => { mat.onBeforeCompile = sh => { Object.assign(sh.uniforms, U);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 iT; attribute vec2 iF; uniform float uT, uCae; varying vec3 vEst;').replace('#include <begin_vertex>', `#include <begin_vertex>
        { float a = clamp((uT - iT.x) / .75, 0., 1.), s = 1. + 2.2 * pow(a - 1., 3.) + 1.2 * pow(a - 1., 2.); transformed *= a <= 0. ? 0. : s; transformed.y -= (1. - s) * uCae; transformed.y += sin(uT * .9 + iF.x) * .5;
          float f = max(uT - iT.z, 0.); transformed.y -= f * f * 30.; transformed *= 1. - smoothstep(1., 1.8, f); vEst = vec3(smoothstep(iT.y, iT.y + .25, uT), exp(-3. * max(uT - iT.w, 0.)) * step(iT.w, uT), step(iT.w, uT)); }`);
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vEst;').replace('#include <color_fragment>', `#include <color_fragment>
        { float l = dot(diffuseColor.rgb, vec3(.3, .55, .15)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l) * vec3(.42, .45, .55), vEst.x * .92); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l * 1.5 + .12) * vec3(1.35, .95, .25), vEst.z * ${(c.oroK ?? .55).toFixed(2)}); diffuseColor.rgb += vec3(1., .8, .3) * vEst.y * 1.2; }`); };
      mat.customProgramCacheKey = () => 'seedisla' + clave + (c.oroK ?? .55); return mat; };
    const mat = inj(new THREE.MeshLambertMaterial({ map: at.t, vertexColors: true }), 'c'), dep = inj(new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }), 'd'), G = new THREE.Group(), O = new THREE.Object3D(); api.scene.add(G);
    for (const [k, L] of Object.entries(porTipo)) { const fina = k.endsWith('f'), g = mallaIsla(A, parseInt(k) * V, J.n, J.h, fina ? 1 : 5, at), im = new THREE.InstancedMesh(g, mat, L.length), T4 = new Float32Array(L.length * 4), F2 = new Float32Array(L.length * 2);
      L.forEach((o, i) => { O.position.copy(w.p([o.x, o.y, o.z])); O.rotation.y = o.rot * Math.PI / 2; O.scale.setScalar(w.b * e * (o.esc || 1)); O.updateMatrix(); im.setMatrixAt(i, O.matrix); T4.set([o.t0, o.gris, o.fuera, o.oro], i * 4); F2.set([r() * 6.28, 0], i * 2); });
      g.setAttribute('iT', new THREE.InstancedBufferAttribute(T4, 4)); g.setAttribute('iF', new THREE.InstancedBufferAttribute(F2, 2)); im.frustumCulled = false; im.castShadow = fina; im.receiveShadow = true; im.customDepthMaterial = dep; G.add(im); }
    actualizables.push(t => { U.uT.value = t; G.visible = claves(c.op, t, 1) > .01; });
  }

  // ------------------------------------------------- HAZ de faro (textura del juego) y CAJA de selección que salta de sitio en sitio
  async function haz(c) {
    const w = await mundo(c), t = (await tex('entity/beacon_beam.png')).clone(); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.needsUpdate = true; const H = (c.alto || 200), A = c.ancho || 2, G = new THREE.Group(); t.repeat.set(1, H / A / 2);
    const m1 = new THREE.MeshBasicMaterial({ map: t, color: lin(c.color || '#ffd34d'), transparent: true, depthWrite: false, fog: false, side: THREE.DoubleSide }), m2 = new THREE.MeshBasicMaterial({ color: lin(c.color || '#ffd34d'), transparent: true, opacity: .22, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, side: THREE.DoubleSide });
    const geo = a => { const g = new THREE.CylinderGeometry(a * .7071, a * .7071, H, 4, 1, true); g.rotateY(Math.PI / 4); g.translate(0, H / 2, 0); return g; }; const a = new THREE.Mesh(geo(A), m1), b = new THREE.Mesh(geo(A * 1.9), m2); a.renderOrder = 8; b.renderOrder = 9; G.add(a, b); G.position.copy(w.p(c.en)); api.scene.add(G);
    actualizables.push(q => { const k = clamp((q - c.t0) / .5, 0, 1) * claves(c.op, q, 1); G.visible = k > .01; if (!G.visible) return; t.offset.y = -q * .9; a.rotation.y = q * .8; m1.opacity = .85 * k; m2.opacity = .24 * k; G.scale.set(w.b * k, w.b * clamp((q - c.t0) / .9, .02, 1), w.b * k); });
  }
  async function caja(c) {                                          // saltos [[t, x, y, z], …] = centro de la caja; tam [a, h, f]; grosor
    const w = await mundo(c), G = new THREE.Group(), [a, h, f] = c.tam, g = c.grosor || .5, mats = new THREE.MeshBasicMaterial({ color: lin(c.color || '#ffffff'), transparent: true, fog: false });
    const pon = (sx, sy, sz, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(sx, sy, sz), mats); m.position.set(x, y, z); G.add(m); };
    for (const y of [-h / 2, h / 2]) for (const s of [-1, 1]) { pon(a + g, g, g, 0, y, s * f / 2); pon(g, g, f + g, s * a / 2, y, 0); } for (const x of [-1, 1]) for (const z of [-1, 1]) pon(g, h, g, x * a / 2, 0, z * f / 2);
    G.scale.setScalar(w.b); api.scene.add(G); const S = c.saltos;
    if (c.ancla) anclasDef[c.ancla] = () => G.visible ? G.position.clone() : null;
    actualizables.push(t => { G.visible = t >= S[0][0] && claves(c.op, t, 1) > .02; if (!G.visible) return; let i = 0; while (i < S.length - 1 && t >= S[i + 1][0]) i++; const q = S[i], p = S[Math.max(i - 1, 0)], k = suave((t - q[0]) / Math.min(.16, (i ? q[0] - p[0] : 1) * .7));
      G.position.copy(w.p([p[1] + (q[1] - p[1]) * k, p[2] + (q[2] - p[2]) * k, p[3] + (q[3] - p[3]) * k])); const u = t - q[0]; G.scale.setScalar(w.b * (1 + .12 * Math.exp(-u * 9))); mats.opacity = claves(c.op, t, 1); mats.color.set(c.color2 && t >= c.color2[0] ? c.color2[1] : (c.color || '#ffffff')); });
  }

  // LOGO: png con alfa del juego, extruido en láminas. c: png, recorte [ancho, alto usados], en, ancho, giro, t0, t1, grosor
  async function logo(c) {
    const w = await mundo(c), t = (await tex(c.png)).clone(), im = t.image, [rw, rh] = c.recorte || [im.width, im.height]; t.repeat.set(rw / im.width, rh / im.height); t.offset.set(0, 1 - rh / im.height); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true;
    const W = c.ancho * w.b, H = W * rh / rw, G = new THREE.Group(), n = 14, e = (c.grosor || 3) * w.b, g = new THREE.PlaneGeometry(W, H), md = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: t, alphaTest: .5 });
    for (let i = 0; i < n; i++) { const f = i === n - 1, m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: t, alphaTest: .5, color: f ? 0xffffff : 0x3a3432 })); m.position.set(0, H / 2, (i / (n - 1) - .5) * e); m.castShadow = true; m.customDepthMaterial = md; G.add(m); }
    G.position.copy(w.p(c.en)); G.rotation.y = (c.giro || 0) * Math.PI / 180; api.scene.add(G); const y0 = G.position.y;
    actualizables.push(q => { const a = clamp((q - c.t0) / .5, 0, 1), k = c.t1 === undefined ? 0 : clamp((q - c.t1) / .45, 0, 1); G.visible = a > 0 && k < 1; const u = q - c.t0 - .5; G.position.y = y0 + (1 - a * a) * (c.cae || 40) * w.b + (u > 0 && u < .25 ? Math.sin(u / .25 * Math.PI) * w.b * 1.2 : 0); G.scale.setScalar(1 - k * k); });
  }
  // ------------------------------------------------- CONO DE VISIÓN: pirámide de la cámara (caras translúcidas y aristas) con la imagen
  // en su fondo. c: ojo claves [[t, x, y, z]], giro/incl/fov/dist claves [[t, v]] (convención de la cámara del atlas), png, imgOp, color, op
  async function cono(c) {
    const w = await mundo(c), G = new THREE.Group(), col = lin(c.color || '#ffe066'); api.scene.add(G); G.scale.setScalar(w.b);
    const g = new THREE.BufferGeometry(), P = new Float32Array(15); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setIndex([0, 1, 2, 0, 2, 3, 0, 3, 4, 0, 4, 1]);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: .13, depthWrite: false, side: THREE.DoubleSide, fog: false })); m.renderOrder = 6; m.frustumCulled = false; G.add(m);
    const barras = [...Array(8)].map(() => { const b = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: col, transparent: true, fog: false })); b.renderOrder = 7; G.add(b); return b; });
    let foto = null; if (c.png) { foto = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: await tex(c.png), transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false })); foto.renderOrder = 6; G.add(foto); }
    const V = (k, t) => [1, 2, 3].map(i => claves(k.map(q => [q[0], q[i]]), t, 0)), X = new THREE.Vector3(), Y = new THREE.Vector3(), Z = new THREE.Vector3(), q = [...Array(5)].map(() => new THREE.Vector3()), M4 = new THREE.Matrix4();
    actualizables.push(t => { const op = claves(c.op, t, 1); G.visible = op > .01; if (!G.visible) return; G.position.set(...w.O);
      q[0].set(...V(c.ojo, t)); const ri = claves(c.incl, t, 0) * Math.PI / 180, rg = claves(c.giro, t, 0) * Math.PI / 180, d = claves(c.dist, t, 70), h = d * Math.tan(claves(c.fov, t, 36) * Math.PI / 360);
      Z.set(Math.cos(ri) * Math.sin(rg), Math.sin(ri), Math.cos(ri) * Math.cos(rg)); X.set(0, 1, 0).cross(Z).normalize(); Y.copy(Z).cross(X);
      [[-1, 1], [1, 1], [1, -1], [-1, -1]].forEach(([a, b], i) => q[i + 1].copy(q[0]).addScaledVector(Z, -d).addScaledVector(X, a * h).addScaledVector(Y, b * h)); q.forEach((p, i) => p.toArray(P, i * 3)); g.attributes.position.needsUpdate = true; m.material.opacity = .13 * op;
      const e = c.grosor || .55, L = [[0, 1], [0, 2], [0, 3], [0, 4], [1, 2], [2, 3], [3, 4], [4, 1]]; L.forEach(([a, b], i) => { const o = barras[i]; o.position.copy(q[a]).add(q[b]).multiplyScalar(.5); o.scale.set(e, e, q[a].distanceTo(q[b])); o.up.set(0, 1, 0); const wq = q[b].clone().multiplyScalar(w.b).add(G.position); o.lookAt(wq); o.material.opacity = op; });
      if (foto) { foto.position.copy(q[0]).addScaledVector(Z, -d + .3); M4.makeBasis(X, Y, Z); foto.quaternion.setFromRotationMatrix(M4); foto.scale.set(2 * h, 2 * h, 1); foto.material.opacity = op * claves(c.imgOp, t, .7); } });
  }
  // ------------------------------------------------- HILERA: bloques sueltos que caen a su sitio. c: puntos [[x, y, z, t], …], bloque, tam, brillo, t1 (se van), cae, color
  async function hilera(c) {
    const w = await mundo(c), t0 = await tex((c.pa ? 'pa:' : '') + 'block/' + (c.bloque || 'gold_block') + '.png'), n = c.puntos.length, im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ map: t0, color: lin(c.color || '#ffffff'), emissive: lin(c.brillo ? '#ffffff' : '#000000'), emissiveMap: c.brillo ? t0 : null, emissiveIntensity: c.brillo || 0 }), n), O = new THREE.Object3D();
    im.castShadow = im.receiveShadow = true; im.frustumCulled = false; api.scene.add(im); const T0 = Math.min(...c.puntos.map(p => p[3])), tam = (c.tam || 1) * w.b;
    actualizables.push(t => { im.visible = t >= T0 && (c.t1 === undefined || t < c.t1 + 1.6); if (!im.visible) return; c.puntos.forEach((p, i) => { const a = clamp((t - p[3]) / .32, 0, 1); O.position.copy(w.p([p[0], p[1] + (1 - a * a) * (c.cae ?? 9), p[2]])); let s = a > 0 ? Math.min(1, a * 3) : 1e-4; if (c.t1 !== undefined) s *= 1 - clamp((t - c.t1 - i / n * .8) / .4, 0, .9999); if (c.revuelto) { const u = Math.max(0, t - p[3]); O.position.y += Math.sin(u * 2.3 + i) * .7 * w.b; O.position.x += Math.sin(u * 1.7 + i * 2.1) * 1.1 * w.b; O.rotation.set(u * (1.5 + i % 3), u * (2.2 - i % 4 * .6), i); }
      if (c.late) s *= 1 + .09 * Math.sin((t - p[3]) * 9); O.scale.setScalar(Math.max(tam * s, 1e-5)); O.updateMatrix(); im.setMatrixAt(i, O.matrix); }); im.instanceMatrix.needsUpdate = true; if (c.late) im.material.emissiveIntensity = (c.brillo || .5) * (.75 + .35 * Math.sin(t * 9)); });
  }
  // ------------------------------------------------- ONDA de alarma: anillos CUADRADOS de bloques que recorren el suelo saltando. c: centro [x, z],
  // pulsos [t, …], vel (bloques/s), hasta (radio), bloque, brillo
  async function onda(c) {
    const w = await mundo(c), t0 = await tex('block/' + (c.bloque || 'redstone_block') + '.png'), N = w.J.n, A = w.J.alturas, R = c.hasta || 60, M = c.pulsos.length * 8 * (R + 2);
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ map: t0, emissive: 0xffffff, emissiveMap: t0, emissiveIntensity: c.brillo ?? .9 }), M), O = new THREE.Object3D(); im.frustumCulled = false; im.castShadow = true; api.scene.add(im);
    actualizables.push(t => { let k = 0; for (const p of c.pulsos) { const r = (t - p) * (c.vel || 40); if (r < 1 || r > R) continue; const q = Math.floor(r), f = r - q, d = 1 - Math.pow(r / R, 3);
        for (let i = -q; i < q; i++) for (const [a, b] of [[i, -q], [q, i], [-i, q], [-q, -i]]) { const x = c.centro[0] + a, z = c.centro[1] + b; if (x < 1 || z < 1 || x >= N - 1 || z >= N - 1 || k >= M) continue; const y = Math.max(A[z * N + x], c.piso ?? 15);
          O.position.copy(w.p([x + .5, y + .2 + 1.6 * Math.sin(f * Math.PI) * d, z + .5])); O.scale.setScalar(w.b * (.35 + .6 * d)); O.updateMatrix(); im.setMatrixAt(k++, O.matrix); } }
      im.count = k; im.visible = k > 0; im.instanceMatrix.needsUpdate = true; });
  }
  // ------------------------------------------------- LÁMINA: una imagen colgada delante de la cámara clavada (misma pose que icono_cubos). c: png, ojo, giro, incl,
  // dist, medio, op claves, sube claves (en alturas de imagen), marco (color)
  async function lamina(c) {
    const w = await mundo(c), t = await tex(c.png), H = 2 * c.dist * c.medio, A = H * t.image.width / t.image.height, ri = c.incl * Math.PI / 180, rg = c.giro * Math.PI / 180, at = new THREE.Vector3(Math.cos(ri) * Math.sin(rg), Math.sin(ri), Math.cos(ri) * Math.cos(rg));
    const G = new THREE.Group(), p0 = w.p(c.ojo).addScaledVector(at, -c.dist * w.b); G.position.copy(p0); G.lookAt(w.p(c.ojo)); G.scale.setScalar(w.b); api.scene.add(G); const up = new THREE.Vector3(0, 1, 0).applyQuaternion(G.quaternion);
    const m = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, fog: false, toneMapped: false }), f = new THREE.Mesh(new THREE.PlaneGeometry(A, H), m); f.renderOrder = 20; G.add(f); const mm = new THREE.MeshBasicMaterial({ color: lin(c.marco || '#ffffff'), transparent: true, fog: false }), g = H * .012;
    for (const [x, y, a, b] of [[0, H / 2, A + g, g], [0, -H / 2, A + g, g], [A / 2, 0, g, H + g], [-A / 2, 0, g, H + g]]) { const q = new THREE.Mesh(new THREE.PlaneGeometry(a, b), mm); q.position.set(x, y, .01); q.renderOrder = 21; G.add(q); }
    if (c.ancla) anclasDef[c.ancla] = () => G.visible ? G.position.clone() : null;
    actualizables.push(q => { const o = claves(c.op, q, 1); G.visible = o > .01; m.opacity = o; mm.opacity = Math.min(1, o * 1.4 + claves(c.bordeOp, q, 0)); G.position.copy(p0).addScaledVector(up, claves(c.sube, q, 0) * H * w.b); });
  }
  // ------------------------------------------------- NUBE QUE DELATA: una nube del juego que se desliza sobre una regla y baja una plomada al suelo.
  // c: en [x, y, z] (inicio), vel (bloques/s), largo (regla), t0, tl (cae la plomada), suelo (y)
  async function nubeRegla(c) {
    const w = await mundo(c), G = new THREE.Group(), N = new THREE.Group(); G.position.copy(w.p([0, 0, 0])); G.scale.setScalar(w.b); api.scene.add(G); G.add(N); const [x, y, z] = c.en;
    for (const [i, j] of [[0, 0], [1, 0], [2, 0], [1, 1], [2, 1], [3, 1], [2, -1]]) { const m = new THREE.Mesh(new THREE.BoxGeometry(12, 4, 12), [.93, .93, 1.12, .8, .97, .97].map(k => new THREE.MeshBasicMaterial({ color: new THREE.Color(k, k, k * 1.01), fog: false }))); m.position.set((i - 1.5) * 12, 0, j * 12); N.add(m); }
    const L = c.largo, marcas = []; for (let i = 0; i <= L; i++) { const g = i % 10 === 0, m = new THREE.Mesh(new THREE.BoxGeometry(i < L ? 1 : .4, g ? 1.6 : 1, g ? 4.5 : 2), new THREE.MeshLambertMaterial({ color: lin(g ? '#ffd34d' : i % 2 ? '#20242c' : '#f4f4f4') })); m.position.set(x + i, y - 6, z + 19); G.add(m); marcas.push(m); }
    const pl = new THREE.Mesh(new THREE.BoxGeometry(.5, 1, .5), new THREE.MeshBasicMaterial({ color: lin('#ffd34d'), fog: false })), oro = new THREE.Mesh(new THREE.BoxGeometry(2, 2, 2), new THREE.MeshLambertMaterial({ map: await tex('block/gold_block.png'), emissive: 0x7a5a10 })); G.add(pl, oro); oro.castShadow = true;
    if (c.ancla) anclasDef[c.ancla] = () => N.getWorldPosition(new THREE.Vector3());
    actualizables.push(t => { const op = claves(c.op, t, 1); G.visible = op > .01 && t >= c.t0 - .4; const X = x + Math.max(0, t - c.t0) * c.vel; N.position.set(X + 18, y, z); N.scale.setScalar(rebote(clamp((t - c.t0 + .4) / .45, 0, 1)) || 1e-4); marcas.forEach((m, i) => m.scale.setScalar(clamp((t - c.t0 - i * .012) / .2, .001, 1)));
      const k = clamp((t - c.tl) / .35, 0, 1), h = (y - 6 - c.suelo) * k; pl.visible = oro.visible = k > 0; pl.scale.y = Math.max(h, .01); pl.position.set(X, y - 6 - h / 2, z + 19); oro.position.set(X, y - 6 - h + 1, z + 19); });
  }
  // ------------------------------------------------- NÚMEROS: cifras que salen de las hojas y luego se forman en la semilla. c: centro, radio, n, t0, tj (se juntan), en, texto, tam, color
  async function numeros(c) {
    const w = await mundo(c), f = await letra(), r = rnd(c.semilla || 4), T = [...'0123456789-'].map(ch => lienzo(36, 42, g => { for (const [i, j] of [[-4, 0], [4, 0], [0, -4], [0, 4], [-4, -4], [4, -4], [-4, 4], [4, 4]]) f.pinta(g, ch, 6 + i, 5 + j, '#000000', 4); f.pinta(g, ch, 6, 5, '#ffffff', 4); })), S = [], tx = [...c.texto], n = Math.max(c.n || 60, tx.length);
    for (let i = 0; i < n; i++) { const fin = i < tx.length ? tx[i] : '' + Math.floor(r() * 10), a = r() * 6.28, h = r() * 2 - 1, q = Math.sqrt(1 - h * h), m = new THREE.Sprite(new THREE.SpriteMaterial({ map: T['0123456789-'.indexOf(fin)], transparent: true, depthWrite: false, fog: false })); m.renderOrder = 15; api.scene.add(m);
      S.push({ m, i, fin, de: [c.centro[0] + Math.cos(a) * q * c.radio, c.centro[1] + h * c.radio * .8, c.centro[2] + Math.sin(a) * q * c.radio], v: [Math.cos(a) * q * 2.2, 1 + r() * 2.2, Math.sin(a) * q * 2.2], t: c.t0 + r() * (c.reparte || 1.6), f: r() * 6 }); }
    const A = new THREE.Vector3(), B = new THREE.Vector3(), tam = c.tam || 1.6;
    actualizables.push(t => { for (const s of S) { const u = t - s.t; s.m.visible = u > 0; if (u <= 0) continue; const util = s.i < tx.length, k = suave(clamp((t - c.tj - (util ? s.i * .035 : 0)) / (util ? .8 : .45), 0, 1)), e = 1 - Math.exp(-u * 1.1); s.m.material.depthTest = !(util && k > .3); s.m.renderOrder = util ? 16 : 15;
        A.copy(w.p([s.de[0] + s.v[0] * e * 2, s.de[1] + s.v[1] * e * 2 + Math.sin(t * 2 + s.f) * .25, s.de[2] + s.v[2] * e * 2])); if (util) { B.copy(w.p([c.en[0] + (s.i - (tx.length - 1) / 2) * tam * 1.02, c.en[1], c.en[2]])); A.lerp(B, k); }
        s.m.position.copy(A); const g = Math.min(1, u * 4) * (util ? 1 : 1 - k) * tam * w.b * (util ? .75 + .55 * k : .75); s.m.scale.set(g * 1.12, g * 1.12 * 42 / 36, 1); s.m.material.color.set(util && k > .5 ? '#ffd34d' : (c.color || '#ffffff')); s.m.material.opacity = claves(c.op, t, 1); } });
  }
  // ------------------------------------------------- CUADRO GRANDE del juego con canto; se deshace texel a texel. c: png, en (centro), lado [a, h], disuelve [t0, t1], vuelve [t0, t1]
  async function cuadroGrande(c) {
    const w = await mundo(c), t = await tex(c.png), U = { uK: { value: 0 }, uN: { value: t.image.width } }, m = new THREE.MeshLambertMaterial({ map: t });
    m.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uK, uN; float hz(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }').replace('#include <map_fragment>', '#include <map_fragment>\n vec2 tq = floor(vMapUv * uN); if (hz(tq) * .8 + .2 * length(tq / uN - .5) < uK) discard;'); };
    const p = new THREE.Mesh(new THREE.BoxGeometry(c.lado[0], c.lado[1], .12), [0, 0, 0, 0, 1, 0].map(k => k ? m : new THREE.MeshLambertMaterial({ map: null, color: lin('#3b2a17') }))); const canto = p.material; p.castShadow = true; p.scale.setScalar(w.b); p.position.copy(w.p(c.en)); api.scene.add(p); if (c.ancla) anclasDef[c.ancla] = () => p.position.clone();
    actualizables.push(q => { let k = c.aparece && q < c.aparece[1] ? 1 - clamp((q - c.aparece[0]) / (c.aparece[1] - c.aparece[0]), 0, 1) : c.disuelve ? clamp((q - c.disuelve[0]) / (c.disuelve[1] - c.disuelve[0]), 0, 1) : 0; if (c.regresa) k *= 1 - clamp((q - c.regresa[0]) / (c.regresa[1] - c.regresa[0]), 0, 1); U.uK.value = k * 1.01; canto.forEach(o => { if (o !== m) o.visible = k < .02; }); p.visible = k < 1; });
  }
  // LUNA cuadrada clavada en el cielo. c: dir [x, y, z], tam, op
  async function luna(c) { const L = lienzo(16, 16, g => { g.fillStyle = '#dfeaf5'; g.fillRect(0, 0, 16, 16); g.fillStyle = '#b4c8dc'; for (const q of [[2, 3, 4, 3], [9, 2, 3, 2], [7, 8, 5, 4], [2, 11, 3, 2], [12, 12, 2, 2]]) g.fillRect(...q); }), H = lienzo(64, 64, g => { const d = g.createRadialGradient(32, 32, 6, 32, 32, 32); d.addColorStop(0, 'rgba(120,170,255,.55)'); d.addColorStop(1, 'rgba(120,170,255,0)'); g.fillStyle = d; g.fillRect(0, 0, 64, 64); });
    const mk = (t, e, o) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(e, e), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, fog: false, toneMapped: false })); m.renderOrder = o; m.frustumCulled = false; api.scene.add(m); return m; }, h = mk(H, (c.tam || 60) * 4, -94), m = mk(L, c.tam || 60, -93), d = new THREE.Vector3(...c.dir).normalize();
    api.posCamara.push(t => { const o = claves(c.op, t, 1); for (const [q, r] of [[h, 690], [m, 680]]) { q.visible = o > .01; q.material.opacity = o; q.position.copy(api.camera.position).addScaledVector(d, r); q.lookAt(api.camera.position); } }); }
  const inst = (n, mat, geo) => { const m = new THREE.InstancedMesh(geo || new THREE.BoxGeometry(1, 1, 1), mat, n); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; api.scene.add(m); return m; };
  const O3 = new THREE.Object3D();
  // ------------------------------------------------- FOCOS de cobre que se oxidan: 4 texturas por foco. c: puntos [[x, y, z, etapa final 0-3], …], t0, paso (s por etapa), encendidos
  async function focos(c) {
    const w = await mundo(c), T = await Promise.all(['', 'exposed_', 'weathered_', 'oxidized_'].map(k => tex('block/' + k + 'copper_bulb_lit.png'))), M = T.map(t => inst(c.puntos.length, new THREE.MeshLambertMaterial({ map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: .55 })));
    actualizables.push(t => { const vis = c.t1 === undefined || t < c.t1; M.forEach(m => m.visible = vis); if (!vis) return; c.puntos.forEach((p, i) => { const e = Math.min(p[3], Math.max(0, Math.floor((t - c.t0 - (i * 7 % 11) * .05) / c.paso))), u = t - c.t0 - (i * 7 % 11) * .05 - e * c.paso, g = 1 + (e > 0 && u < .3 ? .22 * Math.sin(u / .3 * Math.PI) : 0);
      M.forEach((m, k) => { O3.rotation.set(0, 0, 0); O3.position.copy(w.p([p[0], p[1], p[2]])); O3.scale.setScalar(t > (c.de ?? -1) && k === e ? w.b * 1.02 * g : 1e-5); O3.updateMatrix(); m.setMatrixAt(i, O3.matrix); }); }); M.forEach(m => m.instanceMatrix.needsUpdate = true); });
  }
  // ------------------------------------------------- PLANOS: n maquetas de cámaras (pasillo y cuartos) en una rejilla; una se vuelve de oro. c: en, n, cols, paso, t0, tb, buena
  async function planos(c) {
    const w = await mundo(c), r = rnd(c.semilla || 8), P = [], n = c.n || 26, cols = c.cols || 9, N = 11;
    for (let q = 0; q < n; q++) { const V = new Set(), pon = (x, z) => x >= 0 && z >= 0 && x < N && z < N && V.add(x + ',' + z); let x = 5, z = 5; for (let k = 0; k < 4; k++) { const d = [[1, 0], [0, 1], [-1, 0], [0, -1]][Math.floor(r() * 4)], l = 2 + Math.floor(r() * 3); for (let i = 0; i < l; i++) { x = clamp(x + d[0], 1, 9); z = clamp(z + d[1], 1, 9); pon(x, z); }
        const a = 1 + Math.floor(r() * 2), b = 1 + Math.floor(r() * 2); for (let i = -a; i <= a; i++) for (let j = -b; j <= b; j++) pon(x + i, z + j); }
      const f = Math.floor(q / cols), cf = Math.min(cols, n - f * cols), X = c.en[0] + (q % cols - (cf - 1) / 2) * c.paso, Z = c.en[2] + (f - (Math.ceil(n / cols) - 1) / 2) * c.paso;
      for (const k of V) { const [a, b] = k.split(',').map(Number), borde = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([i, j]) => !V.has((a + i) + ',' + (b + j))); P.push({ q, x: X + a - 5, z: Z + b - 5, h: borde ? 2.4 : .6, t: c.t0 + q * .045 + r() * .15 }); } }
    const A = inst(P.length, new THREE.MeshLambertMaterial({ map: await tex('block/tuff_bricks.png') })), g = await tex('block/gold_block.png'), B = inst(P.length, new THREE.MeshLambertMaterial({ map: g, emissive: 0xffffff, emissiveMap: g, emissiveIntensity: .5 })), buena = c.buena ?? 14; const col = new THREE.Color();
    if (c.ancla) anclasDef[c.ancla] = () => { const p = P.find(o => o.q === buena); return w.p([p.x, 5, p.z]); };
    actualizables.push(t => { const kb = clamp((t - c.tb) / .4, 0, 1); A.visible = B.visible = t > c.t0; P.forEach((p, i) => { const a = suave(clamp((t - p.t) / .4, 0, 1)), oro = p.q === buena && kb > 0, H = p.h * a * (oro ? 1 + .6 * kb : 1) + 1e-4; O3.rotation.set(0, 0, 0); O3.position.copy(w.p([p.x, c.en[1] + H / 2 + (oro ? kb * 4 : 0), p.z]));
        O3.scale.set(w.b, w.b * H, w.b); O3.updateMatrix(); B.setMatrixAt(i, oro ? O3.matrix : new THREE.Matrix4().makeScale(0, 0, 0)); if (oro) O3.scale.setScalar(1e-6); O3.updateMatrix(); A.setMatrixAt(i, O3.matrix); const v = 1 - .62 * kb; A.setColorAt(i, col.setRGB(v, v, v)); }); A.instanceMatrix.needsUpdate = B.instanceMatrix.needsUpdate = true; if (A.instanceColor) A.instanceColor.needsUpdate = true; });
  }
  // ------------------------------------------------- FILA DE MAPAS: n mapas de 1 km puestos uno tras otro hasta el horizonte. c: en, dir [x, z], n, lado, t0, dur, cama (bloque al final)
  async function filaMapas(c) {
    const w = await mundo(c), t = await tex('map/map_background.png'), n = c.n || 320, L = c.lado || 14, m = inst(n, new THREE.MeshLambertMaterial({ map: t, side: THREE.DoubleSide }), new THREE.BoxGeometry(1, .06, 1)), m2 = inst(Math.floor(n / 10), new THREE.MeshLambertMaterial({ map: await tex('block/gold_block.png'), emissive: 0x6a4a08 })), [dx, dz] = c.dir, g = Math.hypot(dx, dz), an = Math.atan2(dx, dz);
    const pos = i => [c.en[0] + dx / g * i * L * 1.04, c.en[1], c.en[2] + dz / g * i * L * 1.04];
    actualizables.push(q => { const f = clamp((q - c.t0) / c.dur, 0, 1), hasta = Math.pow(f, 2.2) * n; m.visible = m2.visible = q > c.t0; for (let i = 0; i < n; i++) { const a = clamp(hasta - i + 1, 0, 1); O3.position.copy(w.p(pos(i))); O3.position.y += (1 - a) * 9 * w.b; O3.rotation.set((1 - a) * 1.4, an, 0, 'YXZ'); O3.scale.setScalar(a > 0 ? L * w.b * (.3 + .7 * a) : 1e-5); O3.updateMatrix(); m.setMatrixAt(i, O3.matrix);
        if (i % 10 === 9) { const k = (i - 9) / 10; if (k < m2.count) { O3.rotation.set(0, an, 0); O3.position.copy(w.p(pos(i))); const p = L * .62; O3.position.x += Math.cos(an) * p * w.b; O3.position.z -= Math.sin(an) * p * w.b; O3.position.y += 1.2 * w.b; O3.scale.setScalar(a > 0 ? 2.4 * w.b : 1e-5); O3.updateMatrix(); m2.setMatrixAt(k, O3.matrix); } } } m.instanceMatrix.needsUpdate = m2.instanceMatrix.needsUpdate = true; });
  }
  // ------------------------------------------------- MENÚ DE TIERRA: el fondo viejo del menú (tierra oscura) con sus botones; se derrumba. c: en (centro abajo), cols, filas, giro, t0, tc
  async function menuTierra(c) {
    const w = await mundo(c), f = await letra(), r = rnd(4), C = c.cols || 24, F = c.filas || 13, m = inst(C * F, new THREE.MeshLambertMaterial({ map: await tex('block/dirt.png'), color: 0x6a6a6a })), G = new THREE.Group(); G.position.copy(w.p(c.en)); G.rotation.y = (c.giro || 0) * Math.PI / 180; G.scale.setScalar(w.b); api.scene.add(G); G.add(m);
    const R = [...Array(C * F)].map(() => [r(), r(), r()]); const bot = ['Singleplayer', 'Multiplayer', 'Mods and Texture Packs'].map((s, i) => { const t = lienzo(200 * 4, 20 * 4, g => { g.scale(4, 4); g.fillStyle = '#000'; g.fillRect(0, 0, 200, 20); g.fillStyle = '#6f6f6f'; g.fillRect(1, 1, 198, 18); g.fillStyle = '#a9a9a9'; g.fillRect(1, 1, 198, 1); g.fillRect(1, 1, 1, 18); g.fillStyle = '#474747'; g.fillRect(1, 17, 198, 2); f.pinta(g, s, 100 - f.ancho(s) / 2, 6, '#e0e0e0'); });
      const b = new THREE.Mesh(new THREE.BoxGeometry(13, 1.3, .5), [0, 0, 0, 0, 1, 0].map(k => new THREE.MeshLambertMaterial(k ? { map: t } : { color: 0x333333 }))); b.castShadow = true; b.position.set(0, F * .5 - i * 1.7 - .3, .8); b.userData.y = b.position.y; G.add(b); return b; });
    const t2 = (await tex('gui/title/minecraft.png')).clone(); t2.repeat.set(1, 176 / 256); t2.offset.set(0, 80 / 256); t2.needsUpdate = true; const lg = new THREE.Mesh(new THREE.PlaneGeometry(15, 15 * 176 / 1024), new THREE.MeshBasicMaterial({ map: t2, alphaTest: .5 })); lg.position.set(0, F * .7, .9); lg.userData.y = lg.position.y; G.add(lg); bot.push(lg);
    actualizables.push(t => { const a = clamp((t - c.t0) / .5, 0, 1); G.visible = a > 0 && t < c.tc + 2.2; if (!G.visible) return; for (let j = 0; j < F; j++) for (let i = 0; i < C; i++) { const q = j * C + i, R0 = R[q], e = clamp((t - c.t0 - (i + j) * .012) / .25, 0, 1), u = Math.max(0, t - c.tc - (F - j) * .02 - Math.abs(i - C / 2) * .03 - R0[0] * .15);
        O3.position.set(i - C / 2 + .5 + (R0[1] - .5) * 9 * u, j + .5 - 16 * u * u + 3 * u, u * (2 + 11 * R0[2])); O3.rotation.set(u * 5 * R0[0], u * 4 * R0[1], u * 5 * R0[2]); O3.scale.setScalar(Math.max(e * (1 - clamp((u - .9) / .5, 0, 1)), 1e-4)); O3.updateMatrix(); m.setMatrixAt(q, O3.matrix); } m.instanceMatrix.needsUpdate = true;
      bot.forEach((b, i) => { const u = Math.max(0, t - c.tc - .1 - i * .06); b.position.y = b.userData.y - 14 * u * u; b.position.z = .8 + u * 9; b.rotation.x = u * 2.2; b.scale.setScalar(Math.max(suave(clamp((t - c.t0 - .25 - i * .08) / .25, 0, 1)) * (1 - clamp((u - .8) / .4, 0, 1)), 1e-4)); }); });
  }
  // ------------------------------------------------- HOJA DE LUZ vertical que barre el mundo por un eje y se clava. c: eje 'z'|'x', pos claves, largo, alto, centro, color, op
  async function hojaLuz(c) {
    const w = await mundo(c), z = c.eje !== 'x', G = new THREE.Group(), col = lin(c.color || '#7fd4ff'), mk = (o, a) => new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: o, depthWrite: false, side: THREE.DoubleSide, fog: false, blending: a ? THREE.AdditiveBlending : THREE.NormalBlending }), p = new THREE.Mesh(new THREE.PlaneGeometry(c.largo, c.alto), mk(.24)), b = [[c.largo, .5, c.alto / 2], [c.largo, .5, -c.alto / 2]].map(([a, h, y]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(a, h, .5), mk(.95)); m.position.y = y; return m; }); for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(.5, c.alto, .5), mk(.95)); m.position.x = s * c.largo / 2; b.push(m); }
    p.renderOrder = 7; G.add(p, ...b); if (!z) G.rotation.y = Math.PI / 2; G.scale.setScalar(w.b); api.scene.add(G); if (c.ancla) anclasDef[c.ancla] = () => G.position.clone();
    actualizables.push(t => { const o = claves(c.op, t, 1), q = claves(c.pos, t, 0); G.visible = o > .01; G.position.copy(w.p(z ? [c.centro[0], c.centro[1], q] : [q, c.centro[1], c.centro[2]])); p.material.opacity = .24 * o; b.forEach(m => m.material.opacity = .95 * o); });
  }
  // ------------------------------------------------- BIOMAS: losetas de color sobre el terreno (mapa real de biomas). c: datos (json {n, paso, col: [...], id: [...]}), centro, t0, vel, op, alto
  async function biomas(c) {
    const w = await mundo(c), J = await (await fetch(c.datos)).json(), N = w.J.n, A = w.J.alturas, P = []; for (let j = 0; j < J.n; j++) for (let i = 0; i < J.n; i++) { const id = J.id[j * J.n + i]; if (id < 0) continue; const x = (i + .5) * J.paso, z = (j + .5) * J.paso, y = Math.max(15, A[Math.floor(z) * N + Math.floor(x)]); P.push([x, y, z, id, Math.hypot(x - c.centro[0], z - c.centro[1])]); }
    const mt = new THREE.MeshLambertMaterial({ transparent: true, emissive: 0x222222 }), m = inst(P.length, mt), K = J.col.map(lin); P.forEach((p, i) => m.setColorAt(i, K[p[3]])); m.castShadow = false;
    actualizables.push(t => { const o = claves(c.op, t, 1); m.visible = t > c.t0 && o > .01; if (!m.visible) return; mt.opacity = .82 * o; P.forEach((p, i) => { const u = t - c.t0 - p[4] / c.vel, a = clamp(u / .3, 0, 1); O3.rotation.set(0, 0, 0); O3.position.copy(w.p([p[0], p[1] + .35 + (u > 0 && u < .45 ? Math.sin(u / .45 * Math.PI) * 3 : 0), p[2]])); O3.scale.set(J.paso * w.b * .94 * Math.max(a, 1e-4), .5 * w.b, J.paso * w.b * .94 * Math.max(a, 1e-4)); O3.updateMatrix(); m.setMatrixAt(i, O3.matrix); }); m.instanceMatrix.needsUpdate = true; });
  }
  // ------------------------------------------------- PANTALLAS: cols × filas computadoras (21 × 11 = 231) que se suman; al final entre todas enseñan una imagen y la cifra.
  // c: en (centro abajo), cols, filas, lado, t0 (la primera), tn (entran las demás), dur, tv (forman la imagen), imagen, texto, op
  async function pantallas(c) {
    const w = await mundo(c), f = await letra(), C = c.cols, F = c.filas, n = C * F, L = c.lado || 5, W = 1680, H = Math.round(W * F / C), im = (await tex(c.imagen)).image;
    const T = lienzo(W, H, g => { g.imageSmoothingEnabled = true; const k = Math.max(W / im.width, H / im.height); g.drawImage(im, (W - im.width * k) / 2, (H - im.height * k) / 2, im.width * k, im.height * k); const cw = W / C, ch = H / F, e = 8, i0 = Math.floor((C - c.texto.length) / 2); g.fillStyle = 'rgba(6,10,20,.86)'; g.fillRect(0, (F >> 1) * ch, W, ch); [...c.texto].forEach((q, i) => f.pinta(g, q, (i0 + i + .5) * cw - 2.5 * e, (F >> 1) * ch + ch / 2 - 3.5 * e, '#ffd34d', e)); });
    const T1 = lienzo(64, 64, g => { g.fillStyle = '#07140a'; g.fillRect(0, 0, 64, 64); const r = rnd(3); for (let y = 4; y < 60; y += 6) for (let x = 4; x < 58; x += 4) if (r() < .62) { g.fillStyle = r() < .12 ? '#d8ffd0' : '#3ddc4a'; g.fillRect(x, y, 3, 4); } }); T1.wrapS = T1.wrapT = THREE.RepeatWrapping;
    const U = { uT: { value: 0 }, uV: { value: c.tv }, uI: { value: T }, uC: { value: T1 }, uG: { value: new THREE.Vector2(C, F) }, uO: { value: 1 } }, cuerpo = inst(n, new THREE.MeshLambertMaterial({ map: await tex('block/iron_block.png'), color: 0x8a8f98 }));
    const pg = new THREE.PlaneGeometry(1, 1), iq = new THREE.InstancedBufferAttribute(new Float32Array(n * 3), 3), tv = inst(n, new THREE.ShaderMaterial({ uniforms: U, vertexShader: 'attribute vec3 iQ; varying vec2 vU; varying vec3 vQ; void main(){ vU = uv; vQ = iQ; gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.); }',
      fragmentShader: `uniform float uT, uV; uniform sampler2D uI, uC; uniform vec2 uG; varying vec2 vU; varying vec3 vQ; void main(){ vec3 a = texture2D(uC, vec2(vU.x, vU.y - floor(uT * 9. + vQ.z * 40.) * .09375 + vQ.z)).rgb; vec3 b = texture2D(uI, (vQ.xy + vU) / uG).rgb * 1.15; float k = smoothstep(uV + vQ.z * .5, uV + .12 + vQ.z * .5, uT); float s = uT - uV - vQ.z * .5; vec3 q = mix(a, b, k) + vec3(.8) * exp(-9. * max(s, 0.)) * step(0., s); gl_FragColor = vec4(q, 1.); }` }), pg); pg.setAttribute('iQ', iq); tv.castShadow = false;
    const r = rnd(6), cen = (F >> 1) * C + (C >> 1), orden = [...Array(n).keys()].filter(i => i !== cen).map(i => [i, Math.hypot(i % C - (C >> 1), ((i / C) | 0) - (F >> 1)) + r() * 1.4]).sort((a, b) => a[1] - b[1]), t0 = new Float32Array(n); t0[cen] = c.t0; orden.forEach(([i], k) => t0[i] = c.tn + c.dur * Math.pow((k + 1) / n, .6)); for (let i = 0; i < n; i++) iq.setXYZ(i, i % C, (i / C) | 0, r());
    if (c.ancla) anclasDef[c.ancla] = () => w.p([c.en[0], c.en[1] + F * L / 2, c.en[2]]);
    actualizables.push(t => { U.uT.value = t; const fin = c.t1 === undefined ? 0 : clamp((t - c.t1) / .7, 0, 1); cuerpo.visible = tv.visible = t > c.t0 && fin < 1; if (!cuerpo.visible) return; for (let i = 0; i < n; i++) { const u = t - t0[i], a = u <= 0 ? 1e-5 : rebote(clamp(u / .4, 0, 1)), x = c.en[0] + (i % C - (C - 1) / 2) * L, y = c.en[1] + (((i / C) | 0) + .5) * L - fin * fin * 90 * (1 + .3 * ((i * 7) % 5) / 5); O3.rotation.set(0, 0, 0); O3.scale.set(L * .96 * w.b * a, L * .96 * w.b * a, L * .5 * w.b * a); O3.position.copy(w.p([x, y, c.en[2] + (1 - Math.min(1, a)) * 20])); O3.updateMatrix(); cuerpo.setMatrixAt(i, O3.matrix);
        O3.position.z += (L * .25 + .06) * w.b * a; O3.scale.set(L * .84 * w.b * a, L * .84 * w.b * a, 1); O3.updateMatrix(); tv.setMatrixAt(i, O3.matrix); } cuerpo.instanceMatrix.needsUpdate = tv.instanceMatrix.needsUpdate = true; });
  }
  // ------------------------------------------------- CUBO DEL PANORAMA: seis fotos de 90° (caras 0-3 = N E S O, 4 arriba, 5 abajo) que cuelgan armadas como cubo y se abren en cruz.
  // c: caras [6 png], en, lado, t0, ta (se abre), gira claves (rad), t1 (se van)
  async function cuboPano(c) {
    const w = await mundo(c), T = await Promise.all(c.caras.map(tex)), G = new THREE.Group(), L = c.lado, mk = t => { const u = t.clone(); u.minFilter = u.magFilter = THREE.LinearFilter; if (t.image.width > t.image.height * 1.2) { const q = t.image.height / t.image.width; u.repeat.set(q, 1); u.offset.set((1 - q) / 2, 0); } u.needsUpdate = true; return new THREE.Mesh(new THREE.BoxGeometry(L, L, .5), [0, 0, 0, 0, 1, 1].map(k => k ? new THREE.MeshBasicMaterial({ map: u, fog: false, toneMapped: false }) : new THREE.MeshLambertMaterial({ color: 0x2a2a2e }))); }; api.scene.add(G); G.position.copy(w.p(c.en)); G.scale.setScalar(w.b);
    // bisagras: la cara 0 (N) es la base; E, S, O cuelgan en cadena a su derecha/izquierda; arriba y abajo de la N
    const nodo = (padre, x, y) => { const g = new THREE.Group(); g.position.set(x, y, 0); padre.add(g); return g; }, F = T.map(mk), b0 = new THREE.Group(); G.add(b0); b0.add(F[0]);
    const E = nodo(b0, L / 2, 0); F[1].position.x = L / 2; E.add(F[1]); const S = nodo(E, L, 0); F[2].position.x = L / 2; S.add(F[2]); const Oe = nodo(b0, -L / 2, 0); F[3].position.x = -L / 2; Oe.add(F[3]); const U = nodo(b0, 0, L / 2); F[4].position.y = L / 2; U.add(F[4]); const D = nodo(b0, 0, -L / 2); F[5].position.y = -L / 2; D.add(F[5]); F.forEach(m => m.castShadow = true);
    if (c.ancla) anclasDef[c.ancla] = () => G.position.clone();
    actualizables.push(t => { const a = suave(clamp((t - c.t0) / .5, 0, 1)), k = suave(clamp((t - c.ta) / 1.1, 0, 1)), z = c.t1 === undefined ? 0 : clamp((t - c.t1) / .6, 0, 1); G.visible = a > 0 && z < 1; if (!G.visible) return; const h = Math.PI / 2 * (1 - k); E.rotation.y = h; S.rotation.y = h; Oe.rotation.y = -h; U.rotation.x = -h; D.rotation.x = h; b0.position.set(-L / 2 * k * .9, 0, L / 2 * (1 - k)); G.rotation.y = claves(c.gira, t, 0) * (1 - k); G.scale.setScalar(w.b * Math.max(a, 1e-4)); G.position.copy(w.p(c.en)); G.position.y += z * z * 80 * w.b; });
  }
  // ------------------------------------------------- ARCHIVOS: las texturas del juego como losetas de pie en filas (los archivos del .jar); entre ellas se cuela una nueva.
  // c: pngs [...], en, cols, filas, paso, t0, tn (llega la nueva), nueva {png, i, j}, ts (la nueva sube y crece), sube, crece, t1
  async function archivos(c) {
    const w = await mundo(c), r = rnd(c.semilla || 4), T = await Promise.all(c.pngs.map(p => tex(p))), n = c.cols * c.filas, G = [], cnt = T.map(() => 0), P = [];
    for (let q = 0; q < n; q++) { const i = q % c.cols, j = (q / c.cols) | 0; if (i === c.nueva.i && j === c.nueva.j) continue; const k = (q * 7 + j * 3) % T.length; P.push({ i, j, k, n: cnt[k]++, r: r() }); }
    T.forEach((t, k) => G.push(inst(Math.max(1, cnt[k]), new THREE.MeshLambertMaterial({ map: t, color: 0xb8b8b8, alphaTest: .3 }), new THREE.BoxGeometry(1, 1, .16)))); const pos = (i, j) => [c.en[0] + (i - (c.cols - 1) / 2) * c.paso, c.en[1], c.en[2] + (j - (c.filas - 1) / 2) * c.paso * 1.25], S = c.paso * .8;
    const tn = await tex(c.nueva.png), N = new THREE.Mesh(new THREE.BoxGeometry(1, 1, .12), [0, 0, 0, 0, 1, 0].map(k => k ? new THREE.MeshBasicMaterial({ map: tn, toneMapped: false, fog: false }) : new THREE.MeshLambertMaterial({ color: lin('#ffd34d'), emissive: 0x6a4a08 }))); N.castShadow = true; api.scene.add(N); if (c.ancla) anclasDef[c.ancla] = () => N.position.clone();
    actualizables.push(t => { const z = c.t1 === undefined ? 0 : clamp((t - c.t1) / .5, 0, 1); G.forEach(m => m.visible = t > c.t0 && z < 1); N.visible = t > c.tn && z < 1; if (t <= c.t0) return;
      for (const p of P) { const a = rebote(clamp((t - c.t0 - p.i * .02 - p.j * .06 - p.r * .1) / .4, 0, 1)) * (1 - z), q = pos(p.i, p.j); O3.position.copy(w.p([q[0], q[1] + S / 2 * a, q[2]])); O3.rotation.set(-.32 - (1 - a) * 1.2, 0, 0); O3.scale.setScalar(Math.max(S * w.b * a, 1e-5)); O3.updateMatrix(); G[p.k].setMatrixAt(p.n, O3.matrix); } G.forEach(m => m.instanceMatrix.needsUpdate = true);
      const q = pos(c.nueva.i, c.nueva.j), a = rebote(clamp((t - c.tn) / .5, 0, 1)), k = suave(clamp((t - c.ts) / .9, 0, 1)), e = S * w.b * a * (1 + (c.crece - 1) * k) * (1 - z); N.position.copy(w.p([q[0], q[1] + S / 2 + (1 - a) * 12 + k * c.sube, q[2]])); N.rotation.set(-.32 * (1 - k), 0, 0); N.scale.setScalar(Math.max(e, 1e-5)); });
  }
  // ------------------------------------------------- FUEGO del juego (fire_0/fire_1 animados, dos planos cruzados). c: puntos [[x,y,z],…] = base, tam, t0, t1
  async function fuego(c) {
    const w = await mundo(c), r = rnd(c.semilla || 6), S = [];
    for (const s of [0, 1]) { const t = (await tex(`block/fire_${s}.png`)).clone(), N = t.image.height / t.image.width; t.repeat.set(.96, .94 / N); t.offset.x = .02; t.needsUpdate = true; const P = c.puntos.filter((_, i) => i % 2 === s); if (!P.length) continue;
      const m = inst(P.length * 2, new THREE.MeshBasicMaterial({ map: t, alphaTest: .4, side: THREE.DoubleSide, toneMapped: false }), new THREE.PlaneGeometry(1, 1)); m.castShadow = m.receiveShadow = false; S.push({ m, t, N, P: P.map(p => [p, r(), .8 + r() * .5]) }); }
    actualizables.push(t => { for (const { m, t: x, N, P } of S) { m.visible = t > c.t0 && t < c.t1; if (!m.visible) continue; x.offset.y = 1 - (1 + Math.floor(t * 20) % N) / N + .03 / N;
      P.forEach(([p, a, h], i) => { const e = rebote(clamp((t - c.t0 - a * .5) / .35, 0, 1)) * clamp((c.t1 - t) / .3, 0, 1), k = c.tam * h * e; for (const g of [0, 1]) { O3.position.copy(w.p([p[0], p[1] + k / 2, p[2]])); O3.rotation.set(0, Math.PI / 4 + g * Math.PI / 2, 0); O3.scale.set(Math.max(c.tam * w.b * Math.min(e, 1), 1e-5), Math.max(k * w.b, 1e-5), 1); O3.updateMatrix(); m.setMatrixAt(i * 2 + g, O3.matrix); } }); m.instanceMatrix.needsUpdate = true; } });
  }
  // ------------------------------------------------- PASTO: bloques del prado que saltan y giran por cuartos de vuelta. c: puntos [x, y (del suelo), z, t, vueltas], paso, baja, color (tinte)
  async function pasto(c) {
    const w = await mundo(c), top = await tex('block/grass_block_top.png'), side = await tex('block/grass_block_side.png'), dirt = await tex('block/dirt.png'), L = (m, k) => new THREE.MeshLambertMaterial({ map: m, color: lin(k || '#ffffff') }), B = [];
    for (const p of c.puntos) { const s = L(side), m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), [s, s, L(top, c.color), L(dirt), s, s]), b = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry), new THREE.LineBasicMaterial({ color: 0xffffff })); m.castShadow = m.receiveShadow = true; m.add(b); api.scene.add(m); B.push([p, m]); }
    actualizables.push(t => { for (const [p, m] of B) { const u = t - p[3]; m.visible = u > 0 && t < c.baja + .6; if (!m.visible) continue; const k = clamp((u - .35) / c.paso, 0, p[4]), q = Math.floor(k), g = Math.min(q, p[4]) + (q < p[4] ? suave(clamp((k - q) * 1.6, 0, 1)) : 0), a = rebote(clamp(u / .4, 0, 1)) * (1 - suave(clamp((t - c.baja) / .5, 0, 1)));
      m.position.copy(w.p([p[0], p[1] - .49 + a * 1.15, p[2]])); m.rotation.set(0, g * Math.PI / 2, 0); m.scale.setScalar(w.b * 1.01); } });
  }
  return { pasto_mc: pasto, fuego_mc: fuego, archivos_mc: archivos, focos_mc: focos, planos_mc: planos, fila_mapas_mc: filaMapas, menu_tierra_mc: menuTierra, hoja_luz_mc: hojaLuz, biomas_mc: biomas, pantallas_mc: pantallas, cubo_pano_mc: cuboPano, lamina_mc: lamina, nube_regla_mc: nubeRegla, numeros_mc: numeros, cuadro_grande_mc: cuadroGrande, luna_mc: luna, onda_mc: onda, medida_mc: hilera, revuelto_mc: hilera, lecho_mc: hilera, hoja_mala_mc: hilera, lista_servidores_mc: panel, lista_paquetes_mc: panel, casilla_semilla_mc: panel, cono_mc: cono, logo_mc: logo, islas_mc: islas, haz_mc: haz, caja_mc: caja, icono_cubos: iconoCubos, panel_mc: panel, brujula_mc: brujula };
}
