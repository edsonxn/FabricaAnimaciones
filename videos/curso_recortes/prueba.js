// usa: estilo_recortes.js elenco.js
window.PIEZA = { fps: 30, fuentes: ['Alfa Slab One', 'Archivo Black'], prepara() { REC.prepara(); }, pinta(g, t) {
  paisaje(g, { t }); eucalipto(g, 1700, 850, .8, 1); piso(g, 830);
  if (t < 1) { emu(g, { x: 1330, y: 1010, s: 1.25, dir: -1, medalla: 1, sombrero: false }); soldado(g, { x: 300, y: 980, s: 1, bigote: '#8a5a30' }); soldado(g, { x: 560, y: 1000, s: 1, marcha: 1 }); REC.palabra(g, '1932', 800, 220, 190); }
  else if (t < 2) { emu(g, { x: 500, y: 960, s: 1, fase: 1, cab: [230, -190] }); emu(g, { x: 1000, y: 960, s: 1, fase: 2.6, cab: [230, -190], parp: .5 }); camion(g, { x: 1450, y: 1000, s: .8 }); }
  else { hilera(g, 1000, .8, 1, t); emu(g, { x: 900, y: 1200, s: 1.3, sombrero: true }); hilera(g, 1150, 1.1, 2, t); con(g, { x: 1400, y: 500 }, g => lewis(g)); bala(g, 300, 500, 2); REC.tira(g, '986 EMÚS', 400, 300, { px: 80 }); estallido(g, 1000, 300, 160, C.rojo); }
  REC.luz(g); } };
