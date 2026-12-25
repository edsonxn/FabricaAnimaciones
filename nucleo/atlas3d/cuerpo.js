// KIT ATLAS 3D · CUERPO DE LOS ACTORES [Ajolote 25-dic-2026]. Lo usa la capa `actor`; nada cambia si la toma no lo pide.
//   parteCuerpo   piernas y cadera por un lado, torso y brazos por otro: el que camina hablando sigue moviendo los pies (E.piernas)
//   creaManos     agarre de verdad: dedos cerrados con la pose HandsClosed del modelo y el objeto metido en el puño (lleva: [{ …, agarra }])
// Documentación: docs/atlas3d_capas.md §15.3
export function creaCuerpo({ THREE }) {
  const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Q4 = () => new THREE.Quaternion(), M4 = () => new THREE.Matrix4();

  // ------------------------------------------------------------------------------------------------------------- PIERNAS
  // Todo lo que NO cuelga de SpineLow es de abajo (raíz, pelvis, piernas, faldón). Devuelve accion(clip) → { arriba, abajo }.
  function parteCuerpo(obj, mixer) {
    const alto = new Set(); obj.traverse(o => { if (o.name === 'bone_SpineLow_p' || (o.name === 'bone_SpineLow' && !alto.has(o.name))) o.traverse(h => alto.add(h.name)); });
    if (!alto.size) return null;
    const es = tr => alto.has(tr.name.slice(0, tr.name.lastIndexOf('.')));
    return clip => { const h = (f, s) => { const c = clip.clone(); c.name += s; c.tracks = c.tracks.filter(f); const a = mixer.clipAction(c); a.play(); a.setEffectiveWeight(0); return a; }, up = h(es, '·arriba'), lo = h(t => !es(t), '·abajo');
      // se maneja igual que una acción de three; `piernas(w)` da a las piernas un peso distinto al del torso
      return { get time() { return up.time; }, set time(t) { up.time = lo.time = t; }, setEffectiveWeight(w) { up.setEffectiveWeight(w); lo.setEffectiveWeight(w); }, piernas(w) { lo.setEffectiveWeight(w); } }; };
  }
  // zancada natural de cada caminata (yd por vuelta): lo que recorre el pie que pisa, medido en el modelo ya escalado
  function naturales({ T, accs, mixer, raiz, hueso, Y, id }) {
    const pies = [hueso.FootL, hueso.FootR]; if (pies.some(h => !h)) return; const cero = () => { for (const q of T) { q.rep?.a.setEffectiveWeight(0); q.and?.a.setEffectiveWeight(0); } for (const q of accs) q.a.setEffectiveWeight(0); }, ya = new Map();
    for (const q of T) if (q.and?.a.piernas) { const n = q.s.andar || 'Walk'; if (!ya.has(n)) { cero(); q.and.a.setEffectiveWeight(1); const N = 48, F = [[], []]; for (let i = 0; i < N; i++) { q.and.a.time = q.and.d * i / N; mixer.update(0); raiz.updateMatrixWorld(true); pies.forEach((h, k) => F[k].push(raiz.worldToLocal(h.getWorldPosition(V3())))); }
        const v = []; for (const f of F) { const y = f.map(p => p.y), lo = Math.min(...y), hi = Math.max(...y); f.forEach((p, i) => { const d = f[(i + 1) % N].x - p.x; if (p.y < lo + .25 * (hi - lo) && d < 0) v.push(-d * N); }); } v.sort((a, b) => a - b); ya.set(n, v.length ? v[v.length >> 1] / Y : 0); console.log(`[mundo] ZANCADA ${id} ${n}: ${ya.get(n).toFixed(2)} yd`); }
      q.nat = ya.get(n); } cero(); }
  // el paso que pide la toma, sin pasar del natural; si es más corto, la pierna abre menos (mezcla con el reposo) y el pie no patina
  const pisa = q => q.nat ? Math.min(q.s.zancada || 2.35, q.nat) : q.s.zancada || 2.35, abre = q => q.nat && (!q.s.reposo || /Stand/.test(q.s.reposo)) ? Math.max(.4, pisa(q) / q.nat) : 1;
  // después de repartir los pesos de siempre: las piernas caminan en cuanto hay avance, haga lo que haga el torso
  function pesaPiernas(accs, tramos, wA, t) {      // tramos: [[q, k, w], …] (k = mezcla entre tramos)
    const sv = x => (x = Math.min(1, Math.max(0, x)), x * x * (3 - 2 * x)), an = (q, z) => sv(q.vel(z) / .35);      // al llegar, el último paso se cierra en .45 s en vez de cortarse
    const P = tramos.map(([q, k, w]) => { const fi = q.and ? q.s.camina.at(-1)[0] : 0; return [q, k, q.and ? Math.max(w, an(q, t), t > fi - .05 ? an(q, fi - .15) * (1 - sv((t - fi + .05) / .45)) : 0) : 0]; }); let anda = 0; for (const [q, k, w] of P) anda += k * w; if (anda <= 0) return;
    for (const q of accs) q.a.piernas?.(q.w * (1 - anda));
    for (const [q, k, w] of P) { const a = abre(q); q.and?.a.piernas?.(w * k * a); q.rep?.a.piernas?.(k * ((1 - w) * (1 - wA) + w * (1 - a))); }
  }
  // cuánto patina el pie que pisa (yd/s), para comparar antes y después
  function patina({ posa, pies, raiz, Y, tramos, id, V3: _ }) {
    for (const s of tramos) if (s.camina) { const a = s.camina[0][0] + .3, b = s.camina.at(-1)[0] - .3; let n = 0, m = 0, peor = 0, ant = null, abre = 0; if (b - a < .3) continue;
      for (let t = a; t < b; t += 1 / 60) { posa(t); raiz.updateMatrixWorld(true); const p = pies.map(h => h.getWorldPosition(V3())); abre = Math.max(abre, Math.hypot(p[0].x - p[1].x, p[0].z - p[1].z) / Y); if (ant) { const v = Math.min(...[0, 1].map(i => Math.hypot(p[i].x - ant[i].x, p[i].z - ant[i].z))) / Y * 60; m += v; n++; peor = Math.max(peor, v); } ant = p; }
      console.log(`[mundo] PIES ${id} ${a.toFixed(1)}-${b.toFixed(1)}: patina ${(m / n).toFixed(2)} yd/s (peor ${peor.toFixed(2)}), zancada ${abre.toFixed(2)} yd`); } }
  // --------------------------------------------------------------------------------------------------------------- MANOS
  // lleva: [{ gltf | papel, …, agarra: { modo, mano: 'R', punto: [x, y, z] del objeto que queda dentro del puño, eje: [x, y, z] del mango en el
  //   objeto (hacia el pulgar), cara: [x, y, z] del objeto hacia los nudillos, cierra: 0-1, gira: ° alrededor del mango } }]
  //   puno    empuñado: el mango sigue al puño (cuchillo, espada, pala al costado)
  //   cuelga  de un asa: el objeto cuelga a plomo del puño (farol, bolsa)
  //   apoya   clavado en el suelo: la mano va al mango, no el mango a la mano. en: [frente, alto, lado] yd del cuerpo, inclina: [° al frente, ° al lado]
  //   pinza   hoja tomada por la orilla entre pulgar e índice; sigue la línea de los dedos
  // y con E.manos las hojas de `entre` se toman con las yemas y los dedos cerrados, no con las muñecas.
  const DEDOS = ['IndexFinger', 'MiddleFinger', 'RingFinger', 'PinkyFinger'];
  function creaManos({ hueso, clip, raiz, Y, scene }) {
    const lado = {}; for (const z of ['L', 'R']) { const b = DEDOS.map(n => hueso[n + z]), p = DEDOS.map(n => hueso[n.replace('Finger', 'FingerTip') + z]), T = hueso['Thumb' + z], Tp = hueso['ThumbTip' + z]; if (b.some(h => !h) || p.some(h => !h) || !T || !Tp || !hueso['Hand' + z]) continue;
      const todos = [...b, ...p, T, Tp], cierra = new Map(); for (const h of todos) { const tr = clip?.tracks.find(x => x.name === h.name + '.quaternion'); if (tr) cierra.set(h, Q4().fromArray(tr.values, tr.values.length - 4)); }
      lado[z] = { b, p, T, Tp, m: hueso['Hand' + z], brazo: ['Arm', 'Elbow', 'Hand'].map(n => hueso[n + z]), todos, cierra }; }
    const P = h => h.getWorldPosition(V3()), media = L => L.reduce((a, h) => a.add(P(h)), V3()).multiplyScalar(1 / L.length), ort = (v, n) => v.addScaledVector(n, -v.dot(n)).normalize();
    const cierraMano = (q, k, kp = k) => { for (const h of q.todos) { const c = q.cierra.get(h); if (c) h.quaternion.slerp(c, h === q.T || h === q.Tp ? kp : k); } q.m.updateMatrixWorld(true); };
    // el puño: K = del meñique al índice (eje del mango), F = de la muñeca a los nudillos, N = hacia la palma, C = el hueco donde va el mango
    const puno = q => { const B = media(q.b), T = media(q.p), W = P(q.m), K = P(q.b[0]).sub(P(q.b[3])).normalize(), F = ort(B.clone().sub(W), K), N = V3().crossVectors(K, F); if (N.dot(T.clone().sub(B)) < 0) N.negate(); return { W, K, F, N, C: B.clone().lerp(T, .55).addScaledVector(N, .012 * Y) }; };
    const yema = (a, b) => { const p = P(a), q = P(b); return q.add(q.clone().sub(p).multiplyScalar(.75)); }, pinza = q => yema(q.T, q.Tp).lerp(yema(q.b[0], q.p[0]), .5);
    // la hoja pasa por C con normal z (hacia quien lee): los cuatro dedos se acuestan detrás y el pulgar queda delante; ninguno la atraviesa
    // la yema de verdad: el centro de la piel que mueve cada hueso de punta (el hueso no dice hacia dónde sigue el dedo)
    const carne = new Map(); { const T = new Map(Object.values(lado).flatMap(q => q.p).map(h => [h, { n: 0, c: V3(), p: new Map() }])), v = V3(); 
      const mira = m => { if (!m.isSkinnedMesh) return; const B = m.skeleton.bones, I = m.geometry.attributes.skinIndex, W = m.geometry.attributes.skinWeight, p = m.geometry.attributes.position; if (!B.some(b => T.has(b))) return;
        for (let i = 0; i < I.count; i++) for (let c = 0; c < 4; c++) if (W.getComponent(i, c) > .5) { const k = I.getComponent(i, c), o = T.get(B[k]); if (o) { o.n++; o.c.add(v.fromBufferAttribute(p, i).applyMatrix4(m.skeleton.boneInverses[k])); o.p.set(v.toArray().map(x => x.toFixed(3)).join(), v.clone()); } } };
      let r0 = Object.values(lado)[0]?.m; while (r0?.parent) r0 = r0.parent; r0?.traverse(mira); for (const [h, o] of T) if (o.n) carne.set(h, { c: o.c.multiplyScalar(1 / o.n), p: [...o.p.values()] }); }
    const ASOMA = .008, punta = (b, p) => { const c = carne.get(p); return c ? p.localToWorld(c.c.clone()) : yema(b, p); }, grosor = (b, p, z) => { const c = carne.get(p); if (!c) return .022 * Y; const m = punta(b, p).dot(z), v = V3(); return Math.max(...c.p.map(x => p.localToWorld(v.copy(x)).dot(z))) - m; };
    const recuesta = (q, C, z, curva = 0) => { const gira = (h, fin, lim, sg) => { const a = P(h), v = fin().sub(a), l = v.length(), hoy = v.dot(z) / l, x = sg * (lim - a.clone().sub(C).dot(z)) / l; if (l < 1e-6 || hoy * sg >= x) return; const A = V3().crossVectors(v, z); if (A.lengthSq() < 1e-12) return;
        const ang = Math.asin(Math.min(1, Math.max(-1, hoy))) - Math.asin(Math.min(.97, Math.max(-.97, x * sg))), w = Q4().setFromAxisAngle(A.normalize(), -Math.min(1.7, Math.max(-1.7, ang))), pa = h.parent.getWorldQuaternion(Q4()); h.quaternion.premultiply(pa.clone().invert().multiply(w).multiply(pa)); h.updateMatrixWorld(true); };
      const r = .022 * Y; C = C.clone().addScaledVector(z, ASOMA * Y); for (let i = 0; i < 4; i++) { gira(q.b[i], () => P(q.p[i]), -r, -1); for (let n = 0; n < 3; n++) { const g = -grosor(q.b[i], q.p[i], z) - .003 * Y - curva; gira(q.p[i], () => punta(q.b[i], q.p[i]), g, -1); gira(q.b[i], () => punta(q.b[i], q.p[i]), g, -1); } } gira(q.T, () => P(q.Tp), .014 * Y, 1); return C; };
    const base = (a, b) => { const x = a.clone().normalize(), y = ort(b.clone(), x); return M4().makeBasis(x, y, V3().crossVectors(x, y)); };
    const cosas = [];
    const toma = (g, q) => { scene.add(g); g.position.set(0, 0, 0); g.quaternion.identity(); g.scale.setScalar(1); g.updateMatrixWorld(true); const malla = g.children.find(x => !x.isLight) || g, caja = new THREE.Box3().setFromObject(malla), m = caja.getCenter(V3());
      for (const x of g.children) if (x.isLight) x.position.copy(m);      // la luz y su resplandor, en el centro del farol
      cosas.push({ g, malla, largo: q.agarra.modo === 'cuelga' ? (caja.max.y - caja.min.y) * Y * (q.esc || 1) : 0, a: q.agarra, de: q.de ?? -1e9, h: q.a ?? 1e9, s: Y * (q.esc || 1), papel: q.papel }); };
    const pon = (c, eje, cara, C, punto) => { const A = c.a, e = V3(...(A.eje || (c.papel ? [0, 1, 0] : [1, 0, 0]))), f = V3(...(A.cara || (c.papel ? [0, 0, 1] : [0, 1, 0]))), r = base(eje, cara).multiply(base(e, f).invert()), q = Q4().setFromRotationMatrix(r);
      if (A.gira) q.premultiply(Q4().setFromAxisAngle(eje.clone().normalize(), A.gira * Math.PI / 180));
      const p = V3(...(A.punto || punto || (c.papel ? [0, c.papel[1] / 2 - .035, 0] : [0, 0, 0]))).multiplyScalar(c.s).applyQuaternion(q); c.g.quaternion.copy(q); c.g.scale.setScalar(c.s); c.g.position.copy(C).sub(p); c.g.updateMatrixWorld(true); };
    const vis = (v, t) => { for (const c of cosas) c.g.visible = v && t >= c.de && t < c.h; };
    // lo que cuelga (farol) no se mete en las piernas: se mece alrededor de la mano hasta librar muslos y espinillas
    const PIERNA = ['L', 'R'].flatMap(z => [[`EXP_${z}1_Leg1Twist1`, `EXP_${z}1_Leg2Twist1`], [`EXP_${z}1_Leg2Twist1`, 'Foot' + z]]).filter(p => p.every(n => hueso[n]));
    const cuelga = (c, up, fr, q, alcanza) => { let C = puno(q).C; const largo = c.largo ||= new THREE.Box3().setFromObject(c.malla).getSize(V3()).y || .5 * Y, rr = (c.a.libra ?? .24) * Y, libre = C0 => { const M = C0.clone().addScaledVector(up, -largo * .6), M0 = M.clone();
        for (let i = 0; i < 6; i++) { let peor = null; for (const [a, b] of PIERNA) { const p = P(hueso[a]), d = P(hueso[b]).sub(p), k = Math.min(1, Math.max(0, M.clone().sub(p).dot(d) / d.lengthSq())), v = M.clone().sub(p.addScaledVector(d, k)), l = v.length(); if (l < rr && (!peor || l < peor.l)) peor = { v, l }; }
          if (!peor) break; const v = peor.v.setY(0); if (v.length() < .02 * Y) v.copy(C0).sub(raiz.position).setY(0); M.addScaledVector(v.normalize(), rr - peor.l + .01 * Y); } return M.sub(M0); };
      // primero se aparta la mano; lo que falte lo pone el vaivén, sin pasar de 14°
      const d = libre(C), l = d.length(); if (l > .02 * Y) { alcanza(q.brazo, P(q.m).add(d.clone().multiplyScalar(Math.min(1, .32 * Y / l)))); C = puno(q).C; }
      const r = libre(C).clampLength(0, largo * .6 * .25); pon(c, up.clone().multiplyScalar(largo * .6).sub(r).normalize(), fr, C); };
    function aplica(t, alcanza) { for (const c of cosas) { if (!c.g.visible) continue; const A = c.a, q = lado[A.mano || 'R']; if (!q) continue; const r = raiz.rotation.y, fr = V3(Math.cos(r), 0, -Math.sin(r)), la = V3(Math.sin(r), 0, Math.cos(r)), up = V3(0, 1, 0);
      cierraMano(q, A.cierra ?? (A.modo === 'pinza' ? .62 : 1), A.pulgar ?? A.cierra ?? (A.modo === 'pinza' ? .8 : 1));
      if (A.en) { const [x, y, z] = A.en, [i, j] = A.inclina || [0, 0], eje = up.clone().applyAxisAngle(la, -i * Math.PI / 180).applyAxisAngle(fr, j * Math.PI / 180), meta = raiz.position.clone().addScaledVector(fr, x * Y).addScaledVector(up, y * Y).addScaledVector(la, z * Y);
        const u = puno(q), dir = fr.clone().applyAxisAngle(up, (A.muneca ?? 25) * ((A.mano || 'R') === 'R' ? 1 : -1) * Math.PI / 180), giro = Q4().setFromRotationMatrix(base(eje, dir).multiply(base(u.K, u.F).invert())), qm = giro.clone().multiply(q.m.getWorldQuaternion(Q4()));
        alcanza(q.brazo, meta.clone().sub(u.C.clone().sub(u.W).applyQuaternion(giro))); q.m.quaternion.copy(q.m.parent.getWorldQuaternion(Q4()).invert().multiply(qm)); q.m.updateMatrixWorld(true); }
      const u = puno(q);
      if (A.modo === 'cuelga') cuelga(c, up, fr, q, alcanza); else if (A.modo === 'pinza') { const C = pinza(q), H = hueso.Head ? P(hueso.Head).sub(C).setY(0) : fr.clone().negate(); if (H.length() < .05 * Y) H.copy(fr).negate(); H.normalize().addScaledVector(up, A.tumba ?? .45).normalize(); const z = (A.mano || 'R') === 'R' ? 1 : -1; const C1 = c.papel ? recuesta(q, C, H) : C; pon(c, ort(up.clone(), H), H, C1, c.papel ? [z * c.papel[0] * .22, -c.papel[1] / 2 + .04, 0] : null); } else pon(c, u.K, u.F, u.C); } }
    return { lado, huesos: [...new Set(Object.values(lado).flatMap(q => [...q.todos, ...q.brazo]))].filter(Boolean), toma, vis, aplica, pinza, recuesta, cierraMano, hay: () => cosas.length };
  }
  return { parteCuerpo, naturales, pisa, pesaPiernas, patina, creaManos };
}
