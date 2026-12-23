// alto = metros en escena · golpes = golpes de música por vuelta del baile (un rebote del cuerpo por golpe) · fase = punto de la vuelta en que
// el cuerpo está ABAJO, y en el orco cuando planta los pies abiertos (medir_baile.py, afina.py): ahí cae el bajo de la canción.
export const ELENCO = {
  orco: { alto: 2.3, golpes: 4, fase: .11 }, murky: { alto: 1.4, golpes: 2, fase: .077, giro: 22 }, tauren: { alto: 2.9, golpes: 2, fase: .012 }, elfa: { alto: 2.3, marco: 2.72, golpes: 6, fase: .118 },
  enano: { alto: 1.6, golpes: 6, fase: .166 }, nomuerto: { alto: 2.0, golpes: 1, fase: .558 }, ogro: { alto: 3.5, golpes: 4, fase: .097 }, pirata: { alto: 2.1, golpes: 4, fase: .122 },
  humana: { alto: 2.0, golpes: 4, fase: .013 }, rana: { alto: .8, anim: 'Stand', brinca: .5 }, ranahombre2: { alto: 1.7, anim: 'Stand', brinca: .5 },
};
export const SOLOS = [
  { k: 'orco', n: 8, col: '#ffd200', dice: 'así, mira' }, { k: 'murky', n: 8, col: '#ff4f9a', dice: 'mrglglglgl' }, { k: 'tauren', n: 4, col: '#27c26c', dice: '¡que retumbe!' },
  { k: 'elfa', n: 4, col: '#8a5cff', dice: 'con estilo' }, { k: 'enano', n: 4, col: '#ff8a1f', dice: 'ya entrado' }, { k: 'nomuerto', n: 4, col: '#22c7e8', dice: 'ando muerto' } ];
// [quién, x, z, giro] en metros sobre el puente; la cámara está en +z
export const GRUPO = [['murky', 0, 2.3, 0], ['orco', -1.15, .7, 8], ['elfa', 1.05, .8, -8], ['rana', -1.75, 2.7, 0], ['enano', 1.75, 2.4, -10], ['pirata', -2.35, -.9, 14], ['nomuerto', 2.4, -.9, -14],
  ['humana', .05, -1.0, 0], ['tauren', -1.7, -3.2, 8], ['ogro', 1.75, -3.8, -6]];
// lejos/cerca = cámara [x, y, z] y punto al que mira [x, y, z]; cartel = [x, z, giro, ancho] de la firma
export const CAM = { fov: 44, piso: [100, -5.47, 1], giro: 90, sol: [30, 42, 22], lejos: [0, 3.4, 16, 0, 5.4, 0], cerca: [0, 3.1, 14.4, 0, 3.6, 0], cartel: [2.35, -8, -8, 3.9], cartelY: 5.0 };
