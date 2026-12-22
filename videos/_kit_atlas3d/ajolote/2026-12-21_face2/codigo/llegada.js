// Prueba 2: «llegó por aire» sobre Juchipila con sus calles reales.
export async function montar({ F, CA, esc, cam, ui, voz, mo }) {
  const { pr, eio, eo, mez, COL } = F, { w } = voz, k = 'gancho_0'; cam.near = .1; cam.far = 700; mo.fin.uniforms.vi.value = .28; mo.fin.uniforms.br.value = .5;
  const M = await CA.mundo(esc, 'juchi', { f0: 40, f1: 130 }), T = CA.traza(M); CA.monte(M, T, { n: 7000, e: .9, libre: .3, pinos: 9, evita: [[T.campo.x, T.campo.z, 1.7]] }); const he = CA.helicoptero(), po = CA.polvo(esc, 40, '#dcc79c', .9), ca = T.campo; esc.add(he); he.scale.setScalar(.62);
  const tC = w(k, 'no'), tA = w(k, 'llego', 1), foco = CA.V3(), y0 = M.H(0, 0);
  return { dur: 6.7, mira: () => ({ heli: F.aPantalla(he.position.clone().setY(he.position.y + .5), cam).map(Math.round), campo: F.aPantalla(ca.clone(), cam).map(Math.round) }), cuadro(t) {
    const b = eio(pr(t, tC - .3, 1.9)), q = eio(pr(t, tC - .6, 3.2)), h = he.position; h.set(ca.x + mez(5, 0, q), ca.y + mez(6.5, .03, eio(pr(t, tC - .3, 3.5))), ca.z - mez(15, 0, q)); he.rotation.set(-.12 * (1 - q), Math.atan2(-5, 15) + .9 * q, .1 * (1 - q), 'YXZ'); he.mueve(t); po.mueve(t, (ta, i) => { const a = F.azar(i) * 6.28; return { p: CA.V3(ca.x + Math.cos(a) * 1.1, ca.y, ca.z + Math.sin(a) * 1.1), k: Math.max(0, pr(ta, tA - .5, 1)) * .9 }; }, .9);
    const g = .35 + t * .075, P1 = [Math.sin(g) * 17, y0 + 9 - t * .5, Math.cos(g) * 17], P2 = [ca.x - 3.6, ca.y + 3.3, ca.z + 6.2], f = i => mez(P1[i], P2[i], b); cam.position.set(f(0), f(1), f(2)); foco.set(mez(0, (ca.x + h.x) / 2, b), mez(y0 + .8, ca.y * .45 + h.y * .55 + .2, b), mez(0, (ca.z + h.z) / 2, b)); cam.fov = 42; cam.updateProjectionMatrix(); cam.lookAt(foco); M.mueve(t, foco, 17);
    ui.placa('Jueves 10 de diciembre', 270, t, .35, 1e9, { tam: 48 }); ui.titulo('POSADA EN', 380, t, w(k, 'vino'), tC, { tam: 120 }); ui.titulo('JUCHIPILA', 510, t, w(k, 'juchipila'), tC, { tam: 150, col: COL.oro }); ui.titulo('¡POR AIRE!', 1340, t, w(k, 'aire') - .1, 1e9, { tam: 170, col: COL.oro, x: 485, max: 800 }); ui.fuente('Calles reales · casas y árboles de maqueta', t, .3, 1e9);
  } };
}
