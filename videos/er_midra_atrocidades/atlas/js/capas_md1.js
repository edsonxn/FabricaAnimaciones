
// ================================================================================= er_midra_atrocidades (10-dic-2026) · _md1
// Capas NUEVAS del Atlas de «5 atrocidades de Midra» (Runa Caída). Copia de trabajo en videos/er_midra_atrocidades/atlas/js/.
// PENUMBRA_MD1 (T1: «un bosque tan OSCURO que casi no ves tu propia MANO»): el mapa entero se hunde en negro y solo queda una
// ANTORCHA (el círculo de luz cálida que parpadea) que viaja por el papel. Campos: ruta [[t, u, v], …] (local), r (3 unidades:
// radio de la luz), rK (claves: multiplica el radio; «mano» = casi nada), oscuro (claves 0-1), color ('#ffb45a'), dy (.35), op.
function capaPenumbraMd1(c) {
  const ruta = c.ruta || [[0, .5, .5]];
  const y0 = P(ruta[0][1], ruta[0][2], c.dy ?? .35).y;
  const geo = new THREE.PlaneGeometry(MAPA * 4, D * 4); geo.rotateX(-Math.PI / 2);
  const U = { uC: { value: new THREE.Vector2() }, uR: { value: 3 }, uOsc: { value: 0 }, uT: { value: 0 },
    uCol: { value: new THREE.Color(c.color || '#ffb45a') }, uNeg: { value: new THREE.Color(c.negro || '#050403') } };
  const mat = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, depthTest: false,
    vertexShader: 'varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
    fragmentShader: `uniform vec2 uC; uniform float uR, uOsc, uT; uniform vec3 uCol, uNeg; varying vec3 vW;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + vec2(1., 1.)), f.x), f.y); }
      void main(){ vec2 d = vW.xz - uC; float a = atan(d.y, d.x), r = length(d);
        float borde = uR * (1. + .16 * (n(vec2(a * 2.5 + 7., uT * 1.7)) - .5) + .04 * sin(uT * 13.));
        float k = smoothstep(borde * .35, borde * 1.3, r);
        float tibio = (1. - k) * smoothstep(borde * .05, borde * .8, r);
        vec3 col = mix(uCol * .5, uNeg, k);
        gl_FragColor = vec4(col, uOsc * (k * .985 + tibio * .22)); }` });
  const m = new THREE.Mesh(geo, mat); m.position.y = y0; m.renderOrder = c.orden ?? 40; m.frustumCulled = false; scene.add(m);
  const fuego = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,214,140,1)', 'rgba(255,120,30,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true }));
  fuego.renderOrder = 41; scene.add(fuego);
  const nucleo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,250,225,1)', 'rgba(255,200,90,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true }));
  nucleo.renderOrder = 42; scene.add(nucleo);
  const donde = t => {
    if (t <= ruta[0][0]) return [ruta[0][1], ruta[0][2]];
    for (let i = 0; i < ruta.length - 1; i++) {
      const [a, ua, va] = ruta[i], [b, ub, vb] = ruta[i + 1];
      if (t <= b) { const k = suave((t - a) / Math.max(b - a, 1e-6)); return [ua + (ub - ua) * k, va + (vb - va) * k]; }
    }
    const z = ruta[ruta.length - 1]; return [z[1], z[2]];
  };
  actualizables.push(t => {
    const osc = claves(c.oscuro, t, .9) * claves(c.op, t, 1);
    m.visible = fuego.visible = nucleo.visible = osc > .005;
    if (!m.visible) return;
    const [u, v] = donde(t), p = P(u, v, c.dy ?? .35);
    const fl = 1 + .07 * Math.sin(t * 17.3) + .05 * Math.sin(t * 29.1 + 1.3) + .03 * Math.sin(t * 47.7);
    const R = (c.r || 3) * claves(c.rK, t, 1) * fl;
    U.uC.value.set(p.x, p.z); U.uR.value = R; U.uOsc.value = osc; U.uT.value = t;
    fuego.position.set(p.x, p.y + .5, p.z); fuego.scale.setScalar(Math.max(R * .7, .5)); fuego.material.opacity = osc * .75;
    nucleo.position.set(p.x, p.y + .55, p.z); nucleo.scale.setScalar(Math.max(R * .16, .25) * fl); nucleo.material.opacity = osc;
  });
}

// AVISOS_MD1 (T1: «Te lo dice TRES VECES. Que te marches. Que no te acerques. Que la locura brota»): tres anillos de sello
// alrededor de la casa, de fuera adentro; cada aviso enciende el suyo (se dibuja como un trazo y late) y, cuando el jugador lo
// cruza («Sigues caminando»), el anillo se parte en 16 trozos que salen despedidos. Campos: u, v, aparece (local: los tres se
// insinúan a la vez), anillos [{r, t (local: se enciende), cruza (local: se rompe), color}], ancho (.16), apaga (local), dy (.08),
// op (claves), semilla.
function capaAvisosMd1(c) {
  const base = P(c.u, c.v, c.dy ?? .08);
  const ani = (c.anillos || []).map((a, i) => {
    const R = a.r, S = (R + 3.5) * 2;
    const geo = new THREE.PlaneGeometry(S, S); geo.rotateX(-Math.PI / 2);
    const U = { uR: { value: R }, uW: { value: c.ancho || .16 }, uProg: { value: 0 }, uGhost: { value: 0 }, uLit: { value: 0 },
      uRot: { value: 0 }, uBreak: { value: 0 }, uCol: { value: new THREE.Color(a.color || '#ffd27a') },
      uSem: { value: i * 7.13 + (c.semilla || 3) } };
    const mat = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      vertexShader: 'varying vec2 vP; void main(){ vP = position.xz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `uniform float uR, uW, uProg, uGhost, uLit, uBreak, uSem, uRot; uniform vec3 uCol; varying vec2 vP;
        float h(float x){ return fract(sin(x * 91.7 + uSem) * 43758.5453); }
        void main(){
          float r = length(vP), a = fract(atan(vP.y, vP.x) / 6.2831853 + .25 + uRot);
          float seg = floor(a * 16.), fs = fract(a * 16.), hueco = uBreak * .55;
          float enTrozo = step(hueco * .5, fs) * step(fs, 1. - hueco * .5);
          float rr = uR + uBreak * (.5 + 1.8 * h(seg));
          float banda = smoothstep(uW, uW * .25, abs(r - rr));
          float halo = exp(-abs(r - rr) * 2.2) * .4;
          float marca = step(fract(a * 48.), .18) * smoothstep(uW * 1.3, uW * .4, abs(r - (rr + uW * 3.2)));
          float lit = uGhost + uLit;
          float al = (banda * (.3 + .7 * lit) + halo * uLit + marca * .85 * lit) * step(a, uProg) * enTrozo * (1. - uBreak * uBreak);
          gl_FragColor = vec4(mix(uCol, vec3(1.), banda * min(uLit, 1.) * .3), al); }` });
    const m = new THREE.Mesh(geo, mat); m.position.copy(base); m.renderOrder = 8; m.visible = false; m.frustumCulled = false;
    scene.add(m);
    return { a, m, U, giro: (i % 2 ? 1 : -1) * (.006 + .003 * i) };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * (c.apaga === undefined ? 1 : 1 - suave((t - c.apaga) / .5));
    for (const x of ani) {
      const a = x.a, t0 = c.aparece ?? a.t, dt = t - a.t;
      const prog = Math.max(suave((t - t0) / 1.0), suave(dt / .55));
      const lit = suave(dt / .3) * (1 + 1.4 * Math.exp(-Math.max(dt, 0) * 2.4) + .12 * Math.sin(t * 3.1 + x.giro * 400));
      const br = a.cruza === undefined ? 0 : clamp((t - a.cruza) / .6);
      x.m.visible = op > .01 && prog > 0 && br < 1;
      if (!x.m.visible) continue;
      x.U.uProg.value = prog; x.U.uGhost.value = .22 * op; x.U.uLit.value = lit * op; x.U.uBreak.value = br;
      x.U.uRot.value = t * x.giro;
    }
  });
}

// JUGADOR_MD1 (T1: «Sigues CAMINANDO»): la flecha del jugador del mapa del juego (dorada, con filo blanco) camina por el papel
// siguiendo `ruta` [[t, u, v], …] (local; tramos a paso constante) y mira hacia donde va. Campos: ruta, tam (1.1 unidades),
// t1 (local: se apaga), color ('#ffd27a'), dy (.12), op.
function capaJugadorMd1(c) {
  const ruta = c.ruta || [[0, .5, .5]], tam = c.tam || 1.1;
  const sh = new THREE.Shape(); sh.moveTo(0, 1); sh.lineTo(.66, -.72); sh.lineTo(0, -.34); sh.lineTo(-.66, -.72); sh.closePath();
  const geo = new THREE.ShapeGeometry(sh); geo.rotateX(-Math.PI / 2);
  const g = new THREE.Group(); scene.add(g);
  const filo = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: '#fff6dc', transparent: true, depthWrite: false }));
  filo.scale.setScalar(1.28); filo.position.y = -.01; filo.renderOrder = 9;
  const cuerpo = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: c.color || '#ffd27a', transparent: true, depthWrite: false }));
  cuerpo.renderOrder = 10; g.add(filo); g.add(cuerpo);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,230,160,1)', 'rgba(255,190,80,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  scene.add(halo);
  const donde = t => {
    if (t <= ruta[0][0]) return [ruta[0][1], ruta[0][2], 0];
    for (let i = 0; i < ruta.length - 1; i++) {
      const [a, ua, va] = ruta[i], [b, ub, vb] = ruta[i + 1];
      if (t <= b) { const k = clamp((t - a) / Math.max(b - a, 1e-6)); return [ua + (ub - ua) * k, va + (vb - va) * k, i]; }
    }
    const z = ruta[ruta.length - 1]; return [z[1], z[2], ruta.length - 2];
  };
  let rumbo = null;
  actualizables.push(t => {
    const t0 = ruta[0][0], op = claves(c.op, t, 1) * suave((t - t0 + .25) / .3) * (1 - suave((t - (c.t1 ?? 1e9)) / .4));
    g.visible = halo.visible = op > .01;
    if (!g.visible) return;
    const [u, v, i] = donde(t), p = P(u, v, c.dy ?? .12);
    const A = P(ruta[i][1], ruta[i][2]), B = P(ruta[i + 1][1], ruta[i + 1][2]);
    const obj = Math.atan2(-(B.x - A.x), -(B.z - A.z));
    rumbo = rumbo === null ? obj : rumbo + Math.atan2(Math.sin(obj - rumbo), Math.cos(obj - rumbo)) * .25;
    const paso = 1 + .06 * Math.sin(t * 14);
    g.position.copy(p); g.rotation.y = rumbo; g.scale.setScalar(tam * paso);
    filo.material.opacity = op; cuerpo.material.opacity = op;
    halo.position.set(p.x, p.y + .2, p.z); halo.scale.setScalar(tam * 3.2); halo.material.opacity = op * .45;
  });
}

// FRENESI_MD1 (T1: «la locura BROTA» … «una eternidad AGUANTANDO» … «lo que aguantaba SALIÓ»): grietas de la Llama Frenética
// (amarillo de los ojos de Midra) se abren en el papel desde la casa; `crece` (claves 0-1) las alarga: apenas asoman, se
// contienen y, en `estalla` (local), revientan: destello, onda que barre el papel y pavesas amarillas que suben.
// Campos: u, v, ramas (9), largo (5 unidades), ancho (.22), crece, estalla, color ('#ffd23a'), dy (.07), op, semilla.
function capaFrenesiMd1(c) {
  const r = rnd(c.semilla || 21), N = c.ramas || 9, L0 = c.largo || 5, segs = [];
  const rama = (x, z, ang, largo, d, w, nivel) => {
    const n = 10;
    for (let i = 1; i <= n; i++) {
      ang += (r() - .5) * .75; const paso = largo / n;
      const nx = x + Math.cos(ang) * paso, nz = z + Math.sin(ang) * paso, ww = w * (1 - .75 * i / n);
      segs.push([x, z, nx, nz, d, d + paso, ww]);
      if (nivel < 2 && r() < .22) rama(nx, nz, ang + (r() < .5 ? 1 : -1) * (.5 + r() * .6), largo * (.35 + r() * .25), d + paso, ww * .8, nivel + 1);
      x = nx; z = nz; d += paso;
    }
  };
  for (let i = 0; i < N; i++) rama(0, 0, i / N * Math.PI * 2 + (r() - .5) * .5, L0 * (.6 + r() * .6), 0, c.ancho || .22, 0);
  const dmax = Math.max(...segs.map(s => s[5]));
  const malla = (fw, orden, opK) => {
    const pos = new Float32Array(segs.length * 12), dd = new Float32Array(segs.length * 4), la = new Float32Array(segs.length * 4), idx = [];
    segs.forEach((s, i) => {
      const [x0, z0, x1, z1, d0, d1, w] = s, dx = x1 - x0, dz = z1 - z0, l = Math.hypot(dx, dz) || 1;
      const nx = -dz / l * w * fw / 2, nz = dx / l * w * fw / 2, q = i * 4;
      [[x0 + nx, z0 + nz, d0, 1], [x0 - nx, z0 - nz, d0, -1], [x1 + nx, z1 + nz, d1, 1], [x1 - nx, z1 - nz, d1, -1]].forEach((p, j) => {
        pos[(q + j) * 3] = p[0]; pos[(q + j) * 3 + 1] = 0; pos[(q + j) * 3 + 2] = p[1]; dd[q + j] = p[2]; la[q + j] = p[3]; });
      idx.push(q, q + 1, q + 2, q + 1, q + 3, q + 2);
    });
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('dd', new THREE.BufferAttribute(dd, 1));
    geo.setAttribute('la', new THREE.BufferAttribute(la, 1)); geo.setIndex(idx);
    const U = { uK: { value: 0 }, uT: { value: 0 }, uOp: { value: 0 }, uMax: { value: dmax }, uCol: { value: new THREE.Color(c.color || '#ffd23a') } };
    const m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      side: THREE.DoubleSide,
      vertexShader: 'attribute float dd, la; varying float vD, vL; void main(){ vD = dd; vL = la; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: `uniform float uK, uT, uOp, uMax; uniform vec3 uCol; varying float vD, vL;
        void main(){ float frente = uK * uMax; if (vD > frente) discard;
          float nucleo = 1. - abs(vL), punta = exp(-(frente - vD) * 1.6);
          float fl = .78 + .22 * sin(uT * 19. + vD * 3.1) * sin(uT * 7.3 - vD);
          vec3 col = mix(uCol, vec3(1., .98, .86), nucleo * nucleo * ${opK > .5 ? '.7' : '.15'});
          gl_FragColor = vec4(col, (nucleo * .85 + .15) * (fl + punta * .8) * uOp * ${opK.toFixed(3)}); }` }));
    m.renderOrder = orden; m.frustumCulled = false; return { m, U };
  };
  const g = new THREE.Group(); g.position.copy(P(c.u, c.v, c.dy ?? .07)); scene.add(g);
  const brillo = malla(3.2, 11, .3), linea = malla(1, 12, 1);
  g.add(brillo.m); g.add(linea.m);
  const tex = texturaRadial('rgba(255,236,120,1)', 'rgba(255,190,20,0)');
  const sp = () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true }));
    s.renderOrder = 14;
    scene.add(s); return s; };
  const foco = sp(), flash = sp();
  const onda = new THREE.Mesh(new THREE.RingGeometry(.92, 1, 96).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: c.color || '#ffd23a', transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
  onda.position.copy(g.position); scene.add(onda);
  const q = rnd((c.semilla || 21) + 5), pav = [];
  for (let i = 0; i < 70; i++) {
    const a = q() * Math.PI * 2, d = q() * L0 * .9;
    pav.push({ s: sp(), x: Math.cos(a) * d, z: Math.sin(a) * d, vy: 1.5 + q() * 3.5, vx: (q() - .5) * 1.2, vz: (q() - .5) * 1.2,
      vida: 1.2 + q() * 1.3, tam: .18 + q() * .3, ret: q() * .35 });
  }
  actualizables.push(t => {
    const op = claves(c.op, t, 1), k = clamp(claves(c.crece, t, 0)), te = c.estalla ?? 1e9, de = t - te;
    const fl = .85 + .15 * Math.sin(t * 11.3) * Math.sin(t * 4.1);
    for (const x of [brillo, linea]) { x.U.uK.value = k; x.U.uT.value = t; x.U.uOp.value = op; }
    g.visible = k > .001 && op > .01;
    foco.visible = g.visible;
    if (foco.visible) { foco.position.set(g.position.x, g.position.y + .6, g.position.z); foco.scale.setScalar((1.5 + 7 * k) * fl);
      foco.material.opacity = op * (.25 + .6 * k) * fl; }
    const fe = de >= 0 ? Math.exp(-de * 2.6) : 0;
    flash.visible = de >= 0 && fe > .01 && op > .01;
    if (flash.visible) { flash.position.set(g.position.x, g.position.y + 1.2, g.position.z); flash.scale.setScalar(6 + 30 * (1 - fe)); flash.material.opacity = op * fe; }
    const ko = clamp(de / 1.1);
    onda.visible = de >= 0 && ko < 1 && op > .01;
    if (onda.visible) { onda.scale.setScalar(1 + L0 * 2.6 * suave(ko)); onda.material.opacity = op * (1 - ko) * (1 - ko) * .55; }
    for (const p of pav) {
      const e = de - p.ret, kv = e / p.vida;
      p.s.visible = e > 0 && kv < 1 && op > .01;
      if (!p.s.visible) continue;
      p.s.position.set(g.position.x + p.x + p.vx * e, g.position.y + .2 + p.vy * e - .4 * e * e, g.position.z + p.z + p.vz * e);
      p.s.scale.setScalar(p.tam * (1 - .5 * kv)); p.s.material.opacity = op * (1 - kv) * (.7 + .3 * Math.sin(e * 30 + p.x));
    }
  });
}

// NIEBLA_JEFE_MD1 (T1: «NO ERA un JEFE esperándote»): la NIEBLA DORADA de la puerta de un jefe se levanta delante de la casa
// (lo que esperas en Elden Ring al final de una casa así) y, en `t1`, se deshace en pavesas: no había jefe detrás.
// Campos: u, v, ancho (3.2), alto (3.6), t0, t1 (local), color ('#ffd27a'), op, semilla.
function capaNieblaJefeMd1(c) {
  const w = c.ancho || 3.2, h = c.alto || 3.6, base = P(c.u, c.v, 0);
  const U = { uT: { value: 0 }, uOp: { value: 0 }, uDis: { value: 0 }, uCol: { value: new THREE.Color(c.color || '#ffd27a') } };
  const geo = new THREE.PlaneGeometry(w, h, 1, 1);
  const m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `uniform float uT, uOp, uDis; uniform vec3 uCol; varying vec2 vU;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + vec2(1., 1.)), f.x), f.y); }
      float fbm(vec2 p){ float s = 0., a = .5; for (int i = 0; i < 5; i++){ s += a * n(p); p *= 2.03; a *= .5; } return s; }
      void main(){
        vec2 p = vU * vec2(3., 3.4);
        float f = fbm(p + vec2(fbm(p + uT * .25) * 1.6, -uT * .55));
        float borde = smoothstep(0., .3, vU.x) * smoothstep(1., .7, vU.x) * smoothstep(1., .45, vU.y) * smoothstep(0., .38, vU.y);
        float roto = smoothstep(uDis - .02, uDis + .12, fbm(vU * 6. + 3.1));
        float filoQuema = (1. - smoothstep(uDis + .0, uDis + .06, fbm(vU * 6. + 3.1))) * step(.001, uDis);
        float al = min(1., (.16 + 2.4 * f * f) * borde * uOp);
        vec3 col = mix(uCol * 1.15, vec3(1., .96, .78), f * f * .8);
        gl_FragColor = vec4(col, al * roto + filoQuema * borde * uOp * .9); }` }));
  m.position.set(base.x, base.y + h / 2, base.z); m.renderOrder = 13; scene.add(m);
  actualizables.push(t => {
    const op = claves(c.op, t, 1) * suave((t - (c.t0 ?? 0)) / .45), dis = clamp((t - (c.t1 ?? 1e9)) / .9);
    m.visible = op > .01 && dis < 1;
    if (!m.visible) return;
    m.quaternion.copy(camera.quaternion);
    U.uT.value = t; U.uOp.value = op; U.uDis.value = dis * 1.05;
  });
}
