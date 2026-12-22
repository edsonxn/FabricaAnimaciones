// KIT ATLAS 3D · CAPAS PRO [Tlacuache 21-dic-2026]. Módulo opcional: E.modulos = ['/nucleo/atlas3d/capas_pro.js'].
// Nada de esto toca una toma que no lo pida. Documentación: docs/atlas3d_capas.md §13 · ejemplo: videos/_kit_pro/tomas.py
//   pro         el «revelado» de la toma: lente de cine (enfoque óptico, movimiento, bordes y sombras suaves por acumulación),
//               niebla con luz de verdad (rayos entre los árboles, halo de faroles), frente que avanza (día → noche con muro
//               de sombra), viento en todo lo plantado, bloom en varias escalas y color de película
//   suelo_vivo  el papel se vuelve tierra (hojarasca, camino del juego) alrededor de un lugar
//   farol       luz que se enciende sola cuando le llega el frente (o en t0) y alumbra también la niebla
export function registrar(api) {
  const { THREE, MAPA, claves, rnd, suave, clamp, P, suelo, actualizables, anclasDef } = api;
  const V2 = (x = 0, y = 0) => new THREE.Vector2(x, y), V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
  const col = (h, k = 1) => { const c = new THREE.Color(h); return V3(c.r * k, c.g * k, c.b * k); };

  // ---------------------------------------------------------------- uniformes compartidos por todos los materiales
  const U = {
    uPT: { value: 0 }, uPF: { value: new THREE.Vector4(-1, 0, -1e4, 6) }, uPFr: { value: 5 },
    uPSol: { value: V3(1, 1, 1) }, uPCielo: { value: V3(1, 1, 1) }, uPNube: { value: 0 },
    uPV: { value: new THREE.Vector4(.8, .6, 0, 1) }, uPBrota: { value: 0 }, uPVent: { value: V3(0, 0, 0) },
  };
  const COMUN = `
    uniform float uPT, uPFr, uPNube, uPBrota; uniform vec4 uPF, uPV; uniform vec3 uPSol, uPCielo, uPVent;
    float pH(vec2 p) { p = fract(p * vec2(.1031, .1030)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y) * p.x * 1.7 + p.y); }
    float pN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
      return mix(mix(pH(i), pH(i + vec2(1, 0)), f.x), mix(pH(i + vec2(0, 1)), pH(i + vec2(1, 1)), f.x), f.y); }
    float pFb(vec2 p) { return pN(p) * .55 + pN(p * 2.13 + 7.7) * .29 + pN(p * 4.41 + 3.1) * .16; }
    float pDist(vec2 w) { return uPF.z - dot(w, uPF.xy) + (pFb(w * .13 + uPT * .10) - .5) * 2. * uPFr; }   // > 0 = ya pasó el frente
    float pFrente(vec2 w) { return smoothstep(0., uPF.w, pDist(w)); }`;
  const frenteEn = (x, z) => U.uPF.value.z - (x * U.uPF.value.x + z * U.uPF.value.y);      // en JS, sin el ruido del borde

  // ---------------------------------------------------------------- viento + brote + luz del frente en los materiales del motor
  const MUEVE = `
    vec4 pMueve(vec4 p) {
      vec3 b = instanceMatrix[3].xyz; vec3 d = p.xyz - b;
      if (uPBrota > .5) { float s = clamp(pDist(b.xz) / (uPF.w * 1.5) - .25 - .35 * pH(b.xz * 3.1), 0., 1.);
        d *= max(s * s * (3. - 2. * s) * (1. + .22 * sin(s * 3.14159)), .0005); }
      float h = max(d.y, 0.), fase = dot(b.xz, uPV.xy) * .55 + pH(b.xz) * 1.6, t = uPT * uPV.w;
      float raf = .45 + .55 * sin(t * .9 - fase) + .22 * sin(t * 2.3 - fase * 1.7);              // racha que recorre el bosque
      float hoja = sin(t * 6.1 + d.x * 5. + d.z * 4. + fase * 3.) * .10;
      float q = uPV.z * h * h / (h + .8);
      d.xz += uPV.xy * q * raf + vec2(-uPV.y, uPV.x) * q * hoja; d.y -= q * abs(raf) * .10;
      return vec4(b + d, 1.);
    }`;
  const conViento = s => s.replace('#include <common>', '#include <common>\n' + COMUN + '\n#ifdef USE_INSTANCING\n' + MUEVE + '\n#endif')
    .replace('#include <project_vertex>', THREE.ShaderChunk.project_vertex.replace('mvPosition = instanceMatrix * mvPosition;', 'mvPosition = pMueve(instanceMatrix * mvPosition);'))
    .replace('#include <worldpos_vertex>', THREE.ShaderChunk.worldpos_vertex.replace('worldPosition = instanceMatrix * worldPosition;', 'worldPosition = pMueve(instanceMatrix * worldPosition);'));
  const LUCES = THREE.ShaderChunk.lights_fragment_begin
    .replace('IncidentLight directLight;', `IncidentLight directLight;
      vec3 pW = transpose(mat3(viewMatrix)) * (-vViewPosition) + cameraPosition; float pK = pFrente(pW.xz);
      float pNb = 1. - uPNube * smoothstep(.46, .68, pFb(pW.xz * .045 + uPT * vec2(.030, .012)));
      vec3 pSol = mix(vec3(1.), uPSol, pK) * pNb, pCie = mix(vec3(1.), uPCielo, pK) * mix(1., pNb, .35);`)
    .replace('getDirectionalLightInfo( directionalLight, directLight );', 'getDirectionalLightInfo( directionalLight, directLight ); directLight.color *= pSol;')
    .replace('irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );', 'irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal ) * pCie;');
  const vistos = new WeakSet();
  function vestir(m, ventana) {
    if (!m || vistos.has(m) || !(m.isMeshLambertMaterial || m.isMeshStandardMaterial || m.isMeshPhongMaterial)) return;
    vistos.add(m);
    const antes = m.onBeforeCompile, llave = m.customProgramCacheKey.call(m);
    m.onBeforeCompile = function (sh, r) {
      antes.call(m, sh, r); Object.assign(sh.uniforms, U); sh.vertexShader = conViento(sh.vertexShader);
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + COMUN).replace('#include <lights_fragment_begin>', LUCES);
      if (ventana) sh.fragmentShader = sh.fragmentShader.replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
        { float l = dot(diffuseColor.rgb, vec3(.3, .59, .11)); totalEmissiveRadiance += uPVent * smoothstep(.015, .16, l) * pFrente((transpose(mat3(viewMatrix)) * (-vViewPosition) + cameraPosition).xz); }`);
      // follaje (recortado por alfa): sin brillo especular; una hoja vista de canto con la luna detrás salía como un papel blanco
      if (m.alphaTest > 0) sh.fragmentShader = sh.fragmentShader.replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
        reflectedLight.directSpecular *= 0.; reflectedLight.indirectSpecular *= 0.;`);
    };
    m.customProgramCacheKey = () => llave + '|pro' + (ventana ? 'V' : '') + (m.alphaTest > 0 ? 'H' : ''); m.needsUpdate = true;
  }
  function vestirEscena(ventanas) {
    const re = ventanas ? new RegExp(ventanas, 'i') : null;
    api.scene.traverse(o => {
      if (!o.isMesh) return;
      for (const m of Array.isArray(o.material) ? o.material : [o.material]) vestir(m, !!(re && re.test((m.name || '') + ' ' + ((m.map && m.map.name) || ''))));
      if (o.isInstancedMesh && !o.userData.pro) {
        o.userData.pro = true;
        const d = o.customDepthMaterial || (o.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }));
        d.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = conViento(sh.vertexShader); };
        d.customProgramCacheKey = () => 'pro-prof'; d.needsUpdate = true;
      }
    });
  }

  // ---------------------------------------------------------------- faroles
  const MAXF = 10, faroles = [];
  function capaFarol(c) {
    const luz = new THREE.PointLight(c.color || '#ffb45e', 0, c.dist ?? 7, c.decae ?? 1.7); api.scene.add(luz);
    const f = { c, luz, k: 0, pos: V3(), col: col(c.color || '#ffb45e') }; faroles.push(f);
    const sem = c.semilla ?? faroles.length * 1.7;
    if (c.ancla) anclasDef[c.ancla] = () => f.pos.clone();
    actualizables.push(t => {
      luz.position.copy(P(c.u, c.v, claves(c.dy, t, 1.2)));
      f.pos.copy(c.haloEn ? P(c.haloEn[0], c.haloEn[1], c.haloEn[2] ?? claves(c.dy, t, 1.2)) : luz.position);      // el foco que se ve (el vidrio), aparte de donde alumbra
      const avance = c.t0 !== undefined ? (t - c.t0) / .5 : (frenteEn(luz.position.x, luz.position.z) - (c.retraso ?? 2)) / 5;
      const enc = clamp(avance), chispa = enc > 0 && enc < 1 ? .55 + .45 * Math.sin(t * 47 + sem) : 1;
      f.k = enc * chispa * claves(c.op, t, 1) * (1 + (c.parpadeo ?? .07) * (Math.sin(t * 9.1 + sem) * .6 + Math.sin(t * 21.7 + sem * 2) * .4));
      luz.intensity = (c.int ?? 9) * f.k;
    });
  }

  // ---------------------------------------------------------------- suelo vivo
  const MAXS = 24;
  async function capaSueloVivo(c) {
    const R = c.radio || 14, n = c.segs || 150, c0 = P(c.u, c.v), geo = new THREE.PlaneGeometry(R * 2, R * 2, n, n); geo.rotateX(-Math.PI / 2);
    const pos = geo.attributes.position, uv = [];
    for (let i = 0; i < pos.count; i++) { pos.setX(i, pos.getX(i) + c0.x); pos.setZ(i, pos.getZ(i) + c0.z); uv.push([pos.getX(i) / MAPA + .5, pos.getZ(i) / api.D + .5]); }
    const tex = await new THREE.TextureLoader().loadAsync(c.tierra); tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
    const segs = []; for (const ca of c.caminos || []) for (let i = 0; i < ca.length - 1; i++) { const a = P(...ca[i]), b = P(...ca[i + 1]); segs.push(new THREE.Vector4(a.x, a.z, b.x, b.z)); }
    if (segs.length > MAXS) throw new Error('suelo_vivo: máximo ' + MAXS + ' tramos de camino'); const nS = segs.length; while (segs.length < MAXS) segs.push(new THREE.Vector4(1e4, 1e4, 1e4, 1e4));
    const mat = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, transparent: true, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
    const u = { tTierra: { value: tex }, uSeg: { value: segs }, uAn: { value: c.anchoCamino ?? .75 }, uCen: { value: V3(c0.x, c0.z, R) }, uOp: { value: 1 },
                uH1: { value: col(c.hoja || '#3a3a20') }, uH2: { value: col(c.hoja2 || '#5d4a26') }, uEsc: { value: c.escala ?? 1 }, uFrK: { value: c.conFrente === false ? 0 : 1 } };
    mat.onBeforeCompile = sh => {
      Object.assign(sh.uniforms, u);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vSu;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvSu = position;');
      // COMUN (pN, pFb, pFrente) lo añade `vestir` a este mismo punto: aquí solo se declara lo propio
      sh.fragmentShader = sh.fragmentShader.replace('#include <map_pars_fragment>', `#include <map_pars_fragment>
        varying vec3 vSu; uniform sampler2D tTierra; uniform vec4 uSeg[${MAXS}]; uniform float uAn, uOp, uEsc, uFrK; uniform vec3 uCen, uH1, uH2;
        float sCam(vec2 p) { float d = 1e3; for (int i = 0; i < ${Math.max(nS, 1)}; i++) { vec2 a = uSeg[i].xy, b = uSeg[i].zw - a, q = p - a; d = min(d, length(q - b * clamp(dot(q, b) / max(dot(b, b), 1e-5), 0., 1.))); } return d; }
        float sAlt(vec2 p) { return pFb(p * 3.1 * uEsc) * .6 + pN(p * 13. * uEsc) * .28 + pN(p * 29. * uEsc) * .16; }`)
        .replace('#include <map_fragment>', `
        vec2 sp = vSu.xz; float sD = sCam(sp) + (pFb(sp * 1.1) - .5) * .7, sC = 1. - smoothstep(uAn * .62, uAn * 1.25, sD);
        vec3 tie = mix(texture2D(tTierra, sp * .37 * uEsc).rgb, texture2D(tTierra, sp.yx * .121 * uEsc + .3).rgb, .45);
        float hA = sAlt(sp), hj = smoothstep(.35, .75, pFb(sp * 5.3 * uEsc + 9.));
        vec3 hoj = mix(uH1, uH2, hj) * (.35 + 1.15 * hA) * mix(.75, 1.25, pFb(sp * .5));
        float hu = smoothstep(.16, .02, abs(abs(sD) - uAn * .34));                               // rodadas del camino
        diffuseColor.rgb = mix(hoj, tie * vec3(1.25, 1.12, .95) * (.75 + .5 * hA) * (1. - .28 * hu), sC);
        float sR = length(sp - uCen.xy) / uCen.z + (pFb(sp * .33) - .5) * .5;
        diffuseColor.a = uOp * (1. - smoothstep(.62, .92, sR)) * mix(1., smoothstep(.35, 1., pFrente(sp)), uFrK);
        if (diffuseColor.a < .004) discard;`)
        .replace('#include <normal_fragment_maps>', `
        { vec3 dpx = dFdx(-vViewPosition), dpy = dFdy(-vViewPosition); float hh = sAlt(vSu.xz) * .10; float hx = dFdx(hh), hy = dFdy(hh);
          vec3 r1 = cross(dpy, normal), r2 = cross(normal, dpx); float dt = dot(dpx, r1);
          normal = normalize(abs(dt) * normal - sign(dt) * (hx * r1 + hy * r2)); }`);
    };
    const m = new THREE.Mesh(geo, mat); m.receiveShadow = true; m.renderOrder = 1; m.frustumCulled = false; api.scene.add(m);
    let ult = '';
    actualizables.push(t => {
      u.uOp.value = claves(c.op, t, 1); m.visible = u.uOp.value > .003;
      const s = [0, 1, 2, 3].map(i => suelo(uv[(i * 7919 + 311) % uv.length][0], uv[(i * 7919 + 311) % uv.length][1]).toFixed(4)).join();
      if (m.visible && s !== ult) { ult = s; for (let i = 0; i < pos.count; i++) pos.setY(i, suelo(uv[i][0], uv[i][1]) + .03); pos.needsUpdate = true; geo.computeVertexNormals(); }
    });
  }

  // ---------------------------------------------------------------- el revelado
  const VS = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';
  const cam2 = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  function pase(fs, uniforms, extra = {}) {
    const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ uniforms, vertexShader: VS, fragmentShader: fs, depthTest: false, depthWrite: false, ...extra }));
    q.frustumCulled = false; const s = new THREE.Scene(); s.add(q);
    return { u: uniforms, a(rt) { api.renderer.setRenderTarget(rt); api.renderer.render(s, cam2); } };
  }
  function capaPro(c) {
    const E = api.E, F = c.frente || {}, N = c.niebla || {}, L = c.lente || {}, K = c.color || {}, B = c.bloom || {}, Vi = c.viento || {};
    const f0 = F.desde || [1, .5], f1 = F.hasta || [0, .5], a = P(...f0), b = P(...f1), dir = V2(b.x - a.x, b.z - a.z), largo = dir.length() || 1; dir.normalize();
    const p0 = a.x * dir.x + a.z * dir.y; U.uPF.value.set(dir.x, dir.y, -1e4, F.ancho ?? 6); U.uPFr.value = F.ruido ?? 5;
    if (c.frente) { U.uPSol.value.copy(col(F.sol || '#6f8fd8', F.solK ?? .16)); U.uPCielo.value.copy(col(F.cielo || '#5f7fc0', F.cieloK ?? .30)); }
    U.uPBrota.value = c.brota ? 1 : 0; U.uPVent.value.copy(col(c.ventanaColor || '#ff9c3a', c.ventanaK ?? 1.6));
    const vd = V2(...(Vi.dir || [.9, .35])).normalize();
    actualizables.push(t => {
      U.uPT.value = t; U.uPNube.value = claves(c.sombraNubes, t, 0); U.uPV.value.set(vd.x, vd.y, claves(Vi.fuerza, t, 0), Vi.vel ?? 1);
      U.uPF.value.z = c.frente ? p0 + claves(F.avance, t, 0) * largo : -1e4;
    });
    let rt = null, ps = null;
    function preparar() {
      const { W, H } = api, hf = { type: THREE.HalfFloatType, depthBuffer: false };
      rt = { esc: new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType }), sum: new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType, depthBuffer: false }), mips: [], sub: [] };
      rt.esc.depthTexture = new THREE.DepthTexture(W, H); rt.esc.depthTexture.type = THREE.FloatType;
      for (let i = 1; i <= 6; i++) { const w = Math.max(2, W >> i), h = Math.max(2, H >> i); rt.mips.push(new THREE.WebGLRenderTarget(w, h, hf)); rt.sub.push(new THREE.WebGLRenderTarget(w, h, hf)); }
      const luz = {
        tC: { value: null }, tZ: { value: null }, tS: { value: null }, uSM: { value: new THREE.Matrix4() }, uIP: { value: new THREE.Matrix4() }, uCW: { value: new THREE.Matrix4() }, uPM: { value: new THREE.Matrix4() },
        uCam: { value: V3() }, uSolD: { value: V3() }, uJ: { value: 0 }, uK: { value: 1 }, uRes: { value: V2(W, H) }, uFar: { value: 1 }, uNear: { value: .1 },
        uDen: { value: 0 }, uBase: { value: N.base ?? 0 }, uAlt: { value: N.alto ?? 2 }, uMax: { value: N.max ?? 90 }, uDia: { value: N.dia ?? .25 }, uGr: { value: N.grumos ?? .8 },
        uND: { value: col(N.color || '#d9cdb4') }, uNN: { value: col(N.colorNoche || '#33456b') }, uRay: { value: col(N.rayo || '#ffe6bd') }, uRayN: { value: col(N.rayoNoche || '#8fb0ff') },
        uRK: { value: 1 }, uG: { value: N.g ?? .62 }, uMuro: { value: V3(F.muro ?? 0, F.muroAlto ?? 4, F.muroAncho ?? 4) }, uMuroC: { value: col(F.muroColor || '#0c0a18') },
        uFP: { value: Array.from({ length: MAXF }, () => V3(0, -1e4, 0)) }, uFC: { value: Array.from({ length: MAXF }, () => V3()) }, uAO: { value: c.ao ?? .6 }, uFA: { value: N.alcanceFarol ?? 3 }, uHz: { value: 0 }, uAOr: { value: c.aoRadio ?? .7 }, ...U };
      ps = {
        luz: pase(`varying vec2 vUv; uniform sampler2D tC, tZ, tS; uniform mat4 uSM, uIP, uCW, uPM; uniform vec3 uCam, uSolD, uND, uNN, uRay, uRayN, uMuro, uMuroC; uniform vec2 uRes;
          uniform float uJ, uK, uDen, uBase, uAlt, uMax, uDia, uGr, uRK, uG, uFar, uNear, uAO, uAOr, uFA, uHz; uniform vec3 uFP[${MAXF}], uFC[${MAXF}];
          ${COMUN}
          #include <packing>
          float sombra(vec3 p) { vec4 q = uSM * vec4(p, 1.); vec3 s = q.xyz / q.w; if (any(lessThan(s.xy, vec2(.002))) || any(greaterThan(s.xy, vec2(.998))) || s.z > 1.) return 1.;
            return step(s.z - .0012, unpackRGBAToDepth(texture2D(tS, s.xy))); }
          vec3 vista(vec2 uv, float z) { vec4 q = uIP * vec4(uv * 2. - 1., z * 2. - 1., 1.); return q.xyz / q.w; }
          vec3 pv(vec2 uv) { return vista(uv, texture2D(tZ, uv).x); }
          void main() {
            vec3 c = texture2D(tC, vUv).rgb; if (any(isnan(c)) || any(isinf(c))) c = vec3(0.); c = clamp(c, 0., 40.);
            float z = texture2D(tZ, vUv).x; bool cielo = z > .99999; vec3 v = vista(vUv, z), w = (uCW * vec4(v, 1.)).xyz;
            float ign = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715))) + uJ);
            if (uAO > 0. && !cielo) {                                   // rincones: 8 toques por muestra, giran en cada una
              vec2 px = 1. / uRes; vec3 r1 = pv(vUv + vec2(px.x, 0.)) - v, r0 = v - pv(vUv - vec2(px.x, 0.)), u1 = pv(vUv + vec2(0., px.y)) - v, u0 = v - pv(vUv - vec2(0., px.y));
              vec3 nn = normalize(cross(abs(r1.z) < abs(r0.z) ? r1 : r0, abs(u1.z) < abs(u0.z) ? u1 : u0));
              float rp = clamp(uAOr * uPM[1][1] * .5 * uRes.y / max(-v.z, .1), 3., 110.), o = 0.;
              for (int i = 0; i < 8; i++) { float an = (float(i) + ign) * 2.39996 + uJ * 6.283, r = (float(i) + ign) / 8.; vec3 d = pv(vUv + vec2(cos(an), sin(an)) * r * rp * px) - v; float l = length(d);
                o += max(dot(nn, d / max(l, 1e-4)) - .10, 0.) * (1. - smoothstep(uAOr * .6, uAOr * 1.7, l)); }
              c *= 1. - uAO * clamp(o / 8. * 2.1, 0., 1.);
            }
            vec3 rd = w - uCam; float dist = length(rd); rd /= dist; float distR = dist; if (cielo) dist = uMax; dist = min(dist, uMax);
            // solo se recorre la capa donde hay niebla (de su techo al suelo)
            // bruma de horizonte: el suelo lejano y el cielo bajo se funden en el mismo tono (sin raya donde acaba el mundo)
            float kC = pFrente(uCam.xz), hz = uHz * (cielo ? exp(-max(rd.y, 0.) * 11.) : smoothstep(uMax * .45, uMax * 1.1, distR));
            c = mix(c, mix(uND + uRay * uRK * .2, uNN * 1.6 + uRayN * uRK * .22, kC), clamp(hz, 0., 1.) * clamp(uDen * 40., 0., 1.));
            float techo = uBase + max(uAlt * 4.5, uMuro.x > 0. ? uMuro.y * 2.4 : 0.), t0 = 0., t1 = dist;
            if (abs(rd.y) > 1e-4) { float tt = (techo - uCam.y) / rd.y; if (uCam.y > techo) t0 = rd.y < 0. ? max(tt, 0.) : dist; else if (rd.y > 0.) t1 = min(t1, tt); }
            vec3 sc = vec3(0.); float T = 1.;
            float mu = dot(rd, uSolD), fase = mix(.35, (1. - uG * uG) / pow(max(1. + uG * uG - 2. * uG * mu, 1e-3), 1.5) * .5, .8);
            if (t1 > t0 && (uDen > 0. || uMuro.x > 0.)) {
              const int NP = 14;
              for (int i = 0; i < NP; i++) {
                float a = (float(i) + ign) / float(NP), b = a * a * .6 + a * .4, s = t0 + (t1 - t0) * b, ds = (t1 - t0) * (1.2 * a + .4) / float(NP);
                vec3 p = uCam + rd * s; float fd = pDist(p.xz), k = smoothstep(0., uPF.w, fd), y = max(p.y - uBase, 0.);
                float gr = pFb(p.xz * .30 + vec2(uPT * .22, y * .5 - uPT * .05));
                float d = uDen * exp(-y / uAlt) * mix(uDia, 1., k) * mix(1., gr * 2., uGr);
                float mr = uMuro.x * exp(-pow((fd - uMuro.z * .35) / uMuro.z, 2.)) * exp(-pow(y / (uMuro.y * (.35 + 1.1 * pFb(p.xz * .22 - uPT * .3))), 2.)) * smoothstep(.25, .7, gr + .15);
                float dt = d + mr; if (dt < 1e-5) continue;
                float vis = sombra(p); vec3 l = mix(uND, uNN, k) + mix(uRay, uRayN, k) * vis * fase * uRK; l = mix(l, uMuroC + uNN * .10 * vis, mr / dt);
                float tr = exp(-dt * ds); sc += T * (1. - tr) * l; T *= tr;
              }
            }
            // halo de cada farol en la niebla: integral exacta de una luz puntual a lo largo del rayo, cortada por lo que la tapa
            for (int i = 0; i < ${MAXF}; i++) { if (uFC[i].x + uFC[i].y <= 0.) continue; vec3 q = uCam - uFP[i]; float bb = dot(rd, q), cc = dot(q, q), s = 1. / sqrt(max(cc - bb * bb, 0.) + .02);      // núcleo suave: con un tope duro salía un disco recortado
              float g = s * (atan((dist + bb) * s) - atan(bb * s)); sc += uFC[i] * g * exp(-max(cc - bb * bb, 0.) / (uFA * uFA)); }
            gl_FragColor = vec4((c * T + sc) * uK, uK);
          }`, luz, { transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation }),
        baja: pase(`varying vec2 vUv; uniform sampler2D tC; uniform vec2 uPx; uniform float uUm;
          vec3 s(vec2 o) { vec3 c = max(texture2D(tC, vUv + o * uPx).rgb, 0.); float l = max(c.r, max(c.g, c.b)); return uUm > 0. ? c * smoothstep(uUm * .55, uUm * 1.6, l) / (1. + l * .12) : c; }
          void main() { gl_FragColor = vec4(s(vec2(0.)) * .25 + (s(vec2(1, 1)) + s(vec2(-1, 1)) + s(vec2(1, -1)) + s(vec2(-1, -1))) * .125 + (s(vec2(2, 0)) + s(vec2(-2, 0)) + s(vec2(0, 2)) + s(vec2(0, -2))) * .0625, 1.); }`,
          { tC: { value: null }, uPx: { value: V2() }, uUm: { value: 0 } }),
        sube: pase(`varying vec2 vUv; uniform sampler2D tC, tB; uniform vec2 uPx; uniform float uR;
          vec3 s(vec2 o) { return texture2D(tB, vUv + o * uPx).rgb; }
          void main() { vec3 b = s(vec2(0.)) * .25 + (s(vec2(1, 0)) + s(vec2(-1, 0)) + s(vec2(0, 1)) + s(vec2(0, -1))) * .125 + (s(vec2(1, 1)) + s(vec2(-1, 1)) + s(vec2(1, -1)) + s(vec2(-1, -1))) * .0625;
            gl_FragColor = vec4(texture2D(tC, vUv).rgb + b * uR, 1.); }`, { tC: { value: null }, tB: { value: null }, uPx: { value: V2() }, uR: { value: .85 } }),
        fin: pase(`varying vec2 vUv; uniform sampler2D tC, tB; uniform float uBl, uEx, uSat, uCon, uVin, uGrn, uT, uAsp, uFun; uniform vec3 uSom, uLuz;
          float h(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233)) + uT * 7.13) * 43758.5453); }
          void main() {
            vec3 c = texture2D(tC, vUv).rgb + texture2D(tB, vUv).rgb * uBl; c *= uEx;
            float l = dot(c, vec3(.2126, .7152, .0722)); c = max(mix(vec3(l), c, uSat), 0.); c = pow(max(c, 1e-5) / .18, vec3(uCon)) * .18;
            l = dot(c, vec3(.2126, .7152, .0722)); c *= mix(uSom, vec3(1.), smoothstep(0., .22, l)) * mix(vec3(1.), uLuz, smoothstep(.25, .9, l));
            // hombro de película: medios intactos (el pergamino conserva su color), las luces fuertes ruedan hacia el blanco sin quemarse
            float m = max(c.r, max(c.g, c.b)); if (m > .6) { float e = .6 + .4 * (1. - exp(-(m - .6) / .52)); c = mix(c * (e / m), vec3(e), clamp((m - .9) * .16, 0., .55)); }
            vec2 q = (vUv - .5) * vec2(uAsp, 1.); c *= mix(1. - uVin, 1., smoothstep(1.05, .35, length(q))); c *= uFun;
            c += (h(gl_FragCoord.xy) + h(gl_FragCoord.xy + 17.) - 1.) * uGrn * (.25 + sqrt(max(l, 0.)));
            gl_FragColor = vec4(max(c, 0.), 1.);
            #include <colorspace_fragment>
          }`, { tC: { value: null }, tB: { value: null }, uBl: { value: 0 }, uEx: { value: 1 }, uSat: { value: 1 }, uCon: { value: 1 }, uVin: { value: 0 }, uGrn: { value: 0 }, uT: { value: 0 }, uAsp: { value: W / H }, uFun: { value: 1 },
                uSom: { value: col(K.sombras || '#ffffff') }, uLuz: { value: col(K.luces || '#ffffff') } }),
      };
      vestirEscena(c.ventanas);
    }
    const M4 = new THREE.Matrix4(), e1 = V3(), e2 = V3(), e3 = V3();
    E._renderPropio = t => {
      if (!rt) { api.escenaEn(t); preparar(); }
      const { renderer: r, camera: cam, sol, W, H } = api, n = Math.max(1, Math.round(c.muestras || 24)), u = ps.luz.u;
      const ap = claves(L.obturador, t, .5) / (E.fps || 30), S0 = V3(...(E.sol || [-40, 70, -30])), S1 = V3(0, 1, 0).cross(S0).normalize(), S2 = S0.clone().cross(S1).normalize(), sol0 = E.sol;
      // `sol`: [[t, [x, y, z]], …] = el sol camina (y se vuelve luna); sin él, el E.sol fijo de siempre
      if (c.sol) S0.set(...[0, 1, 2].map(j => claves(c.sol.map(([tt, w]) => [tt, w[j]]), t, 0))), S1.set(0, 1, 0).cross(S0).normalize(), S2.copy(S0).cross(S1).normalize();
      const rs = (L.sol ?? .012) * S0.length();
      const ac = r.autoClear, cc = new THREE.Color(), ca = r.getClearAlpha(); r.getClearColor(cc);
      r.setRenderTarget(rt.sum); r.setClearColor(0, 0); r.clear(); r.setClearColor(cc, ca);
      for (let i = 0; i < n; i++) {
        const an = i * 2.39996, ra = Math.sqrt((i + .5) / n), as = i * 3.8832 + 1, h = (b, k) => { let f = 1, x = 0; while (k > 0) { f /= b; x += f * (k % b); k = Math.floor(k / b); } return x; };
        E.sol = S0.clone().addScaledVector(S1, Math.cos(as) * ra * rs).addScaledVector(S2, Math.sin(as) * ra * rs).toArray();
        api.escenaEn(t + (h(2, i + 1) - .5) * ap); cam.updateMatrixWorld(); api.ajustarSol();
        // lente: la cámara se corre dentro del diafragma y la proyección se inclina para que el plano enfocado no se mueva
        const foc = claves(L.foco, t, 1) * api.distFoco, pe = cam.projectionMatrix.elements;
        const ab = claves(L.apertura, t, 0) / 1080 * 2 * foc / pe[5];                         // apertura = radio en px (a 1080p) del desenfoque del infinito
        const dx = Math.cos(an) * ra * ab, dy = Math.sin(an) * ra * ab;
        e1.setFromMatrixColumn(cam.matrixWorld, 0); e2.setFromMatrixColumn(cam.matrixWorld, 1); cam.position.addScaledVector(e1, dx).addScaledVector(e2, dy); cam.updateMatrixWorld();
        pe[8] += -pe[0] * dx / foc + (h(3, i + 1) - .5) * 2 / W; pe[9] += -pe[5] * dy / foc + (h(5, i + 1) - .5) * 2 / H;
        cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
        r.setRenderTarget(rt.esc); r.render(api.scene, cam);
        u.tC.value = rt.esc.texture; u.tZ.value = rt.esc.depthTexture; u.tS.value = sol.shadow.map ? sol.shadow.map.texture : null; u.uSM.value.copy(sol.shadow.matrix);
        u.uIP.value.copy(cam.projectionMatrixInverse); u.uPM.value.copy(cam.projectionMatrix); u.uCW.value.copy(cam.matrixWorld); u.uCam.value.setFromMatrixPosition(cam.matrixWorld); u.uSolD.value.copy(S0).normalize();
        u.uJ.value = (i * .61803399) % 1; u.uK.value = 1 / n; u.uDen.value = claves(N.densidad, t, 0); u.uRK.value = claves(N.rayos, t, 1); u.uHz.value = claves(N.horizonte, t, 0); u.uMuro.value.x = c.frente ? claves(F.muro, t, 0) : 0;
        for (let j = 0; j < MAXF; j++) { const f = faroles[j]; if (f) { u.uFP.value[j].copy(f.pos); u.uFC.value[j].copy(f.col).multiplyScalar(f.k * (f.c.halo ?? .05)); } }
        r.autoClear = false; ps.luz.a(rt.sum); r.autoClear = ac;
      }
      E.sol = sol0; api.escenaEn(t); cam.updateMatrixWorld();                                  // anclas y letreros, en el instante exacto
      const bl = claves(B.k, t, .5); let ant = rt.sum.texture, w = W, hh = H;
      rt.mips.forEach((m, i) => { ps.baja.u.tC.value = ant; ps.baja.u.uPx.value.set(1 / w, 1 / hh); ps.baja.u.uUm.value = i ? 0 : (B.umbral ?? .7); ps.baja.a(m); ant = m.texture; w = m.width; hh = m.height; });
      for (let i = rt.mips.length - 2; i >= 0; i--) { const m = rt.mips[i + 1]; ps.sube.u.tC.value = rt.mips[i].texture; ps.sube.u.tB.value = ant; ps.sube.u.uPx.value.set(1 / m.width, 1 / m.height); ps.sube.u.uR.value = B.abre ?? .85; ps.sube.a(rt.sub[i]); ant = rt.sub[i].texture; }
      const f = ps.fin.u; f.tC.value = rt.sum.texture; f.tB.value = ant; f.uBl.value = bl * .3; f.uEx.value = claves(K.exposicion, t, 1); f.uSat.value = claves(K.sat, t, 1.05); f.uCon.value = claves(K.contraste, t, 1.08);
      f.uVin.value = claves(K.vineta, t, .35); f.uGrn.value = K.grano ?? .012; f.uT.value = Math.round(t * (E.fps || 30)) % 997; f.uFun.value = claves(c.fundido, t, 1); ps.fin.a(null);
    };
  }

  return { pro: capaPro, suelo_vivo: capaSueloVivo, farol: capaFarol };
}
