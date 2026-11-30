// MUNDO DE PAPEL (29-nov-2026) · motor común: piezas que se voltean como páginas, objetos que se levantan como libro pop-up,
// desenfoque de maqueta (tilt-shift) y utilidades de texturas de papel. Lo usa papel.js (la historia del reel del dengue).
import * as THREE from '/nucleo/tactica3d/vendor/three.module.min.js';
export { THREE };

export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const suave = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const suave2 = x => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };
export const rebote = x => {           // 0→1 con un pequeño rebote al final (pop-up)
  x = clamp(x);
  const c1 = 1.9, c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};
export function azar(sem) { let s = sem >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

// ------------------------------------------------------------------ lienzos (texturas por código)
export function lienzo(w, h, dibuja) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); dibuja(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
export function grano(g, w, h, fuerza = .06, sem = 1) {       // grano de papel encima de lo dibujado
  const r = azar(sem), im = g.getImageData(0, 0, w, h), d = im.data;
  for (let i = 0; i < d.length; i += 4) {
    const k = 1 + (r() - .5) * fuerza * 2;
    d[i] *= k; d[i + 1] *= k; d[i + 2] *= k;
  }
  g.putImageData(im, 0, 0);
}
export const PAPEL_BUMP = lienzo(512, 512, (g, w, h) => {
  const r = azar(3); const im = g.createImageData(w, h);
  for (let i = 0; i < im.data.length; i += 4) { const v = 118 + r() * 30; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
  g.putImageData(im, 0, 0);
  g.strokeStyle = 'rgba(90,90,90,.25)'; g.lineWidth = 1;
  for (let k = 0; k < 900; k++) { const x = r() * w, y = r() * h, a = r() * 6.3, l = 4 + r() * 14; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
});
PAPEL_BUMP.wrapS = PAPEL_BUMP.wrapT = THREE.RepeatWrapping; PAPEL_BUMP.colorSpace = THREE.NoColorSpace;

export function matPapel(map, extra = {}) {
  return new THREE.MeshStandardMaterial(Object.assign({ map, roughness: .93, metalness: 0, bumpMap: PAPEL_BUMP, bumpScale: .6 }, extra));
}

// ------------------------------------------------------------------ PIEZAS QUE SE VOLTEAN
// Capa = rectángulo [x0,x1]×[z0,z1] cortado en piezas irregulares (rejilla con esquinas movidas). Cada pieza tiene dos caras:
// arriba el lápiz, abajo el color (con las coordenadas reflejadas para que al girar π sobre su eje quede en su lugar).
// El giro y la elevación los hace el sombreador con uTiempo; el momento de cada pieza (aT0) lo da la ola.
const VERT_DECL = `
attribute vec3 aCentro; attribute vec2 aEje; attribute float aT0; attribute float aDur; attribute float aLevanta; attribute vec2 aBorde;
attribute float aRuido;
uniform float uTiempo;
varying vec2 vBorde;
vec3 rotEje(vec3 p, vec3 k, float a){ return p*cos(a) + cross(k,p)*sin(a) + k*dot(k,p)*(1.0-cos(a)); }
`;
const VERT_FLIP = `
  float uu = clamp((uTiempo - aT0) / aDur, 0.0, 1.0);
  float ee = uu*uu*(3.0-2.0*uu);
  vec3 kk = normalize(vec3(aEje.x, 0.0, aEje.y));
  float reposo = aRuido * (1.0 - ee);                 // papel suelto, un poco levantado antes de voltearse
  float ang = 3.14159265 * ee + reposo;
  vec3 pp = transformed - aCentro;
  pp = rotEje(pp, kk, ang);
  transformed = aCentro + pp + vec3(0.0, sin(3.14159265*ee) * aLevanta + abs(reposo) * aLevanta * .08, 0.0);
  vBorde = aBorde;
`;
const VERT_NORMAL = `
  { float uu0 = clamp((uTiempo - aT0) / aDur, 0.0, 1.0); float ee0 = uu0*uu0*(3.0-2.0*uu0);
    vec3 kk0 = normalize(vec3(aEje.x, 0.0, aEje.y)); objectNormal = rotEje(objectNormal, kk0, 3.14159265*ee0 + aRuido*(1.0-ee0)); }
`;

function inyectar(mat, uni, conBorde) {
  mat.onBeforeCompile = sh => {
    sh.uniforms.uTiempo = uni.uTiempo;
    sh.vertexShader = VERT_DECL + sh.vertexShader
      .replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n' + VERT_NORMAL)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n' + VERT_FLIP);
    if (conBorde) {
      sh.fragmentShader = 'varying vec2 vBorde;\n' + sh.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
        { float m = min(min(vBorde.x, 1.0-vBorde.x), min(vBorde.y, 1.0-vBorde.y));
          diffuseColor.rgb *= mix(.72, 1.0, smoothstep(0.0, .045, m)); }`);
    }
  };
  mat.customProgramCacheKey = () => 'flip' + (conBorde ? 'b' : '');
}

export class Capa {
  // op: {x0,x1,z0,z1, celda, y, lapiz, color, ola:(x,z)=>t0|Infinity, dur, sem}
  constructor(op, uni) {
    const r = azar(op.sem || 1);
    const nx = Math.max(2, Math.round((op.x1 - op.x0) / op.celda)), nz = Math.max(2, Math.round((op.z1 - op.z0) / op.celda));
    const dx = (op.x1 - op.x0) / nx, dz = (op.z1 - op.z0) / nz;
    const P = [];   // esquinas movidas
    for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) {
      const borde = i === 0 || j === 0 || i === nx || j === nz;
      P.push([op.x0 + i * dx + (borde ? 0 : (r() - .5) * dx * .55), op.z0 + j * dz + (borde ? 0 : (r() - .5) * dz * .55)]);
    }
    const uvL = (x, z) => [(x - op.x0) / (op.x1 - op.x0), 1 - (z - op.z0) / (op.z1 - op.z0)];
    const arr = { pos: [[], []], uv: [[], []], nor: [[], []], cen: [], eje: [], t0: [], dur: [], lev: [], bor: [], rui: [] };
    const idx = [];
    let n = 0;
    this.piezas = [];
    const encoge = op.encoge ?? .985;
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) {
      const q = [P[j * (nx + 1) + i], P[j * (nx + 1) + i + 1], P[(j + 1) * (nx + 1) + i + 1], P[(j + 1) * (nx + 1) + i]];
      const cx = (q[0][0] + q[1][0] + q[2][0] + q[3][0]) / 4, cz = (q[0][1] + q[1][1] + q[2][1] + q[3][1]) / 4;
      const t0 = op.ola(cx, cz, r);
      // eje de giro: perpendicular a la dirección de la ola (la pieza "se abre" hacia afuera)
      let ex = op.ejeX ? op.ejeX(cx, cz) : 1, ez = op.ejeZ ? op.ejeZ(cx, cz) : 0;
      const L = Math.hypot(ex, ez) || 1; ex /= L; ez /= L;
      const ruido = (r() - .5) * (op.reposo ?? .12);
      const lev = (op.levanta ?? .7) * Math.max(dx, dz) * (.7 + r() * .6);
      const dur = (op.dur ?? .55) * (.8 + r() * .45);
      for (let k = 0; k < 4; k++) {
        const px = cx + (q[k][0] - cx) * encoge, pz = cz + (q[k][1] - cz) * encoge;
        // arriba: lápiz
        arr.pos[0].push(px, op.y + .0, pz); arr.nor[0].push(0, 1, 0); arr.uv[0].push(...uvL(px, pz));
        // abajo: color, en la posición reflejada sobre el eje (tras girar π queda en px,pz)
        const vx = px - cx, vz = pz - cz, d = vx * ex + vz * ez;
        const rx = cx + 2 * d * ex - vx, rz = cz + 2 * d * ez - vz;
        arr.pos[1].push(rx, op.y - .0, rz); arr.nor[1].push(0, -1, 0); arr.uv[1].push(...uvL(px, pz));
        arr.cen.push(cx, op.y, cz); arr.eje.push(ex, ez); arr.t0.push(t0); arr.dur.push(dur); arr.lev.push(lev);
        arr.bor.push(k === 1 || k === 2 ? 1 : 0, k >= 2 ? 1 : 0); arr.rui.push(ruido);
      }
      idx.push(n, n + 2, n + 1, n, n + 3, n + 2);   // arriba visto desde +y
      n += 4;
      this.piezas.push({ cx, cz, t0 });
    }
    const idxAbajo = []; for (let k = 0; k < idx.length; k += 3) idxAbajo.push(idx[k], idx[k + 2], idx[k + 1]);
    this.grupo = new THREE.Group();
    const comunes = g => {
      g.setAttribute('aCentro', new THREE.Float32BufferAttribute(arr.cen, 3));
      g.setAttribute('aEje', new THREE.Float32BufferAttribute(arr.eje, 2));
      g.setAttribute('aT0', new THREE.Float32BufferAttribute(arr.t0, 1));
      g.setAttribute('aDur', new THREE.Float32BufferAttribute(arr.dur, 1));
      g.setAttribute('aLevanta', new THREE.Float32BufferAttribute(arr.lev, 1));
      g.setAttribute('aBorde', new THREE.Float32BufferAttribute(arr.bor, 2));
      g.setAttribute('aRuido', new THREE.Float32BufferAttribute(arr.rui, 1));
    };
    [0, 1].forEach(c => {
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.Float32BufferAttribute(arr.pos[c], 3));
      g.setAttribute('normal', new THREE.Float32BufferAttribute(arr.nor[c], 3));
      g.setAttribute('uv', new THREE.Float32BufferAttribute(arr.uv[c], 2));
      comunes(g);
      g.setIndex(idx);   // la cara de color ya va reflejada: con el mismo orden mira hacia abajo y tras girar π mira arriba
      g.boundingSphere = new THREE.Sphere(new THREE.Vector3((op.x0 + op.x1) / 2, op.y, (op.z0 + op.z1) / 2),
        Math.hypot(op.x1 - op.x0, op.z1 - op.z0));
      const mat = matPapel(c === 0 ? op.lapiz : op.color, { bumpScale: op.bump ?? .5 });
      inyectar(mat, uni, true);
      const m = new THREE.Mesh(g, mat);
      const dm = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking });
      inyectar(dm, uni, false);
      m.customDepthMaterial = dm;
      m.receiveShadow = true; m.castShadow = !!op.sombra;
      m.frustumCulled = false;
      this.grupo.add(m);
    });
  }
}

// ------------------------------------------------------------------ POP-UP: un objeto que se levanta de plano (girando sobre su base)
export function popup(obj, t, t0, dur = .55, eje = 'x', signo = -1) {
  const k = clamp((t - t0) / dur);
  obj.visible = k > 0;
  const e = rebote(k);
  const a = (1 - e) * Math.PI / 2 * signo;
  obj.rotation[eje] = (obj.userData.rot0?.[eje] ?? 0) + a;
  const s = (obj.userData.esc0 ?? 1) * (.55 + .45 * clamp(e, 0, 1.2));
  obj.scale.setScalar(s);
  return k;
}

// ------------------------------------------------------------------ TILT-SHIFT + acabado
export class Post {
  constructor(renderer, w, h) {
    this.r = renderer;
    const op = { type: THREE.HalfFloatType, colorSpace: THREE.LinearSRGBColorSpace, samples: 4 };
    this.a = new THREE.WebGLRenderTarget(w, h, op);
    this.b = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType });
    this.c = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType });
    this.escena = new THREE.Scene();
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const vs = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;
    const blur = dir => new THREE.ShaderMaterial({
      uniforms: { t: { value: null }, dir: { value: dir }, foco: { value: .5 }, banda: { value: .12 }, rampa: { value: .3 },
                  maximo: { value: 6.0 }, res: { value: new THREE.Vector2(w, h) } },
      vertexShader: vs,
      fragmentShader: `uniform sampler2D t; uniform vec2 dir; uniform float foco, banda, rampa, maximo; uniform vec2 res; varying vec2 vUv;
        void main(){
          float d = abs(vUv.y - foco);
          float r = maximo * smoothstep(banda, banda + rampa, d);
          vec4 acc = vec4(0.0); float wsum = 0.0;
          for (int i = -7; i <= 7; i++) {
            float fi = float(i); float wgt = exp(-fi*fi/18.0);
            acc += texture2D(t, vUv + dir / res * fi * r * .55) * wgt; wsum += wgt;
          }
          gl_FragColor = acc / wsum;
        }`
    });
    this.h = blur(new THREE.Vector2(1, 0));
    this.v = blur(new THREE.Vector2(0, 1));
    this.fin = new THREE.ShaderMaterial({
      uniforms: { t: { value: null }, tiempo: { value: 0 }, vineta: { value: .32 }, calido: { value: 1.0 }, expo: { value: 1.0 } },
      vertexShader: vs,
      fragmentShader: `uniform sampler2D t; uniform float tiempo, vineta, calido, expo; varying vec2 vUv;
        float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)) + tiempo*7.0) * 43758.5453); }
        vec3 aces(vec3 x){ return clamp((x*(2.51*x+0.03))/(x*(2.43*x+0.59)+0.14), 0.0, 1.0); }
        void main(){
          vec3 c = texture2D(t, vUv).rgb * expo;
          c = aces(c);
          c = pow(c, vec3(1.0/2.2));
          c *= mix(vec3(1.0), vec3(1.04, 1.0, .93), calido);
          vec2 q = vUv - .5; q.x *= .62;
          c *= 1.0 - vineta * smoothstep(.25, .75, length(q));
          c += (h(vUv*1000.0) - .5) * .022;
          gl_FragColor = vec4(c, 1.0);
        }`
    });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.h);
    this.escena.add(this.quad);
  }
  pasar(mat, src, dst) { mat.uniforms.t.value = src.texture; this.quad.material = mat; this.r.setRenderTarget(dst); this.r.render(this.escena, this.cam); }
  render(escena, camara, op) {
    for (const m of [this.h, this.v]) { m.uniforms.foco.value = op.foco; m.uniforms.banda.value = op.banda; m.uniforms.rampa.value = op.rampa; m.uniforms.maximo.value = op.maximo; }
    this.fin.uniforms.tiempo.value = op.t; this.fin.uniforms.expo.value = op.expo ?? 1; this.fin.uniforms.calido.value = op.calido ?? 1;
    this.r.setRenderTarget(this.a); this.r.render(escena, camara);
    this.pasar(this.h, this.a, this.b);
    this.pasar(this.v, this.b, this.c);
    this.pasar(this.h, this.c, this.b);     // dos pasadas = desenfoque más redondo
    this.pasar(this.v, this.b, this.c);
    this.pasar(this.fin, this.c, null);
  }
}

// ------------------------------------------------------------------ cámara por fotogramas clave (Catmull-Rom en el tiempo)
export class Ruta {
  // claves [{t, p:[x,y,z], m:[x,y,z], fov, foco, banda, maximo, corte}]. La cámara se guarda como objetivo m + dirección + log(distancia):
  // los acercamientos de 300 km a 1 km se ven parejos y la cámara nunca se pasa por debajo del mapa. Hermite con tangentes por tiempo
  // (movimiento continuo, sin frenar en cada clave); tangente 0 en la primera y la última clave.
  constructor(claves) {
    this.k = claves.map(c => {
      const o = [c.p[0] - c.m[0], c.p[1] - c.m[1], c.p[2] - c.m[2]], L = Math.hypot(...o);
      return Object.assign({}, c, { dir: o.map(v => v / L), ld: Math.log(L) });
    });
  }
  en(t) {
    const k = this.k, n = k.length;
    if (t <= k[0].t) return this.de(k[0]);
    if (t >= k[n - 1].t) return this.de(k[n - 1]);
    let i = 0; while (i < n - 2 && t > k[i + 1].t) i++;
    const b = k[i], c = k[i + 1];
    if (c.corte) return this.de(b);
    const h = c.t - b.t, u = (t - b.t) / h;
    const tan = (j, f) => {          // derivada respecto al tiempo en la clave j
      if (j === 0 || j === n - 1) return 0;
      const a = k[j - 1], d = k[j + 1];
      if (d.corte || k[j].corte) return 0;
      const fa = f(a), fb = f(k[j]), fd = f(d);
      if ((fb - fa) * (fd - fb) <= 0) return 0;          // extremo local: sin rebase
      return (fd - fa) / (d.t - a.t);
    };
    const u2 = u * u, u3 = u2 * u;
    const H = (f, lim) => {
      const p0 = f(b), p1 = f(c);
      let v = (2 * u3 - 3 * u2 + 1) * p0 + (u3 - 2 * u2 + u) * h * tan(i, f) + (-2 * u3 + 3 * u2) * p1 + (u3 - u2) * h * tan(i + 1, f);
      if (lim) v = Math.min(Math.max(v, Math.min(p0, p1)), Math.max(p0, p1));
      return v;
    };
    const m = [0, 1, 2].map(j => H(x => x.m[j]));
    let dir = [0, 1, 2].map(j => H(x => x.dir[j], true));
    const L = Math.exp(H(x => x.ld, true)), dl = Math.hypot(...dir);
    dir = dir.map(v => v / dl);
    const num = key => lerp(b[key] ?? 40, c[key] ?? 40, suave(u));
    return { p: [m[0] + dir[0] * L, m[1] + dir[1] * L, m[2] + dir[2] * L], m, fov: num('fov'), foco: num('foco'), banda: num('banda'), maximo: num('maximo') };
  }
  de(c) { return { p: c.p, m: c.m, fov: c.fov, foco: c.foco, banda: c.banda, maximo: c.maximo }; }
}
