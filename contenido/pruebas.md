# Integración y pruebas

El reporte de integración recibido el **2 de diciembre de 2026** contiene resultados de cuatro ensayos y fotografías del prototipo. Los datos no registrados se mantienen como tales; los resultados de banco no se presentan como validación en arena.

<div class="notice"><strong>Control de versiones:</strong> el reporte contiene referencias a ESP32-C3, regulador HW-064, chasis PETG y dos motorreductores en el rodillo. Esas menciones contradicen la configuración vigente confirmada por el equipo: dos SuperMini ESP32-S3, XL4015, estructura PLA y un motorreductor amarillo para el recolector. La tabla conserva los resultados y condiciones anotados, pero no usa esas referencias antiguas para describir el hardware actual.</div>

## Resultados reportados

| Fecha | Prueba y condición | Resultado comunicado | Alcance y limitaciones |
|---|---|---|---|
| 21 oct 2026 | Prototipo inicial; desplazamiento en arena exterior | **Fallida:** no avanzó. El reporte atribuye el resultado a motores de 0.2 N·m frente a aproximadamente 1 N·m requerido. | No se registraron duración ni distancia. Los valores de par se conservan como los reporta el equipo; falta identificar y respaldar cómo se midieron. |
| 1 dic 2026 | Rodillo en mesa; intento de levantar una lata | **Fallida:** las cerdas no sujetaron suficientemente la lata. Se reporta que se agregaron más cerdas ese día. | No se registró duración ni número de repeticiones. |
| 1 dic 2026 | Motores de oruga en banco; mando direccional desde la aplicación | **Exitosa:** el reporte indica respuesta de los motores a las órdenes adelante, atrás y giro. | Prueba en banco, no demuestra movilidad sobre arena. El reporte menciona un video por separado que no está incorporado. |
| 2 dic 2026 | Rodillo corregido en mesa; una lata de aluminio | **Exitosa:** el reporte indica que el rodillo tomó una lata y la llevó hacia la tolva. | Prueba de captura individual; no demuestra el ciclo completo ni clasificación o descarga. |

El reporte indica capacidad de **dos latas** en la tolva. No presenta mediciones de velocidad, autonomía, consumo eléctrico ni masa de arena recolectada. Tampoco documenta un video continuo de desplazamiento, captura y almacenamiento, ni una prueba de clasificación por color. La comparación formal entre versiones no aplica todavía: el documento indica que se construyó una sola versión completa y trata el ensayo inicial en arena como antecedente, no como una versión comparable.

### Fotografías del reporte

<figure class="cover"><img src="assets/evidencias/cableado-en-tolva.jpg" alt="Cableado instalado dentro de la tolva del prototipo" loading="lazy"><figcaption>Cableado dentro de la tolva, según el reporte de integración. La fotografía es evidencia del montaje, no un esquema eléctrico ni confirmación de los componentes actuales.</figcaption></figure>

<figure class="cover"><img src="assets/evidencias/prueba-control-orugas.jpg" alt="Fotograma de una prueba de control de las orugas mediante teléfono" loading="lazy"><figcaption>Fotograma del control direccional en banco incluido en el reporte. El video original se menciona como archivo separado y no fue recibido para publicarlo.</figcaption></figure>

[Consultar el reporte completo de integración y pruebas](assets/evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf).

## Plan de validación pendiente

Los siguientes son protocolos adicionales para completar la evaluación. Fijar primero requisitos y criterios de aceptación; conservar tanto éxitos como fallas.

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

No mezclar ensayos con residuos o superficies diferentes sin identificarlo. Definir repeticiones y reportar dispersión cuando existan varias mediciones.

## Evidencia e integración

Para B25 fotografiar fijaciones, cableado y alimentación en el robot. Para B26 vincular entradas y salidas con acciones observables. Para B27 demostrar cada modo exigido. Para B28 registrar una secuencia completa que incluya desplazamiento, captura y retención según el alcance aprobado.

Usar el [formato de registro de prueba](assets/registro_prueba.md) y la [tabla de resultados](assets/resultados_pruebas.csv). Cada resultado debe enlazar un archivo real o un video accesible, fecha, operador y revisión del robot y del firmware.

## Comparación de versiones — B29

| Variable común | Versión física 1 | Versión física 2 u otra requerida |
|---|---|---|
| Identificador y materiales | Pendiente | Pendiente |
| Tiempo y dificultad de fabricación | Pendiente | Pendiente |
| Ensamblaje y ajustes | Pendiente | Pendiente |
| Masa y dimensiones | Pendiente | Pendiente |
| Recolección, movilidad y consumo | Pendiente | Pendiente |

El equipo confirma que se solicita una versión física. La rúbrica contiene B29, comparación de versiones: se documentarán las iteraciones reales si existen y se aclarará su aplicación con los docentes; no se inventará otra versión.

## Ensayos derivados del alcance y del reglamento

Los siguientes ensayos complementan P01–P06. Son un plan, no resultados obtenidos.

| ID | Función | Datos a registrar |
|---|---|---|
| P07 | Detección y evasión de objetos | Distancia, iluminación, señal infrarroja, intervención del operador o del programa y contacto con obstáculo |
| P08 | Clasificación | Tipo de lata, orientación, iluminación, clase detectada y aciertos; TCS230 reportado sobre el compartimento |
| P09 | Descarga | Tipo de lata, depósito de destino, mecanismo empleado y permanencia tras la entrega |
| P10 | Borde del escenario | Detección de la transición arena/lona y respuesta; hardware pendiente |

Como referencia TMR, considerar 30 s de actividad sin atascarse, rondas de hasta 5 min, latas vacías de 355 ml y arena irregular. Las dimensiones máximas iniciales de 50 × 50 × 50 cm deben comprobarse en el prototipo físico completo. Registrar qué condiciones de competencia se reprodujeron realmente.

## Validación del recolector de barras y cerdas

- Probar frente a irregularidades y montículos: registrar acumulación de arena, flexión de barras, atascos y levantamiento del frente. La reducción de resistencia es una intención de diseño aún no medida.
- Verificar el giro de las cerdas hacia arriba de la rampa, su paso entre barras y las holguras en todo el recorrido.
- Ensayar una lata y dos latas ajustadas; registrar ingreso, retención y acceso para descarga.
- Probar detección de color con diferentes orientaciones, iluminación y posible oclusión entre dos latas.
- Medir la estructura terminada y comprobar correspondencia del eje físico de 200 mm con su archivo individual; resolver la diferencia con el ensamble de referencia.
