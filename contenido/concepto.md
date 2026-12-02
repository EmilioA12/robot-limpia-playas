# Concepto y requisitos

## Problema y contexto

El proyecto aborda la recolección y separación de residuos sólidos en una superficie de arena, tomando como referencia la categoría **Robots Limpiadores de Playa del Torneo Mexicano de Robótica 2026**. En este escenario, latas pintadas representan dos tipos de residuos; el robot debe recogerlas, transportarlas y depositarlas según su clasificación.

El terreno irregular, los obstáculos y las diferencias de iluminación condicionan el diseño de la movilidad, la percepción y el mecanismo recolector. La documentación de esta etapa describe la solución elegida; sus capacidades se comprobarán mediante pruebas físicas.

## Objetivo general

Diseñar y fabricar una versión física de un robot limpia playas con hardware destinado a desplazarse sobre arena, detectar obstáculos, recolectar latas y distinguirlas por color para dirigirlas al depósito correspondiente. Para la entrega de Integración Mecatrónica, el prototipo se operará mediante control remoto por Bluetooth.

## Objetivos específicos

- Integrar una plataforma de orugas y comprobar su movilidad en arena.
- Incorporar el sensor infrarrojo E18-D80NK para detectar objetos; la respuesta de control que permitirá evadirlos debe implementarse y probarse.
- Implementar una rampa y un eje con cerdas que eleven las latas al girar.
- Transportar las latas en el compartimento interior del robot.
- Identificar las latas negras mate y las negras con franja amarilla mediante el sensor TCS230 situado sobre el compartimento.
- Dirigir cada tipo de lata al depósito rojo o verde, respectivamente; la integración de la clasificación y el mecanismo de descarga están pendientes.
- Controlar la entrega escolar desde Arduino Bluetooth mediante Bluetooth. El equipo reporta dos placas SuperMini ESP32-S3, pero el diagrama V8 muestra ESP32-C3 HW-466AB; el modelo instalado debe verificarse antes de confirmar el pinout.
- Registrar diseño, fabricación, conexiones, código y pruebas de la versión presentada.

## Alcance de la entrega

El equipo indica que debe fabricar **una versión física** con el hardware necesario para realizar las tareas de la competencia. En la entrega académica, el robot se controlará a distancia desde la aplicación Arduino Bluetooth.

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
| R03 | Retener las latas durante el transporte | Equipo | P03: contenido antes y después de un recorrido con giros | Dos latas ajustadas según el equipo; retención por ensayar |
| R04 | Alimentar el robot durante una secuencia completa | Equipo; rondas TMR de hasta 5 min | P04: duración, tensión y corriente bajo carga; meta académica por confirmar | Batería y consumo pendientes |
| R05 | Ejecutar órdenes de movimiento y paro por Bluetooth | Alcance académico | P05: comandos desde la aplicación, respuesta y pérdida de enlace | Aplicación indicada; confirmar placa, comandos y código |
| R06 | Documentar la construcción de una versión física reproducible | Equipo y evaluación | Revisar CAD, piezas, materiales, montaje, electrónica y firmware finales | En desarrollo |
| R07 | Operar en modo remoto durante la entrega | Equipo | P06: secuencia completa mediante Arduino Bluetooth | Modo definido; demostración pendiente |
| R08 | Detectar objetos y apoyar la evasión de obstáculos | Equipo y escenario TMR | P07: distancias, respuesta del sensor y maniobra; definir si interviene el operador o el programa | E18-D80NK reportado; estrategia y prueba pendientes |
| R09 | Distinguir latas negras de negras con franja amarilla | Equipo y modalidad con separación | P08: clasificación por tipo, orientación e iluminación | TCS230 reportado sobre el compartimento; calibración y prueba pendientes |
| R10 | Descargar cada tipo en su depósito correspondiente | Equipo y modalidad con separación | P09: tipo de lata, destino y permanencia tras descarga | Destinos definidos; mecanismo e integración pendientes |
| R11 | Caber inicialmente en 50 × 50 × 50 cm | Reglamento TMR, p. 3 | Medir el prototipo físico completo en posición inicial | Verificación física pendiente |
| R12 | Reconocer y evitar abandonar la zona de arena | Reglamento TMR, pp. 1, 3 y 5 | P10: identificación del borde y respuesta; hardware por definir | Requisito identificado, solución pendiente |

La detección de un obstáculo no demuestra por sí sola su evasión. El sensor infrarrojo E18-D80NK se destina a detectar objetos; la clasificación de color corresponde al TCS230. Ambos subsistemas necesitan integración y pruebas en el robot.

## Condiciones de referencia y restricciones

El reglamento describe una isla de arena de aproximadamente **11 × 5 m**, sobre una lona azul de **12 × 6 m**, con una franja exterior que representa el mar. La arena es de construcción, limpia y seca en la medida de lo posible; puede presentar montículos de **5 a 10 cm**. La iluminación es exterior y variable, y los obstáculos incluyen un maniquí, una silla y una sombrilla (p. 2).

Estos valores sirven como condiciones de referencia para diseñar ensayos; todavía no se ha demostrado que el prototipo los supere. Permanecen por definir el presupuesto, masa, dimensiones útiles del depósito, autonomía académica, distancia de detección y metas de desempeño de recolección y clasificación.

## Bocetos originales

<figure class="cover"><a href="assets/bocetos-originales.jpg"><img src="assets/bocetos-originales.jpg" alt="Bocetos originales del robot: base, vistas laterales y perspectiva con orugas, carrocería, rampa, eje con cerdas y motorreductor" loading="lazy"></a><figcaption>Bocetos aportados por el equipo el 1 de diciembre de 2026. Fecha de elaboración y autor individual pendientes de identificar.</figcaption></figure>

La lámina muestra la disposición de las orugas, la carrocería, la rampa frontal y el eje accionado por un motorreductor. Incluye anotaciones dimensionales de diseño inicial. Estas medidas se conservarán como antecedentes; las cotas de fabricación finales se documentarán con los planos y el CAD definitivo.

[Descargar bocetos originales](assets/bocetos-originales.jpg).

## Alternativas y selección

El equipo consideró **un coche con ruedas de gran diámetro y ancho, equipado con una garra para levantar las latas**. La solución seleccionada combina **orugas, rampa de barras y eje con cerdas**. La comparación siguiente es cualitativa y documenta la lógica del diseño; no corresponde a ensayos comparativos medidos.

| Aspecto | Alternativa considerada: ruedas y garra | Solución seleccionada: orugas y rampa con cerdas |
|---|---|---|
| Movilidad en arena | Ruedas grandes y anchas planteadas para moverse sobre arena | Orugas elegidas por el equipo para facilitar el desplazamiento; tracción y giros por validar |
| Captura de latas | Acercar la garra, sujetar la lata y elevarla | Hacer contacto frontal y elevar la lata mediante el giro de las cerdas entre las barras |
| Coordinación del mecanismo | Requiere coordinar aproximación, cierre, elevación y liberación de la garra | La elevación se obtiene mediante el eje giratorio y la rampa; su transferencia al depósito debe verificarse |
| Interacción con irregularidades | Depende del despeje y de la posición de la garra | Las barras separadas buscan dejar pasar arena y reducir el efecto de pala frente a montículos |
| Riesgos por evaluar | Sujeción de latas, alineación de la garra y movilidad sobre terreno irregular | Flexión de barras, atascos, paso de las cerdas, captura y retención de latas |

La justificación comunicada por el equipo se centra en la movilidad por orugas y en una rampa abierta que limite la superficie sólida que se enfrenta a la arena. Las cerdas pasan entre las barras y elevan las latas hacia el compartimento. No se dispone de medidas de costo, consumo, velocidad o desempeño que permitan afirmar superioridad cuantitativa sobre la alternativa con ruedas y garra.

El **sensor infrarrojo E18-D80NK** se destina a detectar objetos. El **sensor TCS230**, colocado sobre el compartimento, se utilizará para identificar el tipo de lata y decidir el depósito de destino. Su calibración, la comunicación de la clasificación y la acción de descarga están por integrar. La entrega académica se controla por Bluetooth con Arduino Bluetooth; el modelo físico de las placas requiere confirmar la discrepancia entre la descripción del equipo (ESP32-S3) y el diagrama V8 (ESP32-C3).

## Referencias

[Reglamento TMR 2026 aportado por el equipo](assets/reglamento-tmr-2026.pdf): páginas impresas 1–5 (la portada no lleva número). Información de proyecto y bocetos comunicados por el equipo el 1 de diciembre de 2026.
