# Integración y pruebas

En el reporte de integración que recibimos el **2 de diciembre de 2026** documentamos cuatro ensayos y fotografías del prototipo. Mantenemos como no registrados los datos que no medimos y no presentamos los resultados de banco como validación en arena.

<div class="notice"><strong>Control de versiones:</strong> en el reporte aparecen referencias a ESP32-C3, regulador HW-064, chasis PETG y dos motorreductores en el rodillo. Esas menciones no corresponden a la configuración que confirmamos: dos SuperMini ESP32-S3, XL4015, estructura PLA y un motorreductor amarillo para el recolector. Conservamos en la tabla los resultados y las condiciones anotados, pero no usamos esas referencias antiguas para describir nuestro hardware actual.</div>

## Resultados reportados

| Fecha | Prueba y condición | Resultado comunicado | Alcance y limitaciones |
|---|---|---|---|
| 21 oct 2026 | Prototipo inicial; desplazamiento en arena exterior | **Fallida:** no logramos avanzar. En el reporte atribuimos el resultado a motores de 0.2 N·m frente a aproximadamente 1 N·m requerido. | No registramos duración ni distancia. Conservamos los valores de par tal como los anotamos; aún debemos identificar y respaldar cómo los medimos. |
| 1 dic 2026 | Rodillo en mesa; intento de levantar una lata | **Fallida:** nuestras cerdas no sujetaron suficientemente la lata. Reportamos que agregamos más cerdas ese día. | No registramos duración ni número de repeticiones. |
| 1 dic 2026 | Motores de oruga en banco; mando direccional desde la aplicación | **Exitosa:** reportamos que los motores respondieron a las órdenes adelante, atrás y giro. | La prueba en banco no demuestra movilidad sobre arena. Mencionamos un video por separado que aún no hemos incorporado. |
| 2 dic 2026 | Rodillo corregido en mesa; una lata de aluminio | **Exitosa:** reportamos que el rodillo tomó una lata y la llevó hacia la tolva. | Probamos la captura individual; aún no demostramos el ciclo completo, la clasificación ni la descarga. |

Reportamos una capacidad de **dos latas** en la tolva. Todavía no medimos la velocidad, la autonomía, el consumo eléctrico ni la masa de arena recolectada. Tampoco registramos un video continuo de desplazamiento, captura y almacenamiento, ni una prueba de clasificación por color. Aún no podemos comparar formalmente las versiones: construimos una sola versión completa y tratamos el ensayo inicial en arena como antecedente, no como una versión comparable.

### Fotografías del reporte

<figure class="cover"><img src="assets/evidencias/cableado-en-tolva.jpg" alt="Cableado instalado dentro de la tolva del prototipo" loading="lazy"><figcaption>Fotografiamos el cableado dentro de la tolva. Esta imagen documenta el montaje; no es un esquema eléctrico ni confirma los componentes que utilizamos actualmente.</figcaption></figure>

<figure class="cover"><img src="assets/evidencias/prueba-control-orugas.jpg" alt="Fotograma de una prueba de control de las orugas mediante teléfono" loading="lazy"><figcaption>Incluimos este fotograma del control direccional en banco. Mencionamos el video original como archivo separado, pero aún no lo incorporamos al sitio.</figcaption></figure>

[Consultar el reporte completo de integración y pruebas que preparamos](assets/evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf).

## Plan de validación pendiente

Proponemos los siguientes protocolos para completar la evaluación. Antes de probar, fijaremos los requisitos y criterios de aceptación; registraremos tanto los éxitos como las fallas.

## Plan de validación

| ID | Objetivo | Procedimiento propuesto | Datos mínimos |
|---|---|---|---|
| P01 | Movilidad en arena | Recorrer distancia marcada sobre la superficie acordada | Distancia, tiempo, masa, condición de arena, atascos |
| P02 | Recolección | Distribuir una cantidad conocida de residuos y ejecutar un recorrido | Tipo, tamaño, colocados, recogidos, pérdidas, arena arrastrada |
| P03 | Retención | Recorrer y girar después de recoger residuos | Contenido inicial y final, derrames |
| P04 | Energía y duración | Operar con carga representativa y registrar variables | Tensión, corriente, tiempo, temperatura si se mide |
| P05 | Paro | Activar el paro durante las acciones definidas | Estado inicial, tiempo/distancia de detención, evidencia |
| P06 | Modos e integración | Ejecutar el modo remoto por Bluetooth y una secuencia completa | Configuración, entradas, acciones, resultado y versión |

## Métricas propuestas

- Eficiencia de recolección por cantidad = 100 × residuos recuperados / residuos colocados. No calcular si no se colocaron residuos.
- Velocidad media = distancia recorrida / tiempo. Registrar cómo se mide la distancia.
- Retención = 100 × residuos conservados / residuos cargados inicialmente.
- Arena arrastrada: registrar masa separada de arena y de residuos, si se dispone de medios para medirlas.

Identificaremos las diferencias entre ensayos con residuos o superficies distintas. Definiremos las repeticiones y reportaremos la dispersión cuando tengamos varias mediciones.

## Evidencia e integración

Para B25, fotografiamos las fijaciones, el cableado y la alimentación de nuestro robot. Para B26, vinculamos las entradas y salidas con acciones observables. Para B27, debemos demostrar cada modo exigido. Para B28, registraremos una secuencia completa de desplazamiento, captura y retención conforme al alcance aprobado.

Usaremos el [formato de registro de prueba](assets/registro_prueba.md) y la [tabla de resultados](assets/resultados_pruebas.csv). Enlazaremos cada resultado con un archivo real o un video accesible, su fecha y operador, y la revisión del robot y del firmware.

## Comparación de versiones — B29

| Variable común | Versión física 1 | Versión física 2 u otra requerida |
|---|---|---|
| Identificador y materiales | Pendiente | Pendiente |
| Tiempo y dificultad de fabricación | Pendiente | Pendiente |
| Ensamblaje y ajustes | Pendiente | Pendiente |
| Masa y dimensiones | Pendiente | Pendiente |
| Recolección, movilidad y consumo | Pendiente | Pendiente |

Confirmamos que debemos presentar una versión física. La rúbrica incluye B29, comparación de versiones: documentaremos las iteraciones reales que hayamos construido y aclararemos con los docentes cómo aplicar el criterio; no inventaremos otra versión.

## Ensayos derivados del alcance y del reglamento

Proponemos los siguientes ensayos para complementar P01–P06. Son un plan; todavía no los hemos realizado.

| ID | Función | Datos a registrar |
|---|---|---|
| P07 | Detección y evasión de objetos | Distancia, iluminación, señal infrarroja, intervención del operador o del programa y contacto con obstáculo |
| P08 | Clasificación | Tipo de lata, orientación, iluminación, clase detectada y aciertos; TCS230 reportado sobre el compartimento |
| P09 | Descarga | Tipo de lata, depósito de destino, mecanismo empleado y permanencia tras la entrega |
| P10 | Borde del escenario | Detección de la transición arena/lona y respuesta; hardware pendiente |

Tomaremos como referencia TMR 30 s de actividad sin atascarse, rondas de hasta 5 min, latas vacías de 355 ml y arena irregular. Debemos comprobar en el prototipo físico completo las dimensiones máximas iniciales de 50 × 50 × 50 cm. Registraremos qué condiciones de competencia reproducimos realmente.

## Validación del recolector de barras y cerdas

- Probaremos el mecanismo frente a irregularidades y montículos; registraremos la acumulación de arena, la flexión de las barras, los atascos y el levantamiento del frente. Aún no hemos medido la reducción de resistencia que buscamos con este diseño.
- Verificaremos el giro de las cerdas hacia arriba de la rampa, su paso entre las barras y las holguras durante todo el recorrido.
- Ensayaremos una lata y luego dos latas ajustadas; registraremos su ingreso, retención y acceso para la descarga.
- Probaremos la detección de color con diferentes orientaciones, condiciones de iluminación y posible oclusión entre dos latas.
- Mediremos la estructura terminada y comprobaremos si el eje físico de 200 mm corresponde a su archivo individual; también resolveremos su diferencia con el ensamble de referencia.
