// Reel «cartel de la Feria de Juchipila 2027» con el kit Face 3D. Todo cuelga de la palabra que lo nombra (voz.w).
// Estaciones: cartel x=0 · teatro x=-20 · monedas x=-34 · ruedo x=20 · martillo x=9.
const OF = { 16: [78, 415, 432, 748], 17: [452, 440, 808, 748], 18: [812, 440, 1168, 748], 19: [1176, 415, 1530, 748], 20: [95, 765, 434, 1122], 21: [408, 755, 872, 1122], 22: [836, 755, 1182, 1122], 23: [1205, 775, 1542, 1122], 24: [72, 1142, 466, 1486], 25: [476, 1140, 828, 1486], 26: [792, 1186, 1208, 1486], 27: [1208, 1182, 1548, 1486], 28: [52, 1500, 438, 1826], 29: [468, 1495, 828, 1826], 30: [848, 1500, 1192, 1826], 31: [1162, 1532, 1562, 1826] };
const FA = { ms: [80, 445, 432, 716], ju: [452, 440, 800, 716], ca: [1206, 785, 1545, 1096], d26: [800, 1180, 1190, 1452], d28: [1205, 1180, 1550, 1452], pu: [55, 1530, 440, 1792] };

export async function montar({ F, P, esc, cam, ui, base, mo, voz }) {
  const { THREE, pr, eio, eo, cl, mez, entre, rebote, COL } = F, { w, T0, T1, escenas: ES } = voz;
  const dur = voz.dur + 1.6, sfx = [], S = (n, t, v = -21) => sfx.push({ n, t: +t.toFixed(3), v });
  const [tof, tfa, sArr, tBely, tCami] = await Promise.all([F.textura(base + 'fuente/cartel_x.jpg'), F.textura(base + 'fuente/falso_x.jpg'), F.silueta(base + 'fuente/sil/s21.png', 3.1), F.textura(base + 'fuente/bely.jpg'), F.textura(base + 'fuente/camila_cara.jpg')]);
  const feria = P.feria(esc, { ancho: 56 });
  // ---- cartel
  const Y0 = 4.35, of = P.cartel(tof, { pw: 1636, ph: 2048, pata: 1.7 }); of.position.set(0, Y0, 0); esc.add(of);
  const fa = P.cartel(tfa, { pw: 1635, ph: 2048, marco: null }); fa.position.set(0, Y0 + of.userData.al / 2, .1); fa.hoja.position.y = -of.userData.al / 2; esc.add(fa);   // pivote arriba: se desprende
  const pt = (b, o = of) => { const c = o.cel(b); return [c.x, Y0 + c.y]; };
  // ---- teatro
  const te = P.teatro(); te.position.set(-20, 0, -2); esc.add(te);
  const mesas = []; for (let i = 0; i < 6; i++) { const m = P.mesa(); m.position.set(-20 + (i % 3 - 1) * 2.1, 0, .9 + Math.floor(i / 3) * 2.1); esc.add(m); mesas.push([m, m.position.clone(), (i % 3 === 1 ? (i < 3 ? -1 : 1) : i % 3 - 1), i]); }
  // ---- ruedo y su gente
  const ru = P.ruedo(); ru.position.set(20, 0, -3); esc.add(ru); sArr.position.set(20, 1.75, -3); sArr.userData.cara.material.color.setScalar(.95); esc.add(sArr);
  const bol = P.boleto('LA ARROLLADORA', '$ ¿?'), bo2 = P.boleto('DESDE · MAYO 2026', '$600', { col: '#9be7dd' }); esc.add(bol, bo2); const jue = P.hojaCal('ENERO', '21', 'JUEVES'), vie = P.hojaCal('ENERO', '22', 'VIERNES 7 AM', '#1f6fd6'); esc.add(jue, vie);
  const caido = P.gente(1, (i, t) => ({ x: 0, z: 0, ry: 0, br: 0 }), { sombrero: 1 }); esc.add(caido);
  // ---- hojas de la feria pasada
  const h = { i6: P.hojaCal('ENE 2026', '30', 'INSPECTOR'), i7: P.hojaCal('ENE 2027', '28', 'INSPECTOR', '#e01e79'), s6: P.hojaCal('ENE 2026', '23', 'SAGITARIOS'), s7: P.hojaCal('ENE 2027', '22', 'SAGITARIOS', '#e01e79') }; Object.values(h).forEach(x => esc.add(x));
  const sBely = P.cartel(tBely, { an: 2.5, pw: 764, ph: 1050, marco: null, brillo: 1 }); esc.add(sBely);
  const cami = P.cartel(tCami, { an: 3, pw: 910, ph: 990, pata: .5, brillo: .95 }); esc.add(cami);
  // ---- dinero: 45 monedas de 100 mil en dos pilas: 20 del municipio y 25 del patronato
  const mon = new THREE.Group(), mA = P.monedas(20, () => COL.turq), mB = P.monedas(25, () => COL.oro); for (const [m, x] of [[mA, -35.75], [mB, -34.05]]) { m.scale.set(1.12, .9, 1.12); m.position.set(x, .3, 0); mon.add(m); } esc.add(mon);
  const ped = new THREE.Group(); for (const x of [-35.75, -34.05, -32.3]) P.malla(new THREE.CylinderGeometry(.8, .86, .3, 36), P.barro('#7a2038'), x, .15, 0, ped); esc.add(ped);
  const signo = P.boleto('2027', '¿?', { col: '#fff4dc' }); signo.scale.setScalar(.62); esc.add(signo);
  // ---- martillo de fuerza
  const mar = P.martillo(); mar.position.set(9, 0, 4.2); esc.add(mar);
  // ---- gente: 34 frente al teatro (corren cuando se van las mesas) y 26 a los pies del cartel
  const k0 = 'favor_1', tVip = w(k0, 'zona'), tMes = w(k0, 'mesas'), tGte = w(k0, 'adelante');
  const pub = P.gente(34, (i, t) => { const c = i % 7 - 3, f = Math.floor(i / 7), k = eio(pr(t, tGte - .25 + F.azar(i) * .35, .9)), x = -20 + c * .92 + (F.azar(i) - .5) * .4; return { x, z: mez(7.4 + f * .95, 1.0 + f * 1.05, k) + (F.azar(i + 3) - .5) * .4, ry: Math.PI, br: k > .02 ? 1 : .15, brazos: k }; }); esc.add(pub);
  const pie = P.gente(22, (i, t) => { const l = i % 2 ? 1 : -1, n = Math.floor(i / 2); return { x: l * (2.7 + (n % 4) * .85 + F.azar(i) * .3), z: .9 + Math.floor(n / 4) * 1.1, ry: Math.PI + l * .45, br: t > ES.cierre[0] || t < ES.gancho[1] ? .8 : .1, brazos: t > ES.cierre[0] ? 1 : 0 }; }); esc.add(pie);
  const tGol = w('nota_0', 'siete') - .55, porra = P.gente(16, (i, t) => ({ x: 9 + (i % 2 ? 1 : -1) * (1.9 + (i >> 1) % 4 * .7), z: 4.3 + (i >> 3) * 1.1, ry: 0, br: t > tGol ? 1 : .1, brazos: t > tGol ? 1 : 0 })); esc.add(porra);
  const co = P.cohetes([[ES.oficial[0] + .9, -2.6, 9.6, -7, '#ffd36b'], [ES.oficial[0] + 1.5, 2.5, 10.2, -8, '#ff5a7d'], [ES.oficial[0] + 2.3, .2, 10.8, -9, '#5ad7ff'], [ES.cierre[0] + 1, -2.6, 9.8, -7, '#5ad7ff'], [ES.cierre[0] + 1.9, 2.7, 10, -8, '#ffd36b'], [ES.cierre[0] + 3.1, 0, 10.6, -8, '#ff5a7d'], [voz.dur - .3, -1.8, 10, -8, '#ffd36b'], [voz.dur + .3, 2.2, 9.8, -8, '#e08bff']].map(([t, x, y, z, c]) => ({ t, x, y, z, c }))); esc.add(co);
  const cf = P.confeti(); esc.add(cf);

  // ================================================================ palabras que mandan
  const g0 = 'gancho_0', g1 = 'gancho_1', tMS = w(g0, 'banda'), tJU = w(g0, 'julion'), tCA = w(g0, 'calibre'), tFe = w(g0, 'feria'), tPoco = w(g0, 'poco') - .15;
  const tFal = w(g1, 'falso'), t27 = w(g1, 'brinca'), tP = w(g1, 'teatro') - .3, tPu = w(g1, 'puers');
  const o0 = 'oficial_0', tOf = T0(o0) - .1, tDias = w(o0, 'dieciseis'), tEn = w(o0, 'treinta'), tCal = w(o0, 'calificar');
  const f0 = 'favor_0', tFav = T0(f0), tSolo = w(f0, 'solo'), tPag = w(f0, 'paga'), tQui = w(f0, 'quince'), tTea = w(f0, 'teatro');
  const p0 = 'paga_0', tPa = ES.paga[0], tArr = w(p0, 'arrolladora'), tCu = w(p0, 'cuanto'), tNo = w(p0, 'no'), tCol = w(p0, 'colotlan'), tSei = w(p0, 'seiscientos'), tJue = w(p0, 'jueves'), tVie = w(p0, 'viernes'), tAr2 = w(p0, 'arrollado', 1);
  const r0 = 'repite_0', r1 = 'repite_1', tRe = ES.repite[0], tIn = w(r0, 'inspector'), tSa = w(r0, 'sagitarios'), tYa = w(r0, 'ya'), tAq = w(r0, 'aqui'), tPer = w(r0, 'perdona'), tFp = w(r1, 'fecha'), tQs = w(r1, 'quien');
  const m0 = 'mujeres_0', m1 = 'mujeres_1', tMu = ES.mujeres[0], tUna = w(m0, 'una', 1), tBe = w(m0, 'bely'), tCam = T0(m1), tCf = w(m1, 'camila'), tEs = w(m1, 'esta'), tNi = w(m1, 'cero');
  const d0 = 'dinero_0', tDi = ES.dinero[0], t45 = w(d0, 'cuatro'), t2 = w(d0, 'dos'), tCo = w(d0, 'costo', 1), tNe = w(d0, 'no');
  const n0 = 'nota_0', tNt = ES.nota[0], tGr = w(n0, 'sola'), tV2 = w(n0, 'vip'), tRp = w(n0, 'repite'), tFm = w(n0, 'faltan');
  const c0 = 'cierre_0', tCi = ES.cierre[0], tU = w(c0, 'uno'), tDime = w(c0, 'dime'), tQue = w(c0, 'que');

  // ================================================================ cámara
  const al = (b, d, o = of, dx = 0, dy = 0) => { const [x, y] = pt(b, o); return { p: [x + dx, y + dy, d], m: [x, y + (dy ? .1 : 0), 0] }; };
  const K = [
    { t: 0, p: [-.5, 5.4, 5.2], m: [-.55, 5.2, 0] },
    { t: tMS + .02, d: .6, p: [-.95, 5.5, 4.9], m: [-.75, 5.3, 0] },
    { t: tCA - .2, d: .7, p: [.75, 5.2, 5.6], m: [.65, 5.05, 0] },
    { t: tFe - .25, d: 1, p: [0, 4.9, 13.2], m: [0, 5.35, 0] },
    { t: t27 - .35, d: .8, ...al([800, 1180, 1550, 1452], 5.4, fa, .1, -.2) },
    { t: tP, d: .7, ...al(FA.pu, 3.4, fa, .15, -.15) },
    { t: tOf - .25, d: 1.1, p: [.6, 3.9, 14], m: [0, 5.3, 0] },
    { t: tDias + 1.2, d: 2.4, p: [-.5, 4.7, 12.4], m: [0, 4.95, 0] },
    { t: tSolo - .5, d: .8, ...al(OF[21], 6.4, of, .3, -.2) },
    { t: tQui - .4, d: .8, p: [.3, 4.6, 12.6], m: [0, 5, 0] },
    { t: T0(k0) - .35, d: 1.1, p: [-20, 6.6, 18.5], m: [-20, 2.9, 0], f: 40 },
    { t: tGte - .2, d: 1.6, p: [-19, 5.0, 15.6], m: [-20, 3.0, 0], f: 40 },
    { t: tPa - .4, d: 1.15, p: [20, 5.4, 13.5], m: [20, 3.3, -3], f: 40 },
    { t: tCu - .3, d: .9, p: [20.4, 4.1, 11.8], m: [20, 3.0, -1], f: 40 },
    { t: tJue - .45, d: .8, p: [20, 3.5, 11.5], m: [20, 3.1, 0], f: 40 },
    { t: tRe - .4, d: 1.1, p: [0, 4.9, 12.4], m: [0, 5, 0] },
    { t: tFp - .55, d: .8, ...al([52, 1640, 438, 1826], 3.2, of, .2, -.1) },
    { t: tMu - .4, d: 1, p: [.4, 4.7, 12.8], m: [0, 5, 0] },
    { t: tBe - .2, d: 1, p: [.2, 4.5, 9.4], m: [0, 4.5, 0] },
    { t: tCam - .35, d: 1.05, p: [-20, 4.2, 14.5], m: [-20, 3.4, -2], f: 40 },
    { t: tEs - .2, d: 1.8, p: [-19.7, 3.0, 8.2], m: [-20, 3.1, -3], f: 40 },
    { t: tDi - .4, d: 1, p: [-34.1, 3.6, 13], m: [-34.1, 2.7, 0], f: 40 },
    { t: tCo - .2, d: 1, p: [-33.5, 3.4, 12.9], m: [-33.75, 2.6, 0], f: 40 },
    { t: tNt - .45, d: 1.15, p: [8.4, 4.0, 19.4], m: [9, 4.6, 4.2], f: 40 },
    { t: tGr - .2, d: 1.6, p: [9.6, 5.2, 18.6], m: [9, 4.6, 4.2], f: 40 },
    { t: tCi - .4, d: 1, p: [0, 4.3, 14], m: [0, 5.5, 0] },
    { t: tDime, d: 3, p: [-.4, 4.6, 12.8], m: [0, 5.3, 0] },
  ];
  // ================================================================ sonido (mezcla.py lo lee de codigo/sfx.json)
  S('pop2', tMS); S('pop1', tJU); S('pop2', tCA); S('whoosh1', tFe - .2, -24); S('sello', tFal, -15); S('whoosh2', t27 - .3, -25); S('plumon', w(g1, 'veintisiete') - .2, -20); S('plumon', tPu - .1, -20); S('rasga', T1(g1) + .02, -17);
  [0, .6, 1.4].forEach((x, i) => S('cohete', ES.oficial[0] + .9 + x, -22 - i)); S('ding', tEn, -23); S('whoosh1', tSolo - .4, -25); S('caja', tPag, -21); for (let i = 0; i < 15; i++) S('pop1', tQui - .1 + i * .06, -29); S('whoosh2', T0(k0) - .3, -22); S('sello', w(k0, 'no') + .1, -19); S('whoosh1', tMes, -23); S('publico', tGte, -20);
  S('whoosh2', tPa - .35, -22); S('ding', tCu, -23); S('pop2', tCol); S('caja', tSei, -22); S('pop2', tJue); S('pop1', tVie); S('caida', tAr2 + .1, -17); S('whoosh2', tRe - .35, -22); S('pop2', tIn); S('pop1', tSa); S('sello', tYa, -19); S('ding', tPer, -23); S('plumon', tFp - .05, -20);
  S('whoosh2', tMu - .3, -23); for (let i = 0; i < 15; i++) S('apaga', tMu + .5 + i * .13, -27); S('ding', tUna, -20); S('whoosh2', tCam - .3, -22); S('foco', tEs, -18); S('whoosh2', tDi - .3, -22); S('monedas', t45 - 1.5, -20); S('ding', t2, -22); S('pop2', tNe, -20);
  S('whoosh2', tNt - .35, -22); S('mazo', tGol, -12); S('campana', tGol + .95, -23); S('publico', tGol + .9, -26); S('pop1', tGr); S('pop1', tV2); S('pop2', tRp); S('pop2', tFm); S('whoosh1', tCi - .3, -23); S('cohete', tCi + 1, -23); S('cohete', tCi + 1.9, -24); S('cohete', tCi + 3.1, -24); S('sello', tQue + .75, -17); S('final', voz.dur + .2, -20);

  const DIAS = Object.keys(OF).map(Number), GRIS = DIAS.filter(d => d !== 25), flota = (o, x, y, z, t, k, e = 1, rz = 0) => { o.visible = k > .01; o.position.set(x, y + .05 * Math.sin(t * 2 + x), z); o.scale.setScalar(Math.max(.001, e * rebote(k))); o.rotation.set(0, .16 * Math.sin(t * 1.1 + x), rz); };

  function cuadro(t) {
    F.camara(cam, K, t); feria.mueve(t); co.mueve(t); cf.mueve(t, tGol + .95, 9, 9.5, 6, 6);
    feria.sol.position.x = cam.position.x - 6; feria.sol.target.position.x = cam.position.x;
    F.golpe(cam, t, tFal + .12, .16); F.golpe(cam, t, tGol, .2); F.golpe(cam, t, tAr2 + .22, .12);
    // ---------- cartel falso: se despegan tres artistas, lo sellan y se cae
    const cae = Math.max(0, t - T1(g1) - .02); fa.visible = cae < 1.3; if (fa.visible) { fa.rotation.x = -Math.min(1.35, 2.4 * cae * cae); fa.position.set(-.6 * cae * cae, Y0 + of.userData.al / 2 - 7 * Math.max(0, cae - .35) ** 2, .1 + .9 * cae); fa.rotation.z = .5 * cae * cae; }
    const vuelve = 1 - pr(t, tFe - .2, .5); [['ms', tMS], ['ju', tJU], ['ca', tCA]].forEach(([k, ta], i) => fa.saca(k, FA[k], pr(t, ta - .1, .4) * vuelve, { z: 1, e: 1.22, dx: [.12, .2, -.2][i], ry: [.12, 0, -.12][i] }));
    if (t < T1(g1)) { fa.marca('d26', FA.d26, entre(t, t27, tP, .2), COL.oro); fa.marca('d28', FA.d28, entre(t, t27 + .15, tP, .2), COL.oro); fa.marca('pu', FA.pu, entre(t, tP + .3, T1(g1), .2), COL.rojo); }
    // ---------- cartel oficial
    of.visible = Math.abs(cam.position.x) < 14; pie.visible = of.visible && !(t > t27 - .2 && t < tOf) && !(t > tFp - .4 && t < tMu); if (pie.visible) pie.mueve(t);
    if (of.visible) {
      DIAS.forEach((d, i) => {
        const barrido = entre(t, tDias + i * .075, tDias + i * .075 + .7, .15), ver = d !== 21 && t > tQui - .2 && t < tPa ? pr(t, tQui - .1 + (i - (d > 21)) * .06, .18) : 0, solo = d === 21 && t > tSolo && t < tPa ? pr(t, tPag - .5, .3) : 0;
        of.marca(d, OF[d], Math.max(barrido, ver, solo), ver ? '#3ee08a' : COL.oro);
        const gris = t > tMu && t < tCam ? pr(t, tMu + .5 + GRIS.indexOf(d) * .13, .22) : 0, rep = t > tIn - .2 && t < tMu ? pr(t, tIn - .2, .4) * (d === 28 || d === 22 ? 0 : 1) * (1 - pr(t, tMu - .4, .3)) : 0, sola = d !== 21 && t > tFav && t < tPa ? .8 * entre(t, tSolo - .1, tQui - .1, .4) : 0; of.apaga(d, OF[d], d === 25 && gris ? 0 : Math.max(d === 25 ? 0 : gris, rep, sola));
      });
      const uno = entre(t, tSolo - .1, tQui - .1, .4); of.saca(21, OF[21], t > tFav && t < tPa ? uno : 0, { z: .9, e: 1.2, dx: .05 });
      of.marca('b', OF[25], t > tUna - .1 && t < tCam ? pr(t, tUna - .1, .3) : 0, COL.oro);
    }
    // ---------- Bely se sale del cartel
    { const k = t < tCam + .4 ? pr(t, tBe - .05, .45) : 0, [x, y] = pt(OF[25]); sBely.visible = k > 0; sBely.position.set(mez(x, .1, eio(k)), mez(y, 4.25, eio(k)), mez(.2, 3, eio(k))); sBely.scale.setScalar(mez(.1, 1, rebote(k))); sBely.rotation.z = .05 * Math.sin(t * 5); }
    // ---------- teatro: mesas a los lados, gente adelante; luego, el micrófono solo
    const enT = cam.position.x < -8 && cam.position.x > -31, solo = t > tCam ? pr(t, tEs - .1, .5) : 0; te.visible = enT || cam.position.x < -8; te.userData.mic.visible = t > tCam; te.mueve(t, solo); mo.fin.uniforms.os.value = .35 * solo * (1 - pr(t, tDi - .4, .4));
    te.userData.mic.scale.setScalar(1.35); { const k = t > tCam ? pr(t, tCf - .1, .4) : 0, z = pr(t, tEs - .15, .45); cami.visible = k > 0 && z < 1 && enT; cami.position.set(-20, 3.35 + 5 * z * z, -.1); cami.scale.setScalar(Math.max(.01, rebote(k))); cami.rotation.z = .03 * Math.sin(t * 2) + .3 * z * z; }
    const ve = t < tCam; mesas.forEach(([m, p, l, i]) => { const k = eio(pr(t, tMes - .1 + i * .06, .9)); m.visible = enT && ve; m.position.set(mez(p.x, -20 + (l || 1) * 4.75, k), Math.sin(k * Math.PI) * .5, mez(p.z, .6 + (i % 3) * 1.9, k)); }); pub.visible = enT && ve; if (pub.visible) pub.mueve(t);
    // ---------- ruedo
    const enR = cam.position.x > 10 && t > tPa - .6 && t < tRe + .8; ru.visible = sArr.visible = enR; if (enR) { const k = pr(t, tArr - .5, .5), a = eio(pr(t, tJue - .4, .6)); sArr.position.set(20, mez(.9, 1.85, rebote(k)), mez(-3, -4.4, a)); sArr.scale.setScalar(Math.max(.01, rebote(k)) * mez(1, .82, a)); sArr.rotation.z = .02 * Math.sin(t * 6); }
    flota(bol, 20.1, 4.38, 0, t, enR ? entre(t, tCu - .1, tCol - .02, .3) : 0, .92, .07 * Math.sin(t * 3)); flota(bo2, 20.1, 4.38, 0, t, enR ? entre(t, tCol, tJue - .3, .35) : 0, .92, .05 * Math.sin(t * 3)); flota(jue, 19.0, 4.1, 1, t, enR ? pr(t, tJue - .15, .3) : 0, 1.05, .06); flota(vie, 21.0, 4.1, 1, t, enR ? pr(t, tVie - .15, .3) : 0, 1.05, -.05);
    caido.visible = enR && t > tVie - .1; if (caido.visible) { const k = pr(t, tAr2, .3), e = 1.7 * rebote(pr(t, tVie - .1, .35)); caido.position.set(20.9, 1.13 + .32 * k, 1.68); caido.rotation.set(0, 0, 1.52 * k * k + .1 * Math.sin(t * 9) * (1 - k)); caido.scale.setScalar(Math.max(.01, e)); caido.mueve(0); }
    // ---------- repetidos: hoja 2026 contra hoja 2027
    const fr = t > tRe && t < tFp + .3 ? 1 - pr(t, tFp - .55, .3) : 0; flota(h.i6, -.85, 6.25, 2.2, t, pr(t, tIn - .1, .3) * fr, 1, .05); flota(h.i7, .85, 6.25, 2.2, t, pr(t, tIn + .2, .3) * fr, 1, -.05); flota(h.s6, -.85, 4.55, 2.2, t, pr(t, tSa - .1, .3) * fr, 1, -.04); flota(h.s7, .85, 4.55, 2.2, t, pr(t, tSa + .2, .3) * fr, 1, .05);
    // ---------- dinero
    const enD = cam.position.x < -24; mon.visible = ped.visible = enD; if (enD) { mA.mueve(t, t45 - 1.6, .06); mB.mueve(t, t45 - 1.6, .055); } flota(signo, -32.35, 1.25, .3, t, enD ? pr(t, tCo - .1, .35) : 0, .55, .05 * Math.sin(t * 2.4));
    if (enD) { const k = pr(t, t2 - .1, .3); mA.children.forEach(m => { m.material[0].emissiveIntensity = .25 + .5 * k; }); mB.children.forEach(m => { m.material[0].emissiveIntensity = .3; }); }
    // ---------- calificación
    const enN = cam.position.x > 1 && t > tNt - .7; mar.visible = porra.visible = enN; if (enN) { mar.mueve(t, tGol, 7); porra.mueve(t); }

    // ================================================================ letreros
    const X = 540;
    ui.titulo('¿BANDA MS', 300, t, .15, tFe - .1, { tam: 132, col: COL.oro }); ui.titulo('EN JUCHIPILA?', 425, t, .4, tFe - .1, { tam: 112 });
    ui.titulo('¿A POCO?', 320, t, tPoco, tFal - .1, { tam: 170, col: COL.oro, rot: -3 });
    ui.sello('FALSO', 540, 900, t, tFal, t27 - .2, { tam: 230, rot: -12 });
    ui.titulo('¿Y EL 27?', 420, t, w(g1, 'dia') - .1, tP - .05, { tam: 160, col: COL.oro });
    ui.titulo('«PUERS»', 400, t, tPu - .1, T1(g1) + .25, { tam: 170, col: COL.oro, rot: 2 }); ui.placa('hecho con prisas', 560, t, tPu + .25, T1(g1) + .25, { fondo: COL.rojo });
    if (t > tPu - .1 && t < T1(g1)) { const [x, y] = F.aPantalla(new THREE.Vector3(fa.X(262), Y0 + fa.Y(1768), .12), cam); ui.circulo(x, y, 370, 74, t, tPu - .1, T1(g1), { d: .35 }); }
    ui.fuente('Circuló el 19-dic como «supuesto cartel» (Al Día Juchipila)', t, tFal, T1(g1));
    ui.titulo('EL OFICIAL', 290, t, tOf + .15, tEn - .5, { tam: 150, col: COL.oro }); ui.placa('16 días de feria', 425, t, tDias, tEn - .5);
    ui.titulo('16 AL 31 DE ENERO', 290, t, tEn - .3, tCal - .35, { tam: 112 }); ui.titulo('¿QUÉ TAL ESTÁ?', 290, t, tCal - .15, tFav - .1, { tam: 128, col: COL.oro });
    ui.fuente('Cartel: Feria Regional Juchipila 2027, Facebook, 20-dic-2026', t, tOf + .4, T0(k0) - .4);
    ui.titulo('A FAVOR', 270, t, tFav, tQui - .2, { tam: 150, col: '#4be08e' }); ui.titulo('SOLO 1 DE PAGA', 1440, t, tPag - .1, tQui - .2, { tam: 112, col: COL.oro, x: 500, max: 800 });
    if (t > tQui - .1) ui.titulo(`${Math.min(15, Math.max(1, Math.ceil((t - tQui + .1) / .06)))} NOCHES`, 270, t, tQui - .1, T0(k0) - .15, { tam: 150, col: '#4be08e' }); ui.placa('en el Teatro del Pueblo', 400, t, tTea - .1, T0(k0) - .15, { fondo: '#0e6b3c' });
    ui.titulo('SIN ZONA VIP', 300, t, w(k0, 'no'), tPa - .25, { tam: 140, col: COL.oro }); ui.placa('mesas a los lados', 435, t, tMes, tGte - .1); ui.placa('la gente, al frente', 435, t, tGte - .05, tPa - .25, { fondo: '#0e6b3c' }); ui.fuente('Patronato de la Feria, 12-dic-2026', t, w(k0, 'no'), tPa - .25);
    ui.titulo('LA ARROLLADORA', 290, t, tArr - .1, tCu - .2, { tam: 124, col: COL.oro }); ui.placa('Plaza de toros · evento de paga', 415, t, w(p0, 'plaza'), tCu - .2, { fondo: COL.rojo });
    ui.titulo('¿CUÁNTO?', 290, t, tCu - .05, tCol - .1, { tam: 170, col: COL.oro }); ui.placa('el cartel no trae precio', 425, t, tNo - .1, tCol - .1); ui.titulo('EN COLOTLÁN', 290, t, tCol, tJue - .35, { tam: 140, col: COL.turq }); ui.placa('la misma banda', 425, t, tCol + .3, tJue - .35); ui.fuente('La Arrolladora, 1-may-2026: $600 general y $800 zona fan (Feria del Piteado, Colotlán)', t, tCol, tJue - .35);
    ui.titulo('¡EN JUEVES!', 290, t, tJue - .1, tVie - .1, { tam: 150, col: COL.oro }); ui.titulo('EL ARROLLADO', 290, t, tAr2 - .1, tRe - .25, { tam: 132 }); ui.titulo('ERES TÚ', 420, t, w(p0, 'eres') - .1, tRe - .25, { tam: 140, col: COL.oro });
    ui.titulo('EN CONTRA', 270, t, tRe, tYa - .1, { tam: 150, col: '#ff6a5e' }); ui.titulo('¡REPETIDOS!', 270, t, tYa, tAq - .5, { tam: 150, col: COL.oro }); ui.titulo('LOS DE CASA, PASAN', 270, t, tAq - .3, tFp - .5, { tam: 100, col: '#4be08e' });
    ui.fuente('Programa 2026: Gobierno de Zacatecas, 7-ene-2026', t, tIn, tFp - .5);
    if (t > tFp - .1 && t < tMu - .3) { const [x, y] = F.aPantalla(new THREE.Vector3(of.X(273), Y0 + of.Y(1798), .05), cam); ui.circulo(x, y, 400, 58, t, tFp, tMu - .3); } ui.titulo('FECHA PENDIENTE', 400, t, tFp, tMu - .35, { tam: 118, col: COL.oro }); ui.placa('¿28 de enero… o cuándo?', 530, t, tQs - .1, tMu - .35);
    ui.titulo('¿CUÁNTAS MUJERES', 270, t, w(m0, 'cuantas') - .1, tUna - .15, { tam: 106 }); ui.titulo('AL FRENTE?', 385, t, w(m0, 'mujeres') + .1, tUna - .15, { tam: 120, col: COL.oro }); ui.titulo('UNA', 300, t, tUna, tCam - .2, { tam: 210, col: COL.oro }); ui.placa('Bely, la de Bely y Beto', 1400, t, tBe, tCam - .2, { x: 500, fondo: COL.rosa });
    ui.titulo('CAMILA FERNÁNDEZ', 290, t, tCf - .1, tEs - .2, { tam: 112, col: COL.oro }); ui.placa('31 de enero de 2026', 410, t, tCf + .35, tEs - .2); ui.titulo('2027', 300, t, tEs, tDi - .3, { tam: 170 }); ui.placa('mujeres solistas', 440, t, w('mujeres_1', 'mujeres') - .1, tDi - .3, { fondo: COL.rosa, tam: 56 }); ui.titulo('0', 665, t, w('mujeres_1', 'cero') - .05, tDi - .3, { tam: 340, col: COL.oro }); ui.fuente('Programa 2026: Gobierno de Zacatecas · Foto: Jorge Jaramillo, CC BY-SA 4.0, Wikimedia Commons', t, tCf, tEs - .2); ui.fuente('Cartel oficial 2027. La noche de Nochistlán no detalla artistas', t, tEs, tDi - .3);
    ui.titulo('LA FERIA PASADA', 290, t, tDi, t45 - .25, { tam: 128 }); ui.titulo('$4.5 MILLONES', 290, t, t45 - .1, tCo - .25, { tam: 140, col: COL.oro }); ui.placa('Teatro del Pueblo 2026', 420, t, tDi + .35, tCo - .25);
    if (t > t2 - .1 && t < tNt - .3) { const q = (x, y) => F.aPantalla(new THREE.Vector3(x, y, .6), cam), [ax, ay] = q(-35.75, 3.45), [bx, by] = q(-34.05, 4.2); ui.placa('Municipio: $2 M', ay - 50, t, t2 - .05, tNt - .3, { x: Math.max(ax, 232), tam: 36, fondo: '#0a7d78' }); ui.placa('Patronato: $2.5 M', by - 50, t, t2 + .55, tNt - .3, { x: bx + 40, tam: 36, fondo: '#8a5a00' }); }
    ui.titulo('¿Y EL DE 2027?', 290, t, tCo - .1, tNt - .3, { tam: 136, col: COL.oro }); ui.placa('no lo encontré publicado', 420, t, tNe, tNt - .3, { fondo: COL.rojo }); ui.fuente('Costo 2026: presidente del patronato, en ECOdiario', t, t45, tNt - .3);
    ui.titulo('MI CALIFICACIÓN', 280, t, tNt, tGol + .7, { tam: 112 }); ui.titulo('7', 318, t, tGol + .95, tCi - .3, { tam: 250, col: COL.oro, sobre: 1 });
    const l = (tx, y, ta, c) => ui.placa(tx, y, t, ta - .1, tCi - .3, { x: 232, tam: 36, fondo: c }); l('1 noche de paga', 800, tGr, '#0e6b3c'); l('sin zona VIP', 890, tV2, '#0e6b3c'); l('repite', 1000, tRp, COL.rojo); l('faltan mujeres', 1090, tFm, COL.rojo);
    ui.titulo('¿Y TÚ?', 280, t, tCi, tDime - .15, { tam: 170, col: COL.oro }); ui.titulo('DEL 1 AL 10', 430, t, tU - .1, tDime - .15, { tam: 130 }); ui.titulo('¿A QUIÉN HUBIERAS', 280, t, tDime, 1e9, { tam: 104 }); ui.titulo('TRAÍDO TÚ?', 400, t, w(c0, 'traido') - .1, 1e9, { tam: 140, col: COL.oro }); ui.placa('Te leo en los comentarios', 1470, t, w(c0, 'traido') + .3, 1e9, { x: 490, fondo: COL.rosa });
  }
  return { dur, cuadro, sfx };
}
