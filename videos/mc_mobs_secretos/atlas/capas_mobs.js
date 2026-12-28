// mc_mobs_secretos · CARGADOR DE MOBS con el modelo y la animación OFICIALES + capas propias (Gavilán, 27-dic-2026).
// Módulo opcional: E.modulos = ['/videos/mc_mobs_secretos/atlas/capas_mobs.js']. No toca atlas.js ni capas_mc.js. Uso y trampas: REVISION.md.
// Coordenadas en BLOQUES del mapa de la capa voxel `mundo` (x este, y arriba, z sur). Todo es función de t (sin acumular dt): un cuadro
// suelto de revisión sale igual que en el render.
//   mob_mc        un mob: `mob` (tabla MOBS), camina [[t,x,z]] | vuelo [[t,x,y,z]] | x,z,(y), rumbo, anims, mira, encara, dano, muere, bebe…
//   anillos_voz   anillos de sonido hechos de cubos que salen de un punto y suben (cada vez más torcidos)
//   estela_mob    motas que suelta un mob en vuelo con las puntas de las alas (en el juego: las del phantom)
//   luz_mc        luz de punto (antorcha, lava, corazón) con titileo   ·   luna_mc  luna cuadrada del juego con halo   ·   lagrimas_mc   gotas de llanto   ·   cama_mc   la cama del juego
export function registrar(api) {
  const { THREE, MAPA, claves, rnd, clamp, actualizables, posCamara, anclasDef, suave, rebote } = api;
  const AQUI = '/videos/mc_mobs_secretos/atlas/', TX = '/videos/_kit_atlas3d/modelos_mc/textures/', G = Math.PI / 180;
  const { sin, cos, PI, abs, min, max, hypot, atan2 } = Math;
  const carga = new THREE.TextureLoader(), cacheT = {}, cacheJ = {};
  const texDe = im => { const t = im.isTexture ? im : new THREE.CanvasTexture(im); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return t; };
  const tex = r => cacheT[r] = cacheT[r] || carga.loadAsync(r.startsWith('/') ? r : TX + r).then(texDe);
  const json = r => cacheJ[r] = cacheJ[r] || fetch(r).then(x => { if (!x.ok) throw new Error('no carga ' + r); return x.text(); }).then(s => JSON.parse(s.replace(/^\s*\/\/.*$/gm, '')));
  // varias texturas una encima de otra (aldeano = piel + bioma + oficio), como las pinta el juego
  const capasTex = async L => { if (typeof L === 'string') return tex(L); const k = L.join('|'); if (cacheT[k]) return cacheT[k];
    return cacheT[k] = Promise.all(L.map(tex)).then(T => { const cv = document.createElement('canvas'); cv.width = T[0].image.width; cv.height = T[0].image.height;
      const g = cv.getContext('2d'); g.imageSmoothingEnabled = false; for (const t of T) g.drawImage(t.image, 0, 0, cv.width, cv.height); return texDe(cv); }); };
  async function mundo(c) {
    const v = api.E.capas.find(k => k.tipo === 'voxel' && (!c.mundo || k.id === c.mundo));
    if (!v) { const { b, O } = api.E.marcoMC || { b: 1, O: [0, 0, 0] }; return { b, O, alto: () => 0, p: (x, y, z) => new THREE.Vector3(O[0] + x * b, O[1] + y * b, O[2] + z * b) }; }
    const J = await json(v.datos), m = J.mapa, b = v.bloque ?? m.bloque, O = v.origen || [(m.u0 - .5) * MAPA, v.y0 ?? .002, (m.v0 - .5) * api.D], n = J.n;
    return { b, O, J, alto: (x, z) => J.alturas[clamp(Math.floor(z), 0, n - 1) * n + clamp(Math.floor(x), 0, n - 1)] || 0, p: (x, y, z) => new THREE.Vector3(O[0] + x * b, O[1] + y * b, O[2] + z * b) };
  }

  // ================================================================ ANIMACIONES PROCEDURALES (portadas de setupAnim de Java 1.21.10)
  // R(hueso) = {r: [x, y, z] rad y p: [x, y, z] px EN EL ESPACIO DE JAVA (y abajo), ve} que parte de la pose de reposo.
  // C = {ws: paso acumulado, am: amplitud 0-1, ed: edad en ticks, t, c: la capa}
  const onda = (x, p) => (abs(((x % p) + p) % p - p / 2) - p / 4) / (p / 4);
  const cuatro = (R, C, k = 1.4) => { const a = cos(C.ws * .6662) * k * C.am; R('right_hind_leg').r[0] = a; R('left_hind_leg').r[0] = -a; R('right_front_leg').r[0] = -a; R('left_front_leg').r[0] = a; };
  const dosPies = (R, C, k = 1.4) => { const a = cos(C.ws * .6662) * k * C.am; R('right_leg').r[0] = a; R('left_leg').r[0] = -a; };
  const brazos = (R, C, k = 1) => { const a = cos(C.ws * .6662) * C.am * k; R('right_arm').r[0] = -a; R('left_arm').r[0] = a; };
  const mece = (R, C) => { const z = cos(C.ed * .09) * .05 + .05, x = sin(C.ed * .067) * .05; R('right_arm').r[2] += z; R('left_arm').r[2] -= z; R('right_arm').r[0] += x; R('left_arm').r[0] -= x; };
  const V = (c, k, t, d = 0) => c[k] === undefined ? d : typeof c[k] === 'boolean' ? +c[k] : claves(c[k], t, d);
  const MOV = {
    phantom(R, C) { const f = C.al * 7.448451 * G, a = cos(f) * 16 * G * C.amp; for (const [k, s] of [['left_wing', 1], ['right_wing', -1]]) { R(k + '_base').r[2] = s * a; R(k + '_tip').r[2] = s * a; }
      const q = -(5 + cos(f * 2) * 5) * G; R('tail_base').r[0] = q; R('tail_tip').r[0] = q; },
    villager(R, C) { dosPies(R, C, .7); const se = V(C.c, 'sentado', C.t), gr = V(C.c, 'grita', C.t); if (se > 0) for (const [k, l] of [['left_leg', -1], ['right_leg', 1]]) { R(k).r[0] = -1.4137 * se; R(k).r[1] = .3142 * l * se; R(k).r[2] = .0785 * l * se; }
      if (gr > 0) { const h = R('head'); h.r[0] -= .5 * gr; h.r[1] += .1 * sin(C.ed * 1.9) * gr; h.r[2] += .07 * sin(C.ed * 1.45) * gr; } const no = V(C.c, 'niega', C.t); if (no > 0) { R('head').r[2] = .3 * sin(.45 * C.ed) * no; R('head').r[0] = .4 * no; } },
    illager(R, C) { dosPies(R, C, .7); const se = V(C.c, 'sentado', C.t); if (se > 0) for (const [k, l] of [['left_leg', -1], ['right_leg', 1]]) { R(k).r[0] = -1.4137 * se; R(k).r[1] = .3142 * l * se; R(k).r[2] = .0785 * l * se; } const m = V(C.c, 'conjura', C.t); R('hat').ve = false; const cruz = C.c.brazos === 'cruzados' && m < .5; R('arms').ve = cruz; R('right_arm').ve = R('left_arm').ve = !cruz; const ba = V(C.c, 'ballesta', C.t);
      brazos(R, C); mece(R, C); if (m > 0) for (const [k, s] of [['right_arm', 1], ['left_arm', -1]]) { R(k).r[0] = cos(C.ed * .6662) * .25; R(k).r[1] = 0; R(k).r[2] = s * 2.3561945 * m; }
      if (ba > 0) { const A = R('right_arm'), B = R('left_arm'); A.r = [A.r[0] * (1 - ba) - 1.47 * ba, -.3 * ba, 0]; B.r = [B.r[0] * (1 - ba) - 1.5 * ba, .6 * ba, 0]; } },
    zombie(R, C) { dosPies(R, C); const a = V(C.c, 'golpe', C.t), f = sin(a * PI), f1 = sin((1 - (1 - a) * (1 - a)) * PI), x = -PI / (C.c.agresivo ? 1.5 : 2.25) + f * 1.2 - f1 * .4;
      R('right_arm').r = [x, -(.1 - f * .6), 0]; R('left_arm').r = [x, .1 - f * .6, 0]; mece(R, C); },
    player(R, C) { dosPies(R, C); brazos(R, C); mece(R, C); const o = V(C.c, 'ofrece', C.t); if (o > 0) R('right_arm').r[0] += (-1.35 - R('right_arm').r[0]) * o; const nu = V(C.c, 'nudillos', C.t); if (nu > 0) { let g = 0; for (const x of C.c.truena || []) if (C.t > x - .12 && C.t < x + .22) g = max(g, sin(clamp((C.t - x + .12) / .34) * PI)); for (const [k, l] of [['right_arm', -1], ['left_arm', 1]]) { const A = R(k); A.r[0] += (-1.32 - .1 * g * l - A.r[0]) * nu; A.r[1] += l * (.62 + .1 * g) * nu; A.r[2] += l * -.12 * g * nu; } } const ag = V(C.c, 'agacha', C.t);
      if (ag > 0) { R('body').r[0] += .5 * ag; R('body').p[1] += 3.2 * ag; R('head').p[1] += 4.2 * ag; for (const k of ['right_arm', 'left_arm']) { R(k).r[0] += .4 * ag; R(k).p[1] += 3.2 * ag; } for (const k of ['right_leg', 'left_leg']) { R(k).p[2] += 4 * ag; R(k).p[1] += .2 * ag; } } },
    strider(R, C) { const f = min(C.am, .25), w = C.ws * 1.5, e = C.ed, b = R('body'); b.r[2] = .1 * sin(w) * 4 * f; b.p[1] = 2 - 2 * cos(w) * 2 * f; const L = R('left_leg'), D = R('right_leg');
      L.r[0] = sin(w * .5) * 2 * f; D.r[0] = sin(w * .5 + PI) * 2 * f; L.r[2] = .1745 * cos(w * .5) * f; D.r[2] = .1745 * cos(w * .5 + PI) * f; L.p[1] = 8 + 2 * sin(w * .5 + PI) * 2 * f; D.p[1] = 8 + 2 * sin(w * .5) * 2 * f;
      const h = cos(w + PI) * f; for (const [k, a, v, q] of [['bottom', 1.3, .05, -.4], ['middle', 1.2, .1, .2], ['top', .6, .1, .4]]) for (const l of ['left', 'right']) R(`${l}_${k}_bristle`).r[2] += h * a + v * sin(e * q);
      const en = V(C.c, 'encoge', C.t); if (en > 0) { L.s[1] *= max(.06, 1 - .94 * en); D.s[1] *= max(.06, 1 - .94 * en); } C.ladeo = V(C.c, 'tumba', C.t) * G; },
    parrot(R, C) { const vu = V(C.c, 'vuela', C.t), se = V(C.c, 'sentado', C.t), al = vu * (sin(C.al * .9) + 1) * .9, y = al * .3; for (const k of ['left_leg', 'right_leg']) R(k).r[0] += vu * .698 + se * 1.5708;
      const a = cos(C.ws * .6662) * 1.4 * C.am * (1 - vu); R('left_leg').r[0] += a; R('right_leg').r[0] -= a; R('tail').r[0] += cos(C.ws * .6662) * .3 * C.am; R('left_wing').r[2] = -.0873 - al; R('right_wing').r[2] = .0873 + al;
      for (const k of ['head', 'tail', 'body', 'left_wing', 'right_wing', 'left_leg', 'right_leg']) R(k).p[1] += y + 1.9 * se; const ba = V(C.c, 'baila', C.t); if (ba > 0) { const x = cos(C.ed) * ba, s = sin(C.ed) * ba;
        for (const k of ['head', 'body', 'left_wing', 'right_wing', 'tail']) { R(k).p[0] += x; R(k).p[1] += s; } R('head').r[2] = s * .4; } const pi = V(C.c, 'pica', C.t); if (pi > 0) { R('head').r[0] += .9 * pi; R('head').p[1] += .8 * pi; } },
    iron_golem(R, C) { const o = onda(C.ws, 13) * C.am; R('right_leg').r[0] = -1.5 * o; R('left_leg').r[0] = 1.5 * o; const fl = V(C.c, 'flor', C.t), g = V(C.c, 'golpe', C.t); let d = (-.2 + 1.5 * onda(C.ws, 13)) * C.am, i = (-.2 - 1.5 * onda(C.ws, 13)) * C.am;
      d += (-.8 + .025 * onda(C.ed, 70) - d) * fl; i *= 1 - fl; if (g > 0) d = i = -2 + 1.5 * onda(10 - g * 10, 10); R('right_arm').r[0] = d; R('left_arm').r[0] = i; C.ladeo = 6.5 * G * onda(C.ws + 6, 13) * C.am; },
    ghast(R, C) { for (let i = 0; i < 9; i++) R('tentacle' + i).r[0] = .2 * sin(C.ed * .3 + i) + .4; },
    rabbit(R, C) { const s = C.sal, f = 50 * s * G, a = -40 * s * G; for (const l of ['left', 'right']) { R(l + '_haunch').r[0] = f - 21 * G; R(l + '_hind_foot').r[0] = 21 * G + f * .4; R(l + '_front_leg').r[0] = a - 11 * G; } },
    ravager(R, C) { const a = cos(C.ws * .6662) * .4 * C.am, B = V(C.c, 'boca', C.t); R('right_hind_leg').r[0] = a; R('left_hind_leg').r[0] = -a; R('right_front_leg').r[0] = -a; R('left_front_leg').r[0] = a; R('mouth').r[0] = .03 + B * 1.05; R('neck').r[0] = -B * .16; const q = V(C.c, 'respira', C.t), h = sin(C.t * 2.6); if (q) { R('body').s = [1 + .025 * h * q, 1, 1 + .035 * h * q]; R('neck').r[0] += .07 * h * q; } const ca = V(C.c, 'cabecea', C.t); if (ca) { R('neck').r[0] += .28 * ca * abs(sin(C.t * 3.1)); R('neck').r[1] = .22 * ca * sin(C.t * 2.3); } },
    creeper(R, C) { cuatro(R, C); }, cow(R, C) { cuatro(R, C); }, pig(R, C) { cuatro(R, C); }, wolf(R, C) { cuatro(R, C); },
    cat(R, C) { cuatro(R, C, 1); R('tail2').r[0] = 1.7278761 + .785 * cos(C.ws) * C.am; const L = V(C.c, 'echado', C.t); if (L > 0) { const m = (k, i, v) => { const h = R(k); h.r[i] += (v - h.r[i]) * L; };
      m('head', 2, -1.27); m('head', 1, 1.27); m('left_front_leg', 0, -1.27); m('right_front_leg', 0, -.47); m('right_front_leg', 2, -.2); m('left_hind_leg', 0, -.4); m('right_hind_leg', 0, .5); m('right_hind_leg', 2, -.5); m('tail1', 0, .8); m('tail2', 0, -.4); C.ladeo = 90 * G * L; C.sube = 1.6 * L; }
      const O = V(C.c, 'ovillo', C.t); if (O > 0) { const re = sin(C.ed * .11) * .025 * O;                          // hecho bolita: patas dobladas, cabeza abajo, cola junto al cuerpo, respira
        for (const k of ['left_front_leg', 'right_front_leg']) { const h = R(k); h.r[0] *= 1 - O; h.s[1] *= 1 - .4 * O; } for (const k of ['left_hind_leg', 'right_hind_leg']) { const h = R(k); h.r[0] *= 1 - O; h.s[1] *= 1 - .7 * O; }
        const h = R('head'); h.r[0] += (.3 + re * 2) * O; h.p[1] += 1.6 * O; R('body').s[0] *= 1 + re; R('tail1').r[0] += (1.2 - R('tail1').r[0]) * O; R('tail2').r[0] += (1.5 - R('tail2').r[0]) * O; R('tail1').r[1] = .7 * O; C.sube = -4 * (C.c.escala || 1) * O; } },
    enderman(R, C) { dosPies(R, C, .7); brazos(R, C, .5); for (const k of ['right_leg', 'left_leg', 'right_arm', 'left_arm']) R(k).r[0] = clamp(R(k).r[0], -.4, .4); if (C.lv > 0) for (const [k, q] of [['right_arm', .05], ['left_arm', -.05]]) { const e = R(k).r; R(k).r = [e[0] + (-.5 - (C.baja || 0) - e[0]) * C.lv, e[1] * (1 - C.lv), e[2] + (q - e[2]) * C.lv]; }
      const g = V(C.c, 'grita', C.t); R('head').p[1] -= 5 * g; R('hat').p[1] += 5 * g; },
    warden(R, C) { const q = 1 - (C.kf || 0), f2 = min(.5, 3 * C.am) * q, w = C.ws * .8662, a = cos(w), s = sin(w), m = min(.35, f2), e = C.ed * .1; R('head').r[2] += .3 * s * f2 + .06 * cos(e) * q; R('head').r[0] += 1.2 * cos(w + PI / 2) * m + .06 * sin(e) * q;
      R('body').r[2] += .1 * s * f2 + .025 * sin(e) * q; R('body').r[0] += a * m + .025 * cos(e) * q; R('left_leg').r[0] += a * f2; R('right_leg').r[0] += cos(w + PI) * f2; R('left_arm').r[0] -= .8 * a * f2; R('right_arm').r[0] -= .8 * s * f2;
      const te = V(C.c, 'antenas', C.t) * cos(C.ed * 2.25) * PI * .1; R('left_tendril').r[0] += te; R('right_tendril').r[0] -= te;
      const co = V(C.c, 'costillas', C.t), re = V(C.c, 'respira', C.t), di = V(C.c, 'disenos', C.t); if (co) { R('right_ribcage').r[1] += 125 * G * co; R('left_ribcage').r[1] -= 125 * G * co; }   // costillas: 0-1 (1 = como en el rugido sónico del juego)
      if (re) { const u = .5 - .5 * cos(C.t * 2.1), b = R('body'); b.s[0] *= 1 + .05 * u * re; b.s[2] *= 1 + .1 * u * re; b.r[0] -= .05 * u * re; R('head').r[0] += .07 * u * re; for (const [k, l] of [['right_arm', 1], ['left_arm', -1]]) R(k).r[2] += .06 * u * re * l; }
      if (di > .5) { const n = Math.floor(C.t * 9), a = (i, x, y) => { const q = Math.abs(sin((n * 13 + i) * 78.233) * 43758.5453) % 1; return x + (y - x) * q; };                              // disenos: cada novena de segundo, otras proporciones
        R('head').s = [a(1, .6, 1.5), a(2, .5, 1.6), a(3, .6, 1.4)]; R('body').s = [a(4, .7, 1.2), a(5, 1, 1.22), a(6, .7, 1.3)]; for (const k of ['right_arm', 'left_arm']) { R(k).s = [a(7, .5, 1.4), a(8, .6, 1.3), a(9, .6, 1.4)]; R(k).r[2] += a(12, 0, .3) * (k[0] === 'r' ? 1 : -1); } for (const k of ['right_tendril', 'left_tendril']) R(k).s = [a(10, .3, 2), a(11, .3, 2.2), 1]; } },
    ender_dragon(R, C) { const f = C.al * .055 * 2 * PI / 1.0, y0 = (sin(f - 1) + 1) * 1; for (const [k, s] of [['left_wing', 1], ['right_wing', -1]]) { R(k).r = [.125 - cos(f) * .2, -s * .25, -s * (sin(f) + .125) * .8]; R(k + '_tip').r[2] = s * (sin(f + 2) + .5) * .75; }
      R('jaw').r[0] = (sin(f) + 1) * .2; for (let i = 0; i < 12; i++) { R('tail' + i).p[0] += sin(f * .5 + i * .45) * i * .9; R('tail' + i).p[1] -= sin(f + i * .5) * 1.5 * y0; } for (let i = 0; i < 5; i++) R('neck' + i).p[1] -= cos(f + i * .4) * 1.5 * y0; },
    nada() {},
  };
  const AL = ['entity/villager/villager.png', 'entity/villager/type/plains.png'];
  // m = modelo de modelos/mobs.json · tex · ojos (capa que brilla) · mov · k = escala del renderizador del juego · kf = animaciones por claves (geo_bedrock)
  const MOBS = {
    phantom: { tex: 'entity/phantom.png', ojos: 'entity/phantom_eyes.png', mov: 'phantom', sube: 0, centro: 24, vuela: 1 },
    villager: { tex: AL, mov: 'villager' }, villager_baby: { tex: AL, mov: 'villager', cabeza: 1.5, bebe: 1 },
    zombie: { tex: 'entity/zombie/zombie.png', mov: 'zombie' }, player: { tex: 'entity/player/wide/steve.png', mov: 'player', k: .9375 },
    strider: { tex: 'entity/strider/strider.png', frio: 'entity/strider/strider_cold.png', mov: 'strider' }, parrot: { tex: 'entity/parrot/parrot_red_blue.png', mov: 'parrot' },
    iron_golem: { tex: 'entity/iron_golem/iron_golem.png', mov: 'iron_golem' }, ghast: { tex: 'entity/ghast/ghast.png', grito: 'entity/ghast/ghast_shooting.png', mov: 'ghast', vuela: 1 },
    creaking: { tex: 'entity/creaking/creaking.png', ojos: 'entity/creaking/creaking_eyes.png', mov: 'nada', kf: 'creaking', camina: 'creaking.walk' },
    rabbit: { tex: 'entity/rabbit/brown.png', mov: 'rabbit' }, rabbit_baby: { tex: 'entity/rabbit/brown.png', mov: 'rabbit' },
    warden: { tex: 'entity/warden/warden.png', mov: 'warden', kf: 'warden', capas: [['entity/warden/warden_bioluminescent_layer.png', () => 1], ['entity/warden/warden_pulsating_spots_1.png', e => max(0, cos(e * .045)) * .25],
      ['entity/warden/warden_pulsating_spots_2.png', e => max(0, cos(e * .045 + PI)) * .25], ['entity/warden/warden_heart.png', (e, c, t) => latido(c, t)]] },
    ravager: { tex: 'entity/illager/ravager.png', mov: 'ravager' }, pillager: { tex: 'entity/illager/pillager.png', mov: 'illager' }, evoker: { tex: 'entity/illager/evoker.png', mov: 'illager' }, vindicator: { tex: 'entity/illager/vindicator.png', mov: 'illager' },
    axolotl: { tex: 'entity/axolotl/axolotl_lucy.png', mov: 'nada', kf: 'axolotl' }, enderman: { tex: 'entity/enderman/enderman.png', ojos: 'entity/enderman/enderman_eyes.png', mov: 'enderman' },
    cow: { tex: 'entity/cow/temperate_cow.png', mov: 'cow' }, cat: { tex: 'entity/cat/tabby.png', mov: 'cat' }, creeper: { tex: 'entity/creeper/creeper.png', mov: 'creeper' }, pig: { tex: 'entity/pig/temperate_pig.png', mov: 'pig' },
    ender_dragon: { tex: 'entity/enderdragon/dragon.png', ojos: 'entity/enderdragon/dragon_eyes.png', mov: 'ender_dragon', vuela: 1 },
  };
  // el corazón del warden: un latido cada `latido.cada` s (40 ticks tranquilo, 10 furioso) que se apaga en medio segundo, como en el juego
  const latido = (c, t) => max(claves(c.latePiso, t, 0), latido0(c, t)), latido0 = (c, t) => { const L = c.late || { cada: 2 }; if (Array.isArray(L)) { const u = L.filter(x => x <= t).pop(); return u === undefined ? 0 : max(0, 1 - (t - u) / .5); } return max(0, 1 - (((t - (L.t0 || 0)) % L.cada + L.cada) % L.cada) / .5); };

  // ================================================================ ANIMACIONES POR CLAVES (geo_bedrock/*.animation.json + molang)
  const molang = {};
  const evalua = (e, X) => { if (typeof e === 'number') return e; if (!molang[e]) { const s = String(e).toLowerCase().replace(/(\d)f\b/g, '$1').replace(/math\./g, 'M.').replace(/\b(query|q)\.(\w+)/g, "(Q['$2']??0)").replace(/\b(variable|v)\.(\w+)/g, "(W['$2']??0)").replace(/\bthis\b/g, '0');
    molang[e] = new Function('M', 'Q', 'W', 'return ' + s); } return molang[e](MM, X.q, X.v); };
  const MM = { sin: a => sin(a * G), cos: a => cos(a * G), abs, min, max, pow: Math.pow, mod: (a, b) => a % b, clamp, sqrt: Math.sqrt, floor: Math.floor, exp: Math.exp, lerp: (a, b, k) => a + (b - a) * k };
  const tri = (v, X) => (Array.isArray(v) ? v : [v, v, v]).map(e => evalua(e, X));
  const normal = s => s.replace(/([a-z0-9])([A-Z])/g, '$1_$2').toLowerCase();
  function canal(ch, t, X) {
    if (ch === undefined) return null; if (typeof ch !== 'object' || Array.isArray(ch)) return tri(ch, X);
    const K = ch.__k || (Object.defineProperty(ch, '__k', { value: Object.keys(ch).map(k => [parseFloat(k), ch[k]]).sort((a, b) => a[0] - b[0]), enumerable: false }), ch.__k);
    const val = (o, lado) => tri(o && !Array.isArray(o) && typeof o === 'object' ? (o[lado] ?? o.post ?? o.pre) : o, X);
    if (t <= K[0][0]) return val(K[0][1], 'pre'); const n = K.length; if (t >= K[n - 1][0]) return val(K[n - 1][1], 'post');
    let i = 0; while (K[i + 1][0] < t) i++; const s = (t - K[i][0]) / max(K[i + 1][0] - K[i][0], 1e-6), a = val(K[i][1], 'post'), b = val(K[i + 1][1], 'pre');
    if (K[i][1]?.lerp_mode === 'catmullrom' || K[i + 1][1]?.lerp_mode === 'catmullrom') { const p = val(K[max(i - 1, 0)][1], 'post'), q = val(K[min(i + 2, n - 1)][1], 'pre');
      return a.map((_, j) => .5 * (2 * a[j] + (b[j] - p[j]) * s + (2 * p[j] - 5 * a[j] + 4 * b[j] - q[j]) * s * s + (3 * a[j] - p[j] - 3 * b[j] + q[j]) * s * s * s)); }
    return a.map((x, j) => x + (b[j] - x) * s);
  }

  // ================================================================ MODELO
  const geos = {};
  async function modelo(nombre, mapa, UU) {
    const J = (await json(AQUI + 'modelos/mobs.json'))[nombre]; if (!J) throw new Error('mob_mc: no hay modelo ' + nombre);
    const mat = new THREE.MeshLambertMaterial({ map: mapa, alphaTest: .1, side: THREE.DoubleSide });
    mat.onBeforeCompile = sh => { Object.assign(sh.uniforms, UU);                 // golpe rojo (la capa «overlay» del juego), destello blanco y tinte
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uRojo, uBlanco; uniform vec3 uTinte;')
        .replace('#include <opaque_fragment>', 'outgoingLight = mix(mix(outgoingLight * uTinte, vec3(.72, .02, .01) * (.35 + dot(outgoingLight, vec3(.6))), uRojo * .5), vec3(1.), uBlanco);\n#include <opaque_fragment>'); };
    mat.customProgramCacheKey = () => 'mobmc'; mat.shadowSide = THREE.DoubleSide;
    const raiz = new THREE.Group(), H = [], porN = {};
    J.huesos.forEach((h, i) => {
      const g = new THREE.Group(); g.position.set(...h.pos); g.rotation.set(h.rot[0], h.rot[1], h.rot[2], 'ZYX'); g.scale.set(...h.esc); (h.p < 0 ? raiz : H[h.p].g).add(g);
      let malla = null;
      if (h.q.length) { const k = nombre + i; if (!geos[k]) { const pos = [], uv = [], nor = [], idx = []; const A = new THREE.Vector3(), B = new THREE.Vector3();
          h.q.forEach((q, j) => { A.set(q[1][0] - q[0][0], q[1][1] - q[0][1], q[1][2] - q[0][2]); B.set(q[2][0] - q[1][0], q[2][1] - q[1][1], q[2][2] - q[1][2]); A.cross(B).normalize();
            const cu = (q[0][3] + q[2][3]) / 2, cv = (q[0][4] + q[2][4]) / 2;                      // UV metida un pelo hacia el centro: en los planos sin grosor asomaba el texel vecino
            for (const v of q) { pos.push(v[0], v[1], v[2]); uv.push(cu + (v[3] - cu) * .994, 1 - (cv + (v[4] - cv) * .994)); nor.push(A.x, A.y, A.z); } idx.push(j * 4, j * 4 + 1, j * 4 + 2, j * 4, j * 4 + 2, j * 4 + 3); });
          const o = geos[k] = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); o.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); o.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); o.setIndex(idx); }
        malla = new THREE.Mesh(geos[k], mat); malla.castShadow = malla.receiveShadow = true; malla.frustumCulled = false; g.add(malla); }
      const o = { g, malla, rot0: h.rot, pos0: h.pos, esc0: h.esc, n: h.n }; H.push(o); if (!(h.n in porN) || h.q.length) porN[h.n] = o;
    });
    return { raiz, H, porN, mat };
  }
  // capa que brilla sola (ojos, corazón, manchas): misma malla, sin luz, sumada encima
  async function brilla(M, r) { const m = new THREE.MeshBasicMaterial({ map: await tex(r), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1, fog: false, side: THREE.DoubleSide });
    const L = M.H.filter(h => h.malla).map(h => { const q = new THREE.Mesh(h.malla.geometry, m); q.renderOrder = 6; q.frustumCulled = false; h.g.add(q); return q; }); return { m, L, pon(v, dia) { m.opacity = clamp(v); m.blending = dia ? THREE.NormalBlending : THREE.AdditiveBlending; m.toneMapped = !dia; m.color.setScalar(dia ? 1 : max(v, 1)); for (const q of L) q.visible = v > .004; } }; }   // dia: tal cual la textura (sumada a la piel BLANCA de los ojos del enderman daba blanco puro)

  // ================================================================ RUTAS (tablas a 60/s: posición, rumbo suavizado, distancia)
  const FR = 60;
  function ruta(c, w, t0, t1) {
    const n = max(2, Math.ceil((t1 - t0) * FR) + 1), P = [], S = { t0, n, P }; const v = c.vuelo, k = c.camina;
    const en = t => {
      if (v) { if (t <= v[0][0]) return v[0].slice(1, 4); const N = v.length; if (t >= v[N - 1][0]) return v[N - 1].slice(1, 4); let i = 0; while (v[i + 1][0] < t) i++;
        const a = v[i], b = v[i + 1], h = b[0] - a[0], s = (t - a[0]) / h; const m = (q, j) => { const p = v[max(q - 1, 0)], r = v[min(q + 1, N - 1)]; return q === 0 && c.arranca || q === N - 1 && c.frena ? 0 : (r[j] - p[j]) / max(r[0] - p[0], 1e-6); };
        const s2 = s * s, s3 = s2 * s; return [1, 2, 3].map(j => (2 * s3 - 3 * s2 + 1) * a[j] + (s3 - 2 * s2 + s) * h * m(i, j) + (3 * s2 - 2 * s3) * b[j] + (s3 - s2) * h * m(i + 1, j)); }
      if (k) { if (t <= k[0][0]) return [k[0][1], null, k[0][2]]; for (let i = 0; i < k.length - 1; i++) if (t <= k[i + 1][0]) { const s = suave((t - k[i][0]) / max(k[i + 1][0] - k[i][0], 1e-6)); return [k[i][1] + (k[i + 1][1] - k[i][1]) * s, null, k[i][2] + (k[i + 1][2] - k[i][2]) * s]; }
        const u = k[k.length - 1]; return [u[1], null, u[2]]; }
      return [c.x, null, c.z]; };
    let yaw = null, dist = 0, ant = null, yv = null;
    for (let i = 0; i < n; i++) { const t = t0 + i / FR, q = en(t), r = en(t + .05), a = en(t - .05); if (q[1] === null) q[1] = c.yk ? claves(c.yk, t, 0) : (c.y ?? w.alto(q[0], q[2]));
      if (yv !== null && !c.yk && !v) q[1] = yv += clamp(q[1] - yv, -7 / FR, 7 / FR); yv = q[1];                                     // sube y baja escalones sin brincar de golpe
      const dx = r[0] - a[0], dz = r[2] - a[2], dy = v ? r[1] - a[1] : 0, L = hypot(dx, dz), vel = hypot(dx, dz, dy) / .1; let ob = L > .004 ? atan2(dx, dz) : null; const rk = c.rumboK;
      if (rk) ob = claves(rk, t, 0) * G; else if (c.siempre !== undefined) ob = c.siempre * G;
      if (yaw === null) yaw = ob ?? (c.rumbo || 0) * G; else if (ob !== null) { const d = atan2(sin(ob - yaw), cos(ob - yaw)); yaw += v || rk ? d : d * min(1, 9 / FR); }
      if (ant) dist += hypot(q[0] - ant[0], q[2] - ant[2]); ant = q; P.push([q[0], q[1], q[2], yaw, dist, vel, v ? atan2(dy, max(L, 1e-4)) * (vel > .3 ? 1 : 0) : 0, 0]); }
    if (v) for (let i = 0; i < n; i++) { const a = P[max(i - 8, 0)][3], b = P[min(i + 8, n - 1)][3]; P[i][7] = atan2(sin(b - a), cos(b - a)) / (16 / FR); }
    S.en = t => { const x = clamp((t - t0) * FR, 0, n - 1.001), i = Math.floor(x), f = x - i, a = P[i], b = P[min(i + 1, n - 1)]; return a.map((q, j) => j === 3 ? q + atan2(sin(b[3] - q), cos(b[3] - q)) * f : q + (b[j] - q) * f); };
    return S;
  }
  const rutas = {};

  // mob_mc ------------------------------------------------------------------------------------------------------------------------
  // mob, id, tex | texEn [[t, ruta]], escala, cabeza, t0, t1, aparece (pop) · camina [[t,x,z]] | vuelo [[t,x,y,z]] (con arranca/frena) | x, z, y | yk
  // rumbo (grados, 0 = mira al sur +z, 90 = al este) · rumboK claves · encara claves 0-1 (gira entero hacia la cámara) · banco (alabeo en curva)
  // anims [{a: 'warden.emerge', t0, t1, vel, peso, bucle, funde}] (geo_bedrock) · mira {t0, t1, a: 'camara' | [x,y,z], max}
  // paso (0-1 fijo: anda sin moverse) · aleteo claves (velocidad ×) · ampl · dano [t…] · muere t (cae de lado y se va en humo a +1 s) · tiembla claves
  // acostado (en la cama, cabeza al norte; `rumbo` la gira) · ojos claves (>1 = más) · tinte '#hex' | [[t,'#hex']] · blanco claves · oculta [huesos]
  // enciende [{h: [huesos], op: claves, color}] · lleva 'grass_block' (bloque en brazos) · salta (conejo: bloques por salto) · ancla · posa · estrella
  async function capaMob(c) {
    const w = await mundo(c), D = MOBS[c.mob]; if (!D) throw new Error('mob_mc: «' + c.mob + '» no está en MOBS: ' + Object.keys(MOBS).join(', '));
    const U = { uRojo: { value: 0 }, uBlanco: { value: 0 }, uTinte: { value: new THREE.Color(1, 1, 1) } };
    const M = await modelo(D.m || c.mob, await capasTex(c.tex || D.tex), U), esc = w.b / 16 * (c.escala || 1) * (D.k || 1), grupo = new THREE.Group(), pose = new THREE.Group(); api.scene.add(grupo); grupo.add(pose); pose.add(M.raiz); M.raiz.scale.setScalar(esc);
    if (D.centro) M.raiz.position.y = -D.centro * esc;                                                             // los que vuelan giran sobre su cuerpo, no sobre los pies
    const texs = []; for (const [t, r] of c.texEn || []) texs.push([t, await capasTex(r)]);
    const ojos = D.ojos ? await brilla(M, D.ojos) : null, extra = []; for (const [r, f] of D.capas || []) extra.push([await brilla(M, r), f]);
    const enc = (c.enciende || []).map(q => { const L = []; for (const n of q.h) { const h = M.porN[n]; if (!h) throw new Error(c.mob + ': no hay hueso ' + n + ' (' + Object.keys(M.porN).join(' ') + ')'); h.g.traverse(o => o.isMesh && !q.solo || o === h.malla ? L.push(o) : 0); }
      return { q, m: L.filter(o => o.material === M.mat).map(o => { const e = new THREE.Mesh(o.geometry, new THREE.MeshBasicMaterial({ map: M.mat.map, color: q.color || '#ffd27a', transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, fog: false })); e.renderOrder = 7; o.parent.add(e); return e; }) }; });
    const A = D.kf ? (await json(AQUI + `geo_bedrock/${D.kf}.animation.json`)).animations : {};
    const clips = (c.anims || []).map(q => { const a = A['animation.' + q.a]; if (!a) throw new Error('no hay animación ' + q.a + ': ' + Object.keys(A).join(' ')); return { ...q, an: a, L: a.animation_length || 1e9, H: Object.entries(a.bones || {}).map(([n, b]) => [M.porN[n] || M.porN[normal(n)], b]).filter(x => x[0]) }; });
    const andar = D.camina && !c.sinAndar ? { an: A['animation.' + D.camina], H: Object.entries(A['animation.' + D.camina].bones).map(([n, b]) => [M.porN[n] || M.porN[normal(n)], b]).filter(x => x[0]) } : null;
    if (c.cabeza || D.cabeza) { const h = M.porN.head, k = c.cabeza || D.cabeza; h.esc0 = h.esc0.map(x => x * k); }
    for (const n of c.oculta || []) if (M.porN[n]) M.porN[n].g.visible = false;
    let carga_ = null; if (c.agarra && !c.lleva) c.lleva = 'grass_block'; if (c.lleva) { carga_ = await bloque(c.lleva); carga_.scale.setScalar(.5 * 16); carga_.position.set(0, 19.5, 8); carga_.rotation.set(20 * G, 45 * G, 0, 'YXZ'); M.raiz.add(carga_); }
    const t0 = c.t0 ?? 0, t1 = c.t1 ?? (api.E.a - (api.E.de || 0) + 1), S = ruta(c, w, t0 - .5, t1 + .5); if (c.id) rutas[c.id] = { S, w, c, t0, t1, grupo, M };
    // aleteo integrado: con `aleteo` por claves la fase no puede ser vel·t
    const fa = [0]; for (let i = 1; i < S.n; i++) fa.push(fa[i - 1] + 20 / FR * claves(c.aleteo, S.t0 + i / FR, 1)); const alF = t => { const x = clamp((t - S.t0) * FR, 0, S.n - 1.001), i = Math.floor(x); return fa[i] + (fa[i + 1] - fa[i]) * (x - i); };
    const sombra = D.vuela || c.acostado || c.sinSombra ? null : (() => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, opacity: .5 })); tex('misc/shadow.png').then(t => { m.material.map = t; m.material.needsUpdate = true; }); m.rotation.x = -PI / 2; m.renderOrder = 2;
      m.scale.setScalar(w.b * (c.sombraTam || ({ ravager: 2.6, warden: 1.8, iron_golem: 1.6, rabbit: .6, rabbit_baby: .35, parrot: .5, cat: .8 }[c.mob] || 1.1)) * (c.escala || 1) * (D.bebe ? .6 : 1)); grupo.add(m); return m; })();
    if (c.ancla) anclasDef[c.ancla] = () => grupo.visible ? (M.porN.head || M.H[0]).g.getWorldPosition(new THREE.Vector3()) : null;
    const st = {}, R = n => { if (!st[n]) { const h = M.porN[n]; if (!h) throw new Error(c.mob + ': no hay hueso ' + n + ' (' + Object.keys(M.porN).join(' ') + ')'); st[n] = { r: [h.rot0[0], -h.rot0[1], -h.rot0[2]], p: [h.pos0[0], -h.pos0[1], -h.pos0[2]], p0: h.pos0, s: [1, 1, 1], ve: true, h }; } return st[n]; };
    // agarra [[t, x, y, z, 'toma'|'suelta']]: en t el bloque de (x, y, z) sale volando a las manos (o de las manos a su sitio); fuera de eso no se ve
    const AG = c.agarra || [], agK = t => { let k = 0; for (const e of AG) { const u = suave(clamp((t - e[0] + .3) / .4)); k = e[4] === 'suelta' ? k * (1 - suave(clamp((t - e[0]) / .4))) : max(k, u); } return k; }, agB = t => { let b = 0; for (const e of AG) b = max(b, 1 - clamp(abs(t - e[0]) / .32)); return .1 + .25 * b; };
    const mundoP = new THREE.Vector3(), manoP = new THREE.Vector3(0, 19.5, 8), qMano = new THREE.Quaternion().setFromEuler(new THREE.Euler(20 * G, 45 * G, 0, 'YXZ'));
    const agPon = t => { const e = AG.filter(q => t >= q[0]).pop(); if (!e) { carga_.visible = false; return; } let k = suave(clamp((t - e[0]) / .38)); if (e[4] === 'suelta') { carga_.visible = k < 1; k = 1 - k; } else carga_.visible = true;
      grupo.updateMatrixWorld(true); mundoP.copy(w.p(e[1] + .5, e[2] + .5, e[3] + .5)); M.raiz.worldToLocal(mundoP); carga_.position.copy(mundoP).lerp(manoP, k); carga_.position.y += sin(k * PI) * 5; const q = grupo.quaternion.clone().invert(); carga_.quaternion.copy(q).slerp(qMano, k); carga_.scale.setScalar(16 / (c.escala || 1) + (8 - 16 / (c.escala || 1)) * k); };
    const semilla = (c.fase ?? ((c.x || 1) * 3.7 + (c.z || 1) * 1.3) % 9) * 20, q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), eu = new THREE.Euler();
    const raizJ = M.H[0].pos0[1];                                                                                  // y = 24 ya sumado en la raíz
    actualizables.push(t => {
      const vis = t >= t0 && t < t1 && claves(c.op, t, 1) > .01 && !(c.muere !== undefined && t > c.muere + 1); grupo.visible = vis; if (!vis) return;
      const [x, y, z, yaw, dist, vel, cab, gv] = S.en(t); for (const k in st) delete st[k];
      const am = c.paso ?? clamp(vel / 5, 0, 1) * (vel > .05 ? 1 : 0), am2 = c.paso !== undefined ? c.paso : min(1, am * 1.6) * (c.zancada ?? 1);
      const C = { t, c, ed: (t - t0) * 20 + semilla, ws: c.paso !== undefined ? t * 20 * c.paso : dist * 4 * (D.bebe ? 2 : 1) / (c.escala || 1), am: am2, lv: c.agarra ? agK(t) : c.lleva ? 1 : 0, baja: c.agarra ? agB(t) : 0, al: alF(t), amp: claves(c.ampl, t, 1), sal: 0, ladeo: 0, sube: 0 };
      if (c.mob.startsWith('rabbit')) { const s = c.salta || 1.1, f = (dist / s) % 1; C.sal = vel > .05 ? sin(f * PI) : 0; C.sube = C.sal * 6 * (c.escala || 1); }
      let kf = 0; const X = { q: { life_time: C.ed / 20, modified_distance_moved: dist * 4, modified_move_speed: am2, anim_time: 0 }, v: c.variables || {} };
      const pon = (Hs, tt, k) => { for (const [h, b] of Hs) { const e = R(h.n), r = canal(b.rotation, tt, X), p = canal(b.position, tt, X), s = canal(b.scale, tt, X); if (r) for (let i = 0; i < 3; i++) e.r[i] += r[i] * G * k; if (p) { e.p[0] += p[0] * k; e.p[1] -= p[1] * k; e.p[2] += p[2] * k; } if (s) for (let i = 0; i < 3; i++) e.s[i] *= 1 + (s[i] - 1) * k; } };
      for (const q of clips) { const a = q.t0 ?? 0, b = q.t1 ?? (q.bucle || q.an.loop === true ? 1e9 : a + q.L / (q.vel || 1) + (q.an.loop === 'hold_on_last_frame' || q.queda ? 1e9 : 0)); if (t < a || t > b) continue;
        let tt = (t - a) * (q.vel || 1) + (q.desde || 0); if (q.bucle || q.an.loop === true) tt %= q.L; else tt = min(tt, q.L); X.q.anim_time = tt; const fu = q.funde ?? .12, k = claves(q.peso, t, 1) * min(1, (t - a) / fu, (b - t) / fu); kf = max(kf, k); pon(q.H, tt, k); }
      C.kf = kf; if (andar && am2 > .02) pon(andar.H, (c.paso !== undefined ? t : dist / 1.5) * 1.125 % 1.125, min(1, am2 * 2) * (1 - kf)); MOV[D.mov](R, C);
      for (const h of M.H) { const e = st[h.n]; if (!e || e.h !== h) { h.g.rotation.set(h.rot0[0], h.rot0[1], h.rot0[2]); h.g.position.set(...h.pos0); h.g.scale.set(...h.esc0); continue; }
        h.g.rotation.set(e.r[0], -e.r[1], -e.r[2]); h.g.position.set(e.p[0], -e.p[1], -e.p[2]); h.g.scale.set(h.esc0[0] * e.s[0], h.esc0[1] * e.s[1], h.esc0[2] * e.s[2]); h.g.visible = e.ve && !(c.oculta || []).includes(h.n); }
      const tm = V(c, 'tiembla', t), ap = c.aparece !== undefined ? rebote((t - c.aparece) / .35) : 1, mu = c.muere !== undefined ? clamp((t - c.muere) / .75) : 0;
      grupo.position.copy(w.p(x, y + (C.sube || 0) / 16, z)); if (tm) { grupo.position.x += sin(t * 71) * .012 * tm * w.b; grupo.position.z += cos(t * 83) * .012 * tm * w.b; }
      grupo.scale.setScalar(max(ap, 1e-4)); eu.set(-cab * (c.cabeceo ?? 1), yaw + (tm ? cos(C.ed * 3.25) * 1.26 * G * tm : 0), clamp(-gv * (c.banco ?? .22), -.9, .9), 'YXZ'); grupo.quaternion.setFromEuler(eu);
      pose.rotation.set(0, 0, 0); pose.position.set(0, 0, 0); if (c.acostado) { pose.rotation.x = -PI / 2; pose.position.y = (c.colchon ?? .5625) * w.b + 2 * esc * (D.bebe ? .47 : 1); } if (C.ladeo) pose.rotation.z = C.ladeo; if (mu) pose.rotation.z = min(1, Math.sqrt(mu)) * PI / 2;
      let rojo = mu > 0 ? 1 : 0; for (const d of c.dano || []) if (t >= d && t < d + .5) rojo = 1; U.uRojo.value = rojo; U.uBlanco.value = clamp(V(c, 'blanco', t)); const op = V(c, 'ojos', t, 1);
      if (c.tinteRGB) U.uTinte.value.setRGB(...c.tinteRGB);                    // multiplicador lineal (> 1 aclara sin lavar lo oscuro: la boca sigue oscura)
      if (c.tinte) { if (typeof c.tinte === 'string') U.uTinte.value.set(c.tinte); else { let i = 0; while (i < c.tinte.length - 1 && c.tinte[i + 1][0] <= t) i++; U.uTinte.value.set(c.tinte[i][1]); if (i < c.tinte.length - 1) U.uTinte.value.lerp(new THREE.Color(c.tinte[i + 1][1]), clamp((t - c.tinte[i][0]) / (c.tinte[i + 1][0] - c.tinte[i][0]))); } }
      if (texs.length) { const q = texs.filter(q => t >= q[0]).pop(); if (q && M.mat.map !== q[1]) M.mat.map = q[1]; else if (!q && texs.base) M.mat.map = texs.base; if (!texs.base) texs.base = M.mat.map; }
      if (ojos) ojos.pon(op, V(c, 'ojosDia', t) > .5); for (const [b, f] of extra) b.pon(f(C.ed, c, t) * op); for (const e of enc) { const v = claves(e.q.op, t, 1); for (const m of e.m) { m.visible = v > .01; m.material.opacity = clamp(v); } }
      if (c.fantasma !== undefined) { const o = claves(c.fantasma, t, 1), tr = o < .995; if (M.mat.transparent !== tr) { M.mat.transparent = tr; M.mat.needsUpdate = true; } M.mat.opacity = o; if (c.macizo && !M.pre) { M.pre = 1; M.mat.side = THREE.FrontSide; M.mat.needsUpdate = true; const pm = new THREE.MeshBasicMaterial({ map: M.mat.map, alphaTest: .1, colorWrite: false, transparent: true }), L = []; M.raiz.traverse(q => { if (q.isMesh && q.material === M.mat) L.push(q); }); for (const q of L) { const k = new THREE.Mesh(q.geometry, pm); k.renderOrder = 4; k.frustumCulled = false; q.renderOrder = 5; q.add(k); } } }          // cuerpo translúcido (op solo prende y apaga)
      if (sombra) { sombra.position.y = .03 * w.b; sombra.material.opacity = .5 * ap * claves(c.fantasma, t, 1); }
      if (AG.length) agPon(t);
    });
    if (c.encara || c.mira) posCamara.push(t => {
      if (!grupo.visible) return; const cam = api.camera;
      if (c.encara) { const k = claves(c.encara, t, 0); if (k > .001) { const d = cam.position.clone().sub(grupo.position); eu.set(-atan2(d.y, hypot(d.x, d.z)) * (c.encaraY ?? 1), atan2(d.x, d.z), 0, 'YXZ'); q1.setFromEuler(eu); grupo.quaternion.slerp(q1, suave(k)); } }
      for (const m of [].concat(c.mira || [])) { if (t < m.t0 || t > (m.t1 ?? 1e9) || !M.porN.head) continue; const h = M.porN.head, o = h.g.getWorldPosition(new THREE.Vector3()), q = m.a === 'camara' || !m.a ? cam.position.clone() : typeof m.a === 'string' ? rutas[m.a].grupo.position.clone() : w.p(...m.a);
        const d = q.sub(o); h.g.parent.getWorldQuaternion(q0); d.applyQuaternion(q0.invert()); const k = suave((t - m.t0) / .35) * (1 - suave((t - (m.t1 ?? 1e9) + .35) / .35)), mx = m.max ?? 1.25;
        h.g.rotation.set(h.g.rotation.x * (1 - k) - clamp(atan2(d.y, hypot(d.x, d.z)), -(m.maxV ?? 1.1), m.maxV ?? 1.1) * k, h.g.rotation.y * (1 - k) + clamp(atan2(d.x, d.z), -mx, mx) * k, h.g.rotation.z * (1 - k)); } });
  }
  async function bloque(n) {                                              // cubo con las texturas del juego (el que lleva el enderman): lado, arriba, abajo
    const T = n === 'grass_block' ? ['grass_block_side', 'grass_block_top', 'dirt'] : [n, n, n], m = []; for (const [i, k] of [0, 0, 1, 2, 0, 0].entries()) m.push(new THREE.MeshLambertMaterial({ map: await tex('block/' + T[k] + '.png'), color: n === 'grass_block' && k === 1 ? '#7fb238' : '#ffffff' }));
    const q = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), m); q.castShadow = q.receiveShadow = true; q.frustumCulled = false; return q;
  }

  // cama_mc ------------------------------------------------------------------------------------------------------ BedRenderer de Java: cabecera en `en`, pies un bloque hacia `mira` contraria
  async function capaCama(c) {
    const w = await mundo(c), J = await json(AQUI + 'modelos/mobs.json'), t = await tex(`entity/bed/${c.color || 'red'}.png`), g = new THREE.Group(), mat = new THREE.MeshLambertMaterial({ map: t, alphaTest: .1, side: THREE.DoubleSide });
    const F = { sur: 0, oeste: 90, norte: 180, este: 270 }[c.mira || 'norte'], d = { sur: [0, 1], oeste: [-1, 0], norte: [0, -1], este: [1, 0] }[c.mira || 'norte'];
    for (const [n, k] of [['bed_head', 0], ['bed_foot', -1]]) { const m4 = new THREE.Matrix4().makeTranslation(d[0] * k, 9 / 16, d[1] * k).multiply(new THREE.Matrix4().makeRotationX(PI / 2)).multiply(new THREE.Matrix4().makeTranslation(.5, .5, .5)).multiply(new THREE.Matrix4().makeRotationZ((180 + F) * G)).multiply(new THREE.Matrix4().makeTranslation(-.5, -.5, -.5)).multiply(new THREE.Matrix4().makeScale(1 / 16, 1 / 16, 1 / 16));
      const pie = new THREE.Group(); pie.matrixAutoUpdate = false; pie.matrix.copy(m4); g.add(pie);
      for (const h of J[n].huesos) { if (!h.q.length) continue; const pos = [], uv = [], idx = []; h.q.forEach((q, j) => { for (const v of q) { pos.push(...v.slice(0, 3)); uv.push(v[3], 1 - v[4]); } idx.push(j * 4, j * 4 + 1, j * 4 + 2, j * 4, j * 4 + 2, j * 4 + 3); });
        const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); o.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); o.setIndex(idx); o.computeVertexNormals();
        const q = new THREE.Mesh(o, mat); q.rotation.set(h.rot[0], h.rot[1], h.rot[2], 'ZYX'); q.position.set(...h.pos); q.castShadow = q.receiveShadow = true; pie.add(q); } }
    g.scale.setScalar(w.b); api.scene.add(g); actualizables.push(t => { g.visible = t >= (c.t0 ?? -1) && t < (c.t1 ?? 1e9); const s = V(c, 'tiembla', t); g.position.copy(w.p(c.en[0] + sin(t * 67) * .012 * s, c.en[1], c.en[2])); });
  }

  // luna_mc -------------------------------------------------------------------------------------------------- la luna llena cuadrada del juego: va con la cámara, como el cielo
  async function capaLuna(c) {
    const hoja = (await tex('environment/moon_phases.png')).image, lc = document.createElement('canvas'); lc.width = lc.height = 8; lc.getContext('2d').drawImage(hoja, 12, 12, 8, 8, 0, 0, 8, 8); { const g = lc.getContext('2d'), I = g.getImageData(0, 0, 8, 8), q = I.data; for (let i = 0; i < 256; i += 4) { q[i] = min(255, 58 + q[i] * .86); q[i + 1] = min(255, 74 + q[i + 1] * .86); q[i + 2] = min(255, 128 + q[i + 2] * .86); q[i + 3] = 255; } g.putImageData(I, 0, 0); }   // la luna llena son 8x8 px en (12,12); lo de alrededor es resplandor: opaca, tapa las estrellas
    const m = new THREE.MeshBasicMaterial({ map: texDe(lc), transparent: true, depthWrite: false, fog: false }), pl = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), m);
    const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d'), gr = g.createRadialGradient(64, 64, 8, 64, 64, 64); for (let i = 0; i <= 10; i++) gr.addColorStop(i / 10, `rgba(130,160,245,${(.42 * Math.pow(1 - i / 10, 2.4)).toFixed(4)})`); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
    const ha = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(cv), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); pl.renderOrder = -85; ha.renderOrder = -96; pl.frustumCulled = ha.frustumCulled = false; api.scene.add(pl, ha);
    const d = new THREE.Vector3(...c.dir).normalize();
    posCamara.push(t => { const o = claves(c.op, t, 1), k = claves(c.tam, t, 150); for (const [q, s, p] of [[pl, 1, o], [ha, 3.2, o * .9]]) { q.visible = o > .01; q.position.copy(api.camera.position).addScaledVector(d, 700); q.quaternion.setFromRotationMatrix(new THREE.Matrix4().lookAt(new THREE.Vector3(), d, new THREE.Vector3(0, 1, 0))); q.scale.setScalar(k * s * (q === pl ? .6 : 1)); q.material.opacity = p; } });
  }

  // anillos_voz ---------------------------------------------------------------------------------- cada anillo es una onda de voz: cubos en círculo cuya altura es la forma de onda
  // origen [x,y,z] · items [{t, dur, a: [x,y,z] destino, r: [r0, r1], c: ['#nace', '#acaba'], ruido: [n0, n1], ecos}] · n cubos · tam
  async function capaAnillos(c) {
    const w = await mundo(c), N = c.n || 48, geo = new THREE.BoxGeometry(1, 1, 1), it = c.items, R0 = rnd(c.semilla || 7), T = [], tot = it.reduce((s, q) => s + 1 + (q.ecos || 0), 0) * N;
    const mat = new THREE.MeshBasicMaterial({ transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }), im = new THREE.InstancedMesh(geo, mat, tot); im.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(tot * 3), 3); im.frustumCulled = false; im.renderOrder = 7; api.scene.add(im);
    const z_ = new THREE.InstancedMesh(geo, new THREE.MeshBasicMaterial({ colorWrite: false }), tot); z_.instanceMatrix = im.instanceMatrix; z_.frustumCulled = false; z_.renderOrder = 8; z_.material.transparent = true; api.scene.add(z_);   // solo profundidad: sin ella la bruma del posproceso usa la de la nube de detrás y «recorta» el anillo
    const ru = Array.from({ length: 256 }, () => R0()), H = (i, k) => ru[((i * 7 + k * 31) % 256 + 256) % 256], m4 = new THREE.Matrix4(), v = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3(), ca = new THREE.Color(), cb = new THREE.Color(), eu = new THREE.Euler();
    actualizables.push(t => { let k = 0;
      it.forEach((o, j) => { for (let e = 0; e <= (o.ecos || 0); e++) { const p = (t - o.t - e * (o.eco || .13)) / o.dur, viva = p > 0 && p < 1, s1 = suave(p), O = o.de || c.origen, cx = O[0] + (o.a[0] - O[0]) * s1, cy = O[1] + (o.a[1] - O[1]) * (o.sube ? Math.pow(clamp(p), o.sube) : s1), cz = O[2] + (o.a[2] - O[2]) * s1;
          const cierra = o.cierra === false ? 1 : 1 - suave((p - .8) / .2), r = (o.r[0] + (o.r[1] - o.r[0]) * (1 - Math.pow(1 - clamp(p), 2.2))) * (.08 + .92 * cierra), rz = claves(o.ruido ? [[0, o.ruido[0]], [1, o.ruido[1]]] : 0, p, 0), op = clamp(p / (c.entra || .06)) * clamp((1 - p) / .08) * (e ? .42 / e : 1);
          ca.set(o.c[0]).lerp(cb.set(o.c[1]), suave(p)); eu.set(sin(j * 2.1 + t * .7) * .35 * rz, 0, cos(j * 1.7 + t * .6) * .35 * rz); q.setFromEuler(eu);
          for (let i = 0; i < N; i++, k++) { if (!viva) { m4.makeScale(0, 0, 0); im.setMatrixAt(k, m4); continue; } const a = i / N * 2 * PI, tr = Math.floor(t * 14), on = .25 + .75 * abs(sin(a * 5 + t * 9 + j)) * (1 - rz * .5) + rz * 1.6 * H(i, tr + j * 5), rr = r * (1 + rz * .22 * (H(i + 9, tr + j) - .5)), tm = (c.tam || .11) * (1 + r * .12);
            v.set(cos(a) * rr, rz * .5 * (H(i + 3, tr) - .5), sin(a) * rr).applyQuaternion(q); m4.compose(w.p(cx + v.x, cy + v.y, cz + v.z), q, s.set(tm * w.b, tm * on * 3.2 * w.b, tm * w.b)); im.setMatrixAt(k, m4); im.setColorAt(k, cb.copy(ca).multiplyScalar(op)); } } });
      im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; });
  }

  // estela_mob ------------------------------------------------------------------------------------------------ motas cuadradas que quedan flotando por donde pasaron las puntas de las alas
  async function capaEstela(c) {
    const Q = () => rutas[c.de], n = c.n || 420, R0 = rnd(c.semilla || 3), D = Array.from({ length: n }, () => [R0(), R0() < .5 ? -1 : 1, R0(), R0(), R0(), R0()]), g = new THREE.BufferGeometry(), P = new Float32Array(n * 3), K = new Float32Array(n * 3);
    g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('color', new THREE.BufferAttribute(K, 3)); const w = await mundo(c), m = new THREE.PointsMaterial({ size: (c.tam || .16) * w.b, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }), pts = new THREE.Points(g, m); pts.frustumCulled = false; pts.renderOrder = 6; api.scene.add(pts);
    const col = new THREE.Color(c.color || '#7f8fc8'), vida = c.vida || 1.8, a = c.t0, b = c.t1; const env = (c.envergadura || 1.3);
    actualizables.push(t => { pts.visible = t >= a && t < b + vida; if (!pts.visible) return; const S = Q().S; for (let i = 0; i < n; i++) { const [u, l, r1, r2, r3, r4] = D[i], tb = a + (b - a) * u, e = (t - tb) / (vida * (.6 + .8 * r4)); if (e < 0 || e > 1) { P[i * 3 + 1] = -1e4; continue; }
        const s = S.en(tb), dx = cos(s[3]) * l * env * (.75 + .3 * r1), dz = -sin(s[3]) * l * env * (.75 + .3 * r1), v = w.p(s[0] + dx + (r2 - .5) * .5 * (1 + e), s[1] + (r3 - .5) * .35 - e * .35, s[2] + dz + (r1 - .5) * .5 * (1 + e)); P.set([v.x, v.y, v.z], i * 3); const k = (1 - e) * clamp(e * 12) * (.5 + .5 * r3) * claves(c.op, t, 1); K.set([col.r * k, col.g * k, col.b * k], i * 3); }
      g.attributes.position.needsUpdate = g.attributes.color.needsUpdate = true; });
  }

  // portal_mc ------------------------------------------------------------------------------------------------ las motas moradas del enderman (PortalParticle de Java): nacen lejos y se le pegan; estallan cuando aparece o se teletransporta
  async function capaPortal(c) {
    const n = c.n || 34, tot = c.de.length * (n + 40), R0 = rnd(c.semilla || 17), D = Array.from({ length: tot }, () => [R0(), R0(), R0(), R0(), R0(), R0(), R0()]), g = new THREE.BufferGeometry(), P = new Float32Array(tot * 3), K = new Float32Array(tot * 3), w = await mundo(c), fin = api.E.a - (api.E.de || 0);
    g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('color', new THREE.BufferAttribute(K, 3)); const pts = new THREE.Points(g, new THREE.PointsMaterial({ size: (c.tam || .11) * w.b, vertexColors: true, fog: false })); pts.frustumCulled = false; api.scene.add(pts);
    actualizables.push(t => { let i = 0; c.de.forEach(id => { const Q = rutas[id]; for (let j = 0; j < n + 40; j++, i++) { const [a, b, d, e, f, h, k] = D[i], vida = 1.4 + .9 * k; let tb, x, y, z, fu = 1;
          if (j < n) { const u = (t / vida + a) % 1; tb = t - u * vida; x = b; y = d; z = e; } else { tb = j % 2 ? Q.t0 : Q.t1; if (tb <= .02 || tb >= fin) tb = -99; x = b; y = d; z = e; fu = 1.5; }
          const u = (t - tb) / vida; if (u < 0 || u > 1 || (j < n && (tb < Q.t0 || tb > Q.t1))) { P[i * 3 + 1] = -1e4; continue; }
          const q = Q.S.en(tb), ff = 1 - (-u + u * u * 2), o = w.p(q[0] + (x - .5) * .6 + (f - .5) * 2 * ff * fu, q[1] + y * 2.9 * (Q.c.escala || 1) - .25 - h * ff + (1 - u), q[2] + (z - .5) * .6 + (k - .5) * 2 * ff * fu); P.set([o.x, o.y, o.z], i * 3); const br = (.45 + .55 * h) * clamp((1 - u) * 6) * clamp(u * 8); K.set([.62 * br, .16 * br, .95 * br], i * 3); } });
      g.attributes.position.needsUpdate = g.attributes.color.needsUpdate = true; });
  }

  // astros_mc ------------------------------------------------------------------------------------------------ sol y luna del juego girando (días que pasan): `ang` claves en grados (0 = sale el sol, 90 = mediodía, 180 = se pone); mueve también E.sol, así que las sombras barren
  async function capaAstros(c) {
    const h = (await tex('environment/moon_phases.png')).image, lc = document.createElement('canvas'); lc.width = lc.height = 8; lc.getContext('2d').drawImage(h, 12, 12, 8, 8, 0, 0, 8, 8);
    const mk = (m, a) => { const p = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: m, transparent: true, depthWrite: false, fog: false, ...(a ? { blending: THREE.AdditiveBlending } : {}) })); p.renderOrder = -94; p.frustumCulled = false; api.scene.add(p); return p; };
    const S = mk(await tex('environment/sun.png'), 1), L = mk(texDe(lc)); const E = api.E; const d = new THREE.Vector3();
    actualizables.push(t => { const a = claves(c.ang, t, 60) * G, s = sin(a) >= 0 ? 1 : -1; E.sol = [cos(a) * 45 * s, 34 + 40 * abs(sin(a)), c.frente ?? 60]; });
    posCamara.push(t => { const a = claves(c.ang, t, 60) * G; api.sol.intensity *= clamp(abs(sin(a)) * 3.5 + .25, 0, 1);
      for (const [p, q, tm] of [[S, a, c.tamSol || 210], [L, a + PI, c.tamLuna || 90]]) { d.set(cos(q) * (c.ancho ?? .75), sin(q) * (c.alto ?? .42), -1).normalize(); p.visible = sin(q) > -.25; p.position.copy(api.camera.position).addScaledVector(d, 700); p.lookAt(api.camera.position); p.scale.setScalar(tm); } });
  }

  // bloque_mano ---------------------------------------------------------------------------------------------- bloque en la mano derecha de un mob de dos pies (`sigue` = su id)
  async function capaMano(c) {
    const q = await bloque(c.bloque || 'dirt'), h = rutas[c.sigue].M.porN.right_arm.g; q.scale.setScalar(5.2); q.position.set(-1, -11.5, 3.2); q.rotation.set(.2, 45 * G, 0); h.add(q); actualizables.push(t => { q.visible = claves(c.k, t, 1) > .5; });
  }

  // lamparas_mc ---------------------------------------------------------------------------------------------- lámparas de redstone ENCENDIDAS encima de las apagadas del mundo: items [{en: [x,y,z] (bloque), on, off}] + halo
  async function capaLamparas(c) {
    const w = await mundo(c), g = new THREE.BoxGeometry(1.012, 1.012, 1.012), mp = await tex('block/redstone_lamp_on.png'), hc = document.createElement('canvas'); hc.width = hc.height = 64; const x = hc.getContext('2d'), gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); for (let i = 0; i <= 12; i++) gr.addColorStop(i / 12, `rgba(255,196,110,${(.3 * Math.pow(1 - i / 12, 2.6)).toFixed(4)})`); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); const ht = new THREE.CanvasTexture(hc);
    const L = c.items.map(q => { const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: mp })), h = new THREE.Sprite(new THREE.SpriteMaterial({ map: ht, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, depthTest: false, fog: false })); const p = w.p(q.en[0] + .5, q.en[1] + .5, q.en[2] + .5); m.position.copy(p); h.position.copy(p);  m.scale.setScalar(w.b); h.scale.setScalar((c.halo || 3.6) * w.b); h.renderOrder = 5; api.scene.add(m, h); return { q, m, h }; });
    actualizables.push(t => { for (const { q, m, h } of L) { const on = t >= (q.on ?? -1) && t < (q.off ?? 1e9) || (t > q.off + .07 && t < q.off + .14); m.visible = h.visible = on; } });
  }

  // fuego_mc ------------------------------------------------------------------------------------------------- llamas del juego (fire_0/1, 32 cuadros) en cruz sobre bloques: items [{en: [x,y,z] (bloque del fuego), t0, t1, alto}] + humo
  async function capaFuego(c) {
    const w = await mundo(c), T = [await tex('block/fire_0.png'), await tex('block/fire_1.png')]; for (const q of T) { q.repeat.set(1, 1 / 32); q.wrapT = THREE.RepeatWrapping; }
    const M = T.map(q => new THREE.MeshBasicMaterial({ map: q, transparent: true, alphaTest: .15, side: THREE.DoubleSide })), g = new THREE.PlaneGeometry(1, 1.35), L = [];
    for (const [i, q] of c.items.entries()) for (const [dx, dz, ry] of [[0, .46, 0], [0, -.46, 0], [.46, 0, 90], [-.46, 0, 90], [0, 0, 45], [0, 0, -45]]) { const m = new THREE.Mesh(g, M[(i + (ry ? 1 : 0)) % 2]); m.scale.setScalar(w.b); m.scale.y *= q.alto || 1; m.position.copy(w.p(q.en[0] + .5 + dx, q.en[1] + .675 * (q.alto || 1), q.en[2] + .5 + dz)); m.rotation.y = ry * G; api.scene.add(m); L.push([m, q]); }
    actualizables.push(t => { for (const [i, q] of T.entries()) q.offset.y = 1 - (Math.floor(t * 20 + i * 11) % 32 + 1) / 32; for (const [m, q] of L) m.visible = t >= (q.t0 ?? -1) && t < (q.t1 ?? 1e9); });
  }

  // motas_mc ------------------------------------------------------------------------------------------------- partículas del juego por cuadros (particle/<tex>_N.png): em [{en, t0, t1 (o igual = estallido), n, tex, cuadros, alreves, vida, vel: [x,y,z] bloques/s, caos, area: [x,y,z], tam, color, op, frena, suma}]
  async function capaMotas(c) {
    const w = await mundo(c), R0 = rnd(c.semilla || 23), L = [];
    for (const q of c.em) { const T = []; for (let i = 0; i < (q.cuadros || 1); i++) T.push(await tex('particle/' + q.tex + (q.cuadros ? '_' + i : '') + '.png')); if (q.alreves) T.reverse();
      const mats = T.map(m => new THREE.SpriteMaterial({ map: m, color: q.color || '#ffffff', transparent: true, depthWrite: false, fog: !q.suma, blending: q.suma ? THREE.AdditiveBlending : THREE.NormalBlending }));
      for (let i = 0; i < q.n; i++) { const s = new THREE.Sprite(mats[0].clone()); s.visible = false; api.scene.add(s); L.push({ q, s, T, D: Array.from({ length: 9 }, () => R0()), i }); } }
    actualizables.push(t => { for (const { q, s, T, D, i } of L) { const vida = q.vida * (.7 + .6 * D[0]), bucle = q.t1 > q.t0; let tb = q.t0; if (bucle) { const u = D[1] * vida; if (t < q.t0 + u) { s.visible = false; continue; } tb = q.t0 + u + Math.floor((t - q.t0 - u) / vida) * vida; if (tb > q.t1) { s.visible = false; continue; } }
        const e = t - tb, u = e / vida; if (e < 0 || u >= 1) { s.visible = false; continue; } s.visible = true; const f = q.frena ? (1 - Math.exp(-e * q.frena)) / q.frena : e, a = q.area || [.2, .2, .2], v = q.vel || [0, 1, 0], k = q.caos ?? .4;
        s.position.copy(w.p(q.en[0] + (D[2] - .5) * 2 * a[0] + (v[0] + (D[5] - .5) * 2 * k) * f, q.en[1] + (D[3] - .5) * 2 * a[1] + (v[1] + (D[6] - .5) * k) * f, q.en[2] + (D[4] - .5) * 2 * a[2] + (v[2] + (D[7] - .5) * 2 * k) * f));
        s.material.map = T[min(T.length - 1, Math.floor(u * T.length))]; s.material.opacity = (q.op ?? 1) * clamp((1 - u) * 4) * clamp(u * 10); s.scale.setScalar(w.b * (q.tam || .3) * (.7 + .6 * D[8]) * (1 + (q.crece || 0) * u)); } });
  }

  // item_mano ------------------------------------------------------------------------------------------------ objeto del juego (item/*.png) con grosor, píxel por píxel, en la mano de un mob: sigue, hueso, tex, pos, rot (grados), tam
  async function capaItem(c) {                                                                                       // t1: se lo comió (desaparece); muerde [[t, trozos]]: le va faltando el borde
    const im = (await tex('item/' + c.tex + '.png')).image, k = document.createElement('canvas'); k.width = k.height = 16; const x = k.getContext('2d'); x.drawImage(im, 0, 0, 16, 16, 0, 0, 16, 16); const I = x.getImageData(0, 0, 16, 16).data, P = []; for (let i = 0; i < 256; i++) if (I[i * 4 + 3] > 60) P.push(i);
    const m = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial(), P.length), m4 = new THREE.Matrix4(), co = new THREE.Color(); P.forEach((i, j) => { m.setMatrixAt(j, m4.makeTranslation(i % 16 - 7.5, 7.5 - (i >> 4), 0)); m.setColorAt(j, co.setRGB(I[i * 4] / 255, I[i * 4 + 1] / 255, I[i * 4 + 2] / 255, THREE.SRGBColorSpace)); });
    m.frustumCulled = false; m.castShadow = true; for (const id of [].concat(c.sigue)) { const g = m.clone(), h = rutas[id].M.porN[c.hueso || 'right_arm'].g; g.instanceColor = m.instanceColor; g.position.set(...(c.pos || [-1, 10, 4])); g.rotation.set(...(c.rot || [0, 90, 0]).map(q => q * G), 'YXZ'); g.scale.setScalar(c.tam || .8); h.add(g); if (c.t1 !== undefined || c.muerde) actualizables.push(t => { g.visible = t < (c.t1 ?? 1e9); const n = c.muerde ? (c.muerde.filter(q => t >= q[0]).pop() || [0, 0])[1] : 0; if (g.__n !== n) { g.__n = n; P.forEach((i, j) => { const x_ = i % 16 - 7.5, y_ = 7.5 - (i >> 4), fu = n && hypot(x_ - (c.lado || 6), y_ - 1) < n; m4.makeTranslation(x_, y_, 0); if (fu) m4.scale(new THREE.Vector3(0, 0, 0)); g.setMatrixAt(j, m4); }); g.instanceMatrix.needsUpdate = true; } }); }
  }

  // apagon_mc ------------------------------------------------------------------------------------------------ baja sol y cielo a la vez: k claves (1 = normal), sol/cielo claves aparte
  async function capaApagon(c) { posCamara.push(t => { const k = claves(c.k, t, 1); api.sol.intensity *= k * claves(c.sol, t, 1); api.cielo.intensity *= k * claves(c.cielo, t, 1); }); }

  // agua_mc -------------------------------------------------------------------------------------------------- estar BAJO el agua: con la cámara debajo de `sup` (y del bloque de agua de arriba) todo se tiñe y se pierde a lo lejos; techo de agua visto desde abajo
  // sup · color / hondo (claros y oscuros) · k claves (1 = luz, 0 = todo a oscuras) · bruma
  async function capaAgua(c) {
    const w = await mundo(c), y = (c.sup + .9) * w.b, tx = await tex('block/water_still.png'); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; const im = tx.image, cv = document.createElement('canvas'); cv.width = cv.height = 16; cv.getContext('2d').drawImage(im, 0, 0, 16, 16, 0, 0, 16, 16); const te = texDe(cv); te.wrapS = te.wrapT = THREE.RepeatWrapping; te.repeat.set(200, 200);
    const te_ = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshBasicMaterial({ map: te, color: '#3f8fe0', side: THREE.DoubleSide, transparent: true, opacity: .93, fog: true })); te_.rotation.x = PI / 2; te_.position.copy(w.p(64, c.sup + .88, 64)); te_.scale.setScalar(w.b); te_.renderOrder = -70; te_.frustumCulled = false; api.scene.add(te_);
    const q = new THREE.Mesh(new THREE.PlaneGeometry(4, 4), new THREE.MeshBasicMaterial({ color: c.color || '#1f7fb4', transparent: true, depthTest: false, depthWrite: false, fog: false })); q.frustumCulled = false; q.renderOrder = 60; api.scene.add(q); const A = new THREE.Color(c.color || '#2a86b8'), H = new THREE.Color(c.hondo || '#04121f'), m = new THREE.Color(), d = new THREE.Vector3();
    posCamara.push(t => { const cam = api.camera, dentro = cam.position.y < y; te_.visible = q.visible = dentro; if (!dentro) return; const k = claves(c.k, t, 1); m.copy(H).lerp(A, k); const AM = api.E.ambientacion; AM.brumaColor = '#' + m.getHexString(); AM.bruma = (c.bruma ?? .5) * clamp(api.distFoco / 16, .25, 1); if (api.scene.fog) { api.scene.fog.color.copy(m); api.scene.fog.density = c.densidad ?? .014; }
      q.material.color.copy(m); q.material.opacity = (c.tinte ?? .2); te_.material.color.set('#4a9bec').multiplyScalar(.12 + .88 * k); cam.getWorldDirection(d); q.position.copy(cam.position).addScaledVector(d, max(cam.near * 1.5, .05)); q.quaternion.copy(cam.quaternion); });
  }

  // banco_mc ------------------------------------------------------------------------------------------------- cardumen CONTABLE: una cuadrícula cols x filas de ajolotes de verdad (instancias por hueso) que copian la pose de los mobs `de` (plantillas fuera de cuadro)
  // cols, filas, x0, dx, z0, dz, y0, sube (y por fila) · huecos [[col, fila]] · nace {t, dur, de: [x, z]} · apaga {t, dur, de} (los de más lejos primero) · vuelve {t, dur, de, k} · brillo claves · tex [rutas]
  async function capaBanco(c) {
    const w = await mundo(c), P0 = c.de.map(id => rutas[id]), R0 = rnd(c.semilla || 5), N = c.cols * c.filas, hue = new Set((c.huecos || []).map(q => q.join())), I = [];
    for (let f = 0; f < c.filas; f++) for (let k = 0; k < c.cols; k++) { const a = [R0(), R0(), R0(), R0()]; if (hue.has(k + ',' + f)) continue; const x = c.x0 + k * c.dx, z = c.z0 + f * c.dz; I.push({ x, z, y: c.y0 + c.sube * (c.filas - 1 - f), v: Math.floor(a[0] * c.tex.length), p: Math.floor(a[1] * P0.length), f: a[2] * 6.28, g: a[3] }); }
    window._banco = I.length; const dist = (q, o) => hypot(q.x - o[0], q.z - o[1]), dm = o => max(...I.map(q => dist(q, o))); const hora = (e, inv) => { if (!e) return null; const M = dm(e.de); return I.map(q => { const u = dist(q, e.de) / M; return e.t + e.dur * (inv ? Math.floor((1 - u) * (e.bandas || 9)) / (e.bandas || 9) : u) + (inv ? .1 : .16) * q.g; }); };
    const tn = hora(c.nace), ta = hora(c.apaga, 1), tv = hora(c.vuelve), H0 = P0[0].M.H.filter(h => h.malla), L = [], UU = { uBr: { value: 0 } };
    for (let v = 0; v < c.tex.length; v++) { const de = I.map((q, i) => i).filter(i => I[i].v === v), mat = new THREE.MeshLambertMaterial({ map: await tex(c.tex[v]), alphaTest: .1, side: THREE.DoubleSide }); mat.onBeforeCompile = sh => { Object.assign(sh.uniforms, UU); sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uBr;').replace('#include <opaque_fragment>', 'outgoingLight += diffuseColor.rgb * uBr;\n#include <opaque_fragment>'); }; mat.customProgramCacheKey = () => 'bancomc';
      H0.forEach((h, j) => { const im = new THREE.InstancedMesh(h.malla.geometry, mat, de.length); im.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(de.length * 3), 3); im.frustumCulled = false; im.castShadow = false; im.receiveShadow = true; api.scene.add(im); L.push({ im, de, j }); }); }
    const rel = P0.map(() => H0.map(() => new THREE.Matrix4())), inv = new THREE.Matrix4(), B = I.map(() => new THREE.Matrix4()), O = new THREE.Vector3(), qe = new THREE.Quaternion(), eu = new THREE.Euler(), sc = new THREE.Vector3(), m4 = new THREE.Matrix4(), col = new THREE.Color();
    actualizables.push(t => { UU.uBr.value = claves(c.brillo, t, 0); P0.forEach((q, a) => { q.grupo.updateMatrixWorld(true); inv.copy(q.grupo.matrixWorld).invert(); q.M.H.filter(h => h.malla).forEach((h, j) => rel[a][j].multiplyMatrices(inv, h.malla.matrixWorld)); });
      const K = I.map((q, i) => { let s = tn ? rebote((t - tn[i]) / .35) * (t > tn[i] ? 1 : 0) : 1, k = 1; if (ta && t > ta[i]) { const u = clamp((t - ta[i]) / .3); k = 1 - u; s *= 1 - .999 * suave((t - ta[i] - .15) / .3); } if (tv && t > tv[i]) { const u = suave((t - tv[i]) / .4); k = (c.vuelve.k ?? 1) * u; s = u; }
        O.copy(w.p(q.x + .05 * sin(t * .9 + q.f), q.y + .09 * sin(t * 1.3 + q.f * 2), q.z + .05 * cos(t * .7 + q.f))); eu.set(0, (.16 * sin(t * .8 + q.f)), 0); B[i].compose(O, qe.setFromEuler(eu), sc.setScalar(max(s, 1e-4))); return k; });
      for (const { im, de, j } of L) { de.forEach((i, n) => { im.setMatrixAt(n, m4.multiplyMatrices(B[i], rel[I[i].p][j])); im.setColorAt(n, col.setScalar(K[i])); }); im.instanceMatrix.needsUpdate = im.instanceColor.needsUpdate = true; } });
  }

  // luz_mc ----------------------------------------------------------------------------------------------------- luz de punto: en, color, k (claves), radio en bloques, titila 0-1
  async function capaLuz(c) {
    const w = await mundo(c), l = new THREE.PointLight(c.color || '#ffb35c', 1, (c.radio || 14) * w.b, c.decae ?? 1); api.scene.add(l);
    actualizables.push(t => { const q = c.sigue && rutas[c.sigue] ? rutas[c.sigue].grupo.position : w.p(...c.en); l.position.copy(q); l.intensity = claves(c.k, t, 1) * w.b * (1 - (c.titila ?? .12) * (.5 + .5 * sin(t * 11 + (c.fase || 0)) * cos(t * 7.3))); });
  }

  // lagrimas_mc ------------------------------------------------------------------------------------------------ gotas azules que saltan de la cara y caen (t0-t1)
  async function capaLagrimas(c) {
    const w = await mundo(c), n = c.n || 26, an = c.ancho ?? .1, R0 = rnd(c.semilla || 5), mat = new THREE.MeshBasicMaterial({ color: c.color || '#7cc4ff', fog: false }), im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), mat, n); im.frustumCulled = false; api.scene.add(im); const D = Array.from({ length: n }, (_, i) => [i / n, (i % 2 ? 1 : -1), R0(), R0(), R0()]), m4 = new THREE.Matrix4();
    actualizables.push(t => { const op = claves(c.op, t, 1); if (c.sigue) rutas[c.sigue].grupo.updateMatrixWorld(true); D.forEach(([f, l, a, b, d], i) => { const per = .85, x = ((t / per + f) % 1), nace = t - x * per; if (nace < c.t0 || nace > c.t1 || op < .05) { m4.makeScale(0, 0, 0); im.setMatrixAt(i, m4); return; } const T = x * per; let v; if (c.sigue) { v = rutas[c.sigue].M.porN[c.hueso || 'head'].g.localToWorld(new THREE.Vector3(l * (c.ojo?.[0] ?? 2.2), c.ojo?.[1] ?? 3.6, c.ojo?.[2] ?? 4.25)); v.x += l * (.03 + .1 * a) * T * w.b; v.y += (.1 * b * T - 2.2 * T * T) * (c.cae || 1) * w.b; v.z += (.05 + .22 * d) * T * w.b; }   // nace en el ojo de ESE mob, aunque mueva la cabeza
      else v = w.p(c.en[0] + l * (an + (.12 + .3 * a) * T), c.en[1] + (.25 + .5 * b) * T - 2.6 * T * T, c.en[2] + (.1 + .35 * d) * T); const s = (c.tam || .05) * w.b * (.7 + .6 * a); m4.makeScale(s, s * 1.3, s); m4.setPosition(v); im.setMatrixAt(i, m4); }); im.instanceMatrix.needsUpdate = true; });
  }
  // cielo_gris ------------------------------------------------------------------------------------------------ cielo tapado (tormenta) por encima del azul, el sol y las nubes de aire_mc: arriba, abajo, op
  async function capaCieloGris(c) {
    const g = new THREE.SphereGeometry(640, 24, 16), P = g.attributes.position, K = new Float32Array(P.count * 3), a = new THREE.Color(c.arriba || '#8d9499'), b = new THREE.Color(c.abajo || '#c3c6c2'), q = new THREE.Color();
    for (let i = 0; i < P.count; i++) { q.copy(b).lerp(a, suave(P.getY(i) / 640 * 1.7)); K.set([q.r, q.g, q.b], i * 3); } g.setAttribute('color', new THREE.BufferAttribute(K, 3));
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, transparent: true, depthWrite: false, fog: false })); m.renderOrder = -79; m.frustumCulled = false; api.scene.add(m);
    posCamara.push(t => { m.material.opacity = claves(c.op, t, 1); m.visible = m.material.opacity > .01; m.position.copy(api.camera.position); });
  }

  // aguacero_mc ------------------------------------------------------------------------------------------------- la lluvia del juego (environment/rain.png en láminas): x0, x1, z0, z1, y0, alto, n láminas, op, color
  async function capaLluvia(c) {
    const w = await mundo(c), R0 = rnd(c.semilla || 41), T = (await tex('environment/rain.png')).clone(); T.wrapS = T.wrapT = THREE.RepeatWrapping; T.needsUpdate = true; const V_ = [], U = [], I = [], al = c.alto || 14;
    for (let i = 0; i < (c.n || 150); i++) { const x = c.x0 + R0() * (c.x1 - c.x0), z = c.z0 + R0() * (c.z1 - c.z0), a = (R0() - .5) * 1.2, u = Math.floor(R0() * 4) / 4, v = R0(), k = V_.length / 3, dx = cos(a) * .5, dz = sin(a) * .5, y0 = w.alto(x, z); if (y0 > c.y0 + .5) continue;
      for (const [l, h] of [[-1, 0], [1, 0], [1, 1], [-1, 1]]) { const p = w.p(x + dx * l, c.y0 + h * al, z + dz * l); V_.push(p.x, p.y, p.z); U.push(u + (l > 0 ? .25 : 0), v + h * al / 16); } I.push(k, k + 1, k + 2, k, k + 2, k + 3); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(V_, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: T, transparent: true, depthWrite: false, side: THREE.DoubleSide, color: c.color || '#dfe8ee', fog: true })); m.frustumCulled = false; m.renderOrder = 5; api.scene.add(m);
    actualizables.push(t => { T.offset.y = t * (c.vel || 1.1) % 1; m.material.opacity = claves(c.op, t, .5); m.visible = m.material.opacity > .01; });
  }

  // parpado_mc ------------------------------------------------------------------------------------------------ el espectador parpadea: dos párpados que cierran y abren. t [segundos en que está cerrado], cierra (s totales)
  async function capaParpado(c) {
    const mk = () => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#050404', depthTest: true, depthFunc: THREE.AlwaysDepth, depthWrite: true, transparent: true, fog: false, toneMapped: false })); m.renderOrder = 999; m.frustumCulled = false; api.scene.add(m); return m; }, A = mk(), B = mk(), d = c.cierra || .2, v = new THREE.Vector3();
    posCamara.push(t => { let k = 0; for (const x of c.t) k = max(k, clamp((d / 2 + .034 - abs(t - x)) / (d / 2 - .02))); const cam = api.camera, D = cam.near * 1.6, h = 2 * D * Math.tan(cam.fov * G / 2) * 1.04, an = h * cam.aspect * 1.1;
      for (const [m, s] of [[A, 1], [B, -1]]) { m.visible = k > .01; m.quaternion.copy(cam.quaternion); m.scale.set(an, h * .54, 1); m.position.copy(v.set(0, s * h * (.77 - .5 * k), -D).applyQuaternion(cam.quaternion).add(cam.position)); } });
  }

  // dientes_mc ------------------------------------------------------------------------------------------------ dentadura de bloques (dos arcos) que castañetea: sigue + hueso + pos (px) | en; tam (px por diente), op, muerde [t…]
  async function capaDientes(c) {
    const h = rutas[c.sigue].M.porN[c.hueso || 'head'].g, g = new THREE.Group(), T = c.tam || 1, mat = new THREE.MeshLambertMaterial({ map: await tex('block/bone_block_side.png'), emissive: '#fff4d8', emissiveIntensity: .22 }), en = new THREE.MeshLambertMaterial({ color: '#b4636a' }); const F = [];
    for (const s of [1, -1]) { const f = new THREE.Group(); for (let i = 0; i < 8; i++) { const a = (i - 3.5) / 3.5, x = a * 4.1 * T, z = -Math.pow(abs(a), 2.2) * 2.4 * T, al = (i === 2 || i === 5 ? 1.75 : 1.35) * T, q = new THREE.Mesh(new THREE.BoxGeometry(.92 * T, al, .8 * T), mat); q.position.set(x, s * al / 2, z); f.add(q); const e = new THREE.Mesh(new THREE.BoxGeometry(1.2 * T, .5 * T, 1.0 * T), en); e.position.set(x, s * (al + .1 * T), z); f.add(e); } f.traverse(o => { o.castShadow = true; o.frustumCulled = false; }); g.add(f); F.push([f, s]); }
    g.position.set(...c.pos); h.add(g);
    actualizables.push(t => { const op = claves(c.op, t, 0); g.visible = op > .01; g.scale.setScalar(max(op, 1e-3)); let ab = c.abre ?? 1.1; for (const x of c.muerde || []) { const u = (t - x) / .09; if (abs(u) < 1) ab = min(ab, (c.abre ?? 1.1) * abs(u)); } for (const [f, s] of F) f.position.y = s * ab * T; });
  }

  // silla_mc -------------------------------------------------------------------------------------------------- silla vieja de tablones que se arrastra: camino [[t, x, y, z]], rumbo, bloque, ladea (grados), t0, t1
  async function capaSilla(c) {
    const w = await mundo(c), g = new THREE.Group(), T = await tex('block/' + (c.bloque || 'oak_planks') + '.png'), mat = new THREE.MeshLambertMaterial({ map: T }), os = new THREE.MeshLambertMaterial({ map: await tex('block/' + (c.pata || 'stripped_oak_log') + '.png') }); const caja = (a, b, d, x, y, z, m = mat) => { const q = new THREE.Mesh(new THREE.BoxGeometry(a, b, d), m); q.position.set(x, y, z); q.castShadow = q.receiveShadow = true; q.frustumCulled = false; g.add(q); return q; };
    caja(.78, .1, .74, 0, .56, 0); for (const x of [-.32, .32]) for (const z of [-.3, .3]) caja(.11, x > 0 && z > 0 ? .4 : .52, .11, x, x > 0 && z > 0 ? .32 : .26, z, os); for (const x of [-.32, .32]) caja(.11, .82, .11, x, 1.0, -.31, os); for (const y of [.86, 1.1, 1.32]) caja(.56, .13, .07, 0, y, -.31); api.scene.add(g);
    const K = c.camino, S = [1, 2, 3].map(j => K.map(q => [q[0], q[j]]));
    actualizables.push(t => { g.visible = t >= (c.t0 ?? 0) && t < (c.t1 ?? 1e9); if (!g.visible) return; const p = S.map(q => claves(q, t, 0)), v = abs(claves(S[0], t + .04, 0) - claves(S[0], t - .04, 0)) / .08, tr = min(1, v); g.position.copy(w.p(p[0], p[1] + abs(sin(t * 31)) * .025 * tr, p[2])); g.scale.setScalar(w.b * (c.escala || 1)); g.rotation.set(sin(t * 47) * .015 * tr, (c.rumbo || 0) * G + sin(t * 23) * .03 * tr, (c.ladea ?? 11) * G * tr); });
  }
  // microfono_mc ---------------------------------------------------------------------------------------------- micrófono de estudio de bloques: en [x,y,z] del pie, alto (bloques hasta la cápsula), hacia (rumbo al que apunta), foco (segundo en que se prende la luz roja), t0, t1
  async function capaMicro(c) {
    const w = await mundo(c), g = new THREE.Group(), M = async (t, k = {}) => new THREE.MeshLambertMaterial({ map: await tex('block/' + t + '.png'), ...k }), ne = await M('black_concrete'), hi = await M('iron_block'), re = await M('gray_wool'), caja = (a, b, d, x, y, z, m, rx = 0) => { const q = new THREE.Mesh(new THREE.BoxGeometry(a, b, d), m); q.position.set(x, y, z); q.rotation.x = rx; q.castShadow = q.receiveShadow = true; q.frustumCulled = false; g.add(q); };
    const h = c.alto || 1.5; const pi = c.oscuro ? ne : hi; caja(.5, .06, .5, 0, .03, 0, ne); caja(.07, h, .07, 0, h / 2, 0, pi); caja(.06, .06, .34, 0, h - .02, .13, pi); caja(.2, .2, .1, 0, h, .28, hi); caja(.24, .32, .24, 0, h + .12, .38, re); caja(.26, .05, .26, 0, h + .1, .38, hi); const fo = new THREE.MeshBasicMaterial({ color: '#3a0a08', fog: false }); if (c.foco !== undefined) caja(.13, .1, .13, 0, h + .33, .38, fo); g.position.copy(w.p(...c.en)); g.scale.setScalar(w.b); g.rotation.y = (c.hacia || 0) * G; api.scene.add(g);
    actualizables.push(t => { if (c.foco !== undefined) fo.color.set(t >= c.foco ? '#ff2a1c' : '#3a0a08'); g.visible = t >= (c.t0 ?? 0) && t < (c.t1 ?? 1e9); });
  }

  // grietas_mc ------------------------------------------------------------------------------------------------ las grietas de romper un bloque (destroy_stage_N) sobre una cara: en [x,y,z] centro, rumbo (0 = mira al sur), tam [ancho, alto], etapas [[t, 0-9 | -1]]
  async function capaGrietas(c) {
    const w = await mundo(c), T = []; for (let i = 0; i < 10; i++) { const m = (await tex(`block/destroy_stage_${i}.png`)).clone(); m.wrapS = m.wrapT = THREE.RepeatWrapping; m.repeat.set(...c.tam); m.needsUpdate = true; T.push(m); }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(c.tam[0] * w.b, c.tam[1] * w.b), new THREE.MeshBasicMaterial({ map: T[0], transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.MultiplyBlending, premultipliedAlpha: true, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, fog: false })); m.material.blending = THREE.NormalBlending; m.material.premultipliedAlpha = false; m.material.color.set('#2a1a0e'); m.position.copy(w.p(...c.en)); m.rotation.y = (c.rumbo || 0) * G; m.frustumCulled = false; m.renderOrder = 3; api.scene.add(m);
    actualizables.push(t => { const q = c.etapas.filter(q => t >= q[0]).pop(), n = q ? q[1] : -1; m.visible = n >= 0; if (n >= 0) m.material.map = T[n]; });
  }
  // escombro_mc ----------------------------------------------------------------------------------------------- bloques que vuelan de una explosión: cajas (json [[x,y,z,'textura']]) o items; centro [x,y,z], fuerza, ritmo [[t, segundos de vuelo]] (cámara lenta = pendiente chica), suelo (y donde caen), t1 (se achican y se van), tam
  async function capaEscombro(c) {
    const w = await mundo(c), I = c.items || await json(c.cajas), R0 = rnd(c.semilla || 31), G_ = {}, o = new THREE.Object3D(), ej = new THREE.Vector3(), t0 = c.ritmo[0][0]; I.forEach(q => (G_[q[3]] = G_[q[3]] || []).push([q[0] + .5, q[1] + .5, q[2] + .5, ...Array.from({ length: 8 }, () => R0())]));
    const L = []; for (const k in G_) { const m = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ map: await tex('block/' + k + '.png'), alphaTest: .1 }), G_[k].length); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; api.scene.add(m); L.push([m, G_[k]]); }
    actualizables.push(t => { const s = claves(c.ritmo, t, 0), va = t >= t0 && t < (c.t1 ?? 1e9) + .5, fin = 1 - suave((t - (c.t1 ?? 1e9)) / .45); for (const [m, Q] of L) { m.visible = va; if (!va) continue; Q.forEach((q, i) => {
        let dx = q[0] - c.centro[0], dy = q[1] - c.centro[1], dz = q[2] - c.centro[2]; const d = hypot(dx, dy, dz) || 1, f = (c.fuerza || 9) * (.55 + .7 * q[3]) / (.7 + d * .28), vx = dx / d * f + (q[4] - .5) * 2.5, vy = abs(dy / d) * f * .6 + (c.arriba ?? 5) * (.5 + .7 * q[5]), vz = dz / d * f + (q[6] - .5) * 2.5, g = c.g ?? 15, ta = (c.tam || .62) * (.7 + .5 * q[7]), y0 = q[1] - c.suelo - ta / 2, cae = (vy + Math.sqrt(vy * vy + 2 * g * max(y0, 0))) / g, u = min(s, cae);
        o.position.copy(w.p(q[0] + vx * u, max(c.suelo + ta / 2, q[1] + vy * u - g * u * u / 2), q[2] + vz * u)); ej.set(q[8] - .5, q[9] - .5, q[10] - .5).normalize(); o.quaternion.setFromAxisAngle(ej, s >= cae ? 0 : (3 + 5 * q[3]) * u); if (s >= cae) o.rotation.y = q[8] * 6; o.scale.setScalar(max(w.b * (1 - (1 - ta) * clamp(s * 5)) * fin, 1e-5)); o.updateMatrix(); m.setMatrixAt(i, o.matrix); }); m.instanceMatrix.needsUpdate = true; } });
  }

  // tnt_mc ---------------------------------------------------------------------------------------------------- la TNT encendida (TntRenderer de Java): en [x,y,z] del pie, blanco claves (destello), hincha claves (escala), t0, t1, rumbo
  async function capaTnt(c) {
    const w = await mundo(c), l = await tex('block/tnt_side.png'), M = [l, l, await tex('block/tnt_top.png'), await tex('block/tnt_bottom.png'), l, l].map(q => new THREE.MeshLambertMaterial({ map: q })), m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), M), b = new THREE.Mesh(new THREE.BoxGeometry(1.004, 1.004, 1.004), new THREE.MeshBasicMaterial({ color: '#fff', transparent: true, fog: false, depthWrite: false })); m.castShadow = m.receiveShadow = true; m.frustumCulled = b.frustumCulled = false; m.add(b); api.scene.add(m); m.rotation.y = (c.rumbo || 0) * G;
    actualizables.push(t => { m.visible = t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9); const k = claves(c.hincha, t, 1); m.scale.setScalar(w.b * .98 * k); m.position.copy(w.p(c.en[0], c.en[1] + .49 * k, c.en[2])); b.material.opacity = claves(c.blanco, t, 0) * .8; b.visible = b.material.opacity > .01; });
  }

  // mecha_mc -------------------------------------------------------------------------------------------------- reguero de pólvora en el suelo con su chispa: camino [[x,y,z]…], quema claves 0-1 (por dónde va la chispa), grano (px), n por bloque
  async function capaMecha(c) {
    const w = await mundo(c), R0 = rnd(c.semilla || 9), T = []; let to = 0; for (let i = 1; i < c.camino.length; i++) { const a = c.camino[i - 1], b = c.camino[i], d = hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]); T.push([to, d, a, b]); to += d; }
    const en = u => { const s = clamp(u) * to, q = T.find(q => s <= q[0] + q[1]) || T[T.length - 1], f = (s - q[0]) / q[1]; return q[2].map((v, i) => v + (q[3][i] - v) * f); }, N = Math.round(to * (c.n || 34)), m = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial(), N), m4 = new THREE.Matrix4(), co = new THREE.Color(), D = []; m.frustumCulled = false; m.receiveShadow = true; api.scene.add(m);
    for (let i = 0; i < N; i++) { const u = (i + .5) / N, p = en(u), e = ((R0() + R0()) - 1) * .17, z = ((R0() + R0()) - 1) * .17, s = w.b / 16 * (c.grano || 1.3) * (.7 + .8 * R0()); m4.makeScale(s, s * .6, s); m4.setPosition(w.p(p[0] + e, p[1] + .02, p[2] + z)); m.setMatrixAt(i, m4); D.push([u, .16 + .22 * R0()]); }
    const f = await tex('particle/flame.png'), S = [[f, 1, '#ffffff', .5], [await tex('particle/glow.png'), 1, '#ffb347', 1.7], [await tex('particle/glow.png'), 1, '#fff2c0', .8]].map(([q, , k, t]) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: q, color: k, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, fog: false })); s._t = t; api.scene.add(s); return s; });
    const P = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: '#ffd36b', fog: false }), 26), DP = Array.from({ length: 26 }, () => [R0(), R0(), R0(), R0()]); P.frustumCulled = false; api.scene.add(P); const l = new THREE.PointLight('#ffa040', 0, 5 * w.b, 1); api.scene.add(l);
    actualizables.push(t => { const k = claves(c.quema, t, 0), arde = k > .001 && k < .999; D.forEach(([u, g], i) => m.setColorAt(i, u < k ? co.setRGB(.03, .028, .025) : co.setRGB(g, g, g * 1.02))); m.instanceColor.needsUpdate = true; const q = en(k), v = w.p(q[0], q[1] + .16, q[2]); S.forEach((s, i) => { s.visible = arde; s.position.copy(v); s.scale.setScalar(w.b * s._t * (.8 + .35 * abs(sin(t * 31 + i * 2)))); }); l.position.copy(w.p(q[0], q[1] + .5, q[2])); l.intensity = arde ? 2.6 * w.b : 0;
      P.visible = arde; DP.forEach((d, i) => { const per = .35 + .25 * d[0], e = (t / per + d[1]) % 1, ti = e * per, o = en(claves(c.quema, t - ti, 0)), s = w.b * .05 * (1 - e); m4.makeScale(s, s, s); m4.setPosition(w.p(o[0] + (d[2] - .5) * 3 * ti, o[1] + .1 + (1.5 + 2 * d[3]) * ti - 5 * ti * ti, o[2] + (d[0] - .5) * 3 * ti)); P.setMatrixAt(i, m4); }); P.instanceMatrix.needsUpdate = true; });
  }

  // objeto_mc ------------------------------------------------------------------------------------------------- objeto del juego (item/*.png) suelto en el mundo, con grosor: tex, camino [[t,x,y,z]], gira (grados/s) o rumboK, ladeaK (90 = acostado), tam (bloques), t0, t1, flota
  async function capaObjeto(c) {
    const w = await mundo(c), im = (await tex('item/' + c.tex + '.png')).image, k = document.createElement('canvas'); k.width = k.height = 16; const x = k.getContext('2d'); x.drawImage(im, 0, 0, 16, 16, 0, 0, 16, 16); const I = x.getImageData(0, 0, 16, 16).data, P = []; for (let i = 0; i < 256; i++) if (I[i * 4 + 3] > 60) P.push(i);
    const m = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial(), P.length), m4 = new THREE.Matrix4(), co = new THREE.Color(), g = new THREE.Group(); P.forEach((i, j) => { m.setMatrixAt(j, m4.makeTranslation(i % 16 - 7.5, 7.5 - (i >> 4), 0)); m.setColorAt(j, co.setRGB(I[i * 4] / 255, I[i * 4 + 1] / 255, I[i * 4 + 2] / 255, THREE.SRGBColorSpace)); }); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; g.add(m); api.scene.add(g); const S = [1, 2, 3].map(i => c.camino.map(q => [q[0], q[i]]));
    actualizables.push(t => { g.visible = t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9); if (!g.visible) return; const p = S.map(q => claves(q, t, 0)); g.position.copy(w.p(p[0], p[1] + (c.flota ? .08 * sin(t * 2.4) : 0), p[2])); g.rotation.set(0, (c.rumboK ? claves(c.rumboK, t, 0) : (c.gira || 0) * t) * G, 0); m.rotation.x = -claves(c.ladeaK, t, 0) * G; g.scale.setScalar(w.b * claves(c.tam, t, .6) / 16); });
  }

  // placa_mc -------------------------------------------------------------------------------------------------- el nombre flotante del juego (letra ascii.png, fondo negro translúcido) sobre un mob: sigue, dy (bloques), texto, tam (alto en bloques), t0, t1, op claves
  async function capaPlaca(c) {
    const w = await mundo(c), im = (await tex('font/ascii.png')).image, k0 = document.createElement('canvas'); k0.width = k0.height = 128; const x0 = k0.getContext('2d'); x0.drawImage(im, 0, 0, 128, 128); const I = x0.getImageData(0, 0, 128, 128).data, an = h => { let a = 0; for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) if (I[(((h >> 4) * 8 + y) * 128 + (h & 15) * 8 + x) * 4 + 3] > 60) a = max(a, x + 1); return h === 32 ? 4 : a + 1; };
    const H = [...c.texto].map(q => q.charCodeAt(0)), W = H.reduce((s, h) => s + an(h), 0) + 3, k = document.createElement('canvas'); k.width = W; k.height = 11; const x = k.getContext('2d'); x.fillStyle = 'rgba(0,0,0,.62)'; x.fillRect(0, 0, W, 11); let p = 2; for (const h of H) { x.drawImage(k0, (h & 15) * 8, (h >> 4) * 8, 8, 8, p, 2, 8, 8); p += an(h); }
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texDe(k), transparent: true, depthWrite: false, depthTest: false, fog: false })); s.renderOrder = 6; api.scene.add(s); const v = new THREE.Vector3();
    actualizables.push(t => { const o = claves(c.op, t, 1) * (t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9) ? 1 : 0); s.visible = o > .01; if (!s.visible) return; s.material.opacity = o; const h = claves(c.tam, t, .3); v.copy(c.sigue ? rutas[c.sigue].grupo.position : w.p(...c.en)); v.y += (c.dy ?? 1) * w.b; s.position.copy(v); s.scale.set(w.b * h * W / 11, w.b * h, 1); });
  }
  // pegado_mc ------------------------------------------------------------------------------------------------- losetas de bloque pegadas al cuerpo de un mob (musgo): sigue, items [{h: hueso, en: [x,y,z] px, tam: [a,b,c] px, tex, tinte, cruz}], k claves 0-1 (brotan)
  async function capaPegado(c) {
    const L = []; for (const [i, q] of c.items.entries()) { const [a, b, d] = q.tam, map = await tex('block/' + (q.tex || 'moss_block') + '.png'), mat = new THREE.MeshLambertMaterial({ map, color: q.tinte || '#ffffff', alphaTest: .1, side: THREE.DoubleSide }), g = new THREE.Group();
      if (q.cruz) for (const r of [45, -45]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(a, b), mat); m.rotation.y = r * G; m.position.y = b / 2; g.add(m); }
      else { const o = new THREE.BoxGeometry(a, b, d), u = o.attributes.uv, T = [[d, b], [d, b], [a, d], [a, d], [a, b], [a, b]], ox = (i * 5 % 16) / 16, oy = (i * 3 % 16) / 16; for (let j = 0; j < 24; j++) { const [w1, h1] = T[j >> 2]; u.setXY(j, (ox + u.getX(j) * w1 / 16) % 1.0001, (oy + u.getY(j) * h1 / 16) % 1.0001); } map.wrapS = map.wrapT = THREE.RepeatWrapping; g.add(new THREE.Mesh(o, mat)); }
      g.traverse(o => { o.castShadow = o.receiveShadow = true; o.frustumCulled = false; }); g.position.set(...q.en); rutas[c.sigue].M.porN[q.h].g.add(g); L.push([g, i]); }
    actualizables.push(t => { for (const [g, i] of L) { const v = claves(c.k, t - (c.cada || 0) * i, 1); g.visible = v > .01; g.scale.setScalar(max(v, 1e-3)); } });
  }

  // flor_mc --------------------------------------------------------------------------------------------------- una flor del juego (block/<tex>.png en cruz): en la mano (sigue + hueso + pos px + rot grados) o suelta (camino [[t,x,y,z]]); tam en bloques, k claves
  async function capaFlor(c) {
    const w = await mundo(c), g = new THREE.Group(), mat = new THREE.MeshLambertMaterial({ map: await tex('block/' + (c.tex || 'poppy') + '.png'), alphaTest: .1, side: THREE.DoubleSide }), u = c.sigue ? (c.tam || .7) * 16 : (c.tam || .7) * w.b;
    for (const r of [45, -45]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), mat); m.rotation.y = r * G; m.position.y = .5; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; g.add(m); }
    if (c.sigue) { g.position.set(...c.pos); g.rotation.set(...(c.rot || [0, 0, 0]).map(q => q * G)); rutas[c.sigue].M.porN[c.hueso || 'right_arm'].g.add(g); } else api.scene.add(g); const S = c.camino && [1, 2, 3].map(j => c.camino.map(q => [q[0], q[j]]));
    actualizables.push(t => { const k = claves(c.k, t, 1) * (t >= (c.t0 ?? -1e9) && t < (c.t1 ?? 1e9) ? 1 : 0); g.visible = k > .01; g.scale.setScalar(max(k, 1e-3) * u); if (S) { g.position.copy(w.p(...S.map(q => claves(q, t, 0)))); g.rotation.z = claves(c.ladea, t, 0) * G; } });
  }

  // cifras_mc ------------------------------------------------------------------------------------------------- un número en bloques (letra del juego, 5x7) que cae cifra por cifra: texto, en [x,y,z] (esquina de la 1.ª), paso [dx,dz], px (lado del cubo), bloques [1.ª, …, resto], t [segundo en que TOCA el suelo cada cifra], cae
  async function capaCifras(c) {
    const w = await mundo(c), im = (await tex('font/ascii.png')).image, k0 = document.createElement('canvas'); k0.width = k0.height = 128; const x0 = k0.getContext('2d'); x0.drawImage(im, 0, 0, 128, 128); const I = x0.getImageData(0, 0, 128, 128).data, px = c.px || .4, GR = {};
    [...c.texto].forEach((ch, i) => { const h = ch.charCodeAt(0), B = c.bloques[min(i, c.bloques.length - 1)]; for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) if (I[(((h >> 4) * 8 + y) * 128 + (h & 15) * 8 + x) * 4 + 3] > 100) (GR[B] = GR[B] || []).push([i, x, 6 - y]); });
    const L = []; for (const B in GR) { const m = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ map: await tex('block/' + B + '.png') }), GR[B].length); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; api.scene.add(m); L.push([m, GR[B]]); }
    const m4 = new THREE.Matrix4(), F = .3, al = c.cae ?? 9, yy = c.t.map(() => 0);
    actualizables.push(t => { c.t.forEach((q, i) => { const e = t - q + F; yy[i] = e < 0 ? null : e < F ? al * (1 - (e / F) ** 2) : e < F + .22 ? .35 * sin((e - F) / .22 * PI) : 0; });
      for (const [m, Q] of L) { Q.forEach(([i, x, y], j) => { if (yy[i] === null) m4.makeScale(0, 0, 0); else { const s = px * w.b * .995; m4.makeScale(s, s, s); m4.setPosition(w.p(c.en[0] + i * c.paso[0] + (x + .5) * px, c.en[1] + yy[i] + (y + .5) * px, c.en[2] + i * c.paso[1])); } m.setMatrixAt(j, m4); }); m.instanceMatrix.needsUpdate = true; } });
  }

  // silueta_mc ------------------------------------------------------------------------------------------------ sombra pixelada en un muro que mira al sur: en [x,y,z] centro, px (bloques por pixel), a (filas de texto «#»), b [cuadros de filas], morfa claves 0-1 (a → b pixel por pixel), ritmo cuadros/s de b, op, tam y mueve claves [[t,dx,dy]]
  async function capaSilueta(c) {
    const w = await mundo(c), H = c.a.length, W = c.a[0].length, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d'), tx = texDe(cv), R0 = rnd(c.semilla || 6), U = Array.from({ length: W * H }, () => R0());
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false, color: '#ffffff', fog: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); m.renderOrder = 3; m.frustumCulled = false; api.scene.add(m); const mu = c.mueve || [[0, 0, 0]], X = mu.map(q => [q[0], q[1]]), Y = mu.map(q => [q[0], q[2]]);
    actualizables.push(t => { const o = claves(c.op, t, 1); m.visible = o > .01; if (!m.visible) return; const k = claves(c.morfa, t, 0), B = c.b[[0, 1, 2, 1][Math.floor(t * (c.ritmo || 3)) % 4] % c.b.length]; g.clearRect(0, 0, W, H); g.fillStyle = c.color || '#1a0503';
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if ((U[y * W + x] * .98 < k ? B[y][x] : c.a[y][x]) === '#') g.fillRect(x, y, 1, 1); tx.needsUpdate = true; m.material.opacity = o; const s = (c.px || .5) * w.b * claves(c.tam, t, 1); m.scale.set(W * s, H * s, 1); m.position.copy(w.p(c.en[0] + claves(X, t, 0), c.en[1] + claves(Y, t, 0), c.en[2])); });
  }
  return { pegado_mc: async c => capaPegado(c), flor_mc: async c => capaFlor(c), cifras_mc: async c => capaCifras(c), silueta_mc: async c => capaSilueta(c), escombro_mc: async c => capaEscombro(c), tnt_mc: async c => capaTnt(c), mecha_mc: async c => capaMecha(c), objeto_mc: async c => capaObjeto(c), placa_mc: async c => capaPlaca(c), microfono_mc: async c => capaMicro(c), grietas_mc: async c => capaGrietas(c), cielo_gris: async c => capaCieloGris(c), aguacero_mc: async c => capaLluvia(c), parpado_mc: async c => capaParpado(c), dientes_mc: async c => capaDientes(c), silla_mc: async c => capaSilla(c), mob_mc: async c => capaMob(c), cama_mc: async c => capaCama(c), luna_mc: async c => capaLuna(c), anillos_voz: async c => capaAnillos(c), estela_mob: async c => capaEstela(c), lagrimas_mc: async c => capaLagrimas(c), luz_mc: async c => capaLuz(c), apagon_mc: async c => capaApagon(c), agua_mc: async c => capaAgua(c), banco_mc: async c => capaBanco(c), fuego_mc: async c => capaFuego(c), motas_mc: async c => capaMotas(c), item_mano: async c => capaItem(c), bloque_mano: async c => capaMano(c), lamparas_mc: async c => capaLamparas(c), portal_mc: async c => capaPortal(c), astros_mc: async c => capaAstros(c) };
}
