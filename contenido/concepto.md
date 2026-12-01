# Concepto y requisitos

## Problema y contexto

El proyecto aborda la recolección y separación de residuos sólidos en una superficie de arena, tomando como referencia la categoría **Robots Limpiadores de Playa del Torneo Mexicano de Robótica 2026**. En este escenario, latas pintadas representan dos tipos de residuos; el robot debe recogerlas, transportarlas y depositarlas según su clasificación.

El terreno irregular, los obstáculos y las diferencias de iluminación condicionan el diseño de la movilidad, la percepción y el mecanismo recolector. La documentación de esta etapa describe la solución elegida; sus capacidades se comprobarán mediante pruebas físicas.

## Objetivo general

Diseñar, fabricar e integrar una versión física de un robot limpia playas con hardware orientado al desplazamiento sobre arena, detección de obstáculos, recolección de latas y clasificación para su depósito, y demostrar su operación mediante control remoto por Bluetooth en la entrega de Integración Mecatrónica.

## Objetivos específicos

- Integrar una plataforma de orugas y comprobar su movilidad en arena.
- Incorporar un sensor infrarrojo para detectar objetos y definir su intervención en la evasión de obstáculos.
- Implementar una rampa y un eje con cerdas que eleven las latas al girar.
- Transportar las latas en el compartimento interior del robot.
- Preparar las funciones de identificación de color y descarga en los depósitos correspondientes; componentes y mecanismo pendientes de especificar.
- Controlar la entrega escolar desde Arduino Bluetooth, mediante el Bluetooth de la placa mini ESP32; variante exacta y protocolo por confirmar.
- Registrar diseño, fabricación, conexiones, código y pruebas de la versión presentada.

## Alcance de la entrega

El equipo indica que se solicita **una versión física**, con hardware orientado a resolver las tareas de la competencia. La operación de este proyecto será **teleoperada**, mediante una aplicación denominada Arduino Bluetooth.

El reglamento TMR exige un robot **autónomo**, sin comunicación directa con teléfonos, computadoras o dispositivos externos durante la prueba (p. 3 del documento). Por tanto, el control Bluetooth corresponde a la demostración académica y la autonomía queda fuera de la implementación confirmada para esta entrega. La preparación del hardware no equivale por sí sola a estar listo para competir.

## Clasificación de los residuos

| Apariencia de la lata | Residuo representado | Destino previsto por el equipo |
|---|---|---|
| Negro mate | Inorgánico | Depósito rojo del escenario |
| Negro mate con franja amarilla horizontal en el 25 % inferior | Orgánico | Depósito verde del escenario |

En la modalidad con separación, el reglamento describe **15 latas negras y 5 negras con franja amarilla**, vacías, de **355 ml**. Los depósitos son aros de **75 cm de diámetro y 10 cm de alto** (p. 2). Son elementos externos del escenario; se distinguen del compartimento de almacenamiento dentro del robot.

La tabla de puntuación permite también depositar una lata negra-amarilla en el aro rojo con menor puntuación; el objetivo de este diseño es realizar la separación indicada arriba. La página 5 contiene una denominación contradictoria del depósito verde en un párrafo: aquí se sigue la definición de la página 2 y la tabla de puntuación de la página 5, coherentes con la indicación del equipo.

## Requisitos y verificación

| ID | Requisito | Origen | Cómo se verificará | Estado |
|---|---|---|---|---|
| R01 | Desplazarse sobre arena mediante orugas | Equipo y escenario TMR | Ensayo P01: recorrido, tiempo y atascos; incluir 30 s de actividad sin atasco como referencia TMR | Hardware elegido; prueba pendiente |
| R02 | Recoger latas con la rampa y el eje de cerdas | Equipo | P02: latas colocadas, elevadas y recogidas; registrar atascos | Funcionamiento descrito; prueba pendiente |
| R03 | Retener las latas durante el transporte | Equipo | P03: contenido antes y después de un recorrido con giros | Capacidad y retención por medir |
| R04 | Alimentar el robot durante una secuencia completa | Equipo; rondas TMR de hasta 5 min | P04: duración, tensión y corriente bajo carga; meta académica por confirmar | Batería y consumo pendientes |
| R05 | Ejecutar órdenes de movimiento y paro por Bluetooth | Alcance académico | P05: comandos desde la aplicación, respuesta y pérdida de enlace | Placa y aplicación indicadas; código pendiente |
| R06 | Documentar la construcción de una versión física reproducible | Equipo y evaluación | Revisar CAD, piezas, materiales, montaje, electrónica y firmware finales | En desarrollo |
| R07 | Operar en modo remoto durante la entrega | Equipo | P06: secuencia completa mediante Arduino Bluetooth | Modo definido; demostración pendiente |
| R08 | Detectar objetos y apoyar la evasión de obstáculos | Equipo y escenario TMR | P07: distancias, respuesta del sensor y maniobra; definir si interviene el operador o el programa | Sensor infrarrojo indicado; modelo y lógica pendientes |
| R09 | Distinguir latas negras de negras con franja amarilla | Equipo y modalidad con separación | P08: clasificación por tipo, orientación e iluminación | Método y sensor pendientes |
| R10 | Descargar cada tipo en su depósito correspondiente | Equipo y modalidad con separación | P09: tipo de lata, destino y permanencia tras descarga | Mecanismo pendiente |
| R11 | Caber inicialmente en 50 × 50 × 50 cm | Reglamento TMR, p. 3 | Medir el prototipo físico completo en posición inicial | Verificación física pendiente |
| R12 | Reconocer y evitar abandonar la zona de arena | Reglamento TMR, pp. 1, 3 y 5 | P10: identificación del borde y respuesta; hardware por definir | Requisito identificado, solución pendiente |

La detección de un obstáculo no demuestra por sí sola su evasión. Del mismo modo, el sensor infrarrojo indicado para objetos no se considera un sistema de clasificación de color sin especificación y pruebas.

## Condiciones de referencia y restricciones

El reglamento describe una isla de arena de aproximadamente **11 × 5 m**, sobre una lona azul de **12 × 6 m**, con una franja exterior que representa el mar. La arena es de construcción, limpia y seca en la medida de lo posible; puede presentar montículos de **5 a 10 cm**. La iluminación es exterior y variable, y los obstáculos incluyen un maniquí, una silla y una sombrilla (p. 2).

Estos valores sirven como condiciones de referencia para diseñar ensayos; todavía no se ha demostrado que el prototipo los supere. Permanecen por definir el presupuesto, masa, capacidad del depósito, autonomía académica, distancia de detección y metas de desempeño de recolección y clasificación.

## Bocetos originales

<figure class="cover"><a href="assets/bocetos-originales.jpg"><img src="assets/bocetos-originales.jpg" alt="Bocetos originales del robot: base, vistas laterales y perspectiva con orugas, carrocería, rampa, eje con cerdas y motorreductor" loading="lazy"></a><figcaption>Bocetos aportados por el equipo el 1 de diciembre de 2026. Fecha de elaboración y autor individual pendientes de identificar.</figcaption></figure>

La lámina muestra la disposición de las orugas, la carrocería, la rampa frontal y el eje accionado por un motorreductor. Incluye anotaciones dimensionales de diseño inicial. Estas medidas se conservarán como antecedentes; las cotas de fabricación finales se documentarán con los planos y el CAD definitivo.

[Descargar bocetos originales](assets/bocetos-originales.jpg).

## Selección de la solución

| Decisión confirmada | Justificación aportada por el equipo | Aspecto que falta comprobar |
|---|---|---|
| Orugas | Se eligen para facilitar el desplazamiento sobre arena | Tracción, giros, desniveles y atascos |
| Rampa y eje con cerdas | El giro de las cerdas eleva las latas por la rampa | Transferencia al compartimento y confiabilidad de captura |
| Sensor infrarrojo | Se incorpora para detectar objetos y apoyar la evasión | Alcance, respuesta bajo iluminación exterior y maniobra |
| Mini ESP32 y Arduino Bluetooth | Permiten plantear el mando remoto de la entrega académica | Variante de placa, compatibilidad Bluetooth y comandos |

La solución seleccionada y sus razones iniciales están documentadas. **B03 sigue parcial:** aún falta explicar qué alternativas se consideraron realmente y presentar una comparación técnica. No se atribuyen al equipo opciones descartadas que no ha comunicado.

## Referencias

[Reglamento TMR 2026 aportado por el equipo](assets/reglamento-tmr-2026.pdf): páginas impresas 1–5 (la portada no lleva número). Información de proyecto y bocetos comunicados por el equipo el 1 de diciembre de 2026.
