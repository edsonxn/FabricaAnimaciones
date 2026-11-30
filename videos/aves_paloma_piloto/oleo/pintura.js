// Post-proceso «óleo en movimiento» (30-nov-2026), en tres tiempos, como se pinta de verdad:
//  1) BASE: Kuwahara generalizado de 8 sectores (Kyprianidis) sobre el render 3D → manchas lisas que respetan bordes.
//  2) PINCELADAS: renderizado pictórico por trazos (Hertzmann 1998 / Meier 1996): miles de trazos instanciados en 3 capas
//     (gruesa, media, fina). Cada trazo toma el color de la base en su centro, se orienta a lo largo del contorno
//     (perpendicular al gradiente; en zonas lisas sigue un campo de flujo suave), lleva textura de cerdas y se vuelve a
//     sembrar cada 3 dibujos → el «hervor» de pintura viva de Loving Vincent. Las capas finas solo caen donde hay detalle.
//  3) ACABADO: empaste en relieve, contorno tierra por profundidad, gradación cálida, trama de lienzo y viñeta.
import * as THREE from 'three';

const VERT = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;
const KUWA = `
uniform sampler2D tCol; uniform vec2 res; uniform float radio;
varying vec2 vUv;
void main(){
  vec2 px = 1.0 / res;
  vec3 m[8]; vec3 s[8]; float w[8];
  for (int k = 0; k < 8; k++) { m[k] = vec3(0.0); s[k] = vec3(0.0); w[k] = 0.0; }
  const int R = 5;
  for (int j = -R; j <= R; j++) for (int i = -R; i <= R; i++) {
    vec2 d = vec2(float(i), float(j));
    float r2 = dot(d, d) / float(R * R);
    if (r2 > 1.0) continue;
    vec3 c = texture2D(tCol, vUv + d * px * radio / float(R)).rgb;
    c = pow(max(c, 0.0), vec3(1.0 / 2.2));
    float g = exp(-r2 * 2.0);
    float a = atan(d.y, d.x);
    for (int k = 0; k < 8; k++) {
      float wk = (i == 0 && j == 0) ? 0.125 : pow(max(0.0, cos(a - float(k) * 0.785398)), 3.0);
      wk *= g; m[k] += c * wk; s[k] += c * c * wk; w[k] += wk;
    }
  }
  vec3 num = vec3(0.0); float den = 0.0;
  for (int k = 0; k < 8; k++) {
    vec3 mk = m[k] / w[k]; vec3 vk = abs(s[k] / w[k] - mk * mk);
    float al = 1.0 / (1.0 + pow(sqrt(vk.r + vk.g + vk.b) * 25.0, 6.0)) + 1e-6;
    num += mk * al; den += al;
  }
  gl_FragColor = vec4(num / den, 1.0);   // queda en espacio gamma
}`;
const FONDO = `uniform sampler2D tK; varying vec2 vUv; void main(){ gl_FragColor = vec4(texture2D(tK, vUv).rgb, 1.0); }`;

// ---- trazos instanciados ----
const TRAZO_V = `
uniform sampler2D tK; uniform vec2 res; uniform float sem, paso, largo, ancho, umbral;
attribute vec3 celda;               // (x, y) de la rejilla en píxeles, z = azar fijo
varying vec2 vQ; varying vec3 vCol; varying float vAzar;
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float ruido(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y); }
float lum(vec3 c){ return dot(c, vec3(0.299, 0.587, 0.114)); }
void main(){
  float z = celda.z;
  vec2 j = vec2(hash(vec2(z, sem)), hash(vec2(sem, z * 1.7))) - 0.5;
  vec2 cpx = celda.xy + j * paso * 1.2;
  vec2 uv = cpx / res;
  vec3 col = texture2D(tK, uv).rgb;
  // gradiente de luminancia (diferencias centrales) → los trazos van a lo largo del contorno
  vec2 e = vec2(2.5) / res;
  float gx = lum(texture2D(tK, uv + vec2(e.x, 0.0)).rgb) - lum(texture2D(tK, uv - vec2(e.x, 0.0)).rgb);
  float gy = lum(texture2D(tK, uv + vec2(0.0, e.y)).rgb) - lum(texture2D(tK, uv - vec2(0.0, e.y)).rgb);
  float gm = length(vec2(gx, gy));
  float flujo = ruido(cpx * 0.0035 + 3.0) * 6.2832;           // campo suave para zonas lisas
  float ang = gm > 0.02 ? atan(gy, gx) + 1.5708 : flujo;
  ang += (hash(vec2(z * 3.1, sem)) - 0.5) * 0.5;
  float vivo = step(umbral, gm);
  vec2 dir = vec2(cos(ang), sin(ang)), nor = vec2(-dir.y, dir.x);
  float L = largo * (0.7 + 0.6 * hash(vec2(z, 9.0 + sem))), A = ancho * (0.8 + 0.4 * hash(vec2(z * 7.0, sem)));
  vec2 p = cpx + (dir * position.x * L + nor * position.y * A) * vivo;
  vQ = position.xy * 2.0;
  float v = (hash(vec2(z * 5.3, sem * 1.3)) - 0.5);
  vCol = col * (1.0 + v * 0.10) + vec3(v * 0.025, 0.0, -v * 0.025);
  vAzar = z + sem;
  gl_Position = vec4(p / res * 2.0 - 1.0, 0.0, 1.0);
}`;
const TRAZO_F = `
varying vec2 vQ; varying vec3 vCol; varying float vAzar;
uniform float opac;
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void main(){
  float x = vQ.x, y = vQ.y;   // x a lo largo (-1..1), y a lo ancho (-1..1)
  float punta = mix(0.55, 1.0, smoothstep(-1.0, -0.4, x)) * mix(1.0, 0.35, smoothstep(0.35, 1.0, x));
  float borde = 1.0 - smoothstep(punta - 0.25, punta, abs(y));
  float fila = floor((y + 1.0) * 9.0);
  float cerdas = 0.72 + 0.28 * hash(vec2(fila, vAzar));
  float seca = smoothstep(0.4, 1.0, x) * step(0.55, hash(vec2(fila, vAzar + 3.0)));
  float a = borde * (1.0 - smoothstep(0.85, 1.0, abs(x))) * (1.0 - seca * 0.85);
  if (a < 0.02) discard;
  vec3 c = vCol * (0.93 + 0.1 * cerdas) * (1.0 + y * 0.05);
  gl_FragColor = vec4(c, a * opac);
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
    uniforms: { tK: { value: null }, res: { value: new THREE.Vector2(W, H) }, sem: { value: 0 }, paso: { value: paso }, largo: { value: largo },
      ancho: { value: ancho }, umbral: { value: umbral }, opac: { value: opac } } });
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; return mesh;
}

const FIN = `
#include <packing>
uniform sampler2D tK, tDep; uniform vec2 res; uniform float near, far, calor, uvR, expo; uniform vec2 uvC;
varying vec2 vUv;
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float ruido(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y); }
float lum(vec3 c){ return dot(c, vec3(0.299, 0.587, 0.114)); }
float lin(vec2 uv){ return -perspectiveDepthToViewZ(texture2D(tDep, uv).x, near, far); }
void main(){
  vec2 px = 1.0 / res;
  vec3 c = texture2D(tK, vUv).rgb;
  float h0 = lum(c), hx = lum(texture2D(tK, vUv + vec2(px.x, 0.0)).rgb), hy = lum(texture2D(tK, vUv + vec2(0.0, px.y)).rgb);
  c += ((h0 - hx) + (hy - h0)) * 0.9;
  float d0 = lin(vUv), d1 = lin(vUv + vec2(px.x * 2.0, 0.0)), d2 = lin(vUv + vec2(0.0, px.y * 2.0));
  float e = smoothstep(0.08, 0.22, (abs(d0 - d1) + abs(d0 - d2)) / max(d0, 1.0)) * (0.5 + 0.5 * ruido(gl_FragCoord.xy * 0.08));
  c = mix(c, c * vec3(0.5, 0.36, 0.3), e * 0.5);
  float l = lum(c);
  c = mix(vec3(l), c, 1.15);
  c *= mix(vec3(1.0), vec3(1.05, 1.0, 0.9), calor);
  vec2 g = gl_FragCoord.xy;
  float trama = 0.5 + 0.5 * sin(g.x * 1.25) * sin(g.y * 1.25);
  c *= 0.94 + 0.04 * trama + 0.04 * ruido(g * 0.3);
  // «modo ultravioleta» (piloto paloma): falso color violeta dentro de un círculo que crece desde el ojo
  float dUV = length((vUv - uvC) * vec2(res.x / res.y, 1.0));
  float mUV = smoothstep(uvR, uvR - 0.04, dUV);
  if (mUV > 0.0) { float L = lum(c);
    vec3 fc = mix(vec3(0.12, 0.05, 0.26), vec3(0.52, 0.30, 0.92), smoothstep(0.08, 0.55, L));
    fc = mix(fc, vec3(0.97, 0.86, 1.0), smoothstep(0.55, 0.95, L));
    float borde = smoothstep(0.03, 0.0, abs(dUV - uvR + 0.02)) * step(0.001, uvR) * step(uvR, 2.0);
    c = mix(c, fc, mUV) + vec3(0.9, 0.7, 1.0) * borde * 0.35; }
  c *= expo;
  vec2 v = vUv - 0.5; c *= 1.0 - dot(v, v) * 0.5;
  gl_FragColor = vec4(pow(max(c, 0.0), vec3(2.2)), 1.0);
  #include <colorspace_fragment>
}`;

export class Pintura {
  constructor(renderer, W, H, { radio = 5, calor = 1, escala = 1 } = {}) {
    this.r = renderer;
    const dep = new THREE.DepthTexture(W, H); dep.type = THREE.UnsignedIntType;
    const op = { type: THREE.HalfFloatType };
    this.rtC = new THREE.WebGLRenderTarget(W, H, { depthTexture: dep, samples: 0, ...op });
    this.rtK = new THREE.WebGLRenderTarget(W, H, op);
    this.rtS = new THREE.WebGLRenderTarget(W, H, op);
    const q = (frag, u) => new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: frag, depthTest: false, depthWrite: false, uniforms: u });
    this.matK = q(KUWA, { tCol: { value: this.rtC.texture }, res: { value: new THREE.Vector2(W, H) }, radio: { value: radio } });
    this.matF = q(FIN, { tK: { value: this.rtS.texture }, tDep: { value: dep }, res: { value: new THREE.Vector2(W, H) },
      near: { value: 0.1 }, far: { value: 400 }, calor: { value: calor }, uvR: { value: 0 }, uvC: { value: new THREE.Vector2(0.5, 0.5) }, expo: { value: 1 } });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.matK); this.quad.frustumCulled = false;
    this.esc = new THREE.Scene(); this.esc.add(this.quad); this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const e = escala * W / 1920;
    this.escS = new THREE.Scene();
    const fondo = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), q(FONDO, { tK: { value: this.rtK.texture } })); fondo.frustumCulled = false; fondo.renderOrder = 0;
    this.escS.add(fondo);
    this.capas = [capa(W, H, 13 * e, 40 * e, 15 * e, -1, 0.95, 11), capa(W, H, 7 * e, 22 * e, 8 * e, 0.03, 0.95, 23), capa(W, H, 4 * e, 11 * e, 4 * e, 0.09, 0.9, 37)];
    this.capas.forEach((c, i) => { c.renderOrder = 1 + i; c.material.uniforms.tK.value = this.rtK.texture; this.escS.add(c); });
  }
  pintar(escena, cam, cuadro, radio) {
    if (radio) this.matK.uniforms.radio.value = radio;
    const sem = Math.floor(cuadro / 3);
    this.capas.forEach((c, i) => { c.material.uniforms.sem.value = sem * 1.37 + i * 0.11; });
    this.r.setRenderTarget(this.rtC); this.r.render(escena, cam);
    this.quad.material = this.matK; this.r.setRenderTarget(this.rtK); this.r.render(this.esc, this.cam);
    this.r.setRenderTarget(this.rtS); this.r.render(this.escS, this.cam);
    this.matF.uniforms.near.value = cam.near; this.matF.uniforms.far.value = cam.far;
    this.quad.material = this.matF; this.r.setRenderTarget(null); this.r.render(this.esc, this.cam);
    if (this.hud) { this.r.autoClear = false; this.r.render(this.hud.esc, this.cam); this.r.autoClear = true; }
  }
  // lienzo 2D nítido encima de la pintura (rótulos a mano); devuelve el contexto para dibujar cada cuadro
  conHud(W, H) {
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false }));
    m.frustumCulled = false; const esc = new THREE.Scene(); esc.add(m);
    this.hud = { esc, tex, ctx: cv.getContext('2d') }; return this.hud;
  }
}
