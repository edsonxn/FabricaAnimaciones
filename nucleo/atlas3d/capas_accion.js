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
// Tiempos: jugador, hechizo y luces van en tiempo de ACCIÓN (el del reloj); vision, camara_viva y reloj, en tiempo de VIDEO.
export function registrar(api) {
  const { THREE, GLTFLoader, SkeletonUtils, MAPA, claves, rnd, suave, clamp, actualizables, trasRender, anclasDef } = api;
  const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V3(0, 1, 0);
  const J = {}, orden = [], impactos = [], visiones = [], rotulos = [];
  const yd = () => api.E._mundoYG ? api.E._mundoYG(1) - api.E._mundoYG(0) : 1;                 // unidades por yarda del escenario
  const lineal = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 0; i < k.length - 1; i++) if (t <= k[i + 1][0])
    return k[i][1] + (k[i + 1][1] - k[i][1]) * (t - k[i][0]) / Math.max(k[i + 1][0] - k[i][0], 1e-6); return k[k.length - 1][1]; };
  const accion = t => api.E._reloj ? api.E._reloj(t) : t;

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

  // ------------------------------------------------------------------------------------------------------------- JUGADOR
  // c: id, gltf, color (bando), camina [[t, u, v], …] | u, v; yg (altura aproximada del piso en el GLB), mira (id | [u, v] | grados),
  //    altoYd (2.2), nombre, icono (url), vida [[t, 0-1], …], acciones [[t, 'Attack1H', vel], …], reposo ('Ready1H'), correr ('Run'),
  //    fichaDx [[t_video, px a 1080], …]: aparta la ficha a un lado cuando dos dueños se enciman · muere (t), rayosX (true), polvo (true), ficha (true), t0, t1
  const cache = {};
  async function capaJugador(c) {
    const g = await (cache[c.gltf] ||= new GLTFLoader().loadAsync(c.gltf)), obj = SkeletonUtils.clone(g.scene), col = new THREE.Color(c.color || '#38e06a');
    api.colgarAdjuntos(obj, c); const Y = yd(), alto = (c.altoYd || 2.2) * Y; obj.updateMatrixWorld(true);
    const uSa = { value: c.ropa?.sat ?? 1 }, uTi = { value: new THREE.Color(c.ropa?.tinte || '#ffffff').multiplyScalar(c.ropa?.luz ?? 1) };   // `ropa` {sat, tinte, luz}: el mismo modelo con otra ropa
    if (c.oculta) { const re = new RegExp(c.oculta, 'i'); obj.traverse(o => { if (o.isMesh && re.test(o.name)) o.visible = false; }); }
    const caja = new THREE.Box3().setFromObject(obj), esc = alto / ((c.altoModelo || caja.max.y - Math.max(caja.min.y, 0)) || 1);
    const raiz = new THREE.Group(); raiz.add(obj); obj.scale.setScalar(esc); api.scene.add(raiz);
    const mats = [], fantasmas = [], uG = { value: 0 }, uB = { value: col }, uK = { value: c.contorno ?? .55 };
    const mx = c.rayosX === false ? null : new THREE.MeshBasicMaterial({ color: col.clone().multiplyScalar(.42), depthFunc: THREE.GreaterDepth, depthWrite: false, blending: THREE.AdditiveBlending, fog: false });
    const lista = []; obj.traverse(o => { if (o.isMesh && o.visible) lista.push(o); });
    for (const o of lista) {
      o.castShadow = o.receiveShadow = true; o.frustumCulled = false; o.renderOrder = 2;
      const viste = m0 => { const m = m0.clone(); if (m.map) { m.map.colorSpace = THREE.SRGBColorSpace; m.map.anisotropy = 8; } m.metalness = Math.min(m.metalness ?? 0, .15); m.roughness = Math.max(m.roughness ?? .8, .62);
        m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uSa, uTi, uGolpe: uG, uBando: uB, uBorde: uK });
          sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uGolpe, uBorde, uSa; uniform vec3 uBando, uTi;')
            .replace('#include <map_fragment>', `#include <map_fragment>
              { float l = dot(diffuseColor.rgb, vec3(.3, .59, .11)); float piel = smoothstep(.0, .06, diffuseColor.g - diffuseColor.r * .52); diffuseColor.rgb = mix(mix(vec3(l), diffuseColor.rgb, uSa) * uTi, diffuseColor.rgb, uSa < 1. ? piel : 0.); }`)
            .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
              { float fr = pow(1. - clamp(abs(dot(normalize(vNormal), normalize(vViewPosition))), 0., 1.), 3.2);
                totalEmissiveRadiance += uBando * fr * uBorde + diffuseColor.rgb * .10 + vec3(1., .55, .35) * uGolpe * (.05 + fr * .7); }`); };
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
    const pos = t => { const x = en(X, t), z = en(Z, t); return V3(x, c.yg != null ? alPiso(t) : api.P(x / MAPA + .5, z / D + .5).y, z); };
    const rapidez = t => (en(S, t + .06) - en(S, t - .06)) / .12;                               // yardas por segundo
    const rumboEn = t => { let dx = 0, dz = 0;
      if (rapidez(t) > 1.2) { dx = en(X, t + .05) - en(X, t - .05); dz = en(Z, t + .05) - en(Z, t - .05); }
      else if (typeof c.mira === 'number') { dx = Math.cos(c.mira * Math.PI / 180); dz = -Math.sin(c.mira * Math.PI / 180); }
      else { const m = Array.isArray(c.mira) ? V3((c.mira[0] - .5) * MAPA, 0, (c.mira[1] - .5) * D) : J[c.mira] ? J[c.mira].pos(t) : null; if (m) { dx = m.x - en(X, t); dz = m.z - en(Z, t); } }
      const l = Math.hypot(dx, dz) || 1; return [dx / l, dz / l]; };
    const rumbo = t => { let a = 0, b = 0; for (let i = 0; i < 7; i++) { const [x, z] = rumboEn(t - .16 + i * .05); a += x; b += z; } return Math.atan2(-b, a); };   // gira en ~0,3 s, no de golpe
    // animaciones: reposo y carrera se cruzan por rapidez; las acciones entran encima
    const mixer = new THREE.AnimationMixer(obj), busca = n => g.animations.find(a => a.name.toLowerCase().startsWith(String(n).toLowerCase() + ' ')) || g.animations.find(a => a.name.toLowerCase().includes(String(n).toLowerCase()));
    const act = n => { const cl = busca(n); if (!cl) { console.warn('[jugador] ' + c.id + ' sin animación ' + n); return null; } const a = mixer.clipAction(cl.clone()); a.play(); a.setEffectiveWeight(0); return { a, d: Math.max(cl.duration, .05) }; };
    const rep = act(c.reposo || 'Ready1H') || act('Stand'), cor = act(c.correr || 'Run'), accs = (c.acciones || []).map(([t, n, vel = 1, bucle = 0]) => ({ t, vel, bucle, ...act(n) })).filter(x => x.a);
    const muerte = c.muere != null ? act('Death') : null, fase = (orden.length * .37) % 1;
    const suelo = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: aroTex, color: col.clone().multiplyScalar(1.35), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, fog: false }));
    suelo.renderOrder = 5; api.scene.add(suelo);
    const pisadas = []; if (c.polvo !== false) for (let i = 1, paso = 1.15, n = 1; i < N && pisadas.length < 60; i++) if (S[i] >= n * paso) { n++; const t = tA + (tB - tA) * i / (N - 1); if (rapidez(t) > 2.5) pisadas.push({ t, s: null, a: n * 2.4 }); }
    const yo = J[c.id] = { c, col, alto, pos, coronilla: t => hueso ? hueso.getWorldPosition(V3()).add(V3(0, alto * (c.sobreCabeza ?? .17), 0)) : pos(t).add(V3(0, alto * 1.02, 0)), golpes: [], pecho: t => pos(t).add(V3(0, alto * .62, 0)), cabeza: t => pos(t).add(V3(0, alto * 1.05, 0)), rumbo,
      mano: t => { const r = rumbo(t); return pos(t).add(V3(Math.cos(r) * alto * .34, alto * .66, -Math.sin(r) * alto * .34)); }, vida: t => c.vida ? claves(c.vida, t, 1) : 1, icono: c.icono ? await api.cargarImg(c.icono) : null };
    orden.push(yo); if (c.ancla) anclasDef[c.ancla] = () => yo.cabeza(yo.tA ?? 0);
    actualizables.push(t => {
      yo.tA = t; const vis = t >= (c.t0 ?? -1e9) && t <= (c.t1 ?? 1e9); yo.vis = raiz.visible = suelo.visible = vis; if (!vis) return;
      const p = pos(t); raiz.position.copy(p); raiz.rotation.y = rumbo(t);
      const w = suave((rapidez(t) - .6) / 2.4); let wA = 0;
      for (const x of accs) { const e = (t - x.t) * x.vel, d = x.bucle || x.d, q = e > 0 && e < d ? Math.min(suave(e / .12), suave((d - e) / .22)) : 0; x.q = q * (1 - wA); wA += x.q; x.a.time = clamp(x.bucle ? e % x.d : e, 0, x.d - .001); }
      const m = muerte ? suave((t - c.muere) / .15) : 0; if (muerte) { muerte.a.setEffectiveWeight(m); muerte.a.time = clamp(t - c.muere, 0, muerte.d - .001); }
      for (const x of accs) x.a.setEffectiveWeight(x.q * (1 - m));
      rep.a.setEffectiveWeight((1 - w) * (1 - wA) * (1 - m)); rep.a.time = ((t + 50) / rep.d + fase) % 1 * rep.d;
      if (cor) { cor.a.setEffectiveWeight(w * (1 - wA) * (1 - m)); cor.a.time = (en(S, t) / (c.zancada || 4.7) + 50) % 1 * cor.d; }      // una vuelta de la animación cada `zancada` yardas: el pie no patina
      mixer.update(0);
      let gk = 0; for (const x of yo.golpes) { const e = t - x; if (e >= 0 && e < .4) gk = Math.max(gk, (1 - e / .4) ** 2); } uG.value = gk;
      suelo.position.copy(p).add(V3(0, .035 * Y, 0)); suelo.rotation.y = raiz.rotation.y; suelo.scale.setScalar(alto * 1.55 * (1 + gk * .18)); suelo.material.opacity = .9 * (1 - m);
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
  // c: forma, de (id), a (id), t (sale), color, vuelo (s del proyectil), dur (haz / escudo / cura), fuerza (1: chispas, luz, sacudida)
  function impacto(t, donde, color, fuerza, quien) {
    const Y = yd(), col = new THREE.Color(color), r = rnd(Math.round(t * 1000) + 7), n = Math.round(24 * fuerza); impactos.push({ t, fuerza });
    if (quien && J[quien]) J[quien].golpes.push(t);
    const chis = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: punto, color: col.clone().lerp(new THREE.Color('#fff'), .45).multiplyScalar(1.5), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false }), n);
    chis.frustumCulled = false; chis.renderOrder = 10; api.scene.add(chis);
    const V = Array.from({ length: n }, () => { const a = r() * 6.283, e = r() * 1.3 - .15, v = (2.5 + r() * 7) * fuerza ** .4; return { v: V3(Math.cos(a) * Math.cos(e) * v, Math.sin(e) * v + 1.6, Math.sin(a) * Math.cos(e) * v), d: .3 + r() * .5, s: .05 + r() * .07 }; });
    const onda = new THREE.Mesh(new THREE.RingGeometry(.88, 1, 96).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: col.clone().multiplyScalar(1.4), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); onda.renderOrder = 6; api.scene.add(onda);
    const fl = sprite(punto, col.clone().lerp(new THREE.Color('#fff'), .4)); fl.renderOrder = 11; const luz = new THREE.PointLight(col, 0, 14 * Y, 1.4); api.scene.add(luz);
    const M = new THREE.Matrix4(), p = V3(), vel = V3(), z = V3(), x = V3(), e3 = V3();
    actualizables.push(tt => { const e = tt - t, on = e >= 0 && e < .9; chis.visible = onda.visible = fl.visible = on; luz.intensity = on ? 6 * fuerza * Math.exp(-e * 9) : 0; if (!on) return;
      const o = donde(t); luz.position.copy(o).add(V3(0, 1.3 * Y, 0)); fl.position.copy(o); fl.scale.setScalar(Y * fuerza * (1.1 + 2.0 * Math.min(1, e * 9))); fl.material.opacity = Math.exp(-e * 11);
      const pi = piso(o.x, o.z, o.y - 1.2 * Y); onda.position.set(o.x, pi + .05 * Y, o.z); onda.scale.setScalar(Y * fuerza * (.3 + 3.6 * (1 - (1 - clamp(e / .5)) ** 3))); onda.material.opacity = .75 * (1 - clamp(e / .5)) ** 1.5;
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
      const T = c.vuelo ?? .7, n = 26, s = Array.from({ length: n }, (_, i) => sprite(punto, i ? new THREE.Color(col) : new THREE.Color(col).lerp(new THREE.Color('#fff'), .7))), luz = new THREE.PointLight(col, 0, 9 * Y, 1.5); api.scene.add(luz); s.forEach(x => { x.renderOrder = 10; });
      const en = t => { const k = clamp((t - c.t) / T), p = A().mano(c.t).lerp(B().pecho(t), k); p.y += Math.sin(k * Math.PI) * (c.arco ?? .5) * Y; return p; };
      actualizables.push(t => { const on = t >= c.t && t < c.t + T + .25; luz.intensity = t >= c.t && t < c.t + T ? 9 * F : 0; if (on) luz.position.copy(en(t));
        s.forEach((x, i) => { const ti = t - i * .011; x.visible = on && ti >= c.t && ti < c.t + T; if (!x.visible) return; x.position.copy(en(ti)); if (i) { x.position.x += Math.sin(i * 2.4 + t * 18) * .05 * Y * i ** .5; x.position.y += Math.cos(i * 2.4 + t * 18) * .05 * Y * i ** .5; }
          x.scale.setScalar(Y * F * (i ? .75 * (1 - i / n) + .08 : 1.1)); x.material.opacity = i ? .55 * (1 - i / n) : 1; }); });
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
    const g = hud.g, ta = accion(t), pant = p => { const v = p.clone().project(cam); return v.z < 1 ? [(v.x * .5 + .5) * W, (.5 - v.y * .5) * H] : null; }; g.clearRect(0, 0, W, H); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
    const letra = (s, x, y, px, c, w = 800) => { g.font = `${w} ${px * u}px ${FAM}`; g.lineWidth = px * .22 * u; g.strokeStyle = 'rgba(0,0,0,.92)'; g.strokeText(s, x, y); g.fillStyle = c; g.fillText(s, x, y); };
    const fz = freno(t), RC = api.E._relojCapa; if (RC && RC.rotulo !== false && fz > .02) { const h = 62 * u * suave(fz); g.fillStyle = '#000'; g.fillRect(0, 0, W, h); g.fillRect(0, H - h, W, h); }
    const F = []; for (const j of orden) { if (!j.vis || j.c.ficha === false) continue; const p = pant(j.cabeza(ta)); if (!p || p[0] < -60 || p[0] > W + 60 || p[1] < -60 || p[1] > H + 60) continue;
      const d = cam.position.distanceTo(j.pos(ta)), k = clamp(34 * yd() / d, 1, 1.2) * u; const q = pant(j.pos(ta)) || p; F.push({ j, x: p[0] + claves(j.c.fichaDx, t, 0) * u, y: p[1] - 66 * k + claves(j.c.fichaDy, t, 0) * u, px: p[0], py: p[1], k, w: 146 * k, h: 128 * k, d, libre: 1 - clamp((Math.abs(claves(j.c.fichaDx, t, 0)) + Math.abs(claves(j.c.fichaDy, t, 0))) / 60), cy: q[1], ...(h => ({ hx: h[0], hy: h[1] }))(pant(j.coronilla(ta)) || p), cw: Math.abs(q[1] - p[1]) * .42 }); }
    // cada ficha se queda SOBRE su dueño; si estorba a otro cuerpo o a otra ficha, sube (peso continuo = no brinca). La última capa `jugador` de la toma es la más pegada a su cabeza
    const sube = (f, x0, x1, y0, y1) => { const m = 34 * f.k, ox = Math.min(f.x + f.w / 2, x1) - Math.max(f.x - f.w / 2, x0), oy = y1 - (f.y - f.h / 2), L = f.y + f.h / 2 - y0; if (L <= 0 || ox <= 0) return;
      const q = suave((ox - f.w * .30) / (f.w * .22)), v = suave(oy / m + .25) * f.libre; f.x += (f.x < (x0 + x1) / 2 ? -1 : 1) * (ox + 4 * f.k) * (1 - q) * v * suave(ox / (8 * f.k)); f.y -= L * q * v; };      // roce chico: se corre de lado; estorbo de verdad: sube
    // `libre`: una ficha puesta a mano (fichaDx/fichaDy) se queda donde se puso; el acomodo solo mueve a las que van solas
    F.reverse(); F.forEach((f, i) => { for (let v = 0; v < 2; v++) { for (const o of F) if (o !== f) sube(f, o.px - o.cw, o.px + o.cw, o.py - 4 * o.k, o.cy); for (let n = 0; n < i; n++) { const o = F[n]; sube(f, o.x - o.w / 2, o.x + o.w / 2, o.y - o.h / 2 - 5 * o.k, o.y + o.h / 2); } } });
    F.sort((a, b) => b.d - a.d);
    // las líneas van TODAS detrás de las fichas, del borde más cercano a la cabeza del dueño (nunca encima de una ficha ajena)
    for (const f of F) { const k = f.k, col = '#' + f.j.col.getHexString(), x = clamp(f.x, 80 * k, W - 80 * k), y = Math.max(f.y, 90 * k + 62 * u * suave(fz)), ab = y + 66 * k, dx = f.hx - x, lado = Math.abs(dx) > 78 * k;
      if (!lado && f.hy < ab + 6 * k) continue; const x0 = lado ? x + Math.sign(dx) * 66 * k : x, y0 = lado ? y + 25 * k : y; g.lineCap = 'round';
      for (const [c0, l0] of [['rgba(0,0,0,.8)', 7], [col, 3.2]]) { g.strokeStyle = g.fillStyle = c0; g.lineWidth = l0 * k; g.beginPath(); g.moveTo(x0, y0); g.lineTo(f.hx, f.hy); g.stroke(); } }
    for (const f of F) { const { j, k } = f, col = '#' + j.col.getHexString(), x = clamp(f.x, 80 * k, W - 80 * k), y = Math.max(f.y, 90 * k + 62 * u * suave(fz)), R = 31 * k, v = clamp(j.vida(ta)), ay = y - 24 * k, bx = x - 66 * k, by = y + 17 * k, bw = 132 * k, bh = 17 * k;
      g.save(); g.beginPath(); g.arc(x, ay, R, 0, 7); g.fillStyle = '#0c0b0a'; g.fill(); g.clip(); if (j.icono) g.drawImage(j.icono, x - R * 1.04, ay - R * 1.04, R * 2.08, R * 2.08); g.restore(); g.lineWidth = 9 * k; g.strokeStyle = 'rgba(0,0,0,.9)'; g.beginPath(); g.arc(x, ay, R + 2 * k, 0, 7); g.stroke(); g.lineWidth = 5.5 * k; g.strokeStyle = col; g.stroke();
      g.fillStyle = 'rgba(0,0,0,.92)'; g.beginPath(); g.roundRect(bx - 4 * k, by - 4 * k, bw + 8 * k, bh + 8 * k, 6 * k); g.fill(); g.fillStyle = '#2b2422'; g.fillRect(bx, by, bw, bh);
      const vr = clamp(j.vida(ta - .35 * (1 - fz))); if (vr > v) { g.fillStyle = '#fff1d0'; g.fillRect(bx, by, bw * vr, bh); } const gr = g.createLinearGradient(0, by, 0, by + bh), c2 = j.col.clone(); gr.addColorStop(0, '#' + c2.clone().lerp(new THREE.Color('#fff'), .3).getHexString()); gr.addColorStop(1, '#' + c2.multiplyScalar(.6).getHexString()); g.fillStyle = gr; g.fillRect(bx, by, bw * v, bh);
      letra(Math.round(v * 100) + ' %', x, by + bh * .56, 17 * k / u, '#fff'); if (j.c.nombre) letra(j.c.nombre, x, by + bh + 17 * k, 21 * k / u, col); }
    for (const c of etiquetas) { const op = suave((t - c.t0) / .22) * (1 - suave((t - c.t1) / .22)), j = J[c.a]; if (op < .01 || !j.vis) continue; const p = pant(j.pecho(ta)); if (!p) continue; const col = c.color || '#ffd45a', dx = (c.dx ?? -230) * u, dy = (c.dy ?? 0) * u; g.globalAlpha = op; g.font = `800 ${(c.px ?? 34) * u}px ${FAM}`;
      const w = g.measureText(c.texto).width + 44 * u, x = clamp(p[0] + dx, w / 2 + 20 * u, W - w / 2 - 20 * u), y = p[1] + dy, sg = Math.sign(p[0] - x) || 1, x0 = x + sg * w / 2, x1 = p[0] - sg * (c.hueco ?? 70) * u; g.lineCap = 'round'; if ((x1 - x0) * sg > 8 * u) for (const [c0, l0] of [['rgba(0,0,0,.85)', 8], [col, 4]]) { g.strokeStyle = c0; g.lineWidth = l0 * u; g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, p[1] + dy * .35); g.stroke(); }
      g.fillStyle = 'rgba(8,10,9,.95)'; g.beginPath(); g.roundRect(x - w / 2, y - 27 * u, w, 54 * u, 11 * u); g.fill(); g.lineWidth = 4 * u; g.strokeStyle = col; g.stroke(); g.fillStyle = '#fff'; g.fillText(c.texto, x, y + 2 * u); g.globalAlpha = 1; }
    for (const v of visiones) if (v.k > .01 && v.p) { const p = pant(v.p); if (!p) continue; const ok = v.q === null, col = ok ? '#3dff7c' : '#ff4a3d', s = ok ? (v.c.textoSi ?? 'VISIÓN LIMPIA') : (v.c.textoNo ?? 'SIN VISIÓN'); g.globalAlpha = v.k; g.font = `800 ${34 * u}px ${FAM}`; const w = g.measureText(s).width + 92 * u; if (!ok) { g.lineCap = 'round'; for (const [c0, l0] of [['#000', 17], [col, 9]]) { g.strokeStyle = c0; g.lineWidth = l0 * u; g.beginPath(); g.moveTo(p[0] - 17 * u, p[1] - 17 * u); g.lineTo(p[0] + 17 * u, p[1] + 17 * u); g.moveTo(p[0] + 17 * u, p[1] - 17 * u); g.lineTo(p[0] - 17 * u, p[1] + 17 * u); g.stroke(); } }
      const x = clamp(p[0] + (v.c.dx ?? 0) * u, w / 2 + 20 * u, W - w / 2 - 20 * u), y = p[1] + (v.c.dy ?? 58) * u;
      g.fillStyle = 'rgba(8,10,9,.95)'; g.beginPath(); g.roundRect(x - w / 2, y - 29 * u, w, 58 * u, 12 * u); g.fill(); g.lineWidth = 4 * u; g.strokeStyle = col; g.stroke(); g.fillStyle = '#fff'; g.fillText(s, x + 24 * u, y + 2 * u); const ix = x - w / 2 + 36 * u; g.lineWidth = 7 * u; g.lineCap = 'round'; g.strokeStyle = col; g.beginPath();
      if (ok) { g.moveTo(ix - 13 * u, y); g.lineTo(ix - 3 * u, y + 11 * u); g.lineTo(ix + 14 * u, y - 12 * u); } else { g.moveTo(ix - 11 * u, y - 11 * u); g.lineTo(ix + 11 * u, y + 11 * u); g.moveTo(ix + 11 * u, y - 11 * u); g.lineTo(ix - 11 * u, y + 11 * u); } g.stroke(); g.globalAlpha = 1; }
    for (const c of rotulos) { const op = suave((t - c.t0) / .25) * (1 - suave((t - c.t1) / .25)); if (op < .01) continue; g.globalAlpha = op; const cx = W * (c.x ?? .5), y = (c.y ?? 930) * u + (1 - op) * 18 * u; g.font = `800 ${(c.px ?? 58) * u}px ${FAM}`; const w = Math.max(g.measureText(c.texto).width, c.sub ? 380 * u : 0) + 70 * u, h = (c.sub ? 118 : 84) * u; g.fillStyle = 'rgba(8,9,10,.93)'; g.beginPath(); g.roundRect(cx - w / 2, y - 44 * u, w, h, 12 * u); g.fill(); g.fillStyle = c.color || '#f2c862'; g.fillRect(cx - w / 2, y - 44 * u, 9 * u, h);
      letra(c.texto, cx, y, c.px ?? 58, '#fff'); if (c.sub) letra(c.sub, cx, y + 48 * u, 30, c.color || '#f2c862', 700); g.globalAlpha = 1; }
    hud.tx.needsUpdate = true; const ac = r.autoClear; r.autoClear = false; r.setRenderTarget(null); r.render(hud.s, hud.cam); r.autoClear = ac;
  });

  return { jugador: capaJugador, reloj: capaReloj, luces_mundo: capaLucesMundo, hechizo: capaHechizo, vision: capaVision, camara_viva: capaCamaraViva, rotulo: capaRotulo, etiqueta: capaEtiqueta };
}
