// KIT ATLAS 3D · ALBION ONLINE, MUESTRA CON MODELOS REALES [Ajolote 24-dic-2026]. E.modulos = ['/nucleo/atlas3d/albion/muestra.js'].
// Los GLB viven FUERA de git (C:/FabricaPesados/albion, enlazados en videos/_atlas_albion/modelos); aquí no hay ninguna pieza del juego.
//   albion_muestra  { base, grupos: [{ de, a, suelo, rep, piezas: [[archivo, x, z, giroGrados, escala, y]], plano: [textura, ancho, alto] }] }
export function registrar(api) {
  const { THREE, GLTFLoader, actualizables, scene, cargarImg } = api, cache = {};
  const carga = async u => { const g = (await (cache[u] ||= new GLTFLoader().loadAsync(u))).scene.clone(); g.traverse(o => { if (!o.isMesh) return; o.castShadow = o.receiveShadow = true;
    if (/glow|shimmer|particle|lockfield/i.test(o.material.name)) o.visible = false;                         // capas de brillo del juego: sin su shader salen como bloques
    if (/^characters$/i.test(o.material.name) && o.material.map) { const m = o.material.map; m.minFilter = m.magFilter = THREE.NearestFilter; m.generateMipmaps = false; m.needsUpdate = true; } }); return g; };   // paleta: sin mezclar casillas
  // Los sombreadores del juego hacen textura × tinte × 2 (en gamma): aquí se rehace a mano. Tintes leídos de cada material (_DiffuseColor / _DetailDiffuseColor).
  const g2 = v => Math.pow(v, 2.2), TINTE = { STEPPE_DEAD_PLATEAU_STONEWALL_BASE: [.98, .76, 1.64], STEPPE_DEAD_BEACH_BASE_VERTEX_BLEND_02: [1.9, 1.44, .84], STEPPE_DEAD_GROUND_BASE: [1.75, 1.75, 1.75], STEPPE_DEAD_TREE_T1_LEAF: [1.3, 1.09, 1.34], STEPPE_DEAD_RESOURCE_ROCK_T4: [1.3, 1.25, 1.75] };
  let roca = null;                                                                                              // la veta usa la textura del risco (_WhiteTex del material)
  const tinta = (m, bri) => { const k = '_b' + bri; if (m.userData[k]) return m.userData[k]; const n = m.clone(), q = TINTE[m.name]; if (q) { n.color.setRGB(...q.map(g2)); n.alphaTest = 0; n.transparent = false; } else n.color.multiplyScalar(bri);
    if (/RESOURCE_ROCK/.test(m.name) && roca) n.map = roca; return m.userData[k] = n; };
  const tex = async u => { const t = new THREE.Texture(await cargarImg(u)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.needsUpdate = true; return t; };
  async function muestra(c) {
    const b = c.base, Y = 2, gs = [];
    (await carga(b + 'glb/steppe_dead_cliff_12m_beach_corner_a.glb')).traverse(o => { if (o.isMesh && /STONEWALL/.test(o.material.name)) roca = o.material.map; });
    for (const d of c.grupos) { const g = new THREE.Group(); g.position.y = Y; scene.add(g); gs.push([g, d]);
      if (d.suelo) { let m = null; (await carga(b + 'glb/' + d.suelo)).traverse(o => { if (o.isMesh) m ||= o.material; }); const t = m.map.clone(); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.setScalar(d.rep || 14); t.needsUpdate = true;
        const p = new THREE.Mesh(new THREE.PlaneGeometry(200, 200).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: t, roughness: .95, color: new THREE.Color(...(TINTE[m.name] || [1.5, 1.5, 1.5]).map(g2)) })); p.receiveShadow = true; g.add(p); }
      if (d.plano) { const [u, w, h] = d.plano, p = new THREE.Mesh(new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: await tex(b + u), roughness: 1, color: new THREE.Color(1.5, 1.5, 1.5) })); p.position.y = .05; g.add(p); }
      for (const [f, x, z, r = 0, s = 1, y = 0] of d.piezas || []) { const o = await carga(b + 'glb/' + f + '.glb'); o.position.set(x, y, z); o.rotation.y = r * Math.PI / 180; o.scale.setScalar(s); o.traverse(q => { if (q.isMesh) q.material = tinta(q.material, d.bri || 1.7); }); g.add(o); } }
    actualizables.push(t => gs.forEach(([g, d]) => { g.visible = t >= d.de && t < d.a; }));
  }
  return { albion_muestra: muestra };
}
