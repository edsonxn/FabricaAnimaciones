// KIT ATLAS VOXEL · CAPAS DE MAPPED IN BLOCKS [Ajolote 23-dic-2026]. Módulo opcional: E.modulos = ['/nucleo/atlas3d/minecraft/capas_mc.js'].
// Nada de esto toca una toma que no lo pida. Documentación: docs/estilo_atlas3d.md §11.5 · atajo en Python: minecraft/aire.py
//   aire_mc    hora del día con los colores del juego: cielo en degradado, sol/luna cuadrados, estrellas, nubes 3D de bloques,
//              bruma del color del horizonte, luz y revelado (sustituye a cielo_mc y al revelado café de E.ambientacion)
//   vida_mc    las capas voxel dejan de ser maqueta: hojas y matas al viento, agua que corre, piedra y pasto con variación por
//              bloque y sombras de nube que cruzan el suelo
//   texto_mc   letras y cifras construidas con bloques de verdad (textura del juego), que caen, se asientan y se derrumban
export function registrar(api) {
  const { THREE, MAPA, claves, rnd, clamp, actualizables, posCamara, anclasDef } = api;
  const TEX = '/videos/_kit_atlas3d/modelos_mc/textures/', cargador = new THREE.TextureLoader();
  const tex = async (r, srgb = true) => { const t = await cargador.loadAsync(TEX + r); if (srgb) t.colorSpace = THREE.SRGBColorSpace;
    t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return t; };
  const pixeles = im => { const k = document.createElement('canvas'); k.width = im.width; k.height = im.height;
    const g = k.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0); return g.getImageData(0, 0, im.width, im.height); };

  // ---------------------------------------------------------------- AIRE
  // cenit/horizonte del día = color de cielo y de niebla de la llanura en el juego (7907327 y 12638463). sol/relleno = E.ambientacion
  const HORAS = {
    dia:       { cenit: '#5f97ff', horiz: '#c0d8ff', bruma: '#b4cff8', brumaK: .14, luz: '#fff4e0', suelo: '#93a07a', sol: 1.75, relleno: 1.22, noche: 0, sat: 1.18, contraste: 1.1, tinte: [1.02, 1, .97], nube: '#ffffff', estrellas: 0 },
    dorada:    { cenit: '#5b83cf', horiz: '#ffd3a0', bruma: '#eec39a', brumaK: .13, luz: '#ffdcb0', suelo: '#8f8a7c', sol: 1.85, relleno: 1.1, noche: 0, sat: 1.06, contraste: 1.1, tinte: [1.02, 1, .97], nube: '#ffe9d2', estrellas: 0 },
    noche:     { cenit: '#070d26', horiz: '#26386e', bruma: '#1d2b57', brumaK: .13, luz: '#a9c0ff', suelo: '#30406a', sol: 1.6, relleno: 1.5, noche: .62, sat: 1.08, contraste: 1.04, tinte: [.98, 1, 1.05], nube: '#51618f', estrellas: 1 },
    nether:    { cenit: '#1c0505', horiz: '#4a1a14', bruma: '#4a1a14', brumaK: .20, luz: '#ffb27a', suelo: '#c4532a', sol: 1.05, relleno: 1.25, noche: 0, sat: 1, contraste: 1.06, tinte: [1.01, 1, .98], nube: null, estrellas: 0 },
    end:       { cenit: '#0c0816', horiz: '#3d2c52', bruma: '#30243f', brumaK: .12, luz: '#efe6ff', suelo: '#6a5c86', sol: 1.05, relleno: 1.1, noche: 0, sat: 1.08, contraste: 1.08, tinte: [1, .99, 1.03], nube: null, estrellas: .35 },
  };
  const C = h => new THREE.Color(h || '#ffffff'), aire = { op: 1 }; let N0 = null;
  function mezcla(t, hora) {                                      // hora: 'dia' o [[t, 'dia'], [t, 'dorada'], …] (se funde de una a otra)
    if (typeof hora === 'string') return N0 == null ? [HORAS[hora], HORAS[hora], 0] : [HORAS[hora], HORAS.noche, clamp(claves(N0, t, 0), 0, 1)];   // E.noche de la toma (días que pasan) sigue mandando
    if (t <= hora[0][0]) return [HORAS[hora[0][1]], HORAS[hora[0][1]], 0];
    for (let i = 0; i < hora.length - 1; i++) if (t <= hora[i + 1][0]) {
      const x = (t - hora[i][0]) / Math.max(hora[i + 1][0] - hora[i][0], 1e-6); return [HORAS[hora[i][1]], HORAS[hora[i + 1][1]], x * x * (3 - 2 * x)]; }
    const u = HORAS[hora[hora.length - 1][1]]; return [u, u, 0];
  }
  async function capaAire(c) {
    const E = api.E, scene = api.scene, hora = c.hora || 'dia';
    for (const h of typeof hora === 'string' ? [hora] : hora.map(k => k[1])) if (!HORAS[h]) throw new Error('aire_mc: hora desconocida «' + h + '» (' + Object.keys(HORAS).join(', ') + ')');
    N0 = E.noche ?? null; E.brumaCielo = false;                                         // la bruma se come el terreno lejano, nunca el cielo
    const AM = E.ambientacion = Object.assign({}, typeof E.ambientacion === 'object' ? E.ambientacion : {});
    AM.vineta = c.vineta ?? .16; AM.ao = c.ao ?? .5; AM.solTinte = 0;
    const U = { uA: { value: C() }, uB: { value: C() }, uOp: { value: 1 }, uE: { value: 0 }, uT: { value: 0 } };
    const domo = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 24), new THREE.ShaderMaterial({ uniforms: U, side: THREE.BackSide, transparent: true, depthWrite: false, depthTest: true,
      vertexShader: 'varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * modelViewMatrix * vec4(position, 1.); gl_Position = p.xyww; gl_Position.z *= .999999; }',
      fragmentShader: `varying vec3 vD; uniform vec3 uA, uB; uniform float uOp, uE, uT;
        float h3(vec3 p) { p = fract(p * .1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
        void main() { vec3 d = normalize(vD); float h = clamp(d.y, 0., 1.);
          vec3 col = mix(uB, uA, 1. - pow(1. - h, 3.2));
          if (uE > 0. && d.y > .02) { vec3 a = abs(d); vec2 q = a.y > a.x && a.y > a.z ? d.xz / a.y : a.x > a.z ? d.zy / a.x : d.xy / a.z;   // estrellas CUADRADAS
            vec2 k = q * 90.; vec2 i = floor(k), f = fract(k); float r = h3(vec3(i, 7.)); float s = step(.972, r) * step(abs(f.x - .5), .16) * step(abs(f.y - .5), .16);
            col += s * uE * smoothstep(.02, .3, d.y) * (.55 + .45 * sin(uT * (1. + r * 3.) + r * 90.)) * vec3(.85, .9, 1.) * 1.2; }
          gl_FragColor = vec4(col, uOp); }` }));
    domo.scale.setScalar(900); domo.frustumCulled = false; domo.renderOrder = -100; scene.add(domo);
    const astro = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: await tex('environment/sun.png'), blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, fog: false }));
    astro.renderOrder = -95; scene.add(astro);

    // nubes 3D («fancy»): cada texel opaco de clouds.png = caja de 12 × 4 × 12 bloques; solo las caras que se ven
    const cel = c.pixel || 7.3, NG = Math.min(c.nubesN || 90, 128), im = (await tex('environment/clouds.png')).image, px = pixeles(im);
    const hay = (i, j) => px.data[(((j % im.height) + im.height) % im.height * im.width + ((i % im.width) + im.width) % im.width) * 4 + 3] > 100;
    const pos = [], col = [], alto = cel / 3; const cara = (v, k) => { for (const q of [0, 1, 2, 0, 2, 3]) { pos.push(...v[q]); col.push(k, k, k * 1.02); } };
    const i0 = c.nubesDe?.[0] ?? 40, j0 = c.nubesDe?.[1] ?? 90;
    for (let j = 0; j < NG; j++) for (let i = 0; i < NG; i++) { if (!hay(i0 + i, j0 + j)) continue;
      const x = (i - NG / 2) * cel, z = (j - NG / 2) * cel, X = x + cel, Z = z + cel, Y = alto;
      cara([[x, 0, z], [X, 0, z], [X, 0, Z], [x, 0, Z]], .80); cara([[x, Y, Z], [X, Y, Z], [X, Y, z], [x, Y, z]], 1);
      if (!hay(i0 + i - 1, j0 + j)) cara([[x, 0, z], [x, 0, Z], [x, Y, Z], [x, Y, z]], .90);
      if (!hay(i0 + i + 1, j0 + j)) cara([[X, 0, Z], [X, 0, z], [X, Y, z], [X, Y, Z]], .90);
      if (!hay(i0 + i, j0 + j - 1)) cara([[X, 0, z], [x, 0, z], [x, Y, z], [X, Y, z]], .94);
      if (!hay(i0 + i, j0 + j + 1)) cara([[x, 0, Z], [X, 0, Z], [X, Y, Z], [x, Y, Z]], .96); }
    const gn = new THREE.BufferGeometry(); gn.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); gn.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
    const nubes = new THREE.Mesh(gn, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, side: THREE.DoubleSide, fog: false }));
    nubes.position.y = c.nubesY ?? 60; nubes.renderOrder = -80; nubes.frustumCulled = false; scene.add(nubes);

    const a = C(), fijo = (o, k, A, B, x) => o.copy(C(A[k])).lerp(a.copy(C(B[k])), x), num = (k, A, B, x) => A[k] + (B[k] - A[k]) * x;
    actualizables.push(t => {                                     // antes de luces(): números de luz y revelado
      const [A, B, x] = mezcla(t, hora), op = aire.op = claves(c.op, t, 1);
      E.noche = num('noche', A, B, x); AM.sol = num('sol', A, B, x) * (c.solK ?? 1); AM.relleno = num('relleno', A, B, x) * (c.rellenoK ?? 1);
      AM.brumaColor = '#' + fijo(C(), 'bruma', A, B, x).getHexString();
      AM.sat = num('sat', A, B, x); AM.contraste = num('contraste', A, B, x); AM.tinte = [0, 1, 2].map(i => A.tinte[i] + (B.tinte[i] - A.tinte[i]) * x);
    });
    posCamara.push(t => {                                         // después de luces() y de la cámara: colores y cielo
      const [A, B, x] = mezcla(t, hora), op = aire.op, cam = api.camera, n = num('noche', A, B, x);
      // la bruma del motor cuenta en distancias al foco: con la cámara a 2 u de un letrero, el árbol de al lado quedaba en la niebla
      AM.bruma = num('brumaK', A, B, x) * op * claves(c.bruma, t, 1) * clamp(api.distFoco / 16, .1, 1);
      fijo(api.sol.color, 'luz', A, B, x); api.cielo.color.copy(C(n > .3 ? '#7f97d8' : '#dbe8ff')); fijo(api.cielo.groundColor, 'suelo', A, B, x);
      fijo(U.uA.value, 'cenit', A, B, x); fijo(U.uB.value, 'horiz', A, B, x); U.uOp.value = op; U.uE.value = num('estrellas', A, B, x); U.uT.value = t;
      domo.visible = op > .01; domo.position.copy(cam.position);
      const d = new THREE.Vector3(...(c.dir || E.sol || [-40, 70, -30])).normalize();
      astro.visible = op > .01 && !!A.nube; astro.position.copy(cam.position).addScaledVector(d, 700); astro.lookAt(cam.position); astro.scale.setScalar(c.solTam || 90); astro.material.opacity = op * (1 - .55 * n);
      // las nubes se apagan solas cuando la cámara sube hasta ellas (antes había que quitarlas a mano: tapaban el mapa)
      const oN = op * clamp((nubes.position.y - cam.position.y) / 14 - .3, 0, 1) * (c.nubes ?? .88);
      nubes.visible = oN > .01 && !!A.nube && !!B.nube; nubes.position.x = t * (c.viento ?? .55); nubes.material.opacity = oN; if (nubes.visible) fijo(nubes.material.color, 'nube', A, B, x);
    });
  }

  // ---------------------------------------------------------------- VIDA (parche de las capas `voxel`: va DESPUÉS de ellas en la lista)
  async function capaVida(c) {
    const V = { vT: { value: 0 }, vV: { value: c.viento ?? 1 }, vM: { value: c.manchas ?? 1 }, vN: { value: c.sombraNube ?? .20 }, vA: { value: c.agua ?? 1 }, vCl: { value: null } };
    const nt = await tex('environment/clouds.png', false); nt.wrapS = nt.wrapT = THREE.RepeatWrapping; nt.magFilter = THREE.LinearFilter; V.vCl.value = nt;
    const hojas = {};                                             // atlas → casillas de follaje (para que solo ellas se muevan)
    for (const k of api.E.capas) if (k.tipo === 'voxel') { const J = await (await fetch(k.datos)).json(); const cas = new Set();
      for (const [n, i] of Object.entries(J.tiles)) if (/leaves|vine/.test(n)) cas.add(i); hojas[k.datos.slice(0, k.datos.lastIndexOf('/') + 1) + J.atlas] = { cas, cel: J.celda }; }
    const PV = `\nattribute float aHoja; uniform float vT, vV; varying vec3 vB, vBn, vW; varying float vHj;\n`;
    const ONDA = `\n{ vB = position; vBn = normal; vHj = aHoja;
      if (aHoja > 0.) { vec3 b = position; float raf = .55 + .45 * sin(vT * .8 - (b.x * .6 + b.z * .35) * .16);
        vec3 o = aHoja > 1.5 ? vec3(sin(vT * 2.3 + b.x * .9 + b.z * .5), 0., cos(vT * 1.9 + b.z * .8)) * .13 * clamp(b.y - aC.y + .5, 0., 1.)
                             : vec3(sin(vT * 1.7 + b.x * .8 + b.y * .7), .5 * sin(vT * 2.1 + b.z * .9), cos(vT * 1.5 + b.z * .7 + b.y * .5)) * .055;
        transformed += o * raf * vV; } vW = (modelMatrix * vec4(transformed, 1.)).xyz; }\n`;
    const PF = `\nuniform float vT, vM, vN, vA; uniform sampler2D vCl; varying vec3 vB, vBn, vW; varying float vHj;
      float vh(vec3 p) { p = fract(p * vec3(.1031, .1030, .0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
      float vn(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(mix(vh(i), vh(i + vec3(1,0,0)), f.x), mix(vh(i + vec3(0,1,0)), vh(i + vec3(1,1,0)), f.x), f.y),
                   mix(mix(vh(i + vec3(0,0,1)), vh(i + vec3(1,0,1)), f.x), mix(vh(i + vec3(0,1,1)), vh(i + vec3(1,1,1)), f.x), f.y), f.z); }\n`;
    const SOLIDO = `\n{ float bl = vh(floor(vB - vBn * .5) + .5), g = vn(vB / 11.), g2 = vn(vB / vec3(23., 5., 23.) + 9.);
      float lado = 1. - abs(vBn.y);
      diffuseColor.rgb *= 1. + vM * ((bl - .5) * .22 + (g - .5) * .72 + lado * (g2 - .5) * .62);
      diffuseColor.rgb *= mix(vec3(1.), vec3(1.22, 1.08, .62), clamp((g - .52) * 3., 0., 1.) * vM * (1. - lado));
      vec2 q = (vW.xz + vec2(vT * .55, 0.)) / (7.3 * 256.) * 1.7 + .37; diffuseColor.rgb *= 1. - vN * smoothstep(.35, .65, texture2D(vCl, q).a); }\n`;
    const AGUA = `\n{ float lado = 1. - abs(vBn.y); vec3 p = floor(vB * 8.) / 8.; vec2 q = lado > .5 ? vec2(p.x + p.z, p.y * .32 + vT * 1.9) : p.xz * .55 + vec2(vT * .35, vT * .2);
      float n = vn(vec3(q.x * (lado > .5 ? 2.2 : 1.), q.y, 1.)), n2 = vn(vec3(q * 2.3 + 4., vT * .5));
      float lejos = clamp(1.6 - fwidth(vB.x + vB.y + vB.z) * 1.5, 0., 1.);
      diffuseColor.rgb *= 1. + vA * lejos * (n - .5) * (lado > .5 ? .9 : .45);
      diffuseColor.rgb += vA * lejos * smoothstep(.70, .86, n * .6 + n2 * .4) * vec3(.30, .42, .50) * (lado > .5 ? 1. : .55); }\n`;
    const parche = (mat, agua, sombra) => { const ant = mat.onBeforeCompile, clave = (agua ? 'a' : 's') + (sombra ? 'd' : '');
      mat.onBeforeCompile = (sh, r) => { ant.call(mat, sh, r); Object.assign(sh.uniforms, V);
        sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>' + PV).replace('#include <project_vertex>', ONDA + '#include <project_vertex>');
        if (!sombra) sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>' + PF).replace('#include <color_fragment>', '#include <color_fragment>' + (agua ? AGUA : SOLIDO)); };
      mat.customProgramCacheKey = () => 'mcvida_' + clave; mat.needsUpdate = true; };
    let n = 0;
    api.scene.traverse(o => { const g = o.isMesh && o.geometry; if (!g || !g.attributes.aT || g.attributes.aHoja) return;
      const agua = o.material.isMeshBasicMaterial, planta = o.material.side === THREE.DoubleSide, uv = g.attributes.uv.array, N = uv.length / 2, H = new Float32Array(N);
      const info = hojas[decodeURI(new URL(o.material.map.image.src).pathname)];
      if (planta) H.fill(2); else if (!agua && info) { const [P, , W, HH] = info.cel, col = Math.floor(W / P);
        for (let i = 0; i < N; i++) if (info.cas.has(Math.floor((1 - uv[i * 2 + 1]) * HH / P) * col + Math.floor(uv[i * 2] * W / P))) H[i] = 1; }
      g.setAttribute('aHoja', new THREE.BufferAttribute(H, 1)); parche(o.material, agua, false);
      if (o.customDepthMaterial) parche(o.customDepthMaterial, agua, true); n++; });
    if (!n) throw new Error('vida_mc: no hay capas voxel antes que ella en la lista');
    actualizables.push(t => { V.vT.value = t; });
  }

  // ---------------------------------------------------------------- TEXTO DE BLOQUES
  // c: texto (renglones con \n), en [x, y, z] en bloques de la capa `mundo` (y = base), tam (bloques por píxel de letra, 1), bloque
  //    ('gold_block'), giro (° sobre y), t0, reparte (s que tarda en caer todo, .9), cae (altura desde la que cae), t1 (se derrumba), ancla
  let fuente = null;
  async function capaTexto(c) {
    fuente = fuente || pixeles((await tex('font/ascii.png')).image);
    const v = api.E.capas.find(k => k.tipo === 'voxel' && (!c.mundo || k.id === c.mundo)), J = v ? await (await fetch(v.datos)).json() : {}, m = J.mapa || {};
    const b = v?.bloque ?? m.bloque ?? 1, O = v?.origen || [((m.u0 ?? .5) - .5) * MAPA, v?.y0 ?? .002, ((m.v0 ?? .5) - .5) * api.D], s = b * (c.tam || 1);
    const P = [], lineas = String(c.texto).split('\n'), cw = fuente.width / 16;
    const an = ch => { const k = ch.charCodeAt(0); if (ch === ' ') return 3; let w = 0; for (let x = 0; x < cw; x++) for (let y = 0; y < cw; y++) if (fuente.data[((Math.floor(k / 16) * cw + y) * fuente.width + (k % 16) * cw + x) * 4 + 3] > 99) w = x + 1; return w; };
    lineas.forEach((l, li) => { const W = [...l].reduce((q, ch) => q + an(ch) + 1, -1); let x0 = -W / 2;
      for (const ch of l) { const k = ch.charCodeAt(0), w = an(ch); if (k < 32 || k > 126) throw new Error('texto_mc: solo ASCII, no «' + ch + '»');
        for (let y = 0; y < cw; y++) for (let x = 0; x < w; x++) if (ch !== ' ' && fuente.data[((Math.floor(k / 16) * cw + y) * fuente.width + (k % 16) * cw + x) * 4 + 3] > 99) P.push([x0 + x + .5, (lineas.length - 1 - li) * 9 + 6 - y + .5]);
        x0 += w + 1; } });
    const mat = new THREE.MeshLambertMaterial({ map: await tex('block/' + (c.bloque || 'gold_block') + '.png'), emissive: c.brillo ? C(c.color || '#ffffff') : C('#000000'), emissiveIntensity: c.brillo || 0 });
    if (c.brillo) mat.emissiveMap = mat.map; if (c.color) mat.color = C(c.color);
    const M = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), mat, P.length); M.castShadow = M.receiveShadow = true; M.frustumCulled = false;
    const g = new THREE.Group(); g.position.set(O[0] + c.en[0] * b, O[1] + c.en[1] * b, O[2] + c.en[2] * b); g.rotation.y = (c.giro || 0) * Math.PI / 180; g.scale.setScalar(s); g.add(M); api.scene.add(g);
    const r = rnd(c.semilla || 11), xs = P.map(p => p[0]), xa = Math.min(...xs), xr = Math.max(...xs) - xa || 1, H = lineas.length * 9, F = P.map(() => [r(), r(), r(), r()]), X = new THREE.Object3D(), cae = c.cae ?? 26, t0 = c.t0 ?? 0, rep = c.reparte ?? .9;
    if (c.ancla) anclasDef[c.ancla] = () => g.localToWorld(new THREE.Vector3(0, H + 1, 0));
    actualizables.push(t => { M.visible = t >= t0 && (c.t1 === undefined || t < c.t1 + 2.2); if (!M.visible) return;
      P.forEach((p, i) => { const f = F[i], ta = t0 + ((p[0] - xa) / xr * .7 + p[1] / H * .3) * rep, q = clamp((t - ta) / .42, 0, 1);
        let y = p[1] + (1 - q * q) * cae; if (q >= 1) y += Math.abs(Math.sin(Math.min((t - ta - .42) / .22, 1) * Math.PI)) * .35;       // cae acelerando y rebota poquito
        X.position.set(p[0], y, 0); X.rotation.set(0, 0, 0); X.scale.setScalar(q > 0 ? 1.0 : 1e-4);
        if (c.t1 !== undefined && t > c.t1) { const w = Math.max(t - c.t1 - f[3] * .35, 0); X.position.x += (f[0] - .5) * 9 * w; X.position.z += (f[1] - .2) * 11 * w; X.position.y = Math.max(y + (f[2] * 9) * w - 26 * w * w, -40);
          X.rotation.set(f[0] * 9 * w, f[1] * 7 * w, f[2] * 8 * w); X.scale.setScalar(clamp(1.9 - w, 1e-4, 1)); }
        X.updateMatrix(); M.setMatrixAt(i, X.matrix); }); M.instanceMatrix.needsUpdate = true; });
  }
  return { aire_mc: capaAire, vida_mc: capaVida, texto_mc: capaTexto };
}
