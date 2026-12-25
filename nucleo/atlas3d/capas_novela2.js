// ACTORES DE NOVELA 2 [Ajolote 25-dic-2026; docs/atlas3d_capas.md §15.3]. Generado por videos/novela_ermitano/cuerpo_aj.py kit desde capas_asienta_d.js.
// Opt-in por toma: E.piernas (camina hablando), E.manos + lleva[].agarra (agarre real), E.mate + materiales_novela.js como último módulo y capa.
// Copia de capas_ermitano.js con la sombra del contraluz a 16 yd (a 3 yd se cortaba a escuadra en el suelo). Solo para puesto, encuentro, batalla y tumba.
// COPIA de capas_novela.js para novela_ermitano (21-dic): + `lleva` (objetos en la mano), `vivo` (micro-movimiento de cabeza), `congela` (pose fija) y `cierra` (dedos).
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
import { creaCuerpo } from '/nucleo/atlas3d/cuerpo.js';
export function registrar(api) {
  const CU = creaCuerpo(api);
  // window.medirCabezas(t) sin dibujar: ángulos de cabeza de todos y dónde está la cámara (mide_cabezas.py)
  window.medirCabezas = t => { window.soloAnclas(t); const o = {}; for (const k in A) if (A[k].raiz.visible && A[k].cab) o[k] = { ...A[k].postura(), r: A[k].raiz.rotation.y / GR }; return { plano: api.E._plano, cam: api.E.camara[0], o }; };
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
    // forma { hueso: [x frente, y arriba, z lado] }: ensancha o estrecha un hueso sin deformar lo que cuelga de él
    const fm = {}; for (const [n, e] of Object.entries(c.forma || {})) { if (!hueso[n]) { console.warn(`[actor] ${c.id} sin hueso ${n}`); continue; } (fm[n] ||= [1, 1, 1]).forEach((x, i, a) => a[i] = x * e[i]); if (!c.heredan) for (const h of hueso[n].children) { const m = /^bone_(.+)/.exec(h.name)?.[1]; if (m) (fm[m] ||= [1, 1, 1]).forEach((x, i, a) => a[i] = x / e[i]); } }
    for (const n in fm) hueso[n].scale.set(...fm[n]);
    const dobla = c.joroba ? ['EXP_C1_Spine2', 'Chest'].map(n => hueso[n]).filter(Boolean) : [], qj = Q4(), pecho = c.respira ? hueso[c.respira.hueso || 'Chest'] || hueso.SpineUp : null, pecho0 = pecho?.scale.clone();
    const cab = hueso.Head, cuello = hueso.EXP_C1_Neck2 || hueso.EXP_C1_Neck1, quij = hueso.Jaw;
    // el frente del modelo es +X en reposo: guardar hacia dónde mira la cabeza en su propio sistema
    const frenteLocal = cab ? V3(1, 0, 0).applyQuaternion(cab.getWorldQuaternion(Q4()).invert()) : null, cab0 = cab ? cab.getWorldQuaternion(Q4()) : null, torax = hueso.Chest || hueso.EXP_C1_Spine2 || hueso.SpineUp || hueso.SpineLow, torax0 = torax ? torax.getWorldQuaternion(Q4()) : null;
    const arribaLocal = cab ? V3(0, 1, 0).applyQuaternion(cab0.clone().invert()) : null, ejeLocal = (h0, v) => v.applyQuaternion(h0.clone().invert());
    // postura real de la cabeza respecto al cuerpo, en grados: giro (+ derecha), alza (+ arriba), ladeo; pecho = inclinación del tórax; erguido = 1 de pie, 0 acostado
    const ang = (w, r) => [Math.atan2(w.x * Math.sin(r) + w.z * Math.cos(r), w.x * Math.cos(r) - w.z * Math.sin(r)) / GR, Math.asin(clamp((w.y + 1) / 2) * 2 - 1) / GR];
    const postura = () => { const q = cab.getWorldQuaternion(Q4()), f = frenteLocal.clone().applyQuaternion(q), up = arribaLocal.clone().applyQuaternion(q), u0 = V3(0, 1, 0).addScaledVector(f, -f.y).normalize(), la = V3().crossVectors(f, u0), [y, p] = ang(f, raiz.rotation.y), tq = torax?.getWorldQuaternion(Q4());
      return { y, p, l: Math.atan2(up.dot(la), up.dot(u0)) / GR, pecho: torax ? ang(ejeLocal(torax0, V3(1, 0, 0)).applyQuaternion(tq), raiz.rotation.y)[1] : 0, erguido: torax ? ejeLocal(torax0, V3(0, 1, 0)).applyQuaternion(tq).y : 1 }; };
    // quijada: cerrada = su pose de reposo; abierta = la más abierta de EmoteTalk en ESTE modelo
    let qCierra = null, qAbre = null;
    if (quij) { qCierra = quij.quaternion.clone(); let mx = 0; for (const n of ['EmoteTalk', 'EmoteTalkExclamation', 'BattleRoar']) { const cl = anim(g, n), tr = cl?.tracks.find(x => x.name === quij.name + '.quaternion'); if (!tr) continue;
        for (let i = 0; i < tr.values.length; i += 4) { const q = new THREE.Quaternion(tr.values[i], tr.values[i + 1], tr.values[i + 2], tr.values[i + 3]), a = q.angleTo(qCierra); if (a > mx) { mx = a; qAbre = q; } } if (mx > .08) break; }
      console.log(`[mundo] actor ${c.id}: quijada abre ${(mx / GR).toFixed(1)}°, alto del modelo ${caja.max.y.toFixed(2)}, cabeza ${cab ? 'sí' : 'NO'}`); }
    // párpados: la pose de reposo del GLB los trae CERRADOS (q0) y las animaciones de hablar los entornan; aquí van abiertos (q1 = lo más
    // abierto de Stand) y parpadea a su ritmo
    const parp = c.parpadeo === false ? [] : Object.keys(hueso).filter(n => /EyeLid\d$/.test(n)).map(n => { const h = hueso[n], d = { h, q0: h.quaternion.clone(), p0: h.position.clone(), q1: h.quaternion.clone(), p1: h.position.clone() }; let mq = .02, mp = 1e-5;
      for (const a of ['Stand']) { const cl = anim(g, a); for (const tr of cl?.tracks || []) { if (tr.name === h.name + '.quaternion') for (let i = 0; i < tr.values.length; i += 4) { const q = new THREE.Quaternion().fromArray(tr.values, i), x = q.angleTo(d.q0); if (x > mq) { mq = x; d.q1.copy(q); } } if (tr.name === h.name + '.position') for (let i = 0; i < tr.values.length; i += 3) { const q = V3().fromArray(tr.values, i), x = q.distanceTo(d.p0); if (x > mp) { mp = x; d.p1.copy(q); } } } } return d; });
    // lleva [{ gltf | papel: [ancho, alto, textura], hueso ('HandR'), pos [x, y, z] yd en el sistema del actor (x frente, z derecha) desde el hueso en reposo, rot [°,°,°], esc, de, a }]
    const raiz = new THREE.Group(); const MN = (c.lleva || []).some(q => q.agarra || (api.E.manos && q.entre)) ? CU.creaManos({ hueso, clip: anim(c.punos ? await carga(c.punos) : g, 'HandsClosed'), raiz, Y, scene }) : null; const cosas = [], entre = [], cosasLuz = []; for (const q of c.lleva || []) {
      // entre: [mano izquierda, mano derecha]: hoja extendida entre las dos manos, de cara a quien la lee (papel: [ancho, alto, textura] da la proporción)
      //   con `ancho` (yd) la hoja mide eso de verdad y los brazos se cierran hasta tomarla por las orillas; sin él, mide lo que haya entre las manos
      if (q.entre) { const [w, al, u] = q.papel, tx = await new THREE.TextureLoader().loadAsync(u); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; const pg = new THREE.PlaneGeometry(1, al / w, 12, 1), P = pg.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, -.07 * Math.cos(P.getX(i) * 3.1)); pg.computeVertexNormals();
        const m = new THREE.Mesh(pg, reverso(new THREE.MeshStandardMaterial({ map: tx, color: '#cfc8ba', roughness: .95, side: THREE.DoubleSide }))); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.matrixAutoUpdate = false; scene.add(m); entre.push({ m, i: hueso[q.entre[0]], d: hueso[q.entre[1]], k: q.k ?? 1, r: al / w, sube: q.sube ?? .1, de: q.de ?? -1e9, a: q.a ?? 1e9, ancho: q.ancho, brazos: q.ancho && ['L', 'R'].map(z => [hueso['Arm' + z], hueso['Elbow' + z], hueso['Hand' + z]]) }); continue; }
      const h = hueso[q.hueso || 'HandR']; if (!h) { console.warn(`[actor] ${c.id} sin hueso ${q.hueso}`); continue; }
      let m; if (q.papel) { const [w, al, u] = q.papel, tx = u ? await new THREE.TextureLoader().loadAsync(u) : null; if (tx) { tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; } const pg = new THREE.PlaneGeometry(w, al, 8, 1), P = pg.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, .12 * w * Math.cos(P.getX(i) / w * 5)); pg.computeVertexNormals(); m = new THREE.Mesh(pg, reverso(new THREE.MeshStandardMaterial({ map: tx, color: tx ? '#cfc8ba' : '#d9c79a', roughness: .95, side: THREE.DoubleSide }))); }
      else m = SkeletonUtils.clone((await carga(q.gltf)).scene);
      m.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; o.frustumCulled = false; } });
      const g2 = new THREE.Group(); g2.add(m); obj.add(g2); const pw = h.getWorldPosition(V3()); obj.worldToLocal(pw); const k = Y / esc; g2.position.copy(pw).add(V3(...(q.pos || [0, 0, 0])).multiplyScalar(k)); g2.rotation.set(...(q.rot || [0, 0, 0]).map(x => x * GR)); g2.scale.setScalar(k * (q.esc || 1)); g2.updateMatrixWorld(true); h.attach(g2); let lz = null; if (q.luz) { lz = new THREE.PointLight(q.luz.color || '#ffb060', 0, (q.luz.dist ?? 9) * Y, q.luz.cae ?? 1.4); lz.position.set(0, -.25 * k, 0); g2.add(lz); const s = sprite(q.luz.color || '#ffb060'); cosasLuz.push({ g: g2, lz, s, q, arde: /lantern/.test(q.gltf) ? enciende(m, '#ff9c3a') : null }); } if (q.agarra) { MN.toma(g2, q); continue; } cosas.push({ g: g2, h, plomo: q.plomo, de: q.de ?? -1e9, a: q.a ?? 1e9 }); }
    const dedos = c.cierra ? Object.keys(hueso).filter(n => new RegExp(c.cierra.huesos).test(n)).map(n => hueso[n]) : [], qDedo = Q4();
    if (c.cierra) console.log(`[mundo] ${c.id} dedos: ${dedos.map(h => h.name).join(' ')}`);
    const armas = []; if (c.sueltaArma != null) obj.traverse(o => { if (o.isMesh && /Main-hand|Off-hand/.test(o.name)) armas.push(o); });
    raiz.add(obj); obj.scale.setScalar(esc); scene.add(raiz); raiz.updateMatrixWorld(true); const pies = ['FootL', 'FootR'].map(n => hueso[n]).filter(Boolean), pie = () => Math.min(...pies.map(h => h.getWorldPosition(V3()).y)), tobillo = pies.length ? pie() - raiz.position.y : 0;

    // tramos: recorrido y distancia tabulados a 120 Hz
    const mixer = new THREE.AnimationMixer(obj), parte = api.E.piernas ? CU.parteCuerpo(obj, mixer) : null, accion = n => { const cl = anim(g, n); if (!cl) { console.warn(`[actor] ${c.id} no tiene la animación ${n}`); return null; } const a = parte ? parte(cl) : mixer.clipAction(cl.clone()); a.play?.(); a.setEffectiveWeight(0); return { a, d: Math.max(cl.duration, .05) }; };
    const y0 = api.E._mundoYG ? api.E._mundoYG(c.yg ?? 0) : 0;
    const T = (c.tramos || [{ de: -1e9, u: c.u, v: c.v, mira: c.mira }]).map(s => { const k = s.camina || [[s.de, s.u, s.v]], a = k[0][0], b = k[k.length - 1][0], N = Math.max(2, Math.ceil((b - a) * 120) + 1), X = [], Z = [], S = [0];
      for (let i = 0; i < N; i++) { const t = a + (b - a) * i / (N - 1); X.push((lineal(k, t, 1) - .5) * MAPA); Z.push((lineal(k, t, 2) - .5) * api.D); }
      for (let p = 0; p < 14; p++) for (let i = 1; i < N - 1; i++) { const h = Math.min(8, i, N - 1 - i); X[i] = (X[i - h] + X[i] * 2 + X[i + h]) / 4; Z[i] = (Z[i - h] + Z[i] * 2 + Z[i + h]) / 4; }
      for (let i = 1; i < N; i++) S.push(S[i - 1] + Math.hypot(X[i] - X[i - 1], Z[i] - Z[i - 1]) / Y);
      const en = (F, t) => { const f = clamp((t - a) / Math.max(b - a, 1e-6)) * (N - 1), i = Math.min(N - 2, Math.floor(f)); return F[i] + (F[i + 1] - F[i]) * (f - i); };
      return { s, en, X, Z, S, vel: t => (en(S, t + .05) - en(S, t - .05)) / .1, rep: accion(s.reposo || 'Stand'), and: s.camina ? accion(s.andar || 'Walk') : null }; });
    // EL CUERPO (23-dic): al cambiar de postura o de rumbo a mitad de un plano gira y se acomoda en vez de saltar; si el cambio cae a < .25 s de un corte, se hace en el corte
    const cortes = (api.E.capas || []).flatMap(k => k.tipo === 'planos' ? k.lista.map(p => p.de) : []);
    T.forEach((x, i) => { x.ini = x.s.de; x.ant = null; if (!i) return; const a = T[i - 1], fin = a.s.camina?.at(-1)[0] ?? -1e9, c = cortes.filter(k => Math.abs(k - x.s.de) < .25 && k >= fin - .02 && k > a.ini + .1).sort((p, q) => Math.abs(p - x.s.de) - Math.abs(q - x.s.de))[0]; if (c != null) x.ini = c; else if (!a.s.oculto && !x.s.oculto) x.ant = a; });
    const tramo = t => { let r = T[0]; for (const x of T) if (t >= x.ini) r = x; return r; };
    const pos = (t, x = tramo(t)) => { const a = x.en(x.X, t), b = x.en(x.Z, t); return V3(a, x.s.fijo != null ? api.E._mundoYG(x.s.fijo) : x.s.yg != null ? piso(a, b, api.E._mundoYG(x.s.yg)) : piso(a, b, y0), b); };
    const rumboEn = (t, x) => { let dx = 0, dz = 0; const m = x.s.mira;
      if (x.vel(t) > .35) { dx = x.en(x.X, t + .05) - x.en(x.X, t - .05); dz = x.en(x.Z, t + .05) - x.en(x.Z, t - .05); }
      else if (typeof m === 'number') { dx = Math.cos(m * GR); dz = -Math.sin(m * GR); }
      else { const p = Array.isArray(m) ? V3((m[0] - .5) * MAPA, 0, (m[1] - .5) * api.D) : A[m]?.pos(t); if (p) { dx = p.x - x.en(x.X, t); dz = p.z - x.en(x.Z, t); } else dx = 1; }
      const l = Math.hypot(dx, dz) || 1; return [dx / l, dz / l]; };
    const rumbo = t => { const x = tramo(t); let a = 0, b = 0; for (let i = 0; i < 7; i++) { const [p, q] = rumboEn(t - .2 + i * .066, x); a += p; b += q; } return Math.atan2(-b, a); };
    // rumbo para una cámara que acompaña (`sigue`): el mismo, pero con 41 muestras y peso de campana dentro del plano [lo, hi]; con 7 muestras la cámara giraba a brinquitos al arrancar o parar una caminata
    const rumboF = (t, lo, hi) => { let a = 0, b = 0; for (let i = 1; i < 41; i++) { const u = Math.max(lo + .001, Math.min(hi - .001, t - .28 + i * .014)), k = 1 - Math.cos(i / 41 * 2 * Math.PI), [p, q] = rumboEn(u, tramo(u)); a += p * k; b += q * k; } return Math.atan2(-b, a); };
    const rumboDe = (t, x) => { let a = 0, b = 0; for (let i = 0; i < 7; i++) { const [p, q] = rumboEn(t - .2 + i * .066, x); a += p; b += q; } return Math.atan2(-b, a); };
    // giro visible del cuerpo, tabulado a 60 Hz desde el principio de la escena: sigue al rumbo final con inercia y a ≤ 300°/s; solo salta en un corte o al aparecer
    let G = null; const gira = t => { const t0 = api.E.de ?? 0, F = 60;
      if (!G) { G = []; const t1 = (api.E.a ?? t0 + 60) + 1; let q = null, vq = 0, x0 = null, ic = 0; const C = [...cortes].sort((a, b) => a - b);
        for (let k = 0; t0 + k / F <= t1; k++) { const u = t0 + k / F, x = tramo(u); let salta = q == null || (x !== x0 && (x0.s.oculto || !x.ant)); while (ic < C.length && C[ic] <= u) { ic++; salta = true; }
          const z = C[ic] != null && C[ic] < u + .15 ? u : u + .15, m = rumboDe(z, tramo(z)); if (salta) { q = m; vq = 0; } else { const d = Math.atan2(Math.sin(m - q), Math.cos(m - q)); vq += (196 * d - 26 * vq) / F; vq = clamp((vq / (300 * GR) + 1) / 2) * 600 * GR - 300 * GR; q += vq / F; } x0 = x; G.push(q); } }
      const f = clamp((t - t0) * F / (G.length - 1)) * (G.length - 1), k = Math.min(G.length - 2, Math.floor(f)), c = cortes.some(z => z > t0 + k / F && z <= t0 + (k + 1) / F); return c ? G[cortes.some(z => z <= t && z > t0 + k / F) ? k + 1 : k] : G[k] + (G[k + 1] - G[k]) * (f - k); };
    // paso(t): lo que SE VE del cuerpo { x, ant, s: 0 → 1, r: rumbo, p: posición }; las cámaras y las miradas siguen usando el rumbo final
    const paso = t => { const x = tramo(t), a = x.ant, p = pos(t, x), r = gira(t), s = a ? suave((t - x.ini) / .5) : 1; if (s >= 1) return { x, s: 1, r, p }; const p0 = pos(t, a); return Math.hypot(p0.x - p.x, p0.z - p.z) > .45 * Y ? { x, s: 1, r, p } : { x, ant: a, s, r, p: p0.lerp(p, s) }; };
    // cuánto baja y avanza la cabeza en la postura de cada tramo (sentado, recargado…) para que la cámara y las miradas la encuentren
    if (cab) { const st = accion('Stand'), mide = r => { for (const q of T) { q.rep?.a.setEffectiveWeight(0); q.and?.a.setEffectiveWeight(0); } st?.a.setEffectiveWeight(0); r.a.setEffectiveWeight(1); const p = V3(), o = V3(); for (let i = 0; i < 4; i++) { r.a.time = r.d * (i + .5) / 4; mixer.update(0); raiz.updateMatrixWorld(true); p.add(raiz.worldToLocal(cab.getWorldPosition(o))); } r.a.setEffectiveWeight(0); return p.multiplyScalar(.25); };
      if (st) { const b = mide(st); for (const q of T) q.corre = q.rep && q.s.reposo ? mide(q.rep).sub(b) : V3(); } }
    const corre = (t, r) => { const x = tramo(t), v = V3().copy(x.corre || V3()); return v.applyAxisAngle(V3(0, 1, 0), r ?? rumbo(t)); };
    const accs = (c.acciones || []).map(([t, n, vel = 1, bucle = 0, desde = 0]) => ({ t, vel, bucle, desde, ...accion(n) })).filter(x => x.a);
    // un gesto no puede comerse la postura que sigue: si después toca hincarse o sentarse (o levantarse), se corta ahí
    for (const q of accs) { const x0 = tramo(q.t), z = T.find(x => x.ini > q.t + .02 && (x.s.reposo || 'Stand') !== (x0.s.reposo || 'Stand')); q.corta = z ? (z.ini + .1 - q.t) * q.vel : 1e9; }
    const yo = A[c.id] = { c, alto, pos, rumbo, rumboF, raiz, cab, hueso, frente: t => { const r = rumbo(t); return V3(Math.cos(r), 0, -Math.sin(r)); }, corre, entre, postura: () => cab && postura(), cara: t => pos(t).add(V3(0, alto * .9, 0)).add(corre(t)), visible: t => !tramo(t).s.oculto,
      // la cara tal como se ve (con el cambio de postura a medias): a esta apuntan las miradas, para que no den un tirón cuando el otro se sienta o se para
      caraV: t => { const q = paso(t), en = z => V3().copy(z.corre || V3()).applyAxisAngle(V3(0, 1, 0), q.r), v = en(q.x); if (q.ant) v.lerp(en(q.ant), 1 - q.s); return q.p.clone().add(V3(0, alto * .9, 0)).add(v); } };
    const destino = (d, t) => { if (d?.hacia) { const o = pos(t).add(V3(0, alto * .9, 0)), v = A[d.hacia].caraV(t).sub(o), l = Math.hypot(v.x, v.z); v.applyAxisAngle(V3(0, 1, 0), (d.gira || 0) * GR); v.y -= l * Math.tan((d.baja || 0) * GR); return o.add(v); }
      return d == null ? null : Array.isArray(d) ? punto(...d) : A[d] ? A[d].caraV(t) : null; };
    // LA CABEZA (23-dic): giro y alza por separado, respecto al cuerpo y sobre la postura FINAL (gesto + mirada + joroba). Así nunca toma el atajo por
    // encima de la nuca. Topes de un cuello de verdad, blandos; lo que falte lo ponen los ojos. c.cuello = { arriba, abajo, lado, ladeo, nuca, vel } en grados (°/s)
    const TOPE = { arriba: 13, abajo: 34, lado: 56, ladeo: 9, nuca: 30, vel: 165, ...(c.cuello || {}) }, blando = (x, m) => { const a = Math.abs(x), c0 = m * .6; return a <= c0 ? x : Math.sign(x) * (c0 + (m - c0) * Math.tanh((a - c0) / (m - c0))); }, alza = p => blando(p, p > 0 ? TOPE.arriba : TOPE.abajo), mez = (a, b, s) => a + (b - a) * s;
    // de una mirada a la siguiente en ≥ `giroCabeza` s (.45); si el giro es grande tarda más, y si otra mirada la interrumpe sigue desde donde iba
    const mirada = (t, o, r) => { const k = c.ve; let i = -1; k.forEach(([tt], n) => { if (t >= tt) i = n; }); let e = null; const i0 = Math.max(0, i - 3);
      for (let n = i0; n <= i; n++) { const d = destino(k[n][1], t); let v = null; if (d) { d.sub(o).normalize(); const [y, p] = ang(d, r); v = { y: blando(y, TOPE.lado), p: alza(p), n: clamp((150 - Math.abs(y)) / 40) }; }
        if (n === i0) { e = v || { y: 0, p: 0, n: 0 }; if (n === 0 && !v) e.n = 0; continue; }
        const q = v || { ...e, n: 0 }, de = e.n < .01 ? { ...q, n: 0 } : e, s = suave((t - k[n][0]) / Math.max(c.giroCabeza ?? .45, 1.5 * Math.max(Math.abs(q.y - de.y), Math.abs(q.p - de.p)) / TOPE.vel)); e = { y: mez(de.y, q.y, s), p: mez(de.p, q.p, s), n: mez(de.n, q.n, s) }; }
      return e || { y: 0, p: 0, n: 0 }; };
    // la mirada con inercia (60 Hz, ≤ TOPE.vel): si el cuerpo gira y el otro queda detrás, la cabeza no pega el latigazo de un hombro al otro; solo salta en los cortes
    let H = null; const miradaV = t => { const t0 = api.E.de ?? 0, F = 60;
      if (!H) { H = []; const t1 = (api.E.a ?? t0 + 60) + 1, C = [...cortes].sort((a, b) => a - b); let q = null, w = null, ic = 0;
        for (let k = 0; t0 + k / F <= t1; k++) { const u = t0 + k / F, m = mirada(u, yo.caraV(u), gira(u)); let salta = !q; while (ic < C.length && C[ic] <= u) { ic++; salta = true; }
          if (salta) { q = { ...m }; w = { y: 0, p: 0, n: 0 }; } else for (const z of ['y', 'p', 'n']) { const top = z === 'n' ? 4 : TOPE.vel; w[z] += (400 * (m[z] - q[z]) - 40 * w[z]) / F; w[z] = Math.max(-top, Math.min(top, w[z])); q[z] += w[z] / F; }
          H.push({ ...q }); } }
      const f = clamp((t - t0) * F / (H.length - 1)) * (H.length - 1), k = Math.min(H.length - 2, Math.floor(f)), a = H[k], b = H[k + 1]; if (cortes.some(z => z > t0 + k / F && z <= t0 + (k + 1) / F)) return cortes.some(z => z <= t && z > t0 + k / F) ? b : a;
      return { y: mez(a.y, b.y, f - k), p: mez(a.p, b.p, f - k), n: mez(a.n, b.n, f - k) }; };
    const brillan = c.ojos ? ['EXP_L1_Eye1', 'EXP_R1_Eye1'].map(n => hueso[n]).filter(Boolean).map(h => [h, sprite(c.ojos.color || '#ff7a1c'), sprite('#ffe2a8')]) : [];
    // sombra de contacto: una mancha bajo el cuerpo y una bajo cada pie (el sol no llega a los interiores ni a los patios en sombra)
    const manchas = c.contacto === 0 ? [] : [['EXP_C1_Pelvis1', .62, .5], ['FootL', .24, .62], ['FootR', .24, .62]].filter(([n]) => hueso[n]).map(([n, r, o]) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: mancha, color: '#000000', transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 })); m.rotation.x = -Math.PI / 2; m.renderOrder = 1; scene.add(m); return { h: hueso[n], r: r * alto, o: o * (c.contacto ?? 1), m }; });
    const limpios = [...new Set([...(MN?.huesos || []), cab, cuello, quij, ...dedos, ...dobla, ...entre.flatMap(q => (q.brazos || []).flat())].filter(Boolean))].map(h => [h, h.quaternion.clone()]);
    // brazo de dos huesos: dobla el codo y gira el hombro para que la muñeca llegue a `meta`, con la mano orientada como estaba
    const giraMundo = (h, q) => { const p = h.parent.getWorldQuaternion(Q4()); h.quaternion.premultiply(p.clone().invert().multiply(q).multiply(p)); h.updateMatrixWorld(true); };
    const alcanza = ([br, co, ma], meta) => { const a = br.getWorldPosition(V3()), b = co.getWorldPosition(V3()), c0 = ma.getWorldPosition(V3()), qm = ma.getWorldQuaternion(Q4()), la = a.distanceTo(b), lb = b.distanceTo(c0), d = clamp(a.distanceTo(meta), Math.abs(la - lb) * 1.02 + 1e-6, (la + lb) * .995), u = b.clone().sub(a).normalize(), v = c0.clone().sub(b).normalize(), n = V3().crossVectors(u, v); if (n.length() < 1e-4) return; n.normalize();
      giraMundo(co, Q4().setFromAxisAngle(n, Math.PI - Math.acos(clamp(u.dot(v), -1, 1)) - Math.acos(clamp((la * la + lb * lb - d * d) / (2 * la * lb), -1, 1)))); giraMundo(br, Q4().setFromUnitVectors(ma.getWorldPosition(V3()).sub(a).normalize(), meta.clone().sub(a).normalize())); const p = ma.parent.getWorldQuaternion(Q4()); ma.quaternion.copy(p.invert().multiply(qm)); ma.updateMatrixWorld(true); };
    const qh = Q4(), qp = Q4(), f0 = V3(), ph = V3(), fase = Object.keys(A).length * .37;
    let medido = !api.E.midePies; let nat = !parte; actualizables.push(yo.posa = t => { if (!nat) { nat = true; CU.naturales({ T, accs, mixer, raiz, hueso, Y, id: c.id }); } if (!medido) { medido = true; CU.patina({ posa: yo.posa, pies: [hueso.FootL, hueso.FootR], raiz, Y, tramos: T.map(x => x.s), id: c.id }); }
      const ps = paso(t), x = ps.x, vis = yo.visible(t); raiz.visible = vis; MN?.vis(vis, t); for (const q of entre) q.m.visible = vis && t >= q.de && t < q.a; for (const [, a, b] of brillan) a.visible = b.visible = false; for (const q of cosasLuz) { q.lz.intensity = 0; q.s.visible = false; } for (const q of manchas) q.m.visible = vis; if (!vis) return;
      raiz.position.copy(ps.p); raiz.rotation.y = ps.r;
      for (const q of T) { q.rep?.a.setEffectiveWeight(0); q.and?.a.setEffectiveWeight(0); }
      let wA = 0; for (let i = accs.length - 1; i >= 0; i--) { const q = accs[i], e = (t - q.t) * q.vel, d = Math.min(q.bucle || q.d - q.desde, q.corta), w = e > 0 && e < d ? Math.min(suave(e / .16), suave((d - e) / .24)) : 0; q.w = w * (1 - wA); wA += q.w; q.a.time = clamp(q.bucle ? (e + q.desde) % q.d : e + q.desde, 0, q.d - .001); q.a.setEffectiveWeight(q.w); }
      const PT = []; for (const [q, k] of ps.ant ? [[ps.ant, 1 - ps.s], [x, ps.s]] : [[x, 1]]) { const an = z => suave((q.vel(z) - .2) / .9), fi = q.and ? q.s.camina.at(-1)[0] : 0, w = q.and ? Math.max(an(t), t > fi - .05 ? an(fi - .15) * (1 - suave((t - fi + .05) / .45)) : 0) : 0;
        if (q.rep) { q.rep.a.setEffectiveWeight((1 - w) * (1 - wA) * k); q.rep.a.time = Array.isArray(q.s.congela) ? q.s.congela[0] + (q.s.congela[1] - q.s.congela[0]) * (.5 - .5 * Math.cos(t * 2 * Math.PI / (q.s.congela[2] || 5))) : q.s.congela != null ? Math.min(q.s.congela, q.rep.d - .001) : ((t + 50) * (q.s.velReposo || 1) / q.rep.d + fase) % 1 * q.rep.d; }
        if (q.and) { q.and.a.setEffectiveWeight(w * (1 - wA) * k); q.and.a.time = (q.en(q.S, t) / CU.pisa(q) + 50) % 1 * q.and.d; } PT.push([q, k, w]); }
      if (parte) CU.pesaPiernas(accs, PT, wA, t);
      // el mezclador no reescribe un hueso si su animación no cambió: se devuelve a lo último que puso, o los giros añadidos se acumulan
      for (const [h, q] of limpios) h.quaternion.copy(q); mixer.update(0); for (const [h, q] of limpios) q.copy(h.quaternion); raiz.updateMatrixWorld(true); { const f = x.and ? x.s.camina.at(-1)[0] : -1e9, g = ps.ant?.and ? ps.ant.s.camina.at(-1)[0] : -1e9, d = t - Math.max(f, g); if (pies.length && d > -.05 && d < .7) { const falta = tobillo * .95 - (pie() - ps.p.y); if (falta > 0) { raiz.position.y += falta * (1 - suave((d - .45) / .25)); raiz.updateMatrixWorld(true); } } }
      if (dobla.length) { const j = (typeof c.joroba === 'number' ? c.joroba : claves(c.joroba, t, 0)) * GR / dobla.length, e = V3(Math.sin(raiz.rotation.y), 0, Math.cos(raiz.rotation.y)); qj.setFromAxisAngle(e, -j); for (const h of dobla) { h.getWorldQuaternion(qh); h.parent.getWorldQuaternion(qp); h.quaternion.copy(qp.invert().multiply(qj).multiply(qh)); h.updateMatrixWorld(true); } }
      if (pecho) { const k = claves(c.respira.op, t, 0) * (c.respira.k ?? .12); pecho.scale.set(pecho0.x * (1 + k), pecho0.y * (1 + k * .4), pecho0.z * (1 + k * .7)); pecho.updateMatrixWorld(true); }
      if (c.dice && !yo.dicho) { yo.dicho = 1; for (const n of c.dice) { const h = hueso[n]; if (h) { h.getWorldPosition(ph); console.log(`[mundo] ${c.id} ${n} u=${(ph.x / MAPA + .5).toFixed(4)} v=${(ph.z / api.D + .5).toFixed(4)} alto=${((ph.y - api.E._mundoYG(0)) / Y).toFixed(2)} yd`); } } }
      // la cabeza busca al interlocutor: cuello 40 %, cabeza el resto
      if (cab && c.ve) { const r = raiz.rotation.y, g = postura(), er = clamp((g.erguido - .3) / .3), m = miradaV(t), f = fase * 9, vv = (c.vivo ?? 1) * (m.n *= er);      // acostado: ni mirada ni topes
        let y = mez(g.y, m.y, m.n) + vv * (2 * Math.sin(t * .83 + f) + 1 * Math.sin(t * 2.1 + f * 2)), p = mez(g.p, m.p, m.n) + vv * (1.7 * Math.sin(t * .97 + f * 3) + .7 * Math.sin(t * 2.6 + f)), l = mez(g.l, g.l * .5, m.n);
        y = mez(y, blando(y, TOPE.lado), er); p = mez(p, Math.min(alza(p), g.pecho + TOPE.nuca), er); l = mez(l, blando(l, TOPE.ladeo), er);
        const Yv = V3(0, 1, 0), F = V3(1, 0, 0).applyAxisAngle(V3(0, 0, 1), p * GR).applyAxisAngle(Yv, r - y * GR), U0 = Yv.clone().addScaledVector(F, -F.y).normalize(), La = V3().crossVectors(F, U0), U = U0.multiplyScalar(Math.cos(l * GR)).addScaledVector(La, Math.sin(l * GR));
        const q0 = cab.getWorldQuaternion(Q4()), quiere = Q4().setFromRotationMatrix(new THREE.Matrix4().makeBasis(F, U, V3().crossVectors(F, U))).multiply(cab0), giro = quiere.multiply(q0.clone().invert()); if (giro.w < 0) giro.set(-giro.x, -giro.y, -giro.z, -giro.w);
        const an = 2 * Math.acos(clamp(giro.w, 0, 1)), tot = Q4().slerp(giro, Math.min(1, 75 * GR / Math.max(an, 1e-4))), fin = tot.clone().multiply(q0);
        if (cuello) { cuello.getWorldQuaternion(qh); cuello.parent.getWorldQuaternion(qp); cuello.quaternion.copy(qp.invert().multiply(Q4().slerp(tot, .4)).multiply(qh)); cuello.updateMatrixWorld(true); }
        cab.parent.getWorldQuaternion(qp); cab.quaternion.copy(qp.invert().multiply(fin)); cab.updateMatrixWorld(true); }
      if (parp.length) { const e = (t + fase * 5.1) % 3.1, k = c.ojosCerrados ? claves(c.ojosCerrados, t, 0) : Math.max(0, 1 - Math.abs(e - .1) / .09); for (const p of parp) { p.h.quaternion.copy(p.q1).slerp(p.q0, k); p.h.position.copy(p.p1).lerp(p.p0, k); p.h.updateMatrixWorld(true); } }
      for (const q of manchas) { q.h.getWorldPosition(ph); const y = raiz.position.y, k = clamp(1 - (ph.y - y) / (alto * .75)); q.m.position.set(ph.x, y + .012 * Y, ph.z); q.m.scale.setScalar(q.r * (1.25 - .25 * k)); q.m.material.opacity = q.o * (.35 + .65 * k); }
      for (const q of cosas) { q.g.visible = t >= q.de && t < q.a; if (q.plomo != null && q.g.visible) { q.h.getWorldQuaternion(qp); q.g.quaternion.copy(qp.invert().multiply(qj.setFromAxisAngle(V3(0, 1, 0), raiz.rotation.y + q.plomo * GR))); q.g.updateMatrixWorld(true); } }
      MN?.aplica(t, alcanza);
      for (const q of cosasLuz) { const k = (q.g.visible ? 1 : 0) * claves(q.q.luz.op, t, 1) * (1 + .06 * Math.sin(t * 13) + .04 * Math.sin(t * 7.3)); q.lz.intensity = (q.q.luz.int ?? 2) * k; q.arde?.(k); q.s.visible = k > .02; if (q.s.visible) { if (q.q.agarra) q.lz.getWorldPosition(q.s.position); else { q.g.getWorldPosition(q.s.position); q.s.position.y -= .27 * Y; } q.s.scale.setScalar((q.q.luz.halo ?? .5) * Y); q.s.material.opacity = .55 * k; } }
      for (const q of entre) if (q.ancho) { const k = Math.min(suave((t - q.de + .2) / .2), suave((q.a + .2 - t) / .2)); if (k <= 0) continue; const l = q.i.getWorldPosition(V3()), r = q.d.getWorldPosition(V3()), m = l.clone().add(r).multiplyScalar(.5), e = r.clone().sub(l), D = mez(e.length(), MN && api.E.manos ? (() => { const s = [MN.lado.L, MN.lado.R]; for (const z of s) MN.cierraMano(z, .62 * k, .8 * k); return e.length() + (q.ancho - .05) * Y - MN.pinza(s[0]).distanceTo(MN.pinza(s[1])); })() : (q.ancho + .07) * Y, k); e.normalize(); q.brazos.forEach((b, i) => alcanza(b, m.clone().addScaledVector(e, (i ? .5 : -.5) * D))); }
      for (const q of entre) if (q.m.visible) { const pz = MN && api.E.manos, l = pz ? MN.pinza(MN.lado.L) : q.i.getWorldPosition(V3()), r = pz ? MN.pinza(MN.lado.R) : q.d.getWorldPosition(V3()), l0 = l.clone(), x1 = r.clone().sub(l), w = q.ancho ? q.ancho * Y : x1.length() * q.k; x1.normalize(); const o = l.add(r).multiplyScalar(.5), z1 = cab.getWorldPosition(V3()).sub(o); z1.addScaledVector(x1, -z1.dot(x1)).normalize(); if (pz) { o.add(MN.recuesta(MN.lado.L, l0, z1, w * .05).sub(l0)); MN.recuesta(MN.lado.R, r, z1, w * .05); } const y1 = V3().crossVectors(z1, x1); o.addScaledVector(y1, w * q.sube);
        q.m.matrix.makeBasis(x1.multiplyScalar(w), y1.multiplyScalar(w), z1.multiplyScalar(w)).setPosition(o); q.m.matrixWorldNeedsUpdate = true; }
      if (dedos.length) { const k = claves(c.cierra.op, t, 0) * (c.cierra.grados ?? 40) * GR; qDedo.setFromAxisAngle(V3(...(c.cierra.eje || [0, 0, 1])), k); for (const h of dedos) { h.quaternion.multiply(qDedo); h.updateMatrixWorld(true); } }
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
    const L = c.lista, Y = yd(), sombrea = s => { s.castShadow = true; s.shadow.mapSize.set(2048, 2048); s.shadow.camera.near = .5 * Y; s.shadow.camera.far = 16 * Y; s.shadow.bias = -.0006; s.shadow.normalBias = .01 * Y; s.shadow.radius = 5; }, foco = () => { const s = new THREE.SpotLight('#ffffff', 0, 0, .5, .8, 0); scene.add(s, s.target); return s; }, clave = foco(), contra = foco(), avisado = new Set(); if (api.E.mate) contra.decay = 1e-4;
    if (c.luz?.clave && c.sombraClave !== false) sombrea(clave);
    // El contraluz también hace sombra, pero solo con el cuerpo (el `near` deja fuera los muros de atrás): sin ella atravesaba la nuca y pintaba la boca de azul.
    // Las mallas tienen una sola cara, así que en ESE mapa de sombras se dibujan las dos.
    const tapaBoca = c.sombraContra !== false; if (tapaBoca) { sombrea(contra); for (const k in A) A[k].raiz?.traverse(m => { if (!m.isMesh) return; const ant = m.onBeforeShadow; m.onBeforeShadow = function (rr, o, cam, sc, g, dm, gr) { ant?.call(this, rr, o, cam, sc, g, dm, gr); if (sc === contra.shadow.camera) dm.side = THREE.DoubleSide; }; }); }
    const cerca = api.E.near;
    const activo = t => { let i = 0; L.forEach((p, n) => { if (t >= p.de) i = n; }); return i; };
    const ojo = (p, t) => { const fin = p.hastaT ?? L[L.indexOf(p) + 1]?.de ?? p.de + 5, s = clamp((t - p.de) / (fin - p.de)), k = p.suave ? suave(s) : s, N = (n, d) => { const v = p[n] ?? d; return v + ((p.hasta?.[n] ?? v) - v) * k; }, te = p.sigue ? t : p.en ?? p.de + .001;
      const a = A[p.a], b = p.b ? A[p.b] : null, rf = p.sigue ? a.rumboF(p.fija ?? te, p.de, fin) : undefined, pa = a.pos(te), pb = b?.pos(te), eje = b ? pb.clone().sub(pa).setY(0).normalize() : p.sigue ? V3(Math.cos(rf), 0, -Math.sin(rf)) : a.frente(te), m = N('medio', 0);
      const mira = pa.clone(); if (pb && m) mira.lerp(pb, m); mira.y += a.alto * N('h', .88); mira.addScaledVector(a.corre(te, rf), 1 - m); if (b && m) mira.addScaledVector(b.corre(te), m);
      // hombro ±1: cámara detrás de b, con su hombro en cuadro · hueso: apunta a una parte del cuerpo (manos, pecho) · papel: la hoja que a sostiene entre las manos
      if (p.hombro) { const c0 = b.cara(te), m0 = a.cara(te), ej = c0.clone().sub(m0).setY(0).normalize(), la = V3(ej.z, 0, -ej.x); mira.copy(m0).addScaledVector(la, N('lado', 0) * Y); mira.y += N('baja', -.05) * Y; const cam = c0.clone().addScaledVector(ej, N('atras', 1.0) * Y).addScaledVector(la, p.hombro * N('sep', .55) * Y); cam.y += N('alto', .12) * Y; return { cam, mira, fov: N('fov', 32), a, te }; }
      // la hoja llena el cuadro sea cual sea su tamaño (`aire` 1.2 = 20 % de margen); lo que quede entre la cámara y el papel (la cara de quien lee) se recorta con el plano cercano
      if (p.papel) { const e = a.entre.find(q => te >= q.de && te < q.a) || a.entre[p.papel - 1]; if (!p.sigue && !p.$M) { a.posa(te); p.$M = e.m.matrix.clone(); a.posa(t); }      // la hoja donde está en `te`, no donde quedó en el cuadro anterior: la cámara no tiembla ni salta
        const M = p.$M || e.m.matrix, o = V3().setFromMatrixPosition(M), x = V3().setFromMatrixColumn(M, 0), z = V3().setFromMatrixColumn(M, 2).normalize(), W = x.length(), fov = N('fov', 58), l = p.lejos ? N('lejos') * Y : N('aire', 1.22) * Math.max(W * e.r / 2, W / 3.556) / Math.tan(fov / 2 * GR); x.normalize();
        return { cam: o.clone().addScaledVector(z, l).addScaledVector(x, N('lado', 0) * Y).add(V3(0, N('alto', 0) * Y, 0)), mira: o, fov, a, te, near: p.lejos ? 0 : l - N('grueso', .12) * Y }; }
      if (p.hueso) { const h = a.hueso[p.hueso]; if (h) { h.getWorldPosition(mira); mira.y += N('sube', 0) * Y; } }
      const an = N('ang', 30) * GR, dir = eje.clone().applyAxisAngle(V3(0, 1, 0), an), der = V3(dir.z, 0, -dir.x);
      const cam = mira.clone().addScaledVector(dir, N('lejos', 2) * Y); cam.y += N('alto', 0) * Y; const co = der.multiplyScalar(N('lado', 0) * Y); cam.add(co); mira.add(co);
      return { cam, mira, fov: N('fov', 35), a, te }; };
    actualizables.push(t => {
      const i = activo(t), p = L[i]; api.E._plano = i; api.E.near = cerca;
      if (p.libre) { const s = clamp((t - p.de) / ((L[i + 1]?.de ?? p.de + 5) - p.de)), q = {}, h = p.hasta || {}; for (const n in p.libre) q[n] = p.libre[n] + ((h[n] ?? p.libre[n]) - p.libre[n]) * s; if (q.yg != null) { q.y = api.E._mundoYG(q.yg); delete q.yg; } q.t = 0; q.dist *= Y; api.E.camara = [q]; }
      else { const o = ojo(p, t); if (o.near) api.E.near = o.near; const d = o.cam.clone().sub(o.mira), l = d.length(); api.E.camara = [{ t: 0, u: o.mira.x / MAPA + .5, v: o.mira.z / api.D + .5, y: o.mira.y, dist: l, incl: Math.asin(d.y / l) / GR, giro: Math.atan2(d.x, d.z) / GR, fov: o.fov }];
        if (!avisado.has(i)) { avisado.add(i); rc.set(o.mira, d.clone().normalize()); rc.near = .3 * Y; rc.far = l; const m = rc.intersectObjects(mallas(), false)[0]; if (m) console.warn(`[planos] plano ${i} (t=${p.de.toFixed(2)}): «${m.object.name}» tapa a ${p.a} a ${(m.distance / Y).toFixed(1)} yd de ${(l / Y).toFixed(1)}`); } }
      const z = { ...(c.luz || {}), ...(p.luz || {}) }, q = api.E.camara[0], ob = p.a ? A[p.a].pos(t).add(V3(0, A[p.a].alto * .8, 0)).add(A[p.a].corre(t)) : V3((q.u - .5) * MAPA, q.y, (q.v - .5) * api.D), rg = (q.giro || 0) * GR;
      for (const [s, l, an0, al0] of [[clave, z.clave, 48, 1.6], [contra, z.contra, 205, 2.4]]) { s.intensity = l ? l.int ?? 1 : 0; if (!l) continue; const an = rg + (l.ang ?? an0) * GR; s.color.set(l.color || '#ffd9a8'); s.position.copy(ob).add(V3(Math.sin(an) * (l.lejos ?? 5) * Y, (l.alto ?? al0) * Y, Math.cos(an) * (l.lejos ?? 5) * Y)); s.target.position.copy(ob); s.angle = (l.abre ?? 24) * GR; s.updateMatrixWorld(); s.target.updateMatrixWorld(); if (s === clave && c.sombraClave !== false) { const k = s.shadow.camera, n0 = p.papel ? Math.max(.5 * Y, s.position.distanceTo(V3((q.u - .5) * MAPA, q.y, (q.v - .5) * api.D)) + .25 * Y) : .5 * Y; if (k.near !== n0) { k.near = n0; k.updateProjectionMatrix(); } }      // al leer, ni la cabeza ni los brazos de quien sostiene la hoja le echan sombra encima
        if (s === contra && tapaBoca) { const k = s.shadow.camera, D = s.position.distanceTo(ob); k.near = Math.max(.3 * Y, D - .9 * Y); k.far = D + (c.sombraContraLejos ?? 16) * Y; k.updateProjectionMatrix(); } }
    });
    // el motor solo aplica `near` cuando la cámara tiene varias claves; aquí siempre hay una, así que se pone a mano
    // Resplandor de velas y faroles (luces_mundo): con la cámara pegada a la flama, el sprite tapaba todo el cuadro como un velo que titila y se cortaba de golpe con el plano cercano.
    // Se desvanece solo cuando la cámara entra en él (menos de 2.6 radios); de ahí en adelante, igual que siempre. La fogata ya trae el suyo.
    let velos = null; const vistos = new Set(); posCamara.push(t => { if (!velos) { velos = []; scene.traverse(o => { if (o.isSprite && o.renderOrder === 9 && !o.userData.propio) velos.push(o); }); }
      for (const o of velos) { const r = o.scale.x / 2; if (!o.visible || r < .1 * Y) continue; const s = clamp((api.camera.position.distanceTo(o.position) / r - .9) / 1.7), k = s * s * (3 - 2 * s); if (k < 1) { o.material.opacity *= k; const i = activo(t); if (!vistos.has(i)) { vistos.add(i); console.log(`[planos] plano ${i} (t=${L[i].de.toFixed(2)}): cámara dentro de un resplandor, se desvanece`); } } } });
    posCamara.push(t => { const p = L[activo(t)], k = api.camera, d = api.distFoco; if (k.near !== api.E.near) { k.near = api.E.near; k.updateProjectionMatrix(); } const h = (p.mano ?? c.mano ?? .006) * d, n = (a, s) => Math.sin(t * a + s) * .6 + Math.sin(t * a * 2.13 + s * 2.7) * .4; let s = 0;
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

  // ---------------------------------------------------------------------------------------------------------------- HILO
  // Aguja entre dos dedos de un actor e hilo tirante hasta la piel de otro (el punto de la costura sale de un rayo de→hacia, siempre el mismo).
  // c: actor, dedos ['ThumbTipR', 'IndexFingerTipR'], sobre (id), de/hacia {u, v, yg}, grosor (yd, .009), aguja (yd, .2), color, t0, t1
  function capaHilo(c) {
    const Y = yd(), H = A[c.actor].hueso, D = (c.dedos || ['ThumbTipR', 'IndexFingerTipR']).map(n => H[n]); if (D.some(d => !d)) { console.warn(`[hilo] ${c.actor} sin dedos`); return; }
    const L = (c.aguja ?? .2) * Y, g = (c.grosor ?? .009) * Y, mh = new THREE.MeshStandardMaterial({ color: c.color || '#efe3c8', roughness: .8, emissive: c.color || '#efe3c8', emissiveIntensity: .12 }), ma = new THREE.MeshStandardMaterial({ color: '#dfe4ee', metalness: .55, roughness: .3, emissive: '#aab4c8', emissiveIntensity: .25 });
    const aguja = new THREE.Mesh(new THREE.ConeGeometry(g * .85, L, 8), ma), hilo = new THREE.Mesh(new THREE.BufferGeometry(), mh), nudo = new THREE.Mesh(new THREE.SphereGeometry(g * 1.8, 8, 6), mh);
    for (const m of [aguja, hilo, nudo]) { m.castShadow = true; m.frustumCulled = false; scene.add(m); }
    let ancla = null; const o = punto(c.de.u, c.de.v, c.de.yg), h = punto(c.hacia.u, c.hacia.v, c.hacia.yg), a = V3(), b = V3(), d = V3();
    actualizables.push(t => { const v = t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9); aguja.visible = v && c.aguja !== 0; hilo.visible = nudo.visible = v; if (!v) return;
      if (c.enHueso) ancla ||= V3(); if (!ancla) { const r = A[c.sobre].raiz; r.updateMatrixWorld(true); r.traverse(x => { if (x.isSkinnedMesh) { x.boundingSphere = x.boundingBox = null; x.skeleton.update(); } }); const q = new THREE.Raycaster(o, V3().copy(h).sub(o).normalize(), 0, 9 * Y).intersectObject(r, true).find(x => x.object.visible); ancla = q ? q.point : h.clone(); console.log(`[hilo] costura ${q ? 'en la piel' : 'SIN PIEL'} a ${(ancla.distanceTo(o) / Y).toFixed(2)} yd`); nudo.position.copy(ancla); }
      if (c.enHueso) { const h = (A[c.sobre].hueso[c.enHueso] || A[c.sobre].hueso.Chest), y = A[c.sobre], r = y.rumbo(t); h.getWorldPosition(ancla); ancla.add(V3(...(c.corre || [0, 0, 0])).multiplyScalar(Y).applyAxisAngle(V3(0, 1, 0), r)); nudo.position.copy(ancla); }
      D[0].getWorldPosition(a); D[1].getWorldPosition(b); a.lerp(b, .5); d.copy(a).sub(ancla); const l = d.length(); d.normalize(); d.y += .55; d.normalize();
      aguja.position.copy(a).addScaledVector(d, L * .22); aguja.quaternion.setFromUnitVectors(V3(0, 1, 0), d); const ojo = V3().copy(a).addScaledVector(d, -L * .28), m = V3().copy(ojo).lerp(ancla, .5); m.y -= l * (c.comba ?? .07);
      hilo.geometry.dispose(); hilo.geometry = new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(ojo, m, ancla), 20, g * .5, 6); });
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
  // Papel con el reverso en blanco: por detrás se ve la fibra del margen, no el texto en espejo
  function reverso(m) { if (m.map) { m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n if (!gl_FrontFacing) diffuseColor.rgb = diffuse * texture2D(map, vec2(.012 + .03 * vMapUv.x, vMapUv.y)).rgb;'); }; m.customProgramCacheKey = () => 'reverso'; } return m; }
  // Farol encendido: los vidrios (lo casi negro de su textura) arden; devuelve la función que les pone la fuerza
  function enciende(o, color) {
    const L = []; o.traverse(q => { if (!q.isMesh || !q.material.map?.image) return; const im = q.material.map.image, w = im.width, h = im.height, cv = document.createElement('canvas'); cv.width = w; cv.height = h; const x = cv.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, w, h), D = d.data;
      for (let i = 0; i < D.length; i += 4) { const k = clamp((58 - (D[i] * .3 + D[i + 1] * .59 + D[i + 2] * .11)) / 26); D[i] = D[i + 1] = D[i + 2] = 255 * k; D[i + 3] = 255; } x.putImageData(d, 0, 0);
      const e = new THREE.CanvasTexture(cv); e.flipY = q.material.map.flipY; e.wrapS = q.material.map.wrapS; e.wrapT = q.material.map.wrapT; e.channel = q.material.map.channel; q.material = q.material.clone(); q.material.emissive = new THREE.Color(color); q.material.emissiveMap = e; L.push(q.material); });
    return k => { for (const m of L) m.emissiveIntensity = 2.2 * k; }; }
  async function capaAdornos(c) {
    const Y = yd(); await Promise.all(c.lista.map(async p => { const o = SkeletonUtils.clone((await carga(p.gltf)).scene); o.traverse(m => { if (!m.isMesh) return; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; for (const k of [m.material].flat()) if (k.map) { k.map.colorSpace = THREE.SRGBColorSpace; k.map.anisotropy = 16; } });
      const g = new THREE.Group(); g.add(o); g.scale.setScalar(Y * (p.esc || 1)); g.quaternion.fromArray(p.q || [0, 0, 0, 1]); g.position.copy(punto(p.u, p.v, p.yg)); scene.add(g); if (p.luz) { const l = new THREE.PointLight(p.luz.color || '#ffb060', 0, (p.luz.dist ?? 9) * Y, p.luz.cae ?? 1.4), h = sprite(p.luz.color || '#ffb060'); l.position.copy(g.position); l.position.y += (p.luz.y ?? .25) * Y; h.position.copy(l.position); scene.add(l); const arde = /lantern/.test(p.gltf) ? enciende(o, '#ff9c3a') : null; actualizables.push(t => { const k = (t >= (p.de ?? -1e9) && t < (p.a ?? 1e9) ? 1 : 0) * claves(p.luz.op, t, 1) * (1 + .06 * Math.sin(t * 13) + .04 * Math.sin(t * 7.3)); l.intensity = (p.luz.int ?? 2) * k; arde?.(k); h.visible = k > .02; h.scale.setScalar((p.luz.halo ?? .5) * Y); h.material.opacity = .55 * k; }); } if (p.de != null || p.a != null) actualizables.push(t => { g.visible = t >= (p.de ?? -1e9) && t < (p.a ?? 1e9); }); })); }

  // Madeja: hilo que se amontona en el piso mientras corre. c: u, v, yg, t0, t1, radio (yd), vueltas, color
  function capaMadeja(c) {
    const Y = yd(), r = rnd(c.semilla || 5), n = (c.vueltas || 26) * 14, P = []; let a = 0; for (let i = 0; i < n; i++) { a += .45 + r() * .1; const R = (c.radio || .5) * Y * (.35 + .65 * Math.abs(Math.sin(i * .037 + r() * .25))); P.push(V3(Math.cos(a) * R + Math.sin(i * .05) * .12 * Y, .01 * Y + i / n * (c.alto ?? .14) * Y * (.5 + .5 * r()), Math.sin(a) * R)); }
    const g = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P), n * 3, (c.grosor ?? .006) * Y, 5), m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: c.color || '#e6ecf6', emissive: c.color || '#cfe0ff', emissiveIntensity: c.brillo ?? .35, roughness: .5 })), tot = g.index.count; m.position.copy(punto(c.u, c.v, c.yg)); m.castShadow = true; m.frustumCulled = false; scene.add(m);
    actualizables.push(t => { const k = clamp((t - c.t0) / (c.t1 - c.t0)); m.visible = k > 0; g.setDrawRange(0, Math.floor(tot * k / 30) * 30); }); }
  // Fogata: llamas que se cruzan, brasas y luz que titila. c: u, v, yg, alto (yd), int, dist, op [[t, 0-1], …]
  function capaFogata(c) {
    const Y = yd(), o = punto(c.u, c.v, c.yg), H = (c.alto || 1.3) * Y, r = rnd(3), uT = { value: 0 }, uK = { value: 1 }, G = new THREE.Group(); G.position.copy(o); scene.add(G);
    for (let i = 0; i < 7; i++) { const a = r() * 6.28, d = (i ? .24 : 0) * Y * (.5 + r()), h = H * (i ? .5 + r() * .4 : 1), m = new THREE.Mesh(new THREE.PlaneGeometry(h * .8, h * 1.35).translate(0, h * .55, 0), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uT, uK, uF: { value: 1 }, uS: { value: r() * 40 } }, vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
        fragmentShader: `varying vec2 vUv; uniform float uT, uS, uK, uF; float h(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); } float n(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
          void main() { vec2 p = vUv; float s = uT * 1.7 + uS; p.x += (n(vec2(p.x * 3., p.y * 3. - s * 1.6)) - .5) * .5 * p.y; float r = n(vec2(p.x * 5. + uS, p.y * 4. - s * 2.2)) * .6 + n(vec2(p.x * 11., p.y * 8. - s * 3.4)) * .4; float f = (1. - smoothstep(0., .36 * pow(1. - p.y, .7) + .02, abs(p.x - .5))) * smoothstep(0., .08, p.y); f *= smoothstep(p.y * 1.05 - .18, p.y * 1.05 + .22, r + .22); vec3 c = mix(vec3(1., .32, .06), vec3(1., .82, .42), smoothstep(.35, .95, f * (1.15 - p.y))); gl_FragColor = vec4(c * f * 1.5 * uK * uF, f * uK * uF); }` }));
      m.position.set(Math.cos(a) * d, 0, Math.sin(a) * d); m.renderOrder = 8; m.frustumCulled = false; G.add(m); }
    const luz = new THREE.PointLight(c.color || '#ff8a3c', 0, (c.dist || 16) * Y, 1.3); luz.position.set(0, H * .75, 0); G.add(luz); luz.castShadow = c.sombra !== false; luz.shadow.mapSize.set(1024, 1024); luz.shadow.bias = -.004; luz.shadow.camera.near = (c.cerca ?? .25) * Y; luz.shadow.camera.far = 24 * Y; const ha = sprite('#ff7a2c'), B = Array.from({ length: c.brasas ?? 26 }, () => ({ s: sprite('#ff9a48'), x: r() - .5, z: r() - .5, f: r(), v: .25 + r() * .35, k: r() * 6.28 }));
    actualizables.push(t => { const k = claves(c.op, t, 1); uT.value = t; uK.value = k; const q = 1 + .14 * Math.sin(t * 9.1) + .09 * Math.sin(t * 15.7 + 1) + .07 * Math.sin(t * 23.3); luz.intensity = (c.int ?? 6) * k * q; ha.visible = k > .02; ha.position.copy(o); ha.position.y += H * .45; ha.scale.setScalar(H * 2.6 * q); ha.userData.propio = true; ha.material.opacity = .22 * k;
      for (const b of B) { const e = (t * b.v + b.f) % 1; b.s.visible = k > .05; b.s.position.set(o.x + (b.x * .5 + Math.sin(e * 5 + b.k) * .3 * e) * Y, o.y + H * (.4 + e * 2.1), o.z + (b.z * .5 + Math.cos(e * 4 + b.k) * .3 * e) * Y); b.s.scale.setScalar(.035 * Y * (1 - e * .6)); b.s.material.opacity = k * (1 - e) * .9; }
      const cam = api.camera; for (const m of G.children) if (m.isMesh) m.rotation.y = Math.atan2(cam.position.x - o.x, cam.position.z - o.z) + (m.position.x > 0 ? .5 : -.5) * (m.position.x ? 1 : 0); });
    // con la cámara junto a la lumbre (a espaldas del fuego), el resplandor y las llamas que pasan pegadas al lente teñían de rojo todo el cuadro a parpadeos: se apagan de cerca
    posCamara.push(() => { const p = api.camera.position, w = V3(), lejos = (q, a, b) => { const s = clamp((p.distanceTo(q) / Y - a) / (b - a)); return s * s * (3 - 2 * s); }; for (const m of G.children) if (m.isMesh) m.material.uniforms.uF.value = lejos(w.copy(m.position).add(o).setY(p.y), .7, 1.5);
      ha.material.opacity *= lejos(ha.position, 1.2, 2.8); for (const b of B) b.s.material.opacity *= lejos(b.s.position, .5, 1.2); }); }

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

  return { llano: capaLlano, telon: capaTelon, adornos: capaAdornos, actor: capaActor, planos: capaPlanos, chispazo: capaChispazo, hilo: capaHilo, motas: capaMotas, sombra_viva: capaSombraViva, madeja: capaMadeja, fogata: capaFogata };
}
