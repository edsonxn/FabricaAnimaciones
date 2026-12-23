// Capas de agua de wow_premios_viaje, tomas D (Gavilán, 21-dic-2026). Opt-in: escena.modulos = [..., "/videos/wow_premios_viaje/atlas/capas_lago.js"].
//   brazales    brazaletes elementales que salen del agua en burbujas, se forman en fila y relucen.  sitios [[u, v, t0]], fila [[u, v]], y (nivel), sube, brillo (s), t1
//   cascada     río que corre por la meseta y cae al mar: cortina de agua con espuma y bruma al pie.  perfil [[x, y, z]] (unidades del mapa desde u, v; y absoluta), ancho, t0, op
//   despenada   objeto que va por el río, cae dando vueltas y se hace astillas.  gltf, alto, camino [[t, x, y, z]], rompe (s), giros, trozos
export function registrar(api) {
  const { THREE, MAPA, claves, rnd, clamp, actualizables, anclasDef } = api, V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), xz = (u, v) => [(u - .5) * MAPA, (v - .5) * api.D], suave = k => k * k * (3 - 2 * k);
  function puntos(n, color, op, orden = 8) {
    const g = new THREE.BufferGeometry(), p = new Float32Array(n * 3), a = new Float32Array(n), o = new Float32Array(n);
    g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('aT', new THREE.BufferAttribute(a, 1)); g.setAttribute('aO', new THREE.BufferAttribute(o, 1));
    const m = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uE: { value: api.H / 2 }, uC: { value: new THREE.Color(color) }, uO: { value: op } },
      vertexShader: 'attribute float aT, aO; varying float vO; uniform float uE; void main() { vO = aO; vec4 q = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * q; gl_PointSize = clamp(aT * uE * projectionMatrix[1][1] / -q.z, 0., 420.); }',
      fragmentShader: 'varying float vO; uniform vec3 uC; uniform float uO; void main() { float r = length(gl_PointCoord - .5) * 2., k = (1. - smoothstep(.2, 1., r)) * vO * uO; if (k < .004) discard; gl_FragColor = vec4(uC, k); }' }));
    m.frustumCulled = false; m.renderOrder = orden; api.scene.add(m); return { m, p, a, o, sube() { for (const k of ['position', 'aT', 'aO']) g.attributes[k].needsUpdate = true; } };
  }

  // ------------------------------------------------------------------------------------------------ brazales
  async function capaBrazales(c) {
    const R = c.radio ?? .13, r = rnd(c.semilla || 6), cv = document.createElement('canvas'); cv.width = 1024; cv.height = 256; const g = cv.getContext('2d'), ce = document.createElement('canvas'); ce.width = 1024; ce.height = 256; const e = ce.getContext('2d');
    g.fillStyle = '#39505e'; g.fillRect(0, 0, 1024, 256); for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${r() < .5 ? '12,22,30' : '150,190,205'},${r() * .16})`; g.fillRect(r() * 1024, r() * 256, 4 + r() * 60, 1 + r() * 4); }
    e.fillStyle = '#000'; e.fillRect(0, 0, 1024, 256);                                                                                          // runas de agua: tres olas y un punto, seis veces
    for (let i = 0; i < 6; i++) for (const [q, co, w] of [[g, '#0e2a35', 20], [e, '#5fe6ff', 11]]) { q.strokeStyle = q.fillStyle = co; q.lineWidth = w; q.lineCap = 'round'; const x0 = 85 + i * 170.67; for (const y of [92, 134, 176]) { q.beginPath(); for (let k = 0; k <= 20; k++) q[k ? 'lineTo' : 'moveTo'](x0 - 48 + k * 4.8, y + Math.sin(k / 20 * 6.283) * 12); q.stroke(); } }
    if (c.mimbre) {                                              // como los que llevan puestos en el juego: mimbre dorado con una gema turquesa
      g.fillStyle = '#8a5a22'; g.fillRect(0, 0, 1024, 256); e.fillStyle = '#000'; e.fillRect(0, 0, 1024, 256);
      for (let y = 0; y < 256; y += 32) for (let x = 0; x < 1024; x += 64) { const o = (y / 32 % 2) * 32, d = g.createLinearGradient(0, y, 0, y + 32); d.addColorStop(0, '#f0cf7e'); d.addColorStop(.45, '#cf9a45'); d.addColorStop(1, '#6d4217'); g.fillStyle = d; g.beginPath(); g.ellipse(x + o, y + 16, 35, 13, .10, 0, 7); g.fill(); }
      e.globalAlpha = .30; e.drawImage(cv, 0, 0); e.globalAlpha = 1;      // un poco de luz propia: al sol del atardecer el oro se veía de barro
    }
    const tx = k => { const t = new THREE.CanvasTexture(k); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 16; return t; }, tM = tx(cv), tE = tx(ce);
    const per = [[.80, -.62], [.98, -.66], [1.06, -.60], [1.02, -.50], [.96, -.10], [1.0, .30], [1.14, .52], [1.20, .60], [1.14, .68], [1.02, .66], [.90, .55], [.84, 0], [.80, -.62]].map(q => new THREE.Vector2(q[0] * R, q[1] * R));
    const F = c.sitios.map(([u, v, t0], i) => {
      const G = new THREE.Group(), B = new THREE.Group(), mat = new THREE.MeshPhysicalMaterial({ map: tM, emissive: '#ffffff', emissiveMap: tE, emissiveIntensity: .9, roughness: .34, metalness: c.mimbre ? .05 : .45, clearcoat: .5, side: THREE.DoubleSide }), cu = new THREE.Mesh(new THREE.LatheGeometry(per, 72), mat), oro = new THREE.MeshPhysicalMaterial({ color: c.mimbre ? '#e8bd62' : '#d2a24c', roughness: .28, metalness: c.mimbre ? .12 : .5, clearcoat: .5 });
      B.add(cu); for (const [y, rr] of [[-.58, 1.03], [.60, 1.17]]) { const a = new THREE.Mesh(new THREE.TorusGeometry(R * rr, R * .075, 12, 72), oro); a.rotation.x = Math.PI / 2; a.position.y = y * R; B.add(a); }
      if (c.gemas) for (let k = 0; k < (c.mimbre ? 4 : 3); k++) { const h = new THREE.Mesh(new THREE.OctahedronGeometry(R * .17), new THREE.MeshPhysicalMaterial({ color: c.mimbre ? '#2fa6ac' : '#3fc8ea', emissive: c.mimbre ? '#127a86' : '#1b9fd0', emissiveIntensity: c.mimbre ? .45 : 1.1, roughness: .12, clearcoat: 1 })), an = k * (c.mimbre ? 1.5708 : 2.094); h.position.set(Math.cos(an) * R * 1.08, R * .10, Math.sin(an) * R * 1.08); h.scale.set(1, 1.5, 1); if (c.mimbre) { h.scale.set(1.7, 2.3, 1.7); const en = new THREE.Mesh(new THREE.TorusGeometry(R * .30, R * .07, 10, 28), oro); en.position.copy(h.position); en.rotation.y = Math.PI / 2 - an; en.scale.y = 1.35; B.add(en); } B.add(h); }
      B.traverse(m => { if (m.isMesh) { m.castShadow = c.sombra !== false; m.receiveShadow = true; } }); G.add(B);
      const bur = new THREE.Mesh(new THREE.SphereGeometry(R * 1.75, 48, 32), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { k: { value: 1 }, t: { value: 0 } }, vertexShader: 'varying vec3 n, e; uniform float t; void main() { vec3 p = position * (1. + .035 * sin(position.y * 26. + t * 6.) + .03 * sin(position.x * 21. - t * 5.)); vec4 q = modelViewMatrix * vec4(p, 1.); n = normalize(normalMatrix * normal); e = normalize(-q.xyz); gl_Position = projectionMatrix * q; }',
        fragmentShader: 'varying vec3 n, e; uniform float k; void main() { float f = pow(1. - abs(dot(n, e)), 2.4), s = pow(max(dot(n, normalize(vec3(-.5, .75, .55))), 0.), 46.); gl_FragColor = vec4(mix(vec3(.55, .88, .95), vec3(1.), s), k * clamp(f * .85 + s + .05, 0., 1.)); }' })); bur.renderOrder = 9; G.add(bur);
      api.scene.add(G); const [x0, z0] = xz(u, v), [x1, z1] = xz(...c.fila[i]); if (c.ancla) anclasDef[`${c.ancla}${i + 1}`] = () => G.position.clone(); return { G, B, bur, mat, x0, z0, x1, z1, t0, i };
    });
    const N = 90, go = puntos(N * F.length, '#d9f4f7', .9), L = Array.from({ length: N * F.length }, () => ({ a: r() * 6.283, h: r(), v: .5 + r(), t: .010 + r() * .018 })), y0 = c.y ?? .7;
    actualizables.push(t => { go.m.visible = false; F.forEach(f => {
      const s = t - f.t0, vis = s > 0 && t < (c.t1 ?? 1e9), k = suave(clamp(s / 1.05)), tb = c.brillo + f.i * .07, pop = t >= tb; f.G.visible = vis; if (vis) {
        const y = y0 + (c.desde ?? -.22) + ((c.sube ?? .75) - (c.desde ?? -.22)) * (1 - Math.pow(1 - clamp(s / 1.05), 2.6)) + Math.sin(t * 2.2 + f.i) * .018; f.G.position.set(f.x0 + (f.x1 - f.x0) * k, y, f.z0 + (f.z1 - f.z0) * k); f.B.rotation.set(.32 + .10 * Math.sin(t * 1.3 + f.i), t * 1.5 + f.i, .16 * Math.sin(t * 1.7 + f.i * 2));
        f.bur.visible = t < tb + .10; f.bur.material.uniforms.t.value = t + f.i; f.bur.material.uniforms.k.value = 1 - clamp((t - tb) / .10); f.bur.scale.setScalar((.4 + .6 * clamp(s / .35)) * (1 + clamp((t - tb) / .10) * .35)); const d = t - tb; f.mat.emissiveIntensity = .9 + (d > 0 ? 3.2 * Math.exp(-d * 3.4) * Math.min(1, d * 14) + .5 : 0); f.B.scale.setScalar(1 + (d > 0 ? .22 * Math.exp(-d * 6) * Math.sin(Math.min(d * 12, 3.1416)) : 0)); }
      for (let n = 0; n < N; n++) { const j = f.i * N + n, g = L[j], sa = s, sp = t - tb, uno = n < N * .6, q = uno ? sa : sp, on = vis && q > 0 && q < .9; go.o[j] = 0; if (!on) continue; go.m.visible = true;                          // agua que escurre al salir y gotas de la burbuja al reventar
        const cx = uno ? f.x0 : f.x1, cz = uno ? f.z0 : f.z1, rr = R * (uno ? .5 + g.h : 1.7) + g.v * q * (uno ? .35 : .55), yy = uno ? y0 + g.v * 1.5 * q - 3 * q * q : f.G.position.y + R * 1.6 * Math.sin(g.h * 6.283) + g.v * .5 * q - 2.4 * q * q; go.p[j * 3] = cx + Math.cos(g.a) * rr; go.p[j * 3 + 1] = yy; go.p[j * 3 + 2] = cz + Math.sin(g.a) * rr; go.a[j] = g.t * 2; go.o[j] = yy > y0 - .02 ? 1 - q / .9 : 0; }
    }); go.sube(); });
  }

  // ------------------------------------------------------------------------------------------------ cascada
  async function capaCascada(c) {
    const [cx, cz] = xz(c.u, c.v), cur = new THREE.CatmullRomCurve3(c.perfil.map(q => V3(q[0] + cx, q[1], q[2] + cz)), false, 'centripetal'), nl = 260, nw = 26, pos = [], uv = [], ix = [], L = cur.getLength(), an = c.ancho ?? 1.1, r = rnd(4); let yM = -1e9, yS = [];
    for (let i = 0; i <= nl; i++) { const q = cur.getPointAt(i / nl), t = cur.getTangentAt(i / nl), h = V3(-t.z, 0, t.x); if (h.lengthSq() < 1e-6) h.set(0, 0, 1); h.normalize(); const cae = clamp(-t.y), w = an * (1 + .30 * cae * i / nl);
      for (let j = 0; j <= nw; j++) { const k = j / nw - .5; pos.push(q.x + h.x * k * w + (cae > .3 ? (.10 + .06 * Math.sin(j * 1.7)) * cae * Math.cos(k * 3.1) : 0), q.y + (cae < .3 ? -.02 * Math.cos(k * 6) : 0), q.z + h.z * k * w); uv.push(j / nw, i / nl * L); yS.push(cae); } }
    for (let i = 0; i < nl; i++) for (let j = 0; j < nw; j++) { const a = i * (nw + 1) + j, b = a + nw + 1; ix.push(a, b, a + 1, a + 1, b, b + 1); }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setAttribute('aC', new THREE.Float32BufferAttribute(yS, 1)); geo.setIndex(ix); geo.computeVertexNormals();
    const u = { fT: { value: 0 }, fO: { value: 1 }, fL: { value: L } }, mat = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .4, transparent: true, side: THREE.DoubleSide, depthWrite: false });
    mat.onBeforeCompile = sh => { Object.assign(sh.uniforms, u);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float aC; varying float vC; varying vec2 vF;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvC = aC; vF = uv;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <map_pars_fragment>', `#include <map_pars_fragment>
        varying float vC; varying vec2 vF; uniform float fT, fO, fL; float fH(vec2 p) { p = fract(p * vec2(.1031, .1030)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y) * p.x * 1.7 + p.y); }
        float fN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(fH(i), fH(i + vec2(1, 0)), f.x), mix(fH(i + vec2(0, 1)), fH(i + vec2(1, 1)), f.x), f.y); }`)
        .replace('#include <map_fragment>', `
          float vel = mix(.9, 2.6, smoothstep(.1, .8, vC)), s = vF.y - fT * vel, e = abs(vF.x - .5) * 2.;                                         // hebras largas en la caída, remansos en el río
          float h1 = fN(vec2(vF.x * 34., s * 1.5)), h2 = fN(vec2(vF.x * 80. + 7., s * 3.2)), h3 = fN(vec2(vF.x * 9., s * 2.4)), cae = smoothstep(.15, .7, vC), labio = smoothstep(.05, .35, vC) * (1. - smoothstep(.45, .9, vC));
          float esp = mix(smoothstep(.62, .86, h3 * .6 + h1 * .4) * .7 + smoothstep(.80, .98, e) * .6, smoothstep(.34, .78, h1 * .55 + h2 * .25 + h3 * .30), cae); esp = clamp(esp + labio * .35, 0., 1.);
          diffuseColor.rgb = mix(mix(vec3(.10, .34, .36), vec3(.24, .52, .55), h3), vec3(.93, .97, .97), esp);
          diffuseColor.a = fO * mix(.90, .55 + .45 * esp, cae) * (1. - smoothstep(.86, 1., e + (h1 - .5) * .22 * cae)) * smoothstep(0., .8, vF.y);
          if (diffuseColor.a < .01) discard;`); };
    mat.customProgramCacheKey = () => 'cascada_premios'; const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.receiveShadow = true; m.renderOrder = 4; api.scene.add(m);
    const pie = cur.getPointAt(1), n = c.bruma ?? 520, br = puntos(n, c.colorBruma || '#eef6f5', c.opBruma ?? .20, 7), Q = Array.from({ length: n }, () => ({ f: r(), z: r() - .5, a: (r() - .35) * 2.4, v: .4 + r(), t: .12 + r() * .36, g: r() < .45 }));
    actualizables.push(t => { u.fT.value = t; u.fO.value = claves(c.op, t, 1); m.visible = br.m.visible = u.fO.value > .003; if (!m.visible) return;
      Q.forEach((q, i) => { const k = (t * .55 * q.v + q.f) % 1; br.p[i * 3] = pie.x + Math.cos(q.a) * k * 1.3 * q.v; br.p[i * 3 + 1] = pie.y + (q.g ? 1.1 * k * q.v - 1.3 * k * k : .75 * k * q.v); br.p[i * 3 + 2] = pie.z + q.z * an * 1.2 + Math.sin(q.a) * k * .7; br.a[i] = q.g ? .05 : q.t * (.5 + k); br.o[i] = u.fO.value * Math.sin(Math.PI * k) * (q.g ? 2.2 : 1); }); br.sube(); });
  }

  // ------------------------------------------------------------------------------------------------ la que se despeña
  async function capaDespenada(c) {
    const g = await new api.GLTFLoader().loadAsync(c.gltf), caja = new THREE.Box3().setFromObject(g.scene), s = caja.getSize(V3()), ce = caja.getCenter(V3()), e = c.alto / s.y, o = g.scene, eje = new THREE.Group(), [cx, cz] = xz(c.u, c.v), r = rnd(c.semilla || 12);
    o.traverse(m => { if (m.isMesh) { m.castShadow = m.receiveShadow = true; if (m.material.map) m.material.map.colorSpace = THREE.SRGBColorSpace; } }); o.scale.multiplyScalar(e); o.position.copy(ce).multiplyScalar(-e); eje.add(o); api.scene.add(eje);
    const K = c.camino, en = t => V3(claves(K.map(q => [q[0], q[1]]), t, 0) + cx, claves(K.map(q => [q[0], q[2]]), t, 0), claves(K.map(q => [q[0], q[3]]), t, 0) + cz);
    let mapa = null; o.traverse(m => { if (m.isMesh && m.material.map) mapa ||= m.material.map; });
    const T = Array.from({ length: c.trozos ?? 26 }, (_, i) => { const la = c.alto * (.35 + r() * .6), m = new THREE.Mesh(new THREE.BoxGeometry(c.alto * (.10 + r() * .10), la, c.alto * .045), new THREE.MeshStandardMaterial({ color: ['#8a5a30', '#6e4423', '#a06c3c'][i % 3], roughness: .9 })); m.castShadow = m.receiveShadow = true; api.scene.add(m); const a = r() * 6.283; return { m, a, d: .5 + r() * 1.1, v: 1.3 + r() * 1.6, w: V3(r() - .5, r() - .5, r() - .5).multiplyScalar(16), g: r() * 6 }; });
    const N = c.gotas ?? 900, go = puntos(N, '#f2f8f7', .92), L = Array.from({ length: N }, () => ({ a: r() * 6.283, d: r(), v: .8 + r() * 2.6, h: .2 + r() * .9, t: .012 + r() * .024 })), pf = en(c.rompe), G = 4.6, niv = c.nivel ?? pf.y;
    actualizables.push(t => { const d = t - c.rompe, op = claves(c.op, t, 1); eje.visible = d < 0 && t >= (c.t0 ?? 0) && op > .01; if (eje.visible) { eje.position.copy(en(t)); eje.rotation.set(claves(c.giros[0], t, 0), claves(c.giros[1], t, 0), claves(c.giros[2], t, 0)); eje.scale.setScalar(op); }
      T.forEach(q => { q.m.visible = d >= 0 && op > .01; if (!q.m.visible) return; q.m.scale.setScalar(op); const v = Math.max(pf.y + q.v * d - G * d * d / 2, niv + .015 * Math.sin(t * 3 + q.g)), flota = pf.y + q.v * d - G * d * d / 2 < niv, k = 1 - Math.exp(-d * 2.2); q.m.position.set(pf.x + Math.cos(q.a) * q.d * k * .9, v, pf.z + Math.sin(q.a) * q.d * k * .9); const w = 1 - Math.exp(-d * 1.8); q.m.rotation.set(flota ? Math.PI / 2 + .08 * Math.sin(t * 2.4 + q.g) : q.w.x * w, q.g + q.w.y * w * .3, q.w.z * w * (flota ? .2 : 1)); });
      go.m.visible = d > 0 && d < 1.5 && op > .01; if (go.m.visible) { L.forEach((q, i) => { const y = niv + q.v * d - G * d * d / 2; go.p[i * 3] = pf.x + Math.cos(q.a) * (.08 + q.d * .16 + q.h * d); go.p[i * 3 + 1] = y; go.p[i * 3 + 2] = pf.z + Math.sin(q.a) * (.08 + q.d * .16 + q.h * d); go.a[i] = q.t; go.o[i] = y > niv - .02 ? op : 0; }); go.sube(); } });
    if (c.ancla) anclasDef[c.ancla] = () => en(Math.min(api.t ?? 0, c.rompe));
  }
  return { brazales: capaBrazales, cascada: capaCascada, despenada: capaDespenada };
}
