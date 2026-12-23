// KIT ATLAS 3D · CAPAS DE ACCIÓN [Tlacuache 21-dic-2026]. Módulo opcional: E.modulos = ['/nucleo/atlas3d/capas_accion.js'].
// Sirve a cualquier juego con personajes sobre un escenario (capa `mundo`); nada cambia en una toma que no lo pida.
// Documentación: docs/atlas3d_capas.md §14 · ejemplo: videos/gaia_arenas_jugadas/atlas/prueba10/toma.py
//   jugador       personaje animado: corre sin patinar (la zancada sale de la distancia), pisa el piso REAL del escenario, mira a
//                 su rival, aro y contorno del color de su bando, silueta visible DETRÁS de los muros, polvo al correr y ficha con
//                 ícono, nombre y vida siempre nítida
//   reloj         tiempo bala: la acción se frena o se congela y la cámara sigue ([[t_video, t_acción], …], lineal)
//   luces_mundo   busca antorchas y braseros en el escenario por su nombre y les pone llama, halo y luz que titila
//   hechizo       corte | proyectil | haz | escudo | cura, entre dos jugadores; su impacto da chispas, onda, luz, destello y sacudida
//   vision        línea de visión CALCULADA contra las paredes del escenario: sale limpia o cortada según la geometría, no a mano
//   camara_viva   pulso de cámara en mano + sacudida en cada impacto
//   flecha_ataque | regla | foco_jugador | senal | hielo      explicar una jugada: quién va contra quién, a cuántos metros, a quién mirar (22-dic)
// Tiempos: jugador, hechizo y luces van en tiempo de ACCIÓN (el del reloj); vision, camara_viva y reloj, en tiempo de VIDEO.
export function registrar(api) {
  const { THREE, GLTFLoader, SkeletonUtils, MAPA, claves, rnd, suave, clamp, actualizables, trasRender, anclasDef } = api;
  const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V3(0, 1, 0);
  const J = {}, orden = [], impactos = [], visiones = [], rotulos = [];
  const yd = () => api.E._mundoYG ? api.E._mundoYG(1) - api.E._mundoYG(0) : 1;                 // unidades por yarda del escenario
  const lineal = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 0; i < k.length - 1; i++) if (t <= k[i + 1][0])
    return k[i][1] + (k[i + 1][1] - k[i][1]) * (t - k[i][0]) / Math.max(k[i + 1][0] - k[i][0], 1e-6); return k[k.length - 1][1]; };
  const accion = t => api.E._reloj ? api.E._reloj(t) : t;
  let TV = 0; { const f = t => { TV = t; }; f.real = true; actualizables.push(f); }             // tiempo de VIDEO del cuadro (las `marcas` se apagan con él)
  const ventana = (m, t, e = .3) => m ? suave((t - m[0]) / e) * (1 - suave((t - m[1]) / e)) : 1;

  // ------------------------------------------------------------------------------------------- piso y paredes de verdad
  const BLANDO = /bush|shrub|grass|weed|fern|vine|web|leaf|leaves|flower|ivy|cobweb/i;      // la vegetación ni tapa la visión ni se pisa (así es en el juego)
  const rc = new THREE.Raycaster(); let muros = null; const pisoC = new Map();
  function mallas() {
    if (muros) return muros; muros = [];
    api.E._mundoObj?.updateMatrixWorld(true);
    api.E._mundoObj?.traverse(o => { if (!o.isMesh || !o.visible) return; const m = Array.isArray(o.material) ? o.material[0] : o.material;
      if (m && (m.blending === THREE.AdditiveBlending || m.visible === false)) return;
      if (BLANDO.test(o.name) || BLANDO.test(o.parent?.name || '')) return; muros.push(o); });
    return muros;
  }
  function piso(x, z, yRef) {                               // altura del suelo bajo (x, z) buscando desde 2,5 yd sobre yRef
    const q = .04, k = `${Math.round(x / q)},${Math.round(z / q)},${yRef.toFixed(1)}`; if (pisoC.has(k)) return pisoC.get(k);
    rc.set(V3(x, yRef + 2.5 * yd(), z), V3(0, -1, 0)); rc.near = 0; rc.far = 7 * yd();
    const h = rc.intersectObjects(mallas(), false)[0], y = h ? h.point.y : yRef; pisoC.set(k, y); return y;
  }
  const visC = new Map();
  function obstaculo(a, b) {                                // fracción 0-1 donde algo tapa el segmento a→b, o null si está limpio
    const k = [a, b].map(p => p.toArray().map(n => n.toFixed(2)).join()).join('|'); if (visC.has(k)) return visC.get(k);
    const d = b.clone().sub(a), L = d.length(); rc.set(a, d.normalize()); rc.near = .3 * yd(); rc.far = L - .3 * yd();
    const h = rc.intersectObjects(mallas(), false)[0], r = h ? h.distance / L : null; visC.set(k, r); return r;
  }

  // ------------------------------------------------------------------------------------------------------------ texturas
  const lienzo = (w, h, f) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; f(cv.getContext('2d'), w, h);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const punto = lienzo(128, 128, g => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); [[0, 1], [.18, .72], [.45, .22], [.75, .05], [1, 0]].forEach(([p, a]) => r.addColorStop(p, `rgba(255,255,255,${a})`));
    g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
  const nube = lienzo(128, 128, g => { const r = rnd(5); for (let i = 0; i < 46; i++) { const a = r() * 6.28, q = Math.sqrt(r()) * 30, x = 64 + Math.cos(a) * q, y = 64 + Math.sin(a) * q, s = 12 + r() * 18;
    const gr = g.createRadialGradient(x, y, 0, x, y, s); gr.addColorStop(0, 'rgba(255,255,255,.13)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); } });
  const aroTex = lienzo(512, 512, g => { g.translate(256, 256); g.strokeStyle = g.fillStyle = '#fff';
    const r = g.createRadialGradient(0, 0, 70, 0, 0, 176); r.addColorStop(0, 'rgba(255,255,255,0)'); r.addColorStop(1, 'rgba(255,255,255,.30)'); g.fillStyle = r; g.beginPath(); g.arc(0, 0, 176, 0, 7); g.fill();
    g.lineWidth = 17; g.beginPath(); g.arc(0, 0, 178, 0, 7); g.stroke(); g.lineWidth = 5; g.beginPath(); g.arc(0, 0, 204, .5, 5.78); g.stroke();
    g.fillStyle = '#fff'; g.beginPath(); g.moveTo(246, 0); g.lineTo(200, -30); g.lineTo(200, 30); g.fill(); });         // la punta señala hacia dónde mira
  const sprite = (tex, color, extra = {}) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, color, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, ...extra })); s.visible = false; api.scene.add(s); return s; };

  // columna de luz de alto 1 (se escala): la que une a quien vuela con su aro y la de `foco_jugador`
  function columna(color, radio, suaveArriba = 0) { const m = new THREE.Mesh(new THREE.CylinderGeometry(radio, radio, 1, 40, 1, true).translate(0, .5, 0), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { uC: { value: new THREE.Color(color) }, uO: { value: 0 }, uA: { value: suaveArriba } }, vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying vec2 vUv; uniform vec3 uC; uniform float uO, uA; void main() { gl_FragColor = vec4(uC * uO * mix(1., pow(1. - vUv.y, 1.7), uA), 1.); }' })); m.visible = false; m.frustumCulled = false; m.renderOrder = 7; api.scene.add(m); return m; }
  // alas de luz: plumas pintadas en un lienzo, dos planos en la espalda que baten despacio
  const plumas = lienzo(512, 512, g => { g.translate(40, 330); const capa = (n, a0, a1, L0, L1, w, al) => { for (let i = 0; i < n; i++) { const f = i / (n - 1), a = a0 + (a1 - a0) * f, L = L0 + (L1 - L0) * Math.sin(f * 2.2 + .5); g.save(); g.rotate(a); const gr = g.createLinearGradient(20, 0, L, 0); gr.addColorStop(0, `rgba(255,255,255,${al})`); gr.addColorStop(.75, `rgba(255,255,255,${al * .55})`); gr.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = gr; g.beginPath(); g.moveTo(10, 0); g.quadraticCurveTo(L * .55, -w, L, -w * .2); g.quadraticCurveTo(L * .6, w, 10, 0); g.fill(); g.strokeStyle = `rgba(255,255,255,${al * .8})`; g.lineWidth = 2; g.beginPath(); g.moveTo(14, 0); g.lineTo(L * .82, -w * .1); g.stroke(); g.restore(); } };
    capa(11, -1.25, .52, 300, 440, 26, .5); capa(9, -1.15, .3, 190, 290, 22, .55); capa(7, -1.05, .1, 110, 170, 18, .7); });
  function ponAlas(raiz, alto, color) { const L = [-1, 1].map(s => { const gz = new THREE.Group(), m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).translate(.42, .14, 0), new THREE.MeshBasicMaterial({ map: plumas, color: new THREE.Color(color).multiplyScalar(1.5), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false }));
      m.scale.setScalar(alto * 1.25); m.renderOrder = 8; gz.add(m); gz.position.set(-alto * .10, alto * .66, s * alto * .05); raiz.add(gz); return [gz, s]; });      // el modelo mira a +X: las alas salen a ±Z
    return t => { const b = .28 + .22 * Math.sin(t * 3.1); for (const [gz, s] of L) gz.rotation.set(0, s > 0 ? -Math.PI / 2 - b : Math.PI / 2 + b, 0); }; }

  // ------------------------------------------------------------------------------------------------------------- JUGADOR
  // c: id, gltf, color (bando), camina [[t, u, v], …] | u, v; yg (altura aproximada del piso en el GLB), mira (id | [u, v] | grados),
  //    altoYd (2.2), nombre, icono (url), vida [[t, 0-1], …], acciones [[t, 'Attack1H', vel], …], reposo ('Ready1H'), correr ('Run'),
  //    [Gavilán 22-dic-2026] vuela [[t, yardas], …] (flota sobre el piso; su aro se queda abajo) · alas (color) · marcas [t0, t1] (VIDEO: fuera de ahí ni aro,
  //    ni contorno, ni silueta, ni ficha: la pose del juego limpia) · miraT [[t, id | grados], …] (a quién mira, por tramos) · rol 'CURA' | 'PEGA' + rolT [t0, t1] (VIDEO)
  //    gris [[t, 0-1], …] (se apaga: él, su aro y su ficha) · fichaEsc (1)
  //    De la toma (raíz del json): crece [[t_video, factor], …] (las figuras se agrandan para explicar y vuelven a su tamaño real en la pose del juego) ·
  //    relleno (.10: luz propia de los personajes mientras llevan marcas) · contorno (.55)
  //    fichaT [[t0, t1], …] (VIDEO: la ficha solo sale en esas ventanas; el aro sigue: pocas cosas a la vez)
  //    fichaDx [[t_video, px a 1080], …]: aparta la ficha a un lado cuando dos dueños se enciman · muere (t), rayosX (true), polvo (true), ficha (true), t0, t1
  const cache = {};
  async function capaJugador(c) {
    const g = await (cache[c.gltf] ||= new GLTFLoader().loadAsync(c.gltf)), obj = SkeletonUtils.clone(g.scene), col = new THREE.Color(c.color || '#38e06a');
    api.colgarAdjuntos(obj, c); const Y = yd(), alto = (c.altoYd || 2.2) * Y; obj.updateMatrixWorld(true);
    const uSa = { value: c.ropa?.sat ?? 1 }, uTi = { value: new THREE.Color(c.ropa?.tinte || '#ffffff').multiplyScalar(c.ropa?.luz ?? 1) };   // `ropa` {sat, tinte, luz}: el mismo modelo con otra ropa
    if (c.oculta) { const re = new RegExp(c.oculta, 'i'); obj.traverse(o => { if (o.isMesh && re.test(o.name)) o.visible = false; }); }
    const caja = new THREE.Box3().setFromObject(obj), esc = alto / ((c.altoModelo || caja.max.y - Math.max(caja.min.y, 0)) || 1);
    const raiz = new THREE.Group(); raiz.add(obj); obj.scale.setScalar(esc); api.scene.add(raiz);
    const mats = [], fantasmas = [], uG = { value: 0 }, uGr = { value: 0 }, uB = { value: col }, uK = { value: c.contorno ?? api.E.contorno ?? .55 }, uRe = { value: .10 }, ez = () => claves(api.E.crece, TV, 1);
    const mx = c.rayosX === false ? null : new THREE.MeshBasicMaterial({ color: col.clone().multiplyScalar(.42), depthFunc: THREE.GreaterDepth, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }), uPi = { value: -1e9 };
    if (mx) mx.onBeforeCompile = sh => { sh.uniforms.uPi = uPi;      // solo lo que tapa un MURO: la punta de un arma metida en el piso no se enciende (T0 de gaia_arenas, 22-dic)
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying float vYm;').replace('#include <project_vertex>', '#include <project_vertex>\nvYm = (modelMatrix * vec4(transformed, 1.)).y;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vYm; uniform float uPi;').replace('#include <clipping_planes_fragment>', 'if (vYm < uPi) discard;\n#include <clipping_planes_fragment>'); };
    const lista = []; obj.traverse(o => { if (o.isMesh && o.visible) lista.push(o); });
    for (const o of lista) {
      o.castShadow = o.receiveShadow = true; o.frustumCulled = false; o.renderOrder = 2;
      const viste = m0 => { const m = m0.clone(); if (m.map) { m.map.colorSpace = THREE.SRGBColorSpace; m.map.anisotropy = 8; } m.metalness = Math.min(m.metalness ?? 0, .15); m.roughness = Math.max(m.roughness ?? .8, .62);
        m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uSa, uTi, uGris: uGr, uGolpe: uG, uBando: uB, uBorde: uK, uRell: uRe });
          sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uGolpe, uBorde, uSa, uGris, uRell; uniform vec3 uBando, uTi;')
            .replace('#include <map_fragment>', `#include <map_fragment>
              { float l = dot(diffuseColor.rgb, vec3(.3, .59, .11)); float piel = smoothstep(.0, .06, diffuseColor.g - diffuseColor.r * .52); diffuseColor.rgb = mix(mix(vec3(l), diffuseColor.rgb, uSa) * uTi, diffuseColor.rgb, uSa < 1. ? piel : 0.); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(l * .42), uGris); }`)
            .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
              { float fr = pow(1. - clamp(abs(dot(normalize(vNormal), normalize(vViewPosition))), 0., 1.), 3.2);
                totalEmissiveRadiance += uBando * fr * uBorde + diffuseColor.rgb * uRell + vec3(1., .55, .35) * uGolpe * (.05 + fr * .7); }`); };
        m.customProgramCacheKey = () => 'jugador'; mats.push(m); return m; };
      o.material = Array.isArray(o.material) ? o.material.map(viste) : viste(o.material);
      if (mx && !(Array.isArray(o.material) ? o.material[0] : o.material).transparent) {      // la silueta se pinta ANTES que el cuerpo (no se ve a sí mismo) y solo donde un muro lo tapa
        const f = o.isSkinnedMesh ? new THREE.SkinnedMesh(o.geometry, mx) : new THREE.Mesh(o.geometry, mx);
        if (o.isSkinnedMesh) f.bind(o.skeleton, o.bindMatrix); f.renderOrder = 1; f.frustumCulled = false; fantasmas.push([o, f]); }
    }
    for (const [o, f] of fantasmas) { f.position.copy(o.position); f.quaternion.copy(o.quaternion); f.scale.copy(o.scale); o.parent.add(f); }
    let hueso = null; obj.traverse(o => { if (!hueso && !o.isMesh && /^bone_head$/i.test(o.name)) hueso = o; });      // la línea de la ficha sigue a la cabeza de verdad
    // recorrido: posición y distancia acumulada, tabuladas a 120 Hz
    const k = c.camina || [[0, c.u, c.v]], D = api.D, tA = k[0][0], tB = k[k.length - 1][0], N = Math.max(2, Math.ceil((tB - tA) * 120) + 1), X = [], Z = [], S = [0];
    for (let i = 0; i < N; i++) { const t = tA + (tB - tA) * i / (N - 1), u = lineal(k.map(q => [q[0], q[1]]), t), v = lineal(k.map(q => [q[0], q[2]]), t); X.push((u - .5) * MAPA); Z.push((v - .5) * D); }
    for (let p = 0; p < 10; p++) for (let i = 1; i < N - 1; i++) { const h = Math.max(1, Math.min(6, i, N - 1 - i)); X[i] = (X[i - h] + X[i] * 2 + X[i + h]) / 4; Z[i] = (Z[i - h] + Z[i] * 2 + Z[i + h]) / 4; }   // redondea las esquinas
    for (let i = 1; i < N; i++) S.push(S[i - 1] + Math.hypot(X[i] - X[i - 1], Z[i] - Z[i - 1]) / Y);
    const en = (T, t) => { const f = clamp((t - tA) / Math.max(tB - tA, 1e-6)) * (N - 1), i = Math.min(N - 2, Math.floor(f)); return T[i] + (T[i + 1] - T[i]) * (f - i); };
    const yRef = c.yg != null && api.E._mundoYG ? api.E._mundoYG(c.yg) : 0;
    const yTab = new Map(), huella = i => { if (yTab.has(i)) return yTab.get(i); const x = en(X, i / 30), z = en(Z, i / 30), h = .5 * Y;      // el pie se apoya en lo MÁS ALTO de su huella: junto a un bordillo no se hunde
      const y = Math.max(...[[0, 0], [h, 0], [-h, 0], [0, h], [0, -h]].map(([a, b]) => piso(x + a, z + b, yRef))); yTab.set(i, y); return y; };
    const alPiso = t => { const f = clamp(t, tA, Math.max(tB, tA)) * 30, i = Math.floor(f), q = f - i; let y = 0; for (let n = -2; n <= 2; n++) y += huella(i + n) * (1 - q) + huella(i + n + 1) * q; return y / 5; };
    const alza = t => c.vuela ? claves(c.vuela, t, 0) * Y + (claves(c.vuela, t, 0) > .3 ? Math.sin(t * 2.1) * .12 * Y : 0) : 0;
    const pie = t => { const x = en(X, t), z = en(Z, t); return V3(x, c.yg != null ? alPiso(t) : api.P(x / MAPA + .5, z / D + .5).y, z); };
    const pos = t => { const p = pie(t); p.y += alza(t); return p; };
    const miraA = t => { let m = c.mira; for (const [q, x] of c.miraT || []) if (t >= q) m = x; return m; };
    const rapidez = t => (en(S, t + .06) - en(S, t - .06)) / .12;                               // yardas por segundo
    const rumboEn = t => { let dx = 0, dz = 0;
      if (rapidez(t) > 1.2) { dx = en(X, t + .05) - en(X, t - .05); dz = en(Z, t + .05) - en(Z, t - .05); }
      else if (typeof miraA(t) === 'number') { dx = Math.cos(miraA(t) * Math.PI / 180); dz = -Math.sin(miraA(t) * Math.PI / 180); }
      else { const q = miraA(t), m = Array.isArray(q) ? V3((q[0] - .5) * MAPA, 0, (q[1] - .5) * D) : J[q] ? J[q].pos(t) : null; if (m) { dx = m.x - en(X, t); dz = m.z - en(Z, t); } }
      const l = Math.hypot(dx, dz) || 1; return [dx / l, dz / l]; };
    const rumbo = t => { let a = 0, b = 0; for (let i = 0; i < 7; i++) { const [x, z] = rumboEn(t - .16 + i * .05); a += x; b += z; } return Math.atan2(-b, a); };   // gira en ~0,3 s, no de golpe
    // animaciones: reposo y carrera se cruzan por rapidez; las acciones entran encima
    const mixer = new THREE.AnimationMixer(obj), busca = n => g.animations.find(a => a.name.toLowerCase().startsWith(String(n).toLowerCase() + ' ')) || g.animations.find(a => a.name.toLowerCase().includes(String(n).toLowerCase()));
    const act = n => { const cl = busca(n); if (!cl) { console.warn('[jugador] ' + c.id + ' sin animación ' + n); return null; } const a = mixer.clipAction(cl.clone()); a.play(); a.setEffectiveWeight(0); return { a, d: Math.max(cl.duration, .05) }; };
    const rep = act(c.reposo || 'Ready1H') || act('Stand'), cor = act(c.correr || 'Run'), accs = (c.acciones || []).map(([t, n, vel = 1, bucle = 0]) => ({ t, vel, bucle, ...act(n) })).filter(x => x.a);
    const muerte = c.muere != null ? act('Death') : null, fase = (orden.length * .37) % 1;
    const suelo = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: aroTex, color: col.clone().multiplyScalar(1.35), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, fog: false }));
    suelo.renderOrder = 5; api.scene.add(suelo);
    const alas = c.alas ? ponAlas(raiz, alto, c.alas) : null, hilo = c.vuela ? columna(col, .05) : null;
    const pisadas = []; if (c.polvo !== false) for (let i = 1, paso = 1.15, n = 1; i < N && pisadas.length < 60; i++) if (S[i] >= n * paso) { n++; const t = tA + (tB - tA) * i / (N - 1); if (rapidez(t) > 2.5) pisadas.push({ t, s: null, a: n * 2.4 }); }
    const yo = J[c.id] = { c, col, alto, pos, pie, marca: t => ventana(c.marcas, t), gris: t => claves(c.gris, t, 0), coronilla: t => hueso ? hueso.getWorldPosition(V3()).add(V3(0, alto * ez() * (c.sobreCabeza ?? .17), 0)) : pos(t).add(V3(0, alto * ez() * 1.02, 0)), golpes: [], pecho: t => pos(t).add(V3(0, alto * ez() * .62, 0)), cabeza: t => pos(t).add(V3(0, alto * ez() * 1.05, 0)), rumbo,
      mano: t => { const r = rumbo(t), h = alto * ez(); return pos(t).add(V3(Math.cos(r) * h * .34, h * .66, -Math.sin(r) * h * .34)); }, vida: t => c.vida ? claves(c.vida, t, 1) : 1, icono: c.icono ? await api.cargarImg(c.icono) : null };
    orden.push(yo); if (c.ancla) anclasDef[c.ancla] = () => yo.cabeza(yo.tA ?? 0);
    actualizables.push(t => {
      yo.tA = t; const vis = t >= (c.t0 ?? -1e9) && t <= (c.t1 ?? 1e9); yo.vis = raiz.visible = suelo.visible = vis; if (hilo) hilo.visible = false; if (!vis) return; const mk = yo.marca(TV), gr = uGr.value = yo.gris(t); uK.value = (c.contorno ?? api.E.contorno ?? .55) * mk * (1 - gr); uRe.value = .10 + ((c.relleno ?? api.E.relleno ?? .10) - .10) * mk; if (mx) mx.color.copy(col).multiplyScalar(.42 * mk);
      const p = pos(t); raiz.position.copy(p); raiz.scale.setScalar(ez()); raiz.rotation.y = rumbo(t);
      const w = suave((rapidez(t) - .6) / 2.4); let wA = 0;
      for (const x of accs) { const e = (t - x.t) * x.vel, d = x.bucle || x.d, q = e > 0 && e < d ? Math.min(suave(e / .12), suave((d - e) / .22)) : 0; x.q = q * (1 - wA); wA += x.q; x.a.time = clamp(x.bucle ? e % x.d : e, 0, x.d - .001); }
      const m = muerte ? suave((t - c.muere) / .15) : 0; if (muerte) { muerte.a.setEffectiveWeight(m); muerte.a.time = clamp(t - c.muere, 0, muerte.d - .001); }
      for (const x of accs) x.a.setEffectiveWeight(x.q * (1 - m));
      rep.a.setEffectiveWeight((1 - w) * (1 - wA) * (1 - m)); rep.a.time = ((t + 50) / rep.d + fase) % 1 * rep.d;
      if (cor) { cor.a.setEffectiveWeight(w * (1 - wA) * (1 - m)); cor.a.time = (en(S, t) / (c.zancada || 4.7) + 50) % 1 * cor.d; }      // una vuelta de la animación cada `zancada` yardas: el pie no patina
      mixer.update(0);
      let gk = 0; for (const x of yo.golpes) { const e = t - x; if (e >= 0 && e < .4) gk = Math.max(gk, (1 - e / .4) ** 2); } uG.value = gk;
      const pp = pie(t); uPi.value = pp.y + .16 * Y; suelo.position.copy(pp).add(V3(0, .035 * Y, 0)); suelo.rotation.y = raiz.rotation.y; suelo.scale.setScalar(alto * ez() * 1.55 * (1 + gk * .18)); suelo.material.opacity = .9 * (1 - m) * mk * (1 - gr * .6); suelo.visible = suelo.material.opacity > .01; if (gr > 0 || suelo.userData.gr) { suelo.userData.gr = 1; suelo.material.color.copy(col).lerp(new THREE.Color('#6a6a6a'), gr).multiplyScalar(1.35); }
      if (hilo && p.y - pp.y > .4 * Y && mk > .01) { hilo.visible = true; hilo.position.copy(pp); hilo.scale.set(Y, p.y - pp.y, Y); hilo.material.uniforms.uO.value = .8 * mk; }
      if (alas) alas(t);
      for (const d of pisadas) { const e = (t - d.t) / .8; if (e < 0 || e > 1) { if (d.s) d.s.visible = false; continue; }
        if (!d.s) { d.s = sprite(nube, '#a89a86', { blending: THREE.NormalBlending }); d.p = pos(d.t); }
        d.s.visible = true; d.s.position.copy(d.p).add(V3(Math.cos(d.a) * .12 * Y, (.12 + .5 * e) * Y, Math.sin(d.a) * .12 * Y)); d.s.scale.setScalar((.5 + 1.5 * Math.sqrt(e)) * Y); d.s.material.opacity = .34 * (1 - e) * Math.min(1, e * 9); }
    });
  }

  // --------------------------------------------------------------------------------------------------------------- RELOJ
  // c: claves [[t_video, t_acción], …]; rotulo: marca «tiempo detenido» con franjas (true)
  function capaReloj(c) { api.E._reloj = t => lineal(c.claves, t) + Math.max(0, t - c.claves[c.claves.length - 1][0]) + Math.min(0, t - c.claves[0][0]); api.E._relojCapa = c; }
  const freno = t => 1 - clamp((accion(t + .04) - accion(t - .04)) / .08);                      // 0 = tiempo normal, 1 = detenido

  // --------------------------------------------------------------------------------------------------- LUCES DEL ESCENARIO
  // c: busca (regex de nombres), color, int, dist (yd), max (8 luces de verdad: las más cercanas a `centro` [u, v]; llama y halo van en
  //    todas las que caen a menos de `radio` yd), llama (yd, .9), y (fracción de la altura del objeto donde arde, .92)
  function capaLucesMundo(c) {
    const re = new RegExp(c.busca || 'torch|brazier|lamp|candle', 'i'), Y = yd(), D = api.D, cen = V3(((c.centro?.[0] ?? .5) - .5) * MAPA, 0, ((c.centro?.[1] ?? .5) - .5) * D), L = [];
    api.E._mundoObj.updateMatrixWorld(true);
    const mirar = o => { if (o.name && re.test(o.name) && !(c.salvo && new RegExp(c.salvo, 'i').test(o.name))) {
        const b = new THREE.Box3(); o.traverse(m => { if (m.isMesh && m.geometry && m.visible) { m.geometry.computeBoundingBox(); b.union(m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld)); } });
        if (!b.isEmpty()) { const p = b.getCenter(V3()); p.y = b.min.y + (b.max.y - b.min.y) * (c.y ?? .92); if (!L.some(q => q.p.distanceTo(p) < .4 * Y)) L.push({ p, d: Math.hypot(p.x - cen.x, p.z - cen.z), n: o.name }); return; } }
      for (const h of o.children) mirar(h); };
    console.log(`[mundo] yarda = ${Y.toFixed(4)} u · altura 0 del GLB en y = ${api.E._mundoYG(0).toFixed(4)}`);
    mirar(api.E._mundoObj); L.sort((a, b) => a.d - b.d);
    const col = new THREE.Color(c.color || '#ff9a3c'), van = L.filter(q => q.d < (c.radio ?? 60) * Y), uT = { value: 0 };
    console.log(`[mundo] luces_mundo: ${L.length} fuentes, ${van.length} encendidas, ${Math.min(van.length, c.max ?? 8)} con luz`);
    van.forEach((q, i) => {
      const h = (c.llama ?? .9) * Y, uS = { value: i * 3.7 };
      const m = new THREE.Mesh(new THREE.PlaneGeometry(h * .8, h * 1.5).translate(0, h * .5, 0), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
        uniforms: { uT, uS, uC: { value: col } }, vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: `varying vec2 vUv; uniform float uT, uS; uniform vec3 uC;
          float h(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
          float n(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
          void main() { vec2 p = vUv; float s = uT * 1.9 + uS; p.x += (n(vec2(p.x * 3., p.y * 3. - s * 1.6)) - .5) * .42 * p.y;
            float r = n(vec2(p.x * 5. + uS, p.y * 4. - s * 2.2)) * .6 + n(vec2(p.x * 11., p.y * 8. - s * 3.4)) * .4;
            float f = (1. - smoothstep(0., .34 * pow(1. - p.y, .7) + .02, abs(p.x - .5))) * smoothstep(0., .10, p.y); f *= smoothstep(p.y * 1.05 - .18, p.y * 1.05 + .22, r + .22);
            vec3 c = mix(uC, vec3(1., .86, .52), smoothstep(.35, .95, f * (1.15 - p.y))); gl_FragColor = vec4(c * f * 2.4, f); }` }));
      m.position.copy(q.p); m.renderOrder = 8; api.scene.add(m);
      const ha = sprite(punto, col); ha.position.copy(q.p).add(V3(0, h * .4, 0)); ha.renderOrder = 9;
      const luz = i < (c.max ?? 8) ? new THREE.PointLight(col, 0, (c.dist ?? 16) * Y, 1.5) : null; if (luz) { luz.position.copy(q.p).add(V3(0, h * .7, 0)); api.scene.add(luz); }
      actualizables.push(t => { uT.value = t; const f = 1 + .13 * Math.sin(t * 9.7 + i * 2) + .08 * Math.sin(t * 23.1 + i * 5), op = claves(c.op, t, 1);
        m.rotation.y = Math.atan2(api.camera.position.x - q.p.x, api.camera.position.z - q.p.z); m.visible = op > .01;
        ha.visible = op > .01; ha.scale.setScalar(h * 5.5 * f); ha.material.opacity = (c.halo ?? .34) * op; if (luz) luz.intensity = (c.int ?? 5) * f * op; });
    });
  }

  // ------------------------------------------------------------------------------------------------------------- HECHIZO
  // c: forma, de (id), a (id), t (sale), color, vuelo (s del proyectil), dur (haz / escudo / cura), fuerza (1: chispas, luz, sacudida), bulto (1: tamaño del proyectil sin agrandar su impacto), opaco (true: el proyectil tapa en vez de sumar luz; en pisos claros o chillones)
  function impacto(t, donde, color, fuerza, quien) {
    const Y = yd(), col = new THREE.Color(color), r = rnd(Math.round(t * 1000) + 7), n = Math.round(24 * fuerza); impactos.push({ t, fuerza });
    if (quien && J[quien]) J[quien].golpes.push(t);
    const chis = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: punto, color: col.clone().lerp(new THREE.Color('#fff'), .45).multiplyScalar(1.5), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false }), n);
    chis.frustumCulled = false; chis.renderOrder = 10; api.scene.add(chis);
    const V = Array.from({ length: n }, () => { const a = r() * 6.283, e = r() * 1.3 - .15, v = (2.5 + r() * 7) * fuerza ** .4; return { v: V3(Math.cos(a) * Math.cos(e) * v, Math.sin(e) * v + 1.6, Math.sin(a) * Math.cos(e) * v), d: .3 + r() * .5, s: .05 + r() * .07 }; });
    const onda = new THREE.Mesh(new THREE.RingGeometry(.88, 1, 96).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: col.clone().multiplyScalar(1.4), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false, polygonOffset: true, polygonOffsetFactor: -8, polygonOffsetUnits: -8 })); onda.renderOrder = 6; api.scene.add(onda);
    const fl = sprite(punto, col.clone().lerp(new THREE.Color('#fff'), .4)); fl.renderOrder = 11; const luz = new THREE.PointLight(col, 0, 14 * Y, 1.4); api.scene.add(luz);
    const M = new THREE.Matrix4(), p = V3(), vel = V3(), z = V3(), x = V3(), e3 = V3(); let piOnda = null;      // el aro va sobre lo más alto que pisa: un adoquín no lo muerde
    actualizables.push(tt => { const e = tt - t, on = e >= 0 && e < .9; chis.visible = onda.visible = fl.visible = on; luz.intensity = on ? 6 * fuerza * Math.exp(-e * 9) : 0; if (!on) return;
      const o = donde(t); luz.position.copy(o).add(V3(0, 1.3 * Y, 0)); fl.position.copy(o); fl.scale.setScalar(Y * fuerza * (1.1 + 2.0 * Math.min(1, e * 9))); fl.material.opacity = Math.exp(-e * 11);
      const pi = piso(o.x, o.z, o.y - 1.2 * Y); onda.position.set(o.x, piOnda ??= Math.min(pi + .6 * Y, Math.max(...Array.from({ length: 17 }, (_, i) => i ? piso(o.x + Math.cos(i * .785) * (i > 8 ? 1.5 : 3) * Y, o.z + Math.sin(i * .785) * (i > 8 ? 1.5 : 3) * Y, o.y - 1.2 * Y) : pi))) + .07 * Y, o.z); onda.scale.setScalar(Y * fuerza * (.3 + 3.6 * (1 - (1 - clamp(e / .5)) ** 3))); onda.material.opacity = .75 * (1 - clamp(e / .5)) ** 1.5;
      V.forEach((q, i) => { const k = clamp(e / q.d); p.copy(q.v).multiplyScalar(e * Y).add(o); p.y -= 5.5 * e * e * Y; if (p.y < pi) p.y = pi + .02 * Y; vel.copy(q.v); vel.y -= 11 * e; const v = vel.length(); vel.normalize();
        z.copy(api.camera.position).sub(p).normalize(); x.copy(vel).cross(z).normalize(); e3.copy(x).cross(vel); const a = q.s * Y * (1 - k) + 1e-5; M.makeBasis(x.multiplyScalar(a), vel.clone().multiplyScalar(a + v * .035 * Y * (1 - k)), e3); M.setPosition(p); chis.setMatrixAt(i, M); }); chis.instanceMatrix.needsUpdate = true; });
  }
  const cinta = (color, guion = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uT: { value: 0 }, uO: { value: 0 }, uC: { value: new THREE.Color(color) }, uL: { value: 1 }, uR: { value: guion } },
      vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `varying vec2 vUv; uniform float uT, uO, uL, uR; uniform vec3 uC; void main() { float y = (vUv.y - .5) * 2., q = vUv.x * uL; y += (.16 * sin(q * 5. - uT * 26.) + .09 * sin(q * 11. + uT * 31.)) * (1. - uR); float a = abs(y);
        float n = exp(-a * a * 60.), h = exp(-a * a * 7.) * .45; h *= .75 + .25 * sin(q * 9. - uT * 40.); float b = smoothstep(0., .04, vUv.x) * smoothstep(1., .96, vUv.x); if (uR > 0.) { float g = abs(fract(q * 1.15) - .5); b *= smoothstep(.30, .24, g); n = smoothstep(.34, .22, a) * .10; h = max(h, smoothstep(.40, .24, a) * .85); } gl_FragColor = vec4((uC * h * 1.6 + mix(uC, vec3(1.), .75) * n * 2.4) * b * uO, 1.); }` })); m.frustumCulled = false; m.renderOrder = 9; api.scene.add(m); return m; };
  function capaHechizo(c) {
    const Y = yd(), F = c.fuerza ?? 1, col = c.color || '#ffd76a', A = () => J[c.de], B = () => J[c.a];
    if (!B() || (c.de && !A())) throw new Error('hechizo: falta el jugador ' + c.de + ' / ' + c.a + ' (va después de los jugadores)');
    if (c.forma === 'corte') {
      const m = new THREE.Mesh(new THREE.RingGeometry(.45, 1, 48, 1, 0, 2.7), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uK: { value: 0 }, uC: { value: new THREE.Color(col) } },
        vertexShader: 'varying vec2 vP; void main() { vP = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: `varying vec2 vP; uniform float uK; uniform vec3 uC; void main() { float a = atan(vP.y, vP.x) / 2.7, r = (length(vP) - .45) / .55, f = uK * 1.5; float e = smoothstep(f - .55, f, a) * step(a, f) * (1. - smoothstep(.75, 1., uK));
          e *= pow(r, 1.6) * smoothstep(1., .93, r); gl_FragColor = vec4(mix(uC, vec3(1.), pow(r, 6.)) * e * 2.6, 1.); }` })); m.renderOrder = 9; m.frustumCulled = false; api.scene.add(m);
      const incl = c.incl ?? .5; actualizables.push(t => { const k = (t - c.t + .10) / .30; m.visible = k > 0 && k < 1; if (!m.visible) return; m.material.uniforms.uK.value = k;
        m.position.copy(A().pecho(t)); m.scale.setScalar(A().alto * 1.02); m.rotation.set(-Math.PI / 2 + incl, 0, 0); m.rotation.order = 'YXZ'; m.rotation.y = A().rumbo(t) - 1.35; });
      impacto(c.t, t => B().pecho(t).lerp(A().pecho(t), .22), col, F, c.a);
    } else if (c.forma === 'proyectil') {
      const T = c.vuelo ?? .7, n = 26, s = Array.from({ length: n }, (_, i) => sprite(punto, i ? new THREE.Color(col) : new THREE.Color(col).lerp(new THREE.Color('#fff'), c.opaco ? .9 : .7), c.opaco ? { blending: THREE.NormalBlending } : undefined)), luz = new THREE.PointLight(col, 0, 9 * Y, 1.5); api.scene.add(luz); s.forEach((x, i) => { x.renderOrder = c.opaco ? 11 - i / n : 10; });
      const en = t => { const k = clamp((t - c.t) / T), p = A().mano(c.t).lerp(B().pecho(t), k); p.y += Math.sin(k * Math.PI) * (c.arco ?? .5) * Y; return p; };
      actualizables.push(t => { const on = t >= c.t && t < c.t + T + .25; luz.intensity = t >= c.t && t < c.t + T ? 9 * F : 0; if (on) luz.position.copy(en(t));
        s.forEach((x, i) => { const ti = t - i * .011; x.visible = on && ti >= c.t && ti < c.t + T; if (!x.visible) return; x.position.copy(en(ti)); if (i) { x.position.x += Math.sin(i * 2.4 + t * 18) * .05 * Y * i ** .5; x.position.y += Math.cos(i * 2.4 + t * 18) * .05 * Y * i ** .5; }
          x.scale.setScalar(Y * F * (c.bulto ?? 1) * (i ? .75 * (1 - i / n) + .08 : 1.1)); x.material.opacity = i ? (c.opaco ? .9 : .55) * (1 - i / n) : 1; }); });
      impacto(c.t + T, t => B().pecho(t), col, F, c.a);
    } else if (c.forma === 'haz') {
      const m = cinta(col), d = c.dur ?? 1.2, luz = new THREE.PointLight(col, 0, 12 * Y, 1.4); api.scene.add(luz); const M = new THREE.Matrix4();
      actualizables.push(t => { const e = t - c.t, on = e >= 0 && e < d; m.visible = on; luz.intensity = 0; if (!on) return; const a = A().mano(t), b = B().pecho(t), k = suave(e / .12); b.lerp(a, 1 - k);
        const x = b.clone().sub(a), L = x.length(), me = a.clone().add(b).multiplyScalar(.5); x.normalize(); const z = api.camera.position.clone().sub(me).normalize(), y = z.clone().cross(x).normalize(); z.copy(x).cross(y);
        const op = Math.min(k, suave((d - e) / .18)); M.makeBasis(x.multiplyScalar(L + 1e-4), y.multiplyScalar((c.ancho ?? 1.3) * Y), z).setPosition(me); m.matrixAutoUpdate = false; m.matrix.copy(M); m.material.uniforms.uT.value = t; m.material.uniforms.uO.value = op; m.material.uniforms.uL.value = L / Y; luz.position.copy(b).add(V3(0, 1.6 * Y, 0)); luz.intensity = 4.5 * F * op; });
      for (let i = 0, n = c.pulsos ?? 3; i < n; i++) impacto(c.t + .12 + (d - .3) * i / Math.max(1, n - 1), t => B().pecho(t), col, F * .6, c.cura ? null : c.a);
    } else if (c.forma === 'escudo') {
      const m = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 28), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 }, uO: { value: 0 }, uC: { value: new THREE.Color(col) } },
        vertexShader: 'varying vec3 vN, vV, vP; void main() { vP = position; vec4 q = modelViewMatrix * vec4(position, 1.); vN = normalize(normalMatrix * normal); vV = normalize(-q.xyz); gl_Position = projectionMatrix * q; }',
        fragmentShader: `varying vec3 vN, vV, vP; uniform float uT, uO; uniform vec3 uC; void main() { float f = pow(1. - abs(dot(normalize(vN), normalize(vV))), 2.4); vec2 q = vec2(atan(vP.z, vP.x) * 4., vP.y * 6.); float h = smoothstep(.86, 1., max(sin(q.x * 2. + uT), sin(q.x * -1. + q.y * 1.7))) * .14; float b = smoothstep(.12, 0., abs(vP.y - mod(uT * .8, 2.6) + 1.3)) * .35; gl_FragColor = vec4(uC * (f * 1.5 + h + b * (.3 + f)) * uO, 1.); }` })); m.renderOrder = 7; api.scene.add(m); const d = c.dur ?? 2;
      actualizables.push(t => { const e = t - c.t; m.visible = e >= 0 && e < d; if (!m.visible) return; m.position.copy(B().pos(t)).add(V3(0, B().alto * .52, 0)); m.scale.setScalar(B().alto * .78 * (.6 + .4 * suave(e / .2))); m.material.uniforms.uT.value = t; m.material.uniforms.uO.value = Math.min(suave(e / .15), suave((d - e) / .3)); });
    } else if (c.forma === 'cura') {
      const d = c.dur ?? 1.4, n = 28, s = Array.from({ length: n }, () => sprite(punto, new THREE.Color(col))), luz = new THREE.PointLight(col, 0, 8 * Y, 1.5); api.scene.add(luz);
      actualizables.push(t => { const e = t - c.t, on = e >= 0 && e < d; luz.intensity = on ? 7 * F * Math.sin(Math.PI * e / d) : 0; const o = B().pos(t); luz.position.copy(o).add(V3(0, Y, 0));
        s.forEach((x, i) => { const k = (e / d * 1.6 - i / n * .6); x.visible = on && k > 0 && k < 1; if (!x.visible) return; const a = i * 2.4 + k * 5; x.position.copy(o).add(V3(Math.cos(a) * .75 * Y * (1 - k * .4), k * 2.6 * Y, Math.sin(a) * .75 * Y * (1 - k * .4))); x.scale.setScalar(.38 * Y * Math.sin(Math.PI * k)); x.material.opacity = Math.sin(Math.PI * k); }); });
    } else throw new Error('hechizo: forma desconocida ' + c.forma);
  }

  // ------------------------------------------------------------------------------------------------------------- VISION
  // c: de, a (ids), t0, t1 (tiempo de VIDEO), textoSi ('VISIÓN LIMPIA'), textoNo ('SIN VISIÓN'); el resultado se imprime en la consola
  function capaVision(c) {
    const si = new THREE.Color('#3dff7c'), no = new THREE.Color('#ff3b30'), m = [cinta('#3dff7c'), cinta('#ff3b30', 1)], M = new THREE.Matrix4(), v = { c, k: 0 }; visiones.push(v); let dicho = false;
    const f = t => { const op = suave((t - c.t0) / .3) * (1 - suave((t - c.t1) / .3)); m.forEach(x => { x.visible = false; }); v.k = op; if (op < .01) return;
      const ta = accion(t), a = J[c.de].pecho(ta), b = J[c.a].pecho(ta), q = obstaculo(a, b), dib = suave((t - c.t0) / .55); v.q = q; v.p = a.clone().lerp(b, q === null ? .5 : q); v.yd = a.distanceTo(b) / yd();
      if (!dicho) { dicho = true; console.warn(`[vision] ${c.de} -> ${c.a}: ${q === null ? 'LIMPIA' : 'TAPADA al ' + Math.round(q * 100) + ' %'} · ${v.yd.toFixed(1)} yd`); }
      const tramo = (x, k0, k1, y0) => { if (k1 <= k0 + .002) return; const p = a.clone().lerp(b, k0), r = a.clone().lerp(b, k1), ex = r.clone().sub(p), L = ex.length(), me = p.add(r).multiplyScalar(.5); ex.normalize(); const z = api.camera.position.clone().sub(me).normalize(), y = z.clone().cross(ex).normalize(); z.copy(ex).cross(y);
        M.makeBasis(ex.multiplyScalar(L), y.multiplyScalar(y0 * yd()), z).setPosition(me); x.visible = true; x.matrixAutoUpdate = false; x.matrix.copy(M); x.material.uniforms.uT.value = t * .5; x.material.uniforms.uO.value = op; x.material.uniforms.uL.value = L / yd() * .6; };
      tramo(m[0], 0, Math.min(dib, q ?? 1), .55); if (q !== null) tramo(m[1], q, dib, .85); };
    f.real = true; actualizables.push(f);
  }

  // --------------------------------------------------------------- EXPLICAR: flecha, regla, foco, señal, hielo [Gavilán 22-dic-2026]
  // cinta que sigue una curva y siempre da la cara a la cámara; opaca y con filo negro: se lee sobre cualquier piso
  function tira(color, frag, orden = 12) { const n = 56, g = new THREE.BufferGeometry(), P = new Float32Array((n + 1) * 6), UV = new Float32Array((n + 1) * 4), I = []; for (let i = 0; i <= n; i++) { UV.set([i / n, 0, i / n, 1], i * 4); if (i < n) I.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }
    g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.BufferAttribute(UV, 2)); g.setIndex(I);
    const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: false, side: THREE.DoubleSide, uniforms: { uC: { value: new THREE.Color(color) }, uO: { value: 0 }, uT: { value: 0 }, uD: { value: 1 }, uL: { value: 1 }, uP: { value: .2 } },
      vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: 'varying vec2 vUv; uniform vec3 uC; uniform float uO, uT, uD, uL, uP;' + frag })); m.frustumCulled = false; m.renderOrder = orden; m.visible = false; api.scene.add(m);
    const a = V3(), b = V3(), tg = V3(), nr = V3(); m.userData.traza = (f, ancho, plano) => { for (let i = 0; i <= n; i++) { const k = i / n; f(k, a); f(Math.min(1, k + .01), b); f(Math.max(0, k - .01), tg); tg.subVectors(b, tg).normalize(); nr.copy(plano ? UP : V3().copy(api.camera.position).sub(a)).normalize(); nr.cross(tg).normalize().multiplyScalar(ancho / 2); P.set([a.x + nr.x, a.y + nr.y, a.z + nr.z, a.x - nr.x, a.y - nr.y, a.z - nr.z], i * 6); } g.attributes.position.needsUpdate = true; }; return m; }
  // flecha_ataque: de -> a (ids) en arco. t0, t1 (VIDEO), color, alto (arco en yd), ancho (yd), punta (false = lazo punteado que corre), hueco (yd que deja libres en cada extremo), entra (s)
  function capaFlechaAtaque(c) { const Y = yd(), m = tira(c.color || '#ff3b30', `void main() { float x = vUv.x, y = abs(vUv.y - .5) * 2.; if (x > uD) discard; float h = max(uD - uP, 0.), w = x > h && uP > 0. ? 1. - (x - h) / uP : .40; if (y > w) discard;
      float borde = 1. - smoothstep(w - .16, w - .10, y); if (uP <= 0.) { float q = fract(x * uL * .55 - uT * 1.1); if (q > .62) discard; borde *= step(.05, q) * step(q, .57); } float f = .82 + .30 * smoothstep(.35, .5, abs(fract(x * uL * .45 - uT * 1.4) - .5));
      gl_FragColor = vec4(mix(vec3(.01), uC * f * 1.25, borde), uO * smoothstep(0., .05, x)); }`);
    const f = t => { const op = ventana([c.t0, c.t1], t, .2); m.visible = op > .01; if (!m.visible) return; const ta = accion(t), a = J[c.de].pecho(ta), b = J[c.a].pecho(ta), L = a.distanceTo(b), h = (c.hueco ?? .9) * Y / L, al = (c.alto ?? 1.6) * Y;
      const p = (k, o) => { const q = h + (1 - 2 * h) * k; o.copy(a).lerp(b, q); o.y += Math.sin(q * Math.PI) * al; }; m.userData.traza(p, (c.ancho ?? 1.1) * Y); const u = m.material.uniforms; u.uO.value = op; u.uT.value = t; u.uD.value = suave((t - c.t0) / (c.entra ?? .45)); u.uL.value = L / Y; u.uP.value = c.punta === false ? 0 : Math.min(.45, 1.5 * Y / (L * (1 - 2 * h))); };
    f.real = true; actualizables.push(f); }
  // regla: mide en el piso de `de` a `a`: marcas cada yarda-metro, número que corre y se clava. t0, t1 (VIDEO), metros (lo que dice la voz), color, corre (s, .8), texto (tras el número), dx, dy
  const reglas = []; function capaRegla(c) { const Y = yd(), m = tira(c.color || '#ffd45a', `void main() { float x = vUv.x, y = (vUv.y - .5) * 2.; if (x > uD) discard; float s = x * uL, e = min(s, uL * uD - s), g = abs(fract(s + .5) - .5), g5 = abs(fract(s / 5. + .5) - .5) * 5.;
      float l = step(abs(y), .16), n = step(abs(y), .30), tk = step(g, .07) * step(abs(y), .50), tn = step(g, .13) * step(abs(y), .60), k5 = step(g5, .10) * step(abs(y), .82), kn = step(g5, .17), fin = step(e, .14), fn = step(e, .22); float col = max(max(l, tk), max(k5, fin * step(abs(y), .92))), neg = max(max(n, tn), max(kn * step(abs(y), .92), fn)); if (neg < .5) discard; gl_FragColor = vec4(mix(vec3(.01), uC * 1.25, col), uO); }`, 11), v = { c, k: 0 }; reglas.push(v);
    const f = t => { const op = v.k = ventana([c.t0, c.t1], t, .22); m.visible = op > .01; if (!m.visible) return; const ta = accion(t), a = J[c.de].pie(ta), b = J[c.a].pie(ta), y = Math.max(a.y, b.y) + .10 * Y; a.y = b.y = y; const dir = b.clone().sub(a).normalize(), L = a.distanceTo(b);
      m.userData.traza((k, o) => { o.copy(a).lerp(b, k); }, 1.5 * Y, true); const u = m.material.uniforms, d = suave((t - c.t0) / (c.corre ?? .8)); u.uO.value = op; u.uD.value = d; u.uL.value = c.metros ?? L / Y * .9144; v.p = a.clone().lerp(b, .5 * Math.max(d, .15)); v.m = Math.round((c.metros ?? L / Y * .9144) * d); v.yd = L / Y;
      if (!v.dicho) { v.dicho = true; console.warn(`[regla] ${c.de} a ${c.a}: ${(L / Y * .9144).toFixed(1)} m reales, dice ${c.metros ?? 'eso'}`); } }; f.real = true; actualizables.push(f); }
  // foco_jugador: oscurece todo menos a `a` (un id o varios), con columna de luz y anillo que late. t0, t1 (VIDEO), color, sombra (0-1, .55), radio (yd, 3.4), columna (luz de la columna, .30)
  const focos = []; function capaFoco(c) { const ids = [].concat(c.a), Y = yd(), P = ids.map(id => ({ id, col: columna(c.color || '#ffffff', .95, 1), an: (x => { x.renderOrder = 6; x.frustumCulled = false; api.scene.add(x); return x; })(new THREE.Mesh(new THREE.RingGeometry(.86, 1, 72).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: new THREE.Color(c.color || '#ffffff').multiplyScalar(1.4), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false }))) })); const v = { c, ids, k: 0 }; focos.push(v);
    const f = t => { const op = v.k = ventana([c.t0, c.t1], t, .3); for (const q of P) { q.col.visible = q.an.visible = op > .01; if (op < .01) continue; const p = J[q.id].pie(accion(t)), e = ((t - c.t0) * 1.1) % 1; q.col.position.copy(p); q.col.scale.set(Y * 1.1, Y * 7, Y * 1.1); q.col.material.uniforms.uO.value = (c.columna ?? .30) * op; q.an.position.copy(p).add(V3(0, .07 * Y, 0)); q.an.scale.setScalar(Y * (1.5 + 1.5 * e)); q.an.material.opacity = op * .85 * (1 - e); } }; f.real = true; actualizables.push(f); }
  // senal: placa con flecha que baja y rebota sobre un jugador (`a`; sin `sep` se posa ENCIMA de su ficha, nunca sobre ella) o un punto del escenario (`u, v, yg`). t0, t1 (VIDEO), texto, color, px, sube (px entre punta y placa)
  const senales = []; function capaSenal(c) { senales.push(c); }
  // hielo: bloque de cristales alrededor de `a`; t0, t1 (ACCIÓN)
  function capaHielo(c) { const Y = yd(), G = new THREE.Group(), r = rnd(c.semilla ?? 11), mt = new THREE.MeshStandardMaterial({ color: '#9fd8ff', roughness: .12, metalness: .05, transparent: true, opacity: .58, emissive: '#2f86d8', emissiveIntensity: .55, flatShading: true, depthWrite: false, side: THREE.DoubleSide });
    for (let i = 0; i < 13; i++) { const a = i * 2.4, q = i < 4 ? .25 : .62 + r() * .3, h = (i < 4 ? 2.5 : 1.1 + r() * 1.1), w = i < 4 ? .62 : .30 + r() * .2, m = new THREE.Mesh(new THREE.CylinderGeometry(w * .35, w, h, 5, 1), mt), p = new THREE.Mesh(new THREE.ConeGeometry(w * .35, h * .28, 5), mt); p.position.y = h * .64; m.add(p); m.position.set(Math.cos(a) * q, h * .42, Math.sin(a) * q); m.rotation.set(Math.sin(a) * (i < 4 ? .08 : .42), r() * 3, -Math.cos(a) * (i < 4 ? .08 : .42)); m.renderOrder = 7; m.castShadow = true; G.add(m); }
    const luz = new THREE.PointLight('#7cc8ff', 0, 7 * Y, 1.5); luz.position.y = 1.6; G.add(luz); api.scene.add(G);
    actualizables.push(t => { const op = ventana([c.t0 ?? -9, c.t1 ?? 1e9], t, .25); G.visible = op > .01; if (!G.visible) return; G.position.copy(J[c.a].pie(t)); G.scale.setScalar(Y * claves(api.E.crece, TV, 1) * (c.esc ?? 1) * (.4 + .6 * op)); luz.intensity = 3.5 * op * (1 + .08 * Math.sin(t * 3)); }); }

  // -------------------------------------------------------------------------------------------------------- CÁMARA VIVA
  // c: mano (yd de vaivén, .05), sacudida (yd por impacto de fuerza 1, .22), op
  function capaCamaraViva(c) {
    api.posCamara.push(t => { const Y = yd(), op = claves(c.op, t, 1), ta = accion(t), n = (a, s) => Math.sin(t * a + s) * .6 + Math.sin(t * a * 2.13 + s * 2.7) * .4; let s = 0;
      for (const i of impactos) { const e = ta - i.t; if (e >= 0 && e < .5) s += i.fuerza * Math.exp(-e * 9) * (1 - freno(t)); } s = Math.min(s, 1.6) * (c.sacudida ?? .22) * op; const h = (c.mano ?? .05) * op, k = api.camera, d = api.distFoco;
      const x = n(1.3, 1) * h + Math.sin(ta * 71) * s, y = n(1.7, 4) * h + Math.sin(ta * 83 + 2) * s; k.updateMatrixWorld(); const ex = V3().setFromMatrixColumn(k.matrixWorld, 0), ey = V3().setFromMatrixColumn(k.matrixWorld, 1);
      k.position.addScaledVector(ex, x * Y).addScaledVector(ey, y * Y); k.rotateY(x * Y / d * .8); k.rotateX(-y * Y / d * .8); k.rotateZ(Math.sin(ta * 59) * s * .02); k.updateMatrixWorld(); });
  }

  // --------------------------------------------------------------------------------------- FICHAS Y RÓTULOS (nítidos, encima)
  // rotulo: t0, t1 (VIDEO), texto, sub, color · las fichas se acomodan solas para no encimarse
  function capaRotulo(c) { rotulos.push(c); }
  // etiqueta: el nombre de lo que se ve (un escudo, un control), con su línea al jugador `a`: t0, t1 (VIDEO), texto, color, dx, dy, px
  const etiquetas = []; function capaEtiqueta(c) { if (!J[c.a]) throw new Error('etiqueta: falta el jugador ' + c.a); etiquetas.push(c); }
  let hud = null; const FAM = '"Arial Narrow", "Roboto Condensed", Arial, sans-serif';
  trasRender.push(t => {
    if (!orden.length && !rotulos.length) return; const { W, H, renderer: r, camera: cam } = api, u = H / 1080;
    if (!hud) { const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.generateMipmaps = false; tx.minFilter = THREE.LinearFilter; tx.premultiplyAlpha = true;
      const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({ map: tx, transparent: true, premultipliedAlpha: true, depthTest: false, depthWrite: false, toneMapped: false })); q.frustumCulled = false; const s = new THREE.Scene(); s.add(q); hud = { cv, tx, s, g: cv.getContext('2d'), cam: new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1) }; }
    const g = hud.g, ta = accion(t), pant = p => { const v = p.clone().project(cam); return v.z < 1 ? [(v.x * .5 + .5) * W, (.5 - v.y * .5) * H] : null; }; g.clearRect(0, 0, W, H); const SG = (api.E.seguro || [0, 0, 1920, 1080]).map(n => n * u), tono = (j, q) => { const e = j.gris(q); return '#' + (e > .01 ? j.col.clone().lerp(new THREE.Color('#8a8a8a'), e) : j.col).getHexString(); };      // `seguro` [x0, y0, x1, y1] a 1920x1080: nada de letras fuera (el montaje recorta)
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
    const letra = (s, x, y, px, c, w = 800) => { g.font = `${w} ${px * u}px ${FAM}`; g.lineWidth = px * .22 * u; g.strokeStyle = 'rgba(0,0,0,.92)'; g.strokeText(s, x, y); g.fillStyle = c; g.fillText(s, x, y); };
    const fz = freno(t), RC = api.E._relojCapa; if (RC && RC.rotulo !== false && fz > .02) { const h = 62 * u * suave(fz); g.fillStyle = '#000'; g.fillRect(0, 0, W, h); g.fillRect(0, H - h, W, h); }
    for (const v of focos) if (v.k > .01) { const lz = document.createElement('canvas'); lz.width = Math.round(W / 4); lz.height = Math.round(H / 4); const o = lz.getContext('2d'); o.fillStyle = `rgba(2,3,8,${(v.c.sombra ?? .55) * v.k})`; o.fillRect(0, 0, lz.width, lz.height); o.globalCompositeOperation = 'destination-out';
      for (const id of v.ids) { const p = pant(J[id].pecho(ta)), q = pant(J[id].pecho(ta).add(V3().setFromMatrixColumn(cam.matrixWorld, 0).multiplyScalar((v.c.radio ?? 3.4) * yd()))); if (!p || !q) continue; const x = p[0] / 4, y = p[1] / 4, R = Math.max(8, Math.hypot(q[0] - p[0], q[1] - p[1]) / 4), z = o.createRadialGradient(x, y, R * .55, x, y, R * 1.25); z.addColorStop(0, 'rgba(0,0,0,1)'); z.addColorStop(1, 'rgba(0,0,0,0)'); o.fillStyle = z; o.beginPath(); o.arc(x, y, R * 1.25, 0, 7); o.fill(); } g.imageSmoothingQuality = 'high'; g.drawImage(lz, 0, 0, W, H); }
    const F = []; for (const j of orden) { j.techo = null; const opF = j.marca(t) * (j.c.fichaT ? Math.max(0, ...j.c.fichaT.map(q => ventana(q, t, .22))) : 1); if (!j.vis || j.c.ficha === false || opF < .01) continue; const p = pant(j.cabeza(ta)); if (!p || p[0] < -60 || p[0] > W + 60 || p[1] < -60 || p[1] > H + 60) continue;
      const d = cam.position.distanceTo(j.pos(ta)), k = clamp(34 * yd() / d, 1, 1.2) * u * (j.c.fichaEsc ?? api.E.fichaEsc ?? 1), ro = j.c.rol ? ventana(j.c.rolT, t, .22) : 0; const q = pant(j.pos(ta)) || p; F.push({ j, x: p[0] + claves(j.c.fichaDx, t, 0) * u, y: p[1] - 66 * k + claves(j.c.fichaDy, t, 0) * u, px: p[0], py: p[1], k, w: 146 * k, h: 128 * k, d, ro, op: opF, libre: 1 - clamp((Math.abs(claves(j.c.fichaDx, t, 0)) + Math.abs(claves(j.c.fichaDy, t, 0))) / 60), cy: q[1], ...(h => ({ hx: h[0], hy: h[1] }))(pant(j.coronilla(ta)) || p), cw: Math.abs(q[1] - p[1]) * .42 }); }
    // cada ficha se queda SOBRE su dueño; si estorba a otro cuerpo o a otra ficha, sube (peso continuo = no brinca). La última capa `jugador` de la toma es la más pegada a su cabeza
    const sube = (f, x0, x1, y0, y1, peso = 1) => { const m = 34 * f.k, ox = Math.min(f.x + f.w / 2, x1) - Math.max(f.x - f.w / 2, x0), oy = y1 - (f.y - f.h / 2), L = f.y + f.h / 2 - y0; if (L <= 0 || ox <= 0) return;
      const q = suave((ox - f.w * .30) / (f.w * .22)), v = suave(oy / m + .25) * f.libre * peso; f.x += (f.x < (x0 + x1) / 2 ? -1 : 1) * (ox + 4 * f.k) * (1 - q) * v * suave(ox / (8 * f.k)); f.y -= L * q * v; };      // roce chico: se corre de lado; estorbo de verdad: sube
    // `libre`: una ficha puesta a mano (fichaDx/fichaDy) se queda donde se puso; el acomodo solo mueve a las que van solas
    F.reverse(); F.forEach((f, i) => { for (let v = 0; v < 2; v++) { for (const o of F) if (o !== f) sube(f, o.px - o.cw, o.px + o.cw, o.py - 4 * o.k, o.cy); for (let n = 0; n < i; n++) { const o = F[n]; sube(f, o.x - o.w / 2, o.x + o.w / 2, o.y - o.h / 2 - 5 * o.k, o.y + o.h / 2, suave(o.op)); } } });
    F.sort((a, b) => b.d - a.d);
    // las líneas van TODAS detrás de las fichas, del borde más cercano a la cabeza del dueño (nunca encima de una ficha ajena)
    for (const f of F) { g.globalAlpha = f.op; const k = f.k, col = tono(f.j, ta), x = clamp(f.x, SG[0] + 82 * k, SG[2] - 82 * k), y = clamp(f.y, SG[1] + (66 + 34 * f.ro) * k + 62 * u * suave(fz), SG[3] - 70 * k), ab = y + 66 * k, dx = f.hx - x, lado = Math.abs(dx) > 78 * k;
      if (!lado && f.hy < ab + 6 * k) continue; const x0 = lado ? x + Math.sign(dx) * 66 * k : x, y0 = lado ? y + 25 * k : y; g.lineCap = 'round';
      for (const [c0, l0] of [['rgba(0,0,0,.8)', 7], [col, 3.2]]) { g.strokeStyle = g.fillStyle = c0; g.lineWidth = l0 * k; g.beginPath(); g.moveTo(x0, y0); g.lineTo(f.hx, f.hy); g.stroke(); } }
    for (const f of F) { g.globalAlpha = f.op; const { j, k } = f, col = tono(j, ta), x = clamp(f.x, SG[0] + 82 * k, SG[2] - 82 * k), y = clamp(f.y, SG[1] + (66 + 34 * f.ro) * k + 62 * u * suave(fz), SG[3] - 70 * k), R = 31 * k, v = clamp(j.vida(ta)), ay = y - 24 * k, _ = j.techo = [x, ay - R - (8 + 34 * f.ro) * k, f.op], bx = x - 66 * k, by = y + 17 * k, bw = 132 * k, bh = 17 * k;
      g.save(); g.beginPath(); g.arc(x, ay, R, 0, 7); g.fillStyle = '#0c0b0a'; g.fill(); g.clip(); if (j.icono) { if (j.gris(ta) > .02) g.filter = `grayscale(${j.gris(ta)}) brightness(${1 - .5 * j.gris(ta)})`; g.drawImage(j.icono, x - R * 1.04, ay - R * 1.04, R * 2.08, R * 2.08); g.filter = 'none'; } g.restore(); g.lineWidth = 9 * k; g.strokeStyle = 'rgba(0,0,0,.9)'; g.beginPath(); g.arc(x, ay, R + 2 * k, 0, 7); g.stroke(); g.lineWidth = 5.5 * k; g.strokeStyle = col; g.stroke();
      g.fillStyle = 'rgba(0,0,0,.92)'; g.beginPath(); g.roundRect(bx - 4 * k, by - 4 * k, bw + 8 * k, bh + 8 * k, 6 * k); g.fill(); g.fillStyle = '#2b2422'; g.fillRect(bx, by, bw, bh);
      const vr = clamp(j.vida(ta - .35 * (1 - fz))); if (vr > v) { g.fillStyle = '#fff1d0'; g.fillRect(bx, by, bw * vr, bh); } const gr = g.createLinearGradient(0, by, 0, by + bh), c2 = new THREE.Color(col); gr.addColorStop(0, '#' + c2.clone().lerp(new THREE.Color('#fff'), .3).getHexString()); gr.addColorStop(1, '#' + c2.multiplyScalar(.6).getHexString()); g.fillStyle = gr; g.fillRect(bx, by, bw * v, bh);
      letra(Math.round(v * 100) + ' %', x, by + bh * .56, 17 * k / u, '#fff'); const ya = Math.max(0, ...senales.map(q => q.a === j.c.id && j.c.nombre && (q.texto || '').split(/[\s,]+/).includes(j.c.nombre) ? ventana([q.t0, q.t1], t, .2) : 0)); g.globalAlpha = f.op * (1 - ya); if (j.c.nombre && ya < .99) letra(j.c.nombre, x, by + bh + 17 * k, 22 * k / u, '#' + new THREE.Color(col).lerp(new THREE.Color('#fff'), .72).getHexString());      // nombre casi blanco con un toque del bando: en rojo oscuro no se leía sobre el clip (R72)
      g.globalAlpha = f.op;      // `ya`: si la señal de encima ya dice ese nombre («SU GUERRERO»), la ficha no lo repite
      if (f.ro > .01) { g.globalAlpha = f.op * f.ro; const cura = j.c.rol === 'CURA', e = k * (.7 + .3 * suave(f.ro)), ry = ay - R - 21 * k; g.font = `800 ${25 * e}px ${FAM}`; const w = g.measureText(j.c.rol).width + 50 * e; g.fillStyle = cura ? col : 'rgba(10,10,10,.95)'; g.beginPath(); g.roundRect(x - w / 2, ry - 17 * e, w, 34 * e, 8 * e); g.fill(); g.lineWidth = 3.5 * e; g.strokeStyle = cura ? '#fff' : col; g.stroke();
        const ix = x - w / 2 + 19 * e; g.fillStyle = g.strokeStyle = cura ? '#06130a' : '#fff'; if (cura) { g.fillRect(ix - 9 * e, ry - 3 * e, 18 * e, 6 * e); g.fillRect(ix - 3 * e, ry - 9 * e, 6 * e, 18 * e); } else { g.lineCap = 'round'; g.lineWidth = 3.4 * e; g.beginPath(); for (const q of [-1, 1]) { g.moveTo(ix - 8 * q * e, ry + 8 * e); g.lineTo(ix + 8 * q * e, ry - 8 * e); g.moveTo(ix - 8 * q * e, ry + 2 * e); g.lineTo(ix - 2 * q * e, ry + 8 * e); } g.stroke(); }
        g.fillText(j.c.rol, x + 13 * e, ry + 1.5 * e); } g.globalAlpha = 1; }
    for (const c of etiquetas) { const op = suave((t - c.t0) / .22) * (1 - suave((t - c.t1) / .22)), j = J[c.a]; if (op < .01 || !j.vis) continue; const p = pant(j.pecho(ta)); if (!p) continue; const col = c.color || '#ffd45a', dx = (c.dx ?? -230) * u, dy = (c.dy ?? 0) * u; g.globalAlpha = op; g.font = `800 ${(c.px ?? 34) * u}px ${FAM}`;
      const w = g.measureText(c.texto).width + 44 * u, x = clamp(p[0] + dx, SG[0] + w / 2 + 20 * u, SG[2] - w / 2 - 20 * u), y = clamp(p[1] + dy, SG[1] + 40 * u, SG[3] - 40 * u), sg = Math.sign(p[0] - x) || 1, x0 = x + sg * w / 2, x1 = p[0] - sg * (c.hueco ?? 70) * u; g.lineCap = 'round'; if ((x1 - x0) * sg > 8 * u) for (const [c0, l0] of [['rgba(0,0,0,.85)', 8], [col, 4]]) { g.strokeStyle = c0; g.lineWidth = l0 * u; g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, p[1] + dy * .35); g.stroke(); }
      g.fillStyle = 'rgba(8,10,9,.95)'; g.beginPath(); g.roundRect(x - w / 2, y - 27 * u, w, 54 * u, 11 * u); g.fill(); g.lineWidth = 4 * u; g.strokeStyle = col; g.stroke(); g.fillStyle = '#fff'; g.fillText(c.texto, x, y + 2 * u); g.globalAlpha = 1; }
    for (const v of visiones) if (v.k > .01 && v.p) { const p = pant(v.p); if (!p) continue; const ok = v.q === null, col = ok ? '#3dff7c' : '#ff4a3d', s = ok ? (v.c.textoSi ?? 'VISIÓN LIMPIA') : (v.c.textoNo ?? 'SIN VISIÓN'); g.globalAlpha = v.k; g.font = `800 ${34 * u}px ${FAM}`; const w = g.measureText(s).width + 92 * u; if (!ok) { g.lineCap = 'round'; for (const [c0, l0] of [['#000', 17], [col, 9]]) { g.strokeStyle = c0; g.lineWidth = l0 * u; g.beginPath(); g.moveTo(p[0] - 17 * u, p[1] - 17 * u); g.lineTo(p[0] + 17 * u, p[1] + 17 * u); g.moveTo(p[0] + 17 * u, p[1] - 17 * u); g.lineTo(p[0] - 17 * u, p[1] + 17 * u); g.stroke(); } }
      const x = clamp(p[0] + (v.c.dx ?? 0) * u, SG[0] + w / 2 + 20 * u, SG[2] - w / 2 - 20 * u), y = p[1] + (v.c.dy ?? 58) * u;
      g.fillStyle = 'rgba(8,10,9,.95)'; g.beginPath(); g.roundRect(x - w / 2, y - 29 * u, w, 58 * u, 12 * u); g.fill(); g.lineWidth = 4 * u; g.strokeStyle = col; g.stroke(); g.fillStyle = '#fff'; g.fillText(s, x + 24 * u, y + 2 * u); const ix = x - w / 2 + 36 * u; g.lineWidth = 7 * u; g.lineCap = 'round'; g.strokeStyle = col; g.beginPath();
      if (ok) { g.moveTo(ix - 13 * u, y); g.lineTo(ix - 3 * u, y + 11 * u); g.lineTo(ix + 14 * u, y - 12 * u); } else { g.moveTo(ix - 11 * u, y - 11 * u); g.lineTo(ix + 11 * u, y + 11 * u); g.moveTo(ix + 11 * u, y - 11 * u); g.lineTo(ix - 11 * u, y + 11 * u); } g.stroke(); g.globalAlpha = 1; }
    for (const v of reglas) if (v.k > .01 && v.p) { const p = pant(v.p); if (!p) continue; const c = v.c, col = c.color || '#ffd45a', px = c.px ?? 58, s = v.m + ' m' + (c.texto ? ' ' + c.texto : ''); g.globalAlpha = v.k; g.font = `800 ${px * u}px ${FAM}`; const w = g.measureText(s).width + 44 * u, h = px * 1.32 * u, x = clamp(p[0] + (c.dx ?? 0) * u, SG[0] + w / 2 + 12 * u, SG[2] - w / 2 - 12 * u), y = clamp(p[1] + (c.dy ?? 70) * u, SG[1] + h, SG[3] - h * .7);
      g.fillStyle = 'rgba(8,10,9,.95)'; g.beginPath(); g.roundRect(x - w / 2, y - h / 2, w, h, 12 * u); g.fill(); g.lineWidth = 5 * u; g.strokeStyle = col; g.stroke(); g.fillStyle = col; g.fillText(s, x, y + 3 * u); g.globalAlpha = 1; }
    for (const c of senales) { const op = ventana([c.t0, c.t1], t, .2); if (op < .01) continue; const w0 = c.a ? J[c.a].coronilla(ta) : V3((c.u - .5) * MAPA, api.E._mundoYG(c.yg), (c.v - .5) * api.D), p = pant(w0); if (!p) continue; const te = c.a && c.sep == null && J[c.a].techo; if (te) { const e = suave(te[2]); p[0] += (te[0] - p[0]) * e; p[1] += (te[1] - p[1]) * e; } const col = c.color || '#ffd45a', px = c.px ?? 40, bo = Math.abs(Math.sin((t - c.t0) * 4.2)) * 14 * u * Math.exp(-(t - c.t0) * .5), x = clamp(p[0], SG[0] + 40 * u, SG[2] - 40 * u), y = p[1] - (c.sep ?? 8) * u - bo - (1 - op) * 40 * u, L = (c.sube ?? 74) * u, A = 30 * u; g.globalAlpha = op; g.lineJoin = 'round';
      g.beginPath(); g.moveTo(x, y); g.lineTo(x - A, y - A * 1.1); g.lineTo(x - A * .42, y - A * 1.1); g.lineTo(x - A * .42, y - L); g.lineTo(x + A * .42, y - L); g.lineTo(x + A * .42, y - A * 1.1); g.lineTo(x + A, y - A * 1.1); g.closePath(); g.lineWidth = 9 * u; g.strokeStyle = 'rgba(0,0,0,.92)'; g.stroke(); g.fillStyle = col; g.fill();
      if (c.texto) { g.font = `800 ${px * u}px ${FAM}`; const w = g.measureText(c.texto).width + 44 * u, h = px * 1.45 * u, xx = clamp(x + (c.dx ?? 0) * u, SG[0] + w / 2 + 12 * u, SG[2] - w / 2 - 12 * u), yy = Math.max(y - L - h / 2 + 6 * u, SG[1] + h / 2 + 8 * u); g.fillStyle = 'rgba(8,10,9,.96)'; g.beginPath(); g.roundRect(xx - w / 2, yy - h / 2, w, h, 11 * u); g.fill(); g.lineWidth = 4.5 * u; g.strokeStyle = col; g.stroke(); g.fillStyle = '#fff'; g.fillText(c.texto, xx, yy + 2 * u); } g.globalAlpha = 1; }
    for (const c of rotulos) { const op = suave((t - c.t0) / .25) * (1 - suave((t - c.t1) / .25)); if (op < .01) continue; g.globalAlpha = op; const cx = W * (c.x ?? .5), y = (c.y ?? 930) * u + (1 - op) * 18 * u; g.font = `800 ${(c.px ?? 58) * u}px ${FAM}`; const w = Math.max(g.measureText(c.texto).width, c.sub ? 380 * u : 0) + 70 * u, h = (c.sub ? 118 : 84) * u; g.fillStyle = 'rgba(8,9,10,.93)'; g.beginPath(); g.roundRect(cx - w / 2, y - 44 * u, w, h, 12 * u); g.fill(); g.fillStyle = c.color || '#f2c862'; g.fillRect(cx - w / 2, y - 44 * u, 9 * u, h);
      letra(c.texto, cx, y, c.px ?? 58, '#fff'); if (c.sub) letra(c.sub, cx, y + 48 * u, 30, c.color || '#f2c862', 700); g.globalAlpha = 1; }
    hud.tx.needsUpdate = true; const ac = r.autoClear; r.autoClear = false; r.setRenderTarget(null); r.render(hud.s, hud.cam); r.autoClear = ac;
  });

  return { jugador: capaJugador, reloj: capaReloj, luces_mundo: capaLucesMundo, hechizo: capaHechizo, vision: capaVision, camara_viva: capaCamaraViva, rotulo: capaRotulo, etiqueta: capaEtiqueta,
    flecha_ataque: capaFlechaAtaque, regla: capaRegla, foco_jugador: capaFoco, senal: capaSenal, hielo: capaHielo };
}
