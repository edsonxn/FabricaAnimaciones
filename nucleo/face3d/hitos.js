// Kit Face 3D · construcciones de Juchipila para maqueta.js (29-dic-2026). Las cinco de fotos (dos parroquias, capilla, Bandera, plaza) vienen de
// comida_juchipila/web/mapa3d.js («¿Qué comemos?»); aquí van con sombra, intemperie y luz de noche. Coordenadas: x = oriente, y = norte, metros desde (0,0) del valle.
import { THREE, azar, lienzo, TIT } from './face.js';
import { Lote } from './maqueta.js';

export function construcciones({ esc, fuera, alto, calle, D2, mat: MAT, adentro, huellas, U }) {
  const dest = (x, y, m = 26) => adentro(x, y, m) ? esc : fuera, S = {};
  const GP = {
    caja: new THREE.BoxGeometry(1, 1, 1),
    cil: new THREE.CylinderGeometry(0.5, 0.5, 1, 12),
    oct: new THREE.CylinderGeometry(0.5, 0.5, 1, 8),
    domo: new THREE.SphereGeometry(0.5, 14, 6, 0, Math.PI * 2, 0, Math.PI / 2),      // media esfera con la base en y = 0
    gajo: new THREE.TorusGeometry(0.5, 0.035, 3, 8, Math.PI / 2),                    // nervadura de cúpula (un cuarto de aro)
    arco: new THREE.TorusGeometry(0.5, 0.12, 4, 10, Math.PI),
    bola: new THREE.SphereGeometry(0.5, 8, 6),
    prisma: new THREE.CylinderGeometry(0.5, 0.5, 1, 3),
    medio: new THREE.CylinderGeometry(0.5, 0.5, 1, 12, 1, false, 0, Math.PI),
  };
  function armador() {
    const P = [], N = [], K = [], m = new THREE.Matrix4(), cc = new THREE.Color(), qa = new THREE.Quaternion(), ea = new THREE.Euler(), sa = new THREE.Vector3(), pa = new THREE.Vector3();
    const A = {
      pon(geo, color, x, y, z, sx = 1, sy = 1, sz = 1, ry = 0, rx = 0, rz = 0) {
        const g = geo.index ? geo.toNonIndexed() : geo.clone();
        g.applyMatrix4(m.compose(pa.set(x, y, z), qa.setFromEuler(ea.set(rx, ry, rz, "YXZ")), sa.set(sx, sy, sz)));
        const p = g.attributes.position.array, n = g.attributes.normal.array; cc.set(color);
        for (let i = 0; i < p.length; i++) { P.push(p[i]); N.push(n[i]); }
        for (let i = 0; i < p.length; i += 3) K.push(cc.r, cc.g, cc.b);
        g.dispose(); return A;
      },
      caja: (c, x, y, z, w, h, d, ry = 0) => A.pon(GP.caja, c, x, y + h / 2, z, w, h, d, ry),          // y = base
      cil: (c, x, y, z, r, h, geo = GP.cil) => A.pon(geo, c, x, y + h / 2, z, 2 * r, h, 2 * r),
      domo: (c, x, y, z, r, h) => A.pon(GP.domo, c, x, y, z, 2 * r, 2 * h, 2 * r),
      gajos: (c, x, y, z, r, h, n = 8) => { for (let k = 0; k < n; k++) A.pon(GP.gajo, c, x, y, z, 2.04 * r, 2.04 * h, 2.04 * r, k * Math.PI * 2 / n); return A; },
      bola: (c, x, y, z, r) => A.pon(GP.bola, c, x, y, z, 2 * r, 2 * r, 2 * r),
      cruz: (c, x, y, z, h) => A.caja(c, x, y, z, 0.24, h, 0.24).caja(c, x, y + h * 0.6, z, 0.24, 0.24, h * 0.55),
      // frontón / techo de dos aguas: triángulo con la punta arriba, ancho a lo largo de Z, grueso a lo largo de X (giro extra opcional)
      fronton: (c, x, y, z, ancho, altoT, grueso, ry = 0) => A.pon(GP.prisma, c, x, y + altoT / 3, z, ancho / 0.866, grueso, altoT / 0.75, ry, -Math.PI / 2, Math.PI / 2),
      // vano con arco (puerta, ventana, campanario): eje "x" = en una cara que mira a ±X; "z" = cara que mira a ±Z
      vano: (c, x, y, z, w, h, eje = "x") => {
        const r = w / 2, hb = Math.max(0.1, h - r);
        if (eje === "x") A.caja(c, x, y, z, 0.3, hb, w).pon(GP.cil, c, x, y + hb, z, w, 0.3, w, 0, 0, Math.PI / 2);
        else A.caja(c, x, y, z, w, hb, 0.3).pon(GP.cil, c, x, y + hb, z, w, 0.3, w, 0, Math.PI / 2, 0);
        return A;
      },
      geo() {
        const g = new THREE.BufferGeometry();
        g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3));
        g.setAttribute("normal", new THREE.Float32BufferAttribute(N, 3));
        g.setAttribute("color", new THREE.Float32BufferAttribute(K, 3));
        g.setAttribute("aE", new THREE.Float32BufferAttribute(new Float32Array(P.length / 3), 1)); g.computeBoundingSphere();
        return g;
      },
      malla: () => new THREE.Mesh(A.geo(), MAT),
    };
    return A;
  }
  const ob = new THREE.Object3D(), sombra = m => { m.castShadow = m.receiveShadow = true; return m; };
  function plantar(A, cx, cy, ang, grupo = null, r = 0) { let h = alto(cx, cy); for (let k = 0; r && k < 8; k++) h = Math.max(h, alto(cx + r * Math.cos(k * Math.PI / 4), cy + r * Math.sin(k * Math.PI / 4))); const m = sombra(A.malla()); m.position.set(cx, h - .1, -cy); m.rotation.y = ang; (grupo ?? dest(cx, cy)).add(m); return m; }
  function despejarRect(cx, cy, ang, x0, x1, z0, z1) { huellas.push([cx, cy, Math.cos(ang), Math.sin(ang), x0, x1, z0, z1]); }
  const dentro = (x, y, pl) => { let c = false; for (let i = 0, j = pl.length - 2; i < pl.length; j = i, i += 2) { const xi = pl[i], yi = pl[i + 1], xj = pl[j], yj = pl[j + 1]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
  const centro = p => { const n = p.length / 2 - 1; let x = 0, y = 0; for (let i = 0; i < n; i++) { x += p[2 * i]; y += p[2 * i + 1]; } return [x / n, y / n]; };
  const siembra = (g, col, L, pon, o = {}) => { for (const [f, G] of [[q => adentro(q[0], q[1], 3), esc], [q => !adentro(q[0], q[1], 3), fuera]]) { const l = L.filter(f); if (!l.length) continue; const m = sombra(new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ color: col, roughness: .85, side: o.dos ? 2 : 0, flatShading: !!o.plano, ...(o.mat ?? {}) }), l.length)); m.frustumCulled = false; l.forEach((q, i) => { ob.rotation.set(0, 0, 0); ob.scale.setScalar(1); pon(ob, q, i); ob.updateMatrix(); m.setMatrixAt(i, ob.matrix); if (o.col) m.setColorAt(i, new THREE.Color(o.col(q, i))); }); G.add(m); } };
  const lote = (L, x, y) => { const m = sombra(new THREE.Mesh(L.geo(), MAT)); m.frustumCulled = false; dest(x, y).add(m); return m; };
  const letra = (txt, w, h, fondo, tinta) => new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ roughness: .6, map: lienzo(1024, Math.round(1024 * h / w), (g, W, H) => { if (fondo) { g.fillStyle = fondo; g.fillRect(0, 0, W, H); } g.fillStyle = tinta; g.textAlign = 'center'; g.textBaseline = 'middle'; let f = H * .8; do { g.font = `${f}px ${TIT}`; f -= 2; } while (g.measureText(txt).width > W * .92); g.fillText(txt, W / 2, H * .54); }), transparent: !fondo }));
  // Parroquia de San Francisco de Asís (fotos 18-dic-2026): fachada de cantera rosa-gris mirando al PONIENTE (Jardín Juárez), muros de piedra;
  // UNA torre al norte: base de piedra y tres cuerpos rojo almagre con cornisas blancas, cupulín rojo con linternilla blanca y cruz de hierro;
  // cúpula roja de gajos blancos sobre tambor con óculos y linternilla; bóvedas de color barro sobre la nave; reloj en espadaña amarilla al sur.
  function parroquiaSanFrancisco(cx, cy, ang) {
    const A = armador(), PIE = "#c4ab96", CANT = "#d9a491", ROJO = "#cc5b4e", ROJO2 = "#b3433a", BL = "#f6efe3", OSC = "#4a3128", BOV = "#dfc5a6", AMA = "#e8c14e";
    const L0 = -25, L1 = 25, W = 7, H = 13, XC = 16.5;
    A.caja(PIE, 0, -7, 0, L1 - L0 + 2, 7, 2 * W + 16);                                 // zócalo para la loma
    A.caja(PIE, 0, 0, 0, L1 - L0, H, 2 * W).caja(BL, 0, H, 0, L1 - L0 + 0.6, 0.5, 2 * W + 0.6);
    A.pon(GP.medio, BOV, (L0 + XC - 5) / 2, H + 0.5, 0, 4.4, XC - 5 - L0, 2 * W - 0.6, 0, 0, Math.PI / 2);   // bóveda de cañón color barro
    for (let k = 0; k < 5; k++) A.pon(GP.medio, "#c9a684", L0 + 1.5 + k * 7.3, H + 0.5, 0, 4.7, 0.7, 2 * W - 0.2, 0, 0, Math.PI / 2);   // arcos fajones
    for (let k = 0; k < 5; k++) for (const s of [-1, 1]) A.vano(OSC, L0 + 4 + k * 7.2, 7, s * (W + 0.05), 1.6, 3, "z");
    // crucero, tambor con óculos, cúpula de gajos y linternilla

    A.caja(PIE, XC, 0, 0, 11, H, 2 * W + 9).caja(BL, XC, H, 0, 11.6, 0.5, 2 * W + 9.6);
    A.cil(ROJO, XC, H + 0.5, 0, 5.2, 3.8, GP.oct).cil(BL, XC, H + 4.3, 0, 5.6, 0.5, GP.oct);
    for (let k = 0; k < 8; k++) { const a = (k + 0.5) * Math.PI / 4; A.bola(OSC, XC + Math.cos(a) * 4.95, H + 2.4, Math.sin(a) * 4.95, 0.75); }
    A.domo(ROJO2, XC, H + 4.8, 0, 5.3, 6.2).gajos(BL, XC, H + 4.8, 0, 5.3, 6.2);
    A.cil(BL, XC, H + 10.6, 0, 1.1, 2.3, GP.oct).domo(ROJO2, XC, H + 12.9, 0, 1.25, 1.1).cruz("#3b3430", XC, H + 13.9, 0, 2.4);
    A.caja(PIE, L1 + 2, 0, 0, 4, H - 1, 2 * W - 3);                                     // ábside
    // fachada de cantera con portada labrada, puerta de arco, ventana del coro y nichos; remate escalonado con perillones
    A.caja(PIE, L0 - 0.5, 0, 0, 1, H + 3, 2 * W);
    A.caja(CANT, L0 - 1.1, 0, 0, 0.6, 12.5, 7).caja(CANT, L0 - 0.9, H + 3, 0, 1, 2.6, 5).caja(CANT, L0 - 0.9, H + 5.6, 0, 1, 1.2, 2.4);
    A.vano(OSC, L0 - 1.45, 0, 0, 3.2, 5.6).bola(OSC, L0 - 1.35, 8.6, 0, 1.05);
    for (const s of [-1, 1]) A.vano(OSC, L0 - 1.45, 5.6, s * 2.5, 0.9, 1.9).bola(CANT, L0 - 1, H + 3.4, s * 6.4, 0.45).bola(CANT, L0 - 1, H + 5.9, s * 2.9, 0.35);
    // torre (norte = −Z): base de piedra + 3 cuerpos rojos con vanos y pilastras blancas + cupulín
    const TX = L0 + 4, TZ = -W - 4;
    A.caja(PIE, TX, 0, TZ, 8, 16, 8).caja(BL, TX, 16, TZ, 8.6, 0.6, 8.6);
    let yT = 16.6;
    for (const [w, h] of [[6.6, 5.6], [5.8, 5], [5, 4.4]]) {
      A.caja(ROJO, TX, yT, TZ, w, h, w);
      for (const s of [-1, 1]) {
        A.vano(OSC, TX + s * (w / 2 + 0.02), yT + 0.9, TZ, 1.5, h - 1.8).vano(OSC, TX, yT + 0.9, TZ + s * (w / 2 + 0.02), 1.5, h - 1.8, "z");
        for (const t of [-1, 1]) A.caja(BL, TX + s * (w / 2 - 0.2), yT, TZ + t * (w / 2 - 0.2), 0.55, h, 0.55);
      }
      A.caja(BL, TX, yT + h, TZ, w + 0.7, 0.55, w + 0.7);
      yT += h + 0.55;
    }
    A.cil(BL, TX, yT, TZ, 2.7, 0.5, GP.oct).domo(ROJO2, TX, yT + 0.5, TZ, 2.6, 3.4);
    A.cil(BL, TX, yT + 3.6, TZ, 0.8, 1.9, GP.oct).domo(ROJO2, TX, yT + 5.5, TZ, 0.9, 0.8).cruz("#3b3430", TX, yT + 6.2, TZ, 2.6);
    // anexo del sur con la espadaña amarilla del reloj
    A.caja("#ead9bd", L0 + 6, 0, W + 4.5, 12, 8, 9);
    A.caja(AMA, L0 + 1, 8, W + 4.5, 0.9, 3.2, 4).fronton(AMA, L0 + 1, 11.2, W + 4.5, 4, 1.1, 0.9);
    A.pon(GP.cil, BL, L0 + 0.45, 9.6, W + 4.5, 2, 0.2, 2, 0, 0, Math.PI / 2).caja(OSC, L0 + 0.32, 9.6, W + 4.5, 0.05, 0.8, 0.12);
    despejarRect(cx, cy, ang, L0 - 3, L1 + 6, -W - 10, W + 11);
    return plantar(A, cx, cy, ang);
  }

  // Capilla de San Francisco (barrio de San Francisco, García Salinas y Ramón Corona; Street View oct-2024): capilla MODERNA con la fachada al
  // poniente: aletas verticales de concreto blanco en dos grupos que suben hacia afuera, muros naranja, vitral de colores sobre la puerta,
  // marquesina curva blanca y cruz metálica en lo alto; la nave blanca corre a lo largo de Ramón Corona con ventanas altas y angostas.
  function capillaSanFrancisco(cx, cy, ang) {
    const A = armador(), BL = "#f7f5ef", NAR = "#d4773a", OSC = "#3b4554", GRIS = "#d3cec4";
    const F = -14, L = 28, W = 6.5, H = 9;
    A.caja(BL, F + L / 2, -7, 0, L + 2, 7, 2 * W + 1);
    A.caja(BL, F + L / 2, 0, 0, L, H, 2 * W).caja(GRIS, F + L / 2, H, 0, L + 0.4, 0.4, 2 * W + 0.4);
    for (let x = F + 5; x < F + L - 2; x += 3.4) for (const s of [-1, 1]) A.caja(OSC, x, 2.2, s * (W + 0.05), 0.8, 5, 0.14);
    // fachada: muros naranja, puerta, vitral y marquesina
    A.caja(NAR, F - 0.5, 0, -4, 1.2, 8.5, 5).caja(NAR, F - 0.5, 0, 4, 1.2, 10.5, 5).caja(NAR, F - 0.7, 4.4, 0, 0.6, 5.2, 3.4);
    for (const s of [-1, 1]) for (let k = 0; k < 3; k++) A.caja(OSC, F - 1.15, 2 + k * 2.6, s * 4.33, 0.1, 1.7, 0.6);
    A.caja("#3f2c22", F - 1.05, 0, 0, 0.2, 4.3, 3);
    const VIT = ["#2f62b0", "#f2c230", "#c8392f", "#3f9a57", "#7a4fb0", "#f08a2c"];
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) A.caja(VIT[(i * 3 + j * 2) % 6], F - 1.05, 5 + j * 0.95, -0.95 + i * 0.95, 0.12, 0.9, 0.9);
    A.pon(GP.caja, BL, F - 1.5, 10.3, 0.4, 2.2, 0.7, 7.4, 0, -0.2);
    // aletas de concreto: izquierda (norte) y derecha (sur), la más alta afuera con la cruz
    [12.5, 13.6, 14.8, 15.8].forEach((h, i) => A.caja(BL, F - 1.2, 0, -2.6 - i * 1.15, 2.8, h, 0.45));
    [11.5, 13.3, 15.2, 17.4].forEach((h, i) => A.caja(BL, F - 1.2, 0, 2.6 + i * 1.15, 2.8, h, 0.45));
    A.cruz("#6c6c70", F - 1.2, 17.4, 6.05, 3.4);
    A.caja(GRIS, F - 4, -0.5, 0, 6, 0.75, 2 * W + 2).caja(GRIS, F - 7.4, -0.5, 0, 1, 0.4, 2 * W);   // atrio con escalones
    despejarRect(cx, cy, ang, F - 8, F + L + 2, -W - 2, W + 2);
    return plantar(A, cx, cy, ang);
  }

  // Parroquia del Sagrado Corazón (calle Aguascalientes; fotos y Street View): TODA de cantera blanca; fachada plana con pilastras, puerta de arco
  // y nicho con frontón triangular; DOS torres gemelas de tres cuerpos (cuadrado con columnas, octágono, linternilla) con cupulín y cruz;
  // atrio al frente con barda blanca y portón de arco rematado con cruz; mira al SSO.
  function sagradoCorazon(cx, cy, ang) {
    const A = armador(), BL = "#f4f0e8", GR = "#d8d1c3", OSC = "#4b4038", HIE = "#6f6760";
    const F = -15, L = 30, W = 7, H = 12, FW = 10;
    A.caja(BL, F + L / 2 - 5, -7, 0, L + 12, 7, 2 * FW + 4);
    A.caja(BL, F + L / 2, 0, 0, L, H, 2 * W).caja(GR, F + L / 2, H, 0, L + 0.5, 0.5, 2 * W + 0.5);
    for (let k = 0; k < 3; k++) A.domo(GR, F + 9 + k * 7.5, H + 0.5, 0, 5.6, 1.6);
    for (let k = 0; k < 4; k++) for (const s of [-1, 1]) A.vano(OSC, F + 9 + k * 6, 6.5, s * (W + 0.05), 1.4, 2.6, "z");
    // fachada con pilastras, puerta, nicho con frontón y ventanas de arco
    A.caja(BL, F - 0.5, 0, 0, 1.2, H + 1, 2 * FW).caja(GR, F - 0.6, H + 1, 0, 1.6, 0.6, 2 * FW + 0.6);
    for (const z of [-4.3, -2.4, 2.4, 4.3]) A.caja(GR, F - 1.25, 0, z, 0.4, H + 1, 0.8);
    A.vano(GR, F - 1.2, 0, 0, 4.2, 6.9).vano(OSC, F - 1.4, 0, 0, 3.2, 5.9);
    A.caja(GR, F - 1.3, 7.4, 0, 0.3, 2.8, 2.4).vano(OSC, F - 1.5, 7.7, 0, 1.2, 2.1).fronton(GR, F - 1.35, 10.2, 0, 3.2, 1.2, 0.5);
    for (const s of [-1, 1]) A.vano(OSC, F - 1.3, 6.2, s * 3.35, 1.1, 2.2);
    // torres gemelas
    const TX = F + 1.75;
    for (const s of [-1, 1]) {
      const tz = s * (FW - 2.75);
      A.caja(BL, TX, 0, tz, 5.5, H + 1, 5.5).caja(GR, TX, H + 1, tz, 5.9, 0.6, 5.9);
      const y0 = H + 1.6;
      A.caja(BL, TX, y0, tz, 4.4, 4.6, 4.4);
      for (const a of [-1, 1]) {
        A.vano(OSC, TX + a * 2.22, y0 + 0.8, tz, 1.5, 3).vano(OSC, TX, y0 + 0.8, tz + a * 2.22, 1.5, 3, "z");
        for (const b of [-1, 1]) A.caja(GR, TX + a * 2.25, y0, tz + b * 2.25, 0.6, 4.6, 0.6).bola(BL, TX + a * 2.4, y0 + 5.5, tz + b * 2.4, 0.35);
      }
      A.caja(GR, TX, y0 + 4.6, tz, 5.3, 0.5, 5.3);
      const y1 = y0 + 5.1;
      A.cil(BL, TX, y1, tz, 1.95, 3.6, GP.oct).cil(GR, TX, y1 + 3.6, tz, 2.25, 0.4, GP.oct);
      for (const a of [-1, 1]) A.vano(OSC, TX + a * 1.85, y1 + 0.6, tz, 0.9, 2.2).vano(OSC, TX, y1 + 0.6, tz + a * 1.85, 0.9, 2.2, "z");
      const y2 = y1 + 4;
      A.cil(BL, TX, y2, tz, 1.15, 2, GP.oct).cil(GR, TX, y2 + 2, tz, 1.35, 0.3, GP.oct).domo(BL, TX, y2 + 2.3, tz, 1.25, 1.2).cruz(HIE, TX, y2 + 3.4, tz, 1.9);
    }
    // atrio: piso, barda y portón de arco con cruz
    A.caja(GR, F - 5.5, -0.5, 0, 9, 0.7, 2 * FW + 2);
    for (const s of [-1, 1]) A.caja(BL, F - 10, 0, s * 6.9, 0.5, 2.2, 8.2).caja(BL, F - 5.5, 0, s * 11, 9, 2.2, 0.5);
    for (const s of [-1, 1]) A.caja(BL, F - 10, 0, s * 2.3, 0.9, 4.3, 0.9);
    A.pon(GP.arco, BL, F - 10, 4.3, 0, 4.6, 4.6, 4.6, Math.PI / 2).caja(BL, F - 10, 6.3, 0, 0.7, 0.6, 1.8).cruz(HIE, F - 10, 6.9, 0, 1.6);
    despejarRect(cx, cy, ang, F - 11, F + L + 2, -FW - 2, FW + 2);
    return plantar(A, cx, cy, ang);
  }

  // Monumento a la Bandera (esquina SO del Parque Municipal; Street View oct-2024 y foto de Flickr): retablo cívico que mira al parque;
  // torre central escalonada roja con tablero ocre, alas bajas ocres con pilares rojos y jarrones blancos, plataforma de muro curvo blanco,
  // escalinata semicircular de ladrillo al frente, arbolitos podados y la bandera de México en lo alto.
  function monumentoBandera(cx, cy, ang) {
    const A = armador(), ROJO = "#c53c33", OCRE = "#e0a73f", BL = "#f2eee6", LAD = "#b8604a", VERDE = "#3d7d3c";
    const Y = 1.9, X = 3;                                                                                        // Y = piso de la plataforma
    A.cil(BL, 0, -6, 0, 9.5, 6 + Y - 0.12).cil(LAD, 0, Y - 0.12, 0, 9.1, 0.12);         // plataforma con muro curvo y piso de ladrillo
    A.pon(GP.medio, LAD, -9.2, Y - 0.6, 0, 4.4, 0.6, 11, Math.PI).pon(GP.medio, LAD, -9.2, Y - 1.05, 0, 6.6, 0.6, 13.6, Math.PI);   // escalinata
    A.caja(ROJO, X, Y, 0, 2.6, 7.6, 5.4).caja(OCRE, X - 1.4, Y, 0, 0.3, 7.8, 2.6);                              // torre central
    A.caja(ROJO, X, Y + 7.6, 0, 2.2, 2.2, 3.8).caja(OCRE, X - 1.2, Y + 7.6, 0, 0.3, 2.2, 1.8).caja(ROJO, X, Y + 9.8, 0, 1.8, 1.3, 2.2);
    for (const s of [-1, 1]) {
      A.cil(BL, X, Y + 7.6, s * 2.3, 0.35, 0.4).bola(BL, X, Y + 8.35, s * 2.3, 0.4).cil(BL, X, Y + 9.8, s * 1.55, 0.25, 0.3).bola(BL, X, Y + 10.35, s * 1.55, 0.3);
      A.caja(OCRE, X, Y, s * 5.2, 1.4, 4.2, 4.6).caja(ROJO, X, Y, s * 3.1, 1.6, 5.6, 0.9);                     // alas
      A.caja(ROJO, X, Y, s * 7.7, 1.7, 5, 1.3).cil(BL, X, Y + 5, s * 7.7, 0.45, 0.5).bola(BL, X, Y + 5.9, s * 7.7, 0.5);
      for (const [x, z] of [[-4.5, 7.6], [-6.8, 4.6], [6, 7.2]]) A.bola(VERDE, x, Y + 1.4, s * z, 1.5);           // arbolitos podados
    }
    A.cil("#cfd3d6", X, Y + 11.1, 0, 0.1, 8.5);                                                                 // asta y bandera
    [["#1f7a46", 0.75], ["#ffffff", 2.25], ["#c8302a", 3.75]].forEach(([c, z]) => A.caja(c, X, Y + 17.1, z, 0.08, 2.1, 1.5));
    A.caja("#8a6b3c", X - 0.07, Y + 17.85, 2.25, 0.06, 0.6, 0.6);
    despejarRect(cx, cy, ang, -12, 11, -11, 11);
    return plantar(A, cx, cy, ang, null, 10);
  }
  // palmas de la plaza = WASHINGTONIA como las de las fotos (18-dic): tronco altísimo y delgado, base encalada de blanco,
  // copa chica y redonda de abanicos con su «falda» de hojas secas; entre ellas araucarias en cono (pinos de Norfolk)
  function geoAbanicos() { // 24 hojas: tallo delgado y abanico de 9 tiras que se doblan en la punta
    const v = [], idx = [], U3 = (x, y, z) => new THREE.Vector3(x, y, z); for (let i = 0; i < 24; i++) { const a = i * 2.39996, el = 1.15 - i * .088, L = 1.35 + .35 * azar(i + 3), d = U3(Math.cos(a) * Math.cos(el), Math.sin(el), Math.sin(a) * Math.cos(el)), l = U3(-Math.sin(a), 0, Math.cos(a)), n = l.clone().cross(d), o = d.clone().multiplyScalar(L);
      const tri = (...P) => { const b = v.length / 3; for (const q of P) v.push(q.x, q.y, q.z); idx.push(b, b + 1, b + 2); if (P.length > 3) idx.push(b, b + 2, b + 3); }, w = l.clone().multiplyScalar(.045); tri(w.clone().negate(), w, o.clone().add(w), o.clone().sub(w));
      for (let k = 0; k < 9; k++) { const g = (k - 4) * .30, R = 1.75 - .11 * Math.abs(k - 4) + .15 * azar(i * 9 + k), e = d.clone().multiplyScalar(Math.cos(g)).addScaledVector(l, Math.sin(g)), t = l.clone().multiplyScalar(Math.cos(g)).addScaledVector(d, -Math.sin(g)).multiplyScalar(.15), m = o.clone().addScaledVector(e, R * .62).addScaledVector(n, -.05), f = o.clone().addScaledVector(e, R).add(U3(0, -.42, 0)); tri(o, m.clone().sub(t), m.clone().add(t)); tri(m.clone().sub(t), f, m.clone().add(t)); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
  }

  // ---- presidencia: dos pisos con portal de arcos frente a la plaza, balcones, reloj y asta
  { const c = calle(-264, 300), a = Math.atan2(318.1 - 260.7, -260.6 + 268.9) + Math.PI, ux = -Math.sin(a), uy = Math.cos(a), q = (c?.w ?? 7) / 2 + 2.2 + 13, X = (c?.px ?? -262) + ux * q, Y = (c?.py ?? 300) + uy * q, A = armador(), M = '#efe0c2', K = '#c98f5e', O = '#3a2f2a', n = 9;
    A.caja(M, 0, -5, -2, 44, 5, 24).caja(M, 0, 0, -4, 44, 12.6, 18).caja(K, 0, 12.6, -4, 45, .7, 19).caja(M, 0, 13.3, 4.6, 44.6, 1.1, .4).caja(M, 0, 6.6, 7.4, 44, .7, 5.6).caja(K, 0, 7.3, 9.9, 44.4, .25, .7).caja(M, 0, 7.55, 9.9, 44, .9, .3).caja(K, 0, 8.45, 9.9, 44.4, .2, .6);
    for (let i = 0; i < n; i++) { const x = -20.6 + i * 5.15; A.caja(K, x, 0, 9.6, .95, 4.3, .95).caja(M, x, 4.3, 9.6, 1.2, .3, 1.2).caja(M, x, 5.3, 9.6, 1.0, 1.4, .8); if (i < n - 1) { A.pon(GP.arco, K, x + 2.575, 4.45, 9.6, 4.2, 4.0, 3.2).vano(O, x + 2.575, .1, 5.15, 1.9, 3.7, 'z').vano(K, x + 2.575, 8.0, 5.08, 2.1, 3.7, 'z').vano(O, x + 2.575, 8.0, 5.2, 1.6, 3.3, 'z'); } }
    for (const s of [-1, 1]) for (let k = 0; k < 3; k++) for (const y of [1.4, 8.2]) A.caja(O, s * 22.05, y, -10 + k * 5, .15, 2.4, 1.4);
    A.caja(M, 0, 13.3, 4.4, 11, 3.6, 1.4).fronton(M, 0, 16.9, 4.4, 11, 2, 1.4, Math.PI / 2).pon(GP.cil, '#fffaf0', 0, 15.2, 5.2, 2.6, .2, 2.6, 0, Math.PI / 2, 0).caja(O, 0, 15.2, 5.32, .14, .95, .05).caja(O, .3, 15.13, 5.32, .7, .14, .05).cil('#d8d8d8', 0, 18.6, 4.4, .09, 9);
    ['#1f7a46', '#ffffff', '#c8302a'].forEach((k, i) => A.caja(k, .9 + i * 1.5, 24.4, 4.4, 1.5, 2.7, .1));
    S.presidencia = plantar(A, X, Y, a); S.presidencia.userData = { x: X, y: Y, a, frente: [Math.sin(a), -Math.cos(a)] }; const l = letra('PRESIDENCIA MUNICIPAL', 22, 1.15, null, '#5b3420'); l.position.set(0, 6.0, 10.12); S.presidencia.add(l); huellas.push([X, Y, Math.cos(a), Math.sin(a), -24, 24, -15, 12]); }

  // ---- mercado 27 de Septiembre: nave con bóveda, toldos y puestos
  { const h = D2.hitos.find(q => q.m === 'mercado'), t = D2.templos[0]; let lg = 0, a = 0; for (let i = 0; i < t.length - 2; i += 2) { const L = Math.hypot(t[i + 2] - t[i], t[i + 3] - t[i + 1]); if (L > lg) { lg = L; a = Math.atan2(t[i + 3] - t[i + 1], t[i + 2] - t[i]); } }
    const A = armador(), T = ['#f2b632', '#2f8f5b', '#c8442a', '#4f9fc0']; A.caja('#f4e6cf', 0, -4, 0, 36, 10, 19).caja('#c98f5e', 0, 6, 0, 36.6, .4, 19.6).pon(GP.medio, '#b5452f', 0, 6.4, 0, 8.5, 36, 18.6, 0, 0, Math.PI / 2); for (let i = 0; i < 9; i++) A.pon(GP.medio, '#8f3423', -17 + i * 4.25, 6.42, 0, 8.7, .25, 18.8, 0, 0, Math.PI / 2);
    for (let i = 0; i < 8; i++) for (const s of [-1, 1]) A.caja('#33404a', -15.7 + i * 4.5, .2, s * 9.52, 3.4, 2.7, .1).pon(GP.caja, T[(i + (s > 0)) % 4], -15.7 + i * 4.5, 3.25, s * 10.7, 4.2, .12, 2.6, 0, s * .32).caja('#8a5a34', -15.7 + i * 4.5, 0, s * 10.6, 3, .8, 1).caja(T[(i * 3 + 1) % 4], -15.7 + i * 4.5, .8, s * 10.6, 2.6, .35, .8);
    A.vano('#33404a', -18.05, 0, 0, 4, 4.8).vano('#33404a', 18.05, 0, 0, 4, 4.8); S.mercado = plantar(A, h.x, h.y, a); huellas.push([h.x, h.y, Math.cos(a), Math.sin(a), -20, 20, -13, 13]); }

  // ---- parroquias, capilla y monumento (de fotos)
  { const pl = D2.templos[0], [cx, cy] = centro(pl); let lg = 0, a = 0; for (let i = 0; i < pl.length - 2; i += 2) { const L = Math.hypot(pl[i + 2] - pl[i], pl[i + 3] - pl[i + 1]); if (L > lg) { lg = L; a = Math.atan2(pl[i + 3] - pl[i + 1], pl[i + 2] - pl[i]); } } if (Math.cos(a) < 0) a += Math.PI; S.parroquia = parroquiaSanFrancisco(cx, cy, a); }
  for (const h of D2.hitos) { if (h.m === 'iglesia') S.sagrado = sagradoCorazon(h.x, h.y, h.a); else if (h.m === 'capilla') S.capilla = capillaSanFrancisco(h.x, h.y, h.a); else if (h.m === 'bandera') S.bandera = monumentoBandera(h.x, h.y, h.a); }

  // ---- jardines: kiosco, palmas, araucarias, jardineras, bancas y faroles
  const palmas = [], arau = [], faros = [], bancas = [], setos = []; const jardin = (pl, kiosco) => { const [cx, cy] = centro(pl), xs = pl.filter((_, i) => i % 2 === 0), ys = pl.filter((_, i) => i % 2); huellas.push([cx, cy, 1, 0, Math.min(...xs) - cx, Math.max(...xs) - cx, cy - Math.max(...ys), cy - Math.min(...ys)]);
    for (let i = 0; i < pl.length - 2; i += 2) { const dx = pl[i + 2] - pl[i], dy = pl[i + 3] - pl[i + 1], L = Math.hypot(dx, dy), a = Math.atan2(dy, dx); let nx = -dy / L, ny = dx / L; if ((cx - pl[i]) * nx + (cy - pl[i + 1]) * ny < 0) { nx = -nx; ny = -ny; } let k = 0; for (let d = 4; d < L - 2; d += 4.5, k++) { const x = pl[i] + dx * d / L, y = pl[i + 1] + dy * d / L; if (k % 3 === 1) faros.push([x + nx * 2.4, y + ny * 2.4]); else bancas.push([x + nx * 2.8, y + ny * 2.8, a]); if (k % 2 === 0) palmas.push([x + nx * 6, y + ny * 6, 13 + 8 * azar(d + i * 7)]); setos.push([x + nx * 5, y + ny * 5, a]); } }
    for (let i = 0; i < 90; i++) { const x = cx + (azar(i + cx) - .5) * 80, y = cy + (azar(i + cy + .5) - .5) * 70; if (!dentro(x, y, pl) || Math.hypot(x - cx, y - cy) < 12) continue; if ([...palmas, ...arau].some(q => Math.hypot(q[0] - x, q[1] - y) < 5.5)) continue; azar(i + 3) < .3 ? arau.push([x, y, 10 + 5 * azar(i)]) : palmas.push([x, y, 14 + 9 * azar(i + 1)]); }
    const L = new Lote(); L.set(cx, alto(cx, cy), -cy); if (kiosco) { L.cil(0, -1, 0, 5.6, 2.1, '#d9a491', 8).cil(0, 1.1, 0, 5.9, .2, '#f6efe3', 8); for (let k = 0; k < 8; k++) { const t = k * .7854 + .39; L.cil(Math.cos(t) * 5, 1.3, Math.sin(t) * 5, .13, 3.2, '#f6efe3', 8); for (const y of [1.7, 2.1]) { const u = t + .7854; L.set(cx, alto(cx, cy), -cy); const m = (t + u) / 2; L.set(cx + Math.cos(m) * 4.6, alto(cx, cy), -cy + Math.sin(m) * 4.6, -m + Math.PI / 2); L.caja(0, y, 0, 3.8, .06, .06, '#2c3b36'); L.set(cx, alto(cx, cy), -cy); } } L.cil(0, 4.5, 0, 6.3, .35, '#f6efe3', 8).cil(0, 4.85, 0, 6.6, 2.2, '#b8402f', 8, 1.5).cil(0, 7.05, 0, 1.5, .9, '#f6efe3', 8).cil(0, 7.95, 0, 1.75, 1.3, '#b8402f', 8, .05).cil(0, 9.2, 0, .07, .9, '#f2b632', 6); }
    else L.cil(0, -.5, 0, 5.2, 1.1, '#d9c7ae', 20).cil(0, .35, 0, 4.8, .3, '#5fa9c4', 20).cil(0, .5, 0, .6, 1.4, '#d9c7ae', 10).cil(0, 1.9, 0, 1.9, .35, '#e8dcc8', 16).cil(0, 2.2, 0, .3, 1, '#e8dcc8', 8);
    lote(L, cx, cy); return [cx, cy]; };
  const [tx, ty] = centro(D2.templos[0]), pr = [...D2.parques].sort((a, b) => Math.hypot(centro(a)[0] - tx, centro(a)[1] - ty) - Math.hypot(centro(b)[0] - tx, centro(b)[1] - ty))[0]; S.jardin = jardin(pr, true); S.plaza = jardin(D2.plaza, false);
  { const t = new THREE.CylinderGeometry(.2, .36, 1, 9); t.translate(0, .5, 0); const b = new THREE.CylinderGeometry(.39, .43, 1.5, 9); b.translate(0, .75, 0); const f = new THREE.CylinderGeometry(.95, .4, 2.3, 9, 1, true); f.translate(0, -1.05, 0); const y = (m, q) => m.position.set(q[0], alto(q[0], q[1]) - .1, -q[1]), arr = (m, q, i) => { m.position.set(q[0], alto(q[0], q[1]) + q[2], -q[1]); m.rotation.y = i * 1.3; m.scale.setScalar(.9 + .2 * azar(i)); };
    siembra(t, '#9c8a72', palmas, (m, q) => { y(m, q); m.scale.set(1, q[2], 1); }); siembra(b, '#f1ede4', palmas, y); siembra(f, '#94784d', palmas, arr, { dos: 1 }); siembra(geoAbanicos(), '#fff', palmas, arr, { dos: 1, plano: 1, col: (q, i) => ['#5f8f3a', '#6d9c42', '#527f34', '#7aa64c'][i % 4] });
    const P = []; for (let k = 0; k < 8; k++) { const c = new THREE.ConeGeometry(2.7 - k * .31, 1.5, 9); c.translate(0, 2.6 + k * 1.65, 0); P.push(c.toNonIndexed()); } const g = new THREE.BufferGeometry(); for (const k of ['position', 'normal']) g.setAttribute(k, new THREE.Float32BufferAttribute(P.flatMap(c => [...c.attributes[k].array]), 3)); siembra(g, '#2f5f38', arau, (m, q) => { y(m, q); m.scale.setScalar(q[2] / 15); }, { plano: 1 }); const tr = new THREE.CylinderGeometry(.18, .3, 14, 8); tr.translate(0, 7, 0); siembra(tr, '#6e5440', arau, (m, q) => { y(m, q); m.scale.setScalar(q[2] / 15); });
    const po = new THREE.CylinderGeometry(.07, .12, 3.6, 8); po.translate(0, 1.8, 0); siembra(po, '#22302b', faros, y); siembra(new THREE.SphereGeometry(.32, 14, 10), '#fff6dd', faros, (m, q) => m.position.set(q[0], alto(q[0], q[1]) + 3.8, -q[1]), { mat: { emissive: '#ffcf86', emissiveIntensity: .25 } }); const bc = new THREE.BoxGeometry(1.9, .1, .55); bc.translate(0, .48, 0); siembra(bc, '#2f5a45', bancas, (m, q) => { y(m, q); m.position.y += .1; m.rotation.y = q[2]; }); const rs = new THREE.BoxGeometry(1.9, .5, .07); rs.translate(0, .82, -.26); siembra(rs, '#2f5a45', bancas, (m, q) => { y(m, q); m.position.y += .1; m.rotation.y = q[2]; }); const st = new THREE.BoxGeometry(3.4, .75, .8); st.translate(0, .35, 0); siembra(st, '#4c7a36', setos, (m, q) => { y(m, q); m.rotation.y = q[2]; }); }

  // ---- panteón: barda, tumbas y cipreses; deportiva, gasolineras y bodega en versión de lejos
  for (const pl of D2.panteon) { const [cx, cy] = centro(pl), L = new Lote(); huellas.push([cx, cy, 1, 0, -80, 80, -80, 80]); for (let i = 0; i < pl.length - 2; i += 2) { const dx = pl[i + 2] - pl[i], dy = pl[i + 3] - pl[i + 1], l = Math.hypot(dx, dy), n = Math.max(1, Math.round(l / 5)); for (let k = 0; k < n; k++) { const x = pl[i] + dx * (k + .5) / n, y = pl[i + 1] + dy * (k + .5) / n; L.set(x, alto(x, y), -y, Math.atan2(dy, dx)); L.caja(0, -1.5, 0, l / n + .2, 3.7, .4, '#b55a40').caja(0, 2.2, 0, l / n + .2, .25, .6, '#efe4cf'); } }
    const TO = ['#f6f3ec', '#ebe5d6', '#e3ddd0', '#cdc8bd', '#6fb1a8', '#e7a7ac', '#8aaad6', '#ebd17f']; for (let u = -75; u < 75; u += 3) for (let w = -72; w < 72; w += 4) { const x = cx + u * .97 + w * .24, y = cy - u * .24 + w * .97, s = u * 7 + w; if (!dentro(x, y, pl) || Math.abs(w) < 3 || azar(s) < .15) continue; L.set(x, alto(x, y), -y, -.24); const c = TO[Math.floor(azar(s + 1) ** 2 * 7.9)]; if (azar(s + 2) < .3) L.caja(0, -.3, 0, 1.7, 2 + azar(s), 2.3, c); else { L.caja(0, -.3, 0, 1.2, .8, 2.2, c); L.caja(0, .5, -.9, .14, 1.1, .14, '#4a4440').caja(0, 1.15, -.9, .55, .13, .14, '#4a4440'); } } lote(L, cx, cy); }
  for (const h of D2.hitos) { const L = new Lote(), k = h.m; if (!['deportiva', 'gasolinera', 'aurrera'].includes(k)) continue; const c = calle(h.x, h.y); let a = h.a ?? c?.a ?? 0; if (c && k !== 'deportiva' && (c.px - h.x) * Math.sin(a) - (c.py - h.y) * Math.cos(a) < 0) a += Math.PI; L.set(h.x, alto(h.x, h.y), -h.y, a);
    if (k === 'deportiva') { L.caja(0, -6, 0, 114, 6.6, 76, '#b8553a').caja(0, .6, 0, 92, .1, 54, '#4f8f3c').caja(0, .7, 0, .2, .05, 54, '#fff'); for (const s of [-1, 1]) { L.caja(s * 44, .7, 0, .2, 2.6, 7.4, '#fff'); for (const q of [-1, 1]) L.cil(s * 52, 0, q * 33, .3, 19, '#9a9a9a').caja(s * 52, 18, q * 33, 3.4, 2, .5, '#fff6cf', 1.4); } for (let i = 0; i < 5; i++) L.caja(0, .6, 36 + i * 1.6, 60, .8 + i * .8, 1.6, ['#c8442a', '#f2b632', '#2f8f5b', '#4f9fc0', '#c8442a'][i]); huellas.push([h.x, h.y, Math.cos(a), Math.sin(a), -60, 60, -42, 46]); }
    else if (k === 'gasolinera') { const f = h.marca === 'pemex' ? '#0b7a3e' : '#1d4f9c'; L.caja(0, -2, 0, 30, 2.1, 22, '#bdb7ad').caja(0, 5, 0, 24, 1.1, 14, '#fbfbfb').caja(0, 5.1, 0, 24.2, .5, 14.2, f).caja(0, 4.9, 0, 20, .1, 10, '#fff6dd', 1.2).caja(0, 0, -13, 10, 4, 6, '#f4efe6').caja(0, 4, -13, 10.4, .7, 6.4, f); for (const x of [-8, 8]) for (const z of [-4, 4]) L.caja(x, 0, z, .6, 5, .6, '#eee'); for (const x of [-7, 0, 7]) L.caja(x, .1, 0, 1, 2, 1.2, f); L.caja(14, 0, 9, .5, 9, .5, '#999').caja(14, 9, 9, 3.6, 5, .5, f); huellas.push([h.x, h.y, Math.cos(a), Math.sin(a), -16, 16, -17, 13]); }
    else { L.caja(0, -2, -6, 40, 9, 24, '#f6f3ea').caja(0, 7, -6, 40.6, 2, 24.6, '#1f8a3c').caja(0, 5.4, 6.2, 22, 3.4, .3, '#f2c200').caja(0, 0, 6.1, 8, 4, .3, '#2f4f6b', .8).caja(0, -2, 15, 42, 2.1, 18, '#6f6a64'); huellas.push([h.x, h.y, Math.cos(a), Math.sin(a), -23, 23, -20, 26]); } lote(L, h.x, h.y); }
  S.faros = faros; return S;
}
