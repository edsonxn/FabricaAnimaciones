// Capas propias de fo_secretos_15 (24-dic-2026). Se cargan con "modulos"; el núcleo no cambia.
//   onda_aire   señal que sale de la punta de una antena: arcos de cara a la cámara que se abren y se apagan (T3 «lleno de antenas»)
export function registrar(api) {
  const { THREE, claves, P, actualizables } = api;
  const scene = api.scene || api.E?.scene, cam = () => api.camera || api.cam;
  // c: u, v, dy (altura de la punta), t0, t1, color, radio (.9), n (3), cada (.8 s), grosor (.05)
  function capaOndaAire(c) {
    const n = c.n || 3, R = c.radio || .9, per = c.cada || .8, t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, g = [];
    for (let i = 0; i < n; i++) {
      const gr = new THREE.Group();
      for (const a of [-.62, Math.PI - .62]) {
        const m = new THREE.Mesh(new THREE.RingGeometry(1 - (c.grosor || .05), 1, 40, 1, a, 1.24),
          new THREE.MeshBasicMaterial({ color: c.color || '#ffc04a', transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false }));
        m.renderOrder = 12; gr.add(m);
      }
      scene.add(gr); g.push(gr);
    }
    actualizables.push(t => g.forEach((gr, i) => {
      const e = t - t0 - i * per / n, k = ((e % per) + per) % per / per; gr.visible = e > 0 && t < t1; if (!gr.visible) return;
      gr.position.copy(P(c.u, c.v, c.dy || 1)); const C = cam(); if (C) gr.quaternion.copy(C.quaternion);
      gr.scale.setScalar(.12 + R * k); for (const m of gr.children) m.material.opacity = Math.sin(Math.PI * Math.min(1, k * 1.15)) * .9 * claves(c.op, t, 1);
    }));
  }
  // c: de [u, v, dy], a [u, v, dy], t0, t1, color, hilos (5), ancho (.12), tam (.03): hilos de voz que salen de `de`, serpentean y llegan a `a`
  function capaSusurro(c) {
    const H = c.hilos || 5, N = 90, n = H * N, pos = new Float32Array(n * 3), col = new Float32Array(n * 3), C0 = new THREE.Color(c.color || '#b9ffd0');
    const cv = document.createElement('canvas'); cv.width = cv.height = 32; const g = cv.getContext('2d'), gr = g.createRadialGradient(16, 16, 0, 16, 16, 16);
    gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 32, 32);
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
    const m = new THREE.Points(geo, new THREE.PointsMaterial({ size: c.tam || .03, map: new THREE.CanvasTexture(cv), vertexColors: true, transparent: true, depthWrite: false,
      blending: THREE.AdditiveBlending, sizeAttenuation: true, fog: false })); m.frustumCulled = false; m.renderOrder = 12; scene.add(m);
    const t0 = c.t0 ?? 0, t1 = c.t1 ?? 1e9, an = c.ancho || .12;
    actualizables.push(t => {
      m.visible = t > t0 && t < t1 + .6; if (!m.visible) return;
      const A = P(c.de[0], c.de[1], c.de[2] || 0), B = P(c.a[0], c.a[1], c.a[2] || 0), k = Math.min(1, (t - t0) / .9), fin = Math.max(0, 1 - Math.max(0, t - t1) / .6);
      for (let h = 0; h < H; h++) for (let i = 0; i < N; i++) {
        const s = i / (N - 1), j = (h * N + i) * 3, w = an * Math.sin(Math.PI * s), f = h * 1.7;
        pos[j] = A.x + (B.x - A.x) * s + w * Math.sin(s * 9 - t * 3.1 + f); pos[j + 1] = A.y + (B.y - A.y) * s + .28 * Math.sin(Math.PI * s) * (.6 + .2 * h) + w * .6 * Math.cos(s * 7 - t * 2.3 + f * 2);
        pos[j + 2] = A.z + (B.z - A.z) * s + w * Math.cos(s * 8 - t * 2.7 + f);
        const q = s < k ? fin * Math.pow(Math.max(0, Math.sin(s * 11 - t * 6 + f)), 2) * (1 - .5 * s) : 0;
        col[j] = C0.r * q; col[j + 1] = C0.g * q; col[j + 2] = C0.b * q;
      }
      geo.attributes.position.needsUpdate = true; geo.attributes.color.needsUpdate = true;
    });
  }
  // lanzallamas: chorro de bocanadas que sale de la boquilla (`de` = [u, v, dy]) hacia `a`, crece, se enfría y suelta humo; se corta en t1
  function capaLanzallamas(c) {
    const cv = document.createElement('canvas'); cv.width = cv.height = 64; const g = cv.getContext('2d'); let s = c.semilla || 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 26; i++) { const x = 32 + (r() - .5) * 30, y = 32 + (r() - .5) * 30, R = 6 + r() * 12, q = g.createRadialGradient(x, y, 0, x, y, R); q.addColorStop(0, 'rgba(255,255,255,.34)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 64, 64); }
    const tex = new THREE.CanvasTexture(cv), n = c.n || 170, vida = c.vida || .5, dur = c.t1 - c.t0, L = [];
    const C1 = new THREE.Color('#fff0b0'), C2 = new THREE.Color('#ff8a1e'), C3 = new THREE.Color('#a51f06'), CH = new THREE.Color('#1c1612');
    for (let i = 0; i < n; i++) {
      const humo = i % 6 === 5, m = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, blending: humo ? THREE.NormalBlending : THREE.AdditiveBlending, opacity: 0, fog: false });
      const sp = new THREE.Sprite(m); sp.renderOrder = humo ? 9 : 10; scene.add(sp); L.push({ sp, m, humo, t: c.t0 + dur * (i + r()) / n, v: vida * (.75 + r() * .5) * (humo ? 1.9 : 1), a: r() * 6.28, b: r() * 6.28, w: r(), g: r() * 6.28 });
    }
    actualizables.push(t => {
      const A = P(c.de[0], c.de[1], c.de[2]), B = P(c.a[0], c.a[1], c.a[2]);
      for (const p of L) {
        const k = (t - p.t) / p.v; p.sp.visible = k > 0 && k < 1; if (!p.sp.visible) continue;
        const e = 1 - Math.pow(1 - k, 1.7), ab = (c.cono || .13) * e * Math.sqrt(p.w);
        p.sp.position.set(A.x + (B.x - A.x) * e + ab * Math.cos(p.a) * .4, A.y + (B.y - A.y) * e + ab * Math.sin(p.b) + (p.humo ? .3 : .1) * k * k, A.z + (B.z - A.z) * e + ab * Math.sin(p.a));
        p.sp.scale.setScalar((c.tam || .3) * (.16 + .84 * Math.pow(k, .75)) * (p.humo ? 1.25 : 1)); p.m.rotation = p.g + t * 2.5 * (p.w - .5);
        if (p.humo) { p.m.color.copy(CH); p.m.opacity = .3 * Math.sin(Math.PI * k) * Math.min(1, k * 1.6); }
        else { p.m.color.copy(k < .35 ? C1 : C2).lerp(k < .35 ? C2 : C3, k < .35 ? k / .35 : (k - .35) / .65); p.m.opacity = (c.brillo || .62) * Math.min(1, k * 9) * Math.pow(1 - k, .8); }
      }
    });
  }
  // tierra pisada: óvalo de borde roto con el suelo REAL del juego en mosaico, A RAS del mapa plano (recibe sombras). u, v, rx, ry (unidades), tex, tam (lado del mosaico), tono, op
  async function capaTierra(c) {
    const im = await api.cargarImg(c.tex), W = 2048, H = Math.max(256, Math.round(W * c.ry / c.rx)), k = W / (2 * c.rx), L = (c.tam || 1.6) * k;
    let s = c.semilla || 5; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d');
    const lo = document.createElement('canvas'); lo.width = lo.height = Math.max(8, Math.ceil(L)); const gl = lo.getContext('2d'); gl.filter = `brightness(${c.brillo || 1})`; gl.drawImage(im, 0, 0, lo.width, lo.height);
    // 25-dic: el filtro va UNA vez en la pieza; con el filtro en cada drawImage el proceso de GPU se inflaba a 23 GB (T6, 456 piezas)
    for (let y = 0; y < H; y += L) for (let x = 0; x < W; x += L) g.drawImage(lo, x, y, L + 1, L + 1);
    g.globalCompositeOperation = 'multiply'; g.fillStyle = c.tono || '#d8c49c'; g.fillRect(0, 0, W, H);
    const mk = document.createElement('canvas'); mk.width = W; mk.height = H; const q = mk.getContext('2d');
    q.fillStyle = '#fff'; q.filter = 'blur(26px)'; q.beginPath();
    const f = [r() * 6.28, r() * 6.28, r() * 6.28];
    for (let i = 0; i <= 220; i++) { const a = i / 220 * 6.2832, R = .84 + .05 * Math.sin(3 * a + f[0]) + .035 * Math.sin(7 * a + f[1]) + .02 * Math.sin(17 * a + f[2]); q.lineTo(W / 2 + W / 2 * R * Math.cos(a), H / 2 + H / 2 * R * Math.sin(a)); }
    q.fill(); q.filter = 'blur(5px)';
    for (let i = 0; i < 260; i++) { const a = r() * 6.2832, R = .80 + .16 * r(), z = 3 + 15 * r() * r(); q.globalAlpha = .35 + .5 * r(); q.beginPath(); q.arc(W / 2 + W / 2 * R * Math.cos(a), H / 2 + H / 2 * R * Math.sin(a), z, 0, 6.2832); q.fill(); }
    g.globalCompositeOperation = 'destination-in'; g.drawImage(mk, 0, 0);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(2 * c.rx, 2 * c.ry), new THREE.MeshStandardMaterial({ map: tex, transparent: true, depthWrite: false, roughness: 1, metalness: 0, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }));
    m.rotation.x = -Math.PI / 2; m.receiveShadow = true; m.renderOrder = -1; scene.add(m);          // antes que todo lo translúcido (manchas de contacto, espectros): con 3 los tapaba
    actualizables.push(t => { const o = claves(c.op, t, 1); m.visible = o > .01; if (!m.visible) return; m.material.opacity = o; m.position.copy(P(c.u, c.v, c.alt ?? .004)); });
  }
  // llamas: lenguas de fuego pequeñas que siguen el suelo en cada cuadro (velas, fogata). puntos [[u, v, dy, alto, t0]…], ancho (.42), n (3), halo (.5), op
  function capaLlama(c) {
    const cv = document.createElement('canvas'); cv.width = 64; cv.height = 128; const g = cv.getContext('2d');
    const gr = g.createRadialGradient(32, 92, 2, 32, 84, 40); gr.addColorStop(0, 'rgba(255,250,215,1)'); gr.addColorStop(.35, 'rgba(255,196,84,.95)'); gr.addColorStop(.75, 'rgba(255,104,20,.55)'); gr.addColorStop(1, 'rgba(200,40,0,0)');
    g.fillStyle = gr; g.beginPath(); g.moveTo(32, 2); g.bezierCurveTo(40, 42, 58, 64, 54, 96); g.bezierCurveTo(50, 126, 14, 126, 10, 96); g.bezierCurveTo(6, 64, 26, 44, 32, 2); g.fill();
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const ch = document.createElement('canvas'); ch.width = ch.height = 64; const h = ch.getContext('2d'), hr = h.createRadialGradient(32, 32, 0, 32, 32, 32); hr.addColorStop(0, 'rgba(255,180,80,.7)'); hr.addColorStop(1, 'rgba(255,110,20,0)'); h.fillStyle = hr; h.fillRect(0, 0, 64, 64);
    const texH = new THREE.CanvasTexture(ch), N = c.n || 3, S = (t, o) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); m.renderOrder = o; scene.add(m); return m; };
    const L = (c.puntos || []).map((p, i) => ({ p, halo: S(texH, 10), ll: Array.from({ length: N }, (_, j) => { const m = S(tex, 11); m.center.set(.5, .06); return { m, f: i * 2.1 + j * 1.7 }; }) }));
    actualizables.push(t => L.forEach(o => {
      const [u, v, dy, al, t0 = c.t0 ?? 0] = o.p, op = claves(c.op, t, 1) * Math.max(0, Math.min(1, (t - t0) / .25)), A = P(u, v, dy);
      o.halo.visible = op > .01; o.halo.position.set(A.x, A.y + al * .45, A.z); o.halo.scale.setScalar(al * (c.halo ?? .5) * 5); o.halo.material.opacity = op * (.32 + .06 * Math.sin(t * 13 + o.p[0] * 900));
      o.ll.forEach((q, j) => { q.m.visible = op > .01; const w = Math.sin(t * 11 + q.f) * .5 + Math.sin(t * 17.3 + q.f * 2) * .5, d = N > 3 ? al * (c.junta ?? .42) : al * .03, alt = c.junta ? [1, .62, .8, .45, .7][j % 5] : 1;
        q.m.position.set(A.x + d * Math.sin(q.f * 3.1), A.y, A.z + d * Math.cos(q.f * 2.3)); q.m.scale.set(al * (c.ancho ?? .42) * (1 - .08 * w), al * alt * (.8 + .2 * w - .08 * (j % 3)), 1); q.m.material.rotation = .07 * Math.sin(t * 7 + q.f); q.m.material.opacity = op * (N > 3 ? .5 : .7); });
    }));
  }
  // sombra larga de alguien que está fuera de cuadro: su silueta real tendida sobre el suelo. pies [[t, u, v]…], cabeza [[t, u, v]…] (hora local), ancho (en los pies), ensancha (1.3; `abre` NO: toma() la vuelve hora), tex, op
  async function capaSombra(c) {
    const im = await api.cargarImg(c.tex), tex = new THREE.CanvasTexture((() => { const k = document.createElement('canvas'); k.width = im.width; k.height = im.height; k.getContext('2d').drawImage(im, 0, 0); return k; })());
    tex.anisotropy = 16; const NX = 10, NY = 48, geo = new THREE.PlaneGeometry(1, 1, NX, NY), pos = geo.attributes.position;
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex, color: c.color || '#0a0806', transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -6 }));
    m.frustumCulled = false; m.renderOrder = 0; scene.add(m);
    const va = (K, t) => { let i = 0; if (t <= K[0][0]) return K[0].slice(1); while (i < K.length - 1 && t > K[i + 1][0]) i++; if (i >= K.length - 1) return K[K.length - 1].slice(1);
      let s = (t - K[i][0]) / (K[i + 1][0] - K[i][0]); s = s * s * (3 - 2 * s); return [K[i][1] + (K[i + 1][1] - K[i][1]) * s, K[i][2] + (K[i + 1][2] - K[i][2]) * s]; };
    actualizables.push(t => {
      const o = claves(c.op, t, 1); m.visible = o > .01; if (!m.visible) return; m.material.opacity = o;
      const p = va(c.pies, t), h = va(c.cabeza, t), dz = 1, du = h[0] - p[0], dv = h[1] - p[1], L = Math.hypot(du, dv) || 1e-6, nu = -dv / L, nv = du / L;
      for (let j = 0; j <= NY; j++) for (let i = 0; i <= NX; i++) {                 // fila 0 = cabeza (v = 1 de la textura)
        const s = 1 - j / NY, w = (i / NX - .5) * (c.ancho || .5) / 100 * (1 + ((c.ensancha || 1.3) - 1) * s), q = P(p[0] + du * s + nu * w, p[1] + dv * s + nv * w, .008); pos.setXYZ(j * (NX + 1) + i, q.x, q.y, q.z);
      }
      pos.needsUpdate = true;
    });
  }
  return { sombra_s15: capaSombra, tierra_s15: capaTierra, llama_s15: capaLlama, onda_aire: capaOndaAire, susurro: capaSusurro, lanzallamas: capaLanzallamas };
}
