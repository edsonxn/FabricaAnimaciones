
// ================================================================================= er_midra_atrocidades (10-dic-2026) · _md3
// Capas NUEVAS de T3 (N.º 4, «La servidumbre que se quedó ciega»). Copia de trabajo en videos/er_midra_atrocidades/atlas/js/.
function _lienzoMd3(w, h, dibuja) {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h; dibuja(cv.getContext('2d'), w, h);
  const tx = new THREE.CanvasTexture(cv); tx.anisotropy = 4; tx.colorSpace = THREE.SRGBColorSpace; return tx;
}
function _planoMd3(tx, w, h, o, aditivo) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false,
    depthTest: false, side: THREE.DoubleSide, blending: aditivo ? THREE.AdditiveBlending : THREE.NormalBlending }));
  m.renderOrder = o; scene.add(m); return m;
}

// LIBROS_MD3 (T3: «casi todo el mundo ABRE esos manuales para ver qué FRASCO desbloquea. Nadie lee el PÁRRAFO de arriba. Y
// fíjate dónde están»): los tres Manuales de artesano lunático flotan sobre su sitio REAL y se abren (las dos páginas se
// despliegan desde el lomo); en `frasco` un frasco de llama sale de la página derecha y sube brillando (lo que todos buscan);
// `parrafo` (claves 0-1) enciende en oro el párrafo de arriba de la página izquierda (lo que nadie lee); en `cae` los libros
// se cierran y bajan a su sitio, donde queda un anillo que late. Campos: libros [{u, v, t (local)}], tam (1.6), alto (2.4),
// frasco (local), sale (claves 0-1: el párrafo encendido), cae (local), op (claves).
function capaLibrosMd3(c) {
  const tam = c.tam || 1.6, alto = c.alto ?? 2.4;
  const pagI = _lienzoMd3(256, 340, (g, w, h) => {
    g.fillStyle = '#e8dcc0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#7a5a30'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6);
    g.fillStyle = '#2a1c10';
    for (let k = 0; k < 4; k++) g.fillRect(22, 28 + k * 18, w - 44 - (k === 3 ? 70 : 0), 7);
    g.fillStyle = '#6c5a44';
    for (let k = 0; k < 9; k++) g.fillRect(22, 130 + k * 20, w - 44 - (k % 3 === 2 ? 50 : 0), 5);
  });
  const pagD = _lienzoMd3(256, 340, (g, w, h) => {
    g.fillStyle = '#e8dcc0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#7a5a30'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6);
    g.strokeStyle = '#3a2614'; g.lineWidth = 5; g.beginPath(); g.arc(w / 2, 150, 52, 0, Math.PI * 2); g.stroke();
    g.strokeRect(w / 2 - 16, 62, 32, 40); g.fillStyle = '#c8891e'; g.beginPath(); g.arc(w / 2, 158, 40, 0, Math.PI); g.fill();
    g.fillStyle = '#6c5a44'; for (let k = 0; k < 4; k++) g.fillRect(30, 232 + k * 20, w - 60, 5);
  });
  const brillo = _lienzoMd3(256, 128, (g, w, h) => {
    const gr = g.createRadialGradient(w / 2, h / 2, 4, w / 2, h / 2, w / 2);
    gr.addColorStop(0, 'rgba(255,214,110,1)'); gr.addColorStop(1, 'rgba(255,170,40,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
  const tFr = texturaRadial('rgba(255,236,150,1)', 'rgba(255,140,20,0)');
  const W = tam * .75, H = tam;
  const L = (c.libros || []).map(b => {
    const piv = new THREE.Group(); scene.add(piv);
    const izq = _planoMd3(pagI, W, H, 20), der = _planoMd3(pagD, W, H, 20), par = _planoMd3(brillo, W * 1.1, H * .42, 21, true);
    scene.remove(izq); scene.remove(der); scene.remove(par); piv.add(izq); piv.add(der); piv.add(par);
    const fr = new THREE.Sprite(new THREE.SpriteMaterial({ map: tFr, blending: THREE.AdditiveBlending, depthTest: false,
      depthWrite: false, transparent: true })); fr.renderOrder = 22; scene.add(fr);
    const ani = new THREE.Mesh(new THREE.RingGeometry(.8, 1, 48).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({
      color: '#ffd27a', transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    ani.renderOrder = 13; scene.add(ani);
    return { b, piv, izq, der, par, fr, ani, S: P(b.u, b.v, 0) };
  });
  actualizables.push(t => {
    camaraAhora(t);
    const op = claves(c.op, t, 1), kp = clamp(claves(c.sale, t, 0));
    for (const o of L) {
      const t0 = o.b.t ?? 0, ka = suave((t - t0) / .5), abre = suave((t - t0 - .25) / .7);
      const kc = c.cae != null ? suave((t - c.cae) / .9) : 0;
      const vis = op * ka;
      o.piv.visible = vis > .01 && kc < .99;
      if (o.piv.visible) {
        const y = o.S.y + alto * (1 - kc) + .12 * Math.sin(t * 1.6 + o.b.u * 40) + .3;
        o.piv.position.set(o.S.x, y, o.S.z); o.piv.quaternion.copy(camera.quaternion);
        const ab = abre * (1 - kc), s = 1 - .6 * kc;
        o.piv.scale.setScalar(s * (1 + .25 * Math.exp(-Math.max(t - t0, 0) * 4)));
        o.izq.scale.x = Math.max(ab, .02); o.izq.position.x = -W / 2 * ab; o.der.scale.x = Math.max(ab, .02); o.der.position.x = W / 2 * ab;
        o.izq.material.opacity = o.der.material.opacity = vis;
        o.par.position.set(-W / 2 * ab, H * .3, .01); o.par.scale.x = Math.max(ab, .02);
        o.par.material.opacity = vis * kp * ab * (.75 + .25 * Math.sin(t * 5));
      }
      const kf = c.frasco != null ? clamp((t - c.frasco - (o.b.t ?? 0) * 0) / 1.6) : 0;
      o.fr.visible = vis > .01 && kf > 0 && kf < 1 && kc < .5;
      if (o.fr.visible) {
        const p = o.piv.position, dx = new THREE.Vector3(W / 2, H * .1, 0).applyQuaternion(camera.quaternion);
        o.fr.position.set(p.x + dx.x, p.y + dx.y + 1.6 * suave(kf), p.z + dx.z);
        o.fr.scale.setScalar(tam * (.5 + .5 * suave(kf * 2))); o.fr.material.opacity = vis * Math.sin(Math.PI * kf);
      }
      const kr = (c.cae != null ? suave((t - c.cae - .7) / .4) : 0) * (c.t1 != null ? 1 - suave((t - c.t1) / .5) : 1);
      o.ani.visible = vis * kr > .01;
      if (o.ani.visible) { const w = ((t - c.cae) % 1.3) / 1.3; o.ani.position.set(o.S.x, o.S.y + .08, o.S.z);
        o.ani.scale.setScalar(tam * (.35 + 1.1 * w)); o.ani.material.opacity = vis * kr * (1 - w); }
    }
  });
}

// RATAS_MD3 (T3: «solo el tercero se quedó dentro, en un cuarto OSCURO lleno de RATAS»): un charco de oscuridad se abre sobre
// el sitio real del manual 3 y lo llenan ratas (silueta negra con ojos rojos) que corretean en círculos; `crece` (local) pasa
// de pocas a todas. Campos: u, v, radio (1.6), n (36), t0, crece, t1, tam (.42), op.
function capaRatasMd3(c) {
  const R = c.radio || 1.6, N = c.n || 36, q = rnd(c.semilla || 77), tam = c.tam || .42, C0 = P(c.u, c.v, .05);
  const tOsc = _lienzoMd3(128, 128, (g, w, h) => {
    const gr = g.createRadialGradient(w / 2, h / 2, 2, w / 2, h / 2, w / 2);
    gr.addColorStop(0, 'rgba(0,0,0,.92)'); gr.addColorStop(.6, 'rgba(4,2,2,.75)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
  const osc = new THREE.Mesh(new THREE.PlaneGeometry(R * 3, R * 3).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tOsc,
    transparent: true, depthWrite: false, depthTest: false })); osc.position.copy(C0); osc.renderOrder = 12; scene.add(osc);
  const tRata = _lienzoMd3(128, 64, (g) => {
    g.fillStyle = '#120c0a'; g.beginPath(); g.ellipse(58, 32, 34, 15, 0, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.ellipse(96, 32, 14, 9, 0, 0, Math.PI * 2); g.fill();
    g.strokeStyle = '#120c0a'; g.lineWidth = 4; g.beginPath(); g.moveTo(26, 32); g.quadraticCurveTo(8, 18, 2, 40); g.stroke();
  });
  const tOjo = texturaRadial('rgba(255,60,40,1)', 'rgba(255,0,0,0)');
  const Rs = [];
  for (let k = 0; k < N; k++) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(tam * 2, tam).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tRata,
      transparent: true, depthWrite: false, depthTest: false })); m.renderOrder = 13; scene.add(m);
    const ojo = new THREE.Sprite(new THREE.SpriteMaterial({ map: tOjo, blending: THREE.AdditiveBlending, depthTest: false,
      depthWrite: false, transparent: true })); ojo.renderOrder = 14; scene.add(ojo);
    Rs.push({ m, ojo, r: R * (.25 + .7 * q()), w: (q() < .5 ? -1 : 1) * (.9 + q() * 1.6), f: q() * 6.3, d: k / N, y: q() * .05 });
  }
  actualizables.push(t => {
    const vis = claves(c.op, t, 1) * suave((t - (c.t0 ?? 0)) / .6) * (c.t1 != null ? 1 - suave((t - c.t1) / .5) : 1);
    osc.visible = vis > .01; osc.material.opacity = vis; osc.scale.setScalar(.6 + .4 * suave((t - (c.t0 ?? 0)) / .9));
    const cuantas = c.crece != null ? .25 + .75 * suave((t - c.crece) / 1.5) : 1;
    for (const r of Rs) {
      const on = vis > .01 && r.d < cuantas; r.m.visible = r.ojo.visible = on; if (!on) continue;
      const a = r.f + r.w * t, rr = r.r * (1 + .12 * Math.sin(t * 3 + r.f));
      const x = C0.x + Math.cos(a) * rr, z = C0.z + Math.sin(a) * rr, h = a + Math.sign(r.w) * Math.PI / 2;
      r.m.position.set(x, C0.y + .03 + r.y, z); r.m.rotation.y = -h; r.m.material.opacity = vis;
      r.ojo.position.set(x + Math.cos(h) * tam * .85, C0.y + .12, z + Math.sin(h) * tam * .85);
      r.ojo.scale.setScalar(tam * .45 * (.8 + .2 * Math.sin(t * 9 + r.f))); r.ojo.material.opacity = vis;
    }
  });
}

// PARPADO_MD3 (T3: «solo que su dueño ya NO VEÍA»): la vista del espectador se apaga como la del artesano: dos párpados
// negros de borde blando bajan y suben desde los bordes de la pantalla y el centro se vela de rojo quemado. `cierra` (claves
// 0-1: 1 = casi cerrado), color del velo ('#5a1a08'), op.
function capaParpadoMd3(c) {
  const tP = _lienzoMd3(64, 256, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(.72, 'rgba(0,0,0,1)');
    gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
  const tV = texturaRadial('rgba(255,110,40,0)', c.color || 'rgba(90,26,8,1)');
  const mk = (tx, o) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tx, transparent: true,
    depthWrite: false, depthTest: false })); m.renderOrder = o; m.frustumCulled = false; scene.add(m); return m; };
  const arr = mk(tP, 60), aba = mk(tP, 60), velo = mk(tV, 59);
  actualizables.push(t => {
    camaraAhora(t);                          // la cámara de ESTE cuadro (las capas corren antes que camaraEn)
    const k = clamp(claves(c.cierra, t, 0)) * claves(c.op, t, 1) * (t >= (c.t0 ?? -1e9) ? 1 : 0), on = k > .005;
    arr.visible = aba.visible = velo.visible = on; if (!on) return;
    const d = 1, hV = 2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * d, wV = hV * camera.aspect;
    const fw = new THREE.Vector3(0, 0, -d).applyQuaternion(camera.quaternion), up = new THREE.Vector3(0, 1, 0).applyQuaternion(camera.quaternion);
    const base = camera.position.clone().add(fw), hp = hV * .75;
    for (const [m, s] of [[arr, 1], [aba, -1]]) {
      const cen = hV / 2 + hp / 2 - k * hp * .62;
      m.position.copy(base).addScaledVector(up, s * cen); m.quaternion.copy(camera.quaternion); m.scale.set(wV * 1.1, hp, 1);
      if (s < 0) m.rotateZ(Math.PI);
    }
    velo.position.copy(base); velo.quaternion.copy(camera.quaternion); velo.scale.set(wV * 1.2, hV * 1.2, 1); velo.material.opacity = k * .85;
  });
}

// LLAMAS_MD3 (T3: «la casa sigue HABITADA … las primeras llamas que FABRICAS con sus manuales las recoges de un cadáver en un
// BALCÓN de la casa, justo donde uno de esos muertos te la LANZA A LA CARA»): `velas` [[u, v]] se encienden una a una en la casa
// desde `habitada` (local) y titilan; en `fabrica` (local) brota una llama frenética sobre cada sitio de `de` [[u, v]] (los
// manuales) y vuela en arco hasta el `balcon` [u, v], donde se juntan en una sola; en `lanza` (local) esa llama sale disparada
// hacia la cámara y revienta en un fogonazo amarillo que llena la pantalla (`fogonazo` s). Campos: color ('#ffd23a'), op.
function capaLlamasMd3(c) {
  const col = c.color || '#ffd23a', tV = texturaRadial('rgba(255,214,140,1)', 'rgba(255,120,30,0)');
  const tL = texturaRadial('rgba(255,250,200,1)', 'rgba(255,200,30,0)');
  const spr = (tx, o) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, blending: THREE.AdditiveBlending,
    depthWrite: false, depthTest: false, transparent: true })); s.renderOrder = o; scene.add(s); return s; };
  const q = rnd(c.semilla || 5);
  const V = (c.velas || []).map((p, k) => ({ s: spr(tV, 15), P: P(p[0], p[1], .25), d: k * .18 + q() * .1, f: q() * 7 }));
  const B = c.balcon ? P(c.balcon[0], c.balcon[1], .5) : null;
  const Ls = (c.de || []).map((p, k) => ({ s: spr(tL, 18), A: P(p[0], p[1], .5), d: k * .35, tr: [0, 1, 2, 3].map(() => spr(tL, 17)) }));
  const nuc = spr(tL, 19), bola = spr(tL, 24), estela = [0, 1, 2, 3, 4, 5].map(() => spr(tL, 23));
  const fog = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: col, transparent: true, depthWrite: false,
    depthTest: false, blending: THREE.AdditiveBlending })); fog.renderOrder = 70; fog.frustumCulled = false; scene.add(fog);
  const vol = 1.8;
  actualizables.push(t => {
    camaraAhora(t);
    const op = claves(c.op, t, 1) * (t >= (c.t0 ?? -1e9) - .05 ? 1 : 0);
    for (const v of V) {
      const k = c.habitada != null ? suave((t - c.habitada - v.d) / .25) : 0; v.s.visible = op * k > .01; if (!v.s.visible) continue;
      const fl = .7 + .3 * Math.sin(t * 11 + v.f) * Math.sin(t * 7.3 + v.f * 2);
      v.s.position.copy(v.P); v.s.scale.setScalar(1.5 * fl * (1 + .6 * Math.exp(-(t - c.habitada - v.d) * 5))); v.s.material.opacity = op * k * fl;
    }
    let junt = 0;
    for (const l of Ls) {
      const t0 = (c.fabrica ?? 1e9) + l.d, k = (t - t0 - .5) / vol, ap = suave((t - t0) / .4);
      const on = op * ap > .01 && t < (c.lanza ?? 1e9);
      l.s.visible = on; l.tr.forEach(s => s.visible = on && k > 0 && k < 1);
      if (!on) continue;
      const kk = clamp(k), e = suave(kk), pos = l.A.clone().lerp(B, e); pos.y += Math.sin(Math.PI * kk) * 5;
      l.s.position.copy(pos); l.s.scale.setScalar((1.1 + .2 * Math.sin(t * 13)) * (kk >= 1 ? .6 : 1)); l.s.material.opacity = op * ap * (kk >= 1 ? .5 : 1);
      l.tr.forEach((s, j) => { const kj = clamp(kk - (j + 1) * .045), pj = l.A.clone().lerp(B, suave(kj)); pj.y += Math.sin(Math.PI * kj) * 5;
        s.position.copy(pj); s.scale.setScalar(.8 - j * .15); s.material.opacity = op * (.5 - j * .1); });
      junt += kk >= 1 ? 1 : 0;
    }
    const tj = (c.fabrica ?? 1e9) + .5 + vol;
    const kn = suave((t - tj) / .4) * op; nuc.visible = B && kn > .01 && t < (c.lanza ?? 1e9);
    if (nuc.visible) { nuc.position.copy(B); nuc.scale.setScalar(1.6 + .5 * junt / Math.max(Ls.length, 1) + .25 * Math.sin(t * 9)); nuc.material.opacity = kn; }
    const kb = c.lanza != null ? (t - c.lanza) / (c.vuelo || .9) : -1;
    bola.visible = B && kb >= 0 && kb < 1; estela.forEach(s => s.visible = bola.visible);
    const C = camera.position.clone().add(new THREE.Vector3(0, 0, -1.2).applyQuaternion(camera.quaternion));
    if (bola.visible) {
      const e = kb * kb, p = B.clone().lerp(C, e); p.y += Math.sin(Math.PI * kb) * 2.5;
      bola.position.copy(p); bola.scale.setScalar(1.6 + 2.5 * e); bola.material.opacity = op;
      estela.forEach((s, j) => { const ej = Math.max(kb - (j + 1) * .05, 0) ** 2, pj = B.clone().lerp(C, ej); pj.y += Math.sin(Math.PI * Math.max(kb - (j + 1) * .05, 0)) * 2.5;
        s.position.copy(pj); s.scale.setScalar((1.4 + 2 * ej) * (1 - j * .12)); s.material.opacity = op * (.6 - j * .08); });
    }
    const kf = kb >= 1 ? (t - c.lanza - (c.vuelo || .9)) / (c.fogonazo || .7) : -1;
    fog.visible = kf >= 0 && kf < 1;
    if (fog.visible) {
      const d = 1, hV = 2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * d;
      fog.position.copy(camera.position).add(new THREE.Vector3(0, 0, -d).applyQuaternion(camera.quaternion));
      fog.quaternion.copy(camera.quaternion); fog.scale.set(hV * camera.aspect * 1.2, hV * 1.2, 1); fog.material.opacity = (1 - kf) ** 1.5;
    }
  });
}
