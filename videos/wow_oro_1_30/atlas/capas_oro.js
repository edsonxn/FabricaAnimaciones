// Capas de wow_oro_1_30 (Gavilán, 24-dic-2026). Opt-in: escena.modulos = [..., "/videos/wow_oro_1_30/atlas/capas_oro.js"].
//   papel_roto    el mapa se abomba, se rasga en picos y se enrolla hacia fuera: queda un hoyo de tierra.  u, v, radio, mapa (textura), tierra, abomba (0-1), abre (0-1), picos, semilla
//   surco_tierra  cinta de tierra pisada pegada al suelo (que se hunde con `altura` + `relieve` negativo del mapa).  ruta [[u, v]], ancho, tierra, op, hasta (0-1)
//   en_mano       cuelga un objeto del hueso de la mano del ÚLTIMO modelo de la lista que tenga ese hueso.  gltf, hueso (bone_WeaponR), largo, rot [x, y, z] grados, corre [x, y, z], ve (claves 0-1)
//   balanza       balanza monumental de bronce.  u, v, brazo, alto, cadena, plato (radio), ang (grados; + sube el plato IZQUIERDO).  Altura de cada plato: alto ± brazo·sen(ang) − cadena
//   liquen        Liquen con volantes (hecho por el ícono: abanicos turquesa con borde crema y gotas).  u, v, alto, abre (0-1), dy, giro, semilla, brillo
//   monton        n plantas GLB que caen y forman un cerro.  gltfs, n, u, v, radio, cerro (alto), alto (de cada una), t0, t1
//   raicillas     raíces finas bajo una planta arrancada.  u, v, dy, largo, n
//   lingotes      muro ordenado de barras que se levanta hilada por hilada.  gltf, n, u, v, giro, largo, fila, t0, t1
//   al_caldero    piezas que saltan en arco a una boca.  gltf, de [[u, v]], a [u, v, y], alto, t0, paso
//   metal_ruta    metal fundido que corre por una ruta y se enfría detrás.  ruta, ancho, hasta (0-1), enfria (s)
//   letras_metal  las letras de un listón (máscara PNG) se llenan de metal.  mascara, caja [u0, v0, u1, v1], llena (0-1), enfria
//   moneda        una moneda que cae, rebota y se tiende.  u, v, t0, radio, plata o cobre (true), muerde (s: le falta un bocado desde ahí)
//   dardo         hechizo que vuela y revienta.  de [u, v, y], a [u, v, y], t0, dur, radio, color
//   haz_nivel     columna dorada de subir de nivel.  u, v, radio, sube (claves de altura), op
//   monticulo     montón de nieve (o tierra) que se sacude y se deshace.  u, v, radio, alto, brota (s), tiembla (s antes), color
//   torre         columna de monedas que crece de una en una.  u, v, radio, plata | cobre, cuenta (claves de cuántas van).  Alto de cada una = radio·.2
//   bulto         algo camina DEBAJO del papel.  ruta [[t, u, v]], radio, alto (claves), mapa
//   ojos_selva          pares de ojos que se abren entre las hojas y siguen a alguien.  pares [[u, v, y, t]], mira [[t, u, v]], tam, color
//   vuelo_moneda  una moneda que brinca de un sitio a otro y ahí se queda.  de, a [u, v, y], t0, dur, alto, radio, plata
export function registrar(api) {
  const { THREE, GLTFLoader, MAPA, claves, rnd, clamp, suelo, actualizables } = api, V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), X = u => (u - .5) * MAPA, Z = v => (v - .5) * api.D, G = Math.PI / 180;
  const textura = async (url, rep) => { const t = await new THREE.TextureLoader().loadAsync(url); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };

  async function capaPapelRoto(c) {
    const R = c.radio ?? 1.2, N = c.picos ?? 7, S = 14, A = 6, r = rnd(c.semilla || 3), map = await textura(c.mapa), ti = await textura(c.tierra, true), x0 = X(c.u), z0 = Z(c.v);
    const giro = r() * 6.283, corte = Array.from({ length: N }, (_, k) => ({ a: giro + (k + (r() - .5) * .45) / N * 6.283, j: Array.from({ length: S + 1 }, () => (r() - .5) * .34) })), pico = Array.from({ length: N }, () => ({ v: .82 + r() * .3, t: r() * .22 }));
    // borde entre dos picos: el mismo zigzag para los dos, así cerrado no deja rendija
    const borde = (k, i) => { const q = corte[(k + N) % N], s = i / S; return q.a + (k >= N ? 6.283185 : 0) + q.j[i] * (1 - s * .4) * (i && i < S ? 1 : 0) / Math.max(1 - s, .25) * .5; };
    const n = N * (S + 1) * (A + 1), pos = new Float32Array(n * 3), uv = new Float32Array(n * 2), idx = [], dat = [];
    for (let k = 0; k < N; k++) for (let i = 0; i <= S; i++) for (let j = 0; j <= A; j++) {
      const a = borde(k, i) + (borde(k + 1, i) - borde(k, i)) * j / A, s = i / S, rr = R * (1 - s), m = (borde(k, 0) + borde(k + 1, 0)) / 2;
      dat.push({ k, s, a, rr, m, x: Math.cos(a) * rr, z: Math.sin(a) * rr }); const q = dat.length - 1;
      uv[q * 2] = (x0 + dat[q].x) / MAPA + .5; uv[q * 2 + 1] = 1 - ((z0 + dat[q].z) / api.D + .5);
      if (i < S && j < A) { const p = q, d = q + A + 1; idx.push(p, d, p + 1, p + 1, d, d + 1); }
    }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setIndex(idx);
    // cara = el mapa; envés = papel crudo. Se mira el sentido de las caras una vez para no pintarlas al revés
    const cara = new THREE.MeshLambertMaterial({ map }), enves = new THREE.MeshStandardMaterial({ color: c.papel || '#e2c893', roughness: .95 });
    const g = new THREE.Group(), mc = new THREE.Mesh(geo, cara), me = new THREE.Mesh(geo, enves); for (const m of [mc, me]) { m.castShadow = m.receiveShadow = true; m.frustumCulled = false; g.add(m); }
    const hg = new THREE.CircleGeometry(R * .97, 48); hg.rotateX(-Math.PI / 2); { const p = hg.attributes.position, w = hg.attributes.uv, q = []; for (let i = 0; i < p.count; i++) { w.setXY(i, p.getX(i) * .45, p.getZ(i) * .45); const d = Math.hypot(p.getX(i), p.getZ(i)) / R, z = d > .9 ? .5 : .95; q.push(z, z * .92, z * .84); } hg.setAttribute('color', new THREE.Float32BufferAttribute(q, 3)); }
    const hoyo = new THREE.Mesh(hg, new THREE.MeshStandardMaterial({ map: ti, vertexColors: true, roughness: 1, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 })); hoyo.receiveShadow = true; g.add(hoyo); g.position.set(x0, 0, z0); api.scene.add(g);
    let listo = false, ult = '', sg = 0;
    actualizables.push(t => {
      const b = claves(c.abomba, t, 0), ab = claves(c.abre, t, 0), y = suelo(c.u, c.v); g.visible = (b > .002 || ab > .002) && t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9); if (!g.visible) return;
      g.position.y = y; hoyo.visible = ab > .01; hoyo.position.y = .012; const ll = b.toFixed(4) + ab.toFixed(4); if (ll === ult) return; ult = ll; if (c.tinte) cara.color.setRGB(...[0, 1, 2].map(w => 1 + (c.tinte[w] - 1) * clamp(Math.max(b, ab) * 2.5))); mc.castShadow = me.castShadow = ab > .08; me.visible = ab > .02;
      for (let q = 0; q < dat.length; q++) { const e = dat[q], p = pico[e.k], o = clamp((ab - p.t * (ab < 1 ? 1 : 0)) / (1 - p.t)), top = o * o * (3 - 2 * o) * 2.75 * p.v;
        let hx = 0, hy = 0; const L = e.s * R, M = 24; for (let w = 0; w < M; w++) { const v = (w + .5) / M * e.s, bi = clamp(v / .2), th = top * (.72 * bi * bi * (3 - 2 * bi) + .5 * v); hx += Math.cos(th) * L / M; hy += Math.sin(th) * L / M; }      // se enrolla: cada tramo gira más que el anterior
        // plano = su sitio exacto en el mapa; abierto = dobla sobre su bisagra, hacia la dirección media del pico
        const k = clamp(o * 6), dx = Math.cos(e.m), dz = Math.sin(e.m), x = e.x * (1 - k) + k * (e.x + dx * (L - hx)), z = e.z * (1 - k) + k * (e.z + dz * (L - hx));
        pos[q * 3] = x; pos[q * 3 + 1] = .022 + k * hy + b * R * .42 * Math.pow(Math.max(0, 1 - Math.pow(e.rr / R, 2)), 1.5) * (1 - k); pos[q * 3 + 2] = z; }
      geo.attributes.position.needsUpdate = true; geo.computeVertexNormals();
      if (!sg) { const a = V3().fromArray(pos, idx[0] * 3), d = V3().fromArray(pos, idx[1] * 3).sub(a), q = V3().fromArray(pos, idx[2] * 3).sub(a); sg = d.cross(q).y > 0 ? 1 : -1; }
      { const N3 = geo.attributes.normal, nv = V3(); for (let q = 0; q < dat.length; q++) { const w = clamp((dat[q].s - .04) / .16); nv.fromBufferAttribute(N3, q).multiplyScalar(w); nv.y += sg * (1 - w); nv.normalize(); N3.setXYZ(q, nv.x, nv.y, nv.z); } }      // la orilla toma la luz del papel: sin canto
      if (!listo) { listo = true; const a = V3().fromArray(pos, idx[0] * 3), d = V3().fromArray(pos, idx[1] * 3).sub(a), f = V3().fromArray(pos, idx[2] * 3).sub(a), arriba = d.cross(f).y > 0; cara.side = arriba ? THREE.FrontSide : THREE.BackSide; enves.side = arriba ? THREE.BackSide : THREE.FrontSide; }
    });
  }

  async function capaSurcoTierra(c) {
    const cv = new THREE.CatmullRomCurve3(c.ruta.map(([u, v]) => V3(X(u), 0, Z(v))), false, 'centripetal'), n = c.n ?? 260, m = 8, an = c.ancho ?? 1.1, ti = await textura(c.tierra, true), pos = new Float32Array((n + 1) * (m + 1) * 3), uv = [], col = new Float32Array((n + 1) * (m + 1) * 4), idx = [], pt = [], r = rnd(c.semilla || 4), largo = cv.getLength();
    for (let i = 0; i <= n; i++) { const p = cv.getPointAt(i / n), d = cv.getTangentAt(i / n), w = an * (.86 + .28 * r());
      for (let j = 0; j <= m; j++) { const s = (j / m - .5) * w, x = p.x - d.z * s, z = p.z + d.x * s; pt.push([x / MAPA + .5, z / api.D + .5, i / n, 1 - Math.pow(Math.abs(j / m - .5) * 2, 2.2)]); const q = pt.length - 1; pos[q * 3] = x; pos[q * 3 + 2] = z; uv.push(x * .42, z * .42); if (i < n && j < m) idx.push(q, q + 1, q + m + 1, q + 1, q + m + 2, q + m + 1); } }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setAttribute('color', new THREE.BufferAttribute(col, 4)); geo.setIndex(idx);
    const M = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: ti, vertexColors: true, transparent: true, depthWrite: false, roughness: 1, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 })); M.receiveShadow = true; M.renderOrder = 1; M.frustumCulled = false; api.scene.add(M);
    actualizables.push(t => { const o = claves(c.op, t, 1), h = claves(c.hasta, t, 1); M.visible = o > .003 && h > .003; if (!M.visible) return;
      for (let q = 0; q < pt.length; q++) { const [u, v, s, k] = pt[q]; pos[q * 3 + 1] = suelo(u, v) + .02; col[q * 4] = col[q * 4 + 1] = col[q * 4 + 2] = .8; col[q * 4 + 3] = o * k * clamp((h - s) * largo * .8) * clamp(s * 12) * (h >= 1 ? clamp((1 - s) * 12) : 1); }
      geo.attributes.position.needsUpdate = geo.attributes.color.needsUpdate = true; geo.computeVertexNormals(); });
  }

  async function capaEnMano(c) {
    const nom = c.hueso || 'bone_WeaponR', ob = (await new GLTFLoader().loadAsync(c.gltf)).scene; let hueso = null;
    for (const h of [...api.scene.children].reverse()) { h.traverse(o => { if (!hueso && o.name === nom) hueso = o; }); if (hueso) break; }
    if (!hueso) throw new Error('en_mano: ningún modelo anterior tiene ' + nom);
    const caja = new THREE.Box3().setFromObject(ob), d = caja.getSize(V3()), g = new THREE.Group(); ob.traverse(o => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); g.add(ob); hueso.add(g);
    hueso.updateWorldMatrix(true, false); const e = V3().setFromMatrixScale(hueso.matrixWorld).x || 1; g.scale.setScalar(c.largo / Math.max(d.x, d.y, d.z) / (c.escalaMundo ? e : 1)); const [a, b, f] = c.rot || [0, 0, 0]; g.rotation.set(a * G, b * G, f * G); g.position.set(...(c.corre || [0, 0, 0])); const k0 = g.scale.x;
    actualizables.push(t => { const v = claves(c.ve, t, 1); g.visible = v > .01; g.scale.setScalar(k0 * Math.max(v, .01)); });
  }

  const grano = (a, b, n = 256, f = 1) => { const cv = document.createElement('canvas'); cv.width = cv.height = n; const x = cv.getContext('2d'), r = rnd(9), A = new THREE.Color(a), B = new THREE.Color(b); x.fillStyle = a; x.fillRect(0, 0, n, n);
    for (let i = 0; i < 900 * f; i++) { const c = A.clone().lerp(B, r()); x.fillStyle = `rgba(${c.r * 255 | 0},${c.g * 255 | 0},${c.b * 255 | 0},.22)`; x.beginPath(); x.ellipse(r() * n, r() * n, 2 + r() * 22, 1 + r() * 4, r() * 3.14, 0, 6.3); x.fill(); }
    const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; return t; };
  const sombrea = g => g.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; o.frustumCulled = false; } });
  // mallas de un GLB normalizadas (centro de la planta en 0, pie en 0, medida 1) para instanciarlas
  async function piezas(url, n, medida = 'mayor', tinte) {
    const g = (await new GLTFLoader().loadAsync(url)).scene; g.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(g), d = b.getSize(V3()), m = medida === 'alto' ? d.y : Math.max(d.x, d.y, d.z), out = [];
    const norm = new THREE.Matrix4().makeScale(1 / m, 1 / m, 1 / m).multiply(new THREE.Matrix4().makeTranslation(-(b.min.x + b.max.x) / 2, -b.min.y, -(b.min.z + b.max.z) / 2));
    g.traverse(o => { if (!o.isMesh) return; const mt = (Array.isArray(o.material) ? o.material[0] : o.material).clone(); if (mt.map) mt.map.colorSpace = THREE.SRGBColorSpace; if (mt.map && (mt.transparent || mt.alphaTest > 0)) { mt.alphaTest = .45; mt.transparent = false; mt.side = THREE.DoubleSide; } if (tinte && mt.emissive) { mt.emissive = new THREE.Color(tinte); mt.emissiveIntensity = 0; }
      const im = new THREE.InstancedMesh(o.geometry, mt, n); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; api.scene.add(im); out.push({ im, base: norm.clone().multiply(o.matrixWorld), mt }); });
    return { out, prop: d.clone().multiplyScalar(1 / m) };
  }
  const M4 = new THREE.Matrix4(), T4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E3 = new THREE.Euler(), S3 = V3();
  const pon = (ps, i, p, rot, esc) => { E3.set(...rot); Q.setFromEuler(E3); S3.setScalar(Math.max(esc, 1e-4)); M4.compose(p, Q, S3); for (const q of ps.out) { T4.multiplyMatrices(M4, q.base); q.im.setMatrixAt(i, T4); } };
  const listas = ps => ps.out.forEach(q => { q.im.instanceMatrix.needsUpdate = true; });
  const s5 = x => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };

  async function capaBalanza(c) {
    const L = c.brazo, H = c.alto, cad = c.cadena, R = c.plato ?? 5, br = new THREE.MeshStandardMaterial({ map: grano('#c08a3e', '#7a4d1c'), roughness: .42, metalness: .35, side: THREE.DoubleSide }), osc = new THREE.MeshStandardMaterial({ map: grano('#7d5122', '#4a2c10'), roughness: .5, metalness: .3 }), mad = new THREE.MeshStandardMaterial({ map: grano('#b98a52', '#86592c', 256, 2), roughness: .85 });
    const g = new THREE.Group(); g.position.set(X(c.u), suelo(c.u, c.v), Z(c.v)); api.scene.add(g); const k = H / 17;
    const perfil = [[4.6, 0], [4.6, .5], [4.1, .7], [4, 1.2], [3, 1.6], [1.5, 2.2], [1, 3.2], [1.25, 3.7], [.85, 4.2], [.72, 8], [.62, 12.6], [1.05, 13.1], [1.15, 13.6], [.8, 14.1], [.6, 15.6], [.95, 16.1], [.95, 16.6], [.3, 17.6], [.55, 18.2], [.4, 18.8], [0, 19.1]].map(([a, b]) => new THREE.Vector2(a * k, b * k));
    g.add(new THREE.Mesh(new THREE.LatheGeometry(perfil, 64), br)); for (let i = 0; i < 4; i++) { const p = new THREE.Mesh(new THREE.SphereGeometry(.75 * k, 24, 16), osc), a = i * 1.571 + .785; p.position.set(Math.cos(a) * 4.5 * k, .35 * k, Math.sin(a) * 4.5 * k); g.add(p); }
    const viga = new THREE.Group(); viga.position.y = H; g.add(viga);
    { const sh = new THREE.Shape(), a = .95 * k, b = .3 * k; sh.moveTo(-L, -b); sh.quadraticCurveTo(-L * .4, -a * .4, 0, -a); sh.quadraticCurveTo(L * .4, -a * .4, L, -b); sh.lineTo(L, b); sh.quadraticCurveTo(L * .4, a * .7, 0, a * 1.5); sh.quadraticCurveTo(-L * .4, a * .7, -L, b); const e = new THREE.ExtrudeGeometry(sh, { depth: .7 * k, bevelEnabled: true, bevelSize: .14 * k, bevelThickness: .14 * k, bevelSegments: 3, curveSegments: 40 }); e.translate(0, 0, -.35 * k); const uv = e.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * .12, uv.getY(i) * .12); viga.add(new THREE.Mesh(e, br)); }
    const eje = new THREE.Mesh(new THREE.CylinderGeometry(.8 * k, .8 * k, 1.7 * k, 32).rotateX(Math.PI / 2), osc); viga.add(eje); const aguja = new THREE.Mesh(new THREE.ConeGeometry(.22 * k, 3.6 * k, 12), osc); aguja.position.y = -2.4 * k; aguja.rotation.x = Math.PI; aguja.position.z = 1.1 * k; viga.add(aguja);
    const platos = [-1, 1].map(s => { const p = new THREE.Group(); g.add(p); const h = R * .17;
      p.add(new THREE.Mesh(new THREE.LatheGeometry([[0, -h * 1.1], [R * .5, -h], [R * .85, -h * .55], [R, 0], [R * 1.04, h * .5], [R * 1.08, h * .55], [R * 1.06, h * .35], [R * 1.02, -.02], [R * .9, -h * .45]].map(([a, b]) => new THREE.Vector2(a, b)), 72), br));
      const piso = new THREE.Mesh(new THREE.CircleGeometry(R * 1.01, 64).rotateX(-Math.PI / 2), mad); p.add(piso);
      const ga = new THREE.Mesh(new THREE.TorusGeometry(.5 * k, .13 * k, 10, 28), osc); viga.add(ga); ga.position.set(s * L, -.55 * k, 0);
      const n = Math.ceil(cad / (.62 * k)), esl = new THREE.InstancedMesh(new THREE.TorusGeometry(.27 * k, .075 * k, 7, 16), osc, n * 3); esl.castShadow = true; esl.frustumCulled = false; g.add(esl); return { s, p, esl, n }; });
    sombrea(g); const a = V3(), b = V3(), d = V3(), up = V3(0, 1, 0), sc = V3(1, 1.35, 1), q2 = new THREE.Quaternion();
    actualizables.push(t => { const th = claves(c.ang, t, 0) * G; viga.rotation.z = -th;                       // + = el plato izquierdo arriba
      for (const o of platos) { const px = o.s * L * Math.cos(th), py = H - o.s * L * Math.sin(th), bal = Math.sin(t * 1.7 + o.s) * (c.mece ?? .012); o.p.position.set(o.s * L, py - cad, 0); o.p.rotation.z = bal;
        a.set(px, py - .9 * k, 0); for (let j = 0; j < 3; j++) { const w = j * 2.0944 + .52; b.set(o.s * L + Math.cos(w) * R * 1.04, py - cad + R * .09 + Math.cos(w) * R * bal, Math.sin(w) * R * 1.04); d.copy(b).sub(a).normalize(); Q.setFromUnitVectors(up, d);
          for (let i = 0; i < o.n; i++) { q2.setFromAxisAngle(up, i % 2 ? 1.571 : 0); M4.compose(S3.copy(a).lerp(b, (i + .5) / o.n), q2.premultiply(Q), sc); o.esl.setMatrixAt(j * o.n + i, M4); } } o.esl.instanceMatrix.needsUpdate = true; } });
  }

  function capaLiquen(c) {
    const r = rnd(c.semilla || 5), al = c.alto ?? 1.5, g = new THREE.Group(); g.position.set(X(c.u), 0, Z(c.v)); g.rotation.y = (c.giro ?? 0) * G; api.scene.add(g); const nS = 22, nW = 40, hojas = [], N = c.hojas ?? 7;
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .55, side: THREE.DoubleSide, emissive: '#1f8f86', emissiveIntensity: 0 }), base = new THREE.Color('#0c4a4c'), med = new THREE.Color('#1fa394'), cla = new THREE.Color('#7ddcc4'), crema = new THREE.Color('#fbeec2');
    for (let h = 0; h < N; h++) { const n = (nS + 1) * (nW + 1), pos = new Float32Array(n * 3), col = [], idx = [], C = new THREE.Color();
      for (let i = 0; i <= nS; i++) for (let j = 0; j <= nW; j++) { const s = i / nS, vena = .5 + .5 * Math.cos(j / nW * 6.283 * 7 + h), u = clamp((s - .86) / .1); if (s < .5) C.copy(base).lerp(med, s * 2); else C.copy(med).lerp(cla, (s - .5) * 1.5 * (.5 + .5 * vena)); C.lerp(crema, u); col.push(C.r, C.g, C.b); if (i < nS && j < nW) { const q = i * (nW + 1) + j; idx.push(q, q + nW + 1, q + 1, q + 1, q + nW + 1, q + nW + 2); } }
      const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); geo.setIndex(idx); const m = new THREE.Mesh(geo, mat); g.add(m);
      hojas.push({ geo, pos, a: h / N * 6.283 + r() * .5, tam: al * (.72 + r() * .38), abre: 1.15 + r() * .75, cae: .35 + r() * .75, f: r() * 6.28, ret: h / N * .35, ond: 5 + (r() * 3 | 0) }); }
    const gota = new THREE.MeshStandardMaterial({ color: '#fff3bf', emissive: '#ffd873', emissiveIntensity: .5, roughness: .2 }), gotas = hojas.slice(0, 5).map(h => { const m = new THREE.Mesh(new THREE.SphereGeometry(al * .045, 12, 10), gota); m.scale.y = 1.5; g.add(m); return m; }); sombrea(g);
    if (c.ancla) api.anclasDef[c.ancla] = () => g.position.clone().add(V3(0, al * 1.1, 0));
    actualizables.push(t => { const ab = claves(c.abre, t, 1); g.visible = ab > .004 && t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9); if (!g.visible) return; g.position.y = suelo(c.u, c.v) + claves(c.dy, t, 0); mat.emissiveIntensity = claves(c.brillo, t, .12);
      hojas.forEach((h, q) => { const k = clamp((ab - h.ret * (ab < 1 ? 1 : 0)) / (1 - h.ret)), an = h.abre * (.12 + .88 * k), rizo = (1 - k) * 3.6;                                       // cerrado = rollito; abierto = abanico con volantes
        for (let i = 0; i <= nS; i++) { const s = i / nS; let x = 0, y = 0; const M = 6; for (let m = 0; m < M; m++) { const e = s * (m + .5) / M, th = 1.36 - h.cae * e * e * 1.7 - rizo * e; x += Math.cos(th) * s / M; y += Math.sin(th) * s / M; }
          for (let j = 0; j <= nW; j++) { const w = j / nW - .5, b = h.a + w * an, vol = Math.pow(s, 2.6) * k, on = Math.sin(w * 6.283 * h.ond + h.f + Math.sin(t * 1.3 + h.f) * .25) * .15 * vol + Math.sin(w * 6.283 * h.ond * 2.3 + h.f * 2) * .045 * vol, R = (x + .05 + on * .35) * h.tam * (1 - .16 * Math.pow(Math.abs(w) * 2, 3)), o = (i * (nW + 1) + j) * 3;
            h.pos[o] = Math.cos(b) * R; h.pos[o + 1] = (y + on) * h.tam * Math.min(1, ab * 3); h.pos[o + 2] = Math.sin(b) * R; } }
        h.geo.attributes.position.needsUpdate = true; h.geo.computeVertexNormals(); if (gotas[q]) { const o = (nS * (nW + 1) + nW / 2) * 3; gotas[q].position.set(h.pos[o], h.pos[o + 1] - al * .05, h.pos[o + 2]); gotas[q].visible = k > .8; } }); });
  }

  async function capaMonton(c) {
    const r = rnd(c.semilla || 8), n = c.n, K = c.gltfs.length, ps = []; for (const [k, u] of c.gltfs.entries()) ps.push(await piezas(u, Math.ceil((n - k) / K), 'mayor'));
    const lar = c.largo ?? 1, gr = (c.giro ?? 0) * G, it = Array.from({ length: n }, (_, i) => { const a = r() * 6.283, d = Math.sqrt(r()) * c.radio, f = 1 - d / c.radio, lx = Math.cos(a) * d * lar, lz = Math.sin(a) * d; return { x: lx * Math.cos(gr) + lz * Math.sin(gr), z: -lx * Math.sin(gr) + lz * Math.cos(gr), y: Math.pow(f, .8) * c.cerro * Math.pow((i + 1) / n, .45) * (.55 + .45 * r()), t: c.t0 + (c.t1 - c.t0) * Math.pow(i / n, .8), rx: (r() - .5) * 1.5, ry: r() * 6.28, rz: (r() - .5) * 1.5, e: (c.alto ?? .8) * (.75 + r() * .5), g: (r() - .5) * 7 }; });
    if (c.ancla) api.anclasDef[c.ancla] = () => V3(X(c.u), suelo(c.u, c.v) + c.cerro * 1.2, Z(c.v)); const p = V3();
    actualizables.push(t => { const y0 = suelo(c.u, c.v), vis = t >= (c.t0 ?? -1e9) - .1 && t < (c.t1b ?? 1e9); ps.forEach(q => q.out.forEach(m => { m.im.visible = vis; })); if (!vis) return;
      it.forEach((q, i) => { const s = clamp((t - q.t) / .55), cae = (1 - s * s) * 9, w = c.suelta == null ? 0 : clamp((t - c.suelta) / .45), de = 1 + (c.riega ?? 1) * Math.sin(w * 1.571); p.set(X(c.u) + q.x * de, y0 + (claves(c.dy, t, 0) + q.y) * (1 - w * w) + q.y * .3 * w * w + cae, Z(c.v) + q.z * de); pon(ps[i % K], i / K | 0, p, [q.rx + q.g * (1 - s), q.ry, q.rz + q.g * .6 * (1 - s)], t < q.t ? 0 : q.e); }); ps.forEach(listas); });
  }

  function capaRaicillas(c) {
    const r = rnd(c.semilla || 6), g = new THREE.Group(), ti = new THREE.MeshStandardMaterial({ map: grano('#8a6238', '#4d3318'), roughness: .95 }), La = c.largo ?? 1.4; g.position.set(X(c.u), 0, Z(c.v)); api.scene.add(g); const hs = [];
    for (let i = 0; i < (c.n ?? 16); i++) { const a = r() * 6.283, l = La * (.5 + r() * .6), ab = .25 + r() * .5, pts = [V3(Math.cos(a) * .06, .08, Math.sin(a) * .06)]; for (let k = 1; k <= 6; k++) { const s = k / 6; pts.push(V3(Math.cos(a + Math.sin(k * 1.7 + i) * .35) * ab * l * Math.pow(s, .7), -l * s, Math.sin(a + Math.sin(k * 1.7 + i) * .35) * ab * l * Math.pow(s, .7))); }
      const tb = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, La * .045 * (.6 + r() * .6), 6), P = tb.attributes.position, cv = new THREE.CatmullRomCurve3(pts); for (let q = 0; q < P.count; q++) { const s = Math.floor(q / 7) / 24, o = cv.getPointAt(Math.min(s, 1)), f = 1 - s * .85; P.setXYZ(q, o.x + (P.getX(q) - o.x) * f, o.y + (P.getY(q) - o.y) * f, o.z + (P.getZ(q) - o.z) * f); } tb.computeVertexNormals(); const m = new THREE.Mesh(tb, ti); g.add(m); hs.push({ m, f: r() * 6 }); }
    for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.DodecahedronGeometry(La * (.03 + r() * .05)), ti), a = r() * 6.283, d = r() * La * .28; m.position.set(Math.cos(a) * d, -r() * La * .4, Math.sin(a) * d); g.add(m); } sombrea(g);
    actualizables.push(t => { const y = claves(c.dy, t, 0); g.visible = y > .02 && t >= (c.t0 ?? -1e9); g.position.y = suelo(c.u, c.v) + y; hs.forEach(h => { h.m.rotation.z = Math.sin(t * 2.2 + h.f) * .05; }); });
  }

  async function capaLingotes(c) {
    const ps = await piezas(c.gltf, c.n), e = c.largo ?? .8, dx = e * (c.pasoX ?? 1.04), an = e * ps.prop.z * 1.06, al = e * ps.prop.y * .98, F = c.fila ?? 12, H = c.fondo ?? 2, it = []; let i = 0;
    for (let y = 0; i < c.n; y++) for (let z = 0; z < H && i < c.n; z++) for (let x = 0; x < F && i < c.n; x++, i++) it.push([(x - F / 2 + .5 + (y % 2 ? .22 : 0)) * dx, y * al, (z - H / 2 + .5) * an * 1.05]); const co = Math.cos((c.giro ?? 0) * G), se = Math.sin((c.giro ?? 0) * G), p = V3(), x0 = X(c.u), z0 = Z(c.v);
    if (c.ancla) api.anclasDef[c.ancla] = () => V3(x0, suelo(c.u, c.v) + it[it.length - 1][1] * 1.1, z0);
    actualizables.push(t => { const vis = t >= c.t0; ps.out.forEach(q => { q.im.visible = vis; }); if (!vis) return; const y0 = suelo(c.u, c.v);
      it.forEach(([x, y, z], k) => { const s = s5((t - c.t0 - (c.t1 - c.t0) * k / c.n) / .28); p.set(x0 + x * co + z * se, y0 + y + (1 - s) * .5, z0 - x * se + z * co); pon(ps, k, p, [0, (c.giro ?? 0) * G, 0], s * e); }); listas(ps); });
  }

  async function capaAlCaldero(c) {
    const ps = await piezas(c.gltf, c.de.length), p = V3(), [ua, va, ya] = c.a, dv = c.vuelo ?? .7;
    actualizables.push(t => { const vis = t >= (c.sale ?? -1e9); ps.out.forEach(q => { q.im.visible = vis; }); if (!vis) return; const yf = suelo(ua, va) + ya;
      c.de.forEach(([u, v], i) => { const s = clamp((t - c.t0 - i * c.paso) / dv), y = suelo(u, v) - .52 * (c.alto ?? .8) * (1 - clamp(s * 5)), en = s5((t - (c.sale ?? -1e9) - i * .05) / .35); p.set(X(u) + (X(ua) - X(u)) * s, y + (yf - y) * s + Math.sin(s * Math.PI) * (c.arco ?? 2.4), Z(v) + (Z(va) - Z(v)) * s); pon(ps, i, p, [s * 5, i * 1.9 + s * 3, 0], s >= 1 ? 0 : en * (c.alto ?? .8)); }); listas(ps); });
  }

  const CAL = [[0, '#fff3c4'], [.18, '#ffb648'], [.45, '#f2641c'], [.75, '#9c3a14'], [1, '#b8693a']].map(([a, b]) => [a, new THREE.Color(b)]);
  const calor = (x, C) => { x = clamp(x); let i = 0; while (i < CAL.length - 2 && x > CAL[i + 1][0]) i++; return C.copy(CAL[i][1]).lerp(CAL[i + 1][1], (x - CAL[i][0]) / (CAL[i + 1][0] - CAL[i][0])); };
  function capaMetalRuta(c) {
    const cv = new THREE.CatmullRomCurve3(c.ruta.map(([u, v]) => V3(X(u), 0, Z(v))), false, 'centripetal'), n = c.n ?? 420, m = 10, pos = new Float32Array((n + 1) * (m + 1) * 3), col = new Float32Array((n + 1) * (m + 1) * 4), idx = [], pt = [], r = rnd(c.semilla || 2), largo = cv.getLength(), an = c.ancho ?? 1; let w = 1;
    for (let i = 0; i <= n; i++) { const p = cv.getPointAt(i / n), d = cv.getTangentAt(i / n); w += (r() - .5) * .16; w = clamp(w, .8, 1.25); for (let j = 0; j <= m; j++) { const e = (j / m - .5) * 2; pt.push([p.x - d.z * e * an * w / 2, p.z + d.x * e * an * w / 2, i / n, Math.sqrt(Math.max(0, 1 - e * e))]); const q = pt.length - 1; if (i < n && j < m) idx.push(q, q + 1, q + m + 1, q + 1, q + m + 2, q + m + 1); } }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 4)); geo.setIndex(idx);
    const M = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 })); M.frustumCulled = false; M.renderOrder = 2; api.scene.add(M); const luz = new THREE.PointLight('#ff9a3c', 0, 16, 1.5); api.scene.add(luz);
    // cuándo pasó la cabeza por cada punto: de ahí sale lo frío que está
    const pasa = []; for (let k = 0, tt = c.hasta[0][0]; k <= n; k++) { while (claves(c.hasta, tt, 0) < k / n && tt < c.hasta[c.hasta.length - 1][0]) tt += 1 / 60; pasa.push(tt); } const C = new THREE.Color(), pc = V3();
    actualizables.push(t => { const h = claves(c.hasta, t, 0); M.visible = h > .001; luz.intensity = h > .001 && h < .999 ? (c.luz ?? 90) : h >= .999 ? claves(c.luzFin, t, 0) : 0; if (!M.visible) return; cv.getPointAt(Math.min(h, 1), pc); luz.position.set(pc.x, suelo(pc.x / MAPA + .5, pc.z / api.D + .5) + 1.4, pc.z);
      for (let q = 0; q < pt.length; q++) { const [x, z, s, k] = pt[q], i = Math.round(s * n), cab = clamp((h - s) * largo / .9), ed = Math.max(0, t - pasa[i]) / (c.enfria ?? 4); pos[q * 3] = x; pos[q * 3 + 2] = z; pos[q * 3 + 1] = suelo(x / MAPA + .5, z / api.D + .5) + .03 + k * an * .15 * Math.sqrt(cab) * (1 + .5 * Math.exp(-Math.pow((h - s) * largo - 1, 2)));
        calor(ed * (1.25 - .45 * k) + .06 * Math.sin(x * 5 + z * 4 - t * 5), C); const br = ed < .7 ? 1.25 : 1.25 - .45 * clamp((ed - .7) / .3), so = ed > .8 ? .72 + .28 * k : 1; col[q * 4] = C.r * br * so; col[q * 4 + 1] = C.g * br * so; col[q * 4 + 2] = C.b * br * so; col[q * 4 + 3] = clamp((h - s) * largo * 3 + .001) * clamp(k * 5); }
      geo.attributes.position.needsUpdate = geo.attributes.color.needsUpdate = true; });
  }

  async function capaLetrasMetal(c) {
    const ms = await textura(c.mascara), [u0, v0, u1, v1] = c.caja, an = (u1 - u0) * MAPA, la = (v1 - v0) * api.D, geo = new THREE.PlaneGeometry(an, la, 60, 8).rotateX(-Math.PI / 2), U = { m: { value: ms }, h: { value: 0 }, fr: { value: 0 }, t: { value: 0 } };
    const M = new THREE.Mesh(geo, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -6, uniforms: U, vertexShader: 'varying vec2 w; void main(){ w = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `varying vec2 w; uniform sampler2D m; uniform float h, fr, t;
        void main(){ float a = texture2D(m, w).r; if (a < .02) discard; vec2 e = vec2(1. / 588., 1. / 115.); float bx = texture2D(m, w + vec2(-e.x, e.y) * 1.6).r - texture2D(m, w + vec2(e.x, -e.y) * 1.6).r;
          float fren = w.x + .018 * sin(w.y * 22. + t * 6.) + .01 * sin(w.y * 51. - t * 9.), d = h - fren; if (d < 0.) discard; float ed = clamp(d * 1.6 + fr, 0., 1.) + .06 * sin(w.x * 60. + w.y * 13. - t * 4.);
          vec3 c = mix(vec3(1., .93, .68), vec3(1., .58, .16), smoothstep(0., .25, ed)); c = mix(c, vec3(.9, .33, .08), smoothstep(.25, .6, ed)); c = mix(c, vec3(.86, .47, .25), smoothstep(.7, 1., ed)); c *= 1. - bx * .75; gl_FragColor = vec4(c * 1.12, smoothstep(.1, .55, a));
#include <colorspace_fragment>
        }` })); M.position.set(X((u0 + u1) / 2), 0, Z((v0 + v1) / 2)); M.renderOrder = 7; M.frustumCulled = false; api.scene.add(M);
    if (c.ancla) api.anclasDef[c.ancla] = () => M.position.clone();
    actualizables.push(t => { const h = claves(c.llena, t, 0); M.visible = h > .002; M.position.y = suelo((u0 + u1) / 2, (v0 + v1) / 2) + .05; U.h.value = h * 1.06; U.fr.value = claves(c.frio, t, 0); U.t.value = t; });
  }

  function capaMoneda(c) {
    const R = c.radio ?? .8, m = new THREE.Mesh(new THREE.CylinderGeometry(R, R, R * .16, 64, 1), [0, 1, 1].map(i => new THREE.MeshStandardMaterial({ map: c.plata ? grano('#dfe5ea', '#8d99a3') : c.cobre ? grano('#d98452', '#8a4522') : grano('#f3c34a', '#b97e17'), roughness: .3, metalness: .35, emissive: c.plata ? '#39424a' : c.cobre ? '#4a1e08' : '#6b4300', emissiveIntensity: .25 }))), g = new THREE.Group(); g.add(m);
    for (const s of [1, -1]) { const a = new THREE.Mesh(new THREE.TorusGeometry(R * .84, R * .055, 10, 64).rotateX(Math.PI / 2), m.material[0]); a.position.y = s * R * .08; g.add(a); const e = new THREE.Mesh(new THREE.OctahedronGeometry(R * .42).scale(1, .16, 1), m.material[0]); e.position.y = s * R * .08; g.add(e); } sombrea(g); api.scene.add(g);
    // mordida: tres dentelladas en el canto; se recortan en el sombreador desde el segundo `muerde`
    const B = { value: 0 }; if (c.muerde != null) for (const mt of new Set(m.material)) { mt.onBeforeCompile = sh => { sh.uniforms.uB = B; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMon;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvMon = transformed;'); const k = R.toFixed(3);
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vMon; uniform float uB;').replace('#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>\n{ vec2 q = vMon.xz / ${k}; if (uB > .5 && min(min(length(q - vec2(.95, .0)) - .34, length(q - vec2(.86, .42)) - .27), length(q - vec2(.86, -.42)) - .27) < 0.) discard; }`); }; mt.side = THREE.DoubleSide; mt.customProgramCacheKey = () => 'mordida'; }
    if (c.ancla) api.anclasDef[c.ancla] = () => g.position.clone().add(V3(0, R, 0));
    actualizables.push(t => { const d = t - c.t0; g.visible = d >= 0 && t < (c.t1 ?? 1e9); if (!g.visible) return; B.value = c.muerde != null && t >= c.muerde ? 1 : 0; const y0 = suelo(c.u, c.v), T = [.42, .34, .22], H = [7, 1.5, .45]; let y = 0, q = d; if (q < T[0]) y = H[0] * (1 - Math.pow(q / T[0], 2)); else { q -= T[0]; for (let i = 1; i < 3; i++) { if (q < T[i]) { const s = q / T[i]; y = H[i] * 4 * s * (1 - s); break; } q -= T[i]; } }
      const k = clamp(d / 1.35), an = (1 - k) * 1.35, gi = d * 15 * Math.pow(1 - k * .75, 1); g.position.set(X(c.u), y0 + y + R * Math.sin(an) + R * .1, Z(c.v)); g.rotation.set(0, gi, 0, 'YXZ'); g.rotation.x = an; });
  }

  // DARDO: hechizo que vuela de `de` a `a` [u, v, altura], con estela, y revienta en astillas.  t0, dur, radio, color
  function capaDardo(c) {
    const R = c.radio ?? .22, co = new THREE.Color(c.color || '#8fd4ff'), r = rnd(c.semilla || 4), g = new THREE.Group(); api.scene.add(g);
    const pu = () => { const cv = document.createElement('canvas'); cv.width = cv.height = 64; const x = cv.getContext('2d'), q = x.createRadialGradient(32, 32, 0, 32, 32, 32); q.addColorStop(0, 'rgba(255,255,255,1)'); q.addColorStop(.35, 'rgba(255,255,255,.55)'); q.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = q; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(cv); };
    const tx = pu(), nu = new THREE.Mesh(new THREE.OctahedronGeometry(R, 0).scale(.7, .7, 2.1), new THREE.MeshStandardMaterial({ color: '#e9f8ff', emissive: co, emissiveIntensity: 1.5, roughness: .2 })); g.add(nu);
    const es = Array.from({ length: 12 }, (_, i) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, color: co, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); g.add(s); return { s, k: i / 12, a: r() * 6.28 }; });
    const as = Array.from({ length: 16 }, () => { const m = new THREE.Mesh(new THREE.OctahedronGeometry(R * (.35 + r() * .5), 0).scale(.45, 1.6, .45), nu.material); g.add(m); const a = r() * 6.28; return { m, x: Math.cos(a) * (1 + r() * 2), z: Math.sin(a) * (1 + r() * 2), y: 1.6 + r() * 2.6, g: r() * 6 }; });
    const luz = new THREE.PointLight(co, 0, 7, 1.6); g.add(luz); const A = V3(), F = V3(), P0 = V3(), n = c.dur ?? .35;
    actualizables.push(t => { const d = t - c.t0; g.visible = d >= 0 && d < n + .75; luz.intensity = 0; if (!g.visible) return; A.set(X(c.de[0]), suelo(c.de[0], c.de[1]) + c.de[2], Z(c.de[1])); F.set(X(c.a[0]), suelo(c.a[0], c.a[1]) + c.a[2], Z(c.a[1])); const k = clamp(d / n), e = d - n; P0.lerpVectors(A, F, k);
      nu.visible = e < 0; nu.position.copy(P0); nu.lookAt(F); nu.rotateZ(d * 14); luz.position.copy(P0); luz.intensity = (c.luz ?? .4) * (e < 0 ? 9 : 16 * Math.exp(-e * 9));
      for (const o of es) { const s = clamp(k - o.k * .34); o.s.visible = e < .16; o.s.position.lerpVectors(A, F, s); o.s.position.y += Math.sin(o.a + d * 20) * R * .5 * o.k; o.s.scale.setScalar(R * (3.4 - 2.4 * o.k)); o.s.material.opacity = (1 - o.k) * .8 * clamp(1 - e / .16); }
      for (const o of as) { o.m.visible = e >= 0; if (e < 0) continue; o.m.position.set(F.x + o.x * e, Math.max(F.y + o.y * e - 6.5 * e * e, .04), F.z + o.z * e); o.m.rotation.set(o.g + e * 9, e * 5, o.g); o.m.scale.setScalar(clamp((.75 - e) / .3)); } });
  }

  // HAZ DE NIVEL: la columna dorada de subir de nivel; `sube` (claves, altura en u) manda hasta dónde llega: puede quedarse a la mitad
  function capaHazNivel(c) {
    const R = c.radio ?? .8, U = { h: { value: 0 }, t: { value: 0 }, o: { value: 1 } }, r = rnd(6), N = 60, g = new THREE.Group(); api.scene.add(g);
    const fr = `varying vec2 w; uniform float h, t, o; void main(){ float y = w.y * 1.; float ra = .55 + .45 * sin(w.x * 62.8 + sin(w.x * 25.1) * 3. + t * 2.5); float bo = smoothstep(1., .9, y) ; float fi = exp(-pow((1. - y) * h * 5., 2.)); float a = o * bo * (.20 + .34 * ra * (1. - y * .6) + .8 * fi); gl_FragColor = vec4(mix(vec3(1., .56, .05), vec3(1., .86, .42), fi) * a, a);
#include <colorspace_fragment>
}`, mat = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, vertexShader: 'varying vec2 w; void main(){ w = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: fr });
    const ci = new THREE.Mesh(new THREE.CylinderGeometry(R, R, 1, 64, 1, true).translate(0, .5, 0), mat); g.add(ci);
    const an = new THREE.Mesh(new THREE.RingGeometry(R * .2, R * 1.25, 64).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffcf62', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 })); an.position.y = .04; g.add(an);
    const pg = new THREE.BufferGeometry(), pp = new Float32Array(N * 3); pg.setAttribute('position', new THREE.BufferAttribute(pp, 3)); const pt = new THREE.Points(pg, new THREE.PointsMaterial({ color: '#ffe9a6', size: c.chispa ?? .07, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); pt.frustumCulled = false; g.add(pt); const q = Array.from({ length: N }, () => [r() * 6.28, r(), .5 + r() * .9]);
    const luz = new THREE.PointLight('#ffce6a', 0, 6, 1.5); g.add(luz);
    actualizables.push(t => { const h = claves(c.sube, t, 0), o = claves(c.op, t, 1); g.visible = h > .01 && o > .01; luz.intensity = g.visible ? (c.luz ?? 2.2) * o : 0; if (!g.visible) return; const y = suelo(c.u, c.v); g.position.set(X(c.u), y, Z(c.v)); U.h.value = h; U.t.value = t; U.o.value = o; ci.scale.y = h; an.material.opacity = (c.disco ?? .16) * o; luz.position.y = h * .6;
      for (let i = 0; i < N; i++) { const [a, f, v] = q[i], k = (f + t * v * .8) % 1; pp[i * 3] = Math.cos(a + t) * R * .92; pp[i * 3 + 1] = k * h; pp[i * 3 + 2] = Math.sin(a + t) * R * .92; } pg.attributes.position.needsUpdate = true; pt.material.opacity = o; });
  }
  // MONTÍCULO: nieve amontonada; tiembla, revienta y queda un cerco bajo
  function capaMonticulo(c) {
    const R = c.radio ?? .5, H = c.alto ?? .55, r = rnd(c.semilla || 3), g = new THREE.Group(); g.position.set(X(c.u), 0, Z(c.v)); api.scene.add(g); const co = new THREE.Color(c.color || '#f3f6fb');
    const geo = new THREE.SphereGeometry(1, 40, 18, 0, 6.283, 0, 1.571), P = geo.attributes.position, f = [r() * 6, r() * 6, r() * 6], base = new Float32Array(P.array.length);
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), a = Math.atan2(z, x), k = 1 + .11 * Math.sin(a * 2 + f[0]) + .035 * Math.sin(a * 3 + f[1]) + .02 * Math.sin(y * 4 + a + f[2]); const l = Math.hypot(x, z), kk = 1 + (k - 1) * l, yy = Math.pow(Math.max(y, 0), 1.35), bu = 1 + .20 * Math.sin(x * 2.9 + f[0]) * Math.cos(z * 2.6 + f[1]) + .09 * Math.sin(x * 5.5 + z * 4.7 + f[2]); base[i * 3] = (x * kk + .26 * yy * Math.cos(f[0])) * R; base[i * 3 + 1] = yy * H * .86 * bu; base[i * 3 + 2] = (z * kk * (1 + .12 * x) + .26 * yy * Math.sin(f[0])) * R; }      // cumbre ladeada y con bultos: el alto NO depende del ángulo (si no, el polo saca un pico)
    const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map: grano('#ffffff', '#e6edf6'), color: co, emissive: '#5f7fae', emissiveIntensity: .22 })); g.add(m);
    const N = 34, tr = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(R * .13), m.material, N), q = Array.from({ length: N }, () => ({ a: r() * 6.283, v: .5 + r() * 1.7, y: 1.4 + r() * 2.6, e: .4 + r() * 1.1, g: r() * 6 })); tr.frustumCulled = false; g.add(tr); sombrea(g); const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E3 = new THREE.Euler(), p = V3(), sc = V3(); let ult = -9;
    actualizables.push(t => { const d = t - (c.brota ?? 1e9), k = clamp(d / .28), s = k * k * (3 - 2 * k), tm = clamp(1 + d / (c.tiembla ?? .5)) * (d < 0 ? 1 : 0); g.visible = t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9); if (!g.visible) return; g.position.y = suelo(c.u, c.v); m.rotation.z = Math.sin(t * 46) * .035 * tm; m.position.x = Math.sin(t * 39) * R * .03 * tm;
      if (s !== ult) { ult = s; for (let i = 0; i < P.count; i++) { const x = base[i * 3], y = base[i * 3 + 1], z = base[i * 3 + 2], l = Math.hypot(x, z) / R, hueco = Math.exp(-l * l * 5); P.setXYZ(i, x * (1 + .34 * s), y * (1 - .74 * s) * (1 - hueco * .85 * s) + .005, z * (1 + .34 * s)); } P.needsUpdate = true; geo.computeVertexNormals(); }
      tr.visible = d > 0; if (d > 0) { q.forEach((o, i) => { const l = R * .4 + o.v * Math.min(d, .8), y = Math.max(H * .5 + o.y * d - 5.5 * d * d, .02); p.set(Math.cos(o.a) * l, y, Math.sin(o.a) * l); Q.setFromEuler(E3.set(o.g + d * 7 * (d < .8 ? 1 : 0), o.g, 0)); tr.setMatrixAt(i, M4.compose(p, Q, sc.setScalar(o.e * clamp((1.6 - d) / .5)))); }); tr.instanceMatrix.needsUpdate = true; } });
  }

  // TORRE: monedas que caen y se apilan; `cuenta` (claves) dice cuántas van
  function capaTorre(c) {
    const R = c.radio ?? .4, h = R * .2, n = c.n ?? 60, r = rnd(c.semilla || 5), mt = c.plata ? grano('#e3e9ee', '#8d99a3') : c.cobre ? grano('#d98452', '#8a4522') : grano('#f3c34a', '#b97e17');
    const perf = [[0, .5], [.72, .5], [.76, .36], [.9, .36], [.94, .5], [.98, .46], [1, .3], [1, -.3], [.98, -.46], [.94, -.5], [0, -.5]].map(([x, y]) => new THREE.Vector2(x * R, y * h)), geo = new THREE.LatheGeometry(perf.reverse(), 40), im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ map: mt, roughness: .3, metalness: .35, emissive: c.plata ? '#39424a' : c.cobre ? '#4a1e08' : '#6b4300', emissiveIntensity: .25 }), n); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; api.scene.add(im);
    const q = Array.from({ length: n }, () => ({ x: (r() - .5) * R * .13, z: (r() - .5) * R * .13, g: r() * 6.28 })), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), p = V3(), sc = V3(), E3 = new THREE.Euler(); if (c.ancla) api.anclasDef[c.ancla] = () => p0.clone().add(V3(0, hoy * h, 0)); const p0 = V3(X(c.u), 0, Z(c.v)); let hoy = 0;
    actualizables.push(t => { hoy = claves(c.cuenta, t, 0); p0.y = suelo(c.u, c.v) + claves(c.dy, t, 0); q.forEach((o, i) => { const k = clamp(hoy - i), y = (i + .5) * h + (1 - k * k) * 2.2; p.set(p0.x + o.x, p0.y + y, p0.z + o.z); Q.setFromEuler(E3.set((1 - k) * 1.1, o.g, 0)); im.setMatrixAt(i, M4.compose(p, Q, sc.setScalar(hoy > i ? 1 : 0))); }); im.instanceMatrix.needsUpdate = true; });
  }

  // BULTO: algo camina debajo del papel del mapa (el gato bajo la sábana)
  async function capaBulto(c) {
    const R = c.radio ?? 1, map = await textura(c.mapa), A = 48, B = 14, pos = [], uv = [], col = [], idx = [], dat = []; for (let j = 0; j <= B; j++) for (let i = 0; i <= A; i++) { const s = j / B, a = i / A * 6.283185; dat.push([Math.cos(a) * s * R, Math.sin(a) * s * R, s, a]); pos.push(0, 0, 0); uv.push(0, 0); col.push(1, 1, 1, clamp((1 - s) * 5)); if (j < B && i < A) { const q = j * (A + 1) + i; idx.push(q, q + 1, q + A + 1, q + 1, q + A + 2, q + A + 1); } }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 4)); geo.setIndex(idx); const P = geo.attributes.position, U = geo.attributes.uv, m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map, vertexColors: true, transparent: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; api.scene.add(m); const K = c.ruta;
    actualizables.push(t => { const h = claves(c.alto, t, 0); m.visible = h > .004 && t >= K[0][0] - 1; if (!m.visible) return; let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const k = clamp((t - K[i][0]) / Math.max(K[i + 1][0] - K[i][0], 1e-6)), x0 = X(K[i][1] + (K[i + 1][1] - K[i][1]) * k), z0 = Z(K[i][2] + (K[i + 1][2] - K[i][2]) * k), an = Math.atan2(X(K[i + 1][1]) - X(K[i][1]), Z(K[i + 1][2]) - Z(K[i][2])), sx = Math.sin(an), cx = Math.cos(an), y0 = suelo(x0 / MAPA + .5, z0 / api.D + .5);
      dat.forEach(([x, z, s], q) => { const lo = x * sx + z * cx, la = x * cx - z * sx, w = 1 - s * s, paso = 1 + .10 * Math.sin(t * 13 + lo * 3 / R) , joroba = Math.exp(-(Math.pow((lo - R * .12) / (R * .42), 2) + Math.pow(la / (R * .27), 2))) + .55 * Math.exp(-(Math.pow((lo - R * .52) / (R * .17), 2) + Math.pow(la / (R * .17), 2))), arr = .05 * Math.sin(la * 9 / R + lo * 4 / R) * Math.exp(-lo * lo / (R * R) * 2); P.setXYZ(q, x0 + x, y0 + .02 + h * Math.max(0, (joroba * paso + arr) * w), z0 + z); U.setXY(q, (x0 + x) / MAPA + .5, 1 - ((z0 + z) / api.D + .5)); }); P.needsUpdate = U.needsUpdate = true; geo.computeVertexNormals(); });
  }
  // OJOS: se abren de rendija, parpadean y siguen al que pasa
  function capaOjos(c) {
    const T = c.tam ?? .16, mt = new THREE.MeshStandardMaterial({ color: '#3a2200', emissive: c.color || '#e08a00', emissiveIntensity: .95, roughness: .25 }), ne = new THREE.MeshBasicMaterial({ color: '#0a0400' }), br = new THREE.MeshBasicMaterial({ color: '#fff3c4' }), K = c.mira;
    const cv = document.createElement('canvas'); cv.width = 128; cv.height = 80; { const x = cv.getContext('2d'); x.scale(1, .625); const gr = x.createRadialGradient(64, 64, 8, 64, 64, 62); gr.addColorStop(0, 'rgba(4,8,3,.96)'); gr.addColorStop(.6, 'rgba(4,8,3,.86)'); gr.addColorStop(1, 'rgba(4,8,3,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); }
    const hu = new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(cv), transparent: true, depthWrite: false });      // el hueco oscuro entre las hojas
    const ps = c.pares.map(([u, v, y, t0], i) => { const g = new THREE.Group(), os = [], h = new THREE.Mesh(new THREE.PlaneGeometry(T * 4.6, T * 2.9), hu); h.position.z = -T * .12; g.add(h); for (const s of [-1, 1]) { const o = new THREE.Group(), e = new THREE.Mesh(new THREE.SphereGeometry(T * .5, 24, 16).scale(1, .74, .5), mt), p = new THREE.Mesh(new THREE.SphereGeometry(T * .2, 14, 12).scale(.62, 1.62, .5), ne), b = new THREE.Mesh(new THREE.SphereGeometry(T * .065, 8, 6), br); p.position.z = T * .20; b.position.set(T * .14, T * .15, T * .235); o.add(e, p, b); o.position.x = s * T * .78; o.rotation.z = s * .20; g.add(o); os.push(o); } api.scene.add(g); return { g, os, h, u, v, y, t0, f: i * 1.7 }; }), P = V3(), P2 = V3();
    actualizables.push(t => { let i = 0; if (K) { while (i < K.length - 2 && t > K[i + 1][0]) i++; const k = clamp((t - K[i][0]) / Math.max(K[i + 1][0] - K[i][0], 1e-6)); P.set(X(K[i][1] + (K[i + 1][1] - K[i][1]) * k), 1, Z(K[i][2] + (K[i + 1][2] - K[i][2]) * k)); }
      for (const p of ps) { const d = t - p.t0; p.g.visible = d > 0 && t < (c.t1 ?? 1e9); if (!p.g.visible) continue; const ab = clamp(d / .22) * (1 - .94 * Math.exp(-Math.pow(((d + p.f) % 2.3 - 1.2) / .06, 2))); p.g.position.set(X(p.u), suelo(p.u, p.v) + p.y, Z(p.v)); if (K) { P2.copy(P).lerp(api.camera.position, .6); p.g.lookAt(P2); } p.h.scale.setScalar(Math.max(clamp(d / .3), .01)); p.os.forEach(o => { o.scale.y = Math.max(ab, .05); }); } });
  }
  function capaVueloMoneda(c) {
    const R = c.radio ?? .3, g = new THREE.Mesh(new THREE.CylinderGeometry(R, R, R * .2, 40), new THREE.MeshStandardMaterial({ map: c.plata ? grano('#e3e9ee', '#8d99a3') : grano('#f3c34a', '#b97e17'), roughness: .3, metalness: .35, emissive: c.plata ? '#39424a' : '#6b4300', emissiveIntensity: .25 })); g.castShadow = g.receiveShadow = true; g.frustumCulled = false; api.scene.add(g); if (c.ancla) api.anclasDef[c.ancla] = () => g.position.clone().add(V3(0, R, 0));
    actualizables.push(t => { const d = t - c.t0, k = clamp(d / c.dur); g.visible = d >= 0 && t < (c.t1 ?? 1e9); if (!g.visible) return; const u = c.de[0] + (c.a[0] - c.de[0]) * k, v = c.de[1] + (c.a[1] - c.de[1]) * k; g.position.set(X(u), suelo(u, v) + c.de[2] + (c.a[2] - c.de[2]) * k + (c.alto ?? 1) * 4 * k * (1 - k) + R * .1, Z(v)); g.rotation.set(k < 1 ? k * 12.566 : 0, k * 5, 0); });
  }
  return { vuelo_moneda: capaVueloMoneda, ojos_selva: capaOjos, monticulo: capaMonticulo, torre: capaTorre, bulto: capaBulto, dardo: capaDardo, haz_nivel: capaHazNivel, papel_roto: capaPapelRoto, surco_tierra: capaSurcoTierra, en_mano: capaEnMano, balanza: capaBalanza, liquen: capaLiquen, monton: capaMonton, raicillas: capaRaicillas, lingotes: capaLingotes, al_caldero: capaAlCaldero, metal_ruta: capaMetalRuta, letras_metal: capaLetrasMetal, moneda: capaMoneda };
}
