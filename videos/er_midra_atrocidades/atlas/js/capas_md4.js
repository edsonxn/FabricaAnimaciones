
// ================================================================================= er_midra_atrocidades (10-dic-2026) · _md4
// Capas NUEVAS de T4/T5 (N.º 3, «La condena dorada»). Copia de trabajo en videos/er_midra_atrocidades/atlas/js/.
function _sprMd4(tx, o) {
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false,
    transparent: true })); s.renderOrder = o; scene.add(s); return s;
}

// DESCENSO_MD4 (T4: «hay que BAJAR a las Catacumbas de Luz Oscura»): sobre la entrada real de las catacumbas el papel se abre
// en un pozo: anillos que se hunden uno tras otro (túnel en perspectiva), una escalera de peldaños en espiral que baja y una
// luz que desciende por ella hasta el fondo. Campos: u, v, t0, dur (2.4), radio (1.4), hondo (7), anillos (9), color, t1, op.
function capaDescensoMd4(c) {
  const R = c.radio || 1.4, H = c.hondo || 7, N = c.anillos || 9, C0 = P(c.u, c.v, 0), col = c.color || '#9fb4d6', dur = c.dur || 2.4;
  const tOsc = texturaRadial('rgba(0,0,0,1)', 'rgba(0,0,0,0)');
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(R * 3.2, R * 3.2).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tOsc,
    transparent: true, depthWrite: false, depthTest: false })); fondo.position.set(C0.x, C0.y + .03, C0.z); fondo.renderOrder = 12; scene.add(fondo);
  const An = [];
  for (let k = 0; k < N; k++) {
    const m = new THREE.Mesh(new THREE.RingGeometry(.93, 1, 64).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: col,
      transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    m.renderOrder = 13; scene.add(m); An.push(m);
  }
  const Pe = [], NP = 22;
  for (let k = 0; k < NP; k++) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(.5, .06, .22), new THREE.MeshBasicMaterial({ color: '#8a7a62', transparent: true,
      depthWrite: false, depthTest: false })); m.renderOrder = 14; scene.add(m); Pe.push(m);
  }
  const luz = _sprMd4(texturaRadial('rgba(235,245,255,1)', 'rgba(140,180,255,0)'), 16);
  actualizables.push(t => {
    const t0 = c.t0 ?? 0, vis = claves(c.op, t, 1) * suave((t - t0) / .4) * (c.t1 != null ? 1 - suave((t - c.t1) / .5) : 1);
    fondo.visible = vis > .01; if (!fondo.visible) { An.forEach(m => m.visible = false); Pe.forEach(m => m.visible = false); luz.visible = false; return; }
    const k = clamp((t - t0) / dur); fondo.material.opacity = vis * suave(k * 3);
    An.forEach((m, i) => {
      const f = i / (N - 1), ki = suave((k * 1.3 - f * .8) * 3); m.visible = ki > .01;
      const s = R * (1 - .72 * f); m.position.set(C0.x, C0.y - H * f * ki, C0.z); m.scale.setScalar(s);
      m.material.opacity = vis * ki * (1 - .8 * f) * .6 * (.75 + .25 * Math.sin(t * 3 - i));
    });
    Pe.forEach((m, i) => {
      const f = i / (NP - 1), ki = suave((k * 1.4 - f) * 4); m.visible = ki > .01;
      const a = f * Math.PI * 3.2, r = R * (1 - .72 * f) * .8;
      m.position.set(C0.x + Math.cos(a) * r, C0.y - H * f, C0.z + Math.sin(a) * r); m.rotation.y = -a; m.material.opacity = vis * ki * (1 - .6 * f);
    });
    const kl = clamp((t - t0 - .5) / (dur * .9)); luz.visible = kl > 0;
    if (luz.visible) { const f = suave(kl), a = f * Math.PI * 3.2, r = R * (1 - .72 * f) * .8;
      luz.position.set(C0.x + Math.cos(a) * r, C0.y - H * f + .3, C0.z + Math.sin(a) * r); luz.scale.setScalar(1.3 * (1 - .5 * f));
      luz.material.opacity = vis * (1 - .4 * f); }
  });
}

// SELLO_MD4 (T4: «el bosque estaba PROHIBIDO, y él guardaba el paso. Lo MATAS y pasas … guardando la PUERTA de un bosque que
// nadie debía cruzar»): una barrera de púas doradas brota una a una en arco a lo largo del paso (de → a); en `rompe` (local)
// las púas saltan y caen; en `vuelve` (local) se levantan otra vez, ya espectrales (azul ceniza, translúcidas): la puerta que
// sigue guardando. Campos: de, a ([u, v]), t0, dur (1.2), n (15), alto (1.5), curva (.35, flecha del arco), rompe, vuelve, op.
function capaSelloMd4(c) {
  const n = c.n || 15, alto = c.alto || 1.5, A = P(c.de[0], c.de[1], 0), B = P(c.a[0], c.a[1], 0), dur = c.dur || 1.2;
  const N = new THREE.Vector3(-(B.z - A.z), 0, B.x - A.x).normalize().multiplyScalar(A.distanceTo(B) * (c.curva ?? .35));
  const q = rnd(c.semilla || 9), tB = texturaRadial('rgba(255,236,170,1)', 'rgba(255,190,60,0)');
  const Pu = [];
  for (let k = 0; k < n; k++) {
    const f = k / (n - 1), p = A.clone().lerp(B, f).addScaledVector(N, 4 * f * (1 - f));
    const g = new THREE.Group(); g.position.copy(p); scene.add(g);
    const h = alto * (.75 + .5 * q());
    const asta = new THREE.Mesh(new THREE.CylinderGeometry(.05, .07, h, 6), new THREE.MeshBasicMaterial({ color: '#b8892e', transparent: true,
      depthWrite: false, depthTest: false })); asta.position.y = h / 2; asta.renderOrder = 15; g.add(asta);
    const pu = new THREE.Mesh(new THREE.ConeGeometry(.13, .42, 6), new THREE.MeshBasicMaterial({ color: '#ffd77a', transparent: true,
      depthWrite: false, depthTest: false })); pu.position.y = h + .2; pu.renderOrder = 16; g.add(pu);
    const br = _sprMd4(tB, 17);
    Pu.push({ g, asta, pu, br, h, f, vx: (q() - .5) * 3, vz: (q() - .5) * 3, rx: (q() - .5) * 6, rz: (q() - .5) * 6 });
  }
  const oro = new THREE.Color('#b8892e'), oroP = new THREE.Color('#ffd77a'), esp = new THREE.Color('#8fa8c8');
  actualizables.push(t => {
    const op = claves(c.op, t, 1), t0 = c.t0 ?? 0;
    for (const p of Pu) {
      const ks = suave((t - t0 - p.f * dur) / .3);
      let s = ks, al = op, ghost = 0, cae = 0;
      if (c.rompe != null && t > c.rompe) { cae = t - c.rompe; al *= 1 - suave(cae / .9); }
      if (c.vuelve != null && t > c.vuelve) { const kv = suave((t - c.vuelve - p.f * dur * .6) / .35); s = kv; al = op * kv * .55 * clamp(claves(c.sale, t, 1)); ghost = 1; cae = 0; }
      const on = al * s > .01; p.g.visible = on; p.br.visible = on && !ghost; if (!on) continue;
      p.g.scale.set(1, Math.max(s, .01), 1);
      p.g.position.y = P(0, 0, 0).y + (cae > 0 ? 2.2 * cae - 5 * cae * cae : 0);
      p.g.rotation.set(cae * p.rx * .4, 0, cae * p.rz * .4);
      const bx = p.g.position.x, bz = p.g.position.z;
      if (cae > 0) { p.g.position.x += 0; }
      p.asta.material.color.copy(ghost ? esp : oro); p.pu.material.color.copy(ghost ? esp : oroP);
      p.asta.material.opacity = p.pu.material.opacity = al;
      if (p.br.visible) { p.br.position.set(bx, p.g.position.y + (p.h + .25) * s, bz);
        p.br.scale.setScalar(.7 * (1 + 1.5 * Math.exp(-Math.max(t - t0 - p.f * dur, 0) * 6))); p.br.material.opacity = al * (.5 + .3 * Math.sin(t * 6 + p.f * 9)); }
    }
  });
}

// RECUERDO_MD4 (T4: «quedó un RECUERDO SIN USAR, el del inquisidor anciano. Jori iba a ser un jefe de recuerdo, COMO MIDRA. Lo
// DEJARON FUERA»): sobre cada sitio de `orbes` [{u, v, t}] sube un recuerdo (esfera pálida con jirones que la orbitan); el 0
// sale con `glitch` [t0, t1] (parpadea y se descuadra como archivo roto); `enlaza` (local) tiende un hilo de luz del 0 al 1;
// en `apaga` (local) el 0 se agrieta, se encoge y se deshace en ceniza que cae. Campos: alto (2.6), tam (1.5), color, op.
function capaRecuerdoMd4(c) {
  const tam = c.tam || 1.5, alto = c.alto ?? 2.6;
  const tO = texturaRadial('rgba(240,236,255,1)', 'rgba(150,160,220,0)'), tJ = texturaRadial('rgba(220,225,255,1)', 'rgba(120,130,200,0)');
  const tC = texturaRadial('rgba(120,110,100,1)', 'rgba(60,50,40,0)');
  const q = rnd(c.semilla || 21);
  const O = (c.orbes || []).map(o => ({ o, S: P(o.u, o.v, alto), s: _sprMd4(tO, 18), j: [0, 1, 2, 3, 4].map(() => ({ s: _sprMd4(tJ, 17), f: q() * 6.3, r: .5 + q() * .4, w: 1 + q() * 1.5, y: (q() - .5) * .6 })),
    ce: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(() => ({ s: (() => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tC, transparent: true, depthTest: false, depthWrite: false })); s.renderOrder = 18; scene.add(s); return s; })(),
      x: (q() - .5) * 1.2, z: (q() - .5) * 1.2, v: .6 + q() * .8 })) }));
  const NB = 46, hilo = { visible: false }, cuentas = new Array(NB).fill(0).map(() => _sprMd4(tJ, 16));
  actualizables.push(t => {
    const op = claves(c.op, t, 1);
    O.forEach((e, i) => {
      const t0 = e.o.t ?? 0, ka = suave((t - t0) / .7);
      let vis = op * ka * (i === 1 && c.sale != null ? clamp(claves(c.sale, t, 1)) : 1), esc = 1, dx = 0;
      if (i === 0 && c.glitch && t > c.glitch[0] && t < c.glitch[1]) {
        const g = Math.sin(t * 47) * Math.sin(t * 31); if (g > .55) vis *= .25; dx = (Math.sin(t * 23) > .7 ? .35 : 0);
      }
      const kd = i === 0 && c.apaga != null ? clamp((t - c.apaga) / 1.1) : 0;
      if (kd > 0) { esc = kd < .25 ? 1 + .4 * Math.sin(kd / .25 * Math.PI) : 1 - suave((kd - .25) / .5); vis *= 1 - suave((kd - .6) / .4); }
      const y = e.S.y + .6 * (1 - ka) * -1 + .1 * Math.sin(t * 1.4 + i);
      e.s.visible = vis * esc > .01;
      if (e.s.visible) { e.s.position.set(e.S.x + dx, y, e.S.z); e.s.scale.setScalar(tam * esc * (1 + .06 * Math.sin(t * 3))); e.s.material.opacity = vis; }
      for (const j of e.j) { j.s.visible = e.s.visible; if (!j.s.visible) continue;
        const a = j.f + j.w * t; j.s.position.set(e.S.x + dx + Math.cos(a) * j.r * tam * esc, y + j.y * tam, e.S.z + Math.sin(a) * j.r * tam * esc);
        j.s.scale.setScalar(tam * .35 * esc); j.s.material.opacity = vis * .7; }
      for (const p of e.ce) { const kc = kd > .25 ? (t - c.apaga - .3) : -1; p.s.visible = kc > 0 && kc < 2.2; if (!p.s.visible) continue;
        p.s.position.set(e.S.x + p.x * (1 + kc * .5), y - p.v * kc * kc * 1.2, e.S.z + p.z * (1 + kc * .5)); p.s.scale.setScalar(.25);
        p.s.material.opacity = op * (1 - kc / 2.2); }
    });
    const ke = c.enlaza != null && O.length > 1 ? clamp((t - c.enlaza) / .9) : 0;
    const kfin = c.apaga != null ? 1 - suave((t - c.apaga) / .5) : 1;
    hilo.visible = ke > 0 && kfin > .01;
    cuentas.forEach((s, k) => {
      const f = k / (NB - 1); s.visible = hilo.visible && f <= suave(ke); if (!s.visible) return;
      const p = O[0].S.clone().lerp(O[1].S, f); p.y += Math.sin(Math.PI * f) * 4;
      s.position.copy(p); s.scale.setScalar(tam * .42 * (.8 + .3 * Math.sin(t * 6 - k * .5)));
      s.material.opacity = op * kfin * (.55 + .35 * Math.sin(t * 6 - k * .5));
    });
  });
}

// PICAS_MD4 (T5: «una FILA de cuerpos. DECAPITADOS. Con el cuello ENSARTADO en púas doradas»): a lo largo de la fila real de
// la entrada (de → a) se alzan `n` cuerpos de rodillas (silueta oscura) uno tras otro; en `ensarta` (local) una púa dorada
// sube por cada cuello y su punta destella, de un extremo al otro. Campos: de, a, t0, dur (1.4), n (10), tam (.9), ensarta,
// op. Siluetas y púas miran a la cámara (cartón recortado).
function capaPicasMd4(c) {
  const n = c.n || 10, tam = c.tam || .9, A = P(c.de[0], c.de[1], 0), B = P(c.a[0], c.a[1], 0), dur = c.dur || 1.4;
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 160; const g = cv.getContext('2d');
  g.fillStyle = '#16100c'; g.beginPath(); g.moveTo(34, 158); g.lineTo(30, 112); g.quadraticCurveTo(26, 62, 50, 50); g.lineTo(78, 50);
  g.quadraticCurveTo(102, 62, 98, 112); g.lineTo(94, 158); g.closePath(); g.fill();
  g.fillRect(54, 38, 20, 16);
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
  const tB = texturaRadial('rgba(255,240,180,1)', 'rgba(255,190,60,0)');
  const C = [];
  for (let k = 0; k < n; k++) {
    const f = n > 1 ? k / (n - 1) : 0, p = A.clone().lerp(B, f);
    const cu = new THREE.Mesh(new THREE.PlaneGeometry(tam, tam * 1.25), new THREE.MeshBasicMaterial({ map: tx, transparent: true,
      depthWrite: false, depthTest: false, side: THREE.DoubleSide })); cu.renderOrder = 15; scene.add(cu);
    const pu = new THREE.Mesh(new THREE.ConeGeometry(.06, 1, 5), new THREE.MeshBasicMaterial({ color: '#ffcf5a', transparent: true,
      depthWrite: false, depthTest: false })); pu.renderOrder = 16; scene.add(pu);
    C.push({ p, f, cu, pu, br: _sprMd4(tB, 17) });
  }
  actualizables.push(t => {
    camaraAhora(t);
    const op = claves(c.op, t, 1), t0 = c.t0 ?? 0;
    for (const e of C) {
      const ka = suave((t - t0 - e.f * dur) / .35), on = op * ka > .01; e.cu.visible = on; if (!on) { e.pu.visible = e.br.visible = false; continue; }
      e.cu.position.set(e.p.x, e.p.y + tam * .62 * ka, e.p.z); e.cu.quaternion.copy(camera.quaternion); e.cu.material.opacity = op * ka;
      const ke = c.ensarta != null ? suave((t - c.ensarta - e.f * dur * .8) / .3) : 0;
      e.pu.visible = e.br.visible = ke > .01;
      if (e.pu.visible) {
        const L = tam * .55 * ke; e.pu.scale.set(1, Math.max(L, .01), 1); e.pu.position.set(e.p.x, e.p.y + tam * 1.12 + L / 2, e.p.z);
        e.pu.material.opacity = op;
        const fl = Math.exp(-Math.max(t - c.ensarta - e.f * dur * .8 - .3, 0) * 3);
        e.br.position.set(e.p.x, e.p.y + tam * 1.12 + L, e.p.z); e.br.scale.setScalar(tam * (.5 + 1.1 * fl)); e.br.material.opacity = op * (.45 + .55 * fl);
      }
    }
  });
}
