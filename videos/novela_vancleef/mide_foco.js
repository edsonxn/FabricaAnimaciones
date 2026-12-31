// window.miraFoco(t): a qué distancia (yd, sobre el eje de la cámara) está cada cara en cuadro (mide_foco.py)
export function registrar(api) {
  const { THREE, scene } = api, V = () => new THREE.Vector3();
  window.miraFoco = t => { window.soloAnclas(t); for (const f of api.posCamara) f(t); scene.updateMatrixWorld(true); const c = api.camera, Y = api.E._mundoYG ? api.E._mundoYG(1) - api.E._mundoYG(0) : 1, act = []; c.updateMatrixWorld(true);
    const o = c.getWorldPosition(V()), d = c.getWorldDirection(V());
    scene.traverse(n => { if (!/^actor_/.test(n.name) || !n.visible) return; let h = null, j = null; n.traverse(x => { if (x.isBone || x.type === 'Object3D' || x.type === 'Group') { if (!h && /^(bone_)?Head$/i.test(x.name)) h = x; if (!j && /^(bone_)?Jaw$/i.test(x.name)) j = x; } });
      if (!h) return act.push([n.name.slice(6), null]); const p = h.getWorldPosition(V()), z = p.clone().sub(o).dot(d) / Y, s = p.clone().project(c); let fr = null; if (j) { const q = j.getWorldPosition(V()).sub(p); q.y = 0; if (q.lengthSq() > 0) fr = +q.normalize().dot(o.clone().sub(p).setY(0).normalize()).toFixed(2); }
      act.push([n.name.slice(6), +z.toFixed(3), +s.x.toFixed(2), +s.y.toFixed(2), fr]); });
    return { f: +(api.distFoco / Y).toFixed(3), fov: +c.fov.toFixed(1), p: api.E._plano, act }; };
}
