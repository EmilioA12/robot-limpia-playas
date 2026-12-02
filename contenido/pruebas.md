# Integración y pruebas

**Todavía no hay resultados experimentales registrados.** Los siguientes son protocolos propuestos. Fijar primero requisitos y criterios de aceptación; conservar tanto éxitos como fallas.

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
| P08 | Clasificación | Tipo de lata, orientación, iluminación, clase detectada y aciertos; sensor sobre el compartimento, modelo pendiente |
| P09 | Descarga | Tipo de lata, depósito de destino, mecanismo empleado y permanencia tras la entrega |
| P10 | Borde del escenario | Detección de la transición arena/lona y respuesta; hardware pendiente |

Como referencia TMR, considerar 30 s de actividad sin atascarse, rondas de hasta 5 min, latas vacías de 355 ml y arena irregular. Las dimensiones máximas iniciales de 50 × 50 × 50 cm deben comprobarse en el prototipo físico completo. Registrar qué condiciones de competencia se reprodujeron realmente.

## Validación del recolector de barras y cerdas

- Probar frente a irregularidades y montículos: registrar acumulación de arena, flexión de barras, atascos y levantamiento del frente. La reducción de resistencia es una intención de diseño aún no medida.
- Verificar el giro de las cerdas hacia arriba de la rampa, su paso entre barras y las holguras en todo el recorrido.
- Ensayar una lata y dos latas ajustadas; registrar ingreso, retención y acceso para descarga.
- Probar detección de color con diferentes orientaciones, iluminación y posible oclusión entre dos latas.
- Medir la estructura terminada y comprobar correspondencia del eje físico de 200 mm con su archivo individual; resolver la diferencia con el ensamble de referencia.
