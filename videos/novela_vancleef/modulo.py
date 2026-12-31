# -*- coding: utf-8 -*-
"""python modulo.py → capas_vancleef.js: copia de nucleo/atlas3d/capas_novela2.js con lo que pide este capítulo (no se toca el kit)
  puertas  hojas con bisagra  {id, u, v, yg, giro, hojas: [{gltf, u, v, yg, abre: ±1, eje: [x, y, z], op: [[t, grados], …]}], esc}
  dados    ruedan sin patinar hasta quedar con la cara pedida arriba  {lista: [{gltf, r, t0, t1, va: [[u, v], [u, v]], q: [x, y, z, w], yg, brinca}]}
  actor.toca  la mano llega a un hueso de otro, a la orilla de una puerta o a un dado: [{mano: 'R', a: id, hueso, corre: [x, y, z] | puerta: [id, hoja, alto 0-1] | dado: [id, n], cierra, palma: yd, apunta: [x, y, z] (hacia dónde miran los dedos, en el marco del otro), op: [[t, 0-1], …]}]
  actor.prenda  piezas que se ponen o se quitan en escena: [[regex del nombre, de, a], …] (fuera de ese rato no se ven)
  actor.cara 'seria'  los huesos del rostro se quedan en el gesto base del modelo (sin la sonrisa de la animación de reposo); párpados y quijada siguen vivos"""
import os
A = os.path.dirname(os.path.abspath(__file__)); s = open(os.path.join(A, "../../nucleo/atlas3d/capas_novela2.js"), encoding="utf8").read()
def cambia(s, a, b): assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
s = cambia(s, "  const A = {}, golpes = [],", "  const PU = {}, DA = {}, A = {}, golpes = [],")
s = cambia(s, "const limpios = [...new Set([...(MN?.huesos || []),", "const limpios = [...new Set([...(MN?.huesos || []), ...(c.toca || []).flatMap(q => ['Arm', 'Elbow', 'Hand'].map(n => hueso[n + q.mano])),")
s = cambia(s, "      MN?.aplica(t, alcanza);\n", """      for (const q of c.toca || []) { const k = suave(clamp(claves(q.op, t, 0))); if (k <= 0) continue; const br = ['Arm', 'Elbow', 'Hand'].map(n => hueso[n + q.mano]), m = q.puerta ? PU[q.puerta[0]].orilla(q.puerta[1], q.puerta[2], t) : q.dado ? DA[q.dado[0]].donde(q.dado[1], t) : A[q.a].hueso[q.hueso].getWorldPosition(V3());
        const r = q.puerta || q.dado ? raiz.rotation.y : A[q.a].raiz.rotation.y; if (q.corre) m.add(V3(...q.corre).multiplyScalar(Y).applyAxisAngle(V3(0, 1, 0), r)); const h0 = br[0].getWorldPosition(V3()), w0 = br[2].getWorldPosition(V3()); m.addScaledVector(h0.sub(m).normalize(), (q.palma ?? .1) * Y);
        if (!q.dicho && k > .98) { q.dicho = 1; const L = br[0].getWorldPosition(V3()).distanceTo(br[1].getWorldPosition(V3())) + br[1].getWorldPosition(V3()).distanceTo(w0), D = br[0].getWorldPosition(V3()).distanceTo(m); console.log(`[mundo] TOCA ${c.id} ${q.mano} t=${t.toFixed(2)}: brazo ${(L / Y).toFixed(2)} yd, meta a ${(D / Y).toFixed(2)}${D > L ? ' NO LLEGA' : ''}`); }
        alcanza(br, w0.lerp(m, k)); const dm = hueso['MiddleFinger' + q.mano]; if (q.apunta && dm) { raiz.updateMatrixWorld(true); const hq = br[2].getWorldQuaternion(Q4()), d0 = dm.getWorldPosition(V3()).sub(br[2].getWorldPosition(V3())).normalize(), d1 = V3(...q.apunta).normalize().applyAxisAngle(V3(0, 1, 0), r), g = Q4().slerp(Q4().setFromUnitVectors(d0, d1), k); br[2].quaternion.copy(br[2].parent.getWorldQuaternion(Q4()).invert().multiply(g).multiply(hq)); br[2].updateMatrixWorld(true); }
        if (q.cierra != null && MN?.lado[q.mano]) MN.cierraMano(MN.lado[q.mano], q.cierra * k); }
      MN?.aplica(t, alcanza);
""")
s = cambia(s, "    api.colgarAdjuntos(obj, c);\n", "    const prendas = (c.prenda || []).map(([r, de, a]) => { const m = []; obj.traverse(o => { if (o.isMesh && new RegExp(r, 'i').test(o.name)) m.push(o); }); console.log(`[mundo] PRENDA ${c.id} ${r}: ${m.length} mallas`); return { m, de, a: a ?? 1e9 }; });\n    api.colgarAdjuntos(obj, c);\n")
s = cambia(s, "      for (const o of armas) o.visible = t < c.sueltaArma;", "      for (const p of prendas) for (const o of p.m) o.visible = t >= p.de && t < p.a;\n      for (const o of armas) o.visible = t < c.sueltaArma;")
s = cambia(s, "    if (quij) { qCierra = quij.quaternion.clone();", "    const seria = []; if (c.cara === 'seria' && cab) cab.traverse(o => { if (o !== cab && (o.isBone || /^bone_/.test(o.name)) && !/EyeLid|Jaw/.test(o.name)) seria.push([o, o.position.clone(), o.quaternion.clone(), o.scale.clone()]); });\n    if (quij) { qCierra = quij.quaternion.clone();")
s = cambia(s, "      if (quij && qAbre) { const B = c.boca;", "      for (const [o, p, q, e] of seria) { o.position.copy(p); o.quaternion.copy(q); o.scale.copy(e); }\n      if (quij && qAbre) { const B = c.boca;")
s = cambia(s, "  return { llano: capaLlano,", """  async function capaPuertas(c) {
    const Y = yd(), P = PU[c.id] = { h: [] };
    for (const q of c.hojas) { const m = SkeletonUtils.clone((await carga(q.gltf)).scene), base = new THREE.Group(), g = new THREE.Group(); g.add(m); base.add(g); base.position.copy(punto(q.u, q.v, q.yg)); base.rotation.y = (c.giro || 0) * GR; base.scale.setScalar(Y * (c.esc || 1)); m.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; o.material.metalness = 0; } }); scene.add(base); base.updateMatrixWorld(true);
      const caja = new THREE.Box3(); m.traverse(o => { if (o.isMesh) { o.geometry.computeBoundingBox(); caja.union(o.geometry.boundingBox); } }); P.h.push({ g, base, q, caja, eje: V3(...(q.eje || [0, 1, 0])).normalize() }); }
    const pon = P.pon = t => { for (const h of P.h) { h.g.quaternion.setFromAxisAngle(h.eje, h.q.abre * claves(h.q.op, t, 0) * GR); h.base.updateMatrixWorld(true); } };
    P.orilla = (i, a, t) => { pon(t); const h = P.h[i], b = h.caja, z = Math.abs(b.max.z) > Math.abs(b.min.z) ? b.max.z : b.min.z; return h.g.localToWorld(V3((b.max.x) * a, b.max.y * a, z)); };
    actualizables.push(pon);
  }
  async function capaDados(c) {
    const Y = yd(), L = []; DA[c.id] = { donde: (n, t) => { L[n].pon(t); return L[n].g.position.clone(); } };
    for (const q of c.lista) { const g = SkeletonUtils.clone((await carga(q.gltf)).scene), pts = []; g.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; o.material.metalness = 0; const p = o.geometry.attributes.position; for (let i = 0; i < p.count; i++) pts.push(V3().fromBufferAttribute(p, i)); } }); scene.add(g);
      const a = punto(...q.va[0], q.yg), b = punto(...q.va[1], q.yg), d = b.clone().sub(a).setY(0), D = d.length(); d.normalize(); const eje = V3().crossVectors(V3(0, 1, 0), d), qf = Q4().fromArray(q.q), giro = Q4(), v = V3(), r = q.r * Y;
      const x = { g, pon: t => { g.visible = t >= q.t0; const f = clamp((t - q.t0) / (q.t1 - q.t0)), falta = Math.pow(1 - f, 2.1) * D, y0 = api.E._mundoYG(q.yg); g.position.copy(b).addScaledVector(d, -falta); giro.setFromAxisAngle(eje, -falta / (r * .92)); g.quaternion.copy(giro).multiply(qf); g.scale.setScalar(r);
        let m = 1e9; for (const p of pts) { v.copy(p).applyQuaternion(g.quaternion); if (v.y < m) m = v.y; } const brinco = (q.brinca ?? .16) * Y * Math.pow(1 - f, 2) * Math.abs(Math.cos(f * f * 9 + (q.fase || 0))); g.position.y = piso(g.position.x, g.position.z, y0) - m * r + brinco; } }; L.push(x); actualizables.push(x.pon); }
  }
  return { puertas: capaPuertas, dados: capaDados, llano: capaLlano,""")
s = cambia(s, "golpes.push({ t: c.t, fuerza: f });", "golpes.push({ t: c.t, fuerza: f * (c.sacude ?? 1) });")      # con la cámara pegada a una rendija, la sacudida entera asoma medio cuarto
s = cambia(s, "g.visible = t >= q.t0;", "g.visible = t >= (q.desde ?? q.t0);")      # el dado ya viene rodando, pero no se ve antes del corte
# 26-dic: huesos de los niños (Forearm) y del tauren, y manos incompletas (dedos.js)
s = cambia(s, "hueso[o.name.slice(5)] = o; });", "hueso[o.name.slice(5)] = o; }); "+"for (const z of ['L', 'R']) hueso['Elbow' + z] ||= hueso['Forearm' + z]; hueso.SpineUp ||= hueso.Chest; dedosDe(THREE, obj, hueso);")
s = s.replace("export function registrar", open(os.path.join(A, "dedos.js"), encoding="utf8").read() + "export function registrar", 1)
i = s.index("import "); s = "// GENERADO por videos/novela_vancleef/modulo.py desde nucleo/atlas3d/capas_novela2.js: no editar a mano\n" + s
open(os.path.join(A, "capas_vancleef.js"), "w", encoding="utf8", newline="\n").write(s); print("capas_vancleef.js", len(s) // 1000, "kB")
