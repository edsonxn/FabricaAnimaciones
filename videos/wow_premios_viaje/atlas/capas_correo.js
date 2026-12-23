// Capas de correo de wow_premios_viaje (Gavilán, 21-dic-2026). Opt-in: escena.modulos = [..., "/videos/wow_premios_viaje/atlas/capas_correo.js"].
//   hilo        aguja con hilo que cose una lista de zonas: vuela en arco, clava y el hilo queda en puntadas; un lacre numerado sella cada parada
//   matasellos  tampón de madera que baja, golpea y deja la tinta en el mapa
//   etiqueta    etiqueta de equipaje atada con cordel; cada renglón se estampa a su segundo
//   sobre_luto  sobre con borde negro que cae, y al abrirse la solapa deja salir luz de fantasma
//   moneda      moneda con dos caras (dos íconos) que gira sobre el mapa, cae y se queda
export function registrar(api) {
  const { THREE, MAPA, claves, rnd, clamp, P, cargarImg, actualizables, anclasDef } = api;
  const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), xz = (u, v) => [(u - .5) * MAPA, (v - .5) * api.D], suave = k => k * k * (3 - 2 * k), rad = Math.PI / 180;
  let _f; const fuente = () => _f ||= (async () => { for (const [n, a] of [['FrizC', 'frizqt__.ttf'], ['MorfC', 'morpheus.ttf']]) { const f = new FontFace(n, `url(/videos/_kit_atlas3d/wx/fonts/${a})`); await f.load(); document.fonts.add(f); } })();
  const lienzo = (w, h) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; return [cv, cv.getContext('2d')]; };
  const tex = cv => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t; };
  const papel = (g, w, h, base, r) => { g.fillStyle = base; g.fillRect(0, 0, w, h); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${r() < .5 ? '70,44,16' : '255,246,220'},${r() * .07})`; g.fillRect(r() * w, r() * h, 1 + r() * 26, 1 + r() * 2); }
    for (let i = 0; i < 9; i++) { const x = r() * w, y = r() * h, q = 60 + r() * 200, d = g.createRadialGradient(x, y, 0, x, y, q); d.addColorStop(0, `rgba(96,58,20,${.05 + r() * .09})`); d.addColorStop(1, 'rgba(96,58,20,0)'); g.fillStyle = d; g.fillRect(0, 0, w, h); } };
  const sombras = o => { o.traverse(m => { if (m.isMesh) m.castShadow = m.receiveShadow = true; }); return o; };
  // tinta gastada: come el dibujo con ruido para que no parezca letra digital
  const gasta = (g, w, h, r, n = 5200) => { g.save(); g.globalCompositeOperation = 'destination-out'; for (let i = 0; i < n; i++) { g.fillStyle = `rgba(0,0,0,${r() * .55})`; const q = r() * 2.6; g.fillRect(r() * w, r() * h, q, q); } g.restore(); };

  // ------------------------------------------------------------------------------------------------ lacre
  function lacre(radio, texto, color, semilla) {
    const [cv, g] = lienzo(256, 256), r = rnd(semilla); g.fillStyle = color; g.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 300; i++) { g.fillStyle = `rgba(${r() < .5 ? '0,0,0' : '255,200,180'},${r() * .06})`; g.beginPath(); g.arc(r() * 256, r() * 256, 4 + r() * 16, 0, 7); g.fill(); }
    if (texto) { g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${String(texto).length > 1 ? 112 : 132}px FrizC`; g.lineJoin = 'round'; g.strokeStyle = 'rgba(40,2,4,.9)'; g.lineWidth = 16; g.strokeText(texto, 128, 134); g.fillStyle = '#ffe3a6'; g.fillText(texto, 128, 134); }
    const na = 72, nr = 16, pos = [], uv = [], ix = [], f = Array.from({ length: 5 }, () => [r() * 6.283, .012 + r() * .03]);
    for (let j = 0; j <= nr; j++) for (let i = 0; i <= na; i++) { const a = i / na * 6.28318, k = j / nr, onda = 1 + f.reduce((s, [q, w], n) => s + w * Math.sin(a * (n + 2) + q), 0), R = radio * k * (1 + (onda - 1) * k * k);
      const h = k < .70 ? .13 : k < .84 ? .13 + .11 * Math.sin((k - .70) / .14 * Math.PI / 2) : .24 * Math.sqrt(Math.max(0, 1 - Math.pow((k - .84) / .16, 2)));
      pos.push(Math.cos(a) * R, h * radio, Math.sin(a) * R); uv.push(.5 + Math.cos(a) * k * .5, .5 - Math.sin(a) * k * .5); }
    for (let j = 0; j < nr; j++) for (let i = 0; i < na; i++) { const a = j * (na + 1) + i, b = a + na + 1; ix.push(a, a + 1, b, b, a + 1, b + 1); }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(ix); geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ map: tex(cv), roughness: .42, clearcoat: .55, clearcoatRoughness: .3, side: THREE.DoubleSide })); m.castShadow = m.receiveShadow = true; return m;
  }
  // c: puntos [[u, v]], tiempos [s de llegada a cada punto], vuela (fracción del tramo que tarda en volar), grueso (claves, radio), color, sello {radio, color}, y, op
  async function capaHilo(c) {
    await fuente(); const n = c.puntos.length, N = 110, RAD = 7, K = c.puntos.map(([u, v]) => { const [x, z] = xz(u, v); return V3(x, 0, z); }), r = rnd(c.semilla || 3);
    const [cv, g] = lienzo(64, 64); g.fillStyle = c.color || '#b01f24'; g.fillRect(0, 0, 64, 64); g.lineWidth = 9; for (let i = -64; i < 128; i += 21) { g.strokeStyle = 'rgba(60,4,8,.55)'; g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 40, 64); g.stroke(); g.strokeStyle = 'rgba(255,170,150,.35)'; g.beginPath(); g.moveTo(i + 9, 0); g.lineTo(i + 49, 64); g.stroke(); }
    const tx = tex(cv); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; const mat = new THREE.MeshStandardMaterial({ map: tx, roughness: .85 });
    const H = []; for (let h = 0; h < n - 1; h++) { const a = K[h], b = K[h + 1], L = a.distanceTo(b), lat = V3(-(b.z - a.z), 0, b.x - a.x).normalize().multiplyScalar(L * (.05 + r() * .05) * (r() < .5 ? -1 : 1));
      const geo = new THREE.BufferGeometry(), nv = (N + 1) * (RAD + 1), p = new Float32Array(nv * 3), q = new Float32Array(nv * 3), uv = new Float32Array(nv * 2), ix = [];
      for (let i = 0; i <= N; i++) for (let j = 0; j <= RAD; j++) { const k = i * (RAD + 1) + j; uv[k * 2] = i / N * L * 1.6; uv[k * 2 + 1] = j / RAD; if (i < N && j < RAD) ix.push(k, k + RAD + 1, k + 1, k + 1, k + RAD + 1, k + RAD + 2); }
      geo.setAttribute('position', new THREE.BufferAttribute(p, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(q, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setIndex(ix);
      const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; api.scene.add(m);
      const t1 = c.tiempos[h + 1], t0 = t1 - (t1 - c.tiempos[h]) * (c.vuela ?? .92);
      H.push({ a, b, L, lat, m, p, q, geo, t0, t1, A: Math.min(1.1 + L * .10, 5.5), pt: Math.max(2, Math.round(L / 2.1)) }); }
    let huye = 0; const [hx, hz] = c.huye ? xz(c.huye.u, c.huye.v) : [0, 0];
    const base = c.y ?? 0, punto = (h, s, asent, v) => { v.copy(h.a).lerp(h.b, s).addScaledVector(h.lat, Math.sin(Math.PI * s)); const vuelo = Math.sin(Math.PI * s) * h.A + .06, co = .02 + .20 * Math.sin(Math.PI * 2 * h.pt * s + Math.PI / 2); v.y = base + vuelo * (1 - asent) + co * asent; if (c.bajo) { const d = Math.min(s, 1 - s) * h.L, k = suave(clamp((d - c.bajo * .55) / (c.bajo * .5))); v.y = base - .7 + (v.y - base + .7) * k; } if (huye > 0) { const k = suave(clamp((Math.hypot(v.x - hx, v.z - hz) - c.huye.r) / .5)); v.y -= (1 - k) * huye * .9; } return v; };      // `bajo`: el hilo entra y sale por el borde del lacre (no tapa el número); `huye`: puntadas que se meten bajo el papel junto a algo que cae
    const agu = new THREE.Group(), ac = new THREE.MeshPhysicalMaterial({ color: '#dfe5ea', roughness: .22, metalness: .45, clearcoat: .6 });
    const cuerpo = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [.045, .35], [.085, 1.1], [.095, 2.6], [.075, 3.0]].map(q => new THREE.Vector2(...q)), 18), ac), ojo = new THREE.Mesh(new THREE.TorusGeometry(.13, .042, 10, 26), ac); ojo.scale.y = 2.1; ojo.position.y = 3.22; agu.add(cuerpo, ojo); sombras(agu); api.scene.add(agu);
    const sellos = K.map((k, i) => { if (!c.sello) return null; const m = lacre(c.sello.radio ?? 1, c.sello.numeros === false ? '' : String(i + 1), (c.sello.colores || {})[i] || c.sello.color || '#8f1218', 11 + i); m.position.set(k.x, base + .015, k.z); m.rotation.y = (r() - .5) * .3; api.scene.add(m); return m; });
    const v0 = V3(), v1 = V3(), T = V3(), S = V3(), U = V3(), up = V3(0, 1, 0);
    actualizables.push(t => {
      if (c.huye) huye = suave(clamp((t - c.huye.t) / .4));
      const gr = claves(c.grueso, t, .1), fin = c.tiempos[n - 1]; let act = null;
      for (const h of H) { const k = suave(clamp((t - h.t0) / (h.t1 - h.t0))); h.m.visible = k > .004; if (!h.m.visible) continue; if (t <= h.t1 + .001) act = [h, k];
        const d = t - h.t1, as = d <= 0 ? 0 : 1 - Math.exp(-d * 9) * Math.cos(d * 17);
        for (let i = 0; i <= N; i++) { const s = i / N * k; punto(h, s, as, v0); punto(h, Math.min(s + .004, 1.004), as, v1); T.copy(v1).sub(v0).normalize(); S.crossVectors(T, up).normalize(); U.crossVectors(S, T);
          for (let j = 0; j <= RAD; j++) { const a = j / RAD * 6.28318, x = Math.cos(a), y = Math.sin(a), o = (i * (RAD + 1) + j) * 3; for (const [e, w] of [['x', 0], ['y', 1], ['z', 2]]) { const nn = S[e] * x + U[e] * y; h.q[o + w] = nn; h.p[o + w] = v0[e] + nn * gr; } } }
        h.geo.attributes.position.needsUpdate = h.geo.attributes.normal.needsUpdate = true; }
      agu.visible = t < fin + .25; if (agu.visible) { let h, k; if (act) [h, k] = act; else { const i = H.findIndex(q => t < q.t0); h = i < 0 ? H[H.length - 1] : H[i]; k = i < 0 ? 1 : 0; }
        punto(h, k, 0, v0); punto(h, Math.min(k + .01, 1.01), 0, v1); T.copy(v1).sub(v0).normalize(); const e = gr * 9; agu.scale.setScalar(e); agu.quaternion.setFromUnitVectors(up, T.clone().negate()); agu.position.copy(v0).addScaledVector(T, e * 3.2 * .98); if (t > fin) agu.position.y -= (t - fin) * 16; if (t < c.tiempos[0]) agu.position.y += (c.tiempos[0] - t) * 3; }
      sellos.forEach((m, i) => { if (!m) return; const s = t - c.tiempos[i] - (i ? .02 : 0); m.visible = s > 0; const k = clamp(s / .16), rb = s > .16 ? Math.exp(-(s - .16) * 11) * Math.sin((s - .16) * 30) * .16 : 0, e = (.35 + .65 * suave(k)) * claves(c.sello.zoom, t, 1); m.scale.set(e * (1 + rb), e * (1.9 - .9 * k) * (1 - rb), e * (1 + rb)); });
    });
    if (c.ancla) K.forEach((k, i) => { anclasDef[`${c.ancla}${i + 1}`] = () => k.clone().setY(base + .3); });
  }

  // ------------------------------------------------------------------------------------------------ matasellos
  // c: u, v, radio, t0 (golpe), arriba, centro [renglones], abajo, tinta, giro, t1
  async function capaMatasellos(c) {
    await fuente(); const R = c.radio ?? 2.2, w = 1024, [cv, g] = lienzo(w * 1.7 | 0, w), r = rnd(c.semilla || 7), tinta = c.tinta || '#1d2f63'; g.strokeStyle = g.fillStyle = tinta; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 22; g.beginPath(); g.arc(512, 512, 478, 0, 7); g.stroke(); g.lineWidth = 8; g.beginPath(); g.arc(512, 512, 330, 0, 7); g.stroke();
    const arco = (s, rr, a0, dir) => { g.font = '104px FrizC'; const an = [...s].map(q => g.measureText(q).width + 7), tot = an.reduce((a, b) => a + b, 0); let a = a0 - dir * tot / rr / 2; [...s].forEach((q, i) => { const m = a + dir * an[i] / rr / 2; g.save(); g.translate(512 + Math.cos(m) * rr, 512 + Math.sin(m) * rr); g.rotate(m + dir * Math.PI / 2); g.fillText(q, 0, 4); g.restore(); a += dir * an[i] / rr; }); };
    arco(c.arriba || '', 405, -Math.PI / 2, 1); if (c.abajo) arco(c.abajo, 405, Math.PI / 2, -1);
    (c.centro || []).forEach(([s, y, px]) => { g.font = `${px}px FrizC`; g.fillText(s, 512, y * w); });
    g.lineWidth = 17; for (let i = 0; i < 5; i++) { const y = 260 + i * 126; g.beginPath(); for (let x = 1015; x <= 1700; x += 12) g[x === 1015 ? 'moveTo' : 'lineTo'](x, y + Math.sin((x - 1015) / 62) * 24); g.stroke(); }
    gasta(g, cv.width, w, r, c.papel ? 3500 : 9000);
    if (c.papel) { g.save(); g.globalCompositeOperation = 'destination-over'; g.fillStyle = c.papel; g.beginPath(); for (let i = 0; i <= 720; i++) { const a = i / 720 * 6.2832, q = 501 + 7 * Math.abs(Math.sin(a * 30)); g[i ? 'lineTo' : 'moveTo'](512 + Math.cos(a) * q, 512 + Math.sin(a) * q); } g.closePath(); g.fill(); g.restore(); }      // sello de papel dentado bajo la tinta (se lee sobre cualquier mapa)
    const e = 2 * R / w, geo = new THREE.PlaneGeometry(cv.width * e, w * e).rotateX(-Math.PI / 2); geo.translate((cv.width / 2 - 512) * e, 0, 0);
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex(cv), transparent: true, roughness: 1, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 })), [x, z] = xz(c.u, c.v), y = c.y ?? 0, gi = (c.giro ?? -12) * rad; m.position.set(x, y + .03, z); m.rotation.y = -gi; m.receiveShadow = true; m.renderOrder = 3; api.scene.add(m);
    const mad = new THREE.MeshPhysicalMaterial({ color: '#6b3a1c', roughness: .38, clearcoat: .5 }), lat = new THREE.MeshPhysicalMaterial({ color: '#c39a45', roughness: .3, metalness: .4, clearcoat: .4 }), T = new THREE.Group();
    const cil = (a, b, h, y0, k) => { const q = new THREE.Mesh(new THREE.CylinderGeometry(a, b, h, 48), k); q.position.y = y0 + h / 2; T.add(q); }; cil(R, R, R * .08, 0, new THREE.MeshStandardMaterial({ color: '#33191b', roughness: 1 })); cil(R * 1.03, R * 1.03, R * .16, R * .08, lat); cil(R * .92, R * 1.0, R * .16, R * .24, mad);
    const as = new THREE.Mesh(new THREE.LatheGeometry([[.50, 0], [.26, .16], [.20, .45], [.30, .80], [.42, 1.12], [.43, 1.35], [.30, 1.58], [0, 1.66]].map(q => new THREE.Vector2(q[0] * R, q[1] * R)), 40), mad); as.position.y = R * .38; T.add(as); sombras(T); api.scene.add(T);
    actualizables.push(t => { const s = t - c.t0; m.visible = s > .0 && t < (c.t1 ?? 1e9); m.material.opacity = claves(c.op, t, 1) * .92; T.visible = s > -.55 && s < .95; if (!T.visible) return;
      const h = s < 0 ? Math.pow(-s / .55, 1.6) * 9 : s < .16 ? 0 : Math.pow((s - .16) / .79, 1.5) * 12, la = s < .16 ? Math.max(0, -s) * 5 : (s - .16) * 9, ap = s >= 0 && s < .16 ? 1 - .10 * Math.sin(s / .16 * Math.PI) : 1; T.position.set(x + la * .9, y + h + .035, z - la * .5); T.scale.set(1, ap, 1); T.rotation.set(0, -gi, -Math.min(h, 6) * .05); });
    if (c.ancla) anclasDef[c.ancla] = () => V3(x, y + .1, z);
  }

  // ------------------------------------------------------------------------------------------------ etiqueta de equipaje
  // c: u, v (agujero), ancho, alto, t0, t1, giro, inclina, titulo, renglones [{t, y, lineas [[texto, px]], color}], ata [u, v]
  async function capaEtiqueta(c) {
    await fuente(); const w = c.ancho ?? 7, h = c.alto ?? 4.2, k = 200, r = rnd(c.semilla || 5), pw = w * k | 0, ph = h * k | 0, co = h * .24, [cv, g] = lienzo(pw, ph); papel(g, pw, ph, '#d9b680', r);
    g.strokeStyle = 'rgba(92,36,16,.85)'; g.lineWidth = 9; g.beginPath(); const b = 34, q = co * k; g.moveTo(q + b * .4, b); g.lineTo(pw - b, b); g.lineTo(pw - b, ph - b); g.lineTo(q + b * .4, ph - b); g.lineTo(b, ph - q - b * .4); g.lineTo(b, q + b * .4); g.closePath(); g.stroke();
    g.textAlign = 'center'; g.textBaseline = 'middle'; const cx = pw * .55; g.fillStyle = '#3a1c0c'; g.font = `${ph * .155 | 0}px MorfC`; g.fillText(c.titulo, cx, ph * .165); g.lineWidth = 5; g.strokeStyle = 'rgba(58,28,12,.7)'; g.beginPath(); g.moveTo(pw * .20, ph * .275); g.lineTo(pw * .93, ph * .275); g.stroke();
    const F = new THREE.Shape(); [[co, 0], [w, 0], [w, h], [co, h], [0, h - co], [0, co]].forEach(([x, y], i) => F[i ? 'lineTo' : 'moveTo'](x, y)); const ho = new THREE.Path(); ho.absarc(co * .62, h / 2, .16, 0, 6.2832, true); F.holes.push(ho);
    const geo = new THREE.ExtrudeGeometry(F, { depth: .05, bevelEnabled: true, bevelSize: .02, bevelThickness: .015, bevelSegments: 2, curveSegments: 24 }); { const p = geo.attributes.position, u = geo.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / w, p.getY(i) / h); }
    const G = new THREE.Group(), I = new THREE.Group(), et = new THREE.Mesh(geo, [new THREE.MeshStandardMaterial({ map: tex(cv), roughness: .95 }), new THREE.MeshStandardMaterial({ color: '#a97f49', roughness: 1 })]); I.add(et);
    const oj = new THREE.Mesh(new THREE.TorusGeometry(.20, .055, 12, 36), new THREE.MeshPhysicalMaterial({ color: '#c79c46', roughness: .3, metalness: .4, clearcoat: .4 })); oj.position.set(co * .62, h / 2, .07); I.add(oj);
    const R = (c.renglones || []).map((d, i) => { const [cw, gg] = lienzo(pw, ph); gg.textAlign = 'center'; gg.textBaseline = 'middle'; gg.fillStyle = d.color; let y = 0; const alto = d.lineas.reduce((s, l) => s + l[1] * 1.12, 0); for (const [s, px] of d.lineas) { gg.font = `${px * ph | 0}px FrizC`; gg.fillText(s, pw / 2, ph / 2 + (y + px * .56 - alto / 2) * ph); y += px * 1.12; } gasta(gg, pw, ph, r, 2600);
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex(cw), transparent: true, roughness: 1, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6 })); m.position.set(w * .55, h * (1 - d.y), .075 + i * .002); m.renderOrder = 4 + i; m.receiveShadow = true; I.add(m); return { m, d }; });
    et.castShadow = et.receiveShadow = oj.castShadow = true; I.position.set(-co * .62, -h / 2, 0); const J = new THREE.Group(); J.add(I); J.rotation.x = -Math.PI / 2 + (c.inclina ?? 12) * rad; G.add(J); api.scene.add(G); const [x, z] = xz(c.u, c.v), y = (c.y ?? 0) + (c.alza ?? .55);
    const mc = new THREE.MeshStandardMaterial({ color: '#8d6a3c', roughness: 1 }), [ax, az] = xz(...c.ata), cor = new THREE.Mesh(new THREE.BufferGeometry(), mc); cor.castShadow = true; api.scene.add(cor);
    for (const s of [-1, 1]) { const cu = new THREE.CatmullRomCurve3([V3(ax, .22, az), V3((ax + x) / 2, .42 + s * .05, (az + z) / 2 + s * .28), V3(x, y + .12, z + s * .06), V3(x + .14, y - .1, z)]), m = new THREE.Mesh(new THREE.TubeGeometry(cu, 40, .045, 8), mc); m.castShadow = true; cor.add(m); }
    actualizables.push(t => { const s = t - c.t0; G.visible = cor.visible = s > 0 && t < (c.t1 ?? 1e9); if (!G.visible) return; const k0 = clamp(s / .4), k = 1 - Math.pow(1 - k0, 3), osc = Math.exp(-s * 3.4) * Math.sin(s * 9) * .30; G.position.set(x, y + (1 - k) * 2.2, z); G.rotation.set(0, -(c.giro ?? 4) * rad + (1 - k) * 1.1 + osc * .35, 0); J.rotation.x = -Math.PI / 2 + (c.inclina ?? 12) * rad + osc * .5; G.scale.setScalar(.3 + .7 * k); cor.visible = k0 > .55;
      for (const { m, d } of R) { const e = clamp((t - d.t) / .13); m.visible = e > 0; m.scale.setScalar(1.55 - .55 * suave(e)); m.material.opacity = e * .95; } });
    if (c.ancla) anclasDef[c.ancla] = () => V3(x + w / 2, y + .3, z);
  }

  // ------------------------------------------------------------------------------------------------ sobre de luto
  // c: u, v, ancho, fondo, t0 (cae), abre (s), texto [[renglón, px]], giro, luz
  async function capaSobreLuto(c) {
    await fuente(); const w = c.ancho ?? 6.2, h = c.fondo ?? 4.0, k = 210, pw = w * k | 0, ph = h * k | 0, r = rnd(9), [cv, g] = lienzo(pw, ph), bor = ph * .060, pico = .56; papel(g, pw, ph, '#e6dcc4', r);
    g.strokeStyle = 'rgba(70,60,48,.55)'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, ph); g.lineTo(pw / 2, ph * .50); g.lineTo(pw, ph); g.stroke();                                              // dobleces del sobre
    g.fillStyle = '#221d20'; g.beginPath(); g.moveTo(bor * 1.4, bor * .4); g.lineTo(pw - bor * 1.4, bor * .4); g.lineTo(pw / 2, ph * .50); g.closePath(); g.fill(); g.fillStyle = '#f6f0df'; g.beginPath(); g.moveTo(pw * .13, ph * .13); g.lineTo(pw * .87, ph * .13); g.lineTo(pw / 2, ph * .47); g.closePath(); g.fill();   // adentro: la carta
    g.lineWidth = bor * 2; g.strokeStyle = '#17131a'; g.strokeRect(0, 0, pw, ph); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#1b1620'; let y0 = .72; for (const [s, px] of c.texto || []) { g.font = `${px * ph | 0}px MorfC`; g.fillText(s, pw / 2, ph * y0); y0 += px * 1.15; }
    const cj = [new THREE.MeshStandardMaterial({ color: '#cfc3a6', roughness: 1 })], cara = new THREE.MeshStandardMaterial({ map: tex(cv), roughness: .92 }), G = new THREE.Group(), cu = new THREE.Mesh(new THREE.BoxGeometry(w, .14, h), [cj[0], cj[0], cara, cj[0], cj[0], cj[0]]); cu.position.y = .07; G.add(cu);
    const [cs, gs] = lienzo(pw, ph); papel(gs, pw, ph, '#e9e0ca', r); gs.lineWidth = bor * 2.3; gs.strokeStyle = '#17131a'; gs.beginPath(); gs.moveTo(0, 0); gs.lineTo(pw / 2, ph * pico); gs.lineTo(pw, 0); gs.closePath(); gs.stroke();
    const So = new THREE.Shape(); So.moveTo(-w / 2, 0); So.lineTo(w / 2, 0); So.lineTo(0, -h * pico); So.closePath(); const gg = new THREE.ShapeGeometry(So), p = gg.attributes.position, uu = gg.attributes.uv; for (let i = 0; i < p.count; i++) uu.setXY(i, p.getX(i) / w + .5, 1 + p.getY(i) / h);
    const sol = new THREE.Group(), so = new THREE.Mesh(gg.rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: tex(cs), roughness: .92, side: THREE.DoubleSide })); so.position.y = .012; sol.add(so); const la = lacre(.62, '', '#1a1519', 41); la.position.set(0, .02, h * pico - .42); sol.add(la); sol.position.set(0, .145, -h / 2); G.add(sol); sombras(G); api.scene.add(G);
    const luz = new THREE.PointLight(c.luz || '#7fe6ff', 0, 9, 1.6); luz.position.set(0, .7, -h * .22); G.add(luz);
    const n = 130, geo = new THREE.BufferGeometry(), pp = new Float32Array(n * 3), oo = new Float32Array(n); geo.setAttribute('position', new THREE.BufferAttribute(pp, 3)); geo.setAttribute('aO', new THREE.BufferAttribute(oo, 1));
    const ma = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { c: { value: new THREE.Color(c.luz || '#7fe6ff') }, e: { value: 1 } }, vertexShader: 'attribute float aO; varying float o; uniform float e; void main(){ o = aO; vec4 q = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * q; gl_PointSize = e * (.55 + aO) / -q.z; }', fragmentShader: 'uniform vec3 c; varying float o; void main(){ float d = length(gl_PointCoord - .5) * 2.; gl_FragColor = vec4(c, pow(max(0., 1. - d), 2.2) * o * .30); }' });
    const pt = new THREE.Points(geo, ma); pt.frustumCulled = false; pt.renderOrder = 8; G.add(pt); const L = Array.from({ length: n }, () => ({ x: (r() - .5) * w * .5, f: r(), a: r() * 6.28, v: 1.1 + r() * 1.7 })), [x, z] = xz(c.u, c.v), y = c.y ?? 0;
    actualizables.push(t => { const s = t - c.t0; G.visible = s > 0; if (!G.visible) return; const T = c.cae ?? .75, q = clamp(s / T), al = (1 - q) * (1 - q), gi = (c.giro ?? -6) * rad; G.position.set(x + Math.sin(q * 5.2) * al * 3.2, y + .02 + al * 7, z - al * 2); G.rotation.set(Math.sin(q * 7) * al * .7, -gi + al * 1.6, Math.cos(q * 6) * al * .6);
      const a = clamp((t - c.abre) / .55), k = suave(a); sol.rotation.x = -k * 118 * rad - (a >= 1 ? 0 : 0); const br = k * (1 + .12 * Math.sin(t * 13)); luz.intensity = br * 26; pt.visible = k > .02; ma.uniforms.e.value = api.H * 1.25;
      L.forEach((g, i) => { const w_ = ((t * .55 + g.f) % 1), su = w_ * g.v * 2.2; pp[i * 3] = g.x * (1 - w_ * .5) + Math.sin(g.a + w_ * 5 + t) * .28 * w_; pp[i * 3 + 1] = .2 + su; pp[i * 3 + 2] = -h * .24 + Math.cos(g.a + w_ * 4) * .3 * w_ - su * .12; oo[i] = k * Math.sin(Math.PI * w_); }); geo.attributes.position.needsUpdate = geo.attributes.aO.needsUpdate = true; });
    if (c.ancla) anclasDef[c.ancla] = () => V3(x, y + .3, z);
  }

  // ------------------------------------------------------------------------------------------------ moneda de dos caras
  // c: caras [url, url], camino [[t, u, v, y]], voltea (claves, vueltas; entero = cara A arriba, .5 = cara B arriba), giro (claves, grados), radio, canto, ancla, letras [[cara, texto]]
  async function capaMoneda(c) {
    await fuente(); const R = c.radio ?? 2.4, e = c.canto ?? .34, or = new THREE.MeshPhysicalMaterial({ color: '#c59a48', roughness: .32, metalness: .42, clearcoat: .4 }), G = new THREE.Group();
    const na = 180, lado = new THREE.CylinderGeometry(R, R, e, na, 1, true), cv = lienzo(1440, 32), g0 = cv[1]; g0.fillStyle = '#b58a3c'; g0.fillRect(0, 0, 1440, 32); for (let i = 0; i < 180; i++) { g0.fillStyle = 'rgba(50,28,4,.65)'; g0.fillRect(i * 8, 0, 3, 32); g0.fillStyle = 'rgba(255,236,170,.6)'; g0.fillRect(i * 8 + 3, 0, 2, 32); }
    G.add(new THREE.Mesh(lado, new THREE.MeshPhysicalMaterial({ map: tex(cv[0]), roughness: .35, metalness: .35 })));
    for (const [i, url] of c.caras.entries()) { const im = await cargarImg(url), [ca, g] = lienzo(1024, 1024), d = g.createRadialGradient(400, 360, 60, 512, 512, 560); d.addColorStop(0, '#f3d58a'); d.addColorStop(.6, '#c99a45'); d.addColorStop(1, '#8a5f22'); g.fillStyle = d; g.fillRect(0, 0, 1024, 1024);
      g.save(); g.beginPath(); g.arc(512, 512, 318, 0, 7); g.clip(); const m = im.width * (c.recorte ?? .07); g.drawImage(im, m, m, im.width - 2 * m, im.height - 2 * m, 188, 188, 648, 648); g.restore();
      for (const [q, l, co] of [[322, 16, '#5d3a10'], [334, 9, '#ffe9ae'], [496, 22, '#7c541c'], [480, 7, '#ffe9ae']]) { g.lineWidth = l; g.strokeStyle = co; g.beginPath(); g.arc(512, 512, q, 0, 7); g.stroke(); }
      const s = (c.letras || [])[i] || ''; g.font = '88px FrizC'; g.textAlign = 'center'; g.textBaseline = 'middle'; const an = [...s].map(q => g.measureText(q).width + 9), tot = an.reduce((a, b) => a + b, 0); let a = -Math.PI / 2 - tot / 408 / 2; [...s].forEach((q, j) => { const mm = a + an[j] / 408 / 2; g.save(); g.translate(512 + Math.cos(mm) * 408, 512 + Math.sin(mm) * 408); g.rotate(mm + Math.PI / 2); g.lineWidth = 12; g.strokeStyle = 'rgba(66,36,6,.95)'; g.lineJoin = 'round'; g.strokeText(q, 0, 4); g.fillStyle = '#fff1c4'; g.fillText(q, 0, 4); g.restore(); a += an[j] / 408; });
      const f = new THREE.Mesh(new THREE.CircleGeometry(R * .985, 96), new THREE.MeshPhysicalMaterial({ map: tex(ca), roughness: .36, metalness: .18, clearcoat: .5, clearcoatRoughness: .3 })); f.rotation.x = i ? Math.PI / 2 : -Math.PI / 2; f.position.y = (i ? -1 : 1) * e / 2; G.add(f);
      const aro = new THREE.Mesh(new THREE.TorusGeometry(R * .965, e * .16, 12, 120), or); aro.rotation.x = Math.PI / 2; aro.position.y = f.position.y; G.add(aro); }
    sombras(G); const V = new THREE.Group(), Q = new THREE.Group(); V.add(G); Q.add(V); api.scene.add(Q); const K = c.camino;
    actualizables.push(t => { Q.visible = t >= (c.t0 ?? 0) && t <= (c.t1 ?? 1e9); if (!Q.visible) return; const x = claves(K.map(q => [q[0], (q[1] - .5) * MAPA]), t, 0), z = claves(K.map(q => [q[0], (q[2] - .5) * api.D]), t, 0), y = claves(c.alza, t, 0); Q.position.set(x, y, z); Q.rotation.y = -claves(c.giro, t, 0) * rad; V.rotation.x = -claves(c.voltea, t, 0) * 2 * Math.PI; V.rotation.z = claves(c.ladea, t, 0) * rad; Q.scale.setScalar(claves(c.zoom, t, 1)); });
    if (c.ancla) anclasDef[c.ancla] = () => Q.position.clone();
  }
  return { hilo: capaHilo, matasellos: capaMatasellos, etiqueta: capaEtiqueta, sobre_luto: capaSobreLuto, moneda: capaMoneda };
}
