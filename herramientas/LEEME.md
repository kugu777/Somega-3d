# Catálogo SOMEGA en 3D y realidad aumentada – estado y cómo seguir

Actualizado: 11-12-2026 (catálogo con extras)

## Enlace público
https://kugu777.github.io/Somega-3d/  (la S mayúscula es obligatoria)

- Repo GitHub: **kugu777/Somega-3d** (público). Cada vez que se sube algo a `main`, GitHub Actions publica la web sola (Pages → Source: GitHub Actions).
- Fichas: `#mesa` y `#enc` (por ejemplo https://kugu777.github.io/Somega-3d/#enc). Los enlaces antiguos `/mesa/` y `/encordadora/` redirigen a la ficha.
- **Enlace con configuración**: `#mesa:p16,tolva,rampa` abre la mesa con esos extras ya puestos (lo genera el botón "Compartir esta configuración"). Sirve también en `camara.html#mesa:p16,tolva`.
- Modo cámara: `camara.html` (`camara.html#mesa`, `camara.html#enc`).

## Qué hace la web
- **Catálogo** con las máquinas. Al tocar una se abre su ficha: 3D girando en 360° (botón ↻ 360°), medidas de la configuración elegida, botón "Ver en mi barco".
- **Configurador** en la ficha: grupos de opciones ("elige una", como la parrilla) y extras que se marcan o desmarcan. Se montan en su sitio en el 3D, en la realidad aumentada y en el modo cámara. "Ver 360°" enseña cada pieza sola.
- Botones "Pedir presupuesto" (de momento lleva a maquinariabatea.com) y "Compartir esta configuración".
- **Guía "Cómo se usa"** (`tutorial/`, enlazada arriba en la portada): cómo ver una máquina en el barco en iPhone, Android y modo cámara. Fotos `tutorial/1,2,4.jpg` (capturas de la web; rehacerlas si cambian los botones).
- **Portada con miniaturas 3D** (11-12): cada tarjeta enseña su máquina girando. Un solo dibujante 3D (el de la ficha) pinta una máquina por fotograma y la copia a la tarjeta (`renderThumbs` en `index.html`).
- **Vista 3D de la ficha más baja** (38 % de la pantalla, 240–420 px) para que se vea que hay más debajo.
- **Una máquina cada vez** (11-12, pedido de Vicente): se quitó "Monta tu cubierta" y "＋ Lo montado". La portada es solo el catálogo; en la ficha, "Ver en mi barco" pone esa máquina (con sus extras). En realidad aumentada y modo cámara arriba solo sale la máquina elegida y Salir; si ya está puesta, tocar otro sitio del suelo la lleva allí.
- En realidad aumentada y modo cámara: arrastrar la máquina la mueve; abajo ⟲15° ⟳15° ↻90°, Mover al círculo/centro, Quitar y Listo. En realidad aumentada los botones van dibujados dentro de la escena (salen en cualquier móvil; ver en el ordenador con `index.html?hudtest#mesa`). Al tocar solo cuentan las chapas, no las aristas.
- **Modo cámara** para móviles sin realidad aumentada: la cámara de fondo y la máquina encima. Usa el giroscopio, la inclinación o el acelerómetro si los hay; si no hay ninguno, se mira con el dedo. Arrastrando sobre la máquina se gira. La altura del móvil se ajusta a mano (1,40 m de serie). Las medidas son aproximadas.
- **iPhone, tamaño real fijo**: todos los enlaces al visor de Apple llevan `#allowsContentScaling=0` para que no se pueda agrandar ni encoger con dos dedos (comprobado: el USDZ de lo montado mide exactamente lo mismo que en la web).
- **iPhone**: el visor de Apple no dibuja aristas ni el tono por chapa y no deja poner varias máquinas ni botones: para eso, en iPhone, el **modo cámara**. Desde el 05-12 `glb2usdz.py` reparte el inox en 6 grises por chapa (0,30–0,56), poco metálico, para que no se vea todo blanco; `catalogo_usdz.py` y `las_dos_usdz.py` lo usan. Visor de Apple (USDZ) para cada máquina y para las dos juntas (`las-dos.usdz`: mesa de serie + encordadora, rehecho el 18-11).
- **Acabado**: inox metalizado mate (más oscuro desde el 05-12: `INOX` en `lib/somega.js`, color 0x8e959e, y aristas casi negras más marcadas; en iPhone, ver abajo), aristas dibujadas (más de 28°), sombras reales y un tono algo distinto en cada chapa.
- Las máquinas, sus opciones y los archivos están en **`lib/catalogo.js`** (lo usan `index.html` y `camara.html`).
- Las URLs de los modelos llevan versión (`V` en `lib/catalogo.js`, ahora `20261211a`). **Hay que subirla cada vez que se cambie un modelo** (y el `?v=` con que se importa `catalogo.js` en `index.html` y `camara.html`); si no, el móvil sigue usando el modelo viejo que tiene guardado.

## Máquinas
### Mesa vibradora 220 V
- STEP de origen (15-11, carpeta STEP_FINALES): `1_MESA_VIBRADORA_CON_PARRILLA_22.step`, `2_PARRILLA_16_COMPLETA.step`, `3_TOLVA_RECOGIDA.step`, `4_RAMPA_DE_SALIDA.step` y `5_MESA_CON_TODOS_LOS_EXTRAS.step` (este solo para comprobar). Todos con el mismo origen.
- Se parte en piezas (`mesa/`): `mesa-cuerpo.glb` (mesa sin parrilla), `parrilla-22.glb` (de serie), `parrilla-16.glb`, `tolva.glb` (tolva de recogida), `rampa.glb` (rampa de salida). La parrilla 22 son las piezas `PARRILLA_*`, `PLETINA_40x6_A/B` y `TUBO_10x10x1_L800_*` del STEP 1.
- iPhone: un USDZ por configuración en `mesa/usdz/` (`mesa-p22-t0-r0.usdz` … 8 en total).
- Medidas: 1161 × 810 × 1025 mm de serie; con la rampa de salida, 1352 mm de largo.
- Colores: todo inox; gomas y tacos en negro; caja Schneider XALD02 en **gris oscuro** con **pulsador_1 verde** y **pulsador_2 rojo**; pegatinas SOMEGA en azul; pegatinas de peligro con sus colores originales (`PEGATINA_RIESGO_AMARILLO` amarillo, `PEGATINA_RIESGO_NEGRO` negro: marco y rayo); motovibradores y prensaestopa en gris oscuro.
- Tornillería completa en inox. No se quita ninguna pieza.

### Encordadora
- STEP de origen: `SOMEGA_chasis_encordadora (8).step`. Las piezas no tienen nombre: se distinguen por el color del dibujo.
- Medidas: 1983 × 749 × 1062 mm.
- Colores: todo inox, incluidas la tornillería, la caja del rótulo SOMEGA, la pata diagonal, los tirantes, y la **protección, el tubo y el brazo de reacción de la reductora**.
  - Negro: halador (con el cubo) y tacos de las patas.
  - Azul (más vivo desde el 18-11): motores hidráulicos y **reductora**.
  - Blanco: tuerca de nylon y brida del motor.
- Extra **Cartucho para carga de red** (`encordadora/cartucho-red.glb`, de `SOMEGA_chapa_cartuchos_maquina.step`, 728 × 287 × 322 mm, todo inox). De momento solo se ve suelto en 360° (`view: true` en `lib/catalogo.js`): falta saber dónde va montado en la encordadora. Se hace con `build_extra.py`.
- Extra **Cono de entrada de red** (`encordadora/cono-red.glb`, de `SOMEGA_cono_red_deformado.step`, 639 × 291 × 286 mm, todo inox). Solo suelto en 360°.
- Extra **Sinfín Ø80 paso 80 (tubo 1/2")** (`encordadora/sinfin.glb`, de `SOMEGA_sinfin_D80_P80_tubo1-2pulg_nucleo_chavetado.step` (15-11, el completo con el núcleo chavetado), todo inox). En el STEP está de pie; para verlo suelto se tumba (`lay: true`). Igual que el cartucho, de momento solo suelto en 360°.
- **Vuelta 180° el 22-11** (pedido de Vicente), hecha sobre el GLB final con `girar_glb.py` porque el STEP no está aquí. Si se rehace desde el STEP, darle la vuelta igual.
- Correspondencia de colores del dibujo: ver `E` en `build_v2.py`. (3,13,50) y (70,85,93) son azul; (3,3,3), (1,1,1) y (139,147,156) son negro; los crema son blanco; el resto es inox.

### Pesadora ensacadora
- STEP de origen: `SOMEGA_pesadora_montaje_completo_v78 (1).step` (18-11, **definitivo**). Ficha `#pes`.
- Medidas: 1823 × 905 × 1859 mm.
- Girada -90° en vertical respecto al STEP para que quede como la encordadora: largo en Z y la tolva de carga hacia el mismo lado que la tolva de la encordadora.
- Colores (`build_pesadora.py`, por nombre de pieza): todo inox; pegatinas de peligro eléctrico con sus colores originales (interior amarillo, marco y rayo negros); pegatina del logo SOMEGA azul; metacrilato de la ventana del armario del visor **transparente** (material `cristal`); botón del cierre de la tapa del armario (botón y cuerpo) **negro**; cristales del visor de peso (`visor_peso_lcd_*`) verdes; caja Schneider XALD02 gris oscuro con pulsador_1 verde y pulsador_2 rojo; solo la cara exterior de la banda de rodadura de las ruedas (`rueda_ALEX_*_goma_*`) azul, el resto de la goma negro; rodamientos UCF204, sensor inductivo M18 y sus tuercas negros; bandas de cangilones (`banda_azul_*`) azules; tacos de goma de las patas (`base_niveladora_goma_*`) negros. Los reductores NMRV040 y el resto, inox.
- Malla más gruesa para que pese menos: `step2glb.py ... 1.0 0.6` (15 MB).

### Pesadora ensacadora estrecha
- STEP de origen: `SOMEGA_pesadora_ESTRECHA_montaje_completo.step` (19-11, corregido: bandas, ejes, tambores, lona y pletinas a la medida de la estrecha). Ficha `#pese`, archivos `pesadora/pesadora-estrecha.*`.
- Medidas: 1823 × 846 × 1859 mm.
- Mismo aspecto que la ancha: mismo `build_pesadora.py` (girada igual, mismos colores). Su botonera es una caja Schneider XALD04 (gris oscuro, pulsador_1 verde, pulsador_2 rojo) con potenciómetro.

### Selectora hidráulica (adelanto) — QUITADA de la web el 05-12 (Vicente la enseña a clientes y no quiere que se vea)
- Para volver a ponerla: rehacerla con `build_selectora.py` desde el STEP (sale en `selectora/`) y añadir otra vez su entrada `sel` en `MACHINES` de `lib/catalogo.js`.
- STEP de origen: `SS26-100-Chasis-conjunto-R29.step` (22-11): chasis, parrillas, tolva, patas regulables y ruedas; sin la parte hidráulica todavía. Ficha `#sel`, archivos `selectora/`. Sale con la etiqueta "Adelanto".
- Medidas: 2321 × 938 × 1448 mm.
- Colores (`build_selectora.py`, por color del dibujo): todo inox; bases de goma de las patas y ruedas en negro (las que el dibujo trae en (2,2,2)). Vuelta 180° respecto al STEP (22-11), igual que la encordadora.

### Dos pesadoras en paralelo con tolva única
- STEP de origen: `SOMEGA_2_pesadoras_paralelo_tolva_unica.step` (11-12, 140 MB). Ficha `#pes2`, archivos `pesadora/pesadoras-dobles.*`.
- Medidas: 1823 × 1691 × 1859 mm.
- Mismos colores y giro que la pesadora: `build_pesadora.py` (las piezas vienen como `M1_…` y `M2_…`; se quita ese prefijo para los colores). Malla: `step2glb.py … 1.0 0.6`.

## GLB comprimidos (11-12)
- Todos los GLB de la web van comprimidos con **gltfpack** (`npm i gltfpack`, `gltfpack -i entrada.glb -o salida.glb -cc -kn -km`): unas 10 veces menos (pesadora 16,8 → 1,6 MB). La web los abre con `MeshoptDecoder` (`lib/jsm/libs/meshopt_decoder.module.js`).
- **Orden**: primero el GLB normal (de `build_*.py`), con él el USDZ (`glb2usdz.py` no lee GLB comprimidos) y al final comprimir el GLB.

## Cómo añadir extras a una máquina
1. STEP de la máquina y de cada extra **con el mismo origen** (exportados desde el mismo conjunto).
2. `python3 step2glb.py` para cada uno (ver abajo).
3. Como `build_catalogo.py`: el origen se saca de la máquina y se aplica a todas las piezas (`write_glb(..., shift=SHIFT)`).
4. Si hay iPhone: un USDZ por configuración, como `catalogo_usdz.py`.
5. Añadir los grupos y extras a la máquina en `lib/catalogo.js` y subir `V`.

## Cómo añadir o cambiar una máquina
1. `python3 step2glb.py máquina.step raw.glb` (pasa el STEP a malla con sus colores, en metros y con el eje Y hacia arriba).
2. Asignar los colores a acabados reales: por nombre de pieza (como la mesa) o por color del dibujo (como la encordadora). Ver `build_v2.py`.
3. `build_v3.py`: tono distinto por chapa, normales suavizadas a 25° y GLB final, sin nombres de piezas.
4. `glb2usdz.py` para iPhone.
5. Añadir la máquina a `MACHINES` en `lib/catalogo.js`, subir la versión `V` y subir el cambio a `main`.
Hace falta: `cadquery-ocp`, `trimesh`, `pygltflib` y `usd-core` (pip).

## Móviles probados
- Móvil de Vicente (Android, sin "Servicios de Google Play para RA" ni app Google): no admite realidad aumentada; usar el modo cámara.
- Móvil de su hija: la realidad aumentada funciona.
- Samsung Galaxy de su pareja: con Samsung Internet no funciona; probar en Chrome.

## Pendiente
- Que Vicente pruebe el modo cámara en su móvil y diga qué sensor sale abajo a la izquierda.
- Confirmar el cambio del travesaño trasero 40×40 de la mesa nueva: misma medida exterior, distinto detalle.
- Encordadora: pendiente llantas del halador en inox, casquillos de arriba de las patas delanteras y los 8 rodillos en negro. Hace falta el STEP de la encordadora (no está en el repo).
- Montar el cartucho para carga de red, el cono de entrada de red y el sinfín en la encordadora: hace falta el STEP del conjunto con ellos puestos, o su posición.
- Botón "Pedir presupuesto": poner WhatsApp o correo de SOMEGA (ahora lleva a la web).
- Más máquinas cuando haya STEP.
