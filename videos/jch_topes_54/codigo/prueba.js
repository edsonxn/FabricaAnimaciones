// Prueba muda de las piezas de mundo.js (3-dic-2026): cuadros sueltos para revisar valle, carretera, carro y ambulancia.
import * as THREE from 'three';
import { Acabado } from './estilos.js';
import { V3, tramo, lerp } from './comun.js';
import { arcillaFab, crearValle, crearCarretera, crearCarro, crearAmbulancia } from './mundo.js';

export const DUR = 12;
export function crear({ renderer, W, H }) {
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const acab = new Acabado(renderer, W, H, 1);
  const arcilla = arcillaFab();
  const ASP = W / H;
  const valle = crearValle(arcilla); valle.cam.aspect = ASP; valle.cam.updateProjectionMatrix();
  const ca = crearCarretera(arcilla); ca.cam.aspect = ASP; ca.cam.updateProjectionMatrix();
  for (let z = -20; z > -300; z -= 42) ca.ponerReductor(z, (z / 42 | 0) % 3 ? 'tope' : 'gris');
  ca.ponerReductor(-330, 'meseta'); ca.ponerReductor(-370, 'cojin');
  ca.senal(-310, 'SP41'); ca.senal(-300, 'SR9', -1); ca.escuela(-335, 1);
  const carro = crearCarro(arcilla, 0xd8452e); ca.esc.add(carro.g);
  const amb = crearAmbulancia(arcilla); ca.esc.add(amb.g);
  valle.topes.forEach((_, k) => valle.ponerTope(k, 1)); valle.listoTopes(); valle.progreso(99);
  return {
    paso() {},
    pintar(t) {
      const cuadro = Math.round(t * 30);
      if (t < 4) {
        const L = t < 2 ? valle.lugares['Juchipila'] : valle.lugares['Apozol'];
        const mira = L.p.clone(), dist = t < 2 ? 900 : 260;
        valle.cam.position.copy(mira).add(V3(-dist * 0.35, dist * 0.75, dist * 0.9)); valle.cam.lookAt(mira); valle.cam.updateMatrixWorld();
        valle.apuntarSol(mira);
        acab.pintar(valle.esc, valle.cam, cuadro, 30, 300); return;
      }
      ca.esc.background = ca.cielos.dia;
      if (t < 8) {
        const z = lerp(-14, -24, tramo(t, 4, 8));
        const h = [0, 0, 0, 0].map((_, i) => ca.piso(carro.ruedas[i].w.position.x, z + carro.ruedas[i].zEje));
        carro.rayosX(t >= 6); carro.pose({ x: 1.8, z, giro: -z, hLl: h, heave: 0.05, pitch: 0.02, calor: t >= 6 ? 0.8 : 0 });
        amb.g.visible = false;
        const mira = V3(1.6, 0.7, z);
        ca.cam.position.copy(mira).add(t < 6 ? V3(-6.5, 2.6, 4.5) : V3(-3.2, 1.2, 1.5)); ca.cam.lookAt(mira); ca.cam.updateMatrixWorld();
        ca.apuntarSol(mira);
        acab.pintar(ca.esc, ca.cam, cuadro, 6, 40); return;
      }
      if (t < 10) {
        amb.g.visible = true; carro.g.visible = false;
        amb.pose({ x: 1.8, z: -60, t, sirena: 1 });
        const mira = V3(1.8, 1.2, -60); ca.cam.position.copy(mira).add(V3(-7, 3, -6)); ca.cam.lookAt(mira); ca.cam.updateMatrixWorld();
        ca.apuntarSol(mira);
        acab.pintar(ca.esc, ca.cam, cuadro, 8, 50); return;
      }
      amb.pose({ x: 1.8, z: -372, t }); carro.g.visible = true; carro.rayosX(false); carro.pose({ x: -1.8, z: -338 });
      const mira = V3(0, 0.5, -345); ca.cam.position.copy(mira).add(V3(-9, 7, 14)); ca.cam.lookAt(mira); ca.cam.updateMatrixWorld();
      ca.apuntarSol(mira);
      acab.pintar(ca.esc, ca.cam, cuadro, 10, 60);
    },
  };
}
