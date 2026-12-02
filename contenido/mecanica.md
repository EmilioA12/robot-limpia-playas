# Diseño mecánico y CAD

## Estructura del robot

El equipo reporta una **estructura fabricada mediante impresión 3D en PLA**. En el conjunto también se utiliza un chasis de orugas con panel de aluminio de 2 mm, según la ficha del producto. Se distinguen así las piezas propias impresas del conjunto de movilidad. Los materiales individuales de la rampa y el eje se confirmarán en el registro de fabricación.

El robot integra una rampa de seis barras, un eje con cerdas de escoba y un compartimento interior. El equipo indica que este compartimento admite **dos latas ajustadas** y que el sensor de color se sitúa encima de él. Las tolerancias reales y la retención se verificarán en el prototipo.

## Fotografías del prototipo

<figure class="cover"><img src="assets/evidencias/ensamble-en-laboratorio.jpg" alt="Prototipo con carrocería, orugas y rampa recolectora en el laboratorio" loading="lazy"><figcaption>Prototipo integrado fotografiado en laboratorio. La imagen documenta la disposición general; no sustituye las cotas CAD ni una prueba de movilidad.</figcaption></figure>

<figure class="cover"><img src="assets/evidencias/foto-montaje-compartimento.jpeg" alt="Vista interior del compartimento, cableado y motorreductor amarillo" loading="lazy"><figcaption>Fotografía del montaje recibida el 2 de diciembre de 2026. Se aprecia el compartimento, las orugas, cableado y motorreductor amarillo; no se infieren conexiones ni referencias electrónicas a partir de la imagen.</figcaption></figure>

## Piezas y dimensiones del CAD

Las medidas siguientes se obtuvieron al importar los archivos STEP entregados el 2 de diciembre de 2026. Se expresan en milímetros y corresponden a la caja envolvente de cada pieza en sus ejes originales; no son mediciones de las piezas impresas.

| Pieza | Extensión X × Y × Z (mm) | Detalles comprobados en CAD |
|---|---|---|
| Carrocería | 190 × 200 × 120 | Una pieza sólida en el STEP |
| Base hueca | 138 × 72 × 20 | Una pieza sólida en el STEP |
| Rampa de barras | 116.26 × 190 × 70 | Seis barras; planos inclinados 35° respecto a horizontal |
| Eje recolector | 200 × 12 × 12 | Cuerpo cilíndrico principal Ø12 mm y 172 mm de longitud; extremo de apoyo Ø6 mm |

En la zona separada de la rampa, cada barra mide **10 mm de ancho** y el espacio libre entre barras contiguas es de **25 mm**, con paso entre centros de **35 mm**. El ancho total de 190 mm incluye la estructura de unión. La inclinación de 35° se comprobó en las caras planas de las barras, no se dedujo únicamente del nombre del archivo.

Los cuatro pares STEP/STL tienen cajas envolventes coincidentes con diferencia menor de 0.01 mm. STEP declara milímetros; STL no almacena unidades, por lo que se debe abrir como milímetros para mantener la escala correspondiente. Esta comprobación de dimensiones no certifica identidad topológica ni el estado físico de impresión.

## Catálogo de piezas

Las imágenes son **vistas geométricas generadas desde los STEP**, identificadas por pieza. Las fotografías reales de las piezas impresas se incorporarán cuando el equipo las entregue.

### Carrocería

<figure class="cover"><img src="assets/piezas/carroceria-cad.png" alt="Vista CAD de carrocería" loading="lazy"><figcaption>Carrocería · Vista CAD del archivo recibido. Fotografía de la pieza impresa pendiente.</figcaption></figure>

[Descargar STEP](assets/piezas/Carroceria_RC_190x200x120_v1.step) · [Descargar STL](assets/piezas/Carroceria_RC_190x200x120_v1.stl)

### Base hueca

<figure class="cover"><img src="assets/piezas/base-cad.png" alt="Vista CAD de base hueca" loading="lazy"><figcaption>Base hueca · Vista CAD del archivo recibido. Fotografía de la pieza impresa pendiente.</figcaption></figure>

[Descargar STEP](assets/piezas/Base_hueca_RC_138x72x20_v1.step) · [Descargar STL](assets/piezas/Base_hueca_RC_138x72x20_v1.stl)

### Rampa de seis barras

<figure class="cover"><img src="assets/piezas/rampa-cad.png" alt="Vista CAD de rampa de seis barras" loading="lazy"><figcaption>Rampa de seis barras · Vista CAD del archivo recibido. Fotografía de la pieza impresa pendiente.</figcaption></figure>

[Descargar STEP](assets/piezas/Rampa_peine_6_barras_35grados_v1.step) · [Descargar STL](assets/piezas/Rampa_peine_6_barras_35grados_v1.stl)

### Eje recolector de 200 mm

<figure class="cover"><img src="assets/piezas/eje-cad.png" alt="Vista CAD de eje recolector de 200 mm" loading="lazy"><figcaption>Eje recolector de 200 mm · Vista CAD del archivo recibido. Fotografía de la pieza impresa pendiente.</figcaption></figure>

[Descargar STEP](assets/piezas/Eje_recolector_200mm_v1.step) · [Descargar STL](assets/piezas/Eje_recolector_200mm_v1.stl)

## Chasis comercial de orugas

Datos de producto proporcionados por el equipo; aún faltan marca, modelo, enlace de adquisición y medición directa del conjunto comprado.

| Parámetro de producto | Valor comunicado |
|---|---|
| Dimensiones del producto, largo × ancho × alto | 7.6 × 6.42 × 2.36 pulgadas; aproximadamente 193.04 × 163.07 × 59.94 mm |
| Peso del producto | 0.47 kg |
| Material del panel | Aluminio de 2 mm |
| Tratamiento superficial | «Oxidación de chorro de arena», según la descripción proporcionada |

Estas dimensiones se registran como **medidas globales del producto**. No se presentan como cotas del panel de aluminio aislado ni como tamaño del robot completo. El peso de 0.47 kg corresponde al producto descrito, no al robot terminado.

| Característica | Rueda de conducción | Rueda de rodamiento |
|---|---|---|
| Material | Plástico | Plástico |
| Color descrito | Gris | Plateado |
| Tamaño comunicado | 50 × 33 mm | 50 × 35 mm |
| Apertura indicada en la ficha | M3 | M4 |
| Diámetro interior / acoplamiento indicado | Opciones 4 / 5 / 6 mm; opción instalada pendiente | No indicado |
| Tipo | Con conectores | No indicado |

Las designaciones M3/M4 y las medidas de las ruedas se transcriben de la información del equipo. No se infiere el diámetro de un taladro de paso ni se selecciona una variante de acoplamiento sin revisar la pieza real.

## Ensamble general de referencia

<div class="viewer"><iframe src="assets/visor.html" title="Visor 3D del ensamble de referencia del robot" loading="lazy"></iframe></div>

Arrastra para girar; usa la rueda para acercar; clic derecho para desplazar. En dispositivos táctiles, arrastra para girar y usa dos dedos para acercar.

El ensamble adjuntado como `Robot_recolector_ensamble_v1(5).step` coincide byte a byte con el ensamble recibido anteriormente. Contiene 65 sólidos y una caja envolvente de **280.58 × 230.00 × 185.40 mm** en sus ejes CAD.

**Diferencia entre revisiones:** el ensamble general conserva un eje representativo identificado como `D6_L230`, mientras que el STEP individual nuevo define un eje de **200 mm de longitud** con cuerpo principal de **Ø12 mm**. Se publican ambas fuentes sin modificar su geometría. El visor sigue mostrando el ensamble de referencia; no se presenta como ensamblaje final actualizado con la nueva pieza.

## Descargas y trazabilidad

- [Ensamble STEP de referencia](assets/Robot_recolector_ensamble_v1.step).
- [Reporte fotográfico y de pruebas recibido](assets/evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf). Algunas etiquetas de componentes y materiales del documento corresponden a una configuración anterior; las discrepancias se aclaran en [Electrónica](electronica.html) y [Pruebas](pruebas.html).
- [Inspección de las cuatro piezas, dimensiones y huellas SHA-256](assets/piezas/inspeccion-piezas.json).
- [Inspección del ensamble de referencia](assets/inspeccion.json).
- [Lista de materiales mecánicos](assets/bom_mecanica.csv).

El STEP conserva geometría de intercambio, pero no necesariamente el árbol paramétrico nativo. Permanecen pendientes los proyectos nativos cuando existan, los planos acotados, las fijaciones reales y la correspondencia de cada archivo con la pieza efectivamente impresa.
