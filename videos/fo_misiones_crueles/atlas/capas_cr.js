// Capas propias de fo_misiones_crueles (29-dic-2026). Se cargan con E.modulos; el núcleo no cambia.
//   regalo_cr   caja de regalo con papel gastado y listón: la tapa salta y las cuatro paredes caen hacia afuera (gancho: «el regalo es una calavera»)
export function registrar(api) {
  const { THREE, claves, P, actualizables } = api, scene = api.scene || api.E?.scene;
  const S = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
  const bote = x => { x = Math.max(0, Math.min(1, x)); return x < .62 ? Math.pow(x / .62, 2) : 1 - .16 * Math.sin(Math.PI * (x - .62) / .38) * (1 - (x - .62) / .38); };
  // c: u, v, dy, lado, alto, giro, papel, cinta, t0, t_tapa, t_abre, t1, op
  async function capaRegalo(c) {
    const L = c.lado || 2, H = c.alto || 1.8, g = L * .028, G = new THREE.Group(), mats = [];
    const tx = async (r, x, y) => { const im = await api.cargarImg(r), t = new THREE.Texture(im); t.needsUpdate = true; t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(x, y); t.anisotropy = 16; return t; };
    const M = (map, o = {}) => { const m = new THREE.MeshStandardMaterial({ map, roughness: .82, metalness: 0, transparent: true, ...o }); mats.push(m); return m; };
    const papel = M(await tx(c.papel, 1, 1)), dentro = M(await tx(c.papel, .4, .4), { color: '#8a7a66' }), cinta = M(await tx(c.cinta, 1.6, .5), { roughness: .55, side: THREE.DoubleSide });
    const caja = (x, y, z, m) => { const q = new THREE.Mesh(new THREE.BoxGeometry(x, y, z), m); q.castShadow = q.receiveShadow = true; return q; };
    const base = caja(L, g, L, dentro); base.position.y = g / 2; G.add(base);
    const paredes = [0, 1, 2, 3].map(i => {
      const eje = new THREE.Group(), b = new THREE.Group(); eje.rotation.y = i * Math.PI / 2; b.position.set(0, g, L / 2 - g / 2); eje.add(b);
      const w = caja(L - (i % 2 ? 2 * g : 0), H, g, [papel, papel, papel, papel, papel, dentro]); w.position.y = H / 2; b.add(w);
      const r = caja(L * .17, H * 1.004, g * .5, cinta); r.position.set(0, H / 2, g * .7); b.add(r); G.add(eje); return { b, i };
    });
    const T = new THREE.Group(), tp = caja(L * 1.05, g, L * 1.05, papel); T.add(tp);
    for (let i = 0; i < 4; i++) { const f = caja(L * 1.05, H * .16, g, papel), e = new THREE.Group(); e.rotation.y = i * Math.PI / 2; f.position.set(0, -H * .08, L * .525 - g / 2); e.add(f); const r = caja(L * .17, H * .164, g * .5, cinta); r.position.set(0, -H * .08, L * .525 + g * .25); e.add(r); T.add(e); }
    for (const a of [0, Math.PI / 2]) { const r = caja(L * .17, g * .5, L * 1.056, cinta); r.position.y = g * .7 + a * .002; r.rotation.y = a; T.add(r); }
    // moño: lazos de tela con ancho de verdad (cinta que recorre una curva), nudo y dos puntas
    const lazo = (pts, an) => { const cu = new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p))), N = 40, pos = [], uv = [], ix = [];
      for (let k = 0; k <= N; k++) { const p = cu.getPoint(k / N), w = an * (.45 + .55 * Math.sin(Math.PI * Math.min(1, Math.max(0, k / N)))); for (const s of [-1, 1]) { pos.push(p.x, p.y, p.z + s * w / 2); uv.push(k / N * 2, (s + 1) / 2); } if (k) { const q = 2 * k; ix.push(q - 2, q - 1, q, q, q - 1, q + 1); } }
      const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); ge.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); ge.setIndex(ix); ge.computeVertexNormals(); const q = new THREE.Mesh(ge, cinta); q.castShadow = true; return q; };
    const Mo = new THREE.Group(), l = L * .5;
    for (const s of [-1, 1]) {
      Mo.add(lazo([[0, 0, 0], [s * l * .42, l * .42, 0], [s * l * .86, l * .40, 0], [s * l * .84, l * .08, 0], [s * l * .4, l * .03, 0], [0, 0, 0]], l * .42));
      const p = lazo([[0, l * .02, 0], [s * l * .4, l * .08, l * .2], [s * l * .72, l * .02, l * .46], [s * l * .95, l * .05, l * .6]], l * .34); Mo.add(p);
    }
    const nudo = new THREE.Mesh(new THREE.SphereGeometry(l * .15, 20, 14), cinta); nudo.scale.set(1, .8, 1.25); nudo.position.y = l * .1; nudo.castShadow = true; Mo.add(nudo); Mo.position.y = g; Mo.rotation.y = .35; T.add(Mo); G.add(T);
    scene.add(G);
    actualizables.push(t => {
      const o = claves(c.op, t, 1); G.visible = o > .01 && t >= (c.t0 ?? 0) && t < (c.t1 ?? 1e9); if (!G.visible) return; for (const m of mats) m.opacity = o;
      G.position.copy(P(c.u, c.v, c.dy || 0)); G.rotation.y = (c.giro || 0) * Math.PI / 180;
      const e = t - (c.t0 ?? 0), ca = Math.min(1, e / .42); G.position.y += (1 - ca * ca) * 5 * (e < .42 ? 1 : 0); const ap = e > .42 ? Math.exp(-(e - .42) * 7) * Math.cos((e - .42) * 24) : 0; G.scale.set(1 + .06 * ap, 1 - .09 * ap, 1 + .06 * ap);
      const k = Math.max(0, t - c.t_tapa), sal = Math.min(1, k / .75), tem = k <= 0 && t > c.t_tapa - .5 ? .012 * Math.sin(t * 60) * S((t - c.t_tapa + .5) / .4) : 0;
      T.position.set(L * 1.75 * sal, H + g + 1.5 * L * 4 * sal * (1 - sal) * .55 - (H + g * .5) * Math.pow(sal, 3), -L * .55 * sal); T.rotation.set(tem, .5 * sal, -Math.PI * 2 * S(sal) + tem);
      for (const { b, i } of paredes) b.rotation.x = Math.PI / 2 * bote((t - c.t_abre - i * .05) / .62) * .995;
    });
  }
  // suelo_cr: el suelo REAL del sitio (diorama/<n>_pin2.jpg, pintado con las capas LAND del .esm) tendido a ras del mapa, con el filo deshecho. caja [u0, v0, u1, v1], centro [u, v], rx, ry (unidades), op
  async function capaSuelo(c) {
    const im = await api.cargarImg(c.tex), t = new THREE.Texture(im); t.needsUpdate = true; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16;
    const [u0, v0, u1, v1] = c.caja, w = (u1 - u0) * 100, h = (v1 - v0) * 100;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: t, transparent: true, depthWrite: false, roughness: 1, metalness: 0, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }));
    const cx = (c.centro[0] - (u0 + u1) / 2) * 100, cz = (c.centro[1] - (v0 + v1) / 2) * 100;
    m.material.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('void main() {', 'varying vec2 vS; void main() { vS = position.xy;');
      s.fragmentShader = s.fragmentShader.replace('void main() {', `varying vec2 vS; float h1(vec2 p) { return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5); } float n1(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h1(i), h1(i + vec2(1, 0)), f.x), mix(h1(i + vec2(0, 1)), h1(i + vec2(1, 1)), f.x), f.y); } void main() {`)
        .replace('#include <map_fragment>', `#include <map_fragment>\n float dS = length((vS - vec2(${cx.toFixed(3)}, ${(-cz).toFixed(3)})) / vec2(${c.rx.toFixed(2)}, ${c.ry.toFixed(2)})) + (n1(vS * 1.3) - .5) * .22 + (n1(vS * 6.) - .5) * .10; diffuseColor.a *= 1. - smoothstep(.84, 1., dS);`); };
    m.material.customProgramCacheKey = () => `suelo_cr ${cx} ${cz} ${c.rx} ${c.ry}`;      // 31-dic: three reusaba el programa del PRIMER suelo (mismo texto de onBeforeCompile) y el segundo salía con el centro del otro = invisible (T3, campo de refugiados)
    m.rotation.x = -Math.PI / 2; m.receiveShadow = true; m.renderOrder = -1; scene.add(m);
    actualizables.push(q => { const o = claves(c.op, q, 1); m.visible = o > .01; if (!m.visible) return; m.material.opacity = o; m.position.set(((u0 + u1) / 2 - .5) * api.MAPA, c.alt ?? .005, 0); const A = P((u0 + u1) / 2, (v0 + v1) / 2, 0); m.position.z = A.z; m.position.x = A.x; });
  }
  // pasto_cr: matas del juego donde el .esm las siembra (diorama/<n>_pasto.json → puntos [[u, v, tipo, tam, giro]…]), con viento. modelos {tipo: url}, escala, op
  async function capaPasto(c) {
    const gl = new api.GLTFLoader(), por = {}; for (const p of c.puntos) (por[p[2]] = por[p[2]] || []).push(p); const L = [], uT = { value: 0 }, O = new THREE.Object3D();
    for (const k in por) {
      let g; try { g = await gl.loadAsync(c.modelos[k]); } catch (e) { console.warn('pasto', k, e.message); continue; } g.scene.updateMatrixWorld(true);
      g.scene.traverse(o => { if (!o.isMesh) return; if (!o.material.map) { console.error('pasto_cr SIN TEXTURA', k); return; } const ge = o.geometry.clone().applyMatrix4(o.matrixWorld), nn = ge.attributes.normal; if (nn) for (let i = 0; i < nn.count; i++) nn.setXYZ(i, 0, 1, 0); ge.computeBoundingBox(); const H = Math.max(1, ge.boundingBox.max.y);
        const ma = new THREE.MeshStandardMaterial({ map: o.material.map, alphaTest: .42, side: THREE.DoubleSide, roughness: 1, color: c.tono || '#ffffff' });
        ma.onBeforeCompile = s => { s.uniforms.uT = uT; s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', 'float faceDirection = 1.; vec3 normal = normalize(vNormal); vec3 nonPerturbedNormal = normal;'); s.vertexShader = s.vertexShader.replace('void main() {', 'uniform float uT; void main() {').replace('#include <begin_vertex>', `#include <begin_vertex>\n float vk = pow(clamp(position.y / ${H.toFixed(2)}, 0., 1.), 1.6); vec2 vp = instanceMatrix[3].xz; transformed.x += vk * ${(H * .10).toFixed(2)} * (sin(uT * 1.7 + vp.x * 2.1) + .5 * sin(uT * 4.3 + vp.y * 5.)); transformed.z += vk * ${(H * .06).toFixed(2)} * sin(uT * 2.3 + vp.y * 3.);`); };
        const m = new THREE.InstancedMesh(ge, ma, por[k].length); m.frustumCulled = false; m.castShadow = false; m.receiveShadow = true; scene.add(m); L.push({ m, p: por[k] }); });
    }
    actualizables.push(t => { const o = claves(c.op, t, 1); uT.value = t; for (const { m, p } of L) { m.visible = o > .02; if (!m.visible) continue; p.forEach((q, i) => { O.position.copy(P(q[0], q[1], 0)); O.rotation.y = q[4] * Math.PI / 180; O.scale.setScalar(c.escala * q[3] * Math.min(1, o)); O.updateMatrix(); m.setMatrixAt(i, O.matrix); }); m.instanceMatrix.needsUpdate = true; } });
  }
  const cam = () => api.camera || api.cam;
  const RUIDO = `float h2(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
    float n2(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h2(i), h2(i + vec2(1, 0)), f.x), mix(h2(i + vec2(0, 1)), h2(i + vec2(1, 1)), f.x), f.y); }`;
  const VQ = `varying vec2 q; void main() { q = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`;
  const luzMat = (F, u) => new THREE.ShaderMaterial({ vertexShader: VQ, fragmentShader: `varying vec2 q; uniform float t, o; ${RUIDO} ${F}`, uniforms: { t: { value: 0 }, o: { value: 0 }, ...u }, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending });
  // aureola_cr: aro de fuego que mira a la cámara (la tobera del cohete detrás de la cabeza de Chris). u, v, dy (número o claves), radio, op
  function capaAureola(c) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), luzMat(`void main() { vec2 p = q * 2. - 1.; float r = length(p) * 1.6, a = atan(p.y, p.x), n = n2(vec2(cos(a), sin(a)) * 3.2 + vec2(t * 1.3, -t * 2.2)) * .6 + n2(vec2(cos(a), sin(a)) * 9. - t * 3.) * .4;
      float d = r - 1., ar = exp(-d * d * (d < 0. ? 420. : 60. / (.35 + n))), ha = exp(-abs(d) * 5.) * .22; vec3 k = mix(vec3(1., .42, .08), vec3(1., .93, .68), smoothstep(.35, 1., ar)); gl_FragColor = vec4(k * (ar * 1.25 + ha) * o * smoothstep(1.6, 1.3, r), 1.); }`, {}));
    m.renderOrder = 9; m.frustumCulled = false; scene.add(m);
    actualizables.push(t => { const o = claves(c.op, t, 1), C = cam(); m.visible = o > .01; if (!m.visible) return; m.position.copy(P(c.u, c.v, claves(c.dy, t, 0))); m.scale.setScalar(c.radio * 3.2); if (C) m.quaternion.copy(C.quaternion); m.material.uniforms.t.value = t; m.material.uniforms.o.value = o; });
  }
  // chorro_cr: el fuego de la tobera, hacia abajo: dos planos en cruz + humo que se abre al tocar el piso. u, v, dy (claves: altura de la tobera), radio, largo, op
  function capaChorro(c) {
    const F = `void main() { float X = q.x * 2. - 1., Y = 1. - q.y, w = mix(.30, .62, Y) * (1. + .25 * (n2(vec2(q.x * 3., Y * 5. - t * 9.)) - .5)), n = n2(vec2(X * 4., Y * 7. - t * 14.));
      float a = smoothstep(w, w * .25, abs(X)) * smoothstep(1., .25, Y + (n - .5) * .35), k = smoothstep(.5, .0, Y) * smoothstep(w * .6, 0., abs(X)); vec3 col = mix(vec3(1., .36, .06), vec3(1., .92, .72), k); gl_FragColor = vec4(col * a * o * (.75 + .5 * n), 1.); }`;
    const G = new THREE.Group(), L = [0, 1, 2].map(i => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).translate(0, -.5, 0), luzMat(F, {})); m.rotation.y = i * Math.PI / 3; m.renderOrder = 9; m.frustumCulled = false; G.add(m); return m; }); scene.add(G);
    const cv = document.createElement('canvas'); cv.width = cv.height = 96; { const g = cv.getContext('2d'); let sd = 11; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 34; i++) { const a = r() * 6.28, d = 26 * Math.sqrt(r()), x = 48 + d * Math.cos(a), y = 48 + d * Math.sin(a), R = 8 + r() * 13, z = g.createRadialGradient(x, y, 0, x, y, R); z.addColorStop(0, 'rgba(255,255,255,.22)'); z.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = z; g.fillRect(0, 0, 96, 96); } }
    const tn = new THREE.CanvasTexture(cv), N = c.humo ?? 34, S_ = []; for (let i = 0; i < N; i++) { const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: tn, transparent: true, depthWrite: false })); h.renderOrder = 8; scene.add(h); S_.push(h); }
    actualizables.push(t => { const o = claves(c.op, t, 1), y = claves(c.dy, t, 0), A = P(c.u, c.v, y), B = P(c.u, c.v, 0), R = c.radio; G.visible = o > .01; G.position.copy(A); G.scale.set(R * 2.6, c.largo * (.9 + .1 * Math.sin(t * 47)), R * 2.6); for (const m of L) { m.material.uniforms.t.value = t; m.material.uniforms.o.value = o; }
      S_.forEach((h, i) => { h.visible = o > .01; if (!h.visible) return; const f = (i * .618) % 1, k = (t * .5 + f) % 1, a = i * 2.39996, z = R * (.6 + 5.5 * Math.sqrt(k)), cerca = Math.exp(-Math.max(0, y - c.largo) * .8); h.position.set(B.x + z * Math.cos(a), B.y + R * (.35 + 1.1 * k * (1 + f)), B.z + z * Math.sin(a)); h.scale.setScalar(R * (1.4 + 3.4 * k)); h.material.rotation = a + k; const q = Math.pow(1 - k, 2); h.material.color.setRGB(.62 + .38 * q, .56 + .22 * q, .50 + .04 * q); h.material.opacity = .55 * o * cerca * Math.min(1, k * 8) * (1 - k); }); });
  }
  // ventanas_cr: ventanitas encendidas DEBAJO del papel del mapa (la gente que quedó en el refugio). puntos [[u, v, t]…], ancho, alto, giro, color, op
  function capaVentanas(c) {
    const L = c.puntos.map((p, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), luzMat(`uniform vec3 c; void main() { vec2 p = q * 2. - 1.; vec2 e = abs(p) * 1.7; float v = smoothstep(1., .93, e.x) * smoothstep(1., .93, e.y), cr = smoothstep(.05, .09, abs(p.x * 1.7)) * smoothstep(.05, .10, abs(p.y * 1.7)), h = exp(-3.2 * max(0., length(max(e - .9, 0.)))) * .32 * smoothstep(1., .7, max(abs(p.x), abs(p.y))); gl_FragColor = vec4(c * (v * (.35 + .65 * cr) * (.8 + .35 * (1. - q.y)) + h) * o, 1.); }`, { c: { value: new THREE.Color(c.color || '#ffb35c') } })); m.renderOrder = 3; m.frustumCulled = false; scene.add(m); return { m, p, i }; });
    actualizables.push(t => { const O = claves(c.op, t, 1); for (const { m, p, i } of L) { const k = Math.max(0, t - p[2]), e = k <= 0 ? 0 : k < .28 ? (Math.sin(k * 90 + i) > 0 ? .8 : .1) : 1; m.visible = O * e > .01; if (!m.visible) continue; m.position.copy(P(p[0], p[1], .02)); m.rotation.y = (c.giro || 0) * Math.PI / 180; m.scale.set(c.ancho * 1.7, 1, c.alto * 1.7); m.material.uniforms.t.value = t; m.material.uniforms.o.value = O * e * (.92 + .08 * Math.sin(t * 5 + i * 1.7)); } });
  }
  // led_cr: foquito que late (los collares explosivos). puntos [[u, v, h]…], radio, color, hz, op
  function capaLed(c) {
    const L = c.puntos.map((p, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), luzMat(`uniform vec3 c; void main() { float r = length(q * 2. - 1.); gl_FragColor = vec4((c * (smoothstep(.22, .12, r) + .55 * exp(-r * 5.) * smoothstep(1., .5, r)) + vec3(1.) * smoothstep(.12, .03, r) * .8) * o, 1.); }`, { c: { value: new THREE.Color(c.color || '#ff2a1c') } })); m.renderOrder = 12; m.frustumCulled = false; scene.add(m); return { m, p, i }; });
    actualizables.push(t => { const O = claves(c.op, t, 1), C = cam(); for (const { m, p, i } of L) { const f = ((t * (c.hz || 1.1) + i * (c.desfase ?? .13)) % 1 + 1) % 1, k = O * (.12 + .88 * Math.exp(-f * 5)); m.visible = k > .01; if (!m.visible) continue; m.position.copy(P(p[0], p[1], p[2])); if (C) { m.quaternion.copy(C.quaternion); m.position.add(new THREE.Vector3().subVectors(C.position, m.position).normalize().multiplyScalar(c.radio * .8)); } m.scale.setScalar(c.radio * 2); m.material.uniforms.o.value = k; } });
  }
  // ---- 31-dic (revisor de T1) ----
  // contacto_cr: sombra de contacto PEGADA al terreno (la mancha del motor va .06 arriba y a escala de persona se leía «flotando»). items [{t0, t1, pts: [[t, u, v]…], giro (grados o claves; sin él, el rumbo de pts), rx, rz, y (claves, altura absoluta), dy, op}]
  function capaContacto(c) {
    const cv = document.createElement('canvas'); cv.width = cv.height = 128; { const g = cv.getContext('2d'), q = g.createRadialGradient(64, 64, 0, 64, 64, 64); [[0, .96], [.35, .90], [.6, .55], [.82, .16], [1, 0]].forEach(([p, a]) => q.addColorStop(p, `rgba(0,0,0,${a})`)); g.fillStyle = q; g.fillRect(0, 0, 128, 128); }
    const tex = new THREE.CanvasTexture(cv), N = 8;
    for (const d of c.items) {
      const ge = new THREE.PlaneGeometry(1, 1, N, N), po = ge.attributes.position, m = new THREE.Mesh(ge, new THREE.MeshBasicMaterial({ map: tex, color: '#050403', transparent: true, depthWrite: false, fog: false, toneMapped: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -8, polygonOffsetUnits: -8 }));
      m.frustumCulled = false; m.renderOrder = 6; scene.add(m);
      actualizables.push(t => {
        const o = claves(d.op, t, 1) * (c.k ?? 1); m.visible = t >= d.t0 && t <= d.t1 && o > .02; if (!m.visible) return; m.material.opacity = o;
        const K = d.pts; let u = K[0][1], v = K[0][2], i = 0, g = (claves(d.giro, t, 0)) * Math.PI / 180;
        if (K.length > 1) { while (i < K.length - 2 && t > K[i + 1][0]) i++; const s = Math.max(0, Math.min(1, (t - K[i][0]) / Math.max(1e-6, K[i + 1][0] - K[i][0]))); u = K[i][1] + (K[i + 1][1] - K[i][1]) * s; v = K[i][2] + (K[i + 1][2] - K[i][2]) * s; if (d.giro == null) g = Math.atan2(K[i + 1][1] - K[i][1], K[i + 1][2] - K[i][2]); }
        const C = Math.cos(g), Z = Math.sin(g), ya = d.y != null ? claves(d.y, t, 0) : null, dy = claves(d.dy, t, 0);
        for (let b = 0; b <= N; b++) for (let a = 0; a <= N; a++) { const x = (a / N * 2 - 1) * d.rx, z = (b / N * 2 - 1) * d.rz, X = x * C + z * Z, W = -x * Z + z * C, q = P(u + X / api.MAPA, v + W / api.D, .006 + dy); po.setXYZ(b * (N + 1) + a, q.x, ya != null ? ya + .006 : q.y, q.z); }
        po.needsUpdate = true;
      });
    }
  }
  // detalle_cr: grano fino del suelo del juego sobre el suelo pintado (que a ras de cámara se estiraba y salía borroso): multiplica por la textura / su media. u, v, rx, ry, tex, tam (unidades por mosaico), k, op
  async function capaDetalle(c) {
    const im = await api.cargarImg(c.tex), tx = new THREE.Texture(im); tx.colorSpace = THREE.SRGBColorSpace; tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.anisotropy = 16; tx.needsUpdate = true;
    const NX = Math.min(160, Math.ceil(c.rx * 2 / .07)), NY = Math.min(160, Math.ceil(c.ry * 2 / .07)), ge = new THREE.PlaneGeometry(2 * c.rx, 2 * c.ry, NX, NY).rotateX(-Math.PI / 2), po = ge.attributes.position, bx = Float32Array.from(po.array), U = { tD: { value: tx }, uK: { value: 0 }, uT: { value: c.tam || 1 } };
    const m = new THREE.Mesh(ge, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, toneMapped: false, fog: false, polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -5,
      blending: THREE.CustomBlending, blendSrc: THREE.DstColorFactor, blendDst: THREE.SrcColorFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
      vertexShader: 'varying vec2 q, w; void main() { q = uv * 2. - 1.; w = position.xz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `varying vec2 q, w; uniform sampler2D tD; uniform float uK, uT; float L(vec3 x) { return dot(x, vec3(.3, .5, .2)); }
        void main() { vec2 a = w / uT, b = mat2(.8, .6, -.6, .8) * w / (uT * .37) + .31; float M = max(.01, L(textureLod(tD, vec2(.5), 12.).rgb)), d1 = L(texture2D(tD, a).rgb) / M, d2 = L(texture2D(tD, b).rgb) / M;
          float d = clamp(pow(d1, .55) * mix(1., pow(d2, .7), .6), .55, 1.45), e = uK * (1. - smoothstep(.6, 1., length(q))); gl_FragColor = vec4(vec3(.5 * mix(1., d, e)), 1.); }` }));
    m.frustumCulled = false; m.renderOrder = 5; scene.add(m); const cu = c.u, cv_ = c.v; let sello = '';
    actualizables.push(t => { const o = claves(c.op, t, 1); m.visible = o > .02; if (!m.visible) return; U.uK.value = o * (c.k ?? .85);
      const s = [0, .3, -.3].map(f => api.suelo(cu + f * c.rx / api.MAPA, cv_ + f * c.ry / api.D).toFixed(4)).join(); if (s === sello) return; sello = s;
      const O = P(cu, cv_, 0); for (let i = 0; i < po.count; i++) { const x = bx[i * 3], z = bx[i * 3 + 2]; po.setXYZ(i, O.x + x, api.suelo(cu + x / api.MAPA, cv_ + z / api.D) + .005, O.z + z); } po.needsUpdate = true; });
  }
  // cabeza_cr: los marcadores del HUD cuelgan del hueso de la CABEZA (antes: del centro del cuerpo a la altura del modelo de pie). ids [ancla…], sube (fracción de la altura)
  function capaCabeza(c) {
    const D_ = api.anclasDef, hecho = {}, v = new THREE.Vector3();
    actualizables.push(() => { for (const id of c.ids) { if (hecho[id] || !D_[id]) continue; hecho[id] = 1; const orig = D_[id]; let H = null, R = null;
      D_[id] = () => { const p = orig(); if (!p) return p;
        if (!H) for (const r of scene.children) { if (!r.visible || Math.abs(r.position.x - p.x) > 1e-4 || Math.abs(r.position.z - p.z) > 1e-4) continue; r.traverse(o => { if (!H && /^Bip01_?\s?Head$/.test(o.name)) { H = o; R = r; } }); if (H) break; }
        if (!H) return p; R.updateMatrixWorld(true); H.getWorldPosition(v); return new THREE.Vector3(v.x, v.y + (p.y - R.position.y) * (c.sube ?? .16), v.z); }; } });
  }
  return { contacto_cr: async c => capaContacto(c), detalle_cr: async c => capaDetalle(c), cabeza_cr: async c => capaCabeza(c), regalo_cr: async c => capaRegalo(c), suelo_cr: async c => capaSuelo(c), pasto_cr: async c => capaPasto(c), aureola_cr: async c => capaAureola(c), chorro_cr: async c => capaChorro(c), ventanas_cr: async c => capaVentanas(c), led_cr: async c => capaLed(c) };
}
