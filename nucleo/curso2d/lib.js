// curso2d/lib.js: base común de las piezas 2D del curso (Canvas 2D, determinista: pinta(t) siempre da el mismo cuadro).
// Nació el 27-dic-2026 (camarada Ajolote). No depende del motor de la fábrica. Cada pieza = videos/curso_<x>/escena.js
// que define window.PIEZA = {fps, prepara(), pinta(ctx, t)}. Se captura con nucleo/curso2d/pinta.py.
'use strict';
const W = 1920, H = 1080, TAU = Math.PI * 2;

// ---------- números y curvas de tiempo
const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x;
const lerp = (a, b, u) => a + (b - a) * u;
const E = {
  lin: u => u, in2: u => u * u, out2: u => 1 - (1 - u) ** 2, io2: u => u < .5 ? 2 * u * u : 1 - (-2 * u + 2) ** 2 / 2,
  in3: u => u ** 3, out3: u => 1 - (1 - u) ** 3, io3: u => u < .5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2,
  out5: u => 1 - (1 - u) ** 5, io5: u => u < .5 ? 16 * u ** 5 : 1 - (-2 * u + 2) ** 5 / 2,
  back: u => { const c = 1.70158; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2; },          // se pasa y regresa
  backS: u => { const c = .9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2; },               // igual, más discreto
  elast: u => u <= 0 ? 0 : u >= 1 ? 1 : 2 ** (-10 * u) * Math.sin((u * 10 - .75) * TAU / 3) + 1,
  bota: u => { const n = 7.5625, d = 2.75; if (u < 1 / d) return n * u * u; if (u < 2 / d) { u -= 1.5 / d; return n * u * u + .75; }
    if (u < 2.5 / d) { u -= 2.25 / d; return n * u * u + .9375; } u -= 2.625 / d; return n * u * u + .984375; },
};
// avance 0..1 desde t0 durante d segundos, con curva
const av = (t, t0, d = .5, e = E.io3) => e(clamp((t - t0) / d));
// entra en t0 y sale en t1 (0→1→0)
const ventana = (t, t0, t1, din = .4, dout = .35) => Math.min(av(t, t0, din, E.out3), 1 - av(t, t1, dout, E.in2));
// valor por puntos [[t, v], …] (v número o arreglo), con curva entre puntos
function pista(t, pts, e = E.io3) {
  if (t <= pts[0][0]) return pts[0][1];
  for (let i = 1; i < pts.length; i++) if (t <= pts[i][0]) {
    const [a, va] = pts[i - 1], [b, vb, e2] = pts[i], u = (e2 || e)(clamp((t - a) / (b - a || 1e-6)));
    return Array.isArray(va) ? va.map((x, k) => lerp(x, vb[k], u)) : lerp(va, vb, u);
  }
  return pts[pts.length - 1][1];
}
function azar(semilla) { let a = (semilla * 2654435761) >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let r = Math.imul(a ^ (a >>> 15), 1 | a);
  r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r; return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; }
const h1 = (i, s = 0) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
const ruido = (x, s = 0) => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(h1(i, s), h1(i + 1, s), u) * 2 - 1; };  // -1..1
const paso = (t, fps) => Math.floor(t * fps + 1e-6) / fps;      // «a doces»: congela el tiempo a fps cuadros por segundo

// ---------- anclas a la voz (timeline.json de la fábrica)
const TL = window.TIMELINE;
const _norm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
const FR = {}; const ESC = {};
if (TL) TL.escenas.forEach(e => { ESC[e.id] = e; e.frases.forEach(f => FR[f.key] = f); });
// inicio (s) de la n-ésima palabra que empieza así dentro de una frase; revienta si no existe (para no anclar al aire)
function P(clave, palabra, n = 1, fin = false) {
  const f = FR[clave]; if (!f) throw new Error('No existe la frase ' + clave);
  const q = _norm(palabra); let k = 0;
  for (const w of f.words) if (_norm(w.w).startsWith(q) && ++k === n) return fin ? w.e : w.s;
  throw new Error(`«${palabra}» (${n}) no está en ${clave}: ${f.words.map(w => w.w).join(' ')}`);
}
const T0 = c => FR[c].t0, T1 = c => FR[c].t1;

// ---------- lienzos y piezas pintadas una sola vez
function lienzo(w, h) { const c = document.createElement('canvas'); c.width = Math.ceil(w); c.height = Math.ceil(h); return c; }
const _cache = new Map();
// guarda(clave, w, h, fn(ctx)) → canvas pintado una vez; k = sobremuestreo (2 = nítido aunque se acerque)
function guarda(clave, w, h, fn, k = 1) {
  if (!_cache.has(clave)) { const c = lienzo(w * k, h * k), g = c.getContext('2d'); g.scale(k, k); fn(g); c._k = k; c._w = w; c._h = h; _cache.set(clave, c); }
  return _cache.get(clave);
}
// pone un canvas guardado con su ancla (0..1) en (x, y), escala y giro
function pon(g, c, x, y, { s = 1, sx = 1, sy = 1, rot = 0, ax = .5, ay = .5, a = 1 } = {}) {
  if (a <= 0 || !s) return; g.save(); g.globalAlpha *= a; g.translate(x, y); g.rotate(rot); g.scale(s * sx, s * sy);
  g.drawImage(c, -c._w * ax, -c._h * ay, c._w, c._h); g.restore();
}
function con(g, { x = 0, y = 0, s = 1, sx = 1, sy = 1, rot = 0, a = 1 }, fn) { g.save(); g.globalAlpha *= a; g.translate(x, y); g.rotate(rot); g.scale(s * sx, s * sy); fn(g); g.restore(); }
// cámara: (cx, cy) = punto del mundo que queda al centro; z = acercamiento
function camara(g, { cx = W / 2, cy = H / 2, z = 1, rot = 0 }, fn) { g.save(); g.translate(W / 2, H / 2); g.rotate(rot); g.scale(z, z); g.translate(-cx, -cy); fn(g); g.restore(); }

// ---------- formas
// curva suave (Catmull-Rom) por puntos → Path2D
function suave(p, cerrado = false, ten = .5) {
  const r = new Path2D(), n = p.length; if (!n) return r; r.moveTo(p[0][0], p[0][1]);
  const g = i => cerrado ? p[(i + n) % n] : p[clamp(i, 0, n - 1)];
  for (let i = 0; i < (cerrado ? n : n - 1); i++) { const a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2), k = ten / 3;
    r.bezierCurveTo(b[0] + (c[0] - a[0]) * k, b[1] + (c[1] - a[1]) * k, c[0] - (d[0] - b[0]) * k, c[1] - (d[1] - b[1]) * k, c[0], c[1]); }
  if (cerrado) r.closePath(); return r;
}
function poli(p, cerrado = true) { const r = new Path2D(); p.forEach((q, i) => i ? r.lineTo(q[0], q[1]) : r.moveTo(q[0], q[1])); if (cerrado) r.closePath(); return r; }
// muestrea una curva suave a puntos cada ~d px (para trazos que se dibujan solos, bordes temblorosos…)
function muestrea(p, cerrado = false, d = 8) {
  const n = p.length, out = [], g = i => cerrado ? p[(i + n) % n] : p[clamp(i, 0, n - 1)];
  for (let i = 0; i < (cerrado ? n : n - 1); i++) { const a = g(i - 1), b = g(i), c = g(i + 1), e = g(i + 2);
    const m = Math.max(1, Math.round(Math.hypot(c[0] - b[0], c[1] - b[1]) / d));
    for (let j = 0; j < m; j++) { const u = j / m, u2 = u * u, u3 = u2 * u;
      out.push([0, 1].map(k => .5 * (2 * b[k] + (c[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * c[k] - e[k]) * u2 + (3 * b[k] - a[k] - 3 * c[k] + e[k]) * u3))); } }
  if (!cerrado) out.push(p[n - 1].slice()); return out;
}
const elipse = (x, y, rx, ry = rx, n = 40, a0 = 0) => Array.from({ length: n }, (_, i) => [x + rx * Math.cos(a0 + i / n * TAU), y + ry * Math.sin(a0 + i / n * TAU)]);
function rr(x, y, w, h, r) { const p = new Path2D(); p.roundRect(x, y, w, h, r); return p; }
// brazo o pierna de dos huesos: devuelve [codo, mano] alcanzable; lado = ±1
function dosHuesos(x0, y0, x1, y1, a, b, lado = 1) {
  let dx = x1 - x0, dy = y1 - y0, d = Math.hypot(dx, dy) || 1e-6; const m = clamp(d, Math.abs(a - b) + .01, a + b - .01);
  dx *= m / d; dy *= m / d; const c = (a * a + m * m - b * b) / (2 * a * m), an = Math.atan2(dy, dx) + lado * Math.acos(clamp(c, -1, 1));
  return [[x0 + Math.cos(an) * a, y0 + Math.sin(an) * a], [x0 + dx, y0 + dy]];
}
// ---------- texto
function texto(g, s, x, y, { f = 'Poppins', px = 60, w = 700, col = '#fff', al = 'center', base = 'middle', borde = 0, colB = '#000', esp = 0, a = 1 } = {}) {
  if (a <= 0) return; g.save(); g.globalAlpha *= a; g.font = `${w} ${Math.max(1, px)}px "${f}"`; g.textAlign = al; g.textBaseline = base; g.letterSpacing = esp + 'px'; g.lineJoin = 'round';
  if (borde) { g.strokeStyle = colB; g.lineWidth = borde * 2; g.strokeText(s, x, y); } g.fillStyle = col; g.fillText(s, x, y); g.restore();
}
const ancho = (g, s, { f = 'Poppins', px = 60, w = 700, esp = 0 } = {}) => { g.save(); g.font = `${w} ${px}px "${f}"`; g.letterSpacing = esp + 'px'; const r = g.measureText(s).width; g.restore(); return r; };
// miles con espacio fino, como se escribe en español
const miles = n => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '\u202f');

// ---------- color
const hex = c => { c = c.replace('#', ''); if (c.length === 3) c = [...c].map(x => x + x).join(''); return [0, 2, 4].map(i => parseInt(c.slice(i, i + 2), 16)); };
const rgb = (c, a = 1) => `rgba(${c.map(x => Math.round(clamp(x, 0, 255))).join(',')},${a})`;
const mez = (a, b, u) => rgb(hex(a).map((x, i) => lerp(x, hex(b)[i], u)));
const osc = (c, k) => { const h = hex(c); return '#' + h.map(x => Math.round(clamp(k < 0 ? x * (1 + k) : x + (255 - x) * k, 0, 255)).toString(16).padStart(2, '0')).join(''); };  // k<0 oscurece, k>0 aclara

// ---------- texturas
// ruido fractal a canvas en gris (media 128). oct = octavas, esc = tamaño de mancha
function texRuido(n, semilla, { oct = 4, esc = 8, cont = 60, fino = 14 } = {}) {
  const c = lienzo(n, n), g = c.getContext('2d'), im = g.createImageData(n, n), r = azar(semilla), capas = [];
  for (let o = 0; o < oct; o++) { const m = Math.max(2, Math.round(esc * 2 ** o)); capas.push([m, Float32Array.from({ length: m * m }, () => r() * 2 - 1), .55 ** o]); }
  const sm = u => u * u * (3 - 2 * u);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { let v = 0;
    for (const [m, G, k] of capas) { const fx = x / n * m, fy = y / n * m, ix = fx | 0, iy = fy | 0, u = sm(fx - ix), w = sm(fy - iy), i1 = (ix + 1) % m, j1 = (iy + 1) % m;
      v += k * lerp(lerp(G[iy * m + ix], G[iy * m + i1], u), lerp(G[j1 * m + ix], G[j1 * m + i1], u), w); }
    const q = 128 + v * cont + (r() - .5) * 2 * fino, i = (y * n + x) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = q; im.data[i + 3] = 255; }
  g.putImageData(im, 0, 0); return c;
}
// viñeta suave en toda la pantalla
function vineta(g, col = '0,0,0', f = .35, r0 = .55) { const d = g.createRadialGradient(W / 2, H / 2, H * r0, W / 2, H / 2, H * 1.12); d.addColorStop(0, `rgba(${col},0)`); d.addColorStop(1, `rgba(${col},${f})`); g.fillStyle = d; g.fillRect(0, 0, W, H); }
