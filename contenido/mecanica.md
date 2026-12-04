# 2. Diseño mecánico

## Configuración general

El robot se compone de un **chasis comercial de orugas** (panel de aluminio de 2 mm) sobre el que se montan cuatro piezas impresas en PLA: la **base**, la **carrocería con tolva**, la **rampa de barras** y el **eje de la escobilla**. El ensamble CAD mide **280.6 × 230.0 × 185.4 mm**, dentro del cubo de 500 mm que exige el reglamento TMR.

<div class="gallery contain">
<figure><img src="assets/modelo-cad.png" alt="Render del ensamble CAD del robot"><figcaption>Figura 4. Ensamble CAD de referencia.</figcaption></figure>
<figure><img src="assets/evidencias/prueba-recoleccion-lata.jpg" alt="Robot con una lata sobre la rampa frente a la escobilla"><figcaption>Figura 5. Prototipo con una lata sobre la rampa.</figcaption></figure>
</div>

| Elemento | Dimensión principal | Función |
|---|---|---|
| Ensamble completo | 280.6 × 230.0 × 185.4 mm | Envolvente del robot |
| Chasis de orugas | 193 × 163 × 60 mm · 0.47 kg | Movilidad y soporte de motores |
| Carrocería con tolva | 190 × 200 × 120 mm | Cubierta, tolva y soporte del eje |
| Base hueca | 138 × 72 × 20 mm | Unión entre el chasis y la carrocería |
| Rampa | 116.3 × 190 × 70 mm · 6 barras a 35° | Guía de la lata hacia la tolva |
| Eje de la escobilla | Ø12 × 200 mm (apoyo Ø6 × 10 mm; alojamiento doble D para el motor TT) | Soporte de las cerdas |

## Chasis y tracción

Cada oruga la mueve una rueda de conducción de Ø50 mm acoplada a un motorreductor de 12 V (170–350 rpm en vacío, según la variante). La velocidad teórica máxima, sin carga ni deslizamiento, es:

<p class="notice">v = π · D · n / 60 = π · 0.050 m · (170 a 350 rpm) / 60 ≈ <strong>0.45 a 0.92 m/s</strong></p>

En arena la velocidad real será menor por el deslizamiento de la oruga y la carga; se medirá en la prueba P-05. El giro es diferencial: una oruga avanza y la otra retrocede.

| Rueda | Material | Tamaño | Montaje |
|---|---|---|---|
| Conducción | Plástico | Ø50 × 33 mm | Eje de motor de 4, 5 o 6 mm; tornillo M3 |
| Rodamiento (tensora) | Plástico | Ø50 × 35 mm | Tornillo M4 |

## Mecanismo de recolección

<figure class="cover"><img src="assets/evidencias/motor-y-eje-recolector.jpg" alt="Motorreductor TT amarillo acoplado al eje negro de la escobilla"><figcaption>Figura 6. Motorreductor TT acoplado al eje de la escobilla.</figcaption></figure>

El eje gira sobre la rampa con haces de cerdas de escoba. En la zona de contacto las cerdas se mueven **hacia arriba de la rampa**: pasan entre las barras, empujan la lata por la pendiente de 35° y la dejan caer en la tolva.

| Parámetro | Valor | Criterio de diseño |
|---|---|---|
| Barras | 6 · ancho 8 mm en el tramo central (6.4 en la punta, 12 en la raíz) · espesor 8 mm | Rigidez suficiente en PLA y apoyo para la lata; la punta delgada entra bajo la lata |
| Separación libre | 27 mm (paso 35 mm) | Menor que el diámetro de la lata (≈ 66 mm): la lata siempre se apoya en al menos dos barras; la arena y las cerdas pasan |
| Montaje | Viga trasera de 12 mm y dos pestañas de 55 × 18 × 4 mm | Fijación a la carrocería |
| Inclinación | 35° | Pendiente que la escobilla puede vencer con la lata |
| Cerdas | Haces de 2 cerdas de escoba | Flexibles: se deforman al pasar entre barras sin trabar el eje |
| Accionamiento | Motorreductor TT, encendido/apagado | No requiere control de posición |

**Resultado.** En la primera prueba las cerdas no levantaron la lata por falta de agarre y se añadieron más haces al eje. Aun así, la lata no sube a la tolva (P-04). El mecanismo sí sube objetos ligeros como papel arrugado (P-05, [video](pruebas.html#resultados-de-pruebas)). Para levantar latas falta más empuje en la zona de contacto; las alternativas se listan en las [conclusiones](conclusiones.html#limitaciones-y-trabajo-futuro).

## Almacenamiento y sensor de color

La tolva es el volumen interior de la carrocería y admite **dos latas**. El sensor TCS230 se fija sobre la tolva, mirando hacia abajo, para leer el color de la lata almacenada. Una lata con franja amarilla refleja más rojo y verde que una negra; esa diferencia es la base de la clasificación (ver [software](software.html#protocolo-de-comandos)).

## Piezas diseñadas

Las cuatro piezas se diseñaron en CAD y se exportaron a STEP (editable, en mm) y STL (impresión).

<div class="gallery contain">
<figure><img src="assets/piezas/carroceria-cad.png" alt="Vista CAD de la carrocería"><figcaption>Carrocería · 190 × 200 × 120 mm · <a href="assets/piezas/Carroceria_RC_190x200x120_v1.step">STEP</a> · <a href="assets/piezas/Carroceria_RC_190x200x120_v1.stl">STL</a></figcaption></figure>
<figure><img src="assets/piezas/base-cad.png" alt="Vista CAD de la base hueca"><figcaption>Base hueca · 138 × 72 × 20 mm · <a href="assets/piezas/Base_hueca_RC_138x72x20_v1.step">STEP</a> · <a href="assets/piezas/Base_hueca_RC_138x72x20_v1.stl">STL</a></figcaption></figure>
<figure><img src="assets/piezas/rampa-cad.png" alt="Vista CAD de la rampa de seis barras"><figcaption>Rampa · 6 barras a 35° · <a href="assets/piezas/Rampa_peine_6_barras_35grados_v1.step">STEP</a> · <a href="assets/piezas/Rampa_peine_6_barras_35grados_v1.stl">STL</a></figcaption></figure>
<figure><img src="assets/piezas/eje-cad.png" alt="Vista CAD del eje de 200 mm"><figcaption>Eje · Ø12 × 200 mm · <a href="assets/piezas/Eje_recolector_200mm_v1.step">STEP</a> · <a href="assets/piezas/Eje_recolector_200mm_v1.stl">STL</a></figcaption></figure>
</div>

## Modelo 3D

<div class="viewer"><iframe src="assets/visor.html" title="Visor 3D del ensamble del robot" loading="lazy"></iframe></div>

Arrastrar para girar, rueda para acercar, clic derecho para desplazar. [Descargar ensamble STEP](assets/Robot_recolector_ensamble_v1.step) (65 sólidos). El ensamble conserva un eje de referencia de 230 mm; la pieza fabricada es la de 200 mm publicada arriba.

## Lista de materiales mecánicos

| ID | Componente | Cant. | Material | Dimensiones (mm) | Origen |
|---|---|---:|---|---|---|
| MEC-01 | Carrocería con tolva | 1 | PLA | 190 × 200 × 120 | Impresión 3D |
| MEC-02 | Base hueca | 1 | PLA | 138 × 72 × 20 | Impresión 3D |
| MEC-03 | Rampa de 6 barras | 1 | PLA | 116.3 × 190 × 70 | Impresión 3D |
| MEC-04 | Eje de la escobilla | 1 | PLA | Ø12 × 200 | Impresión 3D |
| MEC-05 | Cerdas de escoba | — | Polipropileno | Haces de 2 cerdas | Escoba comercial |
| MEC-06 | Chasis de orugas con panel | 1 | Aluminio 2 mm | 193 × 163 × 60 | Comercial |
| MEC-07 | Rueda de conducción | 2 | Plástico | Ø50 × 33 | Incluida con el chasis |
| MEC-08 | Rueda de rodamiento | — | Plástico | Ø50 × 35 | Incluida con el chasis |
| MEC-09 | Tornillería | — | Acero | M3 / M4 | Comercial |

[Descargar BOM mecánica (CSV)](assets/bom_mecanica.csv) · [Inspección dimensional de las piezas (JSON)](assets/piezas/inspeccion-piezas.json)

## Planos de fabricación

Los planos se generaron a partir de los STEP de cada pieza (proyección en tercer ángulo, cotas en mm, tolerancia general ±0.3 para impresión FDM). [Descargar los 5 planos en PDF](assets/planos/planos-robot-limpia-playas.pdf).

| Código | Plano | Escala | Medidas principales | Masa sólida en PLA* |
|---|---|---|---|---|
| RLP-00 | [Ensamble general](assets/planos/RLP-00-ensamble.svg) | 1:4 | 280.6 × 230 × 185.4 | — |
| RLP-01 | [Carrocería con tolva](assets/planos/RLP-01-carroceria.svg) | 1:3 | 190 × 200 × 120; pared 3, piso 5; frente a 55.2°, respaldo a 61.4° | 433 g |
| RLP-02 | [Base hueca](assets/planos/RLP-02-base.svg) | 1:1 | 138 × 72 × 20; pared 2; un extremo abierto | 63 g |
| RLP-03 | [Rampa de 6 barras](assets/planos/RLP-03-rampa.svg) | 1:2 | 116.26 × 190 × 70; barras a 35°, paso 35 | 95 g |
| RLP-04 | [Eje de la escobilla](assets/planos/RLP-04-eje.svg) | 1:1 | Ø12 × 200; alojamiento doble D Ø6.03 / 4.4 × 9 | 26 g |

\* Volumen CAD × 1.24 g/cm³ (100 % de relleno); la masa real depende del relleno usado.

<div class="gallery contain">
<figure><a href="assets/planos/RLP-01-carroceria.svg"><img src="assets/planos/RLP-01-carroceria.png" alt="Plano RLP-01 de la carrocería con vistas superior, lateral, posterior e isométrica"></a><figcaption>RLP-01 · Carrocería con tolva</figcaption></figure>
<figure><a href="assets/planos/RLP-02-base.svg"><img src="assets/planos/RLP-02-base.png" alt="Plano RLP-02 de la base hueca"></a><figcaption>RLP-02 · Base hueca</figcaption></figure>
<figure><a href="assets/planos/RLP-03-rampa.svg"><img src="assets/planos/RLP-03-rampa.png" alt="Plano RLP-03 de la rampa con detalle de la viga y pestañas"></a><figcaption>RLP-03 · Rampa de 6 barras a 35°</figcaption></figure>
<figure><a href="assets/planos/RLP-04-eje.svg"><img src="assets/planos/RLP-04-eje.png" alt="Plano RLP-04 del eje con vista del alojamiento doble D y detalles de los extremos"></a><figcaption>RLP-04 · Eje de la escobilla</figcaption></figure>
</div>

<figure class="diagram"><a href="assets/planos/RLP-00-ensamble.svg"><img src="assets/planos/RLP-00-ensamble.png" alt="Plano de ensamble general con lista de piezas"></a><figcaption>RLP-00 · Ensamble general con lista de piezas.</figcaption></figure>
