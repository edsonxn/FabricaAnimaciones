// Capas de nieve de wow_premios_viaje, toma P1A (Gavilán, 21-dic-2026). Opt-in: escena.modulos = [..., "/videos/wow_premios_viaje/atlas/capas_nieve.js"].
//   nevada   copos que caen con el viento dentro de una caja.  u, v, ancho, alto, hondo, n, tam, op (claves), viento [x, z], cae
//   plumas   plumas que bajan meciéndose y se posan.  sitios [[u, v, t0]], alto (de dónde caen), dur, largo, piso, t1
export function registrar(api) {
  const { THREE, MAPA, claves, rnd, clamp, P, actualizables, anclasDef } = api;
  async function capaNevada(c) {
    const n = c.n || 900, r = rnd(c.semilla || 21), g = new THREE.BufferGeometry(), p = new Float32Array(n * 3), a = new Float32Array(n), W = c.ancho ?? 8, H = c.alto ?? 4, F = c.hondo ?? 8, w = c.viento || [.25, .1], v = c.cae ?? .55;
    g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('aT', new THREE.BufferAttribute(a, 1));
    const L = Array.from({ length: n }, (_, i) => { a[i] = (c.tam ?? .022) * (.45 + r()); return { x: r(), y: r(), z: r(), k: .7 + r() * .6, f: r() * 6.283 }; });
    const m = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uE: { value: api.H / 2 }, uO: { value: 1 }, uC: { value: new THREE.Color(c.color || '#f4f8ff') } },
      vertexShader: 'attribute float aT; varying float vK; uniform float uE; void main() { vec4 q = modelViewMatrix * vec4(position, 1.); vK = smoothstep(.25, .8, -q.z); gl_Position = projectionMatrix * q; gl_PointSize = clamp(aT * uE * projectionMatrix[1][1] / -q.z, 0., 60.); }',
      fragmentShader: 'varying float vK; uniform float uO; uniform vec3 uC; void main() { float k = (1. - smoothstep(.2, 1., length(gl_PointCoord - .5) * 2.)) * uO * vK; if (k < .004) discard; gl_FragColor = vec4(uC, k); }' }));
    m.frustumCulled = false; m.renderOrder = 8; api.scene.add(m); const o = P(c.u, c.v, 0), mod = q => q - Math.floor(q);
    actualizables.push(t => { const op = claves(c.op, t, 1); m.visible = op > .01; if (!m.visible) return; m.material.uniforms.uO.value = op;
      L.forEach((q, i) => { p[i * 3] = o.x + (mod(q.x + w[0] * t * q.k / W) - .5) * W + Math.sin(t * 1.3 * q.k + q.f) * .06; p[i * 3 + 1] = mod(q.y - v * q.k * t / H) * H; p[i * 3 + 2] = o.z + (mod(q.z + w[1] * t * q.k / F) - .5) * F; }); g.attributes.position.needsUpdate = true; });
  }
  function dibujo(r) {                                                         // una pluma de búho: barbas pardas con franjas crema y su cañón
    const c = document.createElement('canvas'); c.width = 192; c.height = 640; const g = c.getContext('2d'), eje = y => 96 + 16 * Math.sin((y - 60) / 520 * 1.7);
    for (let i = 0; i < 560; i++) { const y = 46 + i * .86, k = (y - 46) / 482, w = 62 * Math.pow(Math.sin(Math.PI * Math.min(1, .06 + k * .90)), .62), fr = Math.sin(y * .105 + r() * .25) > .25;
      for (const s of [-1, 1]) { if (r() < .015) continue; g.strokeStyle = fr ? `rgb(${88 + r() * 24},${60 + r() * 16},${38 + r() * 12})` : `rgb(${226 + r() * 20},${206 + r() * 18},${170 + r() * 20})`; g.lineWidth = 2.1; g.beginPath(); g.moveTo(eje(y), y); g.quadraticCurveTo(eje(y) + s * w * .55, y - 6, eje(y) + s * w * (.93 + r() * .1), y - 28 - r() * 8); g.stroke(); } }
    g.strokeStyle = '#f3e6c8'; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); for (let y = 40; y <= 628; y += 6) g[y > 40 ? 'lineTo' : 'moveTo'](eje(y), y); g.stroke(); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t;
  }
  async function capaPlumas(c) {
    const r = rnd(c.semilla || 31), La = c.largo ?? .30, F = c.sitios.map(([u, v, t0], i) => {
      const g = new THREE.PlaneGeometry(La * .3, La, 6, 24), q = g.attributes.position; for (let k = 0; k < q.count; k++) q.setZ(k, .10 * La * Math.pow(q.getY(k) / La * 2, 2) - .35 * Math.abs(q.getX(k))); g.computeVertexNormals();
      const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: dibujo(r), alphaTest: .35, side: THREE.DoubleSide, roughness: .85 })); m.castShadow = m.receiveShadow = true; const e = new THREE.Group(); m.rotation.x = -Math.PI / 2; e.add(m); api.scene.add(e); if (c.ancla) anclasDef[`${c.ancla}${i + 1}`] = () => e.position.clone(); return { e, u, v, t0, f: r() * 6.283, g: r() * 6.283 };
    });
    actualizables.push(t => F.forEach(q => { const s = t - q.t0, D = c.dur ?? 1.8, k = clamp(s / D), am = Math.pow(1 - k, .6), o = P(q.u, q.v, 0), w = s * 3.1 + q.f; q.e.visible = s > 0 && t < (c.t1 ?? 1e9); if (!q.e.visible) return;
      q.e.position.set(o.x + Math.sin(w) * .22 * am, o.y + (c.piso ?? .05) + (c.alto ?? 1.6) * (1 - k) - .05 * Math.cos(2 * w) * am, o.z + Math.cos(w * .7) * .10 * am); q.e.rotation.set(.30 * Math.cos(w * .7) * am, q.g + s * .5 * am, -.75 * Math.cos(w) * am); }));
  }
  return { nevada: capaNevada, plumas: capaPlumas };
}
