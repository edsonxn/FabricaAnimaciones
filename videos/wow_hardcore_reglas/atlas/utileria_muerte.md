# Utilería de «muerte permanente» apartada (16-dic, sesión Atlas, sin GPU)

Todo es GLB que ya está en la biblioteca (`biblioteca.modelos(bioma, tipo, incluir=...)`). Las rutas son relativas a `E:/FabricaAnimaciones/wowexport/`.

## Lápidas y tumbas
- duskwood/roca: `tombstonemonument01`, `tombstonemonument02`. Son monumentos grandes: sirven de ★ o de lápida del héroe.
- westfall/roca: `tombstone01`-`04`. Lápidas sueltas que se pueden repetir en fila.
- duskwood/utileria: `woodcross01`-`02` (cruces de madera), `duskwoodgraveframe`, `dirtmound01`, `coffin` + `coffinlid` (la tapa se anima por separado).
- tirisfalglade/utileria: `brillgraves01`-`04`, `brillcoffins`, `massgrave` (fosa común), `tirisfallgravedirtmound01`-`02`, `tirisfallopengrave01`.
- alteracmountains/utileria: `alteracopengrave01` (tumba abierta).
- duskwood/cerca: `duskwoodtallcemetarygate` (la reja alta del cementerio) y `duskwoodfencebottombroken`.

## Huesos y cadáveres (para el lugar donde murió el personaje)
- generic_passivedoodads: `lightskeletonlaying01`-`03` (esqueletos tendidos: cumplen «muertos tendidos, sin pose T» de §R78) y `lightskeletonsitting01`-`04`.
- westfall: `westfallskeleton`. elwynn: `battlegladeskullhuman1/2`, `battlegladebskeletonhumandark`.
- arathi/roca: `impalingstone_corpse_01/02`. plagueland: `bonespike_01`-`03`, `bonewall_01`, `plaugelandscage01`.
- wetlands: `dragonbonesbody` + alas + cráneo. Es para un «se murió por un élite», con mucho cuidado.

## Falta exportar (pedido en `pedido_exports.md`)
- **Ángel del cementerio = `creature/spirithealer/`**. No está en la biblioteca. Es imprescindible para la escena «moriste y no hay ángel que te reviva».
- Espíritu y fantasma: `creature/ghost/`, `creature/banshee/`. En el juego el jugador fantasma no es un modelo aparte; lo hacemos con el ángel más el tinte gris-azul de la escena.
- No-muertos para la ambientación: `creature/skeleton/`, `creature/zombie/`.
- Tirisfal: le faltan las rocas. No es grave, porque las lápidas y fosas sí están.

## Zonas-cementerio listas
Duskwood (Bosque del Ocaso), Westfall (Páramos de Poniente), Tirisfal (Claros de Tirisfal) y Plaguelands. Todas tienen árboles, arbustos y utilería exportados.
