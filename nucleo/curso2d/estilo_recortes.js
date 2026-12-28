// curso2d/estilo_recortes.js: papel recortado de verdad (fibra, canto con grosor, borde de tijera, rasgado con pulpa blanca, sombra según la altura)
'use strict';
const REC = {
  tx: null,
  prepara() { this.tx = texRuido(512, 11, { oct: 4, esc: 5, cont: 34, fino: 26 }); this.fib = guarda('fibras', 512, 512, g => {
    const r = azar(5); g.lineCap = 'round'; for (let i = 0; i < 900; i++) { const x = r() * 512, y = r() * 512, a = r() * TAU, l = 4 + r() * 15;
      g.strokeStyle = r() < .5 ? `rgba(255,255,255,${.1 + r() * .18})` : `rgba(0,0,0,${.05 + r() * .1})`; g.lineWidth = .5 + r() * .8;
      g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * .5 + r() * 4, y + Math.sin(a) * l * .5 + r() * 4, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); } }); },
  // hoja de papel de color (mosaico 1024) con fibras y manchas
  hoja(col) { return guarda('hoja' + col, 512, 512, g => { g.fillStyle = col; g.fillRect(0, 0, 512, 512);
    g.globalCompositeOperation = 'soft-light'; g.globalAlpha = .85; g.drawImage(this.tx, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = .55; g.drawImage(this.fib, 0, 0, 512, 512); }); },
  llena(g, col, ox = 0, oy = 0) { const p = g.createPattern(this.hoja(col), 'repeat'); p.setTransform(new DOMMatrix().translate(ox, oy)); return p; },
  // borde de tijera: puntos muestreados con temblor de baja frecuencia y pequeñas facetas rectas
  tijera(pts, cerrado = true, f = 1.6, s = 1) { const q = muestrea(pts, cerrado, 15); return poli(q.map((p, i) => [p[0] + ruido(i * .7, s) * f, p[1] + ruido(i * .7, s + 9) * f]), cerrado); },
  // pinta una pieza de papel en g (coordenadas propias). canto = grosor visible abajo-derecha; luz = filo claro arriba-izquierda
  pieza(g, ruta, col, { canto = 2.2, luz = .5, ox = 0, oy = 0, volumen = 0 } = {}) {
    for (const [k, o] of [[1.6, .16], [3, .11], [4.6, .07]]) { g.save(); g.translate(k * canto * .45, k * canto * .72); g.fillStyle = `rgba(48,22,8,${o})`; g.fill(ruta); g.restore(); }   // relieve entre piezas, sin difuminar
    g.save(); g.translate(canto * .7, canto); g.fillStyle = osc(col, -.38); g.fill(ruta); g.restore();
    g.fillStyle = this.llena(g, col, ox, oy); g.fill(ruta);
    g.save(); g.clip(ruta);
    if (volumen) { g.globalCompositeOperation = 'multiply'; g.strokeStyle = osc(col, -.3); g.globalAlpha = .16 * volumen; for (const k of [46, 28, 13]) { g.save(); g.translate(-k * .28, -k * .34); g.lineWidth = k; g.stroke(ruta); g.restore(); } g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; }
    g.strokeStyle = `rgba(255,255,255,${luz})`; g.lineWidth = 2.6; g.translate(1, 1.2); g.stroke(ruta); g.restore();
  },
  // banda rasgada (loma, piso): borde superior con pulpa blanca. pts = perfil de izquierda a derecha
  rasgada(g, pts, col, { alto = 700, pulpa = 9, s = 1, canto = 2 } = {}) {
    const q = muestrea(pts, false, 6), borde = q.map((p, i) => [p[0], p[1] + ruido(i * .45, s) * 4 + ruido(i * 1.7, s + 3) * 2.2]);
    const blanco = borde.map((p, i) => [p[0], p[1] - pulpa * (.45 + .55 * (ruido(i * .3, s + 7) * .5 + .5)) - Math.abs(ruido(i * 2.1, s + 5)) * 3]);
    const cierra = b => poli([...b, [b[b.length - 1][0], b[b.length - 1][1] + alto], [b[0][0], b[0][1] + alto]]);
    g.fillStyle = this.llena(g, '#f7efe0'); g.fill(cierra(blanco)); const r = cierra(borde);
    g.fillStyle = this.llena(g, col, s * 90, 40); g.fill(r); g.save(); g.clip(r); g.strokeStyle = osc(col, -.35); g.globalAlpha = .28; g.lineWidth = 3; g.stroke(poli(borde, false)); g.restore(); },
  // sombra: envuelve el dibujo de sprites. alt = altura sobre el papel. El dibujo va a una hoja aparte y su sombra se difumina a 1/4 de tamaño:
  // con shadowBlur directo cada cuadro tardaba 5 s por procesador o pedía ~8 GB por tarjeta
  pila: [], nivel: 0,
  sombra(g, alt, fn, col = '60,30,12') { const n = this.nivel++, F = 4; if (!this.pila[n]) this.pila[n] = [lienzo(W, H), lienzo(W / F, H / F), lienzo(W / F, H / F)];
    const [A, B, C] = this.pila[n], a = A.getContext('2d'), b = B.getContext('2d'), c = C.getContext('2d'); a.setTransform(1, 0, 0, 1, 0, 0); a.globalAlpha = 1; a.clearRect(0, 0, W, H); a.save(); a.setTransform(g.getTransform()); fn(a); a.restore(); this.nivel--;
    b.globalCompositeOperation = 'copy'; b.drawImage(A, 0, 0, W / F, H / F); b.globalCompositeOperation = 'source-in'; b.fillStyle = `rgb(${col})`; b.fillRect(0, 0, W / F, H / F);
    c.globalCompositeOperation = 'copy'; c.filter = `blur(${(4 + alt * 1.25) / 2 / F}px)`; c.drawImage(B, 0, 0); c.filter = 'none';
    g.save(); const q = g.globalAlpha; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = q * clamp(.62 - alt * .006, .26, .62); g.drawImage(C, alt * .55, alt * .9, W, H); g.globalAlpha = q; g.drawImage(A, 0, 0); g.restore(); },
  // letra recortada: cada letra en su cuadro de papel torcido. Devuelve canvas por letra
  letra(ch, px, col, tinta, s = 1, fam = 'Alfa Slab One') { return guarda(`L${ch}|${px}|${col}|${tinta}|${s}`, px * 1.2, px * 1.3, g => { const w = px * 1.2, h = px * 1.3, m = px * .08, r = azar(s * 7 + ch.charCodeAt(0));
    const j = () => (r() - .5) * px * .09; this.pieza(g, poli([[m + j(), m + j()], [w * .5, m + j() * .6], [w - m + j(), m + j()], [w - m + j(), h - m + j()], [w * .45, h - m + j() * .6], [m + j(), h - m + j()]]), col, { canto: px * .022, ox: r() * 400, oy: r() * 400 });
    texto(g, ch, w / 2, h * .53, { f: fam, px: px * .84, w: 400, col: tinta }); }, 1); },
  // palabra de letras recortadas; ent(i) = 0..1 aparición de cada letra
  palabra(g, s, x, y, px, { cols = ['#e2502f', '#f3e6cc', '#2d5a66', '#f0b02f'], tintas = ['#fff4df', '#2a211c', '#fff4df', '#2a211c'], ent = () => 1, sem = 3, alt = 9, paso = 1.02, t = 0, fam } = {}) {
    const r = azar(sem), an = [...s].map(c => c === ' ' ? px * .5 : /[1Iil.,:]/.test(c) ? px * .98 * paso : px * 1.08 * paso), tot = an.reduce((a, b) => a + b, 0); let cx = x - tot / 2;
    [...s].forEach((c, i) => { const w = an[i]; const ro = (r() - .5) * .13, dy = (r() - .5) * px * .1, k = (i + sem) % cols.length; if (c !== ' ') { const u = ent(i); if (u > 0) { const e = E.back(clamp(u));
      this.sombra(g, alt + (1 - e) * 60, g => pon(g, this.letra(c, px, cols[k], tintas[k], sem + i, fam), cx + w / 2, y + dy, { s: lerp(1.9, 1, clamp(e, 0, 1.15)), rot: ro + (1 - u) * .5 + ruido(t * 4 + i * 5, 2) * .008, a: clamp(u * 4) })); } } cx += w; }); },
  // tira de papel con texto (rótulo): ancho según el texto
  tira(g, s, x, y, { px = 54, col = '#f7efe0', tinta = '#2a211c', rot = -.02, u = 1, alt = 8, fam = 'Archivo Black', al = 'center', w = 400 } = {}) { if (u <= 0) return; const an = ancho(g, s, { f: fam, px, w }) + px * 1.1, h = px * 1.55, e = E.back(clamp(u));
    const c = guarda(`T${s}|${px}|${col}`, an + 20, h + 20, q => { const r = azar(s.length + px), j = k => (r() - .5) * k; const p = []; const n = 7; for (let i = 0; i <= n; i++) p.push([10 + an * i / n, 10 + j(5)]); for (let i = 0; i <= 5; i++) p.push([10 + an + (i % 2 ? -7 : 5) + j(4), 10 + h * i / 5]);
      for (let i = n; i >= 0; i--) p.push([10 + an * i / n, 10 + h + j(5)]); for (let i = 5; i >= 0; i--) p.push([10 + (i % 2 ? 7 : -5) + j(4), 10 + h * i / 5]); this.pieza(q, poli(p), col, { canto: 2.4 }); texto(q, s, an / 2 + 10, h * .54 + 10, { f: fam, px, w, col: tinta }); }, 1.5);
    this.sombra(g, alt + (1 - e) * 30, g => pon(g, c, x, y, { ax: al === 'left' ? 0 : al === 'right' ? 1 : .5, sx: clamp(e, .01, 1.2), sy: lerp(.7, 1, clamp(e)), rot })); },
  // luz general de mesa de animación: cálida arriba-izquierda y viñeta
  luz(g) { const d = g.createRadialGradient(W * .32, H * .2, 80, W * .5, H * .5, W * .72); d.addColorStop(0, 'rgba(255,238,200,.20)'); d.addColorStop(.5, 'rgba(255,230,190,0)'); d.addColorStop(1, 'rgba(70,24,8,.34)'); g.fillStyle = d; g.fillRect(0, 0, W, H); },
};
