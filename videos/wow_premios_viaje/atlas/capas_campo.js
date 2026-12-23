// Capas de campo de wow_premios_viaje (Gavilán, 21-dic-2026). Opt-in: escena.modulos = [..., "/videos/wow_premios_viaje/atlas/capas_campo.js"].
//   remolino   columna de agua que gira y se cierra: de ella sale un elemental.  sitios [[u, v, t0]], radio, alto, dur, n, tam, color
export function registrar(api) {
  const { THREE, MAPA, rnd, clamp, P, actualizables } = api;
  async function capaRemolino(c) {
    const N = c.n || 900, S = c.sitios.length, n = N * S, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3), o = new Float32Array(n), a = new Float32Array(n), r = rnd(c.semilla || 8);
    g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('aO', new THREE.BufferAttribute(o, 1)); g.setAttribute('aT', new THREE.BufferAttribute(a, 1));
    const m = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uE: { value: api.H / 2 }, uC: { value: new THREE.Color(c.color || '#a9e8dc') } },
      vertexShader: 'attribute float aT, aO; varying float vO; uniform float uE; void main() { vO = aO; vec4 q = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * q; gl_PointSize = clamp(aT * uE * projectionMatrix[1][1] / -q.z, 0., 300.); }',
      fragmentShader: 'varying float vO; uniform vec3 uC; void main() { vec2 d = gl_PointCoord - .5; float r = length(d) * 2., k = (1. - smoothstep(.3, 1., r)) * vO; if (k < .004) discard; gl_FragColor = vec4(uC + .35 * smoothstep(.5, 0., length(d + vec2(.12, .14))), k); }' }));
    m.frustumCulled = false; m.renderOrder = 7; api.scene.add(m);
    const L = Array.from({ length: n }, () => ({ f: r(), a: r() * 6.283, h: Math.pow(r(), .8), b: Math.floor(r() * 3), j: r() - .5, t: .4 + r() * 1.1 })), R = c.radio ?? .3, H = c.alto ?? .8, T = c.dur ?? 1.3, tam = c.tam ?? .026;
    actualizables.push(t => {
      m.visible = false;
      c.sitios.forEach(([u, v, t0], s) => { const x = t - t0, q = P(u, v, 0), vis = x > 0 && x < T; if (vis) m.visible = true; const sube = clamp(x / (T * .42)), cae = clamp((x - T * .5) / (T * .5));
        for (let i = 0; i < N; i++) { const k = s * N + i, e = L[k]; if (!vis) { a[k] = o[k] = 0; continue; }
          const h = e.h * sube, an = e.b * 2.094 + h * 5.5 - x * 9 + e.j * .75, rr = R * (.45 + .75 * h * h + .35 * Math.exp(-h * 9)) * (1 + cae * 1.1) + e.j * .05;   // tres brazos en hélice, boca abierta
          p[k * 3] = q.x + Math.cos(an) * rr; p[k * 3 + 1] = q.y + .02 + Math.max(0, h * H * (1 - cae * cae) + e.j * .04); p[k * 3 + 2] = q.z + Math.sin(an) * rr; a[k] = tam * e.t; o[k] = Math.min(1, x * 8) * (1 - cae) * .9; } });
      for (const w of ['position', 'aO', 'aT']) g.attributes[w].needsUpdate = true;
    });
  }
  return { remolino: capaRemolino };
}
