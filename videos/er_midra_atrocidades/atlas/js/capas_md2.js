
// ================================================================================= er_midra_atrocidades (10-dic-2026) · _md2
// Capas NUEVAS de T2 (N.º 5, «Los ancianos que maduran ojos»). Copia de trabajo en videos/er_midra_atrocidades/atlas/js/.
// RACIMOS_MD2 (T2: «los ancianos INTOCABLES» … «uno SOLO lleva un talismán»): cada anciano es un RACIMO de uvas-ojo encendidas
// (la cabeza que la voz describe) que ronda su lazo de patrulla por el bosque; `conos` (claves 0-1) les abre un cono de vista
// que barre el suelo; `persigue` lleva a uno hasta un punto; `destaca` apaga a todos menos a uno, que late con su aureola.
// Campos: ancianos [{u, v, r (lazo, en u), vel (rad/s), fase, t (local: aparece)}], tam (2), color ('#ffb347'), conos (claves),
// conoR (3.2), conoA (grados, 56), persigue {i, t0, t1, a: [u, v]}, destaca {i, t}, dy (.12), op, semilla.
function capaRacimosMd2(c) {
  const tam = c.tam || 2, colU = new THREE.Color(c.color || '#ffb347');
  const tU = texturaRadial('rgba(255,226,150,1)', 'rgba(255,140,30,0)');
  const tH = texturaRadial('rgba(255,248,225,1)', 'rgba(255,190,90,0)');
  const q = rnd(c.semilla || 31), pe = c.persigue, de = c.destaca;
  const spr = (tx, o) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, blending: THREE.AdditiveBlending,
    depthWrite: false, depthTest: false, transparent: true })); s.renderOrder = o; scene.add(s); return s; };
  const A = (c.ancianos || []).map((a, i) => {
    const uvas = [];
    for (let k = 0; k < 8; k++) {
      const an = k / 7 * Math.PI * 2 + q() * .6, rr = k === 0 ? 0 : .2 + q() * .12;
      uvas.push({ s: spr(tU, 16), x: Math.cos(an) * rr, z: Math.sin(an) * rr, y: .25 + (k === 0 ? .18 : q() * .22), f: q() * 6, g: .8 + q() * .5 });
    }
    const aure = spr(tH, 15);
    const cono = new THREE.Mesh(new THREE.CircleGeometry(c.conoR || 3.2, 24, -(c.conoA || 56) * Math.PI / 360, (c.conoA || 56) * Math.PI / 180)
      .rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ff9a3a', transparent: true, depthWrite: false, depthTest: false,
      blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    cono.renderOrder = 12; scene.add(cono);
    const pts = []; const C0 = P(a.u, a.v), rw = (a.r || .008) * MAPA;
    for (let k = 0; k <= 72; k++) { const w = k / 72 * Math.PI * 2; pts.push(new THREE.Vector3(Math.cos(w) * rw, 0, Math.sin(w) * rw)); }
    const lazo = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(pts),
      new THREE.LineDashedMaterial({ color: '#d9a35a', dashSize: .35, gapSize: .3, transparent: true, depthTest: false }));
    lazo.computeLineDistances(); lazo.position.set(C0.x, C0.y + .06, C0.z); lazo.renderOrder = 11; scene.add(lazo);
    const anillo = new THREE.Mesh(new THREE.RingGeometry(.9, 1, 64).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffe2a0',
      transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    anillo.renderOrder = 14; scene.add(anillo);
    return { a, i, uvas, aure, cono, lazo, anillo, C0, rw };
  });
  actualizables.push(t => {
    const op = claves(c.op, t, 1), kc = clamp(claves(c.conos, t, 0));
    for (const o of A) {
      const { a, i } = o, ka = suave((t - (a.t ?? 0)) / .45), pop = 1 + .5 * Math.exp(-Math.max(t - (a.t ?? 0), 0) * 5) * (t > (a.t ?? 0) ? 1 : 0);
      let vis = op * ka;
      if (de && i !== de.i) vis *= 1 - .82 * suave((t - de.t) / .6);
      const w = (a.fase || 0) + (a.vel ?? .35) * t;
      let x = o.C0.x + Math.cos(w) * o.rw, z = o.C0.z + Math.sin(w) * o.rw, y = o.C0.y + (c.dy ?? .12);
      let dir = Math.atan2(Math.cos(w), -Math.sin(w)) + ((a.vel ?? .35) >= 0 ? 0 : Math.PI);
      if (pe && pe.i === i && t > pe.t0) {
        const k = suave((t - pe.t0) / Math.max(pe.t1 - pe.t0, .01)), B = P(pe.a[0], pe.a[1]);
        dir = Math.atan2(B.z - z, B.x - x);
        x += (B.x - x) * k; z += (B.z - z) * k;
      }
      const on = vis > .01;
      for (const u of o.uvas) {
        u.s.visible = on; if (!on) continue;
        const lat = .8 + .2 * Math.sin(t * 3.1 * u.g + u.f);
        u.s.position.set(x + u.x * tam, y + u.y * tam + .04 * Math.sin(t * 2 + u.f), z + u.z * tam);
        u.s.scale.setScalar(.36 * tam * pop * lat); u.s.material.opacity = vis * lat;
      }
      const dest = de && i === de.i ? suave((t - de.t) / .5) : 0;
      o.aure.visible = on; if (on) { o.aure.position.set(x, y + .3 * tam, z);
        o.aure.scale.setScalar(tam * (1.6 + 1.4 * dest * (1 + .15 * Math.sin(t * 6)))); o.aure.material.opacity = vis * (.35 + .5 * dest); }
      o.lazo.visible = on && !(pe && pe.i === i && t > pe.t0); if (o.lazo.visible) o.lazo.material.opacity = vis * .55;
      o.cono.visible = on && kc > .01;
      if (o.cono.visible) { o.cono.position.set(x, y - .05, z); o.cono.rotation.y = -dir + .35 * Math.sin(t * 1.3 + i);
        o.cono.material.opacity = vis * kc * (.30 + .06 * Math.sin(t * 4 + i)); }
      const ka2 = dest > 0 ? ((t - de.t) % 1.1) / 1.1 : 0;
      o.anillo.visible = on && dest > .01; if (o.anillo.visible) { o.anillo.position.set(x, y, z);
        o.anillo.scale.setScalar(tam * (.6 + 2.6 * ka2)); o.anillo.material.opacity = vis * dest * (1 - ka2) * .9; }
    }
  });
}

// LOCURA_MD2 (T2: «si te alcanzan, la LOCURA te llena hasta MATARTE»): el jugador (punto claro) con un medidor circular de
// LOCURA de muescas alrededor; `llena` (claves 0-1) enciende muescas en amarillo, que parpadean; en `revienta` (local) el
// medidor estalla hacia fuera, el punto se apaga en rojo oscuro: muerto. Campos: u, v, radio (1.5), muescas (28), llena,
// revienta, color ('#ffc21a'), dy (.14), op.
function capaLocuraMd2(c) {
  const R = c.radio || 1.5, N = c.muescas || 28, base = P(c.u, c.v, c.dy ?? .14), col = new THREE.Color(c.color || '#ffc21a');
  const g = new THREE.Group(); g.position.copy(base); scene.add(g);
  const apag = new THREE.Color('#3a2c18'), M = [];
  for (let k = 0; k < N; k++) {
    const a0 = Math.PI / 2 - (k + 1) / N * Math.PI * 2;
    const m = new THREE.Mesh(new THREE.RingGeometry(R, R * 1.3, 3, 1, a0 + .03, Math.PI * 2 / N - .06).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: apag.clone(), transparent: true, depthWrite: false, depthTest: false, side: THREE.DoubleSide }));
    m.renderOrder = 17; g.add(m); M.push({ m, a: a0 + Math.PI / N });
  }
  const pt = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,255,245,1)', 'rgba(255,240,200,0)'),
    depthWrite: false, depthTest: false, transparent: true })); pt.renderOrder = 18; scene.add(pt);
  const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,236,120,1)', 'rgba(255,170,20,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true })); fl.renderOrder = 19; scene.add(fl);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), k = clamp(claves(c.llena, t, 0)), te = c.revienta ?? 1e9, d = t - te;
    g.visible = pt.visible = op > .01; fl.visible = false;
    if (!g.visible) return;
    const lit = k * N, vuela = d > 0 ? suave(d / .9) : 0;
    M.forEach((s, j) => {
      const on = clamp(lit - j), par = .75 + .25 * Math.sin(t * 22 + j * 1.7);
      s.m.material.color.copy(apag).lerp(col, on);
      s.m.material.opacity = op * (on > 0 ? par : .75) * (1 - vuela);
      const r = vuela * R * 2.2; s.m.position.set(Math.cos(s.a) * r, 0, -Math.sin(s.a) * r);
    });
    const muerto = d > 0 ? suave(d / .5) : 0;
    pt.position.set(base.x, base.y + .2, base.z); pt.scale.setScalar(R * (.9 - .45 * muerto) * (1 + .12 * k * Math.sin(t * 17)));
    pt.material.color.setRGB(1, 1 - .75 * muerto, 1 - .85 * muerto); pt.material.opacity = op * (1 - .55 * muerto);
    if (d > 0 && d < 1) { fl.visible = true; fl.position.copy(pt.position); fl.scale.setScalar(R * (2 + 7 * suave(d / .5)));
      fl.material.opacity = op * Math.exp(-d * 3.5); }
  });
}

// ROSA_MD2 (T2: «la Iglesia en ruinas, AL SURESTE»): una rosa de los vientos dorada se dibuja girando sobre el papel; su aguja
// da vueltas y se clava hacia `apunta`, y de la punta sale un haz que corre por el suelo hasta el sitio.
// Campos: u, v, radio (3), t0 (local), giro (1.4 s), apunta [u, v], color ('#e8c77a'), dy (.1), op.
function capaRosaMd2(c) {
  const R = c.radio || 3, base = P(c.u, c.v, c.dy ?? .1), col = c.color || '#e8c77a', t0 = c.t0 ?? 0, gi = c.giro || 1.4;
  const mat = (o, cc = col, add = false) => new THREE.MeshBasicMaterial({ color: cc, transparent: true, depthWrite: false, depthTest: false,
    side: THREE.DoubleSide, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending });
  const g = new THREE.Group(); g.position.copy(base); scene.add(g);
  const rosa = new THREE.Group(); g.add(rosa);
  const punta = (l, w) => { const s = new THREE.Shape(); s.moveTo(0, l); s.lineTo(w, 0); s.lineTo(0, -w * .2); s.lineTo(-w, 0); s.closePath(); return s; };
  for (let k = 0; k < 8; k++) {
    const larga = k % 2 === 0, m = new THREE.Mesh(new THREE.ShapeGeometry(punta(larga ? R : R * .55, larga ? R * .16 : R * .1)), mat());
    m.geometry.rotateZ(-k * Math.PI / 4); m.geometry.rotateX(-Math.PI / 2); m.renderOrder = 20; rosa.add(m);
  }
  const aro = new THREE.Mesh(new THREE.RingGeometry(R * .72, R * .76, 96).rotateX(-Math.PI / 2), mat()); aro.renderOrder = 20; rosa.add(aro);
  const aro2 = new THREE.Mesh(new THREE.RingGeometry(R * 1.04, R * 1.07, 96).rotateX(-Math.PI / 2), mat()); aro2.renderOrder = 20; rosa.add(aro2);
  const sN = new THREE.Shape(); sN.moveTo(0, R * 1.5); sN.lineTo(R * .13, 0); sN.lineTo(0, -R * .35); sN.lineTo(-R * .13, 0); sN.closePath();
  const aguja = new THREE.Mesh(new THREE.ShapeGeometry(sN).rotateX(-Math.PI / 2), mat(0, '#c0392b')); aguja.renderOrder = 21;
  aguja.position.y = .04; g.add(aguja);
  const B = P(c.apunta[0], c.apunta[1], c.dy ?? .1), dx = B.x - base.x, dz = B.z - base.z, dist = Math.hypot(dx, dz);
  const ang = Math.atan2(-dx, -dz);                        // rotation.y que lleva el +Y de la forma (= −Z del mundo) hacia B
  const haz = new THREE.Mesh(new THREE.PlaneGeometry(.5, 1).translate(0, .5, 0).rotateX(-Math.PI / 2), mat(0, '#ffe7a8', true));
  haz.renderOrder = 19; haz.rotation.y = ang; g.add(haz);
  const chispa = new THREE.Sprite(new THREE.SpriteMaterial({ map: texturaRadial('rgba(255,245,210,1)', 'rgba(255,200,90,0)'),
    blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false, transparent: true })); chispa.renderOrder = 22; scene.add(chispa);
  actualizables.push(t => {
    const op = claves(c.op, t, 1), d = t - t0, e = suave(d / .7);
    g.visible = op > .01 && d > 0; chispa.visible = false;
    if (!g.visible) return;
    rosa.scale.setScalar(.2 + .8 * e); rosa.rotation.y = (1 - e) * Math.PI * 1.5;
    rosa.children.forEach(m => { m.material.opacity = op * e * .92; });
    const ka = clamp(d / gi), sobre = Math.sin(ka * Math.PI * 3) * (1 - ka) * .5;
    aguja.rotation.y = ang + (1 - suave(ka)) * Math.PI * 5 + sobre;
    aguja.material.opacity = op * e;
    const kh = suave((d - gi) / .8);
    haz.visible = kh > .001; haz.scale.set(1 + .3 * Math.sin(t * 9), dist * kh, 1); haz.material.opacity = op * .75 * (1 - .3 * Math.max(0, (d - gi - .8) / 2));
    if (kh > .001) { chispa.visible = true; chispa.position.set(base.x + dx * kh, base.y + .3, base.z + dz * kh);
      chispa.scale.setScalar(1.6 + .4 * Math.sin(t * 13)); chispa.material.opacity = op * (kh < 1 ? 1 : .6); }
  });
}
