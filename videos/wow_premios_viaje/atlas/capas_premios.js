// Capas propias de wow_premios_viaje (Gavilán, 21-dic-2026). Opt-in: escena.modulos = [..., "/videos/wow_premios_viaje/atlas/capas_premios.js"].
//   mar        el papel se moja: mar con oleaje que rompe en la orilla del relieve, estelas y lomo de agua alrededor de `bulto`
//   salpica    corona de gotas y bruma (t0)            escurre   agua que chorrea de alguien que sale del mar (sigue)
//   tela_ruta  faja que se desenrolla sobre tierra y mar: la tela ES la ruta      signo_cae   el «!» amarillo de misión que salta y se cae
//   salva   fogonazo y humo de los cañones de un barco (saludo)
//   once_huellas   pisadas de bota que se imprimen en la tierra; una se convierte en zarpa de fúrbolg
//   pliego   hoja de mapa puesta encima de otra que se enrolla de lado y descubre la de abajo
//   brujula   brújula de latón con cristal: tapa que se abre, aguja, y la sombra del tiempo de reutilización que barre la esfera
//   brillo_cofre   luz y chispas de oro que salen de un cofre al abrirse
//   letrero_playa   tablón de madera con texto pintado que se clava en la arena
export function registrar(api) {
  const { THREE, MAPA, claves, rnd, clamp, P, cargarImg, actualizables, anclasDef } = api;
  const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), col = h => new THREE.Color(h);
  const punto = (k, t) => { let i = 0; while (i < k.length - 2 && t > k[i + 1][0]) i++; const s = clamp((t - k[i][0]) / Math.max(k[i + 1][0] - k[i][0], 1e-6));
    return [k[i][1] + (k[i + 1][1] - k[i][1]) * s, k[i][2] + (k[i + 1][2] - k[i][2]) * s]; };
  const xz = (u, v) => [(u - .5) * MAPA, (v - .5) * api.D];

  // ------------------------------------------------------------------------------------------------ mar
  // c: altura (png del relieve), relieve (claves, igual que el mapa), nivel (claves, y del agua), abre (claves: radio mojado desde u,v), op,
  //    bulto {cierra (1; 2 = la espuma ocupa la mitad), sigue [[t,u,v]], lomo (claves, alto), estela (claves 0-1), radio}, hondo, claro, cielo, espuma, oleaje
  async function capaMar(c) {
    const im = await cargarImg(c.altura), cv = document.createElement('canvas'); cv.width = 2048; cv.height = Math.round(2048 * im.height / im.width); cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height);
    const tA = new THREE.CanvasTexture(cv); tA.flipY = false; tA.colorSpace = THREE.NoColorSpace; tA.minFilter = THREE.LinearFilter; tA.generateMipmaps = false;
    const [cx, cz] = xz(c.u, c.v), n = c.segs || 300, R = c.radio || 95, geo = new THREE.PlaneGeometry(2, 2, n, n); geo.rotateX(-Math.PI / 2);
    const ps = geo.attributes.position, est = s => Math.sign(s) * R * (.06 * Math.abs(s) + .94 * Math.pow(Math.abs(s), 3.2));     // malla fina cerca del sujeto, gruesa al horizonte
    for (let i = 0; i < ps.count; i++) { ps.setX(i, cx + est(ps.getX(i))); ps.setZ(i, cz + est(ps.getZ(i))); }
    const u = { tAlt: { value: tA }, mT: { value: 0 }, mNiv: { value: 0 }, mRel: { value: 1 }, mTam: { value: new THREE.Vector2(MAPA, api.D) }, mCen: { value: V3(cx, cz, 0) }, mOp: { value: 1 }, mOl: { value: c.oleaje ?? 1 },
                mB: { value: new THREE.Vector4(0, 0, 0, c.bulto?.radio ?? .9) }, mE: { value: 0 }, mEz: { value: c.bulto?.cierra ?? 1 }, mHo: { value: col(c.hondo || '#0d4a5c') }, mCl: { value: col(c.claro || '#38a7a0') }, mCi: { value: col(c.cielo || '#d9b99a') }, mEs: { value: col(c.espuma || '#f4f1e6') } };
    const FN = `
      uniform sampler2D tAlt; uniform float mT, mNiv, mRel, mOp, mE, mOl, mEz; uniform vec2 mTam; uniform vec3 mCen, mHo, mCl, mCi, mEs; uniform vec4 mB;
      float mH2(vec2 p) { p = fract(p * vec2(.1031, .1030)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y) * p.x * 1.7 + p.y); }
      float mN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(mH2(i), mH2(i + vec2(1, 0)), f.x), mix(mH2(i + vec2(0, 1)), mH2(i + vec2(1, 1)), f.x), f.y); }
      float mF(vec2 p) { return mN(p) * .55 + mN(p * 2.1 + 5.3) * .29 + mN(p * 4.3 + 1.7) * .16; }
      float mFondo(vec2 w) { vec2 q = w / mTam + .5; if (q.x < 0. || q.y < 0. || q.x > 1. || q.y > 1.) return 0.; return texture2D(tAlt, q).r * mRel; }
      float mOla(vec2 p, float hon) {
        float k = mOl * smoothstep(.0, .22, hon), h = .030 * sin(dot(p, vec2(.92, -.38)) * 2.1 + mT * 1.25) + .022 * sin(dot(p, vec2(.55, .83)) * 3.3 - mT * 1.6) + .013 * sin(dot(p, vec2(-.8, .6)) * 6.1 + mT * 2.3) + (mF(p * 1.6 + mT * .25) - .5) * .05;
        float d = length(p - mB.xy) * mEz;
        h = h * k + mB.z * exp(-d * d / (mB.w * mB.w)) + mE * .075 * sin(d * 5.2 - mT * 7.) * exp(-d * .62) * smoothstep(.35, 1., d) * smoothstep(0., .1, hon);
        return h; }`;
    const mat = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .34, metalness: 0, transparent: true });
    mat.onBeforeCompile = sh => {
      Object.assign(sh.uniforms, u);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMar;' + FN)
        .replace('#include <begin_vertex>', `vec3 transformed = position; { float hon = mNiv - mFondo(position.xz); transformed.y = mNiv + mOla(position.xz, hon); } vMar = transformed;`);
      sh.fragmentShader = sh.fragmentShader.replace('#include <map_pars_fragment>', '#include <map_pars_fragment>\nvarying vec3 vMar;' + FN + '\nfloat mEspuma;')
        .replace('#include <map_fragment>', `
          vec2 mp = vMar.xz; float hon = mNiv - mFondo(mp), rr = length(mp - mCen.xy) + (mF(mp * .35) - .5) * mCen.z * .5;
          float moja = 1. - smoothstep(mCen.z * .88, mCen.z, rr); if (moja < .004 || hon < -.03) discard;
          float mr = mF(mp * 5.5 + vec2(mT * .20, -mT * .13)), mr2 = mF(mp * 13. - mT * .3), d = length(mp - mB.xy) * mEz;
          float lam = hon + .035 * sin(mT * 1.5 + mF(mp * .9) * 7.) - .045;                                    // la lámina que sube y baja por la arena
          float orilla = (1. - smoothstep(0., .075, abs(lam))) * smoothstep(.30, .62, mr2 * .5 + mr * .6);
          float linea = smoothstep(.80, .98, sin(hon * 34. - mT * 1.5 + mF(mp * 1.4) * 6.)) * (1. - smoothstep(.05, .24, hon)) * smoothstep(.42, .66, mr);      // olas que llegan
          float cresta = smoothstep(.62, .80, mF(mp * 1.6 + mT * .25)) * smoothstep(.50, .74, mr2) * .55 * smoothstep(.1, .3, hon);
          float hervor = mE * (smoothstep(1.25, .35, d) * smoothstep(.34, .60, mr) + .8 * smoothstep(.55, .95, sin(d * 5.2 - mT * 7.)) * exp(-d * .8) * smoothstep(.40, .65, mr2));
          float mojando = smoothstep(mCen.z * .80, mCen.z * .95, rr) * step(mCen.z, 80.) * smoothstep(.35, .6, mr);
          mEspuma = clamp(orilla + linea * .8 + cresta + hervor + mojando, 0., 1.);
          diffuseColor.rgb = mix(mCl, mHo, smoothstep(.02, .30, hon) * .86 + .14 * mr);
          diffuseColor.rgb = mix(diffuseColor.rgb, mEs, mEspuma);
          diffuseColor.a = mOp * moja * max(mix(.50, .97, smoothstep(.0, .26, hon)) * smoothstep(-.03, .035, hon + .02), mEspuma * .95);`)
        .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = mix(roughness, .95, mEspuma);')
        .replace('#include <normal_fragment_maps>', `
          { float e = .035; vec2 q = vMar.xz; float l = length(vViewPosition), fi = clamp(9. / l, .15, 1.);
            #define mZ(o) (mOla(q + o, hon) + fi * (.020 * mF((q + o) * 7. + mT * .5) + .010 * mF((q + o) * 17. - mT * .7)))
            float h0 = mZ(vec2(0.)); vec3 nW = normalize(vec3(h0 - mZ(vec2(e, 0.)), e, h0 - mZ(vec2(0., e)))); normal = normalize((viewMatrix * vec4(nW, 0.)).xyz); }`)
        .replace('#include <emissivemap_fragment>', `{ float fr = pow(1. - clamp(dot(normal, normalize(vViewPosition)), 0., 1.), 4.); totalEmissiveRadiance += mCi * fr * .55 * (1. - mEspuma); }`);
    };
    mat.customProgramCacheKey = () => 'mar_premios';
    const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.receiveShadow = true; m.renderOrder = 2; api.scene.add(m);
    actualizables.push(t => {
      u.mT.value = t; u.mNiv.value = claves(c.nivel, t, .3); u.mRel.value = claves(c.relieve, t, 1); u.mCen.value.z = claves(c.abre, t, 400); u.mOp.value = claves(c.op, t, 1); m.visible = u.mOp.value > .003 && u.mCen.value.z > .01;
      if (c.bulto) { const [x, z] = xz(...punto(c.bulto.sigue, t)); u.mB.value.set(x, z, claves(c.bulto.lomo, t, 0), claves(c.bulto.radio, t, .9)); u.mE.value = claves(c.bulto.estela, t, 0); }
    });
  }

  // ------------------------------------------------------------------------------------------------ gotas (puntos con peso)
  const gotaMat = (color, op) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uE: { value: api.H / 2 }, uC: { value: col(color) }, uO: { value: op } },
    vertexShader: `attribute float aT, aO; varying float vO; uniform float uE; void main() { vO = aO; vec4 q = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * q; gl_PointSize = clamp(aT * uE * projectionMatrix[1][1] / -q.z, 0., 400.); }`,
    fragmentShader: `varying float vO; uniform vec3 uC; uniform float uO; void main() { float r = length(gl_PointCoord - .5) * 2.; float a = (1. - smoothstep(.25, 1., r)) * vO * uO; if (a < .004) discard; gl_FragColor = vec4(uC, a); }` });
  function nube(n, color, op) {
    const g = new THREE.BufferGeometry(), p = new Float32Array(n * 3), a = new Float32Array(n), o = new Float32Array(n);
    g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('aT', new THREE.BufferAttribute(a, 1)); g.setAttribute('aO', new THREE.BufferAttribute(o, 1));
    const m = new THREE.Points(g, gotaMat(color, op)); m.frustumCulled = false; m.renderOrder = 7; api.scene.add(m); return { m, g, p, a, o };
  }
  // c: u, v, y (nivel), t0, n, radio, alto, dur, tam, color, bruma (n.º de bocanadas)
  function capaSalpica(c0) { (c0.golpes || [{}]).forEach((g, i) => estallido({ semilla: 5 + i * 3, ...c0, ...g })); }      // `golpes`: varios estallidos de la misma acción
  function estallido(c) {
    const n = c.n || 700, q = nube(n, c.color || '#eef4f0', c.op ?? .9), b = nube(c.bruma ?? 60, c.colorBruma || '#e6ddcf', c.opBruma ?? .22), r = rnd(c.semilla || 5), G = c.g ?? 5.2, [x0, z0] = xz(c.u, c.v), al = c.alto ?? 2;
    const L = Array.from({ length: n }, () => ({ a: r() * 6.283, d: .55 + r() * .5, v: Math.sqrt(2 * G * al) * (.25 + .75 * Math.pow(r(), 1.6)), h: (.15 + r() * .75), e: r() * (c.reparte ?? .35), t: (c.tam ?? .035) * (.35 + r() * 1.2) }));
    const B = Array.from({ length: b.a.length }, () => ({ a: r() * 6.283, d: .3 + r() * .9, v: .35 + r() * .9, t: .5 + r() * .8, e: r() * .5 }));
    actualizables.push(t => {
      const s0 = t - c.t0, vis = s0 > 0 && s0 < (c.dur ?? 3.2); q.m.visible = b.m.visible = vis; if (!vis) return; const R = c.radio ?? .7, y0 = c.y ?? .3;
      L.forEach((g, i) => { const s = s0 - g.e, y = g.v * s - G * s * s / 2, ok = s > 0 && y > -.05, d = R * g.d + g.h * s; q.p[i * 3] = x0 + Math.cos(g.a) * d; q.p[i * 3 + 1] = y0 + y; q.p[i * 3 + 2] = z0 + Math.sin(g.a) * d; q.a[i] = ok ? g.t : 0; q.o[i] = ok ? 1 : 0; });
      B.forEach((g, i) => { const s = Math.max(s0 - g.e, 0), k = s / (c.dur ?? 3.2); b.p[i * 3] = x0 + Math.cos(g.a) * (R * g.d + s * .35); b.p[i * 3 + 1] = y0 + .12 + g.v * al * .55 * (1 - Math.exp(-s * 2.4)); b.p[i * 3 + 2] = z0 + Math.sin(g.a) * (R * g.d + s * .35); b.a[i] = g.t * (.5 + s * .5); b.o[i] = s > 0 ? Math.sin(Math.PI * Math.min(1, Math.pow(k, .55))) : 0; });
      for (const w of [q, b]) for (const k of ['position', 'aT', 'aO']) w.g.attributes[k].needsUpdate = true;
    });
  }
  // c: sigue [[t,u,v]], y (nivel), alto, ancho, t0, t1, n, op (claves)
  function capaEscurre(c) {
    const n = c.n || 420, q = nube(n, c.color || '#e8f1ef', 1), r = rnd(c.semilla || 9), G = 5.2;
    const L = Array.from({ length: n }, () => ({ a: r() * 6.283, d: Math.sqrt(r()), h: .25 + .75 * r(), f: r(), t: (c.tam ?? .022) * (.4 + r()) }));
    actualizables.push(t => {
      const op = claves(c.op, t, 1), vis = t > c.t0 && t < c.t1 && op > .01; q.m.visible = vis; if (!vis) return; const [x, z] = xz(...punto(c.sigue, t)), y0 = c.y ?? .3, al = claves(c.alto, t, 2);
      L.forEach((g, i) => { const H = g.h * al, T = Math.sqrt(2 * H / G) + .05, s = ((t * 1.0 / T + g.f) % 1) * T; q.p[i * 3] = x + Math.cos(g.a) * g.d * (c.ancho ?? .5); q.p[i * 3 + 1] = y0 + H - G * s * s / 2; q.p[i * 3 + 2] = z + Math.sin(g.a) * g.d * (c.ancho ?? .5) * .7; q.a[i] = g.t; q.o[i] = op * .85; });
      for (const k of ['position', 'aT', 'aO']) q.g.attributes[k].needsUpdate = true;
    });
  }

  // ------------------------------------------------------------------------------------------------ letrero
  async function capaLetreroPlaya(c) {
    const f = new FontFace('FrizP', 'url(/videos/_kit_atlas3d/wx/fonts/frizqt__.ttf)'); await f.load(); document.fonts.add(f);
    const w = 1024, h = Math.round(1024 * (c.alto / c.ancho)), cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d'), r = rnd(4);
    const mad = c.madera ? await cargarImg(c.madera) : null; g.fillStyle = '#7a5532'; g.fillRect(0, 0, w, h); if (mad) { g.globalAlpha = .95; g.drawImage(mad, 0, 0, w, h); g.globalAlpha = 1; }
    for (let i = 0; i < 260; i++) { const y = r() * h; g.strokeStyle = `rgba(${r() < .5 ? '30,16,6' : '190,140,90'},${.05 + r() * .13})`; g.lineWidth = 1 + r() * 3; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + r() * 14 - 7, w * .7, y + r() * 14 - 7, w, y + r() * 10 - 5); g.stroke(); }
    g.fillStyle = 'rgba(20,10,4,.75)'; g.fillRect(0, h * .5 - 3, w, 6); g.textAlign = 'center'; g.textBaseline = 'middle';
    for (const [tx, y, px, co] of c.lineas) { g.font = `${px}px FrizP`; g.lineWidth = px * .16; g.strokeStyle = 'rgba(25,12,4,.9)'; g.lineJoin = 'round'; g.strokeText(tx, w / 2, y * h); g.fillStyle = co; g.fillText(tx, w / 2, y * h); }
    const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 16;
    const lado = new THREE.MeshStandardMaterial({ color: '#4c3420', roughness: 1 }), cara = new THREE.MeshStandardMaterial({ map: tx, roughness: .95 });
    const gr = new THREE.Group(), e = .035, tab = new THREE.Mesh(new THREE.BoxGeometry(c.ancho, c.alto, e), [lado, lado, lado, lado, cara, lado]); tab.position.y = c.poste + c.alto / 2; gr.add(tab);
    for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.022, .027, c.poste + c.alto + .25, 9), lado); p.position.set(s * c.ancho * .36, (c.poste + c.alto) / 2 - .10, -e * .9); p.rotation.z = s * .02; gr.add(p); }
    gr.traverse(o => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); tab.receiveShadow = false; api.scene.add(gr);      // sin sombra de palmera sobre las letras: se tienen que leer
    const som = c.sombra ? discoSombra(c.ancho * .62, .17, 0) : null; if (som) api.scene.add(som);
    if (c.ancla) anclasDef[c.ancla] = () => gr.position.clone().add(V3(0, c.poste + c.alto * 1.1, 0));
    actualizables.push(t => { const s = t - c.t0; if (som) { som.visible = s > .1 && t <= (c.t1 ?? 1e9); som.position.copy(P(c.u, c.v, .012)); som.rotation.y = claves(c.giro, t, 0) * Math.PI / 180; som.material.opacity = c.sombra * clamp((s - .1) * 8); som.scale.setScalar(claves(c.zoom, t, 1)); } gr.visible = s >= 0 && t <= (c.t1 ?? 1e9); if (!gr.visible) return; const k = clamp(s / .22), rb = s > .22 ? Math.exp(-(s - .22) * 6) * Math.sin((s - .22) * 24) : 0;
      gr.position.copy(P(c.u, c.v, (1 - k * k) * 1.3)); gr.rotation.set(rb * .10, claves(c.giro, t, 0) * Math.PI / 180, rb * .05 + (c.ladea ?? 0) * Math.PI / 180); gr.scale.setScalar(claves(c.zoom, t, 1)); });
  }
  // ------------------------------------------------------------------------------------------------ servir la mesa
  // piezas que salen de una mano, dan una vuelta en el aire y se posan:  gltf, ancho|alto, mano [u, v, y], vuelo (s), piezas [{t, u, v, y, giro}], t1, zoom
  // sombra de contacto: disco oscuro y difuso que se posa donde algo toca la mesa o la arena
  let _txSombra = null;
  function discoSombra(rx, rz, op) {
    if (!_txSombra) { const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d'), k = g.createRadialGradient(64, 64, 4, 64, 64, 62); k.addColorStop(0, 'rgba(14,8,4,1)'); k.addColorStop(.45, 'rgba(14,8,4,.62)'); k.addColorStop(1, 'rgba(14,8,4,0)'); g.fillStyle = k; g.fillRect(0, 0, 128, 128); _txSombra = new THREE.CanvasTexture(cv); }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(rx * 2, rz * 2).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: _txSombra, transparent: true, depthWrite: false, opacity: op, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 })); m.renderOrder = 3; return m;
  }
  async function capaSirve(c) {
    const g = await new api.GLTFLoader().loadAsync(c.gltf), caja = new THREE.Box3().setFromObject(g.scene), s = caja.getSize(V3()), e = c.ancho ? c.ancho / Math.max(s.x, s.z) : c.alto / s.y, [mx, mz] = xz(c.mano[0], c.mano[1]);
    c.piezas.forEach((p, i) => {
      const o = g.scene.clone(true), eje = new THREE.Group(), r = new THREE.Group(); o.traverse(q => { if (q.isMesh) { q.castShadow = q.receiveShadow = true; if (q.material.map) q.material.map.colorSpace = THREE.SRGBColorSpace; } });
      const mid = (caja.min.y + caja.max.y) / 2; o.position.set(-(caja.min.x + caja.max.x) / 2 * e, -mid * e, -(caja.min.z + caja.max.z) / 2 * e); o.scale.multiplyScalar(e); eje.add(o); eje.position.y = s.y * e / 2; r.add(eje); api.scene.add(r);
      const [x, z] = xz(p.u, p.v), T = c.vuelo ?? .42, som = c.sombra ? discoSombra(s.x * e * .66 + .012, s.z * e * .66 + .012, 0) : null; if (som) { som.position.set(x, p.y + .006, z); som.rotation.y = p.giro * Math.PI / 180; api.scene.add(som); }
      actualizables.push(t => { const k0 = (t - p.t) / T; r.visible = k0 >= 0 && t <= (c.t1 ?? 1e9); if (som) { som.visible = r.visible; som.material.opacity = c.sombra * clamp((k0 - .55) / .45); som.scale.setScalar(claves(c.zoom, t, 1) * (1.5 - .5 * clamp(k0))); } if (!r.visible) return; const k = clamp(k0), d = t - p.t - T, bote = d > 0 ? Math.abs(Math.sin(d * 13)) * Math.exp(-d * 11) * .05 : 0;
        r.position.set(mx + (x - mx) * k, c.mano[2] + (p.y - c.mano[2]) * k + 4 * (c.arco ?? .30) * k * (1 - k) + bote, mz + (z - mz) * k); r.rotation.y = p.giro * Math.PI / 180 + (1 - k) * 3; eje.rotation.z = (1 - k) * -6.283; r.scale.setScalar(claves(c.zoom, t, 1) * clamp(.25 + k0 * 5)); });
    });
  }
  // ------------------------------------------------------------------------------------------------ la faja que es la ruta
  // ruta [[u, v, alza]], avance (claves 0-1), ancho, grosor, color, borde, hilo, letra, nivel (claves, y del agua), t0, op, vuelo (claves: cuánto ondea la punta), ancla
  async function capaTelaRuta(c) {
    const f = new FontFace('FrizP', 'url(/videos/_kit_atlas3d/wx/fonts/frizqt__.ttf)'); await f.load(); document.fonts.add(f);
    const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 512; const g = cv.getContext('2d'), r = rnd(6);
    g.fillStyle = c.color || '#7a1f2b'; g.fillRect(0, 0, 1024, 512);
    for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(${r() < .5 ? '20,4,8' : '255,190,170'},${r() * .05})`; g.fillRect(r() * 1024, 0, 1 + r() * 2, 512); }                      // trama
    for (const y of [26, 486]) { g.fillStyle = c.borde || '#c99a3f'; g.fillRect(0, y - 20, 1024, 40); g.fillStyle = 'rgba(60,34,8,.55)'; for (let x = 0; x < 1024; x += 16) g.fillRect(x, y - 20, 6, 40); g.fillStyle = 'rgba(255,240,190,.5)'; g.fillRect(0, y - 20, 1024, 5); }
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '250px FrizP'; g.lineWidth = 12; g.strokeStyle = 'rgba(50,8,10,.8)'; g.fillStyle = c.hilo || '#e2b95c';
    for (const x of [256, 768]) { g.save(); g.translate(x, 262); g.strokeText(c.letra || 'S', 0, 0); g.fillText(c.letra || 'S', 0, 0); g.lineWidth = 7; g.strokeStyle = c.hilo || '#e2b95c'; g.beginPath(); g.ellipse(0, -6, 150, 168, 0, 0, 7); g.stroke(); g.restore(); }
    const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.wrapS = THREE.RepeatWrapping; tx.anisotropy = 16;
    const K = c.ruta.map(q => V3(...(([x, z]) => [x, q[2] || 0, z])(xz(q[0], q[1])))), cur = new THREE.CatmullRomCurve3(K, false, 'centripetal'), M = 400, T = cur.getSpacedPoints(M), L = cur.getLength(), an = c.ancho ?? .34;
    const nx = c.segs || 520, nz = 12, geo = new THREE.PlaneGeometry(1, 1, nx, nz), ps = geo.attributes.position, uv = geo.attributes.uv;
    const mat = new THREE.MeshPhysicalMaterial({ map: tx, side: THREE.DoubleSide, roughness: .55, sheen: .6, sheenColor: col('#ffb9a0'), sheenRoughness: .4, transparent: true });
    const m = new THREE.Mesh(geo, mat); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.renderOrder = 4; api.scene.add(m);
    const ct = document.createElement('canvas'); ct.width = ct.height = 512; const gt = ct.getContext('2d'); gt.fillStyle = '#35090f'; gt.fillRect(0, 0, 512, 512); for (const [w, co] of [[17, c.color || '#7a1f2b'], [5, c.borde || '#c99a3f']]) { gt.lineWidth = w; gt.strokeStyle = co; gt.beginPath(); for (let a = 0; a < 6.283 * 9; a += .05) { const q = 10 + a * 4.25; gt[a ? 'lineTo' : 'moveTo'](256 + Math.cos(a) * q, 256 + Math.sin(a) * q); } gt.stroke(); }
    const tT = new THREE.CanvasTexture(ct); tT.colorSpace = THREE.SRGBColorSpace; tT.anisotropy = 16; const tapa = new THREE.MeshStandardMaterial({ map: tT, roughness: .8 });      // la tapa del rollo enseña las vueltas de la tela
    const tC = tx.clone(); tC.needsUpdate = true; tC.repeat.set(1, 1); const rollo = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, an, 28, 1), [new THREE.MeshPhysicalMaterial({ map: tC, roughness: .55, sheen: .6, sheenColor: col('#ffb9a0') }), tapa, tapa]);
    rollo.castShadow = true; api.scene.add(rollo);
    const en = s => { const k = clamp(s / L) * M, i = Math.min(M - 1, Math.floor(k)); return V3().lerpVectors(T[i], T[i + 1], k - i); }, dir = s => en(Math.min(L, s + .06)).sub(en(Math.max(0, s - .06))).setY(0).normalize();
    const S = Array.from({ length: nx + 1 }, () => ({})), punta = V3(); if (c.ancla) anclasDef[c.ancla] = () => punta.clone();
    actualizables.push(t => {
      const av = claves(c.avance, t, 0), op = claves(c.op, t, 1), ver = t >= c.t0 && av > .002 && op > .003; m.visible = ver; rollo.visible = ver; if (!ver) return; mat.opacity = op;
      const D0 = av * L, niv = claves(c.nivel, t, 0), vu = claves(c.vuelo, t, 0), R0 = c.grosor ?? .15, rr = Math.max(.012, R0 * Math.sqrt(Math.max(0, 1 - av)));
      for (let i = 0; i <= nx; i++) {
        const s = D0 * i / nx, p = en(s), d = dir(s), q = S[i], lib = vu * Math.pow(clamp(1 - (D0 - s) / 1.5), 1.5);
        const piso = Math.max(api.suelo(p.x / MAPA + .5, p.z / api.D + .5), niv) + .055 + (c.alza ?? 0) + p.y;
        q.x = p.x; q.z = p.z; q.lx = -d.z; q.lz = d.x; q.y = piso + .020 * Math.sin(s * 5.1 - t * 2.4) + .012 * Math.sin(s * 9.7 + t * 1.7) + lib * (.42 + .10 * Math.sin(s * 6 - t * 9)); q.s = s; q.o = .02 + lib * .12;
      }
      for (let j = 0, k = 0; j <= nz; j++) { const w = j / nz - .5; for (let i = 0; i <= nx; i++, k++) { const q = S[i], z = w * an * (1 - .10 * Math.sin(q.s * 2.3)), h = q.o * Math.sin(w * 9 + q.s * 3.4 - t * 2.2) - .02 * Math.abs(w) * 2;
        ps.setXYZ(k, q.x + q.lx * z, q.y + h, q.z + q.lz * z); uv.setXY(k, q.s / (an * 2), .5 - w); } }
      ps.needsUpdate = uv.needsUpdate = true; geo.computeVertexNormals();
      const e = S[nx]; punta.set(e.x, e.y + .1, e.z); rollo.visible = av < .995; rollo.scale.set(rr, 1, rr); rollo.position.set(e.x, e.y + rr * .9, e.z); rollo.rotation.set(0, 0, 0);
      const eje = V3(e.lx, 0, e.lz), giro = new THREE.Quaternion().setFromUnitVectors(V3(0, 1, 0), eje); rollo.quaternion.copy(giro).multiply(new THREE.Quaternion().setFromAxisAngle(V3(0, 1, 0), -D0 / Math.max(rr, .05)));
    });
  }
  // «!» de misión: salta en t0 y en `cae` se vuelca y se apaga.  u, v, alto, t0, cae, giro
  function capaSignoCae(c) {
    const al = c.alto ?? 1.6, mt = new THREE.MeshStandardMaterial({ color: '#ffc928', emissive: '#d98a00', emissiveIntensity: .45, roughness: .35, metalness: .25, transparent: true }), pie = new THREE.Group(), g = new THREE.Group();
    const b = new THREE.Mesh(new THREE.CylinderGeometry(al * .15, al * .075, al * .62, 28), mt), p = new THREE.Mesh(new THREE.SphereGeometry(al * .10, 28, 18), mt), cu = new THREE.Mesh(new THREE.SphereGeometry(al * .15, 28, 14, 0, 6.2832, 0, 1.5708), mt); cu.scale.y = .35;
    b.position.y = al * .60; cu.position.y = al * .91; p.position.y = al * .11; for (const o of [b, p, cu]) { o.castShadow = true; g.add(o); } pie.add(g); api.scene.add(pie);
    actualizables.push(t => { const s = t - c.t0, k = t - c.cae; pie.visible = s >= 0 && k < 1.1; if (!pie.visible) return; const sal = clamp(s / .30), h = Math.sin(sal * Math.PI) * al * .5;
      const x = clamp(k / .38), ang = k < 0 ? .06 * Math.sin(s * 9) * Math.exp(-s * 2) : 1.52 * x * x - (k > .38 ? .16 * Math.abs(Math.sin((k - .38) * 14)) * Math.exp(-(k - .38) * 7) : 0);
      pie.position.copy(P(c.u, c.v, .03 + h)); pie.rotation.y = (c.giro ?? 0) * Math.PI / 180; g.rotation.z = -ang; g.scale.setScalar(.2 + .8 * sal); mt.opacity = 1 - clamp((k - .6) / .45); mt.emissiveIntensity = k > 0 ? .45 * (1 - x) : .45; });
  }
  // salva de saludo: fogonazo y humo que salen de lado de un barco.  u, v, y, rumbo (grados), tiros [[t, du, dv]], t0
  function capaSalva(c) {
    const a = (c.rumbo ?? 0) * Math.PI / 180, dx = Math.cos(a), dz = -Math.sin(a), r = rnd(c.semilla || 4), N = c.n || 26;
    for (const [t0, du, dv] of c.tiros) {
      const q = nube(N, c.color || '#f3f0ea', c.op ?? .5), fg = nube(3, '#ffc56a', 1), [x0, z0] = xz(c.u + du, c.v + dv), L = Array.from({ length: N }, () => ({ v: .25 + r() * .95, l: (r() - .5) * .5, s: r() * .35, t: .10 + r() * .20 }));
      actualizables.push(t => { const s = t - t0, vis = s > 0 && s < 2.4; q.m.visible = vis; fg.m.visible = s > 0 && s < .12; if (!vis) return;
        L.forEach((g, i) => { const d = g.v * (1 - Math.exp(-s * 3.2)), l = g.l * d; q.p[i * 3] = x0 + dx * d - dz * l + s * .06; q.p[i * 3 + 1] = c.y + g.s * d + s * .10; q.p[i * 3 + 2] = z0 + dz * d + dx * l; q.a[i] = g.t * (.5 + s * .9) * (c.tam ?? 1); q.o[i] = Math.min(1, s * 12) * Math.pow(1 - s / 2.4, 1.5); });
        for (let i = 0; i < 3; i++) { fg.p[i * 3] = x0 + dx * i * .06; fg.p[i * 3 + 1] = c.y; fg.p[i * 3 + 2] = z0 + dz * i * .06; fg.a[i] = .22 - i * .05; fg.o[i] = 1; }
        for (const w of [q, fg]) for (const k of ['position', 'aT', 'aO']) w.g.attributes[k].needsUpdate = true; });
    }
  }
  // u, v, y, radio, tapa (claves 0-1 abierta), aguja (claves, grados: 0 = este, 90 = norte), barre (claves 0-1 = cuánto falta), t0, t1, ladea (claves, grados)
  async function capaBrujula(c) {
    const f = new FontFace('FrizB', 'url(/videos/_kit_atlas3d/wx/fonts/frizqt__.ttf)'); await f.load(); document.fonts.add(f);
    const R = c.radio ?? 2.4, G = new THREE.Group(), r = rnd(c.semilla || 7); api.scene.add(G);
    const lienzo = (n, fn) => { const cv = document.createElement('canvas'); cv.width = cv.height = n; const g = cv.getContext('2d'); g.translate(n / 2, n / 2); fn(g, n / 2); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t; };
    const laton = (g, m, a, b) => { const q = g.createRadialGradient(-m * .3, -m * .35, m * .1, 0, 0, m * 1.1); q.addColorStop(0, a); q.addColorStop(1, b); g.fillStyle = q; g.beginPath(); g.arc(0, 0, m, 0, 7); g.fill();
      for (let i = 0; i < 900; i++) { const x = r() * m, an = r() * 6.283, l = .05 + r() * .35; g.strokeStyle = `rgba(${r() < .5 ? '255,236,180' : '50,28,6'},${.03 + r() * .07})`; g.lineWidth = 1 + r() * 2; g.beginPath(); g.arc(0, 0, x, an, an + l); g.stroke(); }
      for (let i = 0; i < 46; i++) { const x = Math.sqrt(r()) * m, an = r() * 6.283; g.fillStyle = `rgba(${r() < .6 ? '52,74,48' : '30,16,4'},${.05 + r() * .12})`; g.beginPath(); g.ellipse(Math.cos(an) * x, Math.sin(an) * x, 8 + r() * 34, 6 + r() * 20, an, 0, 7); g.fill(); } };
    const txTapa = lienzo(1024, (g, m) => { laton(g, m, '#e2b65c', '#7d5320'); g.strokeStyle = 'rgba(48,26,6,.8)'; g.lineWidth = 9; for (const k of [.92, .86, .56]) { g.beginPath(); g.arc(0, 0, m * k, 0, 7); g.stroke(); }
      for (let i = 0; i < 48; i++) { g.save(); g.rotate(i / 48 * 6.283); g.lineWidth = 8; g.strokeStyle = 'rgba(48,26,6,.62)'; g.beginPath(); g.ellipse(m * .71, 0, m * .10, m * .030, .75, 0, 7); g.stroke(); g.restore(); }
      g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${m * .82}px FrizB`; g.fillStyle = 'rgba(255,232,170,.55)'; g.fillText('S', 4, m * .05 + 5); g.fillStyle = 'rgba(54,28,6,.92)'; g.fillText('S', 0, m * .05); });
    const txAro = lienzo(2048, (g, m) => { laton(g, m, '#ecc872', '#8a5d24'); g.globalCompositeOperation = 'destination-out'; g.fillStyle = '#000'; g.beginPath(); g.arc(0, 0, m * .735, 0, 7); g.fill(); g.globalCompositeOperation = 'source-over';
      g.strokeStyle = 'rgba(44,24,6,.9)'; for (let i = 0; i < 180; i++) { g.save(); g.rotate(i / 180 * 6.283); const l = i % 45 === 0 ? 0 : i % 15 === 0 ? .075 : i % 5 === 0 ? .05 : .028; g.lineWidth = i % 15 === 0 ? 9 : 4; g.beginPath(); g.moveTo(m * .755, 0); g.lineTo(m * (.755 + l), 0); g.stroke(); g.restore(); }
      g.lineWidth = 7; for (const k of [.742, .985]) { g.beginPath(); g.arc(0, 0, m * k, 0, 7); g.stroke(); } g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${m * .19}px FrizB`;
      ['N', 'E', 'S', 'O'].forEach((l, i) => { g.save(); g.rotate(i * Math.PI / 2); g.translate(0, -m * .872); g.fillStyle = 'rgba(255,238,190,.6)'; g.fillText(l, 3, 7); g.fillStyle = i ? '#38200a' : '#7a1713'; g.fillText(l, 0, 3); g.restore(); }); });
    const metal = (o = {}) => new THREE.MeshStandardMaterial({ color: '#c89443', roughness: .42, metalness: .38, ...o }), sombra = m => { m.castShadow = m.receiveShadow = true; m.frustumCulled = false; return m; };
    const plano = (geo, mat, y) => { geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, mat); m.position.y = y; m.frustumCulled = false; return m; };
    const caja = sombra(new THREE.Mesh(new THREE.LatheGeometry([[.77, -.10], [.90, -.17], [1.0, -.10], [1.02, 0], [1.0, .08], [.97, .10], [.95, .06], [.75, .04], [.74, -.02], [.77, -.10]].map(q => new THREE.Vector2(q[0] * R, q[1] * R)), 128), metal({ side: THREE.DoubleSide }))); G.add(caja);
    const aro = plano(new THREE.CircleGeometry(R * .96, 128), new THREE.MeshStandardMaterial({ map: txAro, alphaTest: .5, roughness: .45, metalness: .25 }), R * .072); aro.receiveShadow = true; G.add(aro);
    // cristal: casi invisible, con dos reflejos de cielo
    const txCr = lienzo(1024, (g, m) => { g.beginPath(); g.arc(0, 0, m * .99, 0, 7); g.clip(); const q = g.createRadialGradient(0, 0, m * .55, 0, 0, m); q.addColorStop(0, 'rgba(210,235,240,0)'); q.addColorStop(1, 'rgba(210,235,240,.26)'); g.fillStyle = q; g.fillRect(-m, -m, 2 * m, 2 * m);
      g.rotate(-.7); for (const [y, h, a] of [[-.62, .20, .17], [-.36, .05, .12]]) { const w = g.createLinearGradient(-m, 0, m, 0); w.addColorStop(0, 'rgba(255,255,255,0)'); w.addColorStop(.45, `rgba(255,255,255,${a})`); w.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = w; g.fillRect(-m, y * m, 2 * m, h * m); } });
    const cristal = plano(new THREE.CircleGeometry(R * .745, 96), new THREE.MeshBasicMaterial({ map: txCr, transparent: true, depthWrite: false, side: THREE.DoubleSide }), R * .055); cristal.renderOrder = 11; G.add(cristal);
    // aguja de acero azul y punta roja
    const ag = new THREE.Group(), hoja = (l, w, co) => { const s = new THREE.Shape(); s.moveTo(0, w); s.quadraticCurveTo(l * .25, w * .9, l, 0); s.quadraticCurveTo(l * .25, -w * .9, 0, -w); s.lineTo(0, w); const g = new THREE.ExtrudeGeometry(s, { depth: R * .012, bevelEnabled: true, bevelSize: R * .008, bevelThickness: R * .008, bevelSegments: 2 }); g.rotateX(-Math.PI / 2); return sombra(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: co, roughness: .32, metalness: .3 }))); };
    const punta = hoja(R * .66, R * .055, '#b3221b'), cola = hoja(R * .40, R * .055, '#2b3c55'); cola.rotation.y = Math.PI; ag.add(punta, cola);
    const eje = sombra(new THREE.Mesh(new THREE.SphereGeometry(R * .062, 32, 20), metal({ color: '#e0b558' }))); eje.scale.y = .6; eje.position.y = R * .02; ag.add(eje); ag.position.y = R * .005; G.add(ag);
    // tapa con bisagra al norte
    const bis = new THREE.Group(); bis.position.set(0, R * .10, -R * 1.0); G.add(bis);
    const tapa = new THREE.Group(); tapa.position.set(0, 0, R * 1.0); bis.add(tapa);
    const cupula = sombra(new THREE.Mesh(new THREE.LatheGeometry([[0, .135], [.35, .125], [.70, .095], [.92, .045], [1.0, 0]].map(q => new THREE.Vector2(q[0] * R, q[1] * R)), 128), new THREE.MeshStandardMaterial({ map: txTapa, roughness: .40, metalness: .36, side: THREE.DoubleSide })));
    { const g = cupula.geometry, q = g.attributes.position, w = g.attributes.uv; for (let i = 0; i < q.count; i++) w.setXY(i, .5 + q.getX(i) / (2 * R), .5 - q.getZ(i) / (2 * R)); }
    tapa.add(cupula); const canto = sombra(new THREE.Mesh(new THREE.TorusGeometry(R * 1.0, R * .022, 16, 128), metal({ color: '#dba94f' }))); canto.rotation.x = Math.PI / 2; tapa.add(canto);
    const per = sombra(new THREE.Mesh(new THREE.CylinderGeometry(R * .045, R * .045, R * .5, 24), metal())); per.rotation.z = Math.PI / 2; bis.add(per);
    // sombra del tiempo de reutilización: barre como en el juego, desde el norte y a favor del reloj
    const uB = { value: 0 }, sb = plano(new THREE.CircleGeometry(R * .74, 96), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uB }, vertexShader: 'varying vec2 vU; void main() { vU = uv - .5; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `varying vec2 vU; uniform float uB; void main() { float a = atan(vU.x, vU.y) / 6.28318; a = fract(a + 1.); float k = 1. - uB, d = a - k; if (uB < .003) discard; float s = smoothstep(-.002, .002, d), l = exp(-abs(d) * 260.) * step(.002, k); gl_FragColor = vec4(mix(vec3(.03, .035, .05), vec3(1., .86, .5), l), max(s * .66, l * .95)); }` }), R * .060); sb.renderOrder = 12; G.add(sb);
    actualizables.push(t => { G.visible = t >= c.t0 && t < c.t1; if (!G.visible) return; const [x, z] = xz(c.u, c.v); G.position.set(x, claves(c.y, t, 4), z); G.rotation.x = claves(c.ladea, t, 0) * Math.PI / 180;
      bis.rotation.x = -claves(c.tapa, t, 1) * 2.05; ag.rotation.y = claves(c.aguja, t, 90) * Math.PI / 180; uB.value = claves(c.barre, t, 0); sb.visible = uB.value > .003; });
  }
  // u, v, y, t0, t1, alto, n, fuerza
  function capaBrilloCofre(c) {
    const n = c.n || 170, q = nube(n, c.color || '#ffd877', 1), h = nube(3, c.halo || '#ffb347', .55), r = rnd(c.semilla || 3), [x, z] = xz(c.u, c.v), l = new THREE.PointLight(c.luz || '#ffc45e', 0, 3.2, 1.6); q.m.material.blending = h.m.material.blending = THREE.AdditiveBlending; l.position.set(x, c.y + .22, z); api.scene.add(l);
    const L = Array.from({ length: n }, () => ({ a: r() * 6.283, d: Math.sqrt(r()) * .16, v: .25 + r() * .55, f: r(), t: .012 + r() * .022, e: r() * .5 }));
    if (c.oro) {                                                 // el montón que se ve al abrirlo: {largo, fondo, y, alto, tam, giro, t1}
      const o = c.oro, n = 260, geo = new THREE.CylinderGeometry(1, 1, .22, 14), im = new THREE.InstancedMesh(geo, new THREE.MeshPhysicalMaterial({ color: '#f2b93b', roughness: .28, metalness: .45, clearcoat: .5, emissive: '#7a4a08', emissiveIntensity: .35 }), n), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E3 = new THREE.Euler(), G3 = new THREE.Group();
      for (let i = 0; i < n; i++) { const a = r() * 2 - 1, b = r() * 2 - 1, e = o.tam ?? .022; E3.set((r() - .5) * 1.1, r() * 6.28, (r() - .5) * 1.1); im.setMatrixAt(i, M.compose(V3(b * o.fondo / 2, o.y + (o.alto ?? .06) * (1 - a * a) * (1 - b * b) + r() * .012, a * o.largo / 2), Q.setFromEuler(E3), V3(e, e, e))); }
      const base = new THREE.Mesh(new THREE.BoxGeometry(o.fondo, .02, o.largo), new THREE.MeshStandardMaterial({ color: '#8a5a12', roughness: .8 })); base.position.y = o.y - .012; im.castShadow = im.receiveShadow = base.receiveShadow = true; im.frustumCulled = false; G3.add(im, base); G3.position.set(x, c.y, z); G3.rotation.y = (o.giro ?? 0) * Math.PI / 180; api.scene.add(G3);
      actualizables.push(t => { G3.visible = t > c.t0 - .5 && t < (o.t1 ?? c.t1); });
    }
    actualizables.push(t => { const s = t - c.t0, k = clamp(s / .35) * clamp((c.t1 - t) / .5), vis = k > 0; q.m.visible = h.m.visible = vis; l.intensity = k * (c.fuerza ?? 5) * (.92 + .08 * Math.sin(t * 13)); if (!vis) return;
      L.forEach((g, i) => { const T = 1.5, w = ((s * .8 + g.f * T) % T) / T, ok = s > g.e; q.p[i * 3] = x + Math.cos(g.a + w * 1.5) * g.d * (1 + w); q.p[i * 3 + 1] = c.y + .10 + w * g.v * (c.alto ?? 1); q.p[i * 3 + 2] = z + Math.sin(g.a + w * 1.5) * g.d * (1 + w); q.a[i] = g.t; q.o[i] = ok ? k * Math.sin(Math.PI * w) * (.6 + .4 * Math.sin(t * 9 + i)) : 0; });
      for (let i = 0; i < 3; i++) { h.p[i * 3] = x; h.p[i * 3 + 1] = c.y + .12 + i * .09; h.p[i * 3 + 2] = z; h.a[i] = .55 - i * .1; h.o[i] = k * .5; }
      for (const w of [q, h]) for (const b of ['position', 'aT', 'aO']) w.g.attributes[b].needsUpdate = true; });
  }
  const capaLuzLuna = c => capaBrilloCofre({ color: '#cfe0ff', halo: '#7fa6ff', luz: '#a9c4ff', n: 110, ...c });      // motas de luna de un santuario élfico
  // puntos [[u, v, giro (grados, 0 = hacia el norte)]], t0, cada (s), largo, cambia {i, t, escala}, op, brillo (color de la magia)
  function capaOnceHuellas(c) {
    const pinta = fn => { const cv = document.createElement('canvas'); cv.width = 256; cv.height = 512; const g = cv.getContext('2d'); const cap = (dx, dy, co, bl) => { g.save(); g.filter = `blur(${bl}px)`; g.translate(dx, dy); g.fillStyle = co; fn(g); g.restore(); };
      if (c.borde) for (const [a, b] of [[-15, 0], [15, 0], [0, -15], [0, 15]]) cap(a, b, c.borde, 5); cap(-7, -8, 'rgba(255,226,190,.42)', 6); cap(6, 8, 'rgba(255,226,190,.30)', 7); cap(0, 0, 'rgba(26,15,16,.92)', 4); cap(5, 7, 'rgba(58,38,36,.75)', 9); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t; };
    const el = (g, x, y, a, b, r = 0) => { g.beginPath(); g.ellipse(x, y, a, b, r, 0, 7); g.fill(); };
    const bota = pinta(g => { el(g, 128, 170, 62, 118, .05); g.fillRect(84, 250, 82, 70); el(g, 126, 392, 48, 62); }), zarpa = pinta(g => { el(g, 128, 340, 84, 92); el(g, 128, 400, 62, 62); [[42, 218, -.32], [84, 176, -.12], [128, 160, 0], [172, 176, .12], [214, 218, .32]].forEach(([x, y, a]) => { el(g, x, y, 21, 32, a); g.save(); g.translate(x, y); g.rotate(a); g.beginPath(); g.moveTo(-9, -44); g.lineTo(0, -104); g.lineTo(9, -44); g.fill(); g.restore(); }); });
    const La = c.largo ?? .22, mk = tx => new THREE.MeshStandardMaterial({ map: tx, transparent: true, depthWrite: false, roughness: 1, polygonOffset: true, polygonOffsetFactor: -4 }), geo = new THREE.PlaneGeometry(La * .5, La); geo.rotateX(-Math.PI / 2);
    const L = c.puntos.map(([u, v, gi], i) => { const m = new THREE.Mesh(geo, mk(bota)); m.position.copy(P(u, v, c.dy ?? .03)); m.rotation.y = -(gi || 0) * Math.PI / 180; m.scale.x = i % 2 ? -1 : 1; m.material.side = THREE.DoubleSide; m.receiveShadow = true; m.renderOrder = 3; api.scene.add(m); return m; });
    const k = c.cambia, z = new THREE.Mesh(geo, mk(zarpa)), base = L[k.i]; z.position.copy(base.position); z.position.y += .004; z.rotation.y = base.rotation.y; z.renderOrder = 4; z.receiveShadow = true; api.scene.add(z);
    const n = 150, q = nube(n, c.brillo || '#8dff9a', 1), r = rnd(5), G = Array.from({ length: n }, () => ({ a: r() * 6.283, d: .25 + r() * .9, v: .12 + r() * .5, t: .006 + r() * .012, e: r() * .35 })), luz = new THREE.PointLight(c.brillo || '#8dff9a', 0, 1.6, 1.5); q.m.material.blending = THREE.AdditiveBlending; luz.position.copy(base.position).setY(base.position.y + .16); api.scene.add(luz);
    actualizables.push(t => { const op = claves(c.op, t, 1), s = t - k.t, x = clamp(s / .45);
      L.forEach((m, i) => { const w = clamp((t - c.t0 - i * c.cada) / .12); m.visible = w > 0 && op > .01; m.material.opacity = op * w * (i === k.i ? 1 - x : 1); const e = 1.25 - .25 * w; m.scale.set((i % 2 ? -1 : 1) * e, 1, e); });
      z.visible = x > 0 && op > .01; z.material.opacity = op * x; const e = (k.escala ?? 1.7) * (.7 + .3 * x); z.scale.set(e * 1.25, 1, e);
      const br = s > -.1 && s < 1.6 ? Math.sin(Math.PI * clamp((s + .1) / 1.7)) : 0; luz.intensity = br * 2.4; q.m.visible = br > 0; if (br <= 0) return;
      G.forEach((g, i) => { const w = Math.max(s + .05 - g.e, 0), d = La * (k.escala ?? 1.7) * .45 * g.d; q.p[i * 3] = base.position.x + Math.cos(g.a + w * 2) * d; q.p[i * 3 + 1] = base.position.y + g.v * w * .8; q.p[i * 3 + 2] = base.position.z + Math.sin(g.a + w * 2) * d; q.a[i] = g.t; q.o[i] = w > 0 ? br : 0; });
      for (const b of ['position', 'aT', 'aO']) q.g.attributes[b].needsUpdate = true; });
  }
  // textura, frente (claves [[t, x en unidades del mapa]]: borde del rollo, avanza hacia −x), radio, y, t1
  async function capaPliego(c) {
    const tx = await new THREE.TextureLoader().loadAsync(c.textura); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 16;
    const W = MAPA, D = api.D, nx = 640, geo = new THREE.PlaneGeometry(W, D, nx, 1), p = geo.attributes.position, uv = geo.attributes.uv, X = new Float32Array(p.count), Z = new Float32Array(p.count);
    for (let i = 0; i < p.count; i++) { X[i] = p.getX(i); Z[i] = -p.getY(i); } geo.computeBoundingSphere();
    const cara = new THREE.MeshStandardMaterial({ map: tx, roughness: 1, side: THREE.FrontSide }), reves = new THREE.MeshStandardMaterial({ color: c.enves || '#b98d55', roughness: 1, side: THREE.BackSide });
    const G = new THREE.Group(); for (const m of [cara, reves]) { const q = new THREE.Mesh(geo, m); q.castShadow = q.receiveShadow = true; q.frustumCulled = false; G.add(q); } api.scene.add(G);
    const R = c.radio ?? 1.9, y0 = c.y ?? .06, g = .012;                                     // g: cuánto crece el rollo por vuelta (papel)
    actualizables.push(t => { G.visible = t <= (c.t1 ?? 1e9); if (!G.visible) return; const f = claves(c.frente, t, W), sig = f;
      for (let i = 0; i < p.count; i++) { const s = X[i] - sig; if (s <= 0) { p.setXYZ(i, X[i], y0, Z[i]); continue; }
        const a = s / R, ra = Math.max(R - g * a * R * .5, R * .35); p.setXYZ(i, sig + Math.sin(a) * ra, y0 + R - Math.cos(a) * ra, Z[i]); }
      p.needsUpdate = true; geo.computeVertexNormals(); });
  }
  // sombra de contacto: el margen de la sombra del sol (0,14 unidades) despega la sombra de los pies en los planos a ras; aquí se fija en unidades del mapa
  async function capaContacto(c) { const pon = () => { api.sol._biasMundo = -(c.margen ?? .016); api.sol.shadow.normalBias = c.normal ?? .008; }; pon(); actualizables.push(pon); }
  return { contacto: capaContacto, pliego: capaPliego, once_huellas: capaOnceHuellas, luz_luna: capaLuzLuna, brujula: capaBrujula, brillo_cofre: capaBrilloCofre, salva: capaSalva, tela_ruta: capaTelaRuta, signo_cae: capaSignoCae, sirve: capaSirve, mar: capaMar, salpica: capaSalpica, escurre: capaEscurre, letrero_playa: capaLetreroPlaya };
}
