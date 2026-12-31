// Posa sin dibujar y saca los vértices ya posados con su color (30-dic): lo usa posa.py para probar encuadres de brazos con el procesador.
export function registrar(api) {
  const { THREE, scene } = api, C = new Map(), v = new THREE.Vector3(), yd = () => api.E._mundoYG ? api.E._mundoYG(1) - api.E._mundoYG(0) : 1;
  const px = m => { if (C.has(m)) return C.get(m); let r = null; const t = m.map || m.emissiveMap; try { if (t && t.image) { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(t.image, 0, 0, 256, 256); r = { d: g.getImageData(0, 0, 256, 256).data, f: t.flipY, c: m.map ? m.color : new THREE.Color(1, 1, 1) }; } } catch (e) {} C.set(m, r); return r; };
  const se = o => { while (o) { if (!o.visible) return false; o = o.parent; } return true; };
  const b64 = a => { const u = new Uint8Array(a.buffer, a.byteOffset, a.byteLength); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); };
  window.posaV = (t, cen, rad) => { window.soloAnclas(t); scene.updateMatrixWorld(true); const Y = yd(), P = [], K = [], I = []; let n = 0; const cam = api.camera; cam.updateMatrixWorld(true);
    scene.traverse(o => { if (!o.isMesh || !o.geometry?.attributes?.position || !se(o)) return; const g = o.geometry, L = Array.isArray(o.material) ? o.material : [o.material], pos = g.attributes.position, uv = g.attributes.uv, N = pos.count; if (N > 400000 || o.isInstancedMesh) return;
      const W = new Float32Array(N * 3); let cerca = false; for (let i = 0; i < N; i++) { o.getVertexPosition(i, v); v.applyMatrix4(o.matrixWorld); W[3 * i] = v.x / Y; W[3 * i + 1] = v.y / Y; W[3 * i + 2] = v.z / Y; if (!cerca && Math.hypot(v.x / Y - cen[0], v.z / Y - cen[2]) < rad) cerca = true; } if (!cerca) return;
      const ix = g.index, T = ix ? ix.count : N, gr = g.groups.length && Array.isArray(o.material) ? g.groups : [{ start: 0, count: T, materialIndex: 0 }];
      for (const q of gr) { const m = L[q.materialIndex] || L[0]; if (!m || !m.visible || m.opacity < .1 || m.blending === THREE.AdditiveBlending) continue; const x = px(m), base = m.color || new THREE.Color(.5, .5, .5);
        for (let k = Math.max(q.start, g.drawRange.start); k + 2 < Math.min(q.start + q.count, T, g.drawRange.start + g.drawRange.count); k += 3) { const a = [0, 1, 2].map(j => ix ? ix.getX(k + j) : k + j); if (a.every(i => Math.hypot(W[3 * i] - cen[0], W[3 * i + 2] - cen[2]) > rad)) continue;
          let r = base.r * 255, gg = base.g * 255, b = base.b * 255; if (x && uv) { let U = 0, Vv = 0; for (const i of a) { U += uv.getX(i) / 3; Vv += uv.getY(i) / 3; } U -= Math.floor(U); Vv -= Math.floor(Vv); if (x.f) Vv = 1 - Vv; const j = (Math.min(255, Vv * 256 | 0) * 256 + Math.min(255, U * 256 | 0)) * 4; if (x.d[j + 3] < 60 && (m.alphaTest > 0 || m.transparent)) continue; r = x.d[j]; gg = x.d[j + 1]; b = x.d[j + 2]; }
          for (const i of a) P.push(W[3 * i], W[3 * i + 1], W[3 * i + 2]); K.push(r, gg, b); } } });
    const q = new THREE.Vector3(), dd = new THREE.Vector3(); cam.getWorldPosition(q); cam.getWorldDirection(dd); const A = {}; scene.traverse(o => { if (/^actor_/.test(o.name)) A[o.name.slice(6)] = [o.position.x / Y, o.position.y / Y, o.position.z / Y]; });
    const y0 = api.E._mundoYG ? api.E._mundoYG(0) / Y : 0; return { y0, P: b64(new Float32Array(P)), K: b64(new Uint8Array(K)), cam: [q.x / Y, q.y / Y, q.z / Y], dir: [dd.x, dd.y, dd.z], fov: cam.fov, A }; };
  return {};
}
