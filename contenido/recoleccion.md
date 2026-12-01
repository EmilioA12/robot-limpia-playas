# Sistema de recolección

## Principio de funcionamiento

El equipo confirma que el robot utiliza una **rampa frontal y un eje con cerdas**. Al girar, las cerdas elevan las latas por la rampa. Un **motorreductor amarillo** acciona el eje; la marca, relación de reducción y características eléctricas y mecánicas están pendientes.

Las latas se almacenan en un compartimento dentro de la carrocería. Aún debe detallarse la transición desde el extremo de la rampa hasta el compartimento y verificarse el trayecto completo mediante video.

## Geometría disponible

El STEP incorpora seis barras de rampa, eje transversal, bujes, portacerdas y filas de cerdas. Los [bocetos originales](concepto.html#bocetos-originales) muestran la disposición frontal del mecanismo. El diseño final de piezas, fijaciones y materiales se documentará en [Mecánica](mecanica.html) y [Fabricación](fabricacion.html).

## Residuos y destino

| Lata | Representación | Depósito externo objetivo |
|---|---|---|
| Negra mate | Residuo inorgánico | Rojo |
| Negra mate con franja amarilla en el 25 % inferior | Residuo orgánico simulado | Verde |

La clasificación se inspira en el [reglamento TMR 2026](assets/reglamento-tmr-2026.pdf), p. 2. El depósito rojo o verde del escenario no es el compartimento interior del robot. El método para detectar color, separar las latas dentro del robot y descargarlas en su destino está pendiente de especificar.

## Parámetros por completar

| Elemento | Información requerida |
|---|---|
| Eje y cerdas | Dimensiones finales, material, rigidez y fijación |
| Rampa | Ángulo, ancho útil, separación y sección de barras |
| Motorreductor | Modelo, tensión, corriente, rpm, par, reducción y sentido de giro |
| Transmisión | Acople del motor y apoyos del eje |
| Compartimento | Capacidad, dimensiones, retención y extracción |
| Identificación de color | Sensor o sistema elegido, posición, iluminación y calibración |
| Descarga | Mecanismo y procedimiento para entregar cada clase de lata |
| Atascos | Detección y respuesta del operador o del programa |

## Validación prevista

Registrar en video frontal y lateral el recorrido de la lata desde las cerdas hasta el compartimento. Contabilizar latas colocadas y recuperadas, pérdidas, atascos y arena recogida. Para la clasificación y descarga, probar ambas clases de latas y registrar el destino efectivo de cada una. No se han recibido resultados de estos ensayos.
