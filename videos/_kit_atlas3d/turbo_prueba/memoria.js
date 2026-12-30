// window.huella(t): dónde queda cada pieza en el instante t, sin pintar (memoria.py: busca lo que depende del cuadro anterior)
export function registrar(api) {
  const { scene } = api;
  window.huella = (t, dar) => { window.soloAnclas(t); scene.updateMatrixWorld(true); if (!dar) return null; const R = {}, N = {};
    scene.traverse(o => { let v = true; for (let q = o; q; q = q.parent) v = v && q.visible; const r = []; for (let q = o; q && r.length < 5; q = q.parent) r.unshift(q.name || q.type); let k = r.join('/'); N[k] = (N[k] || 0) + 1; k += '#' + N[k];
      R[k] = [v ? 1 : 0, ...o.matrixWorld.elements.map(x => +x.toFixed(5)), ...(o.isLight ? [+o.intensity.toFixed(4)] : []), ...(o.morphTargetInfluences || []).map(x => +x.toFixed(4))]; });
    return R; };
}
