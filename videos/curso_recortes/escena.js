// usa: estilo_recortes.js elenco.js
// «La guerra que ganaron los emús»: 7 escenas de papel recortado, movimiento «a doces» como animación de mesa.
'use strict';
let K = null;
function anclas() {
  const e = (c, p, n) => P(c, p, n);
  K = { anio: .12, ejer: e('p_0', 'ejercito'), paj: e('p_0', 'pajaros'), ganan: e('p_0', 'ganaron'), veinte: e('p_1', 'veinte'), trigo: e('p_1', 'trigo'), tres: e('p_2', 'tres'), dos: e('p_2', 'dos'), diez: e('p_2', 'diez'),
    plan: e('p_3', 'plan'), junt: e('p_3', 'juntarlos'), disp: e('p_3', 'disparar'), pero: e('p_3', 'pero'), cinc: e('p_3', 'cincuenta'), ruido: e('p_3', 'ruido'), jala: e('p_3', 'jala'),
    rep: e('p_4', 'reporte'), nbal: e('p_4', 'diez'), novec: e('p_4', 'novecientos'), diez2: e('p_4', 'diez', 2), por: e('p_4', 'por'), fue: e('p_5', 'fue'), los: e('p_5', 'emus'), fin: TL.total };
  K.c1 = T0('p_1') - .28; K.c2 = T0('p_2') - .28; K.c3 = T0('p_3') - .28; K.c4 = K.pero - .22; K.c5 = e('p_3', 'al') - .12; K.c6 = T0('p_4') - .28; K.c7 = T0('p_5') - .28;
}
const letras = (t, t0, cada = .09, d = .32) => i => clamp((t - t0 - i * cada) / d);

// ---- 0 · gancho: el ejército contra un pájaro
function s0(g, t, tt) {
  const z = av(t, K.ganan - .25, .55, E.io3), cx = lerp(W / 2, 1290, z) + ruido(t * .5) * 6, cy = lerp(H / 2, 610, z), zz = lerp(1.0 + t * .008, 1.42, z);
  camara(g, { cx, cy, z: zz }, g => {
    paisaje(g, { t, cx: (cx - W / 2) * .6, solx: 1700, soly: 215 }); eucalipto(g, 1800, 850, .82, 1); eucalipto(g, 90, 846, .56, 2); piso(g, 830); matojo(g, 1720, 930, .9, 1); matojo(g, 60, 1010, 1, 2);
    // un emú pasea tan tranquilo antes de que llegue nadie
    { const x = pista(t, [[-.4, 560], [1.15, 1180, E.lin], [1.75, 1180], [3.0, 2150, E.in2]]), q = t > 1.15 && t < 1.75; if (t < 3) emu(g, { x, y: 912, s: .74, fase: q ? null : tt * (t > 1.75 ? 13 : 7), cab: q ? [150, -286] : [200, -226 + Math.sin(tt * 14) * 8], mira: q ? [-.9, .2] : [.6, .1], alt: 9 }); }
    // marcha el ejército
    const x0 = i => 330 + i * 235; for (const i of [2, 1, 0]) { const u = av(t, K.ejer - 1.5 + i * .1, 1.75, E.out2), x = lerp(-420 - i * 40, x0(i), u), anda = u < .98; const mira = t > K.paj + .1;
      soldado(g, { x, y: 965 + (i % 2) * 26, s: 1.03, marcha: anda ? tt * 9 + i : null, bigote: i === 2 ? '#8a5a30' : 0, piel: ['#e8b088', '#d99a70', '#e8b088'][i], boca: mira ? .7 : 0, ceja: mira ? .35 : 0, mira: mira ? 1 : 0, sombY: mira ? -16 * E.back(av(t, K.paj + .1 + i * .06, .25, E.lin)) : 0, alt: 9 }); }
    // sube el emú
    const u = E.back(clamp((t - K.paj + .12) / .5)), par = Math.max(0, 1 - Math.abs(t - K.ganan - 1.0) / .1, 1 - Math.abs(t - K.ganan - .1) / .09);
    if (t > K.paj - .15) emu(g, { x: 1420, y: lerp(1900, 1030, u), s: 1.32, dir: -1, cab: [lerp(150, 168, av(t, K.ganan, .4)), -246 + ruido(tt * 1.4, 3) * 6], crot: lerp(.1, -.1, av(t, K.ganan, .5)) + ruido(tt * 2, 4) * .02, parp: par, mira: [lerp(.7, 1, z), lerp(.9, .3, z)], medalla: t > K.ganan ? (t - K.ganan) / .55 : 0, alt: 15 });
    if (t > K.ganan) { const r = azar(4); for (let i = 0; i < 46; i++) { const a = (r() - .5) * 2.4 - Math.PI / 2, v = 500 + r() * 520, dt = tt - K.ganan - r() * .12; if (dt < 0) { r(); r(); continue; } const x = 1300 + Math.cos(a) * v * dt * .8, y = 620 + Math.sin(a) * v * dt + 460 * dt * dt, w = 12 + r() * 14;
      REC.sombra(g, 5, g => con(g, { x, y, rot: r() * 6 + tt * 5, sy: Math.cos(tt * 9 + i) }, g => { g.fillStyle = [C.rojo, C.sol, C.crema, C.teal][i % 4]; g.fillRect(-w / 2, -w * .3, w, w * .6); })); } } });
  const sube = av(t, K.ganan - .5, .32, E.in2); if (sube < 1) con(g, { y: -sube * 420 }, g => REC.palabra(g, '1932', 520, 215, 205, { ent: letras(t, K.anio), t: tt, alt: 12 }));
}
// ---- 1 · veinte mil en el trigo
function s1(g, t, tt) {
  const d = t - K.c1, cx = W / 2 + d * 26;
  camara(g, { cx, z: 1.03 + d * .012 }, g => { paisaje(g, { t, cx: cx * .4 + 420, solx: 1735, soly: 215 }); piso(g, 700, C.ocre, 0, 4);
    const filas = [[770, .36, 15, .36], [850, .46, 9, .5], [960, .6, 5, .78], [1130, .8, 3, 1.18]]; let n = 0; const r = azar(12);
    filas.forEach(([y, sh, cu, se], f) => { for (let i = 0; i < cu; i++) { const x = (i + .5 + (r() - .5) * .5) * (W + 200) / cu - 60, dir = r() < .5 ? -1 : 1, orden = (f === 3 ? i * .12 : .25 + r() * 1.35), u = clamp((t - K.veinte + .1 - orden) / .3), com = clamp(Math.sin(tt * 1.6 + n * 2.1) * 2 - 1.1), fr = ruido(tt * 1.2 + n, 5); n++;
        if (u > 0) emu(g, { x, y: y + lerp(440 * se, 26 * se, E.back(u)), s: se, dir, cab: [165 + fr * 14, lerp(-268, -160, com)], crot: com * .55 + fr * .05, pico: com > .3 ? Math.abs(Math.sin(tt * 14)) : 0, parp: ruido(tt * 1.1 + n * 7, 6) > .82 ? 1 : 0, mira: [.4, .3], alt: 8 }); }
      hilera(g, y + 30, sh, 1 + f, t, [58, 56, 58, 74][f], [.34, .2, .08, 0][f]); }); });
  const u = letras(t, K.veinte + .15, .07); REC.palabra(g, '20 000', W / 2, 190, 190, { ent: u, t: tt, sem: 5, alt: 14 });
}
// ---- 2 · el inventario
function mesa(g, col = '#c99b62') { g.fillStyle = REC.llena(g, col); g.fillRect(-100, -100, W + 200, H + 200); g.save(); g.globalAlpha = .22; g.strokeStyle = osc(col, -.4); g.lineWidth = 2; for (let y = 60; y < H; y += 118) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } for (let x = 40; x < W; x += 118) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); } g.restore(); }
function tarjeta(g, x, y, w, h, col, u, rot, fn, clave) { if (u <= 0) return; const e = E.back(clamp(u)), c = guarda('tar' + clave, w + 30, h + 30, q => { const r = azar(w + h), j = () => (r() - .5) * 9; REC.pieza(q, poli([[12 + j(), 12 + j()], [w * .5, 12 + j()], [w + 12 + j(), 12 + j()], [w + 12 + j(), h + 12 + j()], [w * .5, h + 12 + j()], [12 + j(), h + 12 + j()]]), col, { canto: 4 }); });
  con(g, { x, y: y + (1 - e) * -140, rot: rot + (1 - e) * .12, s: lerp(1.25, 1, e), a: clamp(u * 5) }, g => { REC.sombra(g, 12 + (1 - e) * 50, g => pon(g, c, 0, 0)); fn(g, e); }); }
function s2(g, t, tt) {
  const d = t - K.c2; camara(g, { z: 1.02 + d * .013, rot: -.006 + d * .002 }, g => { mesa(g);
    tarjeta(g, 368, 500, 520, 700, C.teal, (t - K.c2 - .3) / .34, -.025, g => { g.save(); g.beginPath(); g.rect(-256, -346, 512, 690); g.clip(); [-150, 0, 150].forEach((x, i) => { const u = clamp((t - K.tres + .3 - i * .11) / .28); if (u > 0) soldado(g, { x, y: lerp(900, i === 1 ? 480 : 520, E.back(u)), s: i === 1 ? 1.24 : 1.08, bigote: i === 1 ? '#8a5a30' : 0, piel: i === 2 ? '#d99a70' : C.piel, mira: ruido(tt * .9 + i * 3), brD: [58, -190], brI: [-58, -190], alt: 10 }); }); g.restore(); }, 'a');
    tarjeta(g, 960, 500, 560, 700, C.rojo, (t - K.c2 - .42) / .34, .018, g => { [-150, 90].forEach((y, i) => { const u = clamp((t - K.dos - .06 - i * .16) / .28); if (u > 0) con(g, { x: lerp(500, -20, E.back(u)), y, s: .86, rot: -.05 + i * .03, a: clamp(u * 4) }, g => REC.sombra(g, 12, g => lewis(g, { giro: tt * .4 }))); }); }, 'b');
    tarjeta(g, 1552, 500, 520, 700, C.sol, (t - K.c2 - .54) / .34, -.015, g => { for (let i = 0; i < 40; i++) { const f = 3 - (i / 10 | 0), c = i % 10, u = clamp((t - K.diez - .02 - i * .022) / .2); if (u > 0) REC.sombra(g, 5, g => bala(g, -212 + c * 47, -238 + f * 138 + lerp(-300, 0, E.out3(u)), 1.02, (h1(i) - .5) * .12)); } }, 'c');
    REC.tira(g, '3 MILITARES', 368, 905, { px: 56, u: (t - K.tres - .3) / .25, rot: .02 }); REC.tira(g, '2 AMETRALLADORAS', 960, 905, { px: 46, u: (t - K.dos - .4) / .25, rot: -.02 }); REC.tira(g, '10 000 BALAS', 1552, 905, { px: 56, u: (t - K.diez - .45) / .25, rot: .015 }); });
}
// ---- 3 · el plan (plano clavado con tachuelas)
function s3(g, t, tt) {
  const d = t - K.c3; camara(g, { z: 1.03 + d * .02, rot: .008 - d * .003 }, g => { mesa(g, '#8a5a3c');
    const c = guarda('plano', 1660, 940, q => { REC.pieza(q, REC.tijera([[20, 20], [830, 12], [1640, 22], [1632, 470], [1644, 918], [830, 926], [16, 914], [24, 470]], true, 1), '#2f5f79', { canto: 5 }); q.strokeStyle = 'rgba(245,233,208,.16)'; q.lineWidth = 2; for (let x = 80; x < 1640; x += 78) { q.beginPath(); q.moveTo(x, 24); q.lineTo(x, 912); q.stroke(); } for (let y = 80; y < 920; y += 78) { q.beginPath(); q.moveTo(24, y); q.lineTo(1636, y); q.stroke(); } }); REC.sombra(g, 16, g => pon(g, c, W / 2, H / 2 + 10));
    for (const [x, y] of [[170, 105], [1750, 112], [176, 990], [1748, 985]]) REC.sombra(g, 9, g => { g.fillStyle = REC.llena(g, C.rojo); g.beginPath(); g.arc(x, y, 19, 0, TAU); g.fill(); g.fillStyle = 'rgba(255,255,255,.5)'; g.beginPath(); g.arc(x - 6, y - 7, 6, 0, TAU); g.fill(); });
    REC.palabra(g, 'EL PLAN', 640, 235, 130, { ent: letras(t, K.plan - .05, .05), t: tt, cols: [C.crema], tintas: [C.tinta], sem: 2 });
    // corral de papel + emús que se juntan solos
    const u = av(t, K.junt, .75, E.io3), Q = [[700, 475], [1010, 490], [560, 640], [900, 830], [1100, 700], [700, 860]], R = [[720, 605], [850, 590], [640, 680], [800, 725], [930, 700], [700, 778]];
    const gir = tt * .3; g.save(); g.strokeStyle = C.crema; g.lineWidth = 9; g.setLineDash([34, 22]); g.lineDashOffset = -gir * 60; g.globalAlpha = av(t, K.junt - .1, .3); g.beginPath(); g.ellipse(790, 700, lerp(420, 285, u), lerp(270, 212, u), 0, 0, TAU); g.stroke(); g.restore();
    Q.forEach((q, i) => { const e = E.back(clamp((t - K.plan - .1 - i * .06) / .3)); if (e > 0) emu(g, { x: lerp(q[0], R[i][0], u), y: lerp(q[1], R[i][1], u) + 110, s: .36 * e, dir: i % 2 ? -1 : 1, alt: 9, fase: u > 0 && u < 1 ? tt * 16 + i : null, cab: u > 0 && u < 1 ? [226, -196] : [168, -250], parp: ruido(tt + i * 4) > .75 ? 1 : 0 }); });
    // flecha y ametralladora
    const f = av(t, K.disp - .18, .3, E.out3); con(g, { x: lerp(2500, 1460, E.back(av(t, K.junt + .35, .4, E.lin))), y: 640, sx: -1 }, g => REC.sombra(g, 14, g => lewis(g, { giro: tt }))); if (f > 0) { const x0 = 1130, x1 = lerp(1130, 1090, f); g.save(); g.globalAlpha = f; REC.sombra(g, 6, g => estallido(g, 1090, 634, 86, C.sol, tt * 3, 10, 3)); g.restore(); }
    if (t > K.disp + .05) { const e = E.back(clamp((t - K.disp - .05) / .22)); con(g, { x: 1400, y: 270, rot: -.13, s: lerp(2.2, 1, clamp(e)), a: clamp((t - K.disp - .05) * 9) }, g => REC.tira(g, 'FÁCIL', 0, 0, { px: 110, col: C.rojo, tinta: C.crema, rot: 0, u: 1 })); } });
}
// ---- 4 · casi 50 km/h
function s4(g, t, tt) {
  const d = t - K.c4, cx = d * 1500; camara(g, { cy: H / 2 + ruido(tt * 6) * 5, z: 1.05 }, g => { paisaje(g, { t, cx, solx: 1540 }); for (let i = 0; i < 5; i++) { const x = ((i * 640 - cx * .62) % 3200 + 3200) % 3200 - 500; eucalipto(g, x, 846, .66 + (i % 2) * .2, 1 + i % 2); } piso(g, 830, C.tierra, cx);
    camion(g, { chofer: { bigote: '#8a5a30', mira: 1 }, x: 345 + Math.sin(d * 1.6) * 45, y: 940, s: .74, rueda: cx * .012, brinco: -Math.abs(Math.sin(tt * 11)) * 22, carga: g => { soldado(g, { x: -190, y: -60, s: .8, brD: [104, -250], boca: 1, ceja: -.3, sombRot: -.2, sombY: -10 - Math.abs(Math.sin(tt * 11 - .6)) * 22, sudor: tt }); con(g, { x: -40, y: -262, s: .62, rot: -.08 + Math.sin(tt * 11) * .12 }, g => REC.sombra(g, 8, g => lewis(g, { giro: tt * 5 }))); } });
    for (let i = 0; i < 14; i++) { const v = 1.1 + h1(i, 3) * .8, x = ((h1(i) * 2600 - cx * v) % 2600 + 2600) % 2600 - 300, l = 130 + h1(i, 2) * 260; REC.sombra(g, 4, g => { g.fillStyle = REC.llena(g, C.crema); g.globalAlpha = .75; g.fill(poli([[x, 330 + i * 41], [x + l, 326 + i * 41], [x + l - 16, 334 + i * 41], [x, 337 + i * 41]])); }); }
    const f = tt * 15; emu(g, { x: 1330 + Math.sin(d * 1.3) * 40, y: 985, s: 1.34, fase: f, cab: [236, -176 + Math.sin(f * 2) * 10], crot: .04, pico: .25 + .25 * Math.sin(f), mira: [t > K.cinc + .8 ? -1 : .8, 0], alt: 16 });
    for (let i = 0; i < 9; i++) { const u = (d * 1.9 + i / 9) % 1; REC.sombra(g, 4, g => { g.globalAlpha = (1 - u) * .9; g.fillStyle = REC.llena(g, '#d98a5a'); g.fill(REC.tijera(elipse(1180 - u * 420 - h1(i) * 60, 985 - u * 90 * h1(i, 4), 26 + u * 58, 18 + u * 38, 9), true, 3, i)); }); }
    matojo(g, ((900 - cx * 1.4) % 3000 + 3000) % 3000 - 400, 1100, 1.7, 1); });
  // velocímetro
  const u = clamp((t - K.pero - .35) / .35); if (u > 0) { const e = E.back(u), v = pista(t, [[K.pero + .4, 0], [K.cinc + .25, 48, E.out2]]) + (t > K.cinc + .25 ? ruido(tt * 9) * 1.2 : 0); con(g, { x: 420, y: 300, s: e * 1.06 }, g => { const c = guarda('velo', 520, 520, q => { q.translate(260, 260); REC.pieza(q, REC.tijera(elipse(0, 0, 220, 220, 22), true, 2), C.teal, { canto: 6 }); REC.pieza(q, REC.tijera(elipse(0, 0, 188, 188, 22), true, 1.6), C.crema, { canto: 2 });
      for (let i = 0; i <= 6; i++) { const a = lerp(Math.PI * .8, Math.PI * 2.2, i / 6); q.save(); q.rotate(a); q.fillStyle = i >= 5 ? C.rojo : C.tinta; q.fillRect(146, -5, 32, 10); q.restore(); texto(q, String(i * 10), Math.cos(a) * 118, Math.sin(a) * 118, { f: 'Archivo Black', px: 34, w: 400, col: i >= 5 ? C.rojo : C.tinta }); } }); REC.sombra(g, 16, g => pon(g, c, 0, 0)); const a = lerp(Math.PI * .8, Math.PI * 2.2, clamp(v / 60, 0, 1));
      REC.sombra(g, 8, g => { g.save(); g.rotate(a); REC.pieza(g, poli([[-30, -10], [90, -4], [90, 4], [-30, 10]]), C.rojo, { canto: 3 }); g.restore(); REC.pieza(g, suave(elipse(0, 0, 24), true), C.tinta, { canto: 3 }); }); REC.tira(g, Math.round(clamp(v, 0, 60)) >= 46 ? 'CASI 50 KM/H' : 'KM/H', 0, 128, { px: 46, rot: 0, alt: 6 }); }); }
}
// ---- 5 · ¡pum! y cada quien para su lado
function s5(g, t, tt) {
  const d = t - K.c5, b = t - K.ruido, tem = b > 0 ? Math.max(0, 1 - b / .45) * 16 : 0; camara(g, { cx: W / 2 + ruido(t * 23) * tem, cy: H / 2 + ruido(t * 23, 2) * tem, z: 1.02 + d * .015 }, g => { paisaje(g, { t, cx: 700, solx: 1500 }); eucalipto(g, 180, 850, .8, 1); eucalipto(g, 1770, 846, .62, 2); piso(g, 830, C.tierra, 500);
    const r = azar(21), L = Array.from({ length: 11 }, (_, i) => ({ x: 960 + (i - 5) * 135 + (r() - .5) * 50, y: 868 + (i * 7 % 5) * 46, dir: i % 2 ? 1 : -1, v: 430 + r() * 420, dem: r() * .14, vy: (r() - .5) * 60 })).sort((a, b) => a.y - b.y);
    const pinta = (e, i) => { const u = Math.max(0, b - .1 - e.dem), s = lerp(.5, .82, (e.y - 868) / 184), sus = b > 0 && u <= 0; emu(g, { x: e.x + e.dir * (u * e.v + u * u * 210), y: e.y + e.vy * u - (sus ? 40 : 0), s, dir: e.dir, fase: u > 0 ? tt * 17 + i * 1.7 : null, cab: u > 0 ? [234, -180] : sus ? [150, -300] : [166, lerp(-250, -90, clamp(Math.sin(tt * 1.4 + i * 2) * 2 - .8))], pico: b > 0 ? .8 : 0, mira: [.6, 0], alt: 11 }); };
    L.forEach((e, i) => pinta(e, i));
    // soldado que gira sin saber a quién
    const conf = b > .35; const gi = conf ? Math.sin(tt * 7) : 1; soldado(g, { x: 960, y: 1046, s: 1.08, dir: gi > 0 ? 1 : -1, bigote: '#8a5a30', boca: b > .1 ? .9 : 0, ceja: .4, brD: [92, -262], brI: [20, -250], sudor: conf ? tt : 0, sombRot: conf ? gi * .1 : 0, alt: 13, trae: (g) => con(g, { x: 74, y: -262, s: .62 }, g => REC.sombra(g, 9, g => lewis(g, { retro: b > 0 ? Math.max(0, 1 - b / .3) : 0, giro: tt * 4 }))) });
    if (b > -.03 && b < .5) { const e = E.back(clamp((b + .03) / .16)), a = 1 - clamp((b - .32) / .18); con(g, { x: 1350, y: 742, s: e * .84, a }, g => { REC.sombra(g, 14, g => estallido(g, 0, 0, 215, C.rojo, .1, 13, 5)); REC.sombra(g, 8, g => estallido(g, 0, 0, 158, C.sol, -.1, 13, 6)); texto(g, '¡PUM!', 0, 6, { f: 'Alfa Slab One', px: 66, w: 400, col: C.tinta }); }); }
    const f = [[-1, 330], [1, 1590]]; f.forEach(([dir, x], i) => { const u = clamp((t - K.jala - i * .1) / .3); if (u > 0) { const e = E.back(u), bx = Math.sin(tt * 9) * 14 * dir; con(g, { x: x + bx, y: 455, sx: dir * e, sy: e }, g => REC.sombra(g, 14, g => REC.pieza(g, REC.tijera([[-120, -34], [30, -34], [30, -92], [150, 0], [30, 92], [30, 34], [-120, 34]].flatMap((p, i, a) => { const q = a[(i + 1) % a.length]; return [p, [lerp(p[0], q[0], .02), lerp(p[1], q[1], .02)], [lerp(p[0], q[0], .98), lerp(p[1], q[1], .98)]]; }), true, .6), C.sol, { canto: 5 }))); } }); });
}
// ---- 6 · el reporte
function s6(g, t, tt) {
  const d = t - K.c6, z = av(t, K.diez2 - .3, .6); camara(g, { z: 1.02 + d * .008 }, g => { mesa(g, '#3b6a70');
    const y0 = lerp(0, -1250, z); con(g, { y: y0 }, g => {
      const c = guarda('informe', 1220, 900, q => { REC.pieza(q, REC.tijera([[16, 16], [610, 10], [1204, 18], [1198, 450], [1206, 884], [610, 890], [14, 882], [20, 450]], true, 1), C.crema, { canto: 5 }); texto(q, 'INFORME', 90, 110, { f: 'Special Elite', px: 74, w: 400, col: C.tinta, al: 'left' }); texto(q, 'Campion, Australia Occidental · 1932', 92, 178, { f: 'Special Elite', px: 34, w: 400, col: '#6b5a48', al: 'left' }); q.fillStyle = C.tinta; q.fillRect(90, 214, 1040, 5); q.fillStyle = 'rgba(42,33,28,.18)'; q.fillRect(90, 528, 1040, 3); });
      const e = av(t, K.c6, .5, E.backS); REC.sombra(g, 18, g => pon(g, c, 770, lerp(1500, 545, e), { rot: -.022 })); if (e > .9) con(g, { x: 770, y: 545, rot: -.022 }, g => {
        const esc = (s, t0, y) => texto(g, s.slice(0, Math.max(0, Math.floor((t - t0) / .035))), -520, y, { f: 'Special Elite', px: 58, w: 400, col: C.tinta, al: 'left' });
        esc('Balas disparadas', K.rep - .05, -168); esc('Emús eliminados', K.rep + .6, 142); const u1 = av(t, K.nbal - .1, .85, E.out3), u2 = av(t, K.novec - .1, 1.0, E.out3);
        if (t > K.nbal - .1) texto(g, miles(9860 * u1), -526, -18, { f: 'Alfa Slab One', px: 186, w: 400, col: C.rojo, al: 'left' }); if (t > K.novec - .1) texto(g, miles(986 * u2), -526, 292, { f: 'Alfa Slab One', px: 186, w: 400, col: C.teal, al: 'left' }); });
      // foto del oficial, con su cara de «no me pregunten»
      tarjeta(g, 1610, 330, 380, 470, C.sol, (t - K.c6 - .35) / .34, .05, g => { g.save(); g.beginPath(); g.rect(-186, -230, 372, 460); g.clip(); soldado(g, { x: 0, y: 478, s: 1.42, bigote: '#8a5a30', ceja: .5, sudor: t > K.nbal ? tt : 0, mira: t > K.nbal ? -1 : 0, alt: 9 }); g.restore(); }, 'foto');
      if (t > K.nbal) for (let i = 0; i < 12; i++) { const u = clamp((t - K.nbal - i * .05) / .4); if (u > 0) REC.sombra(g, 9, g => bala(g, 1490 + (i % 4) * 82 + (h1(i) - .5) * 30, lerp(-200, 740 + (i / 4 | 0) * 80 + h1(i, 2) * 30, E.bota(u)), 1.25, (h1(i, 3) - .5) * 2.6)); } });
    // 10 balas = 1 emú
    con(g, { y: lerp(1080, 0, z) }, g => { for (let i = 0; i < 10; i++) { const u = clamp((t - K.diez2 + .05 - i * .045) / .22); if (u > 0) { const e = E.back(u); REC.sombra(g, 10 + (1 - e) * 40, g => bala(g, 200 + i * 82, 590, 2.15 * lerp(1.5, 1, clamp(e)), (h1(i, 5) - .5) * .1)); } }
      REC.palabra(g, '10', 330, 250, 190, { ent: letras(t, K.diez2, .08), t: tt, cols: [C.rojo], tintas: [C.crema], sem: 4 }); REC.palabra(g, '1', 1500, 210, 190, { ent: letras(t, K.por, .08), t: tt, cols: [C.sol], tintas: [C.tinta], sem: 6 });
      const v = E.back(clamp((t - K.por + .32) / .35)); if (v > 0) { con(g, { x: 1090, y: 590, s: v }, g => REC.sombra(g, 8, g => { REC.pieza(g, poli([[-50, -44], [50, -44], [50, -16], [-50, -16]]), C.crema, { canto: 4 }); REC.pieza(g, poli([[-50, 16], [50, 16], [50, 44], [-50, 44]]), C.crema, { canto: 4 }); }));
        const co = clamp(Math.sin((t - K.por) * 3.4) * 2 - .6); emu(g, { x: 1510, y: lerp(1500, 1000, v), s: 1.08, dir: -1, cab: [168, -250 + ruido(tt * 1.5) * 8], crot: ruido(tt * 2) * .05, parp: ruido(tt * 1.6 + 2, 8) > .6 ? 1 : .35, mira: [.2, .1], alt: 16, pico: co * .6 }); } }); });
}
// ---- 7 · los emús siguen ahí
function s7(g, t, tt) {
  const d = t - K.c7, cx = W / 2 + d * 10; camara(g, { cx, cy: H / 2 - 10, z: lerp(1.02, 1.13, av(t, K.los - .4, 2.6, E.io2)) }, g => { paisaje(g, { t, cielo: C.cielo2, tarde: 1, solx: 1360, soly: 470, cx: 200 }); eucalipto(g, 1700, 850, .95, 2);
    const u = av(t, K.c7 + .15, 2.3, E.in2); camion(g, { x: lerp(1080, 2500, u), y: lerp(872, 850, u), s: lerp(.62, .5, u), rueda: d * 9, brinco: -Math.abs(Math.sin(tt * 10)) * 10, chofer: { mira: 1 }, carga: g => { for (const i of [0, 1]) soldado(g, { x: -270 + i * 130, y: -50, s: .72, brD: [44, -200], sombRot: 0, crot: .16, ceja: -.35, bigote: i ? '#8a5a30' : 0 }); } });
    piso(g, 838, '#8a3222', 0, 6);
    const L = [[1500, 960, .62, -1, .35], [250, 950, .6, 1, .28], [1740, 1040, .86, -1, .2], [520, 1030, .84, 1, .12]]; L.forEach(([x, y, s, dir, dem], i) => { const e = E.back(clamp((t - K.los + .35 - dem) / .4)); if (t > K.los - .35 + dem) emu(g, { x, y: lerp(y + 700 * s, y, e), s, dir, cab: [166 + ruido(tt + i, 2) * 8, -250 + ruido(tt * 1.3 + i, 3) * 8], crot: ruido(tt + i, 7) * .06, parp: ruido(tt * 1.3 + i * 5, 6) > .7 ? 1 : 0, mira: [.3, .1], alt: 11 }); });
    const e = E.back(clamp((t - K.los + .3) / .42)), gui = Math.max(0, 1 - Math.abs(t - K.los - 1.05) / .16); emu(g, { x: 1010, y: lerp(1900, 1078, e), s: 1.36, dir: -1, sombrero: true, sombRot: Math.sin((t - K.los) * 12) * .12 * Math.max(0, 1 - (t - K.los) / .8), cab: [166, -248 + ruido(tt * 1.2) * 7], crot: -.05, parp: gui > .3 ? 1 : 0, mira: [.9, .2], medalla: 1, alt: 18 }); });
}
// telón de papel rasgado que cruza y cambia de escena
function telon(g, t, tc, col, dir = 1) { const u = (t - tc + .24) / .56; if (u <= 0 || u >= 1) return; const e = E.io2(u), x = lerp(-1.35, 1.35, e) * W * dir; [[osc(col, -.25), -70, 1], [col, 0, 2]].forEach(([c, dx, k]) => { const s = guarda('telon' + c, 2500, 1240, q => { const bor = (x0, m) => Array.from({ length: 34 }, (_, i) => [x0 + m * (ruido(i * .8, k) * 26 + ruido(i * 2.3, k + 4) * 10), -20 + i * 1280 / 33]); const a = bor(90, 1), b = bor(2410, 1).reverse(); REC.pieza(q, poli([...a.map(p => [p[0] - 15, p[1]]), ...b.map(p => [p[0] + 15, p[1]])]), '#f7efe0', { canto: 0 }); REC.pieza(q, poli([...a, ...b]), c, { canto: 0 }); }, .7); REC.sombra(g, 26, g => pon(g, s, W / 2 + x + dx * dir, H / 2)); }); }

window.PIEZA = { fps: 24, fuentes: ['Alfa Slab One', 'Archivo Black', 'Special Elite'], prepara() { REC.prepara(); anclas(); },
  get cortes() { return [K.c1, K.c2, K.c3, K.c4, K.c5, K.c6, K.c7]; }, get anclas() { return K; },
  pinta(g, t) { const tt = paso(t, 12), c = [0, K.c1, K.c2, K.c3, K.c4, K.c5, K.c6, K.c7]; let i = 0; while (i < 7 && t >= c[i + 1]) i++;
    [s0, s1, s2, s3, s4, s5, s6, s7][i](g, t, tt); [C.trigo, C.teal, '#8a5a3c', null, null, C.crema, C.rojo].forEach((col, k) => col && telon(g, t, c[k + 1], col, k % 2 ? -1 : 1));
    for (const k of [4, 5]) { const u = Math.abs(t - c[k]) / .13; if (u < 1) { g.fillStyle = `rgba(245,233,208,${(1 - u) * .9})`; g.fillRect(0, 0, W, H); } }   // corte seco con destello de papel dentro de la persecución
    REC.luz(g); } };
