# Concepto y requisitos

## Problema y contexto

En nuestro proyecto abordamos la recolección y separación de residuos sólidos sobre arena, tomando como referencia la categoría **Robots Limpiadores de Playa del Torneo Mexicano de Robótica 2026**. En este escenario, las latas pintadas representan dos tipos de residuos; buscamos recogerlas, transportarlas y depositarlas según su clasificación.

Consideramos el terreno irregular, los obstáculos y las diferencias de iluminación al diseñar la movilidad, la percepción y la recolección. En esta sección describimos la solución que elegimos; comprobaremos sus capacidades mediante pruebas físicas.

## Objetivo general

Diseñamos y fabricamos una versión física de un robot limpia playas con hardware destinado a desplazarse sobre arena, detectar obstáculos, recolectar latas y distinguirlas por color para dirigirlas al depósito correspondiente. Para la entrega de Integración Mecatrónica, operaremos el prototipo mediante control remoto por Bluetooth.

## Objetivos específicos

- Integrar una plataforma de orugas y comprobar su movilidad en arena.
- Incorporamos el sensor infrarrojo E18-D80NK para detectar objetos; aún debemos implementar y probar la respuesta de control para evadirlos.
- Implementamos una rampa y un eje con cerdas que elevan las latas al girar.
- Transportamos las latas en el compartimento interior del robot.
- Buscamos identificar las latas negras mate y las negras con franja amarilla mediante el sensor TCS230 situado sobre el compartimento.
- Dirigiremos cada tipo de lata al depósito rojo o verde, respectivamente; todavía debemos integrar la clasificación y el mecanismo de descarga.
- Controlaremos la entrega escolar desde Arduino Bluetooth mediante Bluetooth LE y las dos placas SuperMini ESP32-S3 que utilizamos.
- Registramos el diseño, la fabricación, las conexiones, el código y las pruebas de la versión presentada.

## Alcance de la entrega

Fabricamos **una versión física** con el hardware necesario para realizar las tareas de la competencia. En la entrega académica, controlaremos el robot a distancia desde la aplicación Arduino Bluetooth.

Según el reglamento TMR, debemos desarrollar un robot **autónomo**, sin comunicación directa con teléfonos, computadoras o dispositivos externos durante la prueba (p. 3 del documento). Por tanto, usaremos el control Bluetooth para la demostración académica; la autonomía queda fuera de la implementación confirmada para esta entrega. Preparar el hardware no significa que ya estemos listos para competir.

## Clasificación de los residuos

| Apariencia de la lata | Residuo representado | Destino que definimos |
|---|---|---|
| Negro mate | Inorgánico | Depósito rojo del escenario |
| Negro mate con franja amarilla horizontal en el 25 % inferior | Orgánico | Depósito verde del escenario |

En la modalidad con separación, el reglamento describe **15 latas negras y 5 negras con franja amarilla**, vacías, de **355 ml**. Los depósitos son aros de **75 cm de diámetro y 10 cm de alto** (p. 2). Son elementos externos del escenario; se distinguen del compartimento de almacenamiento dentro del robot.

Al revisar la tabla de puntuación, observamos que también permite depositar una lata negra-amarilla en el aro rojo con menor puntuación; con nuestro diseño buscamos realizar la separación indicada arriba. En la página 5 encontramos una denominación contradictoria del depósito verde en un párrafo; seguimos la definición de la página 2 y la tabla de puntuación de la página 5, que coinciden con lo que indicamos.

## Requisitos y verificación

| ID | Requisito | Origen | Cómo se verificará | Estado |
|---|---|---|---|---|
| R01 | Desplazarse sobre arena mediante orugas | Equipo y escenario TMR | Ensayo P01: recorrido, tiempo y atascos; incluir 30 s de actividad sin atasco como referencia TMR | Hardware elegido; prueba pendiente |
| R02 | Recoger latas con la rampa y el eje de cerdas | Equipo | P02: latas colocadas, elevadas y recogidas; registrar atascos | Funcionamiento descrito; prueba pendiente |
| R03 | Retener las latas durante el transporte | Nuestro diseño | P03: contenido antes y después de un recorrido con giros | Reportamos que caben dos latas ajustadas; debemos ensayar la retención |
| R04 | Alimentar el robot durante una secuencia completa | Nuestro proyecto; rondas TMR de hasta 5 min | P04: duración, tensión y corriente bajo carga; debemos confirmar la meta académica | Debemos medir la autonomía y el consumo de la batería |
| R05 | Ejecutar órdenes de movimiento y paro por Bluetooth | Alcance académico | P05: comandos desde la aplicación, respuesta y pérdida de enlace | Aplicación indicada; confirmar placa, comandos y código |
| R06 | Documentar la construcción de una versión física reproducible | Equipo y evaluación | Revisar CAD, piezas, materiales, montaje, electrónica y firmware finales | En desarrollo |
| R07 | Operar en modo remoto durante la entrega | Equipo | P06: secuencia completa mediante Arduino Bluetooth | Modo definido; demostración pendiente |
| R08 | Detectar objetos y apoyar la evasión de obstáculos | Equipo y escenario TMR | P07: distancias, respuesta del sensor y maniobra; definir si interviene el operador o el programa | E18-D80NK reportado; estrategia y prueba pendientes |
| R09 | Distinguir latas negras de negras con franja amarilla | Equipo y modalidad con separación | P08: clasificación por tipo, orientación e iluminación | TCS230 reportado sobre el compartimento; calibración y prueba pendientes |
| R10 | Descargar cada tipo en su depósito correspondiente | Equipo y modalidad con separación | P09: tipo de lata, destino y permanencia tras descarga | Destinos definidos; mecanismo e integración pendientes |
| R11 | Caber inicialmente en 50 × 50 × 50 cm | Reglamento TMR, p. 3 | Medir el prototipo físico completo en posición inicial | Verificación física pendiente |
| R12 | Reconocer y evitar abandonar la zona de arena | Reglamento TMR, pp. 1, 3 y 5 | P10: identificación del borde y respuesta; hardware por definir | Requisito identificado, solución pendiente |

No asumimos que detectar un obstáculo significa que ya podemos evadirlo. Destinamos el sensor infrarrojo E18-D80NK a detectar objetos y el TCS230 a clasificar el color. Aún debemos integrar y probar ambos subsistemas en el robot.

## Condiciones de referencia y restricciones

Tomamos del reglamento la descripción de una isla de arena de aproximadamente **11 × 5 m**, sobre una lona azul de **12 × 6 m**, con una franja exterior que representa el mar. También consideramos que la arena es de construcción, limpia y seca en la medida de lo posible, y puede presentar montículos de **5 a 10 cm**. Para diseñar las pruebas tenemos en cuenta la iluminación exterior variable y los obstáculos indicados: un maniquí, una silla y una sombrilla (p. 2).

Usaremos estos valores como condiciones de referencia para diseñar ensayos; todavía no hemos demostrado que nuestro prototipo los supere. Aún debemos definir el presupuesto, la masa, las dimensiones útiles del depósito, la autonomía académica, la distancia de detección y las metas de desempeño de recolección y clasificación.

## Bocetos originales

<figure class="cover"><a href="assets/bocetos-originales.jpg"><img src="assets/bocetos-originales.jpg" alt="Bocetos originales del robot: base, vistas laterales y perspectiva con orugas, carrocería, rampa, eje con cerdas y motorreductor" loading="lazy"></a><figcaption>Estos son los bocetos que aportamos el 1 de diciembre de 2026. Aún debemos identificar la fecha de elaboración y el autor individual.</figcaption></figure>

En la lámina mostramos la disposición de las orugas, la carrocería, la rampa frontal y el eje accionado por un motorreductor. Anotamos dimensiones de diseño inicial. Conservaremos estas medidas como antecedentes y documentaremos las cotas finales de fabricación con nuestros planos y el CAD definitivo.

[Descargar bocetos originales](assets/bocetos-originales.jpg).

## Alternativas y selección

Consideramos **un coche con ruedas de gran diámetro y ancho, equipado con una garra para levantar las latas**. Elegimos una solución que combina **orugas, rampa de barras y eje con cerdas**. La comparación siguiente es cualitativa y explica nuestra lógica de diseño; no corresponde a ensayos comparativos medidos.

| Aspecto | Alternativa considerada: ruedas y garra | Solución seleccionada: orugas y rampa con cerdas |
|---|---|---|
| Movilidad en arena | Consideramos ruedas grandes y anchas para movernos sobre arena | Elegimos orugas para facilitar el desplazamiento; aún debemos validar la tracción y los giros |
| Captura de latas | Acercar la garra, sujetar la lata y elevarla | Hacer contacto frontal y elevar la lata mediante el giro de las cerdas entre las barras |
| Coordinación del mecanismo | Requiere coordinar aproximación, cierre, elevación y liberación de la garra | La elevación se obtiene mediante el eje giratorio y la rampa; su transferencia al depósito debe verificarse |
| Interacción con irregularidades | Depende del despeje y de la posición de la garra | Las barras separadas buscan dejar pasar arena y reducir el efecto de pala frente a montículos |
| Riesgos por evaluar | Sujeción de latas, alineación de la garra y movilidad sobre terreno irregular | Flexión de barras, atascos, paso de las cerdas, captura y retención de latas |

Justificamos nuestra elección por la movilidad con orugas y por una rampa abierta que limita la superficie sólida que se enfrenta a la arena. Hacemos pasar las cerdas entre las barras para elevar las latas hacia el compartimento. Aún no contamos con mediciones de costo, consumo, velocidad o desempeño para afirmar que nuestra solución supera cuantitativamente la alternativa con ruedas y garra.

Usamos el **sensor infrarrojo E18-D80NK** para detectar objetos. Colocamos el **sensor TCS230** sobre el compartimento para identificar el tipo de lata y decidir su depósito de destino. Aún debemos calibrarlo e integrar la comunicación de la clasificación y la descarga. Controlaremos la entrega académica desde Arduino Bluetooth mediante nuestras placas SuperMini ESP32-S3.

## Referencias

[Reglamento TMR 2026 que usamos como referencia](assets/reglamento-tmr-2026.pdf): páginas impresas 1–5 (la portada no lleva número). Comunicamos la información del proyecto y compartimos los bocetos el 1 de diciembre de 2026.
