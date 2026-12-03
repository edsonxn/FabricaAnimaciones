// Tres acabados «arcilla + pintura» para el reel de la poda (1-dic-2026). Parte del óleo de la paloma
// (videos/prueba_aves_conscientes/codigo/pintura.js), pero más suave y legible, como pidió el usuario:
//  1 = ARCILLA AL ÓLEO SUAVE    · todo pintado, pinceladas chicas y contorno para que se distinga todo.
//  2 = ARCILLA NÍTIDA + FONDO AL ÓLEO · lo cercano queda limpio (plastilina), la pintura crece con la distancia.
//  3 = ARCILLA EN GOUACHE / ACUARELA DENSA · manchas planas, borde de pigmento, papel y pocas pinceladas.
import * as THREE from 'three';

const VERT = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;
const PROF = `
#include <packing>
uniform sampler2D tDep; uniform float near, far;
float lin(vec2 uv){ return -perspectiveDepthToViewZ(texture2D(tDep, uv).x, near, far); }`;
const RUIDO = `
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float ruido(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y); }
float lum(vec3 c){ return dot(c, vec3(0.299, 0.587, 0.114)); }`;

// Kuwahara de 8 sectores con radio que depende de la distancia (dA..dB): rCerca·radio cerca, radio lejos
const KUWA = `
uniform sampler2D tCol; uniform vec2 res; uniform float radio, rCerca, dA, dB;
varying vec2 vUv;
${PROF}
void main(){
  vec2 px = 1.0 / res;
  float k = mix(rCerca, 1.0, smoothstep(dA, dB, lin(vUv)));
  float rr = radio * k;
  vec3 m[8]; vec3 s[8]; float w[8];
  for (int i = 0; i < 8; i++) { m[i] = vec3(0.0); s[i] = vec3(0.0); w[i] = 0.0; }
  const int R = 4;
  for (int j = -R; j <= R; j++) for (int i = -R; i <= R; i++) {
    vec2 d = vec2(float(i), float(j));
    float r2 = dot(d, d) / float(R * R);
    if (r2 > 1.0) continue;
    vec3 c = texture2D(tCol, vUv + d * px * rr / float(R)).rgb;
    c = pow(max(c, 0.0), vec3(1.0 / 2.2));
    float g = exp(-r2 * 2.0);
    float a = atan(d.y, d.x);
    for (int q = 0; q < 8; q++) {
      float wk = (i == 0 && j == 0) ? 0.125 : pow(max(0.0, cos(a - float(q) * 0.785398)), 3.0);
      wk *= g; m[q] += c * wk; s[q] += c * c * wk; w[q] += wk;
    }
  }
  vec3 num = vec3(0.0); float den = 0.0;
  for (int q = 0; q < 8; q++) {
    vec3 mk = m[q] / w[q]; vec3 vk = abs(s[q] / w[q] - mk * mk);
    float al = 1.0 / (1.0 + pow(sqrt(vk.r + vk.g + vk.b) * 25.0, 6.0)) + 1e-6;
    num += mk * al; den += al;
  }
  gl_FragColor = vec4(num / den, 1.0);
}`;
const FONDO = `uniform sampler2D tK; varying vec2 vUv; void main(){ gl_FragColor = vec4(texture2D(tK, vUv).rgb, 1.0); }`;

const TRAZO_V = `
uniform sampler2D tK; uniform vec2 res; uniform float sem, paso, largo, ancho, umbral, opCerca, dA, dB;
attribute vec3 celda;
varying vec2 vQ; varying vec3 vCol; varying float vAzar; varying float vOp;
${PROF}
${RUIDO}
void main(){
  float z = celda.z;
  vec2 j = vec2(hash(vec2(z, sem)), hash(vec2(sem, z * 1.7))) - 0.5;
  vec2 cpx = celda.xy + j * paso * 1.2;
  vec2 uv = cpx / res;
  vec3 col = texture2D(tK, uv).rgb;
  vec2 e = vec2(2.5) / res;
  float gx = lum(texture2D(tK, uv + vec2(e.x, 0.0)).rgb) - lum(texture2D(tK, uv - vec2(e.x, 0.0)).rgb);
  float gy = lum(texture2D(tK, uv + vec2(0.0, e.y)).rgb) - lum(texture2D(tK, uv - vec2(0.0, e.y)).rgb);
  float gm = length(vec2(gx, gy));
  float flujo = ruido(cpx * 0.0035 + 3.0) * 6.2832;
  float ang = gm > 0.02 ? atan(gy, gx) + 1.5708 : flujo;
  ang += (hash(vec2(z * 3.1, sem)) - 0.5) * 0.5;
  float vivo = step(umbral, gm);
  vOp = mix(opCerca, 1.0, smoothstep(dA, dB, lin(uv)));
  vivo *= step(0.02, vOp);
  vec2 dir = vec2(cos(ang), sin(ang)), nor = vec2(-dir.y, dir.x);
  float L = largo * (0.7 + 0.6 * hash(vec2(z, 9.0 + sem))), A = ancho * (0.8 + 0.4 * hash(vec2(z * 7.0, sem)));
  vec2 p = cpx + (dir * position.x * L + nor * position.y * A) * vivo;
  vQ = position.xy * 2.0;
  float v = (hash(vec2(z * 5.3, sem * 1.3)) - 0.5);
  vCol = col * (1.0 + v * 0.08) + vec3(v * 0.02, 0.0, -v * 0.02);
  vAzar = z + sem;
  gl_Position = vec4(p / res * 2.0 - 1.0, 0.0, 1.0);
}`;
const TRAZO_F = `
varying vec2 vQ; varying vec3 vCol; varying float vAzar; varying float vOp;
uniform float opac;
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void main(){
  float x = vQ.x, y = vQ.y;
  float punta = mix(0.55, 1.0, smoothstep(-1.0, -0.4, x)) * mix(1.0, 0.35, smoothstep(0.35, 1.0, x));
  float borde = 1.0 - smoothstep(punta - 0.25, punta, abs(y));
  float fila = floor((y + 1.0) * 9.0);
  float cerdas = 0.75 + 0.25 * hash(vec2(fila, vAzar));
  float seca = smoothstep(0.4, 1.0, x) * step(0.55, hash(vec2(fila, vAzar + 3.0)));
  float a = borde * (1.0 - smoothstep(0.85, 1.0, abs(x))) * (1.0 - seca * 0.85);
  if (a < 0.02) discard;
  vec3 c = vCol * (0.94 + 0.08 * cerdas) * (1.0 + y * 0.04);
  gl_FragColor = vec4(c, a * opac * vOp);
}`;

function capa(W, H, paso, largo, ancho, umbral, opac, semilla) {
  const nx = Math.ceil(W / paso) + 1, ny = Math.ceil(H / paso) + 1, n = nx * ny;
  const g = new THREE.InstancedBufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0]), 3));
  g.setIndex([0, 1, 2, 0, 2, 3]);
  const c = new Float32Array(n * 3); let k = 0, s = semilla;
  const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const idx = [...Array(n).keys()]; for (let i = n - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  for (const i of idx) { c[k++] = (i % nx) * paso; c[k++] = Math.floor(i / nx) * paso; c[k++] = rnd() * 1000; }
  g.setAttribute('celda', new THREE.InstancedBufferAttribute(c, 3)); g.instanceCount = n;
  const m = new THREE.ShaderMaterial({ vertexShader: TRAZO_V, fragmentShader: TRAZO_F, transparent: true, depthTest: false, depthWrite: false,
    uniforms: { tK: { value: null }, tDep: { value: null }, near: { value: 0.1 }, far: { value: 400 }, res: { value: new THREE.Vector2(W, H) },
      sem: { value: 0 }, paso: { value: paso }, largo: { value: largo }, ancho: { value: ancho }, umbral: { value: umbral }, opac: { value: opac },
      opCerca: { value: 1 }, dA: { value: 0 }, dB: { value: 1 } } });
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; return mesh;
}

// Acabado final: contorno por profundidad, color, papel/lienzo; en el 3 además borde de pigmento y granulado de acuarela
const FIN = `
uniform sampler2D tK; uniform vec2 res;
uniform float contorno, sat, calor, lienzo, acuarela, dA, dB, nitido;
varying vec2 vUv;
${PROF}
${RUIDO}
void main(){
  vec2 px = 1.0 / res;
  vec2 g = gl_FragCoord.xy;
  vec2 uv = vUv;
  if (acuarela > 0.0) uv += (vec2(ruido(g * 0.012), ruido(g * 0.012 + 17.0)) - 0.5) * px * 9.0 * acuarela;  // bordes de mancha que ondulan
  vec3 c = texture2D(tK, uv).rgb;
  // relieve de empaste suave (luz desde arriba a la izquierda)
  float h0 = lum(c), hx = lum(texture2D(tK, uv + vec2(px.x, 0.0)).rgb), hy = lum(texture2D(tK, uv + vec2(0.0, px.y)).rgb);
  c += ((h0 - hx) + (hy - h0)) * 0.6 * (1.0 - acuarela);
  // contorno por profundidad (silueta legible): tierra oscura, un poco irregular
  float d0 = lin(vUv), d1 = lin(vUv + vec2(px.x * 1.5, 0.0)), d2 = lin(vUv + vec2(0.0, px.y * 1.5));
  float d3 = lin(vUv - vec2(px.x * 1.5, 0.0)), d4 = lin(vUv - vec2(0.0, px.y * 1.5));
  float ed = (abs(d0 - d1) + abs(d0 - d2) + abs(d0 - d3) + abs(d0 - d4)) / max(d0, 0.5);
  float e = smoothstep(0.05, 0.16, ed) * (0.75 + 0.25 * ruido(g * 0.15));
  c = mix(c, c * vec3(0.38, 0.28, 0.24), e * contorno);
  if (acuarela > 0.0) {
    // borde de pigmento: donde cambia el color, el agua deja más pigmento
    vec3 cx = texture2D(tK, uv + vec2(px.x * 2.0, 0.0)).rgb, cy = texture2D(tK, uv + vec2(0.0, px.y * 2.0)).rgb;
    float bord = smoothstep(0.03, 0.14, length(c - cx) + length(c - cy));
    c *= 1.0 - bord * 0.42 * acuarela;
    // granulado del pigmento en lo oscuro + papel
    float gran = ruido(g * 0.55) * 0.6 + ruido(g * 0.13) * 0.4;
    float l0 = lum(c);
    c *= 1.0 - (1.0 - l0) * (gran - 0.35) * 0.55 * acuarela;
    c = mix(c, floor(c * 7.0 + 0.5) / 7.0, 0.35 * acuarela);
    c = mix(c, c * 0.82 + 0.14, 0.35 * acuarela);
    vec3 papel = vec3(0.98, 0.95, 0.88);
    c = mix(c, papel, smoothstep(0.7, 1.0, l0) * 0.6 * acuarela);
  }
  float l = lum(c);
  c = mix(vec3(l), c, sat);
  c *= mix(vec3(1.0), vec3(1.04, 1.0, 0.92), calor);
  float trama = 0.5 + 0.5 * sin(g.x * 1.25) * sin(g.y * 1.25);
  float tex = (0.04 * trama + 0.04 * ruido(g * 0.3)) * lienzo + 0.05 * (ruido(g * 0.9) - 0.5) * acuarela;
  c *= 1.0 - lienzo * 0.04 + tex;
  vec2 v = vUv - 0.5; c *= 1.0 - dot(v, v) * 0.45;
  gl_FragColor = vec4(pow(max(c, 0.0), vec3(2.2)), 1.0);
  #include <colorspace_fragment>
}`;

export const ESTILOS = {
  1: { nombre: 'ARCILLA AL ÓLEO SUAVE', radio: 3.2, rCerca: 1, escala: 0.55, capas: [0.55, 0.85, 0.9], opCerca: 1,
       contorno: 0.55, sat: 1.12, calor: 0.8, lienzo: 1, acuarela: 0 },
  2: { nombre: 'ARCILLA NÍTIDA + FONDO AL ÓLEO', radio: 4.5, rCerca: 0.08, escala: 0.8, capas: [0.9, 0.95, 0.9], opCerca: 0,
       contorno: 0.45, sat: 1.1, calor: 0.6, lienzo: 0.5, acuarela: 0 },
  3: { nombre: 'ARCILLA EN GOUACHE', radio: 4.2, rCerca: 1, escala: 0.5, capas: [0, 0.3, 0.4], opCerca: 1,
       contorno: 0.6, sat: 1.05, calor: 0.5, lienzo: 0, acuarela: 1 },
};

export class Acabado {
  constructor(renderer, W, H, s = 1) {
    this.r = renderer; this.E = ESTILOS[s];
    const dep = new THREE.DepthTexture(W, H); dep.type = THREE.UnsignedIntType;
    const op = { type: THREE.HalfFloatType };
    this.rtC = new THREE.WebGLRenderTarget(W, H, { depthTexture: dep, samples: 0, ...op });
    this.rtK = new THREE.WebGLRenderTarget(W, H, op);
    this.rtS = new THREE.WebGLRenderTarget(W, H, op);
    const E = this.E;
    const prof = () => ({ tDep: { value: dep }, near: { value: 0.1 }, far: { value: 400 } });
    const q = (frag, u) => new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: frag, depthTest: false, depthWrite: false, uniforms: u });
    this.matK = q(KUWA, { tCol: { value: this.rtC.texture }, res: { value: new THREE.Vector2(W, H) }, radio: { value: E.radio },
      rCerca: { value: E.rCerca }, dA: { value: 0 }, dB: { value: 1 }, ...prof() });
    this.matF = q(FIN, { tK: { value: this.rtS.texture }, res: { value: new THREE.Vector2(W, H) }, ...prof(),
      contorno: { value: E.contorno }, sat: { value: E.sat }, calor: { value: E.calor }, lienzo: { value: E.lienzo },
      acuarela: { value: E.acuarela }, dA: { value: 0 }, dB: { value: 1 }, nitido: { value: 0 } });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.matK); this.quad.frustumCulled = false;
    this.esc = new THREE.Scene(); this.esc.add(this.quad); this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const e = E.escala * W / 1080;
    this.escS = new THREE.Scene();
    const fondo = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), q(FONDO, { tK: { value: this.rtK.texture } })); fondo.frustumCulled = false;
    this.escS.add(fondo);
    const defs = [[13, 40, 15, -1], [7, 22, 8, 0.03], [4, 11, 4, 0.09]];
    this.capas = [];
    defs.forEach(([p, l, a, u], i) => {
      if (!E.capas[i]) return;
      const c = capa(W, H, p * e, l * e, a * e, u, E.capas[i], 11 + i * 12);
      c.renderOrder = 1 + i; Object.assign(c.material.uniforms, { tK: { value: this.rtK.texture }, tDep: { value: dep } });
      c.material.uniforms.opCerca.value = E.opCerca;
      this.capas.push(c); this.escS.add(c);
    });
    // capa de rótulos (no se pinta: va encima, nítida)
    this.escT = new THREE.Scene();
  }
  // dA, dB = distancias (unidades de la escena) donde la pintura pasa de «cerca» a «lejos»
  pintar(escena, cam, cuadro, dA = 8, dB = 30) {
    const sem = Math.floor(cuadro / 3);
    this.capas.forEach((c, i) => {
      const u = c.material.uniforms; u.sem.value = sem * 1.37 + i * 0.11; u.near.value = cam.near; u.far.value = cam.far; u.dA.value = dA; u.dB.value = dB;
    });
    for (const m of [this.matK, this.matF]) { m.uniforms.near.value = cam.near; m.uniforms.far.value = cam.far; m.uniforms.dA.value = dA; m.uniforms.dB.value = dB; }
    this.r.setRenderTarget(this.rtC); this.r.render(escena, cam);
    this.quad.material = this.matK; this.r.setRenderTarget(this.rtK); this.r.render(this.esc, this.cam);
    this.r.setRenderTarget(this.rtS); this.r.render(this.escS, this.cam);
    this.quad.material = this.matF; this.r.setRenderTarget(null); this.r.render(this.esc, this.cam);
    if (this.escT.children.length) { this.r.autoClear = false; this.r.render(this.escT, this.cam); this.r.autoClear = true; }
  }
}
