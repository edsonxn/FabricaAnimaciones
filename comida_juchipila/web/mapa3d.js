// Maqueta 3D de Juchipila (relieve Copernicus + calles y casas de OpenStreetMap) con un pin por negocio.
// Uso: const m = await crearMapa(caja, {valle, negocios, categorias, alTocar}); m.filtrar("tacos"); m.enfocar(negocio)
import * as THREE from "./three.module.min.js";

const ANCHO_CALLE = [16, 13, 11, 8, 8, 6, 5, 3, 3, 7, 6];   // por tipo (ver exportar_valle.py)
const ESC_Y = 1.0;                                         // relieve real
const ALTO_CASA = 2.2;                                     // las casas reales (3 m) se ven planas desde arriba

function decodificar(v, campo = "z", n = v.n) {
  if (!v[campo]) return null;
  const bin = atob(v[campo]), buf = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
  const u = new Uint16Array(buf.buffer), z = new Float32Array(u.length);
  for (let i = 0; i < u.length; i++) z[i] = v.z0 + u[i] / 10;
  return z;
}

export async function crearMapa(caja, { valle, negocios, categorias, alTocar, inicio = "intro", paseo = true, escalaPin = 1, interactivo = true, manual = false, raiz = "", cerrado = null }) {
  const n = valle.n, M = valle.medio, paso = (2 * M) / (n - 1);
  const Z = decodificar(valle);
  // relieve FINO del pueblo (20 m, ±tm de la plaza) para que se lean cerros, subidas y lo bajo junto al río
  const TN = valle.tn || 0, TM = valle.tm || 0, ZT = decodificar(valle, "zt", TN), pasoT = TN ? (2 * TM) / (TN - 1) : 1;
  const bil = (G, nn, mm, pp, x, y) => {
    const fx = Math.min(nn - 1.001, Math.max(0, (x + mm) / pp));
    const fy = Math.min(nn - 1.001, Math.max(0, (y + mm) / pp));
    const i = Math.floor(fx), j = Math.floor(fy), a = fx - i, b = fy - j;
    const z00 = G[j * nn + i], z10 = G[j * nn + i + 1], z01 = G[(j + 1) * nn + i], z11 = G[(j + 1) * nn + i + 1];
    return (z00 * (1 - a) + z10 * a) * (1 - b) + (z01 * (1 - a) + z11 * a) * b;
  };
  const escal = t => t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t);
  const zAbs = (x, y) => {
    const zg = bil(Z, n, M, paso, x, y);
    if (!ZT) return zg;
    const borde = Math.min(TM - Math.abs(x), TM - Math.abs(y));        // metros hasta la orilla de la zona fina
    const w = escal(borde / 500);
    return w > 0 ? zg + (bil(ZT, TN, TM, pasoT, x, y) - zg) * w : zg;
  };
  const zc = zAbs(0, 0);                 // altura de la plaza = 0
  const EXAG = 1.7;                      // el pueblo se exagera un poco en vertical para que se note dónde se sube y se baja
  const alto = (x, y) => {               // x este, y norte (m) → altura relativa (m)
    const r = Math.hypot(x, y), e = 1 + (EXAG - 1) * (1 - escal((r - 1700) / 1100));
    return (zAbs(x, y) - zc) * e * ESC_Y;
  };

  // ---------- escena ----------
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  caja.appendChild(renderer.domElement);
  // ---------- nombres de calles (aparecen al acercarse, como en Google Maps) ----------
  const capaNom = document.createElement("div");
  capaNom.className = "calles-capa";
  caja.appendChild(capaNom);
  let tramosNom = [];
  fetch(new URL("calles_nombres.json", import.meta.url)).then(r => r.json()).then(lista => {
    tramosNom = lista.map(([nom, prio, f]) => {
      const pts = []; for (let i = 0; i < f.length; i += 2) pts.push([f[i], f[i + 1]]);
      let largo = 0; const acum = [0];
      for (let i = 1; i < pts.length; i++) { largo += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); acum.push(largo); }
      // ancla a la mitad del tramo y dirección ahí
      let k = 1; while (k < pts.length - 1 && acum[k] < largo / 2) k++;
      const a = pts[k - 1], b = pts[k], t = (largo / 2 - acum[k - 1]) / Math.max(1, acum[k] - acum[k - 1]);
      const cx = a[0] + (b[0] - a[0]) * t, cy = a[1] + (b[1] - a[1]) * t;
      const dl = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, ux = (b[0] - a[0]) / dl, uy = (b[1] - a[1]) / dl;
      const el = document.createElement("span"); el.textContent = nom; el.className = "calle-n p" + prio;
      return { nom, prio, largo, cx, cy, ux, uy, el, puesto: false };
    }).sort((x, y) => x.prio - y.prio || y.largo - x.largo);
    sucio = true;
  }).catch(() => {});

  // letreros de los lugares de referencia (siempre por encima de los nombres de calles)
  const vH = new THREE.Vector3();
  function letrerosHitos(cajas) {
    const W = caja.clientWidth, H = caja.clientHeight;
    for (const h of hitos) {
      if (h.i === "⛪") { h.el.style.display = "none"; continue; }      // las iglesias se reconocen por su modelo: sin letrero (tapaban el mapa)
      const lejos = rig.d > 170 || Math.hypot(h.x - rig.tx, h.y - rig.ty) > 260;   // solo con zoom casi completo y estando ahí
      vH.set(h.x, alto(h.x, h.y) + h.alto, -h.y).project(cam);
      const x = (vH.x + 1) / 2 * W, y = (1 - vH.y) / 2 * H;
      const w2 = (h.n.length * 7.5 + 40) / 2, alto2 = 16;
      const fuera = lejos || vH.z > 1 || x < -50 || x > W + 50 || y < 40 || y > H - 10 || cajas.some(q => Math.abs(q[0] - x) < q[2] + w2 && Math.abs(q[1] - y) < q[3] + alto2);
      h.el.style.display = fuera ? "none" : "";
      if (!fuera) { cajas.push([x, y, w2, alto2]); h.el.style.transform = `translate(${x}px,${y}px) translate(-50%,-100%)`; }
    }
  }
  const vN = new THREE.Vector3(), vN2 = new THREE.Vector3();
  function nombresCalles() {
    const cajasH = []; letrerosHitos(cajasH);
    if (!tramosNom.length) return;
    const fuerza = Math.min(1, Math.max(0, (2500 - rig.d) / 500));          // de 2500 m hacia abajo se van prendiendo
    tramosNom.forEach(t => (t.el.style.opacity = fuerza));
    if (fuerza <= 0) { if (capaNom.childElementCount) { tramosNom.forEach(t => { if (t.puesto) { t.el.remove(); t.puesto = false; } }); } return; }
    const W = caja.clientWidth, H = caja.clientHeight, cajas = [...cajasH], usados = new Set();
    const tope = rig.d < 900 ? 60 : rig.d < 1600 ? 40 : 24;
    let n = 0;
    for (const t of tramosNom) {
      let ok = false;
      if (n < tope && !(t.prio >= 2 && rig.d > 2100) && !usados.has(t.nom) || (n < tope && rig.d < 900 && t.largo > 500)) {
        const h = alto(t.cx, t.cy) + 4;
        vN.set(t.cx, h, -t.cy).project(cam);
        vN2.set(t.cx + t.ux * 30, alto(t.cx + t.ux * 30, t.cy + t.uy * 30) + 4, -(t.cy + t.uy * 30)).project(cam);
        if (vN.z < 1 && vN.z > -1) {
          const x = (vN.x + 1) / 2 * W, y = (1 - vN.y) / 2 * H;
          const x2 = (vN2.x + 1) / 2 * W, y2 = (1 - vN2.y) / 2 * H;
          let ang = Math.atan2(y2 - y, x2 - x);
          if (ang > Math.PI / 2) ang -= Math.PI; if (ang < -Math.PI / 2) ang += Math.PI;
          const largoPx = Math.hypot(x2 - x, y2 - y) / 30 * t.largo;         // la calle en pantalla debe caber el texto
          const ancho = t.nom.length * (t.prio === 0 ? 7.6 : 6.6) + 8;
          if (x > 20 && x < W - 20 && y > 50 && y < H - 20 && largoPx > ancho * 0.8) {
            const c = Math.abs(Math.cos(ang)), si = Math.abs(Math.sin(ang));
            const bw = (ancho * c + 14 * si) / 2, bh = (ancho * si + 14 * c) / 2;
            if (!cajas.some(q => Math.abs(q[0] - x) < q[2] + bw && Math.abs(q[1] - y) < q[3] + bh)) {
              cajas.push([x, y, bw, bh]); usados.add(t.nom); n++; ok = true;
              t.el.style.transform = `translate(${x}px,${y}px) translate(-50%,-50%) rotate(${ang}rad)`;
              if (!t.puesto) { capaNom.appendChild(t.el); t.puesto = true; }
            }
          }
        }
      }
      if (!ok && t.puesto) { t.el.remove(); t.puesto = false; }
    }
  }
  const escena = new THREE.Scene();
  const CIELO = new THREE.Color("#f3dfc0");
  escena.fog = new THREE.Fog(CIELO, 4200, 13000);
  const cam = new THREE.PerspectiveCamera(38, 1, 20, 40000);
  escena.add(new THREE.HemisphereLight("#fff3df", "#8a7458", 1.55));
  const sol = new THREE.DirectionalLight("#ffd9a8", 1.7);
  sol.position.set(-3000, 4200, 2500);
  escena.add(sol);

  // ---------- relieve (arcilla) ----------
  // malla más densa en el pueblo (30 m) y más abierta en los cerros de alrededor (80 m)
  const SL = ZT ? 50 : 0, SC = ZT ? 200 : n - 1, SEG = SC + 2 * SL, C0 = ZT ? TM : M;
  const coord = i => i < SL ? -M + i * (M - C0) / SL : i <= SL + SC ? -C0 + (i - SL) * (2 * C0 / SC) : C0 + (i - SL - SC) * (M - C0) / SL;
  const geo = new THREE.PlaneGeometry(2 * M, 2 * M, SEG, SEG);
  geo.rotateX(-Math.PI / 2);         // plano XZ; Z = -norte
  const pos = geo.attributes.position, col = new Float32Array(pos.count * 3);
  for (let k = 0; k < pos.count; k++) {
    pos.setX(k, coord(Math.round((pos.getX(k) + M) / (2 * M) * SEG)));
    pos.setZ(k, coord(Math.round((pos.getZ(k) + M) / (2 * M) * SEG)));
  }
  const cBajo = new THREE.Color("#b9cf8e"), cMedio = new THREE.Color("#d9c99a"), cAlto = new THREE.Color("#c4a77c"), c = new THREE.Color();
  for (let k = 0; k < pos.count; k++) {
    const x = pos.getX(k), y = -pos.getZ(k), h = alto(x, y);
    pos.setY(k, h);
    const t = Math.min(1, Math.max(0, h / 650));
    if (t < 0.25) c.copy(cBajo).lerp(cMedio, t / 0.25); else c.copy(cMedio).lerp(cAlto, (t - 0.25) / 0.75);
    const lejos = Math.min(1, Math.hypot(x, y) / M);
    c.offsetHSL(0, -0.08 * lejos, 0.02 * lejos);
    col.set([c.r, c.g, c.b], k * 3);
  }
  geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
  geo.computeVertexNormals();
  escena.add(new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ vertexColors: true })));

  // ---------- cintas (calles y río) ----------
  function cintas(lineas, sobre) {
    const v = [], idx = [];
    for (const { pts, w } of lineas) {
      for (let s = 0; s + 3 < pts.length; s += 2) {
        const x0 = pts[s], y0 = pts[s + 1], x1 = pts[s + 2], y1 = pts[s + 3];
        const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1;
        const nx = (-dy / L) * w / 2, ny = (dx / L) * w / 2, b = v.length / 3;
        for (const [x, y] of [[x0 + nx, y0 + ny], [x0 - nx, y0 - ny], [x1 + nx, y1 + ny], [x1 - nx, y1 - ny]])
          v.push(x, alto(x, y) + sobre, -y);
        idx.push(b, b + 1, b + 2, b + 1, b + 3, b + 2);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(v, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    return g;
  }
  const matCalle = new THREE.MeshLambertMaterial({ color: "#f6ead3", polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, side: THREE.DoubleSide });
  escena.add(new THREE.Mesh(cintas(valle.calles.filter(c => c[0] !== 0).map(([t, a, p]) => ({ pts: p, w: Math.max(a, ANCHO_CALLE[t] || 6) })), 1.2), matCalle));
  // carretera (OSM primary = la federal 23): asfalto oscuro, orillas blancas y raya amarilla discontinua al centro
  const carretera = valle.calles.filter(c => c[0] === 0);
  const matAsf = new THREE.MeshLambertMaterial({ color: "#3a3a3f", polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, side: THREE.DoubleSide });
  escena.add(new THREE.Mesh(cintas(carretera.map(([t, a, p]) => ({ pts: p, w: Math.max(a, 14) })), 1.3), matAsf));
  const desplaza = (pts, o) => { const r = []; for (let i = 0; i < pts.length; i += 2) {
    const j = Math.min(i, pts.length - 4), dx = pts[j + 2] - pts[j], dy = pts[j + 3] - pts[j + 1], L = Math.hypot(dx, dy) || 1;
    r.push(pts[i] - dy / L * o, pts[i + 1] + dx / L * o); } return r; };
  const rayas = [];
  for (const [, , p] of carretera) for (let k = 0; k + 3 < p.length; k += 2) {
    const x0 = p[k], y0 = p[k + 1], dx = p[k + 2] - x0, dy = p[k + 3] - y0, L = Math.hypot(dx, dy);
    for (let d = 0; d < L; d += 12) { const d1 = Math.min(L, d + 6); rayas.push({ pts: [x0 + dx * d / L, y0 + dy * d / L, x0 + dx * d1 / L, y0 + dy * d1 / L], w: 0.7 }); }
  }
  const matLin = o => new THREE.MeshBasicMaterial({ color: o, polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -5, side: THREE.DoubleSide });
  escena.add(new THREE.Mesh(cintas(rayas, 1.45), matLin("#f2c230")));
  escena.add(new THREE.Mesh(cintas(carretera.flatMap(([, a, p]) => [{ pts: desplaza(p, Math.max(a, 14) / 2 - 1), w: 0.5 }, { pts: desplaza(p, -(Math.max(a, 14) / 2 - 1)), w: 0.5 }]), 1.42), matLin("#f4f1ea")));
  const matRio = new THREE.MeshLambertMaterial({ color: "#86bfe3", polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1, side: THREE.DoubleSide });
  escena.add(new THREE.Mesh(cintas(valle.rios.map(([t, p]) => ({ pts: p, w: t === "river" ? 34 : 20 })), 0.8), matRio));

  // ---------- casas (instancias: muro + techo) ----------
  const C = valle.casas, nc = C.length / 6;
  const caja1 = new THREE.BoxGeometry(1, 1, 1); caja1.translate(0, 0.5, 0);
  const muros = new THREE.InstancedMesh(caja1, new THREE.MeshLambertMaterial({ color: "#f1e2cb" }), nc);
  const techos = new THREE.InstancedMesh(caja1, new THREE.MeshLambertMaterial({ color: "#ffffff" }), nc);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), s3 = new THREE.Vector3(), p3 = new THREE.Vector3();
  const tejas = ["#d47c58", "#c96f4d", "#dd8d68", "#bf6446", "#e0a07c"].map(h => new THREE.Color(h));
  for (let i = 0; i < nc; i++) {
    const x = C[i * 6], y = C[i * 6 + 1], ang = C[i * 6 + 2], fr = C[i * 6 + 3], pr = C[i * 6 + 4], al = C[i * 6 + 5] * ALTO_CASA;
    const h = alto(x, y);
    q.setFromEuler(e.set(0, ang, 0));
    m4.compose(p3.set(x, h - 1, -y), q, s3.set(fr, al, pr)); muros.setMatrixAt(i, m4);
    m4.compose(p3.set(x, h - 1 + al, -y), q, s3.set(fr + 0.8, 1.6, pr + 0.8)); techos.setMatrixAt(i, m4);
    techos.setColorAt(i, tejas[(i * 7) % tejas.length]);
  }
  escena.add(muros, techos);


  // ---------- edificios de referencia ----------
  function angCalle(x, y) {          // dirección de la calle más cercana (para alinear el edificio con la cuadra)
    let dm = 1e9, a = 0;
    for (const [t, , pts] of valle.calles) for (let k = 0; k + 3 < pts.length; k += 2) {
      const x0 = pts[k], y0 = pts[k + 1], dx = pts[k + 2] - x0, dy = pts[k + 3] - y0, L2 = dx * dx + dy * dy || 1;
      const u = Math.max(0, Math.min(1, ((x - x0) * dx + (y - y0) * dy) / L2)), d = (x0 + dx * u - x) ** 2 + (y0 + dy * u - y) ** 2;
      if (d < dm) { dm = d; a = Math.atan2(dy, dx); }
    }
    return a;
  }
  // ---------- maqueta de edificios: muchas piezas → UNA malla con color por vértice (una sola llamada de dibujo por edificio) ----------
  // Coordenadas locales de cada edificio: +X = a lo largo de la nave hacia el altar (rumbo «ang»), la FACHADA mira a −X; +Y arriba; +Z = a la derecha.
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
  const MAT_VC = new THREE.MeshLambertMaterial({ vertexColors: true });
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
        g.computeBoundingSphere();
        return g;
      },
      malla: () => new THREE.Mesh(A.geo(), MAT_VC),
    };
    return A;
  }
  function plantar(A, cx, cy, ang, grupo = siempre, r = 0) {   // asienta el edificio en el relieve (cada modelo trae su zócalo hacia abajo para las lomas)
    let h = alto(cx, cy);                                      // con «r»: toma el punto más alto alrededor para que nada quede enterrado
    for (let k = 0; r && k < 8; k++) h = Math.max(h, alto(cx + r * Math.cos(k * Math.PI / 4), cy + r * Math.sin(k * Math.PI / 4)));
    const mm = A.malla(); mm.position.set(cx, h - 0.3, -cy); mm.rotation.y = ang; grupo.add(mm); return mm;
  }
  function despejarRect(cx, cy, ang, x0, x1, z0, z1) {    // quita las casitas genéricas dentro de la huella (coordenadas locales del edificio)
    const c = Math.cos(ang), s = Math.sin(ang);
    for (let i = 0; i < nc; i++) {
      const dx = C[i * 6] - cx, dy = C[i * 6 + 1] - cy, lx = dx * c + dy * s, lz = dx * s - dy * c;
      if (lx > x0 && lx < x1 && lz > z0 && lz < z1) { muros.setMatrixAt(i, cero); techos.setMatrixAt(i, cero); }
    }
    muros.instanceMatrix.needsUpdate = techos.instanceMatrix.needsUpdate = true;
  }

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
    return plantar(A, cx, cy, ang, siempre, 10);
  }
  const cero = new THREE.Matrix4().makeScale(0, 0, 0);
  function despejar(x, y, r) {            // quita las casitas genéricas donde va un edificio de referencia
    for (let i = 0; i < nc; i++) if (Math.hypot(C[i * 6] - x, C[i * 6 + 1] - y) < r) { muros.setMatrixAt(i, cero); techos.setMatrixAt(i, cero); }
    muros.instanceMatrix.needsUpdate = techos.instanceMatrix.needsUpdate = true;
  }
  function presidencia(cx, cy, ang) {     // dos pisos con portal de arcos y asta bandera
    const g = new THREE.Group(), muro = new THREE.MeshLambertMaterial({ color: "#efe0c2" }), cant = new THREE.MeshLambertMaterial({ color: "#c98f5e" });
    const cuerpo = new THREE.Mesh(new THREE.BoxGeometry(44, 13, 22), muro); cuerpo.position.set(0, 6.5, -2); g.add(cuerpo);
    const cornisa = new THREE.Mesh(new THREE.BoxGeometry(45.5, 1.2, 23.5), cant); cornisa.position.set(0, 13.4, -2); g.add(cornisa);
    const remate = new THREE.Mesh(new THREE.BoxGeometry(12, 4, 1.5), muro); remate.position.set(0, 15.6, 8.6); g.add(remate);
    const reloj = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.4, 0.4, 20), new THREE.MeshBasicMaterial({ color: "#fffaf0" })); reloj.rotation.x = Math.PI / 2; reloj.position.set(0, 15.6, 9.5); g.add(reloj);
    for (let i = 0; i < 9; i++) {               // portal: columnas y arcos al frente
      const x = -20 + i * 5;
      const col = new THREE.Mesh(new THREE.BoxGeometry(1, 5.6, 1), cant); col.position.set(x, 2.8, 9.6); g.add(col);
      if (i < 8) { const arco = new THREE.Mesh(new THREE.TorusGeometry(2, 0.45, 5, 10, Math.PI), cant); arco.position.set(x + 2.5, 5.6, 9.6); g.add(arco); }
    }
    const losa = new THREE.Mesh(new THREE.BoxGeometry(44, 0.8, 4.6), muro); losa.position.set(0, 7.4, 8.4); g.add(losa);
    const asta = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.2, 14, 6), new THREE.MeshLambertMaterial({ color: "#d8d8d8" })); asta.position.set(18, 20, 6); g.add(asta);
    ["#1f7a46", "#ffffff", "#c8302a"].forEach((c, i) => { const f = new THREE.Mesh(new THREE.BoxGeometry(1.6, 3, 0.12), new THREE.MeshLambertMaterial({ color: c, side: THREE.DoubleSide }));
      f.position.set(18.95 + i * 1.6, 25.4, 6); g.add(f); });
    g.position.set(cx, alto(cx, cy) - 0.4, -cy); g.rotation.y = ang; siempre.add(g);
  }
  // palma de verdad: tronco alto y penacho de hojas que caen (geometría hecha a mano, una sola malla)
  function geoPenacho() {
    const v = [], idx = [];
    const HOJ = 9, SEG = 6;
    for (let h = 0; h < HOJ; h++) {
      const a = h / HOJ * Math.PI * 2 + (h % 2) * 0.2, ca = Math.cos(a), sa = Math.sin(a), L = 5.2 + (h % 3) * 0.5;
      const b = v.length / 3;
      for (let k = 0; k <= SEG; k++) {
        const u = k / SEG, r = u * L, y = Math.sin(u * Math.PI * 0.55) * 1.6 - u * u * 3.2, w = Math.sin(u * Math.PI) * 1.1 + 0.1;
        v.push(ca * r - sa * w, y, sa * r + ca * w, ca * r + sa * w, y, sa * r - ca * w);
      }
      for (let k = 0; k < SEG; k++) { const i = b + k * 2; idx.push(i, i + 1, i + 2, i + 1, i + 3, i + 2); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(v, 3)); g.setIndex(idx); g.computeVertexNormals();
    return g;
  }
  // palmas de la plaza = WASHINGTONIA como las de las fotos (18-dic): tronco altísimo y delgado, base encalada de blanco,
  // copa chica y redonda de abanicos con su «falda» de hojas secas; entre ellas araucarias en cono (pinos de Norfolk)
  function geoAbanicos() {
    const v = [], idx = [], N = 16;
    for (let h = 0; h < N; h++) {
      const a = h * 2.39996, ca = Math.cos(a), sa = Math.sin(a), el = 0.75 - (h % 4) * 0.45;   // unas suben, otras caen
      const b = v.length / 3, L = 2.3 + (h % 3) * 0.35;
      // pecíolo + abanico abierto (5 puntas)
      const px = ca * L * Math.cos(el), py = L * Math.sin(el), pz = sa * L * Math.cos(el);
      v.push(0, 0, 0);
      for (let k = 0; k <= 4; k++) {
        const g = (k / 4 - 0.5) * 1.5, cg = Math.cos(a + g), sg = Math.sin(a + g), R = L + 1.4 + (k % 2) * 0.35;
        v.push(cg * R * Math.cos(el), R * Math.sin(el) - 0.35, sg * R * Math.cos(el));
      }
      v.push(px, py, pz);
      for (let k = 0; k < 4; k++) idx.push(b + 6, b + 1 + k, b + 2 + k);
      idx.push(b, b + 6, b + 1, b, b + 5, b + 6);
    }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(v, 3)); g.setIndex(idx); g.computeVertexNormals();
    return g;
  }
  function palmas(lugares) {
    const n = lugares.length; if (!n) return;
    const tr = new THREE.CylinderGeometry(0.26, 0.42, 1, 7); tr.translate(0, 0.5, 0);
    const cal = new THREE.CylinderGeometry(0.44, 0.46, 1.6, 7); cal.translate(0, 0.8, 0);
    const falda = new THREE.CylinderGeometry(1.05, 0.5, 2.2, 8, 1, true); falda.translate(0, -1.0, 0);
    const mT = new THREE.InstancedMesh(tr, new THREE.MeshLambertMaterial({ color: "#a8957c" }), n);
    const mB = new THREE.InstancedMesh(cal, new THREE.MeshLambertMaterial({ color: "#f4f1ea" }), n);
    const mF = new THREE.InstancedMesh(falda, new THREE.MeshLambertMaterial({ color: "#a88a5c", side: THREE.DoubleSide }), n);
    const mH = new THREE.InstancedMesh(geoAbanicos(), new THREE.MeshLambertMaterial({ color: "#5e9a3e", side: THREE.DoubleSide, flatShading: true }), n);
    const tonos = ["#6fae46", "#7dbb4f", "#5f9c3e", "#88c25a"].map(c => new THREE.Color(c));
    lugares.forEach(([x, y, h], i) => {
      const y0 = alto(x, y), inc = (i % 2 ? 1 : -1) * 0.03 * (1 + i % 3);
      m4.compose(p3.set(x, y0, -y), q.setFromEuler(e.set(inc, 0, -inc * 0.7)), s3.set(1, h, 1)); mT.setMatrixAt(i, m4);
      m4.compose(p3.set(x, y0 - 0.1, -y), q.identity(), s3.set(1, 1, 1)); mB.setMatrixAt(i, m4);
      const tx = x + Math.sin(-inc * 0.7) * h * 0, top = y0 + h;   // la copa sigue al tronco (la inclinación es mínima)
      const dx = -Math.sin(inc * 0.7) * h * 0.7 * 0, dz = Math.sin(inc) * h;
      m4.compose(p3.set(x + dx, top, -y - dz), q.setFromEuler(e.set(0, i * 1.7, 0)), s3.set(1, 1, 1)); mF.setMatrixAt(i, m4);
      const sc = 0.95 + (i % 4) * 0.07;
      m4.compose(p3.set(x + dx, top + 0.25, -y - dz), q.setFromEuler(e.set(0, i * 1.3, 0)), s3.set(sc, sc, sc)); mH.setMatrixAt(i, m4); mH.setColorAt(i, tonos[i % 4]);
    });
    siempre.add(mT, mB, mF, mH);
  }
  function araucarias(lugares) {
    const n = lugares.length; if (!n) return;
    const tiers = [];   // pisos de ramas en cono, uno sobre otro
    const geo = new THREE.BufferGeometry(), partes = [];
    for (let k = 0; k < 7; k++) { const c = new THREE.ConeGeometry(2.6 - k * 0.33, 2.2, 7); c.translate(0, 2.6 + k * 1.85, 0); partes.push(c); }
    const tron = new THREE.CylinderGeometry(0.2, 0.32, 16, 6); tron.translate(0, 8, 0);
    const mA = new THREE.InstancedMesh(mezclar(partes), new THREE.MeshLambertMaterial({ color: "#2f6b3a", flatShading: true }), n);
    const mT = new THREE.InstancedMesh(tron, new THREE.MeshLambertMaterial({ color: "#6e5440" }), n);
    lugares.forEach(([x, y, h], i) => { const k = h / 16;
      m4.compose(p3.set(x, alto(x, y) - 0.2, -y), q.setFromEuler(e.set(0, i, 0)), s3.set(k, k, k)); mA.setMatrixAt(i, m4); mT.setMatrixAt(i, m4); });
    siempre.add(mT, mA);
  }
  function mezclar(geos) {   // une geometrías no indexadas en una sola (sin depender de BufferGeometryUtils)
    const pos = [], nor = [];
    for (const g0 of geos) { const g = g0.index ? g0.toNonIndexed() : g0; pos.push(...g.attributes.position.array); nor.push(...g.attributes.normal.array); }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3));
    return g;
  }

  // ---------- detalles al acercarse: árboles, kiosco, bancas, faroles, templo, canchas (OpenStreetMap + relleno propio) ----------
  const deco = new THREE.Group(), siempre = new THREE.Group();
  escena.add(deco, siempre);
  let arboles = null, crecer = 0, decoListo = false;
  const hitos = [];
  const azar = (() => { let a = 20261217; return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; })();
  const dentro = (x, y, pl) => { let c = false; for (let i = 0, j = pl.length - 2; i < pl.length; j = i, i += 2) {
    const xi = pl[i], yi = pl[i + 1], xj = pl[j], yj = pl[j + 1];
    if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
  const centro = pl => { let x = 0, y = 0; for (let i = 0; i < pl.length; i += 2) { x += pl[i]; y += pl[i + 1]; } return [x / (pl.length / 2), y / (pl.length / 2)]; };
  function relleno(pl, color, sobre = 0.7, grupo = deco) {
    const sh = new THREE.Shape(); sh.moveTo(pl[0], pl[1]); for (let i = 2; i < pl.length; i += 2) sh.lineTo(pl[i], pl[i + 1]);
    const g = new THREE.ShapeGeometry(sh); g.rotateX(-Math.PI / 2);
    const pa = g.attributes.position; for (let k = 0; k < pa.count; k++) pa.setY(k, alto(pa.getX(k), -pa.getZ(k)) + sobre);
    g.computeVertexNormals();
    grupo.add(new THREE.Mesh(g, new THREE.MeshLambertMaterial({ color, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 })));
  }
  // rejilla para no plantar árboles encima de casas ni calles
  const REJ = 10, ocupado = new Set(), marca = (x, y) => ocupado.add(Math.round(x / REJ) + "," + Math.round(y / REJ));
  for (let i = 0; i < nc; i++) marca(C[i * 6], C[i * 6 + 1]);
  for (const [, a, pts] of valle.calles) for (let k = 0; k + 3 < pts.length; k += 2) {
    const L = Math.hypot(pts[k + 2] - pts[k], pts[k + 3] - pts[k + 1]), n2 = Math.max(1, Math.ceil(L / 5));
    for (let j = 0; j <= n2; j++) marca(pts[k] + (pts[k + 2] - pts[k]) * j / n2, pts[k + 1] + (pts[k + 3] - pts[k + 1]) * j / n2);
  }
  const libre = (x, y) => !ocupado.has(Math.round(x / REJ) + "," + Math.round(y / REJ));
  fetch(new URL("detalles.json", import.meta.url)).then(r => r.json()).then(D2 => {
    const plantas = [];   // [x, y, tamaño, tipo 0 = fresno redondo, 1 = palma/alto]
    const principal = D2.templos.length ? D2.parques.map(pl => [pl, Math.hypot(centro(pl)[0] - centro(D2.templos[0])[0], centro(pl)[1] - centro(D2.templos[0])[1])]).sort((a, b) => a[1] - b[1])[0]?.[0] : null;
    if (D2.plaza) {
      const pl = D2.plaza, [pcx, pcy] = centro(pl), lug = [];
      for (let i = 0; i < pl.length - 2; i += 2) {
        const x0 = pl[i], y0 = pl[i + 1], x1 = pl[i + 2], y1 = pl[i + 3], L = Math.hypot(x1 - x0, y1 - y0);
        for (let d = 4; d < L - 2; d += 7) { const f = d / L, x = x0 + (x1 - x0) * f, y = y0 + (y1 - y0) * f, k = 4 / Math.hypot(pcx - x, pcy - y);
          lug.push([x + (pcx - x) * k, y + (pcy - y) * k, 22 + ((i * 7 + d) % 10)]); }
      }
      for (let k = -2; k <= 2; k++) if (k) { lug.push([pcx + k * 9, pcy + k * 6, 24 + Math.abs(k) * 2]); lug.push([pcx + k * 9, pcy - k * 6, 23 + Math.abs(k) * 2]); }
      // relleno: palmas sueltas por el jardín (en las fotos la plaza es un bosque de palmas) y araucarias entre ellas
      const xs = pl.filter((_, k) => k % 2 === 0), ys = pl.filter((_, k) => k % 2 === 1), arau = [];
      for (let x = Math.min(...xs) + 6; x < Math.max(...xs) - 6; x += 11) for (let y = Math.min(...ys) + 6; y < Math.max(...ys) - 6; y += 11) {
        const jx = x + (azar() - 0.5) * 6, jy = y + (azar() - 0.5) * 6;
        if (!dentro(jx, jy, pl) || Math.hypot(jx - pcx, jy - pcy) < 9) continue;
        if (azar() < 0.28) arau.push([jx, jy, 13 + azar() * 5]); else if (azar() < 0.6) lug.push([jx, jy, 21 + azar() * 10]);
      }
      // la plaza es jardín: fuera las casitas genéricas que caían dentro (y en su orilla)
      for (let i = 0; i < nc; i++) { const hx = C[i * 6], hy = C[i * 6 + 1];
        if (dentro(hx, hy, pl) || Math.hypot(hx - pcx, hy - pcy) < 12) { muros.setMatrixAt(i, cero); techos.setMatrixAt(i, cero); } }
      muros.instanceMatrix.needsUpdate = techos.instanceMatrix.needsUpdate = true;
      palmas(lug); araucarias(arau);
      const fuente = new THREE.Mesh(new THREE.CylinderGeometry(4, 4.4, 1, 20), new THREE.MeshLambertMaterial({ color: "#e6dccb" }));
      fuente.position.set(pcx, alto(pcx, pcy) + 0.8, -pcy); siempre.add(fuente);
      const agua = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.4, 0.3, 20), new THREE.MeshBasicMaterial({ color: "#7fc4e8" }));
      agua.position.set(pcx, alto(pcx, pcy) + 1.35, -pcy); siempre.add(agua);
    }
    for (const pl of D2.parques) {
      relleno(pl, "#9fc77a", 0.8, siempre);
      if (pl === D2.plaza || (D2.plaza && pl.length === D2.plaza.length && pl[0] === D2.plaza[0])) continue;   // la plaza ya tiene sus palmas
      const xs = pl.filter((_, i) => i % 2 === 0), ys = pl.filter((_, i) => i % 2 === 1), [cx, cy] = centro(pl);
      for (let x = Math.min(...xs); x < Math.max(...xs); x += 7) for (let y = Math.min(...ys); y < Math.max(...ys); y += 7) {
        const jx = x + (azar() - 0.5) * 5, jy = y + (azar() - 0.5) * 5;
        if (dentro(jx, jy, pl) && !(pl === principal && Math.hypot(jx - cx, jy - cy) < 9) && azar() < 0.62) plantas.push([jx, jy, 0.8 + azar() * 0.6, azar() < 0.15 ? 1 : 0]);
      }
    }
    for (const pl of D2.canchas) {
      if ((D2.hitos || []).some(h => h.m === "deportiva" && Math.hypot(centro(pl)[0] - h.x, centro(pl)[1] - h.y) < 40)) continue;   // ya tiene su modelo
      relleno(pl, "#6fb35f", 0.9);
      const [cx, cy] = centro(pl), cuerda = new THREE.Mesh(new THREE.RingGeometry(3.2, 3.8, 24), new THREE.MeshBasicMaterial({ color: "#ffffff" }));
      cuerda.rotation.x = -Math.PI / 2; cuerda.position.set(cx, alto(cx, cy) + 1.1, -cy); deco.add(cuerda);
    }
    // Panteón municipal (foto aérea, satélite y fotos de la entrada, 18-dic-2026): rectángulo en la loma, MUY lleno; barda de ladrillo rojo
    // con remate claro, portón de arco al poniente sobre el andador del norte, capilla junto a la entrada, andadores de cemento,
    // tumbas pegadas unas a otras (losas, capillitas de dos aguas y cruces) en blanco, cal y gris con algunas de color, y cipreses.
    for (const pl of D2.panteon) {
      relleno(pl, "#cdbfa5", 0.7);
      let lg = 0, ang = 0;                                   // las calles internas van paralelas al lado oriente-poniente más largo (−14° en el satélite)
      for (let i = 0; i < pl.length - 2; i += 2) { const dx = pl[i + 2] - pl[i], dy = pl[i + 3] - pl[i + 1], L = Math.hypot(dx, dy);
        if (L > lg && Math.abs(dx) >= Math.abs(dy)) { lg = L; ang = Math.atan2(dy, dx); } }
      if (Math.cos(ang) < 0) ang += Math.PI;                  // u = hacia el oriente, v = hacia el norte
      const cu = Math.cos(ang), su = Math.sin(ang), [pcx, pcy] = centro(pl);
      const aMapa = (u, v) => [pcx + u * cu - v * su, pcy + u * su + v * cu];
      let u0 = 1e9, u1 = -1e9, v0 = 1e9, v1 = -1e9;
      for (let i = 0; i < pl.length; i += 2) { const dx = pl[i] - pcx, dy = pl[i + 1] - pcy, u = dx * cu + dy * su, v = -dx * su + dy * cu;
        u0 = Math.min(u0, u); u1 = Math.max(u1, u); v0 = Math.min(v0, v); v1 = Math.max(v1, v); }
      const adentro = (u, v) => dentro(...aMapa(u, v), pl);
      const tramos = (fijo, porU) => { const r = []; let ini = null, ult = null;    // pedazos de una recta (v fija si porU) que caen dentro
        const a = porU ? u0 : v0, b = porU ? u1 : v1;
        for (let t = a; t <= b + 1; t += 1) { const d = t <= b && (porU ? adentro(t, fijo) : adentro(fijo, t));
          if (d) { if (ini === null) ini = t; ult = t; } else if (ini !== null) { if (ult - ini > 6) r.push([ini, ult]); ini = null; } }
        return r; };
      // andador del norte: sale de la entrada real (esquina noroeste, ~21.41270, -103.11393 → 249, 425); sin ella, 8 m dentro del lado norte
      const ENT = [249, 425], eu = (ENT[0] - pcx) * cu + (ENT[1] - pcy) * su, ev = -(ENT[0] - pcx) * su + (ENT[1] - pcy) * cu;
      const vN = Math.abs(eu - u0) < 25 && ev > v0 && ev < v1 ? ev : v1 - 8, vC = (vN + v0) / 2, uC = (u0 + u1) / 2;
      const andN = tramos(vN, true), andC = tramos(vC, true), andS = tramos(uC, false);
      const lineas = [], cinta = (ua, va, ub, vb, w) => { const pts = [], n = Math.max(1, Math.ceil(Math.hypot(ub - ua, vb - va) / 3));
        for (let k = 0; k <= n; k++) pts.push(...aMapa(ua + (ub - ua) * k / n, va + (vb - va) * k / n)); lineas.push({ pts, w }); };
      for (const [a, b] of andN) cinta(a, vN, b, vN, 3.4);
      for (const [a, b] of andC) cinta(a, vC, b, vC, 3);
      for (const [a, b] of andS) cinta(uC, a, uC, b, 3);
      deco.add(new THREE.Mesh(cintas(lineas, 0.95), new THREE.MeshLambertMaterial({ color: "#ece6d8", polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 })));
      // barda perimetral por tramos (sigue la loma) con hueco para el portón
      const gU = andN.length ? andN[0][0] : u0 + 4, [gx, gy] = aMapa(gU, vN);
      const geoBarda = armador().caja("#b55a40", 0, -1.6, 0, 1, 3.9, 0.5).caja("#efe4cf", 0, 2.3, 0, 1.02, 0.28, 0.72).geo();
      const tramosB = [];
      for (let i = 0; i < pl.length - 2; i += 2) {
        const x0 = pl[i], y0 = pl[i + 1], x1 = pl[i + 2], y1 = pl[i + 3], L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(1, Math.round(L / 4));
        for (let k = 0; k < n; k++) { const xa = x0 + (x1 - x0) * k / n, ya = y0 + (y1 - y0) * k / n, xb = x0 + (x1 - x0) * (k + 1) / n, yb = y0 + (y1 - y0) * (k + 1) / n;
          const mx = (xa + xb) / 2, my = (ya + yb) / 2; if (Math.hypot(mx - gx, my - gy) > 3.2) tramosB.push([mx, my, Math.hypot(xb - xa, yb - ya), Math.atan2(yb - ya, xb - xa)]); }
      }
      const barda = new THREE.InstancedMesh(geoBarda, MAT_VC, tramosB.length);
      tramosB.forEach(([x, y, L, a], i) => { m4.compose(p3.set(x, alto(x, y) - 0.1, -y), q.setFromEuler(e.set(0, a, 0)), s3.set(L + 0.3, 1, 1)); barda.setMatrixAt(i, m4); });
      siempre.add(barda);
      // portón de la entrada (arco de cantera con reja) y capilla junto al andador del norte
      const BLP = "#efe7d6", OSP = "#3b3632";
      const pt = armador().caja(BLP, 0, -2, -2.7, 1.1, 6.4, 1.1).caja(BLP, 0, -2, 2.7, 1.1, 6.4, 1.1).pon(GP.arco, BLP, 0, 4.4, 0, 5.4, 5.4, 5.4, Math.PI / 2)
        .caja(BLP, 0, 6.8, 0, 0.8, 0.7, 2).cruz(OSP, 0, 7.5, 0, 1.6).caja(OSP, 0.2, 0, -1.2, 0.08, 3.4, 2.2).caja(OSP, 0.2, 0, 1.2, 0.08, 3.4, 2.2);
      plantar(pt, gx, gy, ang);
      const capU = gU + 9, capV = vN - 8.5, [kx, ky] = aMapa(capU, capV), CRM = "#efe0c2", TEJ = "#b8553d";
      const cap = armador().caja(CRM, 0, -4, 0, 9, 4, 6.4).caja(CRM, 0, 0, 0, 9, 4.6, 6).fronton(TEJ, 0, 4.6, 0, 6.8, 2.2, 9.4)
        .caja(CRM, -4.6, 0, 0, 0.6, 6.6, 6.2).fronton(CRM, -4.6, 6.6, 0, 6.2, 1.4, 0.6).caja(CRM, -4.6, 7.4, 0, 0.6, 2.4, 1.8).vano(OSP, -4.95, 7.6, 0, 1, 1.8)
        .cruz(OSP, -4.6, 9.8, 0, 1.6).vano("#5b3a2a", -4.95, 0, 0, 1.9, 3.3);
      plantar(cap, kx, ky, ang - Math.PI / 2);
      // tumbas en cuadrícula pegadita (como en la foto aérea), fuera de andadores, portón y capilla
      const MAX = 1700, base1 = GP.caja.clone().translate(0, 0.5, 0);
      const dosAguas = armador().pon(GP.prisma, "#fff", 0, 1 / 3, 0, 1 / 0.866, 1, 1 / 0.75, 0, -Math.PI / 2, 0).geo();
      const geoCruz = armador().caja("#fff", 0, 0, 0, 0.16, 1, 0.16).caja("#fff", 0, 0.6, 0, 0.62, 0.15, 0.16).geo();
      const blanco = () => new THREE.MeshLambertMaterial({ color: "#ffffff" });
      const losas = new THREE.InstancedMesh(base1, blanco(), MAX), tejas2 = new THREE.InstancedMesh(dosAguas, blanco(), MAX), cruces = new THREE.InstancedMesh(geoCruz, blanco(), MAX);
      const TONOS = ["#f6f3ec", "#f2eee4", "#ebe5d6", "#e3ddd0", "#cdc8bd", "#bdb8ad", "#6fb1a8", "#e7a7ac", "#8aaad6", "#ebd17f", "#d89b74", "#a6c98a"];
      const TCRUZ = ["#3d3835", "#3d3835", "#f6f3ec", "#9a3a2e", "#5a6f8c"];
      const cT = new THREE.Color(), cipres = [];
      let n1 = 0, n2 = 0, n3 = 0;
      const pon = (malla, i, x, y, z, rot, sx, sy, sz, col) => { m4.compose(p3.set(x, y, z), q.setFromEuler(e.set(0, rot, 0)), s3.set(sx, sy, sz)); malla.setMatrixAt(i, m4); malla.setColorAt(i, cT.set(col)); };
      for (let u = u0 + 1.6; u < u1; u += 2.35) for (let v = v0 + 2; v < v1; v += 3.3) {
        if (Math.abs(v - vN) < 3.4 || Math.abs(v - vC) < 3.2 || Math.abs(u - uC) < 3.1 || Math.hypot(u - capU, v - capV) < 8.5 || Math.hypot(u - gU, v - vN) < 6) continue;
        if (!adentro(u - 1.3, v - 1.8) || !adentro(u + 1.3, v + 1.8) || !adentro(u - 1.3, v + 1.8) || !adentro(u + 1.3, v - 1.8)) continue;
        const [x, y] = aMapa(u + (azar() - 0.5) * 0.35, v + (azar() - 0.5) * 0.4), h0 = alto(x, y) - 0.15, rot = ang + (azar() - 0.5) * 0.05;
        if (azar() < 0.018 && cipres.length < 30) { cipres.push([x, y]); continue; }
        const r = azar(), col = TONOS[azar() < 0.82 ? Math.floor(azar() * 6) : 6 + Math.floor(azar() * 6)];
        const cz = Math.cos(rot), sz = Math.sin(rot), cabeza = (d) => [x + -d * sz, -y + -d * cz];   // punto a «d» m hacia la cabecera (lado norte)
        if (r < 0.3 && n1 < MAX) {                                       // capillita de dos aguas con cruz arriba
          const hc = 1.5 + azar() * 1.3; pon(losas, n1++, x, h0, -y, rot, 1.7, hc, 2.4, col);
          pon(tejas2, n2++, x, h0 + hc, -y, rot, 1.95, 0.75, 2.6, cT.set(col).multiplyScalar(0.92).getHex());
          const [hx, hz] = cabeza(1.15); pon(cruces, n3++, hx, h0 + hc + 0.4, hz, rot, 0.9, 1.1, 0.9, TCRUZ[Math.floor(azar() * 5)]);
        } else if (n1 < MAX) {                                           // losa baja, a veces con cruz en la cabecera
          const hl = 0.35 + azar() * 0.75; pon(losas, n1++, x, h0, -y, rot, 1.2, hl, 2.2, col);
          if (azar() < 0.72) { const [hx, hz] = cabeza(0.85); pon(cruces, n3++, hx, h0 + hl, hz, rot, 1, 0.9 + azar() * 0.9, 1, TCRUZ[Math.floor(azar() * 5)]); }
        }
      }
      for (let k = 0; andC.length && k < 30; k++) {                    // cipreses a lo largo del andador central
        const [a, b] = andC[0], u = a + 5 + k * 11; if (u > b - 3) break;
        for (const s of [-1, 1]) cipres.push(aMapa(u, vC + s * 2.6));
      }
      losas.count = n1; tejas2.count = n2; cruces.count = n3; deco.add(losas, tejas2, cruces);
      const cono = new THREE.ConeGeometry(1, 1, 7); cono.translate(0, 0.5, 0);
      const cip = new THREE.InstancedMesh(cono, new THREE.MeshLambertMaterial({ color: "#2f5d38", flatShading: true }), cipres.length);
      cipres.forEach(([x, y], i) => { const hh = 7 + azar() * 3; m4.compose(p3.set(x, alto(x, y) - 0.3, -y), q.identity(), s3.set(1 + azar() * 0.3, hh, 1 + azar() * 0.3)); cip.setMatrixAt(i, m4); });
      deco.add(cip);
    }
    for (const pl of D2.escuelas) relleno(pl, "#e8d9b8", 0.75);
    // kiosco, bancas y faroles en el jardín principal
    if (principal) {
      const [cx, cy] = centro(principal), h0 = alto(cx, cy);
      const blanco = new THREE.MeshLambertMaterial({ color: "#fbf6ec" }), verde = new THREE.MeshLambertMaterial({ color: "#c4554a" });   // techo rojo como el kiosco real
      const base = new THREE.Mesh(new THREE.CylinderGeometry(5.5, 6, 1.2, 8), blanco); base.position.set(cx, h0 + 0.6, -cy);
      const techo = new THREE.Mesh(new THREE.ConeGeometry(6.6, 3.2, 8), verde); techo.position.set(cx, h0 + 6.4, -cy);
      const punta = new THREE.Mesh(new THREE.SphereGeometry(0.6, 8, 6), new THREE.MeshLambertMaterial({ color: "#f2b632" })); punta.position.set(cx, h0 + 8.2, -cy);
      siempre.add(base, techo, punta);
      for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2, col = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.25, 3.8, 6), blanco);
        col.position.set(cx + Math.cos(a) * 4.8, h0 + 3.1, -cy - Math.sin(a) * 4.8); siempre.add(col); }
      const banca = new THREE.InstancedMesh(new THREE.BoxGeometry(2.2, 0.5, 0.7), new THREE.MeshLambertMaterial({ color: "#9a6a3f" }), 80);
      const farol = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.12, 0.16, 4.2, 6), new THREE.MeshLambertMaterial({ color: "#2b2b2b" }), 40);
      const luz = new THREE.InstancedMesh(new THREE.SphereGeometry(0.45, 8, 6), new THREE.MeshBasicMaterial({ color: "#ffe2a0" }), 40);
      let nb = 0, nf = 0, acum = 0;
      for (let i = 0; i < principal.length - 2; i += 2) {
        const x0 = principal[i], y0 = principal[i + 1], x1 = principal[i + 2], y1 = principal[i + 3], L = Math.hypot(x1 - x0, y1 - y0);
        for (let d = 2; d < L - 1; d += 4) {
          const f = d / L, x = x0 + (x1 - x0) * f, y = y0 + (y1 - y0) * f, ix = (cx - x) / Math.hypot(cx - x, cy - y), iy = (cy - y) / Math.hypot(cx - x, cy - y);
          const bx = x + ix * 2.5, by = y + iy * 2.5, ang = Math.atan2(y1 - y0, x1 - x0);
          acum++;
          if (acum % 3 === 0 && nf < 40) { m4.compose(p3.set(bx, alto(bx, by) + 2.1, -by), q.identity(), s3.set(1, 1, 1)); farol.setMatrixAt(nf, m4);
            m4.compose(p3.set(bx, alto(bx, by) + 4.4, -by), q.identity(), s3.set(1, 1, 1)); luz.setMatrixAt(nf++, m4); }
          else if (nb < 80) { q.setFromEuler(e.set(0, ang, 0)); m4.compose(p3.set(bx, alto(bx, by) + 0.5, -by), q, s3.set(1, 1, 1)); banca.setMatrixAt(nb++, m4); }
        }
      }
      banca.count = nb; farol.count = nf; luz.count = nf; deco.add(banca, farol, luz);
    }
    // Parroquia de San Francisco de Asís sobre su huella de OSM (la fachada al poniente, hacia el Jardín Juárez), siempre visible como referencia
    for (const pl of D2.templos) {
      const cerrado = pl[0] === pl[pl.length - 2] && pl[1] === pl[pl.length - 1], [cx, cy] = centro(cerrado ? pl.slice(0, -2) : pl);
      let lg = 0, ang = 0;
      for (let i = 0; i < pl.length - 2; i += 2) { const L = Math.hypot(pl[i + 2] - pl[i], pl[i + 3] - pl[i + 1]); if (L > lg) { lg = L; ang = Math.atan2(pl[i + 3] - pl[i + 1], pl[i + 2] - pl[i]); } }
      if (Math.cos(ang) < 0) ang += Math.PI;               // +X hacia el altar (oriente) → la fachada queda al poniente
      parroquiaSanFrancisco(cx, cy, ang);
    }

    // ---------- 19-dic: Mi Bodega Aurrera, gasolineras y Unidad Deportiva ----------
    const lam = c => new THREE.MeshLambertMaterial({ color: c });
    function caja(g, w, h, d, c, x, y, z) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), typeof c === "string" ? lam(c) : c); m.position.set(x, y, z); g.add(m); return m; }
    function rotulo(txt, { fondo, tinta, w = 512, h = 128, fuente = "800 78px Poppins, 'Segoe UI', sans-serif", borde }) {   // letrero pintado (textura)
      const cv = document.createElement("canvas"); cv.width = w; cv.height = h; const g = cv.getContext("2d");
      g.fillStyle = fondo; g.fillRect(0, 0, w, h);
      if (borde) { g.strokeStyle = borde; g.lineWidth = h * 0.08; g.strokeRect(h * 0.04, h * 0.04, w - h * 0.08, h - h * 0.08); }
      g.fillStyle = tinta; g.textAlign = "center"; g.textBaseline = "middle";
      const lineas = txt.split("\n"); let tam = parseInt(fuente.match(/(\d+)px/)[1]);
      g.font = fuente; while (Math.max(...lineas.map(l => g.measureText(l).width)) > w * 0.9 && tam > 12) { tam -= 2; g.font = fuente.replace(/\d+px/, tam + "px"); }
      lineas.forEach((l, i) => g.fillText(l, w / 2, h / 2 + (i - (lineas.length - 1) / 2) * tam * 1.05));
      const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
      return new THREE.MeshBasicMaterial({ map: t });
    }
    function cartel(g, mat, w, h, x, y, z, ry = 0) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat); m.position.set(x, y, z); m.rotation.y = ry; g.add(m); return m; }
    function carros(g, n, x0, z, paso) {
      const tonos = ["#c8302a", "#f4f4f4", "#2b5fa8", "#3a3a3a", "#c9c9c9", "#e0a23a"];
      for (let i = 0; i < n; i++) { const c = tonos[(i * 7 + 3) % tonos.length], x = x0 + i * paso;
        caja(g, 2.2, 1.1, 4.4, c, x, 0.75, z); caja(g, 1.9, 0.9, 2.3, c, x, 1.7, z - 0.2);
        caja(g, 1.95, 0.6, 2.2, "#2c3e50", x, 1.75, z - 0.2); }
    }
    const reservas = [];               // huellas de los modelos nuevos: ahí no crecen árboles
    function reservar(cx, cy, ang, x0, x1, z0, z1) { despejarRect(cx, cy, ang, x0, x1, z0, z1); reservas.push([cx, cy, Math.cos(ang), Math.sin(ang), x0 - 3, x1 + 3, z0 - 3, z1 + 3]); }
    function aLaCarretera(cx, cy) {     // rumbo de la carretera más cercana (si está a < 150 m; si no, la calle) con el FRENTE (+Z local) hacia ella
      let mejor = null;
      for (const soloCarr of [true, false]) {
        let dm = soloCarr ? 150 * 150 : 1e12;
        for (const [t, , pts] of valle.calles) { if (soloCarr && t !== 0) continue;
          for (let k = 0; k + 3 < pts.length; k += 2) {
            const x0 = pts[k], y0 = pts[k + 1], dx = pts[k + 2] - x0, dy = pts[k + 3] - y0, L2 = dx * dx + dy * dy || 1;
            const u = Math.max(0, Math.min(1, ((cx - x0) * dx + (cy - y0) * dy) / L2)), px = x0 + dx * u, py = y0 + dy * u, d = (px - cx) ** 2 + (py - cy) ** 2;
            if (d < dm) { dm = d; mejor = { a: Math.atan2(dy, dx), px, py }; }
          } }
        if (mejor) break;
      }
      let a = mejor.a; const lz = (mejor.px - cx) * Math.sin(a) - (mejor.py - cy) * Math.cos(a);
      if (lz < 0) a += Math.PI;
      return a;
    }
    function aurrera(cx, cy, ang) {        // «Mi Bodega Aurrera»: nave baja blanca, franja verde, letrero amarillo, estacionamiento al frente
      const g = new THREE.Group(), z0 = -6;
      caja(g, 40, 7.5, 24, "#f6f3ea", 0, 3.75, z0);
      caja(g, 40.6, 2.6, 24.6, "#1f8a3c", 0, 8.1, z0);                                        // franja verde del pretil
      caja(g, 39.4, 0.3, 23.4, "#d9d6cf", 0, 9.3, z0);                                        // azotea gris (dentro del pretil)
      for (const [w, d, x, z] of [[40.8, 0.6, 0, 12.3], [40.8, 0.6, 0, -12.3], [0.6, 24.6, 20.3, 0], [0.6, 24.6, -20.3, 0]]) caja(g, w, 0.5, d, "#f2c200", x, 9.65, z0 + z);   // remate amarillo
      for (const [x, z] of [[-10, -2], [8, -10], [12, 0]]) caja(g, 3, 1.6, 2.4, "#b9b9b9", x, 10.2, z0 + z);   // aires acondicionados
      cartel(g, rotulo("mi Bodega Aurrera", { fondo: "#f2c200", tinta: "#1f6d32", borde: "#1f8a3c" }), 22, 5.5, 0, 8.3, z0 + 12.4);
      caja(g, 8, 4.6, 0.4, "#2f4f6b", 0, 2.3, z0 + 12.1);                                       // entrada de vidrio
      caja(g, 9.5, 0.4, 3, "#1f8a3c", 0, 4.9, z0 + 13.4);                                       // marquesina
      caja(g, 42, 0.15, 18, "#6f6a64", 0, 0.08, 15);                                           // estacionamiento
      for (let i = 0; i < 9; i++) caja(g, 0.25, 0.17, 5, "#ffffff", -16 + i * 4, 0.1, 19);
      carros(g, 5, -14, 19, 7);
      caja(g, 0.7, 14, 0.7, "#9a9a9a", 19, 7, 22);                                              // poste con su anuncio
      cartel(g, rotulo("mi Bodega\nAurrera", { fondo: "#f2c200", tinta: "#1f6d32", w: 256, h: 256, fuente: "900 74px Poppins, 'Segoe UI', sans-serif", borde: "#1f8a3c" }), 7, 7, 19, 15, 22.45);
      cartel(g, rotulo("mi Bodega\nAurrera", { fondo: "#f2c200", tinta: "#1f6d32", w: 256, h: 256, fuente: "900 74px Poppins, 'Segoe UI', sans-serif", borde: "#1f8a3c" }), 7, 7, 19, 15, 21.55, Math.PI);
      reservar(cx, cy, ang, -23, 23, -20, 26);
      g.position.set(cx, alto(cx, cy) - 0.3, -cy); g.rotation.y = ang; siempre.add(g);
    }
    function gasolinera(cx, cy, ang, marca) {   // techumbre con la franja de su marca, bombas, tiendita y el poste de precios
      const g = new THREE.Group(), pe = marca !== "combugas";
      const franja = pe ? "#0b7a3e" : "#1d4f9c", raya = pe ? "#d52b1e" : "#f28c1a";
      caja(g, 30, 0.15, 22, "#cfcac2", 0, 0.08, 0);                                            // losa de concreto
      for (const x of [-8, 8]) for (const z of [-4, 4]) caja(g, 0.8, 6, 0.8, "#f2f2f2", x, 3, z);
      caja(g, 24, 1.2, 15, "#fbfbfb", 0, 6.6, 0);                                              // techumbre
      caja(g, 24.2, 0.7, 15.2, franja, 0, 6.15, 0); caja(g, 24.3, 0.25, 15.3, raya, 0, 5.7, 0);
      for (const x of [-8, 0, 8]) { caja(g, 4.5, 0.4, 1.6, "#bdb7ad", x, 0.3, 0); caja(g, 0.9, 2.4, 1.2, franja, x - 1.3, 1.5, 0); caja(g, 0.9, 2.4, 1.2, franja, x + 1.3, 1.5, 0); }
      cartel(g, rotulo(pe ? "PEMEX" : "COMBUGAS", { fondo: "#ffffff", tinta: franja, fuente: "900 86px Poppins, 'Segoe UI', sans-serif" }), 9, 2.1, 0, 6.6, 7.55);
      cartel(g, rotulo(pe ? "PEMEX" : "COMBUGAS", { fondo: "#ffffff", tinta: franja, fuente: "900 86px Poppins, 'Segoe UI', sans-serif" }), 9, 2.1, 0, 6.6, -7.55, Math.PI);
      caja(g, 10, 4.2, 6, "#f4efe6", 0, 2.1, -13); caja(g, 10.4, 0.8, 6.4, franja, 0, 4.4, -13); // tiendita
      caja(g, 0.6, 13, 0.6, "#9a9a9a", 14, 6.5, 9);                                            // poste de precios
      caja(g, 4.2, 6, 0.5, franja, 14, 15, 9);
      cartel(g, rotulo(pe ? "PEMEX" : "COMBUGAS", { fondo: franja, tinta: "#ffffff", w: 256, h: 128, fuente: "900 56px Poppins, 'Segoe UI', sans-serif" }), 3.8, 1.9, 14, 16.8, 9.27);
      for (let i = 0; i < 3; i++) caja(g, 3.6, 1.1, 0.05, ["#2fa84f", "#d52b1e", "#333333"][i], 14, 14.6 - i * 1.4, 9.28);
      carros(g, 2, -8, -0.2, 16);
      reservar(cx, cy, ang, -16, 16, -17, 12);
      g.position.set(cx, alto(cx, cy) - 0.25, -cy); g.rotation.y = ang; siempre.add(g);
    }
    function deportiva(cx, cy, ang, L = 100, W = 64) {   // cancha de futbol con sus rayas, pista de tartán, gradas, porterías y torres de luz
      const g = new THREE.Group();
      const cv = document.createElement("canvas"); cv.width = 1024; cv.height = 640; const t = cv.getContext("2d");
      for (let i = 0; i < 12; i++) { t.fillStyle = i % 2 ? "#4f9a3c" : "#5aa845"; t.fillRect(i * 1024 / 12, 0, 1024 / 12 + 1, 640); }   // franjas del pasto
      t.strokeStyle = "#ffffff"; t.lineWidth = 6; t.strokeRect(30, 30, 964, 580);
      t.beginPath(); t.moveTo(512, 30); t.lineTo(512, 610); t.stroke(); t.beginPath(); t.arc(512, 320, 90, 0, 7); t.stroke();
      for (const x of [30, 994]) { const d = x < 500 ? 1 : -1; t.strokeRect(Math.min(x, x + d * 160), 160, 160, 320); t.strokeRect(Math.min(x, x + d * 55), 245, 55, 150); }
      const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 4;
      const pasto = new THREE.Mesh(new THREE.PlaneGeometry(L * 0.86, W * 0.82), new THREE.MeshLambertMaterial({ map: tx }));
      pasto.rotation.x = -Math.PI / 2; pasto.position.y = 1.62; g.add(pasto);
      caja(g, L + 8, 16, W + 26, "#cdbb98", 0, -6.6, 7);                                        // plataforma (nivela la ladera)
      caja(g, L, 0.3, W, "#b8553a", 0, 1.5, 0);                                                 // pista
      for (const z of [-1, 1]) for (let k = 1; k < 4; k++) caja(g, L * 0.98, 0.04, 0.18, "#f3e3d6", 0, 1.67, z * (W * 0.41 + k * 1.6));
      for (const x of [-1, 1]) { const px = x * L * 0.43;                                       // porterías
        caja(g, 0.3, 2.6, 0.3, "#ffffff", px, 2.9, -3.7); caja(g, 0.3, 2.6, 0.3, "#ffffff", px, 2.9, 3.7); caja(g, 0.3, 0.3, 7.6, "#ffffff", px, 4.2, 0); }
      for (let k = 0; k < 5; k++) { caja(g, L * 0.6, 1, 2.2, k % 2 ? "#d9d3c7" : "#c8c1b4", 0, 1.9 + k, W / 2 + 2 + k * 2.2);   // gradas
        caja(g, L * 0.6, 0.5, 2.2, ["#c8442a", "#f2b632", "#2f8f5b", "#4f9fc0", "#c8442a"][k], 0, 2.6 + k, W / 2 + 2 + k * 2.2); }
      caja(g, L * 0.62, 0.6, 12, "#efe7d8", 0, 9.6, W / 2 + 6.4);                                // techito de las gradas
      for (const x of [-1, 1]) for (const z of [-1, 1]) { const px = x * L * 0.47, pz = z * W * 0.47;   // torres de luz
        caja(g, 0.7, 20, 0.7, "#8f8f8f", px, 10, pz);
        const foco = caja(g, 4, 2.4, 0.6, new THREE.MeshBasicMaterial({ color: "#fff6cf" }), px, 20.5, pz); foco.rotation.y = Math.atan2(-px, -pz); }
      cartel(g, rotulo("UNIDAD DEPORTIVA\nJUCHIPILA", { fondo: "#1f4f8c", tinta: "#ffffff", w: 512, h: 160, fuente: "900 58px Poppins, 'Segoe UI', sans-serif" }), 16, 5, 0, 10.6, W / 2 + 0.6 + 12.5);
      reservar(cx, cy, ang, -L / 2 - 2, L / 2 + 2, -W / 2 - 2, W / 2 + 16);
      let hMax = -1e9; const c = Math.cos(ang), sn = Math.sin(ang);          // a la altura del punto más alto de la huella (la ladera no lo tapa)
      for (let u = -0.5; u <= 0.5; u += 0.125) for (let v = -0.5; v <= 0.7; v += 0.15) { const lx = u * L, lz = v * W;
        hMax = Math.max(hMax, alto(cx + lx * c + lz * sn, cy + lx * sn - lz * c)); }
      g.position.set(cx, hMax - 1.2, -cy); g.rotation.y = ang; siempre.add(g);
    }

    // lugares de referencia: modelos (mercado, glorieta) + letrero con nombre que se ve desde lejos
    const angCentro = D2.templos.length ? (() => { const pl = D2.templos[0]; let lg = 0, a = 0;
      for (let i = 0; i < pl.length - 2; i += 2) { const L = Math.hypot(pl[i + 2] - pl[i], pl[i + 3] - pl[i + 1]); if (L > lg) { lg = L; a = Math.atan2(pl[i + 3] - pl[i + 1], pl[i + 2] - pl[i]); } } return a; })() : 0;
    for (const h of D2.hitos || []) {
      const h0 = alto(h.x, h.y);
      if (h.m === "mercado") {
        const g = new THREE.Group();
        const cuerpo = new THREE.Mesh(new THREE.BoxGeometry(38, 8, 24), new THREE.MeshLambertMaterial({ color: "#f4e6cf" })); cuerpo.position.y = 4; g.add(cuerpo);
        const techo = new THREE.Mesh(new THREE.CylinderGeometry(12.5, 12.5, 39, 10, 1, false, 0, Math.PI), new THREE.MeshLambertMaterial({ color: "#c8442a" }));
        techo.rotation.z = Math.PI / 2; techo.position.y = 8; g.add(techo);
        const tonos = ["#f2b632", "#2f8f5b", "#c8442a", "#4f9fc0"];
        for (let i = 0; i < 8; i++) for (const lado of [-1, 1]) {        // toldos de colores de los puestos
          const t2 = new THREE.Mesh(new THREE.BoxGeometry(4, 0.3, 3.2), new THREE.MeshLambertMaterial({ color: tonos[(i + (lado > 0 ? 1 : 0)) % 4] }));
          t2.position.set(-16 + i * 4.5, 3.6, lado * 13.4); t2.rotation.x = lado * 0.35; g.add(t2);
        }
        const arco = new THREE.Mesh(new THREE.TorusGeometry(3, 0.6, 6, 12, Math.PI), new THREE.MeshLambertMaterial({ color: "#fbf6ec" })); arco.position.set(19.2, 4, 0); arco.rotation.y = Math.PI / 2; g.add(arco);
        g.position.set(h.x, h0 - 0.5, -h.y); g.rotation.y = angCentro; siempre.add(g);
      } else if (h.m === "glorieta") {
        const g = new THREE.Group(), piedra = new THREE.MeshLambertMaterial({ color: "#d8cbb4" });
        const isla = new THREE.Mesh(new THREE.CylinderGeometry(16, 16, 0.8, 32), new THREE.MeshLambertMaterial({ color: "#8fbf6a" })); isla.position.y = 0.4; g.add(isla);
        const base = new THREE.Mesh(new THREE.CylinderGeometry(4.5, 5.5, 3, 8), piedra); base.position.y = 2.2; g.add(base);
        const ped = new THREE.Mesh(new THREE.BoxGeometry(3.2, 7, 3.2), piedra); ped.position.y = 7; g.add(ped);
        const fig = new THREE.Mesh(new THREE.CapsuleGeometry(1.1, 3.4, 4, 8), new THREE.MeshLambertMaterial({ color: "#8a6b45" })); fig.position.y = 13; g.add(fig);
        const cab = new THREE.Mesh(new THREE.SphereGeometry(0.9, 10, 8), new THREE.MeshLambertMaterial({ color: "#8a6b45" })); cab.position.y = 16.2; g.add(cab);
        for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2, f = new THREE.Mesh(new THREE.IcosahedronGeometry(1.6, 0), new THREE.MeshLambertMaterial({ color: i % 2 ? "#e0607e" : "#f2b632", flatShading: true }));
          f.position.set(Math.cos(a) * 11, 1.4, Math.sin(a) * 11); g.add(f); }
        g.position.set(h.x, h0 - 0.2, -h.y); siempre.add(g);
      }
      if (["presidencia", "mercado"].includes(h.m)) despejar(h.x, h.y, 22);
      const aH = h.a ?? angCalle(h.x, h.y);                // «a» = rumbo de la nave medido en fotos/satélite (detalles_mapa.py)
      if (h.m === "iglesia") sagradoCorazon(h.x, h.y, aH);
      else if (h.m === "capilla") capillaSanFrancisco(h.x, h.y, aH);
      else if (h.m === "bandera") monumentoBandera(h.x, h.y, aH);
      else if (h.m === "presidencia") presidencia(h.x, h.y, angCalle(h.x, h.y));
      else if (h.m === "aurrera") aurrera(h.x, h.y, aLaCarretera(h.x, h.y));
      else if (h.m === "gasolinera") gasolinera(h.x, h.y, aLaCarretera(h.x, h.y), h.marca);
      else if (h.m === "deportiva") deportiva(h.x, h.y, aH, h.L, h.W);
      const el = document.createElement("div");
      el.className = "hito" + (h.m ? " grande" : "");
      el.innerHTML = `<span class="hi">${h.i}</span><span class="hn">${h.n}</span>`;
      capaNom.appendChild(el);
      hitos.push({ ...h, el, alto: h.m === "templo" ? 42 : h.m === "iglesia" ? 30 : h.m === "presidencia" ? 26 : h.m === "bandera" ? 21 : h.m === "deportiva" ? 24 : h.m === "gasolinera" ? 19 : h.m === "aurrera" ? 18 : h.m ? 22 : 8 });
    }
    // árboles a la orilla del río y en patios y baldíos del pueblo
    for (const [t, pts] of valle.rios) for (let k = 0; k + 3 < pts.length; k += 2) {
      const L = Math.hypot(pts[k + 2] - pts[k], pts[k + 3] - pts[k + 1]);
      for (let d = 0; d < L; d += 14) {
        const f = d / L, x = pts[k] + (pts[k + 2] - pts[k]) * f, y = pts[k + 1] + (pts[k + 3] - pts[k + 1]) * f;
        if (Math.abs(x) > 2600 || Math.abs(y) > 2600) continue;
        const lado = azar() < 0.5 ? -1 : 1, nx = -(pts[k + 3] - pts[k + 1]) / L, ny = (pts[k + 2] - pts[k]) / L, o = (t === "river" ? 24 : 15) + azar() * 18;
        const ax = x + nx * o * lado, ay = y + ny * o * lado;
        if (libre(ax, ay)) plantas.push([ax, ay, 1 + azar() * 0.8, 0]);
      }
    }
    for (let i = 0; i < 9000 && plantas.length < 5200; i++) {
      const x = (azar() - 0.5) * 3000, y = (azar() - 0.5) * 3000;
      // cerca de casas (patios), no encima
      const cerca = ocupado.has(Math.round(x / REJ + 1) + "," + Math.round(y / REJ)) || ocupado.has(Math.round(x / REJ) + "," + Math.round(y / REJ + 1));
      if (libre(x, y) && (cerca || azar() < 0.25)) plantas.push([x, y, 0.7 + azar() * 0.7, azar() < 0.1 ? 1 : 0]);
    }
    for (let i = plantas.length - 1; i >= 0; i--) { const [x, y] = plantas[i];
      for (const [cx, cy, c, sn, x0, x1, z0, z1] of reservas) { const dx = x - cx, dy = y - cy, lx = dx * c + dy * sn, lz = dx * sn - dy * c;
        if (lx > x0 && lx < x1 && lz > z0 && lz < z1) { plantas.splice(i, 1); break; } } }
    const tronco = new THREE.CylinderGeometry(0.35, 0.5, 3, 5); tronco.translate(0, 1.5, 0);
    const copa = new THREE.IcosahedronGeometry(3, 0); copa.translate(0, 5, 0);
    const palma = new THREE.ConeGeometry(2.6, 7, 6); palma.translate(0, 7.5, 0);
    const mT = new THREE.InstancedMesh(tronco, new THREE.MeshLambertMaterial({ color: "#7a5636" }), plantas.length);
    const mC = new THREE.InstancedMesh(copa, new THREE.MeshLambertMaterial({ color: "#ffffff", flatShading: true }), plantas.length);
    const mP = new THREE.InstancedMesh(palma, new THREE.MeshLambertMaterial({ color: "#ffffff", flatShading: true }), plantas.length);
    const verdes = ["#5f9e4a", "#4f8f43", "#6faa55", "#7cb35a", "#3f7f3d"].map(h => new THREE.Color(h));
    arboles = { plantas, mT, mC, mP, nC: 0, nP: 0 };
    let a = 0, b2 = 0;
    plantas.forEach((pl, i) => { const c = verdes[i % verdes.length]; if (pl[3]) mP.setColorAt(b2++, c); else mC.setColorAt(a++, c); });
    mC.count = a; mP.count = b2; arboles.nC = a; arboles.nP = b2;
    deco.add(mT, mC, mP);
    decoListo = true; crecer = 0; ponerArboles(0.001); sucio = true;
  }).catch(e => console.warn("detalles", e));
  function ponerArboles(k) {
    if (!arboles) return;
    const { plantas, mT, mC, mP } = arboles; let a = 0, b2 = 0;
    plantas.forEach(([x, y, t, tipo], i) => {
      const sc = t * Math.max(0.001, k), h = alto(x, y) - 0.3;
      q.setFromEuler(e.set(0, (i * 1.7) % 6.28, 0));
      m4.compose(p3.set(x, h, -y), q, s3.set(sc, sc * (tipo ? 1.3 : 1), sc)); mT.setMatrixAt(i, m4);
      if (tipo) mP.setMatrixAt(b2++, m4); else mC.setMatrixAt(a++, m4);
    });
    mT.instanceMatrix.needsUpdate = mC.instanceMatrix.needsUpdate = mP.instanceMatrix.needsUpdate = true;
  }
  function decoCuadro(dt) {          // aparecen y crecen al acercarse a menos de ~1.3 km
    if (!decoListo) return;
    const meta = rig.d < 1300 ? 1 : 0;
    deco.visible = crecer > 0.002 || meta > 0;
    if (Math.abs(crecer - meta) > 0.002) {
      crecer += (meta - crecer) * Math.min(1, dt * 5);
      ponerArboles(crecer < 1 ? 1 - Math.pow(1 - crecer, 3) * (1 - 0) : 1);
      sucio = true;
    }
  }

  // ---------- pines de negocios ----------
  const catPor = Object.fromEntries(categorias.map(c => [c.k, c]));
  const texturas = {};
  // gordita frita de Juchipila: disco de masa grueso y dorado, abierto de lado, con el guiso asomándose (no la «rellena» de otros lados)
  // gordita de Juchipila como la sirven (Doña Raquel): ABIERTA y boca arriba, orilla de masa frita dorada, guiso encima,
  // salsa roja, quesito y cebolla, con su repollo; dos en el plato para que se lea «gorditas» y no hamburguesa ni pizza
  function gordita(g, x, y) {
    g.save(); g.translate(x, y);
    const una = (cx, cy, r, rot) => {
      g.save(); g.translate(cx, cy); g.rotate(rot);
      g.fillStyle = "rgba(60,30,10,.22)"; g.beginPath(); g.ellipse(2, 4, r, r * .78, 0, 0, 7); g.fill();
      let gr = g.createRadialGradient(-r * .3, -r * .3, 2, 0, 0, r);                                       // masa frita
      gr.addColorStop(0, "#f3c46a"); gr.addColorStop(.75, "#d9902f"); gr.addColorStop(1, "#a85e17");
      g.fillStyle = gr; g.beginPath(); g.ellipse(0, 0, r, r * .78, 0, 0, 7); g.fill();
      g.fillStyle = "#7a3a14"; g.beginPath(); g.ellipse(1, 1, r * .66, r * .48, 0, 0, 7); g.fill();        // guiso (chicharrón)
      g.fillStyle = "#9b5121"; for (const [a, b] of [[-.35, -.1], [.1, -.25], [.3, .15], [-.1, .2], [.38, -.1]]) { g.beginPath(); g.ellipse(a * r, b * r, r * .17, r * .12, a * 3, 0, 7); g.fill(); }
      g.fillStyle = "#c8381c";                                                                              // salsa roja
      for (const [a, b, rr] of [[-.25, .05, .17], [.2, -.05, .15], [.05, .28, .12]]) { g.beginPath(); g.arc(a * r, b * r, rr * r, 0, 7); g.fill(); }
      g.fillStyle = "#fff6e6";                                                                              // queso y cebolla
      for (const [a, b] of [[-.4, .15], [.15, .3], [.3, -.3]]) { g.beginPath(); g.arc(a * r, b * r, r * .06, 0, 7); g.fill(); }
      g.strokeStyle = "rgba(255,236,180,.8)"; g.lineWidth = 2; g.beginPath(); g.ellipse(0, 0, r * .93, r * .72, 0, 3.4, 4.6); g.stroke();
      g.restore();
    };
    una(13, -7, 19, 0.25);
    una(-8, 4, 22, -0.15);
    g.strokeStyle = "#f4f0d8"; g.lineWidth = 1.8; g.lineCap = "round";                                     // repollo
    for (const [a, b, c, d] of [[8, 14, 22, 9], [12, 18, 26, 13], [6, 19, 18, 22], [16, 10, 28, 16], [10, 22, 24, 20]]) { g.beginPath(); g.moveTo(a, b); g.quadraticCurveTo((a + c) / 2, b - 4, c, d); g.stroke(); }
    g.fillStyle = "#c8381c"; g.beginPath(); g.arc(18, 15, 2.6, 0, 7); g.fill();
    g.restore();
  }
  function textura(k, apagado) {
    const id = k + (apagado ? "_" : "");
    if (texturas[id]) return texturas[id];
    const cv = document.createElement("canvas"); cv.width = cv.height = 128;
    const g = cv.getContext("2d"), cc = catPor[k] || { e: "🍴", color: "#7d6b5d" };
    g.fillStyle = "rgba(0,0,0,.25)"; g.beginPath(); g.ellipse(64, 120, 18, 6, 0, 0, 7); g.fill();
    g.fillStyle = apagado ? "#bfb2a3" : cc.color;                 // gota
    g.beginPath(); g.moveTo(64, 118); g.bezierCurveTo(30, 80, 14, 64, 14, 50); g.arc(64, 50, 50, Math.PI, 0); g.bezierCurveTo(114, 64, 98, 80, 64, 118); g.fill();
    g.fillStyle = "#fffaf2"; g.beginPath(); g.arc(64, 50, 38, 0, 7); g.fill();
    g.font = "46px 'Segoe UI Emoji','Apple Color Emoji','Noto Color Emoji',sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
    g.globalAlpha = apagado ? 0.55 : 1;
    if (k === "gorditas") gordita(g, 64, 52); else g.fillText(cc.e, 64, 54);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
    return (texturas[id] = t);
  }
  // 19-dic: pin con el LOGO del negocio (si lo tiene); mientras carga, el ícono de su categoría
  const texLogos = {};
  function texturaLogo(b, apagado, sp) {
    const id = b.slug + (apagado ? "_" : "");
    if (texLogos[id]) return texLogos[id];
    const cv = document.createElement("canvas"); cv.width = cv.height = 128;
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
    const g = cv.getContext("2d"), cc = catPor[b.cat] || { color: "#7d6b5d" };
    g.drawImage(textura(b.cat, apagado).image, 0, 0);
    const im = new Image(); im.crossOrigin = "anonymous";
    im.onload = () => {
      g.clearRect(0, 0, 128, 128);
      g.fillStyle = "rgba(0,0,0,.25)"; g.beginPath(); g.ellipse(64, 120, 18, 6, 0, 0, 7); g.fill();
      g.fillStyle = apagado ? "#bfb2a3" : cc.color;
      g.beginPath(); g.moveTo(64, 118); g.bezierCurveTo(30, 80, 14, 64, 14, 50); g.arc(64, 50, 50, Math.PI, 0); g.bezierCurveTo(114, 64, 98, 80, 64, 118); g.fill();
      g.fillStyle = "#fff"; g.beginPath(); g.arc(64, 50, 42, 0, 7); g.fill();
      g.save(); g.beginPath(); g.arc(64, 50, 40, 0, 7); g.clip();
      g.globalAlpha = apagado ? 0.6 : 1; g.drawImage(im, 24, 10, 80, 80); g.restore();
      t.needsUpdate = true; sucio = true;
    };
    im.src = (/^https?:/.test(b.logo) ? "" : raiz) + b.logo;
    return (texLogos[id] = t);
  }
  const pines = [];
  for (const b of negocios) {
    const lugares = b.sucursales && b.sucursales.length ? b.sucursales : [b];   // un pin por sucursal
    lugares.forEach((L, i) => {
      if (L.x == null || L.y == null) return;
      const gris = !b.tel || !!(cerrado && cerrado(b));        // 20-dic: cerrado ahora = pin gris (sigue tocándose)
      const mat = new THREE.SpriteMaterial({ map: b.logo ? texturaLogo(b, gris) : textura(b.cat, gris), sizeAttenuation: false, depthTest: false, transparent: true });
      const sp = new THREE.Sprite(mat);
      sp.center.set(0.5, 0.06);
      sp.position.set(L.x, alto(L.x, L.y) + 4, -L.y);
      sp.renderOrder = b.tel && !gris ? 3 : 2;
      sp.userData = { b, gris, suc: b.sucursales ? i : -1, x: L.x, y: L.y, base: (b.tel && !gris ? 0.058 : b.tel ? 0.046 : 0.036) * escalaPin * (b.logo ? 1.2 : 1), ahora: 0, meta: 0, retraso: 0 };
      sp.scale.setScalar(0.0001);
      escena.add(sp); pines.push(sp);
    });
  }

  // ---------- cámara (objetivo, distancia, giro, inclinación) ----------
  const rig = { tx: 0, ty: 0, d: 2600, giro: -0.55, inc: 0.62 };
  let anim = null, ocioso = 0, ultimo = performance.now(), visible = true, sucio = true;
  const suave = t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  function ir(meta, dur = 1600) {
    anim = { de: { ...rig }, a: { ...rig, ...meta }, t0: performance.now(), dur };
    sucio = true;
  }
  function colocar() {
    const h = alto(rig.tx, rig.ty);
    const cx = rig.tx + Math.sin(rig.giro) * Math.cos(rig.inc) * rig.d;
    const cy = rig.ty - Math.cos(rig.giro) * Math.cos(rig.inc) * rig.d;
    cam.position.set(cx, Math.max(h + Math.sin(rig.inc) * rig.d, alto(cx, cy) + 4), -cy);   // de muy cerca no se mete en el cerro
    cam.lookAt(rig.tx, h, -rig.ty);
    const nr = Math.min(20, Math.max(0.5, rig.d * 0.03));                 // plano cercano según el zoom (para entrar a las calles)
    if (Math.abs(cam.near - nr) > 0.2) { cam.near = nr; cam.updateProjectionMatrix(); }
  }

  // ---------- filtros ----------
  let filtro = "todos";
  let soloDom = false;
  function aplicar(k, { volar = true, dom } = {}) {
    filtro = k;
    if (dom !== undefined) soloDom = dom;
    const sel = pines.filter(p => (k === "todos" || p.userData.b.cat === k || (k === "domicilio" && p.userData.b.domicilio === true))
                                  && (!soloDom || p.userData.b.domicilio === true));
    const ahora = new Set(sel);
    pines.forEach(p => { p.userData.meta = ahora.has(p) ? p.userData.base * (k === "todos" ? 1 : 1.25) : 0; });
    // aparecen del centro hacia afuera
    let cx = 0, cy = 0;
    sel.forEach(p => { cx += p.userData.x; cy += p.userData.y; });
    if (sel.length) { cx /= sel.length; cy /= sel.length; }
    sel.forEach(p => { p.userData.retraso = performance.now() + Math.hypot(p.userData.x - cx, p.userData.y - cy) * 0.35; });
    if (volar) {
      if (k === "todos" || !sel.length) ir({ tx: 150, ty: 0, d: 2700, inc: 0.66 });
      else {
        let r = 0; sel.forEach(p => { r = Math.max(r, Math.hypot(p.userData.x - cx, p.userData.y - cy)); });
        ir({ tx: cx, ty: cy, d: Math.min(2800, Math.max(800, r * 1.9 + 450)), inc: 0.6, giro: rig.giro + 0.35 });
      }
    }
    sucio = true;
    return sel.length;
  }

  // ---------- interacción como Google Maps ----------
  // compu: arrastrar = mover · Ctrl/clic derecho + arrastrar = girar e inclinar · rueda = acercar hacia el mouse · doble clic = acercar
  // cel:   un dedo = mover · dos dedos = pellizcar (acercar), girar y, juntos arriba/abajo, inclinar · doble toque = acercar ·
  //        doble toque sostenido y deslizar = zoom con un dedo
  const el = renderer.domElement;
  const LIM = 4200, piso = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), rayP = new THREE.Raycaster(), vP = new THREE.Vector2(), pP = new THREE.Vector3();
  function suelo(cx, cy) {                       // punto del valle bajo el dedo/mouse → [x, y] del mapa
    colocar(); cam.updateMatrixWorld();
    const r = el.getBoundingClientRect();
    vP.set(((cx - r.left) / r.width) * 2 - 1, -((cy - r.top) / r.height) * 2 + 1);
    rayP.setFromCamera(vP, cam);
    piso.constant = -alto(rig.tx, rig.ty);
    return rayP.ray.intersectPlane(piso, pP) ? [pP.x, -pP.z] : null;
  }
  const tope = () => { rig.tx = Math.max(-LIM, Math.min(LIM, rig.tx)); rig.ty = Math.max(-LIM, Math.min(LIM, rig.ty)); if (tour) { rig.d = Math.min(9000, Math.max(90, rig.d)); rig.inc = Math.min(1.45, Math.max(0.2, rig.inc)); return; }
                       rig.d = Math.min(9000, Math.max(45, rig.d)); rig.inc = Math.min(1.45, Math.max(0.22, rig.inc)); };
  function mover(x0, y0, x1, y1) {               // el punto que agarraste se queda bajo el dedo
    const a = suelo(x0, y0), b = suelo(x1, y1);
    if (!a || !b) return;
    rig.tx += a[0] - b[0]; rig.ty += a[1] - b[1]; tope(); sucio = true;
  }
  function zoomEn(f, cx, cy, dur = 0) {          // acerca hacia ese punto
    const g = cx == null ? null : suelo(cx, cy);
    const d = Math.min(9000, Math.max(45, rig.d * f)), k = d / rig.d;
    const meta = { d };
    if (g) { meta.tx = g[0] + (rig.tx - g[0]) * k; meta.ty = g[1] + (rig.ty - g[1]) * k; }
    if (dur) ir(meta, dur); else { anim = null; Object.assign(rig, meta); tope(); sucio = true; }
    ocioso = 0;
  }
  const dedos = new Map();
  let rueda = null;                                // zoom de la rueda: objetivo al que se llega suave
  let gesto = null, ultToque = { t: 0, x: 0, y: 0 };
  // inercia: velocidad del dedo (px/s) suavizada; al soltar sigue resbalando y frena con fricción
  let vel = { x: 0, y: 0, g: 0, t: 0 }, inercia = null;
  const FRICCION = 4.2;                            // más alto = frena antes
  function anotarVel(dx, dy, dg = 0) {
    const ahora = performance.now(), dt = Math.max(8, ahora - vel.t) / 1000, a = 0.35;
    vel = { x: vel.x * (1 - a) + (dx / dt) * a, y: vel.y * (1 - a) + (dy / dt) * a, g: vel.g * (1 - a) + (dg / dt) * a, t: ahora };
  }
  const angDif = (a, b) => { let d = a - b; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return d; };
  function dosDedos() {
    const G = gesto; if (!G || G.modo !== "dos") return;
    G.pend = false;
    if (dedos.size < 2) return;
    const [a, b] = [...dedos.values()];
    const dist = Math.max(20, Math.hypot(b.x - a.x, b.y - a.y)), ang = Math.atan2(b.y - a.y, b.x - a.x), mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
    const I = G.ini;
    // ¿inclinar? los dos dedos se mueven juntos en vertical sin abrirse ni girar (se decide una sola vez)
    if (!G.girando && !G.inclinando && Math.abs(my - I.my) > 18 && Math.abs(my - I.my) > 2 * Math.abs(mx - I.mx)
        && Math.abs(dist - I.dist) < 30 && Math.abs(angDif(ang, I.ang)) < 0.12) G.inclinando = true;
    if (!G.inclinando && !G.girando && Math.abs(angDif(ang, I.ang)) > 0.17) G.girando = true;    // ~10° para empezar a girar
    const ahora = performance.now(), dt = Math.max(0.008, (ahora - G.t) / 1000);
    if (G.inclinando) {
      rig.inc += (my - G.my) * 0.005;
    } else {
      const ancla = suelo(G.mx, G.my);                    // el punto que estaba entre los dedos
      const f = G.dist / dist;
      rig.d = Math.min(9000, Math.max(45, rig.d * f));
      let dg = 0;
      if (G.girando) { dg = angDif(ang, G.ang); rig.giro += dg; }      // el mapa gira CON los dedos
      tope();
      const ahora2 = suelo(mx, my);                       // ...se queda bajo el punto nuevo entre los dedos
      if (ancla && ahora2) { rig.tx += ancla[0] - ahora2[0]; rig.ty += ancla[1] - ahora2[1]; }
      const k = 0.35;
      G.vz = G.vz * (1 - k) + (Math.log(f) / dt) * k;
      G.vg = G.vg * (1 - k) + (dg / dt) * k;
      anotarVel(mx - G.mx, my - G.my);
    }
    tope(); sucio = true; ocioso = 0;
    Object.assign(G, { dist, ang, mx, my, t: ahora });
  }
  // 20-dic: durante la entrada (de las nubes al pueblo, ~3.5 s) el mapa NO toma toques: deja deslizar la página.
  // Antes, un toque al pasar con el dedo cortaba la entrada y el mapa se quedaba en las nubes (pálido y lejos).
  let enEntrada = interactivo && inicio === "intro";
  const finEntrada = () => {
    if (!enEntrada) return; enEntrada = false; el.style.touchAction = "none";
    // red de seguridad: si algo dejó la cámara en las nubes, aterriza en el pueblo
    if (!anim && !tour && rig.d > 4500) ir({ tx: 150, ty: 0, d: 2700, giro: -0.55, inc: 0.66 }, 900);
  };
  if (interactivo) {
    el.style.touchAction = enEntrada ? "pan-y" : "none";
    el.addEventListener("contextmenu", ev => ev.preventDefault());
    el.addEventListener("pointerdown", ev => {
      if (enEntrada) return;                                   // la página sigue deslizándose; la entrada no se corta
      try { el.setPointerCapture(ev.pointerId); } catch (_) {}
      dedos.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
      if (tour) tourParar();
      anim = null; ocioso = 0; inercia = null; rueda = null; vel = { x: 0, y: 0, g: 0, t: performance.now() };
      const ahora = performance.now();
      if (dedos.size === 1) {
        const doble = ev.pointerType !== "mouse" && ahora - ultToque.t < 320 && Math.hypot(ev.clientX - ultToque.x, ev.clientY - ultToque.y) < 40;
        const girar = ev.pointerType === "mouse" && (ev.button === 2 || ev.ctrlKey || ev.metaKey);
        gesto = { modo: doble ? "zoom1" : girar ? "girar" : "mover", x: ev.clientX, y: ev.clientY, x0: ev.clientX, y0: ev.clientY,
                  movio: false, d0: rig.d, giro0: rig.giro, inc0: rig.inc };
      } else if (dedos.size === 2) {
        const [a, b] = [...dedos.values()];
        const dist = Math.hypot(b.x - a.x, b.y - a.y), ang = Math.atan2(b.y - a.y, b.x - a.x), mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
        gesto = { modo: "dos", dist, ang, mx, my, movio: true, ini: { dist, ang, mx, my }, girando: false, inclinando: false, pend: false,
                  vz: 0, vg: 0, t: performance.now() };
      }
    });
    el.addEventListener("pointermove", ev => {
      if (!dedos.has(ev.pointerId) || !gesto) return;
      const prev = dedos.get(ev.pointerId);
      dedos.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
      ocioso = 0;
      if (gesto.modo === "dos" && dedos.size >= 2) {
        if (!gesto.pend) { gesto.pend = true; requestAnimationFrame(dosDedos); }
        return;
      }
      if (dedos.size !== 1) return;
      if (!gesto.movio && Math.hypot(ev.clientX - gesto.x0, ev.clientY - gesto.y0) < 6) return;
      gesto.movio = true;
      if (gesto.modo === "mover") { mover(prev.x, prev.y, ev.clientX, ev.clientY); anotarVel(ev.clientX - prev.x, ev.clientY - prev.y); }
      else if (gesto.modo === "girar") {
        anotarVel(0, 0, -(ev.clientX - prev.x) * 0.006);
        rig.giro = gesto.giro0 - (ev.clientX - gesto.x0) * 0.006;
        rig.inc = gesto.inc0 + (ev.clientY - gesto.y0) * 0.004; tope(); sucio = true;
      } else if (gesto.modo === "zoom1") {                     // deslizar hacia abajo acerca, hacia arriba aleja
        rig.d = gesto.d0 * Math.exp(-(ev.clientY - gesto.y0) * 0.008); tope(); sucio = true;
      }
    });
    const soltar = ev => {
      if (!dedos.has(ev.pointerId)) return;
      dedos.delete(ev.pointerId);
      if (gesto && dedos.size === 0) {
        const quieto = performance.now() - vel.t > 90;          // si ya se había detenido antes de soltar, no resbala
        if (gesto.movio && !quieto && (gesto.modo === "mover" || gesto.modo === "girar") && !(inercia && inercia.modo === "dos")) {
          const r = el.getBoundingClientRect();
          inercia = { modo: gesto.modo, vx: vel.x, vy: vel.y, vg: vel.g, cx: r.left + r.width / 2, cy: r.top + r.height / 2 };
          if (Math.hypot(inercia.vx, inercia.vy) > 2600) { const k = 2600 / Math.hypot(inercia.vx, inercia.vy); inercia.vx *= k; inercia.vy *= k; }
        }
        if (!gesto.movio && gesto.modo !== "espera") {
          if (gesto.modo === "zoom1") zoomEn(0.5, ev.clientX, ev.clientY, 450);     // doble toque = acercar
          else tocar(ev);
          ultToque = gesto.modo === "zoom1" ? { t: 0, x: 0, y: 0 } : { t: performance.now(), x: ev.clientX, y: ev.clientY };
        }
        gesto = null;
      } else if (dedos.size === 1) {                           // de dos dedos a uno: sigue moviendo sin brincar
        const [p] = [...dedos.values()];
        if (gesto && gesto.modo === "dos" && performance.now() - gesto.t < 90 && !gesto.inclinando) {
          const r = el.getBoundingClientRect();
          inercia = { modo: "dos", vz: gesto.vz, vg: gesto.vg, vx: vel.x, vy: vel.y, cx: gesto.mx, cy: gesto.my, r };
        }
        gesto = { modo: "mover", x: p.x, y: p.y, x0: p.x, y0: p.y, movio: true };   // el dedo que queda sigue arrastrando desde donde está
      }
    };
    el.addEventListener("pointerup", soltar);
    el.addEventListener("pointercancel", soltar);
    el.addEventListener("dblclick", ev => { if (!enEntrada) zoomEn(0.5, ev.clientX, ev.clientY, 450); });
    el.addEventListener("wheel", ev => {
      if (enEntrada) return;                                   // la rueda desplaza la página mientras entra el mapa
      ev.preventDefault(); if (tour) tourParar();
      anim = null; inercia = null; ocioso = 0;
      const px = ev.deltaY * (ev.deltaMode === 1 ? 40 : ev.deltaMode === 2 ? 800 : 1);
      const f = Math.exp(Math.max(-0.6, Math.min(0.6, px * (ev.ctrlKey ? 0.012 : 0.0032))));   // una muesca ≈ ×1.38
      const g = suelo(ev.clientX, ev.clientY);
      const base = rueda ? rueda.d : rig.d;
      rueda = { d: Math.min(9000, Math.max(45, base * f)), g: g || (rueda && rueda.g) };
    }, { passive: false });
    // ayuda la primera vez
    const ayuda = document.createElement("div");
    ayuda.className = "mapa-ayuda";
    ayuda.textContent = matchMedia("(pointer: coarse)").matches
      ? "☝️ Un dedo mueve\n✌️ Dos dedos giran y acercan"
      : "Arrastra para mover · Ctrl + arrastrar gira · rueda acerca";
    caja.append(ayuda);
    // botón «centrar»: si el pueblo se sale de cuadro, vuelve a la vista de inicio
    const cen = document.createElement("button");
    cen.type = "button"; cen.className = "mapa-centrar"; cen.setAttribute("aria-label", "Centrar el mapa en el pueblo");
    cen.innerHTML = "⌖ <span>Centrar</span>";
    cen.addEventListener("click", ev => { ev.stopPropagation(); tour && tourParar && tourParar(); ir({ tx: 150, ty: 0, d: 2700, giro: -0.55, inc: 0.66 }, 1400); });
    caja.append(cen);
    const quitar = () => { ayuda.classList.add("fuera"); setTimeout(() => ayuda.remove(), 600); };
    el.addEventListener("pointerdown", quitar, { once: true });
    setTimeout(quitar, 4000);
  }
  const ray = new THREE.Raycaster(), v2 = new THREE.Vector2();
  function tocar(ev) {
    const r = el.getBoundingClientRect();
    v2.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(v2, cam);
    const hits = ray.intersectObjects(pines.filter(p => p.userData.ahora > 0.01), false);
    if (hits.length) { const o = hits[0].object, b = o.userData.b; enfocar(b, 700, o.userData); alTocar && alTocar(b); }
  }
  function zoom(f) { if (enEntrada) return; ir({ d: Math.min(9000, Math.max(45, rig.d * f)) }, 500); ocioso = 0; }
  function enfocar(b, d = 700, L = null) {          // L = la sucursal tocada (si tiene varias)
    const x = L ? L.x : b.x, y = L ? L.y : b.y;
    if (x == null) return;
    ir({ tx: x, ty: y, d: Math.min(rig.d, d), inc: 0.78 }, 1300);
    pines.forEach(p => { if (p.userData.b === b) p.userData.meta = p.userData.base * 1.9; });
  }


  // ---------- tour gastronómico: la cámara vuela (por aire) o recorre las calles (por tierra) de un negocio a otro ----------
  const grafo = new Map();   // "x,y" → [[vecino, metros], …]
  const llave = (x, y) => Math.round(x) + "," + Math.round(y);
  for (const [tipo, , pts] of valle.calles) {
    if (tipo > 8) continue;
    for (let k = 0; k + 3 < pts.length; k += 2) {
      const a = llave(pts[k], pts[k + 1]), b = llave(pts[k + 2], pts[k + 3]), L = Math.hypot(pts[k + 2] - pts[k], pts[k + 3] - pts[k + 1]);
      if (!grafo.has(a)) grafo.set(a, []); if (!grafo.has(b)) grafo.set(b, []);
      grafo.get(a).push([b, L]); grafo.get(b).push([a, L]);
    }
  }
  const nodosG = [...grafo.keys()].map(k => k.split(",").map(Number));
  function nodoCerca(x, y) { let m = null, dm = 1e9; for (const [a, b] of nodosG) { const d = (a - x) ** 2 + (b - y) ** 2; if (d < dm) { dm = d; m = [a, b]; } } return m; }
  function ruta(x0, y0, x1, y1) {          // Dijkstra sencillo sobre las calles de OSM
    const ini = nodoCerca(x0, y0), fin = nodoCerca(x1, y1); if (!ini || !fin) return null;
    const A = llave(...ini), B = llave(...fin), dist = new Map([[A, 0]]), prev = new Map(), abiertos = [[0, A]], vistos = new Set();
    while (abiertos.length) {
      let im = 0; for (let i = 1; i < abiertos.length; i++) if (abiertos[i][0] < abiertos[im][0]) im = i;
      const [d, u] = abiertos.splice(im, 1)[0];
      if (vistos.has(u)) continue; vistos.add(u);
      if (u === B) break;
      if (vistos.size > 6000) return null;
      for (const [v, L] of grafo.get(u) || []) { const nd = d + L; if (nd < (dist.get(v) ?? 1e12)) { dist.set(v, nd); prev.set(v, u); abiertos.push([nd, v]); } }
    }
    if (!prev.has(B) && A !== B) return null;
    const camino = [B]; while (camino[0] !== A) camino.unshift(prev.get(camino[0]));
    const pts = camino.map(k => k.split(",").map(Number)); pts.push([x1, y1]); pts.unshift([x0, y0]);
    return pts;
  }
  let tour = null;
  const angCerca = (a, b) => { let d = b - a; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return a + d; };
  function tourSiguiente() {
    const cand0 = negocios.filter(b => b.x != null && b.tel && b.estado !== "reportado" && b !== tour.actual && (!tour.filtro || tour.filtro(b)));
    const cand = cerrado && cand0.some(b => !cerrado(b)) ? cand0.filter(b => !cerrado(b)) : cand0;   // 20-dic: el tour visita los abiertos
    if (!cand.length) { tourParar(); return; }
    const b = cand[Math.floor(Math.random() * cand.length)];
    const dist = Math.hypot(b.x - rig.tx, b.y - rig.ty);
    let r = dist > 200 && dist < 900 && Math.random() < 0.55 ? ruta(rig.tx, rig.ty, b.x, b.y) : null;
    if (r) {
      // suaviza esquinas y reparte por metros
      const acum = [0]; for (let i = 1; i < r.length; i++) acum.push(acum[i - 1] + Math.hypot(r[i][0] - r[i - 1][0], r[i][1] - r[i - 1][1]));
      if (acum[acum.length - 1] > 1300) r = null;
      else tour.paso = { modo: "tierra", r, acum, L: acum[acum.length - 1], s: 0, v: 0, entrada: 0, de: { ...rig } };
    }
    if (!r) {
      const alto2 = Math.min(3200, Math.max(900, dist * 1.1));
      tour.paso = { modo: "aire", t: 0, dur: 3.2 + Math.min(2.5, dist / 900), de: { ...rig }, a: { tx: b.x, ty: b.y, d: 380 + Math.random() * 200, giro: rig.giro + (Math.random() - 0.5) * 2.2, inc: 0.55 + Math.random() * 0.25 }, cima: alto2 };
    }
    tour.actual = b; tour.destino = b;
    pines.forEach(p => { p.userData.meta = p.userData.b === b ? p.userData.base * 1.9 : p.userData.base * (p.userData.meta > 0 ? 1 : 0); });
    alTourEmpieza && alTourEmpieza(b, tour.paso.modo);
  }
  let alTourEmpieza = null, alTourLlega = null, alTourFin = null;
  function tourIniciar({ alEmpezar, alLlegar, alTerminar, filtro } = {}) {
    alTourEmpieza = alEmpezar; alTourLlega = alLlegar; alTourFin = alTerminar;
    tour = { actual: null, paso: null, espera: 0, filtro }; anim = null; inercia = null; rueda = null;
    tourSiguiente(); sucio = true;
  }
  function tourParar() { if (!tour) return; tour = null; alTourFin && alTourFin(); }
  function tourCuadro(dt) {
    const P = tour.paso; if (!P) return;
    ocioso = 0; sucio = true;
    if (P.modo === "aire") {
      P.t += dt; const k = Math.min(1, P.t / P.dur), s = suave(k), arco = Math.sin(Math.PI * k);
      rig.tx = P.de.tx + (P.a.tx - P.de.tx) * s; rig.ty = P.de.ty + (P.a.ty - P.de.ty) * s;
      rig.d = Math.exp(Math.log(P.de.d) + (Math.log(P.a.d) - Math.log(P.de.d)) * s) + arco * (P.cima - Math.max(P.de.d, P.a.d) * 0.5) * 0.9;
      rig.giro = P.de.giro + (angCerca(P.de.giro, P.a.giro) - P.de.giro) * s;
      rig.inc = P.de.inc + (P.a.inc - P.de.inc) * s + arco * 0.35;
      if (k >= 1) llegar();
    } else if (P.modo === "tierra") {
      // baja a la calle, recorre con aceleración suave y frena al llegar
      P.entrada = Math.min(1, P.entrada + dt / 1.4);
      const VMAX = 115, frenar = Math.max(0, P.L - P.s) < 120;
      P.v += ((frenar ? Math.max(12, (P.L - P.s) * 0.6) : VMAX) - P.v) * Math.min(1, dt * 1.6);
      P.s = Math.min(P.L, P.s + P.v * dt * suave(P.entrada));
      const en = s2 => { let i = 1; while (i < P.acum.length - 1 && P.acum[i] < s2) i++; const a = P.r[i - 1], b = P.r[i], f = (s2 - P.acum[i - 1]) / Math.max(0.01, P.acum[i] - P.acum[i - 1]); return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f]; };
      const [x, y] = en(P.s), [ax, ay] = en(Math.min(P.L, P.s + 45));
      const giroMeta = Math.atan2(-(ax - x), ay - y);
      const e2 = suave(P.entrada);
      rig.tx = P.de.tx + (x - P.de.tx) * e2; rig.ty = P.de.ty + (y - P.de.ty) * e2;
      if (Math.hypot(ax - x, ay - y) > 2) rig.giro += (angCerca(rig.giro, giroMeta) - rig.giro) * Math.min(1, dt * 2.2);
      rig.d = P.de.d + (130 - P.de.d) * e2; rig.inc = P.de.inc + (0.3 - P.de.inc) * e2;
      if (P.s >= P.L - 0.5) { P.modo = "subir"; P.t = 0; P.de2 = { ...rig }; }
    } else if (P.modo === "subir") {
      P.t += dt; const k = suave(Math.min(1, P.t / 1.3));
      rig.d = P.de2.d + (420 - P.de2.d) * k; rig.inc = P.de2.inc + (0.68 - P.de2.inc) * k; rig.giro += dt * 0.25 * (1 - k);
      if (k >= 1) llegar();
    } else if (P.modo === "mirar") {
      P.t += dt; rig.giro += dt * 0.12;
      if (P.t > 5.5) tourSiguiente();
    }
    tope();
  }
  function llegar() { tour.paso = { modo: "mirar", t: 0 }; alTourLlega && alTourLlega(tour.actual); }

  // ---------- tamaño y bucle (solo dibuja si algo cambia o está a la vista) ----------
  function medir() {
    const w = caja.clientWidth, h = caja.clientHeight;
    renderer.setSize(w, h, false); cam.aspect = w / h;
    cam.fov = w < h ? 46 : 36; cam.updateProjectionMatrix(); sucio = true;
  }
  new ResizeObserver(medir).observe(caja); medir();
  new IntersectionObserver(([en]) => { visible = en.isIntersecting; if (visible) { ultimo = performance.now(); sucio = true; } }).observe(caja);

  function cuadro(t) {
    requestAnimationFrame(cuadro);
    const dt = Math.min(0.05, (t - ultimo) / 1000); ultimo = t;
    if (!visible || document.hidden) return;
    decoCuadro(dt);
    if (tour) {
      tourCuadro(dt);
    } else if (anim) {
      const k = Math.min(1, (t - anim.t0) / anim.dur), s = suave(k);
      for (const key of ["tx", "ty", "d", "giro", "inc"]) rig[key] = anim.de[key] + (anim.a[key] - anim.de[key]) * s;
      if (k >= 1) anim = null;
      sucio = true;
    } else if (rueda && !gesto) {
      const k = 1 - Math.exp(-16 * dt), d0 = rig.d;
      let d = d0 + (rueda.d - d0) * k;
      if (Math.abs(rueda.d - d) < rueda.d * 0.002) d = rueda.d;
      const r = d / d0;
      if (rueda.g) { rig.tx = rueda.g[0] + (rig.tx - rueda.g[0]) * r; rig.ty = rueda.g[1] + (rig.ty - rueda.g[1]) * r; }
      rig.d = d; tope(); sucio = true; ocioso = 0;
      if (d === rueda.d) rueda = null;
    } else if (inercia && !gesto) {
      const f = Math.exp(-FRICCION * dt);
      if (inercia.modo === "mover") {
        mover(inercia.cx, inercia.cy, inercia.cx + inercia.vx * dt, inercia.cy + inercia.vy * dt);
        inercia.vx *= f; inercia.vy *= f;
        if (Math.hypot(inercia.vx, inercia.vy) < 12) inercia = null;
      } else if (inercia.modo === "dos") {
        const f2 = Math.exp(-6 * dt), ancla = suelo(inercia.cx, inercia.cy);
        rig.d = Math.min(9000, Math.max(45, rig.d * Math.exp(Math.max(-3, Math.min(3, inercia.vz)) * dt)));
        rig.giro += inercia.vg * dt; tope();
        const b2 = suelo(inercia.cx, inercia.cy);
        if (ancla && b2) { rig.tx += ancla[0] - b2[0]; rig.ty += ancla[1] - b2[1]; }
        inercia.vz *= f2; inercia.vg *= f2; sucio = true;
        if (Math.abs(inercia.vz) < 0.03 && Math.abs(inercia.vg) < 0.02) inercia = null;
      } else {
        rig.giro += inercia.vg * dt; inercia.vg *= f; sucio = true;
        if (Math.abs(inercia.vg) < 0.02) inercia = null;
      }
      ocioso = 0;
    } else if (!gesto) {
      ocioso += dt;
      if (paseo && ocioso > 2.5) { rig.giro += dt * 0.035; sucio = true; }     // paseo lento
    }
    for (const p of pines) {
      const u = p.userData, meta = t < u.retraso ? 0 : u.meta;
      if (Math.abs(u.ahora - meta) > 0.0004) {
        u.ahora += (meta - u.ahora) * Math.min(1, dt * (meta > u.ahora ? 9 : 12));
        // rebote al aparecer
        const reb = meta > 0 && u.ahora / meta > 0.9 ? 1 + Math.sin((u.ahora / meta) * Math.PI) * 0.08 : 1;
        p.scale.setScalar(Math.max(0.0001, u.ahora * reb));
        p.visible = u.ahora > 0.002;
        sucio = true;
      }
    }
    if (sucio) { colocar(); renderer.render(escena, cam); nombresCalles(); sucio = false; }
  }

  // intro: de las nubes al pueblo
  if (inicio === "intro") {
    Object.assign(rig, { tx: 600, ty: -900, d: 11000, giro: -1.25, inc: 1.05 });
    colocar(); renderer.render(escena, cam);
    setTimeout(() => { ir({ tx: 150, ty: 0, d: 2700, giro: -0.55, inc: 0.66 }, 3200); setTimeout(() => aplicar(filtro, { volar: false }), 1500); }, 250);
    setTimeout(finEntrada, 3500);
  } else aplicar(filtro, { volar: false });
  if (!manual) requestAnimationFrame(cuadro);              // manual = el video controla cámara, pines y cuadros

  return {
    filtrar: (k, o) => aplicar(k, o), enfocar, zoom, camara: rig, ir,
    fijar: v => { anim = null; Object.assign(rig, v); sucio = true; },
    horas: () => {                                           // 20-dic: alguien abrió o cerró → repinta sus pines
      if (!cerrado) return;
      for (const p of pines) {
        const b = p.userData.b, gris = !b.tel || !!cerrado(b);
        if (gris === p.userData.gris) continue;
        const viejo = p.userData.base;
        p.userData.gris = gris; p.material.map = b.logo ? texturaLogo(b, gris) : textura(b.cat, gris); p.material.needsUpdate = true;
        p.renderOrder = b.tel && !gris ? 3 : 2;
        p.userData.base = (b.tel && !gris ? 0.058 : b.tel ? 0.046 : 0.036) * escalaPin * (b.logo ? 1.2 : 1);
        if (p.userData.meta > 0) p.userData.meta *= p.userData.base / viejo;
      }
      sucio = true;
    },
    pines, alto, renderer, escena, cam,
    pintar: (dt = 0) => { decoCuadro(dt || 1); colocar(); renderer.render(escena, cam); nombresCalles(); },
    tour: { iniciar: tourIniciar, parar: tourParar, activo: () => !!tour },
    foto: () => { colocar(); renderer.render(escena, cam); return renderer.domElement.toDataURL("image/jpeg", 0.85); },
  };
}
