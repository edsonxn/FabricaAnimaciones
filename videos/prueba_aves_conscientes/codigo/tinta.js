// Post-proceso «tinta de cómic» (30-nov-2026): contorno por Sobel de profundidad + normales, color plano pastel sobre
// papel, tramado a mano (3 capas de achurado según la luz) y líneas que «hierven» (cambian un poco en cada dibujo).
import * as THREE from 'three';

const VERT = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;
const FRAG = `
#include <packing>
uniform sampler2D tCol, tNor, tDep; uniform vec2 res; uniform float cuadro, near, far, grosor, sat;
uniform vec3 papel, tinta;
varying vec2 vUv;
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float ruido(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y); }
float lin(vec2 uv){ return -perspectiveDepthToViewZ(texture2D(tDep, uv).x, near, far); }
vec3 nor(vec2 uv){ return texture2D(tNor, uv).xyz * 2.0 - 1.0; }
float linea(vec2 p, vec2 d, float esp, float anc){ float x = abs(fract(dot(p, d) / esp) - 0.5) * esp; return 1.0 - smoothstep(anc * 0.5, anc * 0.5 + 1.0, x); }
void main(){
  vec2 px = 1.0 / res;
  vec2 w = vec2(ruido(vUv * 6.0 + cuadro * 1.37), ruido(vUv * 6.0 + 31.0 + cuadro * 2.11)) - 0.5;
  vec2 uv = vUv + w * px * 2.5;
  vec2 o = px * grosor;
  float d0 = lin(uv + vec2(-o.x, -o.y)), d1 = lin(uv + vec2(0.0, -o.y)), d2 = lin(uv + vec2(o.x, -o.y));
  float d3 = lin(uv + vec2(-o.x, 0.0)), d4 = lin(uv), d5 = lin(uv + vec2(o.x, 0.0));
  float d6 = lin(uv + vec2(-o.x, o.y)), d7 = lin(uv + vec2(0.0, o.y)), d8 = lin(uv + vec2(o.x, o.y));
  float gx = -d0 - 2.0 * d3 - d6 + d2 + 2.0 * d5 + d8, gy = -d0 - 2.0 * d1 - d2 + d6 + 2.0 * d7 + d8;
  float eD = sqrt(gx * gx + gy * gy) / max(d4, 0.5);
  vec3 n0 = nor(uv + vec2(-o.x, -o.y)), n1 = nor(uv + vec2(0.0, -o.y)), n2 = nor(uv + vec2(o.x, -o.y));
  vec3 n3 = nor(uv + vec2(-o.x, 0.0)), n5 = nor(uv + vec2(o.x, 0.0));
  vec3 n6 = nor(uv + vec2(-o.x, o.y)), n7 = nor(uv + vec2(0.0, o.y)), n8 = nor(uv + vec2(o.x, o.y));
  vec3 nx = -n0 - 2.0 * n3 - n6 + n2 + 2.0 * n5 + n8, ny = -n0 - 2.0 * n1 - n2 + n6 + 2.0 * n7 + n8;
  float eN = sqrt(dot(nx, nx) + dot(ny, ny));
  float lejos = smoothstep(60.0, 140.0, d4);
  float tin = max(smoothstep(0.10, 0.2, eD), smoothstep(1.1, 1.9, eN) * (1.0 - lejos * 0.7));
  tin *= 0.75 + 0.25 * ruido(gl_FragCoord.xy * 0.15 + cuadro);
  vec3 c = texture2D(tCol, uv).rgb;
  float L = dot(c, vec3(0.299, 0.587, 0.114));
  vec3 cp = floor(c * 5.0 + 0.5) / 5.0;
  vec3 base = mix(papel, cp, sat);
  vec2 sp = gl_FragCoord.xy + w * 4.0;
  float r1 = ruido(sp * 0.006 + cuadro * 0.2) * 0.05;
  float h = linea(sp, vec2(0.707, 0.707), 8.0, 1.3) * (1.0 - smoothstep(0.27 + r1, 0.37 + r1, L));
  h = max(h, linea(sp, vec2(0.707, -0.707), 8.0, 1.3) * (1.0 - smoothstep(0.17 + r1, 0.22 + r1, L)));
  h = max(h, linea(sp, vec2(1.0, 0.1), 5.0, 1.5) * (1.0 - smoothstep(0.07, 0.11, L)));
  h *= (0.8 + 0.2 * ruido(sp * 0.045 + cuadro * 0.3)) * (1.0 - lejos * 0.85);
  float negro = 1.0 - smoothstep(0.07, 0.11, L);
  vec3 col = mix(base, tinta, clamp(max(tin, h * 0.8), 0.0, 1.0));
  float nb = negro * (1.0 - lejos);
  col = mix(col, tinta, nb);
  col = mix(col, papel * 0.92, nb * smoothstep(0.9, 1.6, eN) * (1.0 - smoothstep(0.05, 0.12, eD)) * 0.85);
  col *= 0.95 + 0.05 * ruido(gl_FragCoord.xy * 0.7);
  gl_FragColor = vec4(col, 1.0);
  #include <colorspace_fragment>
}`;

export class Tinta {
  constructor(renderer, W, H, { papel = '#f2e8d2', tinta = '#1b1713', grosor = 1.6, sat = 0.62 } = {}) {
    this.r = renderer;
    const dep = new THREE.DepthTexture(W, H); dep.type = THREE.UnsignedIntType;
    this.rtC = new THREE.WebGLRenderTarget(W, H, { depthTexture: dep, samples: 0 });
    this.rtN = new THREE.WebGLRenderTarget(W, H);
    this.matN = new THREE.MeshNormalMaterial();
    this.mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, depthTest: false, depthWrite: false,
      uniforms: { tCol: { value: this.rtC.texture }, tNor: { value: this.rtN.texture }, tDep: { value: dep },
        res: { value: new THREE.Vector2(W, H) }, cuadro: { value: 0 }, near: { value: 0.1 }, far: { value: 300 },
        grosor: { value: grosor }, sat: { value: sat }, papel: { value: new THREE.Color(papel) }, tinta: { value: new THREE.Color(tinta) } } });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat); this.quad.frustumCulled = false;
    this.esc = new THREE.Scene(); this.esc.add(this.quad);
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  }
  pintar(escena, cam, cuadro) {
    const cont = []; escena.traverse(o => { if (o.userData.contorno && o.visible) { o.visible = false; cont.push(o); } });
    this.r.setRenderTarget(this.rtC); this.r.render(escena, cam);
    const fondo = escena.background, niebla = escena.fog;
    escena.overrideMaterial = this.matN; escena.background = null; escena.fog = null;
    this.r.setClearColor(0x7f7fff, 1); this.r.setRenderTarget(this.rtN); this.r.clear(); this.r.render(escena, cam);
    escena.overrideMaterial = null; escena.background = fondo; escena.fog = niebla;
    for (const o of cont) o.visible = true;
    Object.assign(this.mat.uniforms, {}); this.mat.uniforms.cuadro.value = cuadro;
    this.mat.uniforms.near.value = cam.near; this.mat.uniforms.far.value = cam.far;
    this.r.setRenderTarget(null); this.r.render(this.esc, this.cam);
  }
}
