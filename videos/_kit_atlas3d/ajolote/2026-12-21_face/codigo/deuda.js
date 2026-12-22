// Prueba del Ajolote: la frase REAL de jch_gobernadores_zac (alonso_0, 32.4-40.8 s) contada con el kit Face 3D.
// 1 moneda = lo que se debía en 2010 (650 millones). 8,200 / 650 = 12.6 monedas: el «por doce» se cuenta con los ojos.
export async function montar({ F, P, esc, cam, ui, voz }) {
  const { THREE, pr, eio, entre, rebote, COL } = F, { w } = voz, k = 'alonso_0', a = '/videos/jch_gobernadores_zac/', td = w(k, 'multiplico'), t12 = w(k, 'doce'), t65 = w(k, 'seiscientos'), t8 = w(k, 'mas'), tPob = w(k, 'bajo');
  const feria = P.feria(esc, { ancho: 30 }), foto = await F.textura(a + 'fuente/caras/alonso_orig.jpg'), r = foto.image.height / foto.image.width, ca = P.cartel(foto, { an: 2.7, pw: foto.image.width, ph: foto.image.height, pata: 1.6, brillo: 1 }); ca.position.set(0, 1.6 + 1.35 * r, -1.2); esc.add(ca); const c2 = P.cartel(foto, { an: 1.5, pw: foto.image.width, ph: foto.image.height, pata: 2.6, brillo: 1 }); c2.position.set(-23.5, 2.6 + .75 * r, -2.2); esc.add(c2);
  const m1 = P.monedas(1, () => COL.verde), m2 = P.monedas(13, () => COL.oro); m1.scale.setScalar(1.7); m2.scale.setScalar(1.7); m1.position.set(-23.5, .5, 0); m2.position.set(-20.6, .5, 0); esc.add(m1, m2); m2.children[12].scale.y = .6;
  for (const x of [-23.5, -20.6]) P.malla(new THREE.CylinderGeometry(1.25, 1.35, .5, 40), P.barro('#7a2038'), x, .25, 0, esc);
  const K = [{ t: 0, p: [0, 3.9, 9.6], m: [0, 3.7, -1] }, { t: td - .4, d: 1, p: [-22.3, 3.2, 13.6], m: [-22.05, 2.65, 0], f: 40 }, { t: t12 - .5, d: 1.5, p: [-21.8, 3.6, 14.2], m: [-22.05, 2.6, 0], f: 40 }];
  const T = t => t;
  return { dur: voz.dur, cuadro(t) {
    F.camara(cam, K, t); feria.mueve(t); feria.sol.position.x = cam.position.x - 6; feria.sol.target.position.x = cam.position.x; m1.mueve(t, td - .1, .1); m2.mueve(t, td + .25, .085);
    ui.titulo('MIGUEL ALONSO', 270, t, .1, td - .2, { tam: 128, col: COL.oro }); ui.placa('PRI · 2010-2016', 395, t, .4, td - .2, { fondo: '#0e6b3c' }); ui.titulo('POBREZA: BAJÓ', 1330, t, tPob - .1, td - .2, { tam: 104, col: '#4be08e', x: 490, max: 800 }); ui.placa('60.2 % → 52.3 %'.replace('→', 'a'), 1445, t, tPob + .3, td - .2, { x: 490 }); ui.fuente('Pobreza 2010-2014: CONEVAL · Foto: Wikimedia Commons', t, tPob, td - .2);
    ui.titulo('LA DEUDA', 260, t, td, t12 - .15, { tam: 150 }); ui.titulo('× 12'.replace('×', 'POR'), 270, t, t12 - .05, 1e9, { tam: 190, col: COL.oro }); ui.placa('Deuda del estado · Miguel Alonso, PRI', 410, t, td + .15, 1e9);
    if (t > td) { const [x, y] = F.aPantalla(new THREE.Vector3(-23.5, 1.0, .8), cam); ui.placa('2010 · 650 millones', y - 70, t, td + .1, 1e9, { x: Math.max(x, 290), tam: 38, fondo: '#0e6b3c' }); }
    if (t > t12 - .2) { const [x, y] = F.aPantalla(new THREE.Vector3(-20.6, 4.4, .8), cam); ui.placa('2016 · 8,200 millones', y - 60, t, t12, 1e9, { x: Math.min(x, 740), tam: 42, fondo: COL.rojo }); }
    ui.fuente('Deuda: Sría. de Finanzas de Zacatecas (2010) y SHCP (4T-2016)', t, td + .2, 1e9);
  } };
}
