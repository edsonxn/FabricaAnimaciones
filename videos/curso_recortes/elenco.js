// Elenco y utilería de papel de «La guerra que ganaron los emús». Todo mira a la derecha; y = 0 es el suelo.
'use strict';
const C = { cielo: '#86bdb0', cielo2: '#f0a35a', sol: '#f3b431', lejos: '#d98a4e', loma: '#c4552f', tierra: '#a53d25', ocre: '#e0a03f', trigo: '#f2c44d', trigo2: '#d99a2b', crema: '#f5e9d0',
  tinta: '#2a211c', caqui: '#a08a4e', caqui2: '#7d6a38', cuero: '#7a4526', piel: '#e8b088', teal: '#2d5a66', rojo: '#dd4a2c', emu: '#6b4a36', emu2: '#8a6146', emu3: '#4b3226', cuello: '#7ea6b8', pata: '#8d7a66', acero: '#4d5257', acero2: '#33373b', verde: '#6c7a42', verde2: '#525e31' };
const Z = REC;

// ---- EMÚ -------------------------------------------------------------------
// fleco de plumas: tira con dientes que cuelgan de una curva
function fleco(clave, arriba, largo, col, incl = -.35, s = 1) { return guarda('fl' + clave, 460, 340, g => { g.translate(230, 170); const q = muestrea(arriba, false, 19), r = azar(s), p = q.map(a => a.slice());
  for (let i = q.length - 1; i > 0; i--) { const l = largo * (.72 + r() * .5); p.push([q[i][0] + Math.sin(incl) * l + (r() - .5) * 6, q[i][1] + Math.cos(incl) * l]); p.push([(q[i][0] + q[i - 1][0]) / 2 + Math.sin(incl) * largo * .42, (q[i][1] + q[i - 1][1]) / 2 + Math.cos(incl) * largo * .42]); }
  Z.pieza(g, poli(p), col, { canto: 2, ox: r() * 300, luz: .32 }); }, 1.6); }
function cuerpoEmu(g) {
  const base = guarda('emuBase', 460, 340, q => { q.translate(230, 170); Z.pieza(q, Z.tijera([[-150, 40], [-165, -10], [-120, -72], [-40, -104], [50, -96], [118, -62], [142, -10], [118, 42], [50, 78], [-50, 84], [-120, 74]], true, 3, 4), C.emu3, { canto: 2.5 }); }, 1.6);
  pon(g, base, 0, 0);
  pon(g, fleco('a', [[-168, 0], [-90, 24], [10, 40], [96, 22]], 74, C.emu3, -.45, 3), 0, 0);
  pon(g, fleco('b', [[-160, -34], [-80, -14], [20, 4], [112, -12]], 72, C.emu, -.42, 5), 0, 0);
  pon(g, fleco('c', [[-132, -70], [-60, -50], [30, -38], [122, -44]], 70, C.emu2, -.38, 7), 0, 0);
  pon(g, fleco('d', [[-96, -98], [-20, -92], [50, -84], [112, -66]], 62, C.emu, -.36, 9), 0, 0);
}
function ojoEmu(g, x, y, r, { mira = [0, 0], parp = 0, ceja = 0 }) {
  g.fillStyle = C.tinta; g.beginPath(); g.arc(x + 1, y + 1.5, r * 1.12, 0, TAU); g.fill(); g.fillStyle = Z.llena(g, '#fbf3e2'); g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill();
  g.fillStyle = Z.llena(g, '#ef8b22'); g.beginPath(); g.arc(x + mira[0] * r * .3, y + mira[1] * r * .3, r * .66, 0, TAU); g.fill(); g.fillStyle = C.tinta; g.beginPath(); g.arc(x + mira[0] * r * .42, y + mira[1] * r * .42, r * .36, 0, TAU); g.fill();
  g.fillStyle = '#fff'; g.beginPath(); g.arc(x + mira[0] * r * .42 - r * .13, y + mira[1] * r * .42 - r * .15, r * .11, 0, TAU); g.fill();
  if (parp > 0) { g.save(); g.beginPath(); g.arc(x, y, r * 1.14, 0, TAU); g.clip(); g.fillStyle = Z.llena(g, C.emu3); g.translate(x, y); g.rotate(ceja); g.fillRect(-r * 1.3, -r * 1.3, r * 2.6, r * 2.5 * parp); g.restore(); }
}
// cabeza: 0,0 = nuca. Mira a la derecha
function cabezaEmu(g, o) {
  const cr = guarda('emuCab', 240, 200, q => { q.translate(90, 110);
    Z.pieza(q, Z.tijera([[-30, 20], [-38, -8], [-20, -36], [12, -46], [44, -32], [58, -8], [48, 14], [18, 26]], true, 1.2, 3), C.cuello, { canto: 2.4 });
    const r = azar(8), p = [[-36, 10]]; for (let i = 0; i <= 11; i++) { const a = lerp(Math.PI * 1.02, Math.PI * 1.78, i / 11), k = i % 2 ? 78 : 52; p.push([8 + Math.cos(a) * (k * .72 + r() * 5), -6 + Math.sin(a) * (k * .84 + r() * 6)]); } p.push([40, -26], [10, -30], [-18, -12]); Z.pieza(q, poli(p), C.emu3, { canto: 2, luz: .28 }); }, 2);
  const ab = o.pico || 0;
  g.save(); g.translate(44, 0); g.rotate(ab * .32); Z.pieza(g, Z.tijera([[-4, 4], [30, 8], [66, 13], [32, 20], [0, 18]], true, .8, 5), C.acero2, { canto: 1.6 }); g.restore();
  pon(g, cr, 0, 0, { ax: 90 / 240, ay: 110 / 200 });
  g.save(); g.translate(42, -8); g.rotate(-ab * .16); Z.pieza(g, Z.tijera([[-6, -12], [24, -13], [52, -2], [76, 13], [44, 14], [0, 14]], true, .8, 6), C.acero, { canto: 1.8 }); g.fillStyle = C.tinta; g.beginPath(); g.ellipse(30, -2, 6, 2.4, .2, 0, TAU); g.fill(); g.restore();
  ojoEmu(g, 22, -16, 17, o);
  if (o.sombrero) con(g, { x: 4, y: -44, rot: -.12 + (o.sombRot || 0), s: .82 }, g => sombrero(g));
}
function pataEmu(g, x0, y0, x1, y1, atras) {
  const [rod, pie] = dosHuesos(x0, y0, x1, y1 - 8, 118, 138, 1), col = atras ? osc(C.pata, -.25) : C.pata;
  const hueso = (a, b, w0, w1) => { const an = Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2, c = Math.cos(an), s = Math.sin(an); Z.pieza(g, poli([[a[0] + c * w0, a[1] + s * w0], [b[0] + c * w1, b[1] + s * w1], [b[0] - c * w1, b[1] - s * w1], [a[0] - c * w0, a[1] - s * w0]]), col, { canto: 1.6, luz: .3 }); };
  hueso(rod, pie, 8, 7); const lev = clamp((0 - y1) / 90), r = lev * .9;
  con(g, { x: pie[0], y: pie[1], rot: r }, g => { for (const [a, l] of [[-.12, 52], [.22, 44], [2.8, 24]]) { const c = Math.cos(a), s = Math.sin(a); Z.pieza(g, poli([[-c * 4 + s * 6, -s * 4 - c * 6], [c * l, s * l * .5 + 6], [-s * 6, c * 6 + 2]]), col, { canto: 1.3, luz: .25 }); } });
  const m = [lerp(x0, rod[0], .96), lerp(y0, rod[1], .96)], an = Math.atan2(m[1] - y0, m[0] - x0);
  con(g, { x: x0, y: y0, rot: an }, g => Z.pieza(g, Z.tijera([[-26, -34], [40, -40], [92, -16], [126, -5], [126, 7], [84, 20], [30, 40], [-26, 32]], true, 2.5, atras ? 3 : 6), atras ? C.emu3 : C.emu, { canto: 2, luz: .3 }));
}
// emu completo. fase = ciclo de carrera (null = parado); cab = [x, y] de la nuca respecto al centro del cuerpo; altura total ≈ 590
function emu(g, { x, y, s = 1, dir = 1, fase = null, cab = [170, -250], crot = 0, alt = 12, ...o }) {
  g.save(); g.translate(x, y); g.scale(s * dir, s);
  const corre = fase !== null, bob = corre ? -Math.abs(Math.sin(fase)) * 20 : 0, cy = -262 + bob, incl = corre ? .1 : 0;
  const pie = f => corre ? [Math.cos(f) * 150 + 12, Math.min(0, -Math.sin(f) * 120)] : null;
  Z.sombra(g, alt * .6, g => { const p = corre ? pie(fase + Math.PI) : [44, -2]; pataEmu(g, 26, cy + 34, p[0], p[1], true); });
  Z.sombra(g, alt * .6, g => { const p = corre ? pie(fase) : [-14, 0]; pataEmu(g, -14, cy + 40, p[0], p[1], false); });
  g.translate(0, cy); g.rotate(incl); const [hx, hy] = cab, b0 = [104, -34];
  // cuello: cinta que se adelgaza del pecho a la nuca
  Z.sombra(g, alt * .8, g => { const p = muestrea([[b0[0] - 34, b0[1] + 34], [b0[0] + 12, b0[1] - 14], [lerp(b0[0], hx, .42) + 20, lerp(b0[1], hy, .42)], [hx - 14, hy + 54], [hx + 2, hy - 2]], false, 12), n = p.length, A = [], B = [];
    p.forEach((q, i) => { const a = p[Math.max(0, i - 1)], c = p[Math.min(n - 1, i + 1)], l = Math.hypot(c[0] - a[0], c[1] - a[1]) || 1, w = lerp(46, 17, E.out2(i / (n - 1))); A.push([q[0] - (c[1] - a[1]) / l * w, q[1] + (c[0] - a[0]) / l * w]); B.unshift([q[0] + (c[1] - a[1]) / l * w, q[1] - (c[0] - a[0]) / l * w]); });
    Z.pieza(g, poli([...A, ...B]), C.cuello, { canto: 2.4 });
    // plumas del cuello: dientes oscuros de la base hasta media altura
    for (let k = 3; k >= 0; k--) { const i0 = Math.floor(n * (.5 - k * .13)); if (i0 < 1) continue; const a = p[i0], c = p[Math.max(0, i0 - 3)], an = Math.atan2(c[1] - a[1], c[0] - a[0]), w = lerp(46, 17, E.out2(i0 / (n - 1))) + 7;
      con(g, { x: a[0], y: a[1], rot: an }, g => { const q = [[-10, -w * .8]]; for (let j = 0; j <= 6; j++) { const u = j / 6; q.push([(j % 2 ? 26 : 62) + 12 * Math.sin(u * 3), lerp(-w, w, u)]); } q.push([-10, w * .8]); Z.pieza(g, poli(q), k % 2 ? C.emu2 : C.emu, { canto: 1.6, luz: .3 }); }); } });
  Z.sombra(g, alt, g => cuerpoEmu(g));
  if (o.medalla > 0) { const L = Math.hypot(hx - b0[0], hy - b0[1]), dx = (hx - b0[0]) / L, dy = (hy - b0[1]) / L, qx = b0[0] + dx * 78, qy = b0[1] + dy * 78, e = E.back(clamp(o.medalla)), mece = Math.sin(o.medalla * 14) * .16 * (1 - clamp(o.medalla)); con(g, { x: qx, y: qy, s: e, rot: mece }, g => { const I = [dy * 4, -dx * 4], D = [-dy * 30, dx * 30], M = [-6, 98]; Z.sombra(g, 6, g => { for (const [p, c] of [[I, C.rojo], [D, C.teal]]) { const l = Math.hypot(M[0] - p[0], M[1] - p[1]), nx = -(M[1] - p[1]) / l * 9, ny = (M[0] - p[0]) / l * 9; Z.pieza(g, poli([[p[0] - nx, p[1] - ny], [p[0] + nx, p[1] + ny], [M[0] + nx, M[1] + ny], [M[0] - nx, M[1] - ny]]), c, { canto: 1.6 }); } }); con(g, { x: M[0], y: M[1] - 48, s: 1.2 }, g => { g.scale(dir, 1); medalla(g); }); }); }
  Z.sombra(g, alt, g => con(g, { x: hx, y: hy, rot: crot - incl }, g => cabezaEmu(g, o)));
  g.restore();
}
function medalla(g) { Z.sombra(g, 7, g => { 
  Z.pieza(g, Z.tijera(Array.from({ length: 20 }, (_, i) => { const a = i / 20 * TAU, r = i % 2 ? 27 : 34; return [Math.cos(a) * r, 64 + Math.sin(a) * r]; }), true, .3), C.sol, { canto: 2 }); texto(g, '1', 0, 66, { f: 'Alfa Slab One', px: 34, w: 400, col: C.tinta }); }); }

// ---- MILITARES -------------------------------------------------------------
function sombrero(g) { const c = guarda('sombr', 220, 130, q => { q.translate(110, 92);
  Z.pieza(q, Z.tijera([[-92, 6], [-60, -8], [0, -12], [62, -8], [88, -2], [96, 8], [50, 18], [-40, 18]], true, 1), C.caqui2, { canto: 2.2 });
  Z.pieza(q, Z.tijera([[-48, 2], [-44, -44], [-22, -66], [2, -56], [26, -66], [46, -42], [50, 2], [0, 8]], true, 1), C.caqui, { canto: 2.2, volumen: 1 }); Z.pieza(q, poli([[-49, -14], [50, -14], [51, 4], [-49, 4]]), C.cuero, { canto: 1.2 });
  Z.pieza(q, Z.tijera([[-94, 6], [-104, -34], [-78, -58], [-54, -40], [-50, 4]], true, 1), C.caqui2, { canto: 2 }); q.fillStyle = C.sol; q.beginPath(); q.arc(-77, -28, 9, 0, TAU); q.fill(); }, 2); pon(g, c, 0, 0, { ax: .5, ay: 92 / 130 }); }
function cabezaSol(g, { bigote = 0, piel = C.piel, mira = 0, boca = 0, giro = 0, ceja = 0 }) {
  Z.pieza(g, Z.tijera([[-22, 24], [-20, 52], [22, 52], [22, 24]], true, .6), osc(piel, -.16), { canto: 1.6 });
  Z.pieza(g, Z.tijera(elipse(0, 0, 46, 50, 12), true, 1, 3), piel, { canto: 2.2, volumen: 1 }); Z.pieza(g, Z.tijera(elipse(-47, 6, 10, 14, 8), true, .4), piel, { canto: 1.4 });
  const m = mira * 8 + giro * 14; for (const k of [-1, 1]) { g.fillStyle = C.tinta; g.beginPath(); g.ellipse(k * 17 + 6 + m, -4, 4.6, 6.2, 0, 0, TAU); g.fill(); g.save(); g.translate(k * 17 + 6 + m, -20); g.rotate(k * ceja); g.fillRect(-11, -3, 22, 5.5); g.restore(); }
  Z.pieza(g, Z.tijera([[2 + m, 2], [16 + m, 14], [2 + m, 18]], true, .4), osc(piel, -.14), { canto: 1, luz: .2 });
  if (boca > 0) { g.fillStyle = '#6e2418'; g.beginPath(); g.ellipse(6 + m, 34, 11, 3 + boca * 9, 0, 0, TAU); g.fill(); } else { g.strokeStyle = '#6e2418'; g.lineWidth = 3.4; g.lineCap = 'round'; g.beginPath(); g.moveTo(-5 + m, 33); g.quadraticCurveTo(6 + m, 35, 17 + m, 31); g.stroke(); }
  if (bigote) Z.pieza(g, Z.tijera([[6 + m, 18], [30 + m, 20], [42 + m, 32], [22 + m, 30], [6 + m, 26], [-10 + m, 30], [-30 + m, 32], [-18 + m, 20]], true, .6), bigote, { canto: 1.4, luz: .25 });
}
function miembro(g, a, b, c, w, col, mano) { const h = (p, q, w0, w1, co) => { const an = Math.atan2(q[1] - p[1], q[0] - p[0]) + Math.PI / 2, x = Math.cos(an), y = Math.sin(an); Z.pieza(g, Z.tijera([[p[0] + x * w0, p[1] + y * w0], [q[0] + x * w1, q[1] + y * w1], [q[0] - x * w1, q[1] - y * w1], [p[0] - x * w0, p[1] - y * w0]], true, .5), co, { canto: 1.8, luz: .35 }); };
  h(b, c, w * .92, w * .74, mano === 'bota' ? '#b7a271' : col); g.fillStyle = Z.llena(g, col); g.beginPath(); g.arc(b[0], b[1], w * .9, 0, TAU); g.fill(); h(a, b, w, w * .9, col);
  if (mano === 'bota') con(g, { x: c[0], y: c[1] }, g => Z.pieza(g, Z.tijera([[-14, -10], [12, -10], [16, 4], [42, 10], [44, 20], [-15, 20]], true, .6), C.cuero, { canto: 2 }));
  else if (mano) con(g, { x: c[0], y: c[1] }, g => Z.pieza(g, Z.tijera(elipse(0, 3, 14, 15, 9), true, .5), mano, { canto: 1.6 })); }
// soldado de pie: pies en y = 0, ≈ 480 de alto. marcha = fase; brD/brI = destino de cada mano
function soldado(g, { x, y, s = 1, dir = 1, marcha = null, brD = [70, -190], brI = [-66, -190], alt = 9, piel = C.piel, crot = 0, sudor = 0, ...o }) {
  g.save(); g.translate(x, y); g.scale(s * dir, s); const m = marcha === null ? 0 : Math.sin(marcha), b = marcha === null ? 0 : -Math.abs(Math.cos(marcha)) * 9; const pie = k => marcha === null ? [k * 26, -20] : [k * 14 + k * m * 48, -20 + Math.min(0, -Math.max(0, k * Math.cos(marcha)) * 34)];
  for (const k of [-1, 1]) Z.sombra(g, alt * .6, g => { const p = pie(k), [r, f] = dosHuesos(k * 18, -190 + b, p[0], p[1], 88, 88, -1); miembro(g, [k * 18, -190 + b], r, f, 23, C.caqui2, 'bota'); });
  if (marcha !== null) { brD = [44 - m * 60, -196 + b]; brI = [-44 + m * 60, -196 + b]; }
  Z.sombra(g, alt * .7, g => { const [c, f] = dosHuesos(-52, -322 + b, brI[0], brI[1] + b, 76, 74, 1); miembro(g, [-52, -322 + b], c, f, 18, osc(C.caqui, -.12), piel); });
  Z.sombra(g, alt, g => { const c = guarda('torso', 180, 230, q => { q.translate(90, 200); Z.pieza(q, Z.tijera([[-62, 0], [-54, -90], [-66, -140], [-40, -164], [0, -170], [40, -164], [66, -140], [54, -90], [62, 0], [0, 8]], true, 1.4), C.caqui, { canto: 2.6, volumen: 1.2 });
    Z.pieza(q, poli([[-56, -70], [56, -70], [57, -50], [-57, -50]]), C.cuero, { canto: 1.8 }); Z.pieza(q, poli([[-14, -74], [14, -74], [14, -46], [-14, -46]]), C.sol, { canto: 1.2 }); Z.pieza(q, poli([[-52, -150], [-36, -160], [50, -72], [36, -68]]), C.cuero, { canto: 1.6 });
    for (const k of [-1, 1]) { Z.pieza(q, poli([[k * 31 - 16, -122], [k * 31 + 16, -122], [k * 31 + 15, -92], [k * 31 - 15, -92]]), osc(C.caqui, -.1), { canto: 1.4 }); q.fillStyle = C.sol; q.beginPath(); q.arc(k * 31, -114, 4, 0, TAU); q.fill(); } Z.pieza(q, poli([[-24, -170], [24, -170], [0, -140]]), osc(C.caqui, .15), { canto: 1.2 }); }, 2); pon(g, c, 0, -178 + b, { ay: 200 / 230 }); });
  Z.sombra(g, alt, g => con(g, { x: 0, y: -400 + b, rot: crot }, g => { cabezaSol(g, { piel, ...o }); con(g, { x: 0, y: -34 + (o.sombY || 0), rot: o.sombRot || 0 }, g => sombrero(g)); }));
  if (sudor) for (let k = 0; k < 3; k++) { const u = (sudor * 1.4 + k / 3) % 1; g.globalAlpha = 1 - u; Z.pieza(g, suave([[-60 - u * 40 - k * 8, -388 - Math.sin(u * 3) * 40], [-52 - u * 40 - k * 8, -368 - Math.sin(u * 3) * 40], [-66 - u * 40 - k * 8, -368 - Math.sin(u * 3) * 40]], true), '#a9d6de', { canto: 1 }); g.globalAlpha = 1; }
  if (o.trae) o.trae(g, b);
  Z.sombra(g, alt * 1.2, g => { const [c, f] = dosHuesos(52, -322 + b, brD[0], brD[1] + b, 76, 74, o.codo || -1); miembro(g, [52, -322 + b], c, f, 18, C.caqui, piel); });
  g.restore();
}
// ametralladora Lewis: camisa ancha, tambor plano arriba, bípode. Boca a la derecha; 0,0 = eje del tambor
function lewis(g, { retro = 0, giro = 0 } = {}) { const c = guarda('lewis', 620, 300, q => { q.translate(250, 130);
  for (const k of [-1, 1]) Z.pieza(q, poli([[176, 18], [188, 18], [190 + k * 46, 140], [178 + k * 46, 140]]), C.acero2, { canto: 2 });
  Z.pieza(q, Z.tijera([[-90, -4], [-210, 8], [-226, 58], [-196, 64], [-150, 36], [-90, 30]], true, 1), C.cuero, { canto: 3, volumen: 1 });
  Z.pieza(q, poli([[-100, -16], [76, -16], [76, 32], [-100, 32]]), C.acero2, { canto: 3 }); Z.pieza(q, Z.tijera([[-60, 30], [-34, 30], [-46, 86], [-74, 84]], true, .8), C.cuero, { canto: 2 });
  Z.pieza(q, Z.tijera([[70, -26], [280, -26], [290, -14], [290, 26], [280, 38], [70, 38]], true, .8), C.acero, { canto: 3, volumen: 1.4 }); q.strokeStyle = 'rgba(0,0,0,.32)'; q.lineWidth = 3; for (const y of [-12, 2, 16, 28]) { q.beginPath(); q.moveTo(80, y); q.lineTo(280, y); q.stroke(); }
  Z.pieza(q, poli([[288, -8], [336, -8], [336, 18], [288, 18]]), C.acero2, { canto: 2 }); Z.pieza(q, poli([[206, -26], [218, -26], [214, -46], [208, -46]]), C.acero2, { canto: 1.4 }); }, 1.5);
  g.save(); g.translate(-retro * 16, 0); pon(g, c, 0, 0, { ax: 250 / 620, ay: 130 / 300 });
  con(g, { x: 6, y: -34, sy: .5 }, g => { Z.pieza(g, suave(elipse(0, 0, 84, 84, 24), true), C.acero, { canto: 9 }); con(g, { rot: giro }, g => { g.strokeStyle = 'rgba(0,0,0,.42)'; g.lineWidth = 4; for (let i = 0; i < 12; i++) { g.beginPath(); g.moveTo(Math.cos(i / 12 * TAU) * 34, Math.sin(i / 12 * TAU) * 34); g.lineTo(Math.cos(i / 12 * TAU) * 76, Math.sin(i / 12 * TAU) * 76); g.stroke(); } }); Z.pieza(g, suave(elipse(0, 0, 27, 27, 16), true), C.acero2, { canto: 5 }); }); g.restore(); }
function bala(g, x, y, s = 1, rot = 0) { const c = guarda('bala', 40, 130, q => { Z.pieza(q, rr(9, 46, 20, 72, 3), '#d9a43a', { canto: 2, volumen: .8 }); Z.pieza(q, suave([[10, 48], [11, 26], [19, 6], [27, 26], [28, 48]], true), '#a8623a', { canto: 1.6 }); q.fillStyle = 'rgba(0,0,0,.35)'; q.fillRect(9, 106, 21, 3.5); }, 2); pon(g, c, x, y, { s, rot }); }
function camion(g, { x, y, s = 1, t = 0, rueda = 0, brinco = 0, dir = 1, carga = null, chofer = null, alt = 10 }) { g.save(); g.translate(x, y); g.scale(s * dir, s);
  const c = guarda('camion', 860, 430, q => { q.translate(400, 380);
    Z.pieza(q, poli([[-380, -110], [330, -110], [330, -84], [-380, -84]]), C.acero2, { canto: 3 });
    Z.pieza(q, Z.tijera([[60, -110], [60, -330], [90, -350], [196, -350], [218, -326], [232, -214], [232, -110]], true, 1.2), C.verde, { canto: 4, volumen: 1.4 }); Z.pieza(q, Z.tijera([[118, -320], [186, -320], [202, -222], [118, -222]], true, .8), '#bfe0dc', { canto: 1 });
    Z.pieza(q, Z.tijera([[230, -216], [366, -200], [382, -180], [384, -104], [230, -104]], true, 1), C.verde, { canto: 4, volumen: 1.2 }); q.strokeStyle = 'rgba(0,0,0,.3)'; q.lineWidth = 5; for (let i = 0; i < 5; i++) { q.beginPath(); q.moveTo(262 + i * 20, -182); q.lineTo(262 + i * 20, -128); q.stroke(); }
    Z.pieza(q, suave(elipse(392, -166, 20, 22, 14), true), C.sol, { canto: 3 }); Z.pieza(q, poli([[376, -92], [424, -92], [424, -74], [376, -74]]), C.acero, { canto: 2 });
    Z.pieza(q, Z.tijera([[210, -84], [226, -138], [290, -154], [352, -138], [372, -84]], true, 1), C.verde2, { canto: 3 });
    for (const yy of [-184, -148]) Z.pieza(q, Z.tijera([[-384, yy], [48, yy + 2], [48, yy + 30], [-384, yy + 28]], true, 1.4, yy), '#b07a45', { canto: 3 }); for (const xx of [-370, -170, 20]) Z.pieza(q, poli([[xx, -204], [xx + 18, -204], [xx + 18, -104], [xx, -104]]), '#8a5a30', { canto: 2.4 }); }, 1.4);
  g.save(); g.translate(0, brinco); g.rotate(Math.sin(brinco * .3) * .014); if (carga) { g.save(); g.beginPath(); g.rect(-900, -1400, 1500, 1278); g.clip(); carga(g); g.restore(); } Z.sombra(g, alt, g => pon(g, c, 0, 0, { ax: 400 / 860, ay: 380 / 430 }));
  if (chofer) { g.save(); g.clip(poli([[121, -318], [184, -318], [199, -224], [121, -224]])); con(g, { x: 154, y: -262, s: .66 }, g => { Z.pieza(g, Z.tijera([[-70, 90], [-54, 56], [54, 56], [70, 90]], true, .6), C.caqui, { canto: 1 }); cabezaSol(g, chofer); con(g, { x: 0, y: -30 }, g => sombrero(g)); }); g.restore(); } g.restore();
  const r = guarda('rueda', 190, 190, q => { q.translate(95, 95); Z.pieza(q, Z.tijera(elipse(0, 0, 82, 82, 22), true, .8), C.tinta, { canto: 4 }); Z.pieza(q, suave(elipse(0, 0, 56, 56, 20), true), '#c9b08a', { canto: 1 }); q.fillStyle = C.tinta; for (let i = 0; i < 8; i++) { q.save(); q.rotate(i / 8 * TAU); q.beginPath(); q.moveTo(18, -4); q.lineTo(52, -15); q.lineTo(52, 15); q.lineTo(18, 4); q.fill(); q.restore(); } Z.pieza(q, suave(elipse(0, 0, 17, 17, 12), true), C.rojo, { canto: 2 }); }, 1.4);
  for (const xx of [-270, 292]) Z.sombra(g, alt * .8, g => pon(g, r, xx, -84, { rot: rueda })); g.restore(); }

// ---- ESCENARIO -------------------------------------------------------------
function espiga(g, x, y, s, rot, k = 0) { const c = guarda('esp' + k, 120, 520, q => { const col = k % 2 ? C.trigo2 : C.trigo; Z.pieza(q, poli([[57, 130], [64, 130], [67, 516], [55, 516]]), osc(col, -.12), { canto: 1.6, luz: .3 });
  for (let i = 5; i >= 0; i--) for (const l of [-1, 1]) { q.save(); q.translate(60, 60 + i * 27); q.rotate(l * .5); Z.pieza(q, suave([[0, 16], [l * 15, -4], [l * 5, -32], [-l * 5, -6]], true), i % 2 ? col : osc(col, .12), { canto: 1.6 }); q.restore(); }
  Z.pieza(q, suave([[60, 66], [70, 40], [60, 6], [50, 40]], true), osc(col, .15), { canto: 1.6 }); Z.pieza(q, suave([[61, 380], [90, 300], [112, 262], [96, 330]], true), osc(col, -.18), { canto: 1.4 }); }, 1.2); pon(g, c, x, y, { ay: 1, s, rot }); }
// hilera de trigo pintada una vez, con vaivén por inclinación
function hilera(g, y, s, sem, t, paso_ = 46, osco = 0) { const c = guarda('hil' + sem, 2300, 520 * s, q => { const r = azar(sem); q.shadowColor = 'rgba(80,35,8,.5)'; q.shadowBlur = 9; q.shadowOffsetX = 4; q.shadowOffsetY = 5; for (let x = 0; x < 2300; x += paso_ * s) espiga(q, x + (r() - .5) * 18, 520 * s + r() * 30, s * (.88 + r() * .22), (r() - .5) * .16, (r() * 4) | 0); if (osco) { q.shadowColor = 'transparent'; q.globalCompositeOperation = 'source-atop'; q.fillStyle = `rgba(150,60,20,${osco})`; q.fillRect(0, 0, 2300, 520 * s); } });
  g.save(); g.translate(W / 2, y); g.transform(1, 0, Math.sin(t * 1.7 + sem) * .035, 1, 0, 0); g.drawImage(c, -1150, -520 * s); g.restore(); }
function eucalipto(g, x, y, s, k = 1) { const c = guarda('euc' + k, 420, 560, q => { const r = azar(k); Z.pieza(q, Z.tijera([[196, 556], [204, 380], [176, 260], [130, 190], [142, 182], [196, 240], [214, 300], [232, 220], [286, 150], [296, 160], [246, 250], [232, 390], [238, 556]], true, 1.6, k), C.crema, { canto: 3 });
  for (const [a, b, w, h] of [[120, 160, 104, 62], [300, 130, 100, 60], [210, 92, 128, 70], [170, 200, 80, 40], [280, 200, 74, 40]]) { q.save(); q.shadowColor = 'rgba(40,30,10,.4)'; q.shadowBlur = 10; q.shadowOffsetX = 4; q.shadowOffsetY = 6; Z.pieza(q, Z.tijera(elipse(a, b, w, h, 11).map(p => [p[0] + (r() - .5) * 26, p[1] + (r() - .5) * 20]), true, 3, k), r() < .5 ? C.verde : osc(C.verde, .14), { canto: 3 }); q.restore(); } }, 1.2); Z.sombra(g, 6, g => pon(g, c, x, y, { ay: 1, s })); }
function sol(g, x, y, r, rot, col = C.sol) { const a = guarda('sol' + r + col, r * 3.4, r * 3.4, q => { q.translate(r * 1.7, r * 1.7); Z.pieza(q, Z.tijera(Array.from({ length: 36 }, (_, i) => { const k = i % 2 ? 1.18 : 1.6, a = i / 36 * TAU; return [Math.cos(a) * r * k, Math.sin(a) * r * k]; }), true, 1), osc(col, .3), { canto: 3 }); }), b = guarda('solb' + r + col, r * 2.3, r * 2.3, q => { q.translate(r * 1.15, r * 1.15); Z.pieza(q, Z.tijera(elipse(0, 0, r, r, 18), true, 2.2), col, { canto: 4, volumen: 1.4 }); });
  Z.sombra(g, 6, g => pon(g, a, x, y, { rot })); Z.sombra(g, 10, g => pon(g, b, x, y)); }
function nube(g, x, y, s, k) { const c = guarda('nub' + k, 460, 200, q => { const r = azar(k + 20); Z.pieza(q, Z.tijera([[20, 160], [40, 104], [104, 98], [140, 44], [220, 26], [286, 60], [352, 64], [396, 110], [440, 130], [436, 168], [230, 178]].map(p => [p[0] + (r() - .5) * 20, p[1] + (r() - .5) * 16]), true, 3, k), C.crema, { canto: 3.4 }); }, 1.2); Z.sombra(g, 14, g => pon(g, c, x, y, { s })); }
// paisaje guardado por capas: cielo, sierra, lomas y piso; cx = desplazamiento de cámara para el paralaje
function paisaje(g, { cx = 0, t = 0, cielo = C.cielo, tarde = 0, piso = 830, solx = 1480, soly = 250 } = {}) {
  g.fillStyle = Z.llena(g, cielo); g.fillRect(-300, -300, W + 600, H + 600); sol(g, solx - cx * .04, soly, 118, paso(t, 8) * .1, tarde ? '#ee6a35' : C.sol);
  for (const [x, y, s, k] of [[260, 170, .9, 1], [980, 120, .62, 2], [1790, 330, .7, 3]]) nube(g, x - cx * .07 + t * 5, y, s, k);
  const capa = (n, f, pts, col, s, pulpa) => { const c = guarda('capa' + n + col + piso, 3400, 900, q => { q.shadowColor = 'rgba(70,25,10,.5)'; q.shadowBlur = 20; q.shadowOffsetY = -6; Z.rasgada(q, pts, col, { s, pulpa }); q.setTransform(1, 0, 0, 1, 0, 0); q.shadowColor = 'transparent'; q.globalAlpha = 1; q.globalCompositeOperation = 'destination-in'; const fd = q.createLinearGradient(0, 0, 150, 0); fd.addColorStop(0, 'rgba(0,0,0,0)'); fd.addColorStop(1, '#000'); q.fillStyle = fd; q.fillRect(0, 0, 4000, 1000); }, .8); const x = -((cx * f + 700) % 3200 + 3200) % 3200; for (const k of [0, 1]) if (x + k * 3200 < W + 300) g.drawImage(c, x + k * 3200 - 190, piso - 420, 3400, 900); };
  const on = (a, b, f, n, y) => Array.from({ length: n }, (_, i) => [i * 3400 / (n - 1), y + a * Math.sin(i * 3400 / (n - 1) / 3200 * f * TAU + b)]);     // f entero: se repite cada 3400
  capa('s', .16, on(44, 1, 5, 25, 170), tarde ? '#b8583f' : C.lejos, 3, 7); capa('l', .34, on(36, 3, 4, 21, 280), tarde ? '#96402f' : C.loma, 5, 9);
}
function piso(g, y, col = C.tierra, cx = 0, s = 9) { const c = guarda('piso' + col + s, 3400, 700, q => { q.shadowColor = 'rgba(60,20,8,.55)'; q.shadowBlur = 22; q.shadowOffsetY = -7; Z.rasgada(q, Array.from({ length: 22 }, (_, i) => [i * 3400 / 21, 60 + 10 * Math.sin(i * 3400 / 21 / 3200 * 6 * TAU)]), col, { s, pulpa: 12 }); q.shadowColor = 'transparent'; const r = azar(s); for (let i = 0; i < 90; i++) { const x = r() * 3400, yy = 120 + r() * 520, w = 14 + r() * 60; q.globalAlpha = .4; Z.pieza(q, Z.tijera(elipse(x, yy, w, w * .16, 8), true, 1), osc(col, r() < .5 ? -.22 : .12), { canto: .6, luz: 0 }); q.globalAlpha = 1; } q.setTransform(1, 0, 0, 1, 0, 0); q.shadowColor = 'transparent'; q.globalAlpha = 1; q.globalCompositeOperation = 'destination-in'; const fd = q.createLinearGradient(0, 0, 150, 0); fd.addColorStop(0, 'rgba(0,0,0,0)'); fd.addColorStop(1, '#000'); q.fillStyle = fd; q.fillRect(0, 0, 4000, 1000); }, .8);
  const x = -((cx % 3200) + 3200) % 3200; for (const k of [0, 1]) if (x + k * 3200 < W + 400) g.drawImage(c, x + k * 3200 - 190, y - 60, 3400, 700); }
function matojo(g, x, y, s, k) { const c = guarda('mat' + k, 200, 120, q => { const r = azar(k + 50), p = [[10, 118]]; for (let i = 0; i < 9; i++) { p.push([14 + i * 20 + r() * 8, 20 + r() * 40 + Math.abs(i - 4) * 9]); p.push([24 + i * 20, 84]); } p.push([192, 118]); Z.pieza(q, poli(p), k % 2 ? C.ocre : C.verde, { canto: 2.4 }); }, 1.2); Z.sombra(g, 7, g => pon(g, c, x, y, { ay: 1, s })); }
// estallido de papel
function estallido(g, x, y, r, col, rot = 0, n = 14, sem = 1) { const c = guarda(`est${r}${col}${n}${sem}`, r * 2.4, r * 2.4, q => { q.translate(r * 1.2, r * 1.2); const z = azar(sem); Z.pieza(q, poli(Array.from({ length: n * 2 }, (_, i) => { const a = i / n / 2 * TAU, k = i % 2 ? .58 + z() * .1 : .86 + z() * .24; return [Math.cos(a) * r * k, Math.sin(a) * r * k]; })), col, { canto: 3.4 }); }); pon(g, c, x, y, { rot }); }
