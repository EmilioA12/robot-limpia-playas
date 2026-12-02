# Sistema de recolección

## Funcionamiento del mecanismo

La recolección utiliza una **rampa de barras separadas** y un **eje situado sobre ella**. El motorreductor amarillo hace girar el eje de manera que las cerdas se muevan **hacia la parte alta de la rampa en la zona de contacto con la lata**. Las cerdas pasan entre los espacios de las barras, empujan y elevan la lata hasta el compartimento interior del robot.

El equipo describe cada elemento recolector como la **unión de dos cerdas de una escoba convencional**. Falta registrar su longitud final, cuántos conjuntos se instalaron, cómo se unieron y cómo se sujetaron al eje. El motorreductor se reporta como amarillo y de 12 V; su modelo, velocidad y par siguen pendientes.

<figure class="cover"><img src="assets/evidencias/prueba-recoleccion-lata.jpg" alt="Robot con una lata colocada sobre la rampa y frente al compartimento" loading="lazy"><figcaption>Fotografía incluida en el reporte del 2 de diciembre de 2026, asociada al ensayo de captura de una lata. El resultado informado fue el traslado de una lata hacia la tolva; no demuestra por sí sola el ciclo completo de desplazamiento, almacenamiento y descarga.</figcaption></figure>

## Por qué se eligió una rampa de barras

La rampa se diseñó abierta para **limitar la superficie sólida que se enfrenta a la arena**. Frente a una placa continua, los espacios entre barras ofrecen pasos por los que puede desplazarse parte del material cuando el robot encuentra una irregularidad o un montículo. La intención del equipo es reducir el efecto de pala: evitar que una superficie frontal amplia acumule o empuje toda la arena que encuentra.

Al limitar ese bloqueo se busca reducir la resistencia al avance y las fuerzas que podrían levantar el frente, favorecer un vuelco o detener el robot. Las barras conservan puntos de apoyo para la lata y, a la vez, **dejan pasar las cerdas**, de modo que estas pueden impulsarla a lo largo de la rampa. La geometría resuelve así dos necesidades: interacción con el terreno y paso del elemento recolector.

Este es el **criterio de diseño**, todavía pendiente de validación experimental. Una menor superficie de contacto no garantiza por sí sola menor resistencia: también influyen la profundidad de entrada, la compactación de la arena, la velocidad, la rigidez de las barras y la posición del centro de masa. La separación debe permitir el paso de arena y cerdas sin que la lata caiga o se encaje entre las barras.

## Geometría y disposición

| Elemento | Información disponible |
|---|---|
| Rampa | Seis barras; inclinación CAD de 35°; ancho de barra 10 mm y separación libre de 25 mm en la zona abierta |
| Dimensiones globales de la rampa | 116.26 × 190 × 70 mm, según STEP |
| Eje individual | Longitud de 200 mm; cuerpo principal Ø12 mm |
| Posición del eje | Sobre la rampa, según la explicación del equipo |
| Cerdas | Unión de dos cerdas de escoba regular; dimensiones y fijación pendientes |
| Movimiento útil | Paso de las cerdas entre las barras, con empuje hacia arriba de la rampa |
| Almacenamiento | Compartimento interior con capacidad reportada de dos latas ajustadas |
| Sensor de color | TCS230 reportado, colocado encima del compartimento; calibración pendiente |

Las dimensiones del CAD se detallan en [Diseño mecánico](mecanica.html#piezas-y-dimensiones-del-cad). La disposición final de cerdas y holguras debe comprobarse con fotografías y pruebas del mecanismo armado.

## Almacenamiento e identificación de color

Después de subir la rampa, las latas se alojan dentro de la carrocería. El equipo reporta que **caben dos latas ajustadas**. Esta capacidad se registra como observación del equipo; faltan fotografías y un ensayo que verifique entrada, retención y salida sin atascos.

El equipo reporta un **sensor de color TCS230 sobre el compartimento** para identificar la apariencia de la lata y determinar el depósito al que debe dirigirse el robot. Falta especificar cómo se presenta cada lata ante el sensor, cómo se evita que una lata oculte a la otra y cómo se observa la franja amarilla cuando cambia la orientación. La clasificación aún requiere calibración y pruebas.

| Apariencia | Residuo representado | Destino previsto |
|---|---|---|
| Negro mate | Inorgánico | Depósito rojo del escenario |
| Negro mate con franja amarilla en el 25 % inferior | Orgánico simulado | Depósito verde del escenario |

La operación académica será remota por Bluetooth. Aún se debe documentar cómo se comunica la clasificación al operador o cómo interviene en el programa. **El mecanismo de descarga al depósito externo no se ha descrito todavía.** El compartimento de transporte dentro del robot y los aros rojo y verde del escenario son elementos distintos.

## Fabricación y ajustes por documentar

- Proceso, material y parámetros de impresión de rampa y eje.
- Unión y fijación de las cerdas; número, longitud y separación de conjuntos.
- Acople del motor al eje, apoyos, tornillería y tolerancias.
- Distancia entre eje y rampa, y holgura de las cerdas respecto a las barras.
- Soporte y distancia de lectura del sensor de color.
- Acceso al compartimento, retención de las latas y mecanismo de descarga.

## Pruebas previstas

Registrar el paso completo de una lata y después de dos latas, con vista lateral y frontal. Probar el avance frente a montículos de arena, documentando si las barras dejan pasar material, si se flexionan, si aparece un bloqueo y si se levanta el frente. Medir latas recuperadas, atascos, pérdidas y arena transportada.

Para el sensor de color, ensayar ambas clases de lata en diferentes orientaciones y condiciones de iluminación, con una y dos latas en el compartimento. Los resultados se registrarán en [Integración y pruebas](pruebas.html).
