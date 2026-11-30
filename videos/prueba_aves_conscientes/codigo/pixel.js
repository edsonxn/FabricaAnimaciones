// Post-proceso «pixel art de verdad» (30-nov-2026): la escena 3D se dibuja a baja resolución (320×180) sin suavizado,
// cada píxel se lleva al color más cercano de una PALETA FIJA con tramado Bayer 4×4, contorno de 1 píxel por
// profundidad y una capa de HUD dibujada píxel a píxel con fuente propia de 5×7. Luego se agranda ×6 sin filtrar.
// (Es la técnica de «3D → sprite» de juegos como Dead Cells: animación fluida del rig, look de píxel auténtico.)
import * as THREE from 'three';

export const PALETA = ['#140f1f', '#2b2350', '#3e3a7a', '#5a5fb0', '#3b78c4', '#6fc3e0', '#bfe6ef', '#f4f1e6',
  '#f7d65a', '#f29a3a', '#e0533f', '#c22e4e', '#ef6fa3', '#f6b3c8', '#8a3f8f', '#2f8f6b', '#7cc35a', '#1f4f4a',
  '#7a4a2e', '#b77a4c', '#e8c095', '#6b6370', '#a7a0ad', '#3a2a2e'];

const VERT = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;
const frag = n => `
#include <packing>
uniform sampler2D tCol, tDep, tHud; uniform vec2 res; uniform vec3 pal[${n}]; uniform vec3 cont;
uniform float near, far, dith, umbral;
varying vec2 vUv;
const float B[16] = float[16](0.0, 8.0, 2.0, 10.0, 12.0, 4.0, 14.0, 6.0, 3.0, 11.0, 1.0, 9.0, 15.0, 7.0, 13.0, 5.0);
float dz(vec2 p){ return -orthographicDepthToViewZ(texture2D(tDep, (p + 0.5) / res).x, near, far); }
void main(){
  vec2 p = floor(vUv * res);
  vec4 hud = texture2D(tHud, (p + 0.5) / res);
  if (hud.a > 0.5) { gl_FragColor = vec4(hud.rgb, 1.0); return; }
  float d0 = dz(p);
  float dm = min(min(dz(p + vec2(1.0, 0.0)), dz(p - vec2(1.0, 0.0))), min(dz(p + vec2(0.0, 1.0)), dz(p - vec2(0.0, 1.0))));
  if (d0 - dm > umbral) { gl_FragColor = vec4(cont, 1.0); return; }
  vec3 c = texture2D(tCol, (p + 0.5) / res).rgb;
  c = pow(max(c, 0.0), vec3(1.0 / 2.2));
  int i = int(mod(p.x, 4.0)) + 4 * int(mod(p.y, 4.0));
  c += (B[i] / 16.0 - 0.47) * dith;
  vec3 best = pal[0]; float bd = 1e9;
  for (int k = 0; k < ${n}; k++) { vec3 e = c - pal[k]; float d = dot(e * e, vec3(0.30, 0.50, 0.20)); if (d < bd) { bd = d; best = pal[k]; } }
  gl_FragColor = vec4(best, 1.0);
}`;

// ---- fuente 5×7 propia (solo lo que usa el HUD) ----
const F = {
  A: '01110100011000111111100011000110001', B: '11110100011000111110100011000111110', C: '01110100011000010000100001000101110',
  D: '11110100011000110001100011000111110', E: '11111100001000011110100001000011111', F: '11111100001000011110100001000010000',
  G: '01110100011000010111100011000101111', H: '10001100011000111111100011000110001', I: '01110001000010000100001000010001110',
  J: '00111000100001000010000101001001100', K: '10001100101010011000101001001010001', L: '10000100001000010000100001000011111',
  M: '10001110111010110101100011000110001', N: '10001110011010110011100011000110001', O: '01110100011000110001100011000101110',
  P: '11110100011000111110100001000010000', Q: '01110100011000110001101011001001101', R: '11110100011000111110101001001010001',
  S: '01111100001000001110000010000111110', T: '11111001000010000100001000010000100', U: '10001100011000110001100011000101110',
  V: '10001100011000110001100010101000100', W: '10001100011000110101101011010101010', X: '10001100010101000100010101000110001',
  Y: '10001100010101000100001000010000100', Z: '11111000010001000100010001000011111',
  'Ñ': '01110000001000111001101011001110001', 'Á': '00010001000111010001111111000110001', 'Ó': '00010001000111010001100011000101110',
  'É': '00010001001111110000111101000011111', 'Í': '00010001000111000100001000010001110',
  0: '01110100011001110101110011000101110', 1: '00100011000010000100001000010001110', 2: '01110100010000100010001000100011111',
  3: '11110000010000101110000010000111110', 4: '00010001100101010010111110001000010', 5: '11111100001111000001000011000101110',
  6: '00110010001000011110100011000101110', 7: '11111000010001000100010000100001000', 8: '01110100011000101110100011000101110',
  9: '01110100011000101111000010001001100', '+': '00000001000010011111001000010000000', '-': '00000000000000011111000000000000000',
  '!': '00100001000010000100001000000000100', '¡': '00100000000010000100001000010000100', ':': '00000001000010000000001000010000000',
  '.': '00000000000000000000000000110001100', 'x': '00000000001000101010001000101010001', ' ': '00000000000000000000000000000000000',
  '♥': '00000010101111111111011100010000000', '>': '01000001000001000001000100010001000', '?': '01110100010000100010001000000000100',
};

export class Pixel {
  constructor(renderer, W, H, { div = 6, dith = 0.07, umbral = 0.9, contorno = '#140f1f' } = {}) {
    this.r = renderer; this.w = Math.round(W / div); this.h = Math.round(H / div);
    const dep = new THREE.DepthTexture(this.w, this.h); dep.type = THREE.UnsignedIntType;
    this.rt = new THREE.WebGLRenderTarget(this.w, this.h, { depthTexture: dep, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
    this.lienzo = document.createElement('canvas'); this.lienzo.width = this.w; this.lienzo.height = this.h;
    this.ctx = this.lienzo.getContext('2d');
    this.hud = new THREE.CanvasTexture(this.lienzo); this.hud.minFilter = this.hud.magFilter = THREE.NearestFilter;
    const pal = PALETA.map(c => { const k = new THREE.Color(); k.setStyle(c, THREE.NoColorSpace); return new THREE.Vector3(k.r, k.g, k.b); });
    const kc = new THREE.Color(); kc.setStyle(contorno, THREE.NoColorSpace);
    this.mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: frag(pal.length), depthTest: false, depthWrite: false,
      uniforms: { tCol: { value: this.rt.texture }, tDep: { value: dep }, tHud: { value: this.hud }, res: { value: new THREE.Vector2(this.w, this.h) },
        pal: { value: pal }, cont: { value: new THREE.Vector3(kc.r, kc.g, kc.b) }, near: { value: 0.1 }, far: { value: 100 },
        dith: { value: dith }, umbral: { value: umbral } } });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat); this.quad.frustumCulled = false;
    this.esc = new THREE.Scene(); this.esc.add(this.quad); this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  }
  // texto píxel a píxel con sombra; esc = tamaño del píxel de la fuente; centro = x es el centro
  texto(s, x, y, color = '#f4f1e6', esc = 1, centro = false, sombra = '#140f1f') {
    const c = this.ctx, ancho = [...s].length * 6 * esc - esc;
    let x0 = Math.round(centro ? x - ancho / 2 : x); y = Math.round(y);
    for (const [col, dx] of [[sombra, Math.ceil(esc / 2)], [color, 0]]) {
      if (!col) continue; c.fillStyle = col; let cx = x0 + dx;
      for (const ch of s) { const g = F[ch] ?? F[ch.toUpperCase()] ?? F[' '];
        for (let i = 0; i < 35; i++) if (g[i] === '1') c.fillRect(cx + (i % 5) * esc, y + dx + Math.floor(i / 5) * esc, esc, esc);
        cx += 6 * esc; }
    }
    return ancho;
  }
  limpiarHud() { this.ctx.clearRect(0, 0, this.w, this.h); }
  aHud(v, cam) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * this.w, (1 - p.y) / 2 * this.h]; }
  pintar(escena, cam) {
    this.hud.needsUpdate = true;
    this.r.setRenderTarget(this.rt); this.r.render(escena, cam);
    this.mat.uniforms.near.value = cam.near; this.mat.uniforms.far.value = cam.far;
    this.r.setRenderTarget(null); this.r.render(this.esc, this.cam);
  }
}
