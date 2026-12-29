// prueba de la maqueta estándar: 6 planos fijos (t = 0,1,2…)
export async function montar({ F, P, PR, esc, cam, ui, mo }) {
  const MQ = await import('/nucleo/face3d/maqueta.js'), M = await MQ.maqueta(esc, mo, { cerca: [-262, 262, 70] }); M.placa([['JUCHIPILA, ZACATECAS', 1.4], ['MAQUETA 1:1000 · NO INCLUYE EL OLOR', .8]]);
  const { THREE } = F, o = { ao: .9, radio: 3, foco: 200, rango: 300, entorno: false }; mo.pro(esc, o); mo.fin.uniforms.vi.value = .3; mo.fin.uniforms.br.value = .45; cam.near = 1; cam.far = 9000;
  const y = (x, z) => M.H(x, z), PL = [
    { p: [-150 + 620, 760, -170 + 1330], m: [-150, -60, -170 + 20], f: 40, h: 17.2, b: 1, r: 520, o: { radio: 3, foco: 500, rango: 500, frente: 500 } },
    { p: [-330, 95, -60], m: [-215, 5, -215], f: 40, h: 8.6, b: 1, r: 190, o: { radio: 2, foco: 60, rango: 150, frente: 80 } },
    { p: [-268, 4.2, -232], m: [-250, 6, -300], f: 50, h: 16.8, b: 0, r: 90, o: { radio: .8, foco: 40, rango: 120, frente: 1e6 }, s: 1 },
    { p: [-60, 60, 40], m: [-160, 8, -170], f: 38, h: 18.6, b: 0, r: 220, o: { radio: 1.5, foco: 90, rango: 250, frente: 100 } },
    { p: [-330, 95, -60], m: [-215, 5, -215], f: 40, h: 20.6, b: 1, r: 190, o: { radio: 2, foco: 60, rango: 150, frente: 80 } },
    { p: [-700, 260, 500], m: [-100, 0, -300], f: 42, h: 9, b: 0, r: 700, o: { radio: 3, foco: 900, rango: 1500, frente: 1e6 } }];
  return { dur: 6, cuadro(t) { const q = PL[Math.min(5, Math.floor(t + .01))]; M.bloque(!!q.b); M.hora(q.h); const g = (q.s ? y(q.p[0], q.p[2]) : 0); cam.position.set(q.p[0], q.p[1] + g, q.p[2]); cam.fov = q.f; cam.up.set(0, 1, 0); cam.lookAt(q.m[0], q.m[1] + (q.s ? y(q.m[0], q.m[2]) : 0), q.m[2]); cam.updateProjectionMatrix(); Object.assign(o, q.o); const d = cam.position.distanceTo(new THREE.Vector3(...q.m)); o.sujeto = () => d; M.mueve(t, new THREE.Vector3(q.m[0], y(q.m[0], q.m[2]), q.m[2]), q.r); } };
}
