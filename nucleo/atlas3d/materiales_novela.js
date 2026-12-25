// MATERIALES DE NOVELA (Ajolote, 25-dic-2026; docs/atlas3d_capas.md §15.3). Opt-in: E.modulos += '/nucleo/atlas3d/materiales_novela.js', E.mate = true
// y {tipo:'materiales', brilla:'regex extra', planta:'regex extra', luna:.35, metal:.6, contra:1.7, noche:1} como ÚLTIMA capa (ve lo que ya está en la escena).
// Regla de Edson (25-dic): todo es MATE (suelo, planta, madera, muro, papel, tela, piel); solo reflejan metal, vidrio, agua y ojos.
// contra = cuánto se nota el filo en los personajes; noche = cuánta luz pareja de cielo recibe el escenario (sube donde el suelo se va a negro: entera en la malla del suelo, su raíz en lo demás para que piedritas y muros no salten, sin tinte ni brillo).
// La luz de contra de los planos (y `filo`) es SOLO para los personajes: se reconoce por su decay = 1e-4 y el escenario la ignora en su shader.
export async function registrar(api) {
  const { THREE } = api, BRILLA = /iron|metal|copper|brass|steel|glass|vial|bottle|lantern|chandelier|candelab|candelbra|cleaver|sword|knife|cuchillo|shovel|pala|axe|shield|armor|anvil|water|agua|vidrio/i, PLANTA = /leaves|bush|canopy|grass|flower|hay|fern|weed|moss|hoja_|mata/i;
  const DE_PIEZA = /Eye|Main-hand|Off-hand|Shoulder|Helm|Buckle|Shield/i;      // en los personajes el cuerpo entero es UNA textura: brillan solo ojos y piezas de metal
  const esActor = o => { if (o.isSkinnedMesh && o.skeleton?.bones.some(b => b.name === 'bone_Head')) return true; for (let p = o.parent; p; p = p.parent) if (/^bone_/.test(p.name) && p.name !== 'bone_0') return true; return false; };
  const CH = THREE.ShaderChunk.lights_fragment_begin, SPOT = 'getSpotLightInfo( spotLight, geometryPosition, directLight );', DIR = 'getDirectionalLightInfo( directionalLight, directLight );';
  if (!CH.includes(SPOT) || !CH.includes(DIR)) throw new Error('materiales: cambió el shader de luces de three.js');
  function capaMateriales(c) {
    const b2 = c.brilla && new RegExp(c.brilla, 'i'), p2 = c.planta && new RegExp(c.planta, 'i'), hechos = new Map(), cuenta = { actor: 0, brilla: 0, planta: 0, mate: 0 }, fuera = !!api.scene.getObjectByName('suelo');
    api.scene.traverse(o => { if (!o.isMesh) return; const act = esActor(o);
      for (const m of Array.isArray(o.material) ? o.material : [o.material]) { if (!m?.isMeshStandardMaterial || hechos.has(m)) continue;
        const suelo = /^suelo/.test(o.name), n = `${m.name} ${o.name}`, planta = !act && (PLANTA.test(n) || p2?.test(n) || (fuera && /^relleno/.test(m.name) && m.alphaTest > 0)), brilla = !planta && (act ? DE_PIEZA.test(o.name) : BRILLA.test(n) || b2?.test(n)), k = brilla ? c.metal ?? .6 : 0, luna = planta ? c.luna ?? .35 : 1, ll = `|mate${act ? 1 : 0}${k}/${luna}/${c.contra ?? 1.7}/${c.noche || 1}${suelo ? 's' : ''}`;
        hechos.set(m, ll); cuenta[act ? 'actor' : brilla ? 'brilla' : planta ? 'planta' : 'mate']++;
        const antes = m.onBeforeCompile, llave = m.customProgramCacheKey.call(m); if (!k) { m.metalness = 0; m.envMapIntensity = 0; }
        m.onBeforeCompile = function (sh, r) { antes.call(m, sh, r); const contra = act ? c.contra ?? 1.7 : 0; let L = CH.replace(SPOT, `${SPOT}\n if ( spotLight.decay > .00005 && spotLight.decay < .00015 ) directLight.color *= ${contra.toFixed(3)};`); if (!act && c.noche) L += `\n#if defined( RE_IndirectDiffuse )\n irradiance *= vec3( 1.06, 1., .92 ) * mix( ${Math.sqrt(c.noche).toFixed(3)}, ${(suelo ? c.noche : Math.sqrt(c.noche)).toFixed(3)}, pow2( saturate( dot( normal, ( viewMatrix * vec4( 0., 1., 0., 0. ) ).xyz ) ) ) );\n#endif\n`; if (luna !== 1) L = L.replace(DIR, `${DIR}\n directLight.color *= ${luna.toFixed(3)};`);
          sh.fragmentShader = sh.fragmentShader.replace('#include <lights_physical_fragment>', `#include <lights_physical_fragment>\n material.specularColor *= ${k.toFixed(3)}; material.specularF90 *= ${k.toFixed(3)};`).replace('#include <lights_fragment_begin>', L); };
        m.customProgramCacheKey = () => llave + ll; m.needsUpdate = true; } });
    console.log('[mundo] MATERIALES ' + JSON.stringify(cuenta));
  }
  return { materiales: capaMateriales };
}
