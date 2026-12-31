// manos incompletas (26-dic): el tauren tiene tres dedos y los niños un guante de una pieza; sin los cinco, cuerpo.js no coloca nada en la mano.
// Al tauren se le repite el medio; a los niños se les ponen puntos de apoyo medidos sobre la malla de la mano en reposo (dedos hacia abajo, pulgar al frente, palma hacia el cuerpo).
function dedosDe(THREE, obj, hueso) {
  let sk = null; obj.traverse(o => { if (o.isSkinnedMesh && !sk) sk = o.skeleton; });
  for (const z of ['L', 'R']) { const H = hueso['Hand' + z]; if (!H) continue; const D = ['Index', 'Middle', 'Ring', 'Pinky'];
    if (hueso['MiddleFinger' + z]) { for (const n of ['Ring', 'Pinky']) { hueso[n + 'Finger' + z] ||= hueso['MiddleFinger' + z]; hueso[n + 'FingerTip' + z] ||= hueso['MiddleFingerTip' + z]; } continue; }
    const k = sk?.bones.indexOf(H); if (k == null || k < 0) continue; const inv = sk.boneInverses[k], W = new THREE.Vector3().setFromMatrixPosition(inv.clone().invert()), s = z === 'R' ? -1 : 1;
    const pt = (n, x, y, l) => { if (hueso[n]) return; const p = new THREE.Object3D(); p.name = 'apoyo_' + n; p.position.copy(W).add(new THREE.Vector3(x, y, l * s)).applyMatrix4(inv); H.add(p); hueso[n] = p; };
    D.forEach((n, i) => { const x = .032 - i * .017; pt(n + 'Finger' + z, x, -.036, 0); pt(n + 'FingerTip' + z, x, -.058, .012); }); pt('Thumb' + z, .03, -.05, .006); pt('ThumbTip' + z, .045, -.085, .012); H.updateMatrixWorld(true); }
}
