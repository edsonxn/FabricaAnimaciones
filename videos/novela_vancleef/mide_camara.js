// window.miraCam(t): cámara y actores en yardas del escenario (mide_camara.py)
export function registrar(api) {
  const { THREE, scene } = api, V = () => new THREE.Vector3();
  window.miraCam = t => { window.soloAnclas(t); for (const f of api.posCamara) f(t); scene.updateMatrixWorld(true); const c = api.camera, Y = api.E._mundoYG ? api.E._mundoYG(1) - api.E._mundoYG(0) : 1, y0 = api.E._mundoYG ? api.E._mundoYG(0) : 0; c.updateMatrixWorld(true); const q = p => [p.x / Y, (p.y - y0) / Y, p.z / Y].map(x => +x.toFixed(2)), act = [];
    scene.traverse(o => { if (/^actor_/.test(o.name) && o.visible) act.push([o.name.slice(6), ...q(o.getWorldPosition(V()))]); });
    const e = c.matrixWorld.elements; return { c: q(c.getWorldPosition(V())), d: [-e[8], -e[9], -e[10]], u: [e[4], e[5], e[6]], r: [e[0], e[1], e[2]], fov: c.fov, act }; };
}
