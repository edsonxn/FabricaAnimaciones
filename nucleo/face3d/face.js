// Kit «Face 3D» (Ajolote, 21-dic-2026): reels verticales 1080x1920 del perfil personal de Edson.
// Sustituye al «reel.py» que se copiaba de video en video (tarjetas PIL sobre fondo negro): plató 3D con luz y cámara,
// letreros en una sola capa que se MIDE (zona segura de Reels + choques) y tiempos amarrados a las palabras de la voz.
// Uso: videos/<v>/codigo/reel.js exporta `montar(F)` y devuelve `cuadro(t)`; ver docs/estilo_face3d.md.
import * as THREE from 'three';
export { THREE };
export const W = 1080, H = 1920;

// ------------------------------------------------------------------ números y curvas
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const mez = (a, b, k) => a + (b - a) * k;
export const eo = x => 1 - (1 - cl(x)) ** 3;
export const eio = x => { x = cl(x); return x * x * x * (x * (6 * x - 15) + 10); };
export const rebote = x => { x = cl(x); return x <= 0 ? 0 : 1 + 2.9 * (x - 1) ** 3 + 1.9 * (x - 1) ** 2; };
export const pr = (t, a, d = .35) => cl((t - a) / d);
export const entre = (t, a, b, d = .3) => Math.min(pr(t, a, d), 1 - pr(t, b - d, d));   // sube en a, baja en b
export const azar = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

// ------------------------------------------------------------------ tiempos de la voz (codigo/tiempos.json)
export function voz(TI) {
  return {
    dur: TI.dur, escenas: TI.escenas, frases: TI.frases,
    T0: k => TI.frases[k].t0, T1: k => TI.frases[k].t1,
    /** segundo en que se dice la palabra (prefijo sin acentos); n = cuál aparición; fin = cuando termina */
    w(k, pal, n = 0, fin = false) {
      let c = 0;
      for (const [p, s, e] of TI.frases[k].palabras) if (norm(p).startsWith(norm(pal)) && c++ === n) return fin ? e : s;
      throw new Error(`palabra «${pal}» (${n}) no está en ${k}: ` + TI.frases[k].palabras.map(x => x[0]).join(' '));
    },
  };
}

// ------------------------------------------------------------------ cámara: claves + pulso de mano
/** claves = [{t, p:[x,y,z], m:[x,y,z], f:fov, d:duración del viaje HACIA esta clave}] */
export function camara(cam, claves, t, pulso = 1) {
  let a = claves[0], b = a, k = 1;
  for (const c of claves) { if (t >= c.t) { a = b; b = c; k = eio(pr(t, c.t, c.d ?? .9)); } }
  if (b === claves[0]) { a = b; k = 1; }
  const v = (i, q) => mez(a[q][i], b[q][i], k);
  // deriva lenta: la cámara nunca queda clavada aunque la clave dure 6 s
  const s = t - b.t, dz = (b.deriva ?? .012) * s;
  const px = v(0, 'p'), py = v(1, 'p'), pz = v(2, 'p'), mx = v(0, 'm'), my = v(1, 'm'), mz = v(2, 'm');
  cam.position.set(mez(px, mx, dz) + .035 * pulso * Math.sin(t * .9), mez(py, my, dz) + .028 * pulso * Math.sin(t * 1.25 + 1), mez(pz, mz, dz));
  cam.lookAt(mx + .02 * pulso * Math.sin(t * .7 + 2), my, mz);
  cam.fov = mez(a.f ?? 38, b.f ?? 38, k); cam.updateProjectionMatrix();
}
/** obturador: mientras se promedian las copias del barrido, el golpe de cámara se queda en el instante del cuadro (si no, el remate sale doble) */
export const OBT = { t: null };
/** golpe de cámara (sello, martillo): amplitud que se apaga */
export function golpe(cam, t, ta, fuerza = .12) {
  const s = (OBT.t ?? t) - ta; if (s < 0 || s > .5) return;
  const g = fuerza * Math.exp(-9 * s);
  cam.position.x += g * Math.sin(s * 71); cam.position.y += g * Math.cos(s * 83); cam.rotation.z += g * .12 * Math.sin(s * 60);
}

// ------------------------------------------------------------------ motor: render lineal → brillo óptico → tono → 8 bits
export function motor() {
  const r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  r.setPixelRatio(1); r.setSize(W, H, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  const rt = (w, h, s = 0) => new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: s });
  const A = rt(W, H, 4), B = [rt(W / 4, H / 4), rt(W / 4, H / 4)], C = [rt(W / 12, H / 12), rt(W / 12, H / 12)];
  const esc = new THREE.Scene(), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); esc.add(q);
  const vs = 'varying vec2 u; void main(){u=uv; gl_Position=vec4(position.xy,0.,1.);}';
  const mat = (fs, un) => new THREE.ShaderMaterial({ vertexShader: vs, fragmentShader: 'varying vec2 u;' + fs, uniforms: un, depthTest: false, depthWrite: false, toneMapped: false });
  const umbral = mat('uniform sampler2D a; uniform float th; void main(){vec3 c=min(texture2D(a,u).rgb,vec3(6.)); float l=max(c.r,max(c.g,c.b)); gl_FragColor=vec4(c*smoothstep(th,th+.6,l),1.);}', { a: { value: null }, th: { value: 1.05 } });
  const borron = mat('uniform sampler2D a; uniform vec2 d; void main(){vec3 s=vec3(0.); float p=0.; for(int i=-6;i<=6;i++){float g=exp(-float(i*i)/14.); s+=texture2D(a,u+d*float(i)).rgb*g; p+=g;} gl_FragColor=vec4(s/p,1.);}', { a: { value: null }, d: { value: new THREE.Vector2() } });
  const fin = mat(`uniform sampler2D a,b,c; uniform float br,vi,t,os; uniform vec3 tinte;
    vec3 tono(vec3 x){ vec3 y=max(x-.72,0.); return min(x,.72)+.28*(1.-exp(-y/.28)); }      // recto hasta .72: el cartel conserva sus colores
    vec3 srgb(vec3 x){ return mix(12.92*x,1.055*pow(max(x,0.),vec3(1./2.4))-.055,step(.0031308,x)); }
    void main(){ vec3 base=texture2D(a,u).rgb;
      vec3 x=base*(1.-os)+br*(texture2D(b,u).rgb*.75+texture2D(c,u).rgb*.9); vec2 p=(u-.5)*vec2(1.,1.12);
      x*=mix(1.,smoothstep(.95,.32,length(p)),vi); x*=tinte;
      float n=fract(sin(dot(gl_FragCoord.xy+t*61.,vec2(12.9898,78.233)))*43758.5453); gl_FragColor=vec4(srgb(tono(x))+(n-.5)*.018,1.); }`,
    { a: { value: A.texture }, b: { value: B[0].texture }, c: { value: C[0].texture }, br: { value: .9 }, vi: { value: .55 }, t: { value: 0 }, os: { value: 0 }, tinte: { value: new THREE.Vector3(1, 1, 1) } });
  const pasa = (m, d) => { q.material = m; r.setRenderTarget(d); r.render(esc, cam); };
  let pro = null;
  return {
    r, canvas: r.domElement, fin,
    /** acabado PRO (opt-in, llamarlo en `montar`): sombra de contacto, fondo suavemente desenfocado y reflejos para el metal. o = {ao, foco: metros detrás del sujeto donde empieza, borron; para maquetas grandes: radio (alcance de la sombra, m), rango (m que tarda en desenfocar), frente (desenfoque también DELANTE del sujeto)} · `o` se puede cambiar cuadro a cuadro */
    pro(escena, o = {}) {
      A.depthTexture = new THREE.DepthTexture(W, H, THREE.UnsignedIntType); const w2 = W / 2, h2 = H / 2, ao = [rt(w2, h2), rt(w2, h2)], df = [rt(w2, h2), rt(w2, h2)], un = { z: { value: A.depthTexture }, nf: { value: new THREE.Vector2(.1, 160) }, tg: { value: new THREE.Vector2(1, 1) }, enf: { value: new THREE.Vector3(12, 4, 14) }, ex: { value: new THREE.Vector3(1, 1e6, 13) } };
      const lin = 'uniform sampler2D z; uniform vec2 nf,tg; uniform vec3 enf,ex; float Z(vec2 p){float d=texture2D(z,p).r*2.-1.; return 2.*nf.x*nf.y/(nf.y+nf.x-d*(nf.y-nf.x));} float coc(float d){return max(smoothstep(enf.x+enf.y,enf.x+enf.z,d),1.-smoothstep(enf.x-ex.y-ex.z,enf.x-ex.y,d));}';
      const mAO = mat(lin + `vec3 V(vec2 p){float d=Z(p)/ex.x; return vec3((p*2.-1.)*tg*d,-d);}
        void main(){ vec3 P=V(u); if(-P.z>70.){gl_FragColor=vec4(1.);return;} vec3 n=normalize(cross(dFdx(P),dFdy(P))); float g=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2831, s=0.; vec2 e=.62/(tg*2.*-P.z);
          for(int i=0;i<16;i++){ float f=(float(i)+.5)/16., a=g+float(i)*2.4; vec3 v=V(u+vec2(cos(a),sin(a))*f*e)-P; float vv=dot(v,v), vn=dot(v,n); s+=max(0.,vn-.012-.002*-P.z)/(vv+.03)*step(vv,1.3); }
          gl_FragColor=vec4(vec3(clamp(1.-s*.15,0.,1.)),1.); }`, un);
      const bAO = mat(lin + 'uniform sampler2D a; uniform vec2 d; void main(){float c=Z(u),s=0.,p=0.; for(int i=-4;i<=4;i++){vec2 q=u+d*float(i); float w=exp(-float(i*i)/8.)*exp(-abs(Z(q)-c)*3./ex.x); s+=texture2D(a,q).r*w; p+=w;} gl_FragColor=vec4(vec3(s/p),1.);}', { ...un, a: { value: null }, d: { value: new THREE.Vector2() } });
      const bDF = mat(lin + 'uniform sampler2D a; uniform vec2 d; void main(){vec3 s=vec3(0.); float p=0.; for(int i=-7;i<=7;i++){vec2 q=u+d*float(i); float w=exp(-float(i*i)/22.)*(coc(Z(q))+.004); s+=min(texture2D(a,q).rgb,vec3(5.))*w; p+=w;} gl_FragColor=vec4(s/p,1.);}', { ...un, a: { value: null }, d: { value: new THREE.Vector2() } });
      const fP = mat(lin + fin.fragmentShader.replace('varying vec2 u;', '').replace('vec3 base=texture2D(a,u).rgb;', 'vec3 base=texture2D(a,u).rgb; float k=coc(Z(u)), l=max(base.r,max(base.g,base.b)); base*=mix(1.,texture2D(oc,u).r,fao*(1.-smoothstep(.9,1.6,l))); base=mix(base,texture2D(df,u).rgb,k);').replace('uniform vec3 tinte;', 'uniform vec3 tinte; uniform sampler2D oc,df; uniform float fao;'), { ...fin.uniforms, ...un, oc: { value: ao[0].texture }, df: { value: df[0].texture }, fao: { value: o.ao ?? .85 } });
      if (escena && o.entorno !== false) { const e = new THREE.Scene(), g = new THREE.Mesh(new THREE.SphereGeometry(20, 24, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'varying vec3 p; void main(){p=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 p; void main(){vec3 c=mix(vec3(.30,.13,.10),vec3(.16,.10,.34),smoothstep(-.3,.6,p.y)); c+=vec3(2.6,1.5,.7)*smoothstep(.86,1.,dot(p,normalize(vec3(-.5,.65,.6)))); c+=vec3(1.4,.3,.8)*smoothstep(.9,1.,dot(p,normalize(vec3(.9,.25,-.3)))); c+=vec3(1.5,.9,.4)*smoothstep(.05,.0,abs(p.y-.12))*step(.5,fract(atan(p.x,p.z)*4.)); gl_FragColor=vec4(c,1.);}' })); e.add(g); const pm = new THREE.PMREMGenerator(r); escena.environment = pm.fromScene(e, .03).texture; }
      pro = { ao, df, un, mAO, bAO, bDF, fP, o };
    },
    pinta(escena, camP, t) {
      r.setRenderTarget(A); r.render(escena, camP);
      if (pro) { const { ao, df, un, mAO, bAO, bDF, o } = pro, T = Math.tan(camP.fov * Math.PI / 360); un.nf.value.set(camP.near, camP.far); un.tg.value.set(T * camP.aspect, T); un.enf.value.set(o.sujeto?.() ?? camP.position.z, o.foco ?? 3.2, (o.foco ?? 3.2) + (o.rango ?? 13)); un.ex.value.set((o.radio ?? .62) / .62, o.frente ?? 1e6, o.rango ?? 13); pasa(mAO, ao[0]);
        for (const [m, X, src, px] of [[bAO, ao, ao[0], 1], [bDF, df, A, o.borron ?? 1.15]]) { m.uniforms.a.value = src.texture; m.uniforms.d.value.set(px / X[1].width, 0); pasa(m, X[1]); m.uniforms.a.value = X[1].texture; m.uniforms.d.value.set(0, px / X[0].height); pasa(m, X[0]); } }
      umbral.uniforms.a.value = A.texture; pasa(umbral, B[0]);
      for (const [X, src, n] of [[B, B[0], 1], [C, B[0], 2]]) {
        let e = src;
        for (let i = 0; i < n; i++) {
          borron.uniforms.a.value = e.texture; borron.uniforms.d.value.set(1 / X[1].width, 0); pasa(borron, X[1]);
          borron.uniforms.a.value = X[1].texture; borron.uniforms.d.value.set(0, 1 / X[0].height); pasa(borron, X[0]); e = X[0];
        }
      }
      fin.uniforms.t.value = t; pasa(pro ? pro.fP : fin, null);
    },
  };
}

// ------------------------------------------------------------------ texturas
export async function textura(url, r) {
  const x = await new THREE.TextureLoader().loadAsync(url); x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 16; x.userData = { w: x.image.width, h: x.image.height }; return x;
}
export function lienzo(w, h, fn) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h);
  const x = new THREE.CanvasTexture(c); x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 16; return x;
}
/** Pegatina: silueta PNG con filo blanco y un canto oscuro detrás (se ve recortada, no pegada encima). */
export async function silueta(url, alto = 2, filo = 9) {
  const im = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = url; });
  const k = Math.min(1, 1400 / Math.max(im.width, im.height)), m = filo * 2 + 6, w = Math.round(im.width * k) + m * 2, h = Math.round(im.height * k) + m * 2;
  const tinta = (col) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.drawImage(im, m, m, w - 2 * m, h - 2 * m); g.globalCompositeOperation = 'source-in'; g.fillStyle = col; g.fillRect(0, 0, w, h); return c; };
  const bl = tinta('#fff'), ne = tinta('#26101c');
  const corona = (g, s, r) => { for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2; g.drawImage(s, Math.cos(a) * r, Math.sin(a) * r); } };
  const fr = lienzo(w, h, g => { corona(g, bl, filo); g.drawImage(im, m, m, w - 2 * m, h - 2 * m); }), at = lienzo(w, h, g => corona(g, ne, filo));
  const an = alto * w / h, gr = new THREE.Group(), pl = new THREE.PlaneGeometry(an, alto);
  for (let i = 1; i <= 6; i++) { const z = new THREE.Mesh(pl, new THREE.MeshBasicMaterial({ map: at, transparent: true, alphaTest: .4 })); z.position.z = -.012 * i; gr.add(z); }
  const f = new THREE.Mesh(pl, new THREE.MeshBasicMaterial({ map: fr, transparent: true, alphaTest: .08 })); f.renderOrder = 3; gr.add(f);
  f.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: fr, alphaTest: .5 }); f.castShadow = true;
  gr.userData = { an, alto, cara: f }; return gr;
}

// ------------------------------------------------------------------ letreros (una capa 2D que se mide)
// Zona segura de Reels: arriba 190 px, abajo 1600 (ahí van el nombre, el texto y la música de Facebook), 48 a los lados y la columna
// de botones de la derecha (x > 940, y > 1010). Lo que se sale o se encima con otro letrero queda en `ui.fallos`.
export const SEG = { x0: 44, x1: 1036, y0: 185, y1: 1600, bx: 945, by: 1060 };
export const COL = { crema: '#fff8eb', oro: '#ffc93c', rojo: '#e8283c', verde: '#19a75b', azul: '#1f6fd6', rosa: '#e01e79', noche: '#141026', turq: '#12c9c0' };
export const TIT = '"Luckiest Guy"', TXT = '"Poppins","Segoe UI"';
export function letreros() {
  const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
  const ui = { c, g, cajas: [], fallos: [] };
  ui.limpia = () => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.clearRect(0, 0, W, H); ui.cajas = []; };
  const anota = (id, x, y, w, h, a, o = {}) => { if (a > .6) ui.cajas.push({ id, x0: x - w / 2, x1: x + w / 2, y0: y - h / 2, y1: y + h / 2, sobre: o.sobre, libre: o.libre }); };
  const bajo = (x, y, e, rot, a, fn) => { if (e <= .01 || a <= .01) return; g.save(); g.globalAlpha = cl(a); g.translate(x, y); g.rotate(rot * Math.PI / 180); g.scale(e, e); fn(); g.restore(); };
  const ajusta = (t, f, tam, max, peso = '') => { do { g.font = `${peso} ${tam}px ${f}`; if (g.measureText(t).width <= max) break; tam -= 2; } while (tam > 20); return tam; };
  ui.mide = (t, f, tam, peso = '') => { g.font = `${peso} ${tam}px ${f}`; return g.measureText(t).width; };
  /** Título: letra gorda con contorno y sombra dura; `col` = color; entra rebotando en ta y sale en tb */
  ui.titulo = (txt, y, t, ta, tb = 1e9, o = {}) => {
    const a = 1 - pr(t, tb - .18, .18), e = rebote(pr(t, ta, .34)); if (t < ta || a <= 0) return;
    const x = o.x ?? W / 2, tam = ajusta(txt, TIT, o.tam ?? 120, o.max ?? 940), w = g.measureText(txt).width;
    if (o.entra === 'letras') {   // cada letra cae y se asienta: contorno de todas primero, relleno después
      const b = tam * .17, L = [...txt], col = o.col ?? COL.crema, d = g.createLinearGradient(0, -tam * .45, 0, tam * .45); d.addColorStop(0, '#fff'); d.addColorStop(.45, col); d.addColorStop(1, col);
      const dibuja = f => { let q = -w / 2; L.forEach((c, i) => { g.font = `${tam}px ${TIT}`; const an = g.measureText(c).width, k = pr(t, ta + i * Math.min(.024, .2 / L.length), .2), v = rebote(k); if (k > 0) bajo(x, y, 1, o.rot ?? 0, a * cl(k * 4), () => { g.font = `${tam}px ${TIT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.translate(q + an / 2, -(1 - v) * tam * .9); g.rotate((1 - v) * (i % 2 ? .5 : -.5)); f(c, b, d); }); q += an; }); };
      dibuja((c, b) => { g.strokeStyle = '#1a0d1e'; g.lineWidth = b; g.strokeText(c, 0, tam * .1 + tam * .065); g.strokeText(c, 0, tam * .1); }); dibuja((c, b, d) => { g.fillStyle = d; g.fillText(c, 0, tam * .1); });
      anota(txt, x, y, w + 14, tam * .92, a * cl(pr(t, ta, .3)), o); return { w, tam };
    }
    bajo(x, y, e, o.rot ?? 0, a, () => {
      g.font = `${tam}px ${TIT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
      const b = tam * .17; g.strokeStyle = '#1a0d1e'; g.lineWidth = b; g.strokeText(txt, 0, tam * .1 + tam * .065); g.strokeText(txt, 0, tam * .1);
      const d = g.createLinearGradient(0, -tam * .45, 0, tam * .45); const col = o.col ?? COL.crema; d.addColorStop(0, '#fff'); d.addColorStop(.45, col); d.addColorStop(1, col); g.fillStyle = d; g.fillText(txt, 0, tam * .1);
    });
    anota(txt, x, y, w + 14, tam * .92, a * cl(e), o); return { w, tam };
  };
  /** Placa: cinta opaca de feria con el texto dentro (dato, lugar, aclaración) */
  ui.placa = (txt, y, t, ta, tb = 1e9, o = {}) => {
    const a = 1 - pr(t, tb - .18, .18); if (t < ta || a <= 0) return;
    const x = o.x ?? W / 2, tam = ajusta(txt, TXT, o.tam ?? 46, o.max ?? 860, '800'), w = g.measureText(txt).width + tam * 1.5, h = tam * 1.75, k = eo(pr(t, ta, .3));
    bajo(x, y, 1, o.rot ?? 0, a, () => {
      const ww = w * k; g.save(); g.beginPath(); g.rect(-ww / 2, -h, ww, h * 2); g.clip();
      g.fillStyle = 'rgba(10,4,16,.45)'; g.beginPath(); g.roundRect(-w / 2, -h / 2 + 9, w, h, 16); g.fill();
      g.fillStyle = o.fondo ?? COL.noche; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 16); g.fill();
      g.strokeStyle = o.filo ?? 'rgba(255,255,255,.85)'; g.lineWidth = 4; g.beginPath(); g.roundRect(-w / 2 + 7, -h / 2 + 7, w - 14, h - 14, 11); g.stroke();
      g.font = `800 ${tam}px ${TXT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = o.col ?? '#fff'; g.fillText(txt, 0, tam * .06); g.restore();
    });
    anota(txt, x, y, w, h, a * k, o); return { w, h };
  };
  /** Sello de goma: cae grande, golpea y deja tinta gastada */
  ui.sello = (txt, x, y, t, ta, tb = 1e9, o = {}) => {
    const a = 1 - pr(t, tb - .18, .18); if (t < ta || a <= 0) return;
    const tam = o.tam ?? 150, col = o.col ?? COL.rojo, k = eo(pr(t, ta, .16)), w = ui.mide(txt, TIT, tam) + tam * .8, h = tam * 1.45;
    bajo(x, y, 2.4 - 1.4 * k, o.rot ?? -10, a * cl(k * 2), () => {
      g.fillStyle = 'rgba(255,250,240,.96)'; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 22); g.fill();
      g.strokeStyle = col; g.lineWidth = tam * .09; g.beginPath(); g.roundRect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 14); g.stroke();
      g.font = `${tam}px ${TIT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = col; g.fillText(txt, 0, tam * .1);
      g.fillStyle = 'rgba(255,250,240,.85)'; for (let i = 0; i < 46; i++) { g.beginPath(); g.arc((azar(i + 3) - .5) * w, (azar(i + 91) - .5) * h, 1 + 4 * azar(i + 55), 0, 7); g.fill(); }
    });
    anota(txt, x, y, w * .96, h, a * k, o);
  };
  /** Círculo de plumón que se dibuja solo alrededor de algo (x, y en pantalla) */
  ui.circulo = (x, y, rx, ry, t, ta, tb = 1e9, o = {}) => {
    const a = 1 - pr(t, tb - .2, .2), k = eio(pr(t, ta, o.d ?? .45)); if (k <= 0 || a <= 0) return;
    for (const [an, co] of [[20, '#1a0d1e'], [11, o.col ?? COL.rojo]]) {
      g.save(); g.globalAlpha = a; g.strokeStyle = co; g.lineWidth = an; g.lineCap = 'round'; g.beginPath();
      for (let i = 0; i <= 70 * k; i++) { const u = i / 70, an2 = -2.2 + u * 6.9, r = 1 + .05 * Math.sin(u * 9) + u * .05; const px = x + Math.cos(an2) * rx * r, py = y + Math.sin(an2) * ry * r; i ? g.lineTo(px, py) : g.moveTo(px, py); }
      g.stroke(); g.restore();
    }
  };
  /** Comentario de Facebook (texto real o de ejemplo; el nombre lo decide el video) */
  ui.comentario = (nom, txt, y, t, ta, tb = 1e9, o = {}) => {
    const a = 1 - pr(t, tb - .2, .2), k = eo(pr(t, ta, .4)); if (t < ta || a <= 0) return;
    const x = (o.x ?? W / 2) + (1 - k) * (o.lado ?? 1) * 700, tam = 42; g.font = `500 ${tam}px ${TXT}`;
    const lin = []; let l = ''; for (const p of txt.split(' ')) { if (g.measureText(l + ' ' + p).width > 620 && l) { lin.push(l); l = p; } else l = l ? l + ' ' + p : p; } lin.push(l);
    const w = 830, h = 96 + lin.length * 52;
    bajo(x, y, 1, o.rot ?? 0, a, () => {
      g.fillStyle = 'rgba(10,4,16,.4)'; g.beginPath(); g.roundRect(-w / 2 + 6, -h / 2 + 12, w, h, 38); g.fill();
      g.fillStyle = '#fff'; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 38); g.fill();
      g.fillStyle = o.color ?? COL.rosa; g.beginPath(); g.arc(-w / 2 + 74, 0, 44, 0, 7); g.fill();
      g.fillStyle = '#fff'; g.font = `800 46px ${TXT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(nom[0], -w / 2 + 74, 4);
      g.textAlign = 'left'; g.fillStyle = '#1c1e21'; g.font = `800 36px ${TXT}`; g.fillText(nom, -w / 2 + 142, -h / 2 + 46); g.font = `500 ${tam}px ${TXT}`; lin.forEach((s, i) => g.fillText(s, -w / 2 + 142, -h / 2 + 98 + i * 52));
    });
    anota(txt, x, y, w, h, a * k, o);
  };
  /** Fuente del dato: legible, en dos renglones si hace falta y encima del texto de Facebook */
  ui.fuente = (txt, t, ta, tb) => {
    const a = entre(t, ta, tb, .25); if (a <= 0) return; const tam = 27, max = 800; g.font = `600 ${tam}px ${TXT}`;
    const lin = []; let l = ''; for (const p of txt.split(' ')) { if (g.measureText(l + ' ' + p).width > max && l) { lin.push(l); l = p; } else l = l ? l + ' ' + p : p; } lin.push(l);
    const w = Math.max(...lin.map(s => g.measureText(s).width)) + 44, h = lin.length * 36 + 22, y = 1588 - h / 2, x = 470;
    g.save(); g.globalAlpha = a; g.fillStyle = 'rgba(16,8,24,.82)'; g.beginPath(); g.roundRect(x - w / 2, y - h / 2, w, h, 14); g.fill(); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; lin.forEach((s, i) => g.fillText(s, x, y - h / 2 + 30 + i * 36)); g.restore();
    anota('fuente: ' + txt.slice(0, 30), x, y, w, h, a);
  };
  /** Candado: lo que se encima o cae fuera de la zona segura en este cuadro */
  ui.revisa = t => {
    const f = [], C = ui.cajas;
    for (const b of C) {
      if (!b.libre && (b.x0 < SEG.x0 - 6 || b.x1 > SEG.x1 + 6 || b.y0 < SEG.y0 - 6 || b.y1 > SEG.y1 + 6)) f.push(`${t.toFixed(2)} s · «${b.id}» fuera de la zona segura`);
      if (!b.libre && b.x1 > SEG.bx + 60 && b.y1 > SEG.by) f.push(`${t.toFixed(2)} s · «${b.id}» bajo los botones de la derecha`);
    }
    for (let i = 0; i < C.length; i++) for (let j = i + 1; j < C.length; j++) {
      const a = C[i], b = C[j]; if (a.sobre || b.sobre) continue;
      const x = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0), y = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0);
      if (x > 8 && y > 8) f.push(`${t.toFixed(2)} s · «${a.id}» encima de «${b.id}»`);
    }
    // candados de la 3.ª jornada (solo si el reel declara `ui.cam` y `ui.vigila`): letrero que tapa un rótulo o una cara del mundo 3D, y plano sin nada que ver
    if (ui.cam && ui.vig.length) {
      let hay = 0; ui.cam.updateMatrixWorld();
      for (const { id, o, tema, tapa } of ui.vig) {
        let vis = true; for (let p = o; p; p = p.parent) if (!p.visible || p.scale.x < .3) vis = false; if (!vis) continue; o.updateWorldMatrix(true, true); const B = new THREE.Box3().setFromObject(o); if (B.isEmpty()) continue;
        let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, det = false; for (let i = 0; i < 8; i++) { const p = new THREE.Vector3(i & 1 ? B.max.x : B.min.x, i & 2 ? B.max.y : B.min.y, i & 4 ? B.max.z : B.min.z).project(ui.cam); if (p.z > 1) det = true; const X = (p.x + 1) / 2 * W, Y = (1 - p.y) / 2 * H; x0 = Math.min(x0, X); x1 = Math.max(x1, X); y0 = Math.min(y0, Y); y1 = Math.max(y1, Y); } if (det) continue;
        const en = Math.max(0, Math.min(W, x1) - Math.max(0, x0)) * Math.max(0, Math.min(H, y1) - Math.max(0, y0)); if (tema) hay += en / (W * H);
        if (tapa !== false && en > .5 * (x1 - x0) * (y1 - y0)) for (const b of C) { const x = Math.min(x1, b.x1) - Math.max(x0, b.x0), y = Math.min(y1, b.y1) - Math.max(y0, b.y0); if (x > 0 && y > 0 && x * y > .14 * Math.min((x1 - x0) * (y1 - y0), 4 * (b.x1 - b.x0) * (b.y1 - b.y0))) f.push(`${t.toFixed(2)} s · letrero «${b.id}» tapa «${id}»`); }
      }
      if (ui.vig.some(q => q.tema)) { if (hay > .035 || t < ui.ultT) ui.vac = t; ui.ultT = t; if (t - ui.vac > .55) f.push(`${t.toFixed(2)} s · plano vacío: nada del tema en cuadro`); }
    }
    return f;
  };
  /** declara un objeto 3D que NO se puede tapar (rótulo, cara) y/o que cuenta como tema del plano. o = {tema, tapa:false} */
  ui.vig = []; ui.vac = 0; ui.ultT = 0; ui.vigila = (id, o, q = {}) => { ui.vig.push({ id, o, ...q }); return o; };
  return ui;
}

/** punto 3D → píxel de pantalla */
export function aPantalla(v, cam) { cam.updateMatrixWorld(); const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z < 1]; }
