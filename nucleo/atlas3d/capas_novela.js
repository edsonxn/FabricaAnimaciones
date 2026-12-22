// KIT ATLAS 3D · CAPAS DE NOVELA [Ajolote 21-dic-2026]. Módulo opcional: E.modulos = ['/nucleo/atlas3d/capas_novela.js'].
// Escenas ACTUADAS con los modelos del juego sobre una capa `mundo`. Nada cambia en una toma que no lo pida.
// Documentación: docs/atlas3d_capas.md § «Capas de novela» · ejemplo: videos/_kit_atlas3d/ajolote/2026-12-21_novela_lore/toma.py
//   actor         personaje sin aros ni HUD: camina sin patinar, actúa, gira la cabeza hacia quien habla y mueve la quijada con el
//                 volumen real de su voz (la apertura sale de la animación EmoteTalk del propio modelo)
//   planos        la cámara como en cine: cada plano se define por QUIÉN sale y frente a quién (primer plano, sobre el hombro, dos),
//                 con corte seco, empuje lento, luz de clave y contraluz propias, y aviso si un muro tapa al actor
//   sombra_viva   lámpara que proyecta en la pared la silueta animada de otros modelos (la sombra que no es de quien la hace)
//   chispazo      choque de armas entre dos actores: chispas, destello y sacudida de cámara
//   motas         polvo o brasas flotando alrededor de los actores
// Los cortes van en MEDIO cuadro ((n - .5) / fps): la capa `pro` abre el obturador alrededor del cuadro y mezclaría dos planos.
export function registrar(api) {
  const { THREE, GLTFLoader, SkeletonUtils, MAPA, claves, rnd, suave, clamp, actualizables, posCamara, scene } = api;
  const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Q4 = () => new THREE.Quaternion(), GR = Math.PI / 180;
  const A = {}, golpes = [], yd = () => api.E._mundoYG ? api.E._mundoYG(1) - api.E._mundoYG(0) : 1;
  const punto = (u, v, yg) => V3((u - .5) * MAPA, api.E._mundoYG ? api.E._mundoYG(yg) : yg, (v - .5) * api.D);
  const lineal = (k, t, i) => { if (t <= k[0][0]) return k[0][i]; for (let n = 0; n < k.length - 1; n++) if (t <= k[n + 1][0]) { const f = (t - k[n][0]) / Math.max(k[n + 1][0] - k[n][0], 1e-6); return k[n][i] + (k[n + 1][i] - k[n][i]) * f; } return k[k.length - 1][i]; };

  // ---------------------------------------------------------------------------------------------------- piso y paredes reales
  let muros = null; const rc = new THREE.Raycaster(), pisoC = new Map();
  const mallas = () => { if (muros) return muros; muros = []; api.E._mundoObj?.updateMatrixWorld(true); api.E._mundoObj?.traverse(o => { if (o.isMesh && o.visible) muros.push(o); }); return muros; };
  function piso(x, z, y0) { const q = .03, k = `${Math.round(x / q)},${Math.round(z / q)},${y0.toFixed(1)}`; if (pisoC.has(k)) return pisoC.get(k);
    rc.set(V3(x, y0 + 1.6 * yd(), z), V3(0, -1, 0)); rc.near = 0; rc.far = 12 * yd(); const h = rc.intersectObjects(mallas(), false)[0], y = h ? h.point.y : y0; pisoC.set(k, y); return y; }

  const cache = {}, carga = u => cache[u] ||= new GLTFLoader().loadAsync(u);
  const anim = (g, n) => g.animations.find(a => a.name.toLowerCase().startsWith(String(n).toLowerCase() + ' ')) || g.animations.find(a => a.name.toLowerCase() === String(n).toLowerCase());
  const lienzo = (w, h, f) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; f(cv.getContext('2d'), w, h); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const brillo = lienzo(128, 128, g => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); [[0, 1], [.16, .75], [.42, .22], [.75, .04], [1, 0]].forEach(([p, a]) => r.addColorStop(p, `rgba(255,255,255,${a})`)); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
  const mancha = lienzo(128, 128, g => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); [[0, 1], [.3, .78], [.6, .3], [.85, .06], [1, 0]].forEach(([p, a]) => r.addColorStop(p, `rgba(255,255,255,${a})`)); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
  const sprite = (color, extra = {}) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: brillo, color, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, ...extra })); s.visible = false; s.renderOrder = 9; scene.add(s); return s; };

  // --------------------------------------------------------------------------------------------------------------- ACTOR
  // c: id, gltf, altoYd (2.1), yg (altura aproximada del piso en el GLB),
  //    tramos [{ de, u, v | camina [[t, u, v], …], mira (id | [u, v] | grados), reposo ('Stand'), andar ('Walk'), zancada (yd por vuelta), oculto }]
  //      → el tramo activo es el último con de ≤ t; de uno a otro el actor SALTA (cambio de plano)
  //    acciones [[t, 'EmoteTalk', velocidad, bucle_s, desde_s], …] (se funden solas), ve [[t, id | [u, v, yg] | { hacia: id, gira: °, baja: ° } | null], …] (la cabeza; `gira` + = de +z hacia +x),
  //    boca { fps, de, v: [0-1 por cuadro] } y habla (1 = lo que abre EmoteTalk), prestado [{ gltf, nodos }] (armas u hombreras de otro GLB),
  //    oculta (regex de mallas), ropa { sat, luz, tinte }, sueltaArma (t en que se queda sin arma), ojos { color, op [[t, 0-1], …] } (ojos encendidos)
  async function capaActor(c) {
    const g = await carga(c.gltf), obj = SkeletonUtils.clone(g.scene), Y = yd();
    for (const p of c.prestado || []) { const o = await carga(p.gltf), re = new RegExp(p.nodos), van = []; o.scene.traverse(n => { if (n.isMesh && re.test(n.name)) van.push(n); }); for (const n of van) obj.add(n.clone()); }
    api.colgarAdjuntos(obj, c);
    const tapa = new RegExp(c.oculta ? `EyeGlow|${c.oculta}` : 'EyeGlow', 'i'), R = c.ropa || {}, tinte = new THREE.Color(R.tinte || '#ffffff').multiplyScalar(R.luz ?? 1);
    obj.updateMatrixWorld(true);
    const caja = new THREE.Box3(); obj.traverse(o => { if (o.isSkinnedMesh && !tapa.test(o.name)) caja.union(new THREE.Box3().setFromObject(o)); });
    const alto = (c.altoYd || 2.1) * Y, esc = alto / Math.max(caja.max.y, .01);
    obj.traverse(o => { if (!o.isMesh) return; if (tapa.test(o.name)) { o.visible = false; return; }
      o.castShadow = o.receiveShadow = true; o.frustumCulled = false;
      const viste = m0 => { const m = m0.clone(); if (m.map) { m.map.colorSpace = THREE.SRGBColorSpace; m.map.anisotropy = 16; } m.metalness = Math.min(m.metalness ?? 0, .1); m.roughness = Math.max(m.roughness ?? .8, .6); m.color?.multiply(tinte);
        if (R.sat != null) { const u = { value: R.sat }; m.onBeforeCompile = sh => { sh.uniforms.uNSat = u; sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uNSat;').replace('#include <map_fragment>', '#include <map_fragment>\n diffuseColor.rgb = mix(vec3(dot(diffuseColor.rgb, vec3(.3, .59, .11))), diffuseColor.rgb, uNSat);'); }; m.customProgramCacheKey = () => 'novela-sat'; }
        return m; };
      o.material = Array.isArray(o.material) ? o.material.map(viste) : viste(o.material); });
    const hueso = {}; obj.traverse(o => { if (/^bone_/.test(o.name)) hueso[o.name.slice(5)] = o; });
    const cab = hueso.Head, cuello = hueso.EXP_C1_Neck2 || hueso.EXP_C1_Neck1, quij = hueso.Jaw;
    // el frente del modelo es +X en reposo: guardar hacia dónde mira la cabeza en su propio sistema
    const frenteLocal = cab ? V3(1, 0, 0).applyQuaternion(cab.getWorldQuaternion(Q4()).invert()) : null;
    // quijada: cerrada = su pose de reposo; abierta = la más abierta de EmoteTalk en ESTE modelo
    let qCierra = null, qAbre = null;
    if (quij) { qCierra = quij.quaternion.clone(); let mx = 0; for (const n of ['EmoteTalk', 'EmoteTalkExclamation', 'BattleRoar']) { const cl = anim(g, n), tr = cl?.tracks.find(x => x.name === quij.name + '.quaternion'); if (!tr) continue;
        for (let i = 0; i < tr.values.length; i += 4) { const q = new THREE.Quaternion(tr.values[i], tr.values[i + 1], tr.values[i + 2], tr.values[i + 3]), a = q.angleTo(qCierra); if (a > mx) { mx = a; qAbre = q; } } if (mx > .08) break; }
      console.log(`[mundo] actor ${c.id}: quijada abre ${(mx / GR).toFixed(1)}°, alto del modelo ${caja.max.y.toFixed(2)}, cabeza ${cab ? 'sí' : 'NO'}`); }
    // párpados: la pose de reposo del GLB los trae CERRADOS (q0) y las animaciones de hablar los entornan; aquí van abiertos (q1 = lo más
    // abierto de Stand) y parpadea a su ritmo
    const parp = c.parpadeo === false ? [] : Object.keys(hueso).filter(n => /EyeLid\d$/.test(n)).map(n => { const h = hueso[n], d = { h, q0: h.quaternion.clone(), p0: h.position.clone(), q1: h.quaternion.clone(), p1: h.position.clone() }; let mq = .02, mp = 1e-5;
      for (const a of ['Stand']) { const cl = anim(g, a); for (const tr of cl?.tracks || []) { if (tr.name === h.name + '.quaternion') for (let i = 0; i < tr.values.length; i += 4) { const q = new THREE.Quaternion().fromArray(tr.values, i), x = q.angleTo(d.q0); if (x > mq) { mq = x; d.q1.copy(q); } } if (tr.name === h.name + '.position') for (let i = 0; i < tr.values.length; i += 3) { const q = V3().fromArray(tr.values, i), x = q.distanceTo(d.p0); if (x > mp) { mp = x; d.p1.copy(q); } } } } return d; });
    const armas = []; if (c.sueltaArma != null) obj.traverse(o => { if (o.isMesh && /Main-hand|Off-hand/.test(o.name)) armas.push(o); });
    const raiz = new THREE.Group(); raiz.add(obj); obj.scale.setScalar(esc); scene.add(raiz);

    // tramos: recorrido y distancia tabulados a 120 Hz
    const mixer = new THREE.AnimationMixer(obj), accion = n => { const cl = anim(g, n); if (!cl) { console.warn(`[actor] ${c.id} no tiene la animación ${n}`); return null; } const a = mixer.clipAction(cl.clone()); a.play(); a.setEffectiveWeight(0); return { a, d: Math.max(cl.duration, .05) }; };
    const y0 = api.E._mundoYG ? api.E._mundoYG(c.yg ?? 0) : 0;
    const T = (c.tramos || [{ de: -1e9, u: c.u, v: c.v, mira: c.mira }]).map(s => { const k = s.camina || [[s.de, s.u, s.v]], a = k[0][0], b = k[k.length - 1][0], N = Math.max(2, Math.ceil((b - a) * 120) + 1), X = [], Z = [], S = [0];
      for (let i = 0; i < N; i++) { const t = a + (b - a) * i / (N - 1); X.push((lineal(k, t, 1) - .5) * MAPA); Z.push((lineal(k, t, 2) - .5) * api.D); }
      for (let p = 0; p < 14; p++) for (let i = 1; i < N - 1; i++) { const h = Math.min(8, i, N - 1 - i); X[i] = (X[i - h] + X[i] * 2 + X[i + h]) / 4; Z[i] = (Z[i - h] + Z[i] * 2 + Z[i + h]) / 4; }
      for (let i = 1; i < N; i++) S.push(S[i - 1] + Math.hypot(X[i] - X[i - 1], Z[i] - Z[i - 1]) / Y);
      const en = (F, t) => { const f = clamp((t - a) / Math.max(b - a, 1e-6)) * (N - 1), i = Math.min(N - 2, Math.floor(f)); return F[i] + (F[i + 1] - F[i]) * (f - i); };
      return { s, en, X, Z, S, vel: t => (en(S, t + .05) - en(S, t - .05)) / .1, rep: accion(s.reposo || 'Stand'), and: s.camina ? accion(s.andar || 'Walk') : null }; });
    const tramo = t => { let r = T[0]; for (const x of T) if (t >= x.s.de) r = x; return r; };
    const pos = (t, x = tramo(t)) => { const a = x.en(x.X, t), b = x.en(x.Z, t); return V3(a, x.s.yg != null ? piso(a, b, api.E._mundoYG(x.s.yg)) : piso(a, b, y0), b); };
    const rumboEn = (t, x) => { let dx = 0, dz = 0; const m = x.s.mira;
      if (x.vel(t) > .35) { dx = x.en(x.X, t + .05) - x.en(x.X, t - .05); dz = x.en(x.Z, t + .05) - x.en(x.Z, t - .05); }
      else if (typeof m === 'number') { dx = Math.cos(m * GR); dz = -Math.sin(m * GR); }
      else { const p = Array.isArray(m) ? V3((m[0] - .5) * MAPA, 0, (m[1] - .5) * api.D) : A[m]?.pos(t); if (p) { dx = p.x - x.en(x.X, t); dz = p.z - x.en(x.Z, t); } else dx = 1; }
      const l = Math.hypot(dx, dz) || 1; return [dx / l, dz / l]; };
    const rumbo = t => { const x = tramo(t); let a = 0, b = 0; for (let i = 0; i < 7; i++) { const [p, q] = rumboEn(t - .2 + i * .066, x); a += p; b += q; } return Math.atan2(-b, a); };
    const accs = (c.acciones || []).map(([t, n, vel = 1, bucle = 0, desde = 0]) => ({ t, vel, bucle, desde, ...accion(n) })).filter(x => x.a);
    const yo = A[c.id] = { c, alto, pos, rumbo, raiz, cab, frente: t => { const r = rumbo(t); return V3(Math.cos(r), 0, -Math.sin(r)); }, cara: t => pos(t).add(V3(0, alto * .9, 0)), visible: t => !tramo(t).s.oculto };
    const mirada = t => { const k = c.ve || []; let d = null; for (const [tt, a] of k) if (t >= tt) d = a; if (d?.hacia) { const o = pos(t).add(V3(0, alto * .9, 0)), v = A[d.hacia].cara(t).sub(o), l = Math.hypot(v.x, v.z); v.applyAxisAngle(V3(0, 1, 0), (d.gira || 0) * GR); v.y -= l * Math.tan((d.baja || 0) * GR); return o.add(v); }
      return d == null ? null : Array.isArray(d) ? punto(...d) : A[d] ? A[d].cara(t) : null; };
    const brillan = c.ojos ? ['EXP_L1_Eye1', 'EXP_R1_Eye1'].map(n => hueso[n]).filter(Boolean).map(h => [h, sprite(c.ojos.color || '#ff7a1c'), sprite('#ffe2a8')]) : [];
    // sombra de contacto: una mancha bajo el cuerpo y una bajo cada pie (el sol no llega a los interiores ni a los patios en sombra)
    const manchas = c.contacto === 0 ? [] : [['EXP_C1_Pelvis1', .62, .5], ['FootL', .24, .62], ['FootR', .24, .62]].filter(([n]) => hueso[n]).map(([n, r, o]) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: mancha, color: '#000000', transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 })); m.rotation.x = -Math.PI / 2; m.renderOrder = 1; scene.add(m); return { h: hueso[n], r: r * alto, o: o * (c.contacto ?? 1), m }; });
    const qh = Q4(), qp = Q4(), qd = Q4(), f0 = V3(), f1 = V3(), ph = V3(), fase = Object.keys(A).length * .37;
    actualizables.push(t => {
      const x = tramo(t), vis = yo.visible(t); raiz.visible = vis; for (const [, a, b] of brillan) a.visible = b.visible = false; for (const q of manchas) q.m.visible = vis; if (!vis) return;
      raiz.position.copy(pos(t, x)); raiz.rotation.y = rumbo(t);
      for (const q of T) { q.rep?.a.setEffectiveWeight(0); q.and?.a.setEffectiveWeight(0); }
      let wA = 0; for (let i = accs.length - 1; i >= 0; i--) { const q = accs[i], e = (t - q.t) * q.vel, d = q.bucle || q.d - q.desde, w = e > 0 && e < d ? Math.min(suave(e / .16), suave((d - e) / .24)) : 0; q.w = w * (1 - wA); wA += q.w; q.a.time = clamp(q.bucle ? (e + q.desde) % q.d : e + q.desde, 0, q.d - .001); q.a.setEffectiveWeight(q.w); }
      const w = x.and ? suave((x.vel(t) - .2) / .9) : 0;
      if (x.rep) { x.rep.a.setEffectiveWeight((1 - w) * (1 - wA)); x.rep.a.time = ((t + 50) / x.rep.d + fase) % 1 * x.rep.d; }
      if (x.and) { x.and.a.setEffectiveWeight(w * (1 - wA)); x.and.a.time = (x.en(x.S, t) / (x.s.zancada || 2.35) + 50) % 1 * x.and.d; }
      mixer.update(0); raiz.updateMatrixWorld(true);
      // la cabeza busca al interlocutor (cuello 35 %, cabeza el resto; nunca más de 62° de giro)
      if (cab && c.ve) { const b = V3(); let n = 0; for (let i = 0; i < 6; i++) { const m = mirada(t - .3 + i * .06); if (m) { b.add(m); n++; } }
        if (n) { b.multiplyScalar(1 / n); for (const [h, k] of [[cuello, .35], [cab, 1]]) { if (!h) continue;
            cab.getWorldPosition(ph); f0.copy(frenteLocal).applyQuaternion(cab.getWorldQuaternion(qh)); f1.copy(b).sub(ph).normalize(); qd.setFromUnitVectors(f0, f1);
            const an = 2 * Math.acos(clamp(Math.abs(qd.w), 0, 1)), peso = (n / 6) * k * Math.min(1, 62 * GR / Math.max(an, 1e-4)) * clamp((150 * GR - an) / (40 * GR)); qd.slerp(Q4(), 1 - peso);
            h.getWorldQuaternion(qh); h.parent.getWorldQuaternion(qp); h.quaternion.copy(qp.invert().multiply(qd).multiply(qh)); h.updateMatrixWorld(true); } } }
      if (parp.length) { const e = (t + fase * 5.1) % 3.1, k = c.ojosCerrados ? claves(c.ojosCerrados, t, 0) : Math.max(0, 1 - Math.abs(e - .1) / .09); for (const p of parp) { p.h.quaternion.copy(p.q1).slerp(p.q0, k); p.h.position.copy(p.p1).lerp(p.p0, k); p.h.updateMatrixWorld(true); } }
      for (const q of manchas) { q.h.getWorldPosition(ph); const y = raiz.position.y, k = clamp(1 - (ph.y - y) / (alto * .75)); q.m.position.set(ph.x, y + .012 * Y, ph.z); q.m.scale.setScalar(q.r * (1.25 - .25 * k)); q.m.material.opacity = q.o * (.35 + .65 * k); }
      for (const o of armas) o.visible = t < c.sueltaArma;
      // la boca sigue a la voz
      if (quij && qAbre) { const B = c.boca; let v = 0; if (B) { const f = (t - (B.de || 0)) * B.fps, i = Math.floor(f); v = (B.v[i] ?? 0) + ((B.v[i + 1] ?? 0) - (B.v[i] ?? 0)) * (f - i); } quij.quaternion.copy(qCierra).slerp(qAbre, clamp(v, 0, 1) * (c.habla ?? 1)); quij.updateMatrixWorld(true); }
      if (brillan.length) { const k = claves(c.ojos.op, t, 0) * (1 + .08 * Math.sin(t * 17)); const ce = V3(); for (const [h] of brillan) ce.addScaledVector(h.getWorldPosition(ph), 1 / brillan.length); if (k > .01) for (const [h, a, b] of brillan) { h.getWorldPosition(ph); ph.addScaledVector(V3().copy(ph).sub(ce), .1); const cam = V3().copy(api.camera.position).sub(ph).normalize(); if (cab) ph.addScaledVector(f0.copy(frenteLocal).applyQuaternion(cab.getWorldQuaternion(qh)), alto * .006); ph.addScaledVector(cam, alto * .008); for (const [s, r, o] of [[a, .034, .75], [b, .012, 1]]) { s.visible = true; s.position.copy(ph); s.scale.setScalar(alto * r * (.6 + .4 * k)); s.material.opacity = o * k; } } }
    });
  }

  // -------------------------------------------------------------------------------------------------------------- PLANOS
  // c: lista [{ de, a (id que se ve), b (id frente a él; sin b usa su propio frente), lejos (yd de la cámara a su cara), ang (° desde el eje a→b:
  //    0 = con los ojos de b, 20 = sobre su hombro, 90 = perfil o plano de dos), alto (yd sobre la cara), h (fracción del alto a la que
  //    apunta, .88), medio (0 = a, .5 = entre los dos), lado (yd: corre el cuadro), fov (35), sigue (la cámara acompaña), mano (yd de pulso),
  //    hasta { cualquier número de arriba } (empuje lento durante el plano), hastaT, luz { clave, contra } }]  ·  { libre: { u, v, yg, dist, incl, giro } }
  //    luz: { clave: { color, int, ang, alto }, contra: {…} } ángulos desde la cámara; `luz` de la capa = la de todos
  function capaPlanos(c) {
    const L = c.lista, Y = yd(), sombrea = s => { s.castShadow = true; s.shadow.mapSize.set(2048, 2048); s.shadow.camera.near = .5 * Y; s.shadow.camera.far = 16 * Y; s.shadow.bias = -.0006; s.shadow.normalBias = .01 * Y; s.shadow.radius = 5; }, foco = () => { const s = new THREE.SpotLight('#ffffff', 0, 0, .5, .8, 0); scene.add(s, s.target); return s; }, clave = foco(), contra = foco(), avisado = new Set();
    if (c.luz?.clave && c.sombraClave !== false) sombrea(clave);
    const activo = t => { let i = 0; L.forEach((p, n) => { if (t >= p.de) i = n; }); return i; };
    const ojo = (p, t) => { const fin = p.hastaT ?? L[L.indexOf(p) + 1]?.de ?? p.de + 5, s = clamp((t - p.de) / (fin - p.de)), k = p.suave ? suave(s) : s, N = (n, d) => { const v = p[n] ?? d; return v + ((p.hasta?.[n] ?? v) - v) * k; }, te = p.sigue ? t : p.en ?? p.de + .001;
      const a = A[p.a], b = p.b ? A[p.b] : null, pa = a.pos(te), pb = b?.pos(te), eje = b ? pb.clone().sub(pa).setY(0).normalize() : a.frente(te), m = N('medio', 0);
      const mira = pa.clone(); if (pb && m) mira.lerp(pb, m); mira.y += a.alto * N('h', .88);
      const an = N('ang', 30) * GR, dir = eje.clone().applyAxisAngle(V3(0, 1, 0), an), der = V3(dir.z, 0, -dir.x);
      const cam = mira.clone().addScaledVector(dir, N('lejos', 2) * Y); cam.y += N('alto', 0) * Y; const co = der.multiplyScalar(N('lado', 0) * Y); cam.add(co); mira.add(co);
      return { cam, mira, fov: N('fov', 35), a, te }; };
    actualizables.push(t => {
      const i = activo(t), p = L[i]; api.E._plano = i;
      if (p.libre) { const s = clamp((t - p.de) / ((L[i + 1]?.de ?? p.de + 5) - p.de)), q = {}, h = p.hasta || {}; for (const n in p.libre) q[n] = p.libre[n] + ((h[n] ?? p.libre[n]) - p.libre[n]) * s; if (q.yg != null) { q.y = api.E._mundoYG(q.yg); delete q.yg; } q.t = 0; q.dist *= Y; api.E.camara = [q]; }
      else { const o = ojo(p, t), d = o.cam.clone().sub(o.mira), l = d.length(); api.E.camara = [{ t: 0, u: o.mira.x / MAPA + .5, v: o.mira.z / api.D + .5, y: o.mira.y, dist: l, incl: Math.asin(d.y / l) / GR, giro: Math.atan2(d.x, d.z) / GR, fov: o.fov }];
        if (!avisado.has(i)) { avisado.add(i); rc.set(o.mira, d.clone().normalize()); rc.near = .3 * Y; rc.far = l; const m = rc.intersectObjects(mallas(), false)[0]; if (m) console.warn(`[planos] plano ${i} (t=${p.de.toFixed(2)}): «${m.object.name}» tapa a ${p.a} a ${(m.distance / Y).toFixed(1)} yd de ${(l / Y).toFixed(1)}`); } }
      const z = { ...(c.luz || {}), ...(p.luz || {}) }, q = api.E.camara[0], ob = p.a ? A[p.a].pos(t).add(V3(0, A[p.a].alto * .8, 0)) : V3((q.u - .5) * MAPA, q.y, (q.v - .5) * api.D), rg = (q.giro || 0) * GR;
      for (const [s, l, an0, al0] of [[clave, z.clave, 48, 1.6], [contra, z.contra, 205, 2.4]]) { s.intensity = l ? l.int ?? 1 : 0; if (!l) continue; const an = rg + (l.ang ?? an0) * GR; s.color.set(l.color || '#ffd9a8'); s.position.copy(ob).add(V3(Math.sin(an) * 5 * Y, (l.alto ?? al0) * Y, Math.cos(an) * 5 * Y)); s.target.position.copy(ob); s.angle = (l.abre ?? 24) * GR; s.updateMatrixWorld(); s.target.updateMatrixWorld(); }
    });
    posCamara.push(t => { const p = L[activo(t)], k = api.camera, d = api.distFoco, h = (p.mano ?? c.mano ?? .006) * d, n = (a, s) => Math.sin(t * a + s) * .6 + Math.sin(t * a * 2.13 + s * 2.7) * .4; let s = 0;
      for (const g of golpes) { const e = t - g.t; if (e >= 0 && e < .45) s += g.fuerza * Math.exp(-e * 10) * .10 * Y; }
      const x = n(1.1, 1) * h + Math.sin(t * 71) * s, y = n(1.5, 4) * h + Math.sin(t * 83 + 2) * s; k.updateMatrixWorld(); const ex = V3().setFromMatrixColumn(k.matrixWorld, 0), ey = V3().setFromMatrixColumn(k.matrixWorld, 1);
      k.position.addScaledVector(ex, x).addScaledVector(ey, y); k.rotateZ(Math.sin(t * 59) * s / Y * .10); k.updateMatrixWorld(); });
  }

  // ------------------------------------------------------------------------------------------------------------ CHISPAZO
  // c: t, entre [id, id], h (fracción del alto, .62), color, fuerza (1), sinChispas (solo sacude)
  function capaChispazo(c) {
    const f = c.fuerza ?? 1, Y = yd(); golpes.push({ t: c.t, fuerza: f }); if (c.sinChispas) return;
    const r = rnd(Math.round(c.t * 997)), n = Math.round(30 * f), s = Array.from({ length: n }, () => ({ s: sprite(c.color || '#ffb45a'), v: V3(r() - .5, r() * .9 - .1, r() - .5).normalize().multiplyScalar((2 + 5 * r()) * Y), d: .22 + .35 * r(), k: .03 + .05 * r() }));
    const des = sprite('#ffe9c4'), luz = new THREE.PointLight(c.color || '#ffb45a', 0, 9 * Y, 1.2); scene.add(luz); let o = null;
    actualizables.push(t => { const e = t - c.t; if (e < 0 || e > .7) { if (luz.intensity) { luz.intensity = 0; des.visible = false; for (const x of s) x.s.visible = false; } return; }
      o ||= A[c.entre[0]].pos(c.t).lerp(A[c.entre[1]].pos(c.t), .5).add(V3(0, A[c.entre[0]].alto * (c.h ?? .62), 0));
      des.visible = e < .12; des.position.copy(o); des.scale.setScalar(.95 * f * Y * (1 - e / .14)); luz.position.copy(o); luz.intensity = 5 * f * Math.exp(-e * 16);
      for (const x of s) { const k = e / x.d; x.s.visible = k < 1; if (k >= 1) continue; x.s.position.copy(o).addScaledVector(x.v, e * (1 - .35 * k)).add(V3(0, -4.5 * e * e * Y, 0)); x.s.scale.setScalar(x.k * Y * (1 - .6 * k)); x.s.material.opacity = 1 - k * k; } });
  }

  // --------------------------------------------------------------------------------------------------------------- MOTAS
  // c: u, v, yg, radio (yd, 5), alto (yd, 3), n (50), color, tam (yd, .03), sube (yd/s, .05), t0, t1
  function capaMotas(c) {
    const Y = yd(), o = punto(c.u, c.v, c.yg), r = rnd(c.semilla || 7), R = (c.radio || 5) * Y, H = (c.alto || 3) * Y;
    const m = Array.from({ length: c.n || 50 }, () => ({ s: sprite(c.color || '#ffd9a0'), x: (r() * 2 - 1) * R, z: (r() * 2 - 1) * R, y: r() * H, a: r() * 6.28, k: .5 + r() }));
    actualizables.push(t => { const v = t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9); for (const q of m) { q.s.visible = v; if (!v) continue; const y = (q.y + t * (c.sube ?? .05) * Y * q.k) % H; q.s.position.set(o.x + q.x + Math.sin(t * .5 * q.k + q.a) * .25 * Y, o.y + y, o.z + q.z + Math.cos(t * .4 * q.k + q.a) * .25 * Y); q.s.scale.setScalar((c.tam || .03) * Y * q.k); q.s.material.opacity = (c.op ?? .5) * Math.sin(Math.PI * y / H) * (.6 + .4 * Math.sin(t * 2.2 * q.k + q.a)); } });
  }

  // --------------------------------------------------------------------------------------------------------- SOMBRA VIVA
  // Lámpara cuyo haz lleva pintada la silueta animada de uno o más modelos: cae sobre la pared REAL (columnas, relieve y todo).
  // c: luz [u, v, yg], hacia [u, v, yg], abre (° del haz, 60), color, int [[t, n], …], difumina (0-1, .35), negro (0-1, .04),
  //    figuras [{ gltf, anim, vel, desde, giro (° hacia la lámpara), alto [[t, fracción del haz], …], x, y (centro, -1 a 1), op [[t, 0-1], …] }]
  async function capaSombraViva(c) {
    const Y = yd(), N = 1024, rtA = new THREE.WebGLRenderTarget(N, N, { samples: 4 }), rtB = new THREE.WebGLRenderTarget(N, N), esc2 = new THREE.Scene(), cam2 = new THREE.OrthographicCamera(-1, 1, 1, -1, -20, 20); esc2.background = new THREE.Color(1, 1, 1);
    const l = new THREE.SpotLight(c.color || '#ff9a4a', 0, 0, (c.abre || 60) / 2 * GR, .55, 0); l.position.copy(punto(...c.luz)); l.target.position.copy(punto(...c.hacia)); l.map = rtB.texture; l.shadow.camera.near = .1 * Y; l.shadow.camera.far = 90 * Y; scene.add(l, l.target); l.updateMatrixWorld(); l.target.updateMatrixWorld();
    const mat = new THREE.ShaderMaterial({ uniforms: { t: { value: rtA.texture }, r: { value: (c.difumina ?? .35) * .045 } }, vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }',
      fragmentShader: 'varying vec2 vUv; uniform sampler2D t; uniform float r; void main() { vec3 a = vec3(0.); for (int i = 0; i < 48; i++) { float f = float(i), q = sqrt((f + .5) / 48.) * r * (1.15 - .6 * vUv.y); a += texture2D(t, vUv + vec2(cos(f * 2.39996), sin(f * 2.39996)) * q).rgb; } gl_FragColor = vec4(a / 48., 1.); }' });
    const esc3 = new THREE.Scene(); esc3.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat));
    const F = []; for (const f of c.figuras) { const g = await carga(f.gltf), o = SkeletonUtils.clone(g.scene), m = new THREE.MeshBasicMaterial({ color: '#000000', side: THREE.DoubleSide, toneMapped: false }), sal = new RegExp(f.oculta || 'EyeGlow', 'i');
      o.traverse(n => { if (n.isMesh) { n.material = m; n.frustumCulled = false; if (sal.test(n.name)) n.visible = false; } });
      const mx = new THREE.AnimationMixer(o), cl = anim(g, f.anim), a = mx.clipAction(cl); a.play(); a.time = 0; mx.update(0); const gr = new THREE.Group(), gi = new THREE.Group(); gi.rotation.y = -90 * GR + (f.giro || 0) * GR; gi.add(o); gr.add(gi); esc2.add(gr); gr.updateMatrixWorld(true);
      const b = new THREE.Box3(), v = V3(); gr.traverse(n => { if (!n.isSkinnedMesh || !n.visible) return; const P = n.geometry.attributes.position, I = n.geometry.index, tot = I ? I.count : P.count, paso = Math.max(1, Math.floor(tot / 1500)); for (let i = 0; i < tot; i += paso) { const j = I ? I.getX(i) : i; n.getVertexPosition(j, v); b.expandByPoint(v.applyMatrix4(n.matrixWorld)); } });
      const s = b.getSize(V3()), ce = b.getCenter(V3()); gi.position.sub(ce); F.push({ f, gr, m, mx, a, d: cl.duration, k: 1 / s.y }); console.log(`[mundo] sombra_viva ${f.gltf.split('/').pop()}: ${s.x.toFixed(1)} × ${s.y.toFixed(1)}`); }
    let ult = null;
    actualizables.push(t => { l.intensity = claves(c.int, t, 1); if (l.intensity < .001 || t === ult) return; ult = t;
      for (const x of F) { const op = claves(x.f.op, t, 1); x.gr.visible = op > .004; const g = 1 - op * (1 - (c.negro ?? .04)); x.m.color.setRGB(g, g, g, THREE.LinearSRGBColorSpace); x.a.time = (t * (x.f.vel ?? 1) + (x.f.desde || 0) + 50 * x.d) % x.d; x.mx.update(0); x.gr.scale.setScalar(x.k * 2 * claves(x.f.alto, t, 1)); x.gr.position.set(claves(x.f.x, t, 0), claves(x.f.y, t, 0), 0); }
      const r = api.renderer, ant = r.getRenderTarget(), so = r.shadowMap.autoUpdate; r.shadowMap.autoUpdate = false; r.setRenderTarget(rtA); r.clear(); r.render(esc2, cam2); r.setRenderTarget(rtB); r.render(esc3, cam2); r.setRenderTarget(ant); r.shadowMap.autoUpdate = so; });
  }

  // ---------------------------------------------------------------------------------------------------------------- LLANO
  // Plano enorme bajo un escenario recortado (foso, agua, campo): tapa el vacío. c: yg, color, brillo (0-1), ondas (yd por azulejo; con ondas = agua que corre)
  function capaLlano(c) {
    const Y = yd(), L = 1600, mt = new THREE.MeshStandardMaterial({ color: c.color || '#31505c', roughness: 1 - (c.brillo ?? .4), metalness: 0 }); let tx = null;
    if (c.ondas) { const N = 512, r = rnd(11), W = Array.from({ length: 26 }, () => { const a = (r() - .5) * 1.5, k = 2 + Math.floor(r() * 13); return [Math.round(Math.cos(a) * k), Math.round(Math.sin(a) * k), r() * 6.28, 1 / Math.sqrt(k)]; });
      tx = lienzo(N, N, g => { const d = g.createImageData(N, N); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { let h = 0; for (const [a, b, f, m] of W) h += Math.sin((a * x + b * y) / N * 6.28318 + f) * m; const v = .74 + .05 * h + .55 * Math.pow(clamp(h / 5), 2.2), i = (y * N + x) * 4; d.data[i] = Math.min(255, 205 * v); d.data[i + 1] = Math.min(255, 228 * v); d.data[i + 2] = Math.min(255, 240 * v); d.data[i + 3] = 255; } g.putImageData(d, 0, 0); });
      tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.setScalar(L / c.ondas); tx.anisotropy = 16; mt.map = tx; }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), mt); m.rotation.x = -Math.PI / 2; m.scale.setScalar(L * Y); m.position.set(0, api.E._mundoYG(c.yg), 0); m.frustumCulled = false; m.receiveShadow = true; scene.add(m);
    if (tx) actualizables.push(t => tx.offset.set((t * .035) % 1, (t * .012) % 1)); }

  // Adornos en el sitio EXACTO que les da el juego. c: lista [{ gltf, u, v, yg, q [x, y, z, w] (ejes del GLB), esc }] → `Escena.adorno()` convierte los del WMO
  async function capaAdornos(c) {
    const Y = yd(); await Promise.all(c.lista.map(async p => { const o = SkeletonUtils.clone((await carga(p.gltf)).scene); o.traverse(m => { if (!m.isMesh) return; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; for (const k of [m.material].flat()) if (k.map) { k.map.colorSpace = THREE.SRGBColorSpace; k.map.anisotropy = 16; } });
      const g = new THREE.Group(); g.add(o); g.scale.setScalar(Y * (p.esc || 1)); g.quaternion.fromArray(p.q || [0, 0, 0, 1]); g.position.copy(punto(p.u, p.v, p.yg)); scene.add(g); })); }

  // Telón: tapa una puerta que da al vacío con un pasillo en penumbra. c: u, v, yg (piso), ancho y alto (yd), giro (°, 0 = se ve desde +z)
  //    con `puerta` (imagen de UNA hoja) pone una puerta doble cerrada: hoja en espejo, `v01` = [abajo, arriba] de la imagen
  async function capaTelon(c) {
    const Y = yd();
    if (c.puerta) {
      const tp = await new THREE.TextureLoader().loadAsync(c.puerta); tp.colorSpace = THREE.SRGBColorSpace; tp.wrapS = tp.wrapT = THREE.RepeatWrapping; tp.anisotropy = 8;
      const g = new THREE.Group(), mt = new THREE.MeshStandardMaterial({ map: tp, roughness: .85, metalness: 0, side: THREE.DoubleSide }), [v0, v1] = c.v01 || [-.28, 1.22];
      for (const s of [-1, 1]) { const q = new THREE.PlaneGeometry(1, 1), u = q.attributes.uv; for (let i = 0; i < 4; i++) u.setXY(i, s > 0 ? u.getX(i) : 1 - u.getX(i), v0 + (v1 - v0) * u.getY(i)); const h = new THREE.Mesh(q, mt); h.scale.set(c.ancho / 2 * Y, c.alto * Y, 1); h.position.x = s * c.ancho / 4 * Y; h.receiveShadow = true; g.add(h); }
      g.position.copy(punto(c.u, c.v, c.yg)).add(V3(0, c.alto * Y / 2, 0)); g.rotation.y = (c.giro || 0) * GR; scene.add(g); return;
    }
    const tx = lienzo(512, 512, (g, W, H) => { const a = [.36, .30, .64, .74], P = (x, y) => [x * W, y * H], cara = (p, q) => { g.fillStyle = q; g.beginPath(); p.forEach(([x, y], i) => i ? g.lineTo(...P(x, y)) : g.moveTo(...P(x, y))); g.fill(); };
      const gr = (x0, x1, c0, c1) => { const q = g.createLinearGradient(x0 * W, 0, x1 * W, 0); q.addColorStop(0, c0); q.addColorStop(1, c1); return q; };
      cara([[0, 0], [1, 0], [a[2], a[1]], [a[0], a[1]]], '#15151b'); cara([[0, 1], [1, 1], [a[2], a[3]], [a[0], a[3]]], '#2c2a2b'); cara([[0, 0], [a[0], a[1]], [a[0], a[3]], [0, 1]], gr(0, a[0], '#3a3738', '#17171c')); cara([[1, 0], [a[2], a[1]], [a[2], a[3]], [1, 1]], gr(1, a[2], '#343235', '#15151a')); cara([[a[0], a[1]], [a[2], a[1]], [a[2], a[3]], [a[0], a[3]]], '#0c0d12');
      g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = 2; for (let i = 1; i < 9; i++) { const f = i / 9, y0 = f, y1 = a[1] + (a[3] - a[1]) * f; for (const [x0, x1] of [[0, a[0]], [1, a[2]]]) { g.beginPath(); g.moveTo(...P(x0, y0)); g.lineTo(...P(x1, y1)); g.stroke(); } }
      for (const [x, y, k] of [[.13, .42, 1], [.87, .42, 1], [.29, .46, .5], [.71, .46, .5]]) { const q = g.createRadialGradient(x * W, y * H, 0, x * W, y * H, 105 * k); q.addColorStop(0, 'rgba(255,190,110,.95)'); q.addColorStop(.1, 'rgba(255,150,70,.55)'); q.addColorStop(1, 'rgba(255,120,40,0)'); g.fillStyle = q; g.fillRect(0, 0, W, H); } });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tx, side: THREE.DoubleSide })); m.scale.set(c.ancho * Y, c.alto * Y, 1); m.position.copy(punto(c.u, c.v, c.yg)).add(V3(0, c.alto * Y / 2, 0)); m.rotation.y = (c.giro || 0) * GR; scene.add(m); }

  return { llano: capaLlano, telon: capaTelon, adornos: capaAdornos, actor: capaActor, planos: capaPlanos, chispazo: capaChispazo, motas: capaMotas, sombra_viva: capaSombraViva };
}
