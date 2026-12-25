// Corre las capas de capas_oro.js SIN GPU (no dibuja): errores, NaN y medidas.   node videos/wow_oro_1_30/atlas/prueba_capas.mjs [toma…]
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const A = path.dirname(fileURLToPath(import.meta.url)), R = path.resolve(A, '../../..');
globalThis.self = globalThis;
const ctx = new Proxy({}, { get: () => () => ({ addColorStop() {} }), set: () => true });
globalThis.document = { createElement: () => ({ width: 1, height: 1, getContext: () => ctx }), createElementNS: () => ({}) };
const THREE = await import(pathToFileURL(path.join(R, 'nucleo/atlas3d/vendor/three.module.min.js')));
THREE.TextureLoader.prototype.loadAsync = async u => { if (!fs.existsSync(R + u)) throw new Error('no existe ' + u); return new THREE.Texture(); };
class GLTFLoader { async loadAsync(u) {                  // caja del tamaño real del GLB (sin texturas)
  const b = fs.readFileSync(R + u), n = b.readUInt32LE(12), j = JSON.parse(b.subarray(20, 20 + n)); const B = new THREE.Box3();
  for (const m of j.meshes) for (const p of m.primitives) { const a = j.accessors[p.attributes.POSITION]; B.expandByPoint(new THREE.Vector3(...a.min)); B.expandByPoint(new THREE.Vector3(...a.max)); }
  const d = B.getSize(new THREE.Vector3()), c = B.getCenter(new THREE.Vector3()), g = new THREE.BoxGeometry(d.x, d.y, d.z); g.translate(c.x, c.y, c.z); const s = new THREE.Group(); s.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial())); const h = new THREE.Bone(); h.name = 'bone_WeaponR'; s.add(h); return { scene: s, animations: [] }; } }
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), suave = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const claves = (k, t, def = 0) => { if (k === undefined || k === null) return def; if (typeof k === 'number') return k; if (t <= k[0][0]) return k[0][1]; for (let i = 0; i < k.length - 1; i++) { const [a, va] = k[i], [b, vb] = k[i + 1]; if (t <= b) return va + (vb - va) * suave((t - a) / Math.max(b - a, 1e-6)); } return k[k.length - 1][1]; };
const rnd = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const { registrar: r1 } = await import(pathToFileURL(path.join(A, 'capas_oro.js'))), { registrar: r2 } = await import(pathToFileURL(path.join(A, 'capas_oro2.js'))), registrar = a => ({ ...r1(a), ...r2(a) });
const T = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(JSON.parse(fs.readFileSync(path.join(A, 'tomas/_lista.json')))); let mal = 0;
for (const n of T) {
  const E = JSON.parse(fs.readFileSync(path.join(A, 'tomas', n + '.json'))), scene = new THREE.Scene(), actualizables = [], anclasDef = {};
  const mo = new THREE.Group(), hu = new THREE.Bone(); hu.name = 'bone_WeaponR'; mo.add(hu); scene.add(mo);
  const api = { THREE, GLTFLoader, MAPA: 100, D: 100 * 2732 / 4096, claves, rnd, clamp, suelo: () => 0, actualizables, anclasDef, scene, camera: new THREE.PerspectiveCamera() }, C = registrar(api);
  for (const [i, c] of E.capas.entries()) { if (!C[c.tipo]) continue; const a0 = actualizables.length, h0 = scene.children.length; let t = 0;
    try { await C[c.tipo](c); const yo = scene.children.slice(h0), t0 = Date.now(); let vis = 0, N = 0;
      for (t = 0; t <= E.a; t += .25) { N++; for (const f of actualizables.slice(a0)) f(t); if (yo.some(o => o.visible)) vis++;
        for (const o of yo) o.traverse(m => { const P = m.isInstancedMesh ? m.instanceMatrix.array : m.geometry?.attributes.position.array; if (P && P.some(x => !Number.isFinite(x))) throw new Error('NaN'); }); }
      const B = new THREE.Box3(); yo.forEach(o => { o.updateMatrixWorld(true); if (o.isInstancedMesh) { o.boundingBox = null; } if (!o.isLight) B.expandByObject(o, true); }); const d = B.isEmpty() ? [0, 0, 0] : B.getSize(new THREE.Vector3()).toArray(), y = B.min.y;
      console.log(n, '#' + i, c.tipo, 'visible', (vis / N * 100 | 0) + '%', 'al final mide', d.map(x => x.toFixed(2)).join(' × '), 'desde y', y.toFixed(2), ((Date.now() - t0) / N).toFixed(1) + ' ms/cuadro');
    } catch (e) { mal++; console.log(n, '#' + i, c.tipo, 'FALLA en t=' + t.toFixed(2), e.message, (e.stack || '').split('\n')[1]); } } }
console.log(mal ? mal + ' FALLAS' : 'capas sin fallas');
