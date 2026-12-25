// SUELO FINO (Ajolote, 24-dic-2026; docs/atlas3d_capas.md §15.2). Módulo opt-in: E.modulos += '/nucleo/atlas3d/capas_suelo.js'
// {tipo:'suelo_fino', malla:'^suelo$', marco:[x0,x1,z0,z1], mascara:'….png', capas:{tierra, tierra2, pasto, camino}, …}   (después de la capa 'mundo')
// Repinta una malla de suelo YA cargada: losetas del juego en mosaico real (no una foto estirada), sin repetición visible,
// mezcladas por ALTURA (la tierra se mete entre las piedras) con una máscara, y con relieve de luz. No mueve ni un vértice.
//   mascara: R = camino/empedrado · G = pasto · B = sombra al pie de las cosas. Coordenadas de la malla (yardas), marco = lo que cubre.
//   capas.<k> = {url, yd: yardas que mide una loseta, tinte, bulto: relieve en yardas}
export async function registrar(api) {
  const { THREE } = api, carga = new THREE.TextureLoader();
  const RUIDO = `
    float sfH(vec2 p) { vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
    float sfN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(sfH(i), sfH(i + vec2(1, 0)), f.x), mix(sfH(i + vec2(0, 1)), sfH(i + vec2(1, 1)), f.x), f.y); }
    float sfF(vec2 p) { return sfN(p) * .5 + sfN(p * 2.03 + 7.1) * .3 + sfN(p * 4.1 + 3.7) * .2; }
    // loseta sin repetición (I. Quilez, «texture repetition»): dos lecturas desfasadas al azar según una mancha grande
    // devuelve el color y, en g, la pendiente del relieve por loseta (medida en la imagen, no entre píxeles vecinos: así no salen dientes)
    vec3 sfT(float c, vec2 u, vec2 dx, vec2 dy, out vec2 g) {
      float k = sfN(u * .37 + 5.) * 8., i = floor(k), f = fract(k);
      vec2 a = sin(vec2(3., 7.) * i), b = sin(vec2(3., 7.) * (i + 1.));
      vec3 A = textureGrad(sfT_c, vec3(u + a, c), dx, dy).rgb, B = textureGrad(sfT_c, vec3(u + b, c), dx, dy).rgb;
      float w = smoothstep(.2, .8, f - .1 * dot(A - B, vec3(1.)));
      g = (mix(textureGrad(sfT_g, vec3(u + a, c), dx, dy).rg, textureGrad(sfT_g, vec3(u + b, c), dx, dy).rg, w) - .5) * 256.;
      return mix(A, B, w);
    }
    float sfL(vec3 c) { return dot(c, vec3(.3, .59, .11)); }`;
  async function capaSueloFino(c) {
    const re = new RegExp(c.malla || '^suelo$', 'i'), mallas = [];
    api.scene.traverse(o => { if (o.isMesh && (re.test(o.name) || re.test(o.parent?.name || ''))) mallas.push(o); });
    if (!mallas.length) throw new Error('suelo_fino: no hay malla ' + re);
    const tex = async (url, srgb, rep) => { const t = await carga.loadAsync(url); t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.wrapS = t.wrapT = rep ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; t.anisotropy = rep ? 16 : 1; t.flipY = false; return t; };      // sin voltear: la fila 0 de la máscara es z0
    const K = c.capas, N = ['tierra', 'tierra2', 'pasto', 'camino'], m = c.marco, col = x => { const k = new THREE.Color(1, 1, 1); if (Array.isArray(x)) k.setRGB(...x); else if (x) k.set(x); return k; };
    const u = { sfM: { value: await tex(c.mascara, false, false) }, sfMa: { value: new THREE.Vector4(m[0], m[2], 1 / (m[1] - m[0]), 1 / (m[3] - m[2])) }, sfLuz: { value: c.luz ?? 1 }, sfVar: { value: c.variacion ?? .5 }, sfSoc: { value: c.pie ?? .55 } };
    const L = 1024, col4 = new Uint8Array(L * L * 16), gra4 = new Uint8Array(L * L * 16);      // las 4 losetas en UNA textura de capas, y otra con su pendiente
    for (let i = 0; i < 4; i++) {
      const im = await new THREE.ImageLoader().loadAsync(K[N[i]].url), cv = document.createElement('canvas'); cv.width = cv.height = L; const x = cv.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, L, L);
      const d = x.getImageData(0, 0, L, L).data; col4.set(d, i * L * L * 4); let h = new Float32Array(L * L); for (let q = 0; q < L * L; q++) h[q] = (d[q * 4] * .3 + d[q * 4 + 1] * .59 + d[q * 4 + 2] * .11) / 255;
      const E = (a, b) => (a & (L - 1)) + (b & (L - 1)) * L; for (let v = 0; v < 2; v++) { const n = new Float32Array(L * L); for (let b = 0; b < L; b++) for (let a = 0; a < L; a++) { let t = 0; for (let j = -1; j < 2; j++) for (let k = -1; k < 2; k++) t += h[E(a + k, b + j)]; n[E(a, b)] = t / 9; } h = n; }
      for (let b = 0; b < L; b++) for (let a = 0; a < L; a++) { const o = (i * L * L + E(a, b)) * 4, g = z => Math.max(0, Math.min(255, 127.5 + z * 2 * 255)); gra4[o] = g(h[E(a + 1, b)] - h[E(a - 1, b)]); gra4[o + 1] = g(h[E(a, b + 1)] - h[E(a, b - 1)]); gra4[o + 3] = 255; }      // (dh por 2 texeles)·2 → ×256 = dh por loseta
    }
    const capas4 = (d, srgb) => { const t = new THREE.DataArrayTexture(d, L, L, 4); t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 16; t.needsUpdate = true; return t; };
    u.sfT_c = { value: capas4(col4, true) }; u.sfT_g = { value: capas4(gra4, false) };
    for (const n of N) { const k = K[n]; u['sfC_' + n] = { value: col(k.tinte) }; u['sfE_' + n] = { value: new THREE.Vector2(1 / (k.yd || 3), k.bulto ?? .03) }; }
    for (const o of mallas) {
      const lista = Array.isArray(o.material) ? o.material : [o.material];
      for (const mat of lista) {
        const antes = mat.onBeforeCompile, llave = mat.customProgramCacheKey.call(mat);
        mat.onBeforeCompile = function (sh, r) {
          antes.call(mat, sh, r); Object.assign(sh.uniforms, u);
          sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vSf; varying vec3 vSfX, vSfZ;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvSf = position.xz; vSfX = (modelViewMatrix * vec4(1., 0., 0., 0.)).xyz; vSfZ = (modelViewMatrix * vec4(0., 0., 1., 0.)).xyz;');
          sh.fragmentShader = sh.fragmentShader.replace('#include <map_pars_fragment>', `#include <map_pars_fragment>
            varying vec2 vSf; varying vec3 vSfX, vSfZ; uniform highp sampler2DArray sfT_c, sfT_g; uniform sampler2D sfM; uniform vec4 sfMa; uniform float sfLuz, sfVar, sfSoc; vec2 sfPen;
            ${N.map(n => `uniform vec3 sfC_${n}; uniform vec2 sfE_${n};`).join('\n')}
            ${RUIDO}`)
            .replace('#include <map_fragment>', `{
            vec2 p = vSf, px = dFdx(p), py = dFdy(p); vec3 M = texture2D(sfM, (p - sfMa.xy) * sfMa.zw).rgb;
            float g1 = sfF(p * .11), g2 = sfF(p * .55 + 11.), g3 = sfF(p * 2.3 + 23.);
            ${N.map((n, i) => `vec2 u_${n} = p * sfE_${n}.x; vec2 g_${n}; vec3 t_${n} = sfT(${i}., ${n === 'camino' ? `u_${n} + .02 * g2` : `mat2(.8, .6, -.6, .8) * u_${n}`}, ${n === 'camino' ? `px * sfE_${n}.x, py * sfE_${n}.x` : `mat2(.8, .6, -.6, .8) * px * sfE_${n}.x, mat2(.8, .6, -.6, .8) * py * sfE_${n}.x`}, g_${n});${n === 'camino' ? '' : ` g_${n} = g_${n} * mat2(.8, .6, -.6, .8);`} float l_${n} = sfL(t_${n}); t_${n} *= sfC_${n};`).join('\n')}
            // cada capa pelea su lugar con su propia altura: borde irregular, no una mancha de aerógrafo
            float wC = clamp(M.r * 1.25 - .55 * g2 * (1.4 - M.r) - .18 * g3, 0., 1.), wP = clamp(M.g * 1.5 - (1. - g1) * .5 - .4 * g3, 0., 1.), w2 = smoothstep(.40, .62, g2 * .6 + g1 * .4);
            vec4 W = vec4((1. - w2), w2, wP * 1.6, wC * 1.9), A = vec4(l_tierra, l_tierra2, l_pasto * 1.1, l_camino) * .9 + W; A *= step(.02, W);
            float mx = max(max(A.x, A.y), max(A.z, A.w)) - .22; vec4 b = max(A - mx, 0.); b /= b.x + b.y + b.z + b.w;
            vec3 co = t_tierra * b.x + t_tierra2 * b.y + t_pasto * b.z + t_camino * b.w;
            sfPen = g_tierra * (sfE_tierra.x * sfE_tierra.y * b.x) + g_tierra2 * (sfE_tierra2.x * sfE_tierra2.y * b.y) + g_pasto * (sfE_pasto.x * sfE_pasto.y * b.z) + g_camino * (sfE_camino.x * sfE_camino.y * b.w);
            co *= mix(1., (.55 + .9 * g1) * (.8 + .4 * g2), sfVar) * (1. - sfSoc * M.b);
            diffuseColor.rgb *= co * sfLuz; }`)
            .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
            { float sd = length(vViewPosition) / length(vSfX), lj = mix(.3, 1., smoothstep(1., 7., sd)) / (1. + pow(sd / 26., 2.));      // de muy cerca el relieve se suaviza: exagerado parece plástico
               normal = normalize(normal - lj * (sfPen.x * normalize(vSfX) + sfPen.y * normalize(vSfZ))); }`);
        };
        mat.customProgramCacheKey = () => llave + '|suelo_fino'; mat.map = null; mat.roughness = c.rugoso ?? 1; mat.needsUpdate = true;
      }
    }
  }
  // {tipo:'filo', lista:[{de, a, u, v, yg, desde:[du, dv, dy en yardas], color, int, abre}]}: luz de luna por detrás de UNA figura que se pierde en lo negro, sin alumbrar el fondo
  async function capaFilo(c) {
    const F = v => api.E._mundoYG ? api.E._mundoYG(v) : v, s = new THREE.SpotLight('#8fb0ff', 0, 0, .3, .8, api.E.mate ? 1e-4 : 0); api.scene.add(s, s.target);
    api.actualizables.push(t => { const p = c.lista.find(p => t >= p.de && t < p.a); s.intensity = p ? p.int ?? 3 : 0; if (!p) return; const Y = F(1) - F(0), x = (p.u - .5) * api.MAPA, z = (p.v - .5) * api.D; s.color.set(p.color || '#8fb0ff'); s.angle = (p.abre ?? 14) * Math.PI / 180; s.target.position.set(x, F(p.yg + 1.1), z); s.position.set(x + p.desde[0] * Y, F(p.yg + p.desde[2]), z + p.desde[1] * Y); s.distance = (Math.hypot(...p.desde) + 2.2) * Y; s.updateMatrixWorld(); s.target.updateMatrixWorld(); });
  }
  return { suelo_fino: capaSueloFino, filo: capaFilo };
}
