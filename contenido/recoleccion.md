# Sistema de recolección

## Funcionamiento del mecanismo

Para recolectar, utilizamos una **rampa de barras separadas** y colocamos un **eje sobre ella**. Con el motorreductor amarillo hacemos girar el eje para que las cerdas se muevan **hacia la parte alta de la rampa en la zona de contacto con la lata**. Así pasamos las cerdas entre los espacios de las barras, empujamos y elevamos la lata hasta el compartimento interior.

Formamos cada elemento recolector con la **unión de dos cerdas de una escoba convencional**. Aún debemos registrar su longitud final, cuántos conjuntos instalamos, cómo los unimos y sujetamos al eje. Utilizamos un motorreductor amarillo de 12 V; todavía debemos confirmar su modelo, velocidad y par.

<figure class="cover"><img src="assets/evidencias/prueba-recoleccion-lata.jpg" alt="Robot con una lata colocada sobre la rampa y frente al compartimento" loading="lazy"><figcaption>Incluimos esta fotografía en nuestro reporte del 2 de diciembre de 2026 para documentar el ensayo de captura de una lata. Reportamos que trasladamos una lata hacia la tolva; la imagen no demuestra por sí sola el ciclo completo de desplazamiento, almacenamiento y descarga.</figcaption></figure>

## Por qué elegimos una rampa de barras

Diseñamos la rampa abierta para **limitar la superficie sólida que se enfrenta a la arena**. Frente a una placa continua, los espacios entre barras ofrecen pasos por los que puede desplazarse parte del material cuando encontramos una irregularidad o un montículo. Buscamos reducir el efecto de pala y evitar que una superficie frontal amplia acumule o empuje toda la arena que encuentra.

Al limitar ese bloqueo buscamos reducir la resistencia al avance y las fuerzas que podrían levantar el frente, provocar un vuelco o detener el robot. Con las barras mantenemos puntos de apoyo para la lata y, a la vez, **dejamos pasar las cerdas** para impulsarla a lo largo de la rampa. Con esta geometría resolvemos dos necesidades: interactuar con el terreno y dejar pasar el elemento recolector.

Este es nuestro **criterio de diseño**, que todavía debemos validar experimentalmente. Una menor superficie de contacto no garantiza por sí sola menor resistencia: también influyen la profundidad de entrada, la compactación de la arena, la velocidad, la rigidez de las barras y la posición del centro de masa. Debemos comprobar que la separación permita el paso de arena y cerdas sin que la lata caiga o se encaje entre las barras.

## Geometría y disposición

| Elemento | Información disponible |
|---|---|
| Rampa | Seis barras; inclinación CAD de 35°; ancho de barra 10 mm y separación libre de 25 mm en la zona abierta |
| Dimensiones globales de la rampa | 116.26 × 190 × 70 mm, según STEP |
| Eje individual | Longitud de 200 mm; cuerpo principal Ø12 mm |
| Posición del eje | Lo colocamos sobre la rampa |
| Cerdas | Unión de dos cerdas de escoba regular; dimensiones y fijación pendientes |
| Movimiento útil | Paso de las cerdas entre las barras, con empuje hacia arriba de la rampa |
| Almacenamiento | Compartimento interior con capacidad reportada de dos latas ajustadas |
| Sensor de color | TCS230 reportado, colocado encima del compartimento; calibración pendiente |

Detallamos las dimensiones del CAD en [Diseño mecánico](mecanica.html#piezas-y-dimensiones-del-cad). Debemos comprobar con fotografías y pruebas del mecanismo armado la disposición final de las cerdas y sus holguras.

## Almacenamiento e identificación de color

Después de subir la rampa, almacenamos las latas dentro de la carrocería. Reportamos que **caben dos latas ajustadas**. Aún debemos fotografiar y ensayar la entrada, retención y salida para comprobar que no se atasquen.

Colocamos un **sensor de color TCS230 sobre el compartimento** para identificar la apariencia de la lata y determinar a qué depósito debemos dirigirla. Aún debemos definir cómo presentaremos cada lata ante el sensor, cómo evitaremos que una lata oculte a la otra y cómo detectaremos la franja amarilla cuando cambie la orientación. También debemos calibrar y probar la clasificación.

| Apariencia | Residuo representado | Destino previsto |
|---|---|---|
| Negro mate | Inorgánico | Depósito rojo del escenario |
| Negro mate con franja amarilla en el 25 % inferior | Orgánico simulado | Depósito verde del escenario |

Operaremos el robot a distancia por Bluetooth durante la entrega académica. Aún debemos documentar cómo comunicaremos la clasificación al operador o cómo la incorporaremos al programa. **Todavía no hemos definido el mecanismo para descargar las latas en los depósitos externos.** El compartimento de transporte dentro del robot y los aros rojo y verde del escenario son elementos distintos.

## Fabricación y ajustes por documentar

- Proceso, material y parámetros de impresión de rampa y eje.
- Unión y fijación de las cerdas; número, longitud y separación de conjuntos.
- Acople del motor al eje, apoyos, tornillería y tolerancias.
- Distancia entre eje y rampa, y holgura de las cerdas respecto a las barras.
- Soporte y distancia de lectura del sensor de color.
- Acceso al compartimento, retención de las latas y mecanismo de descarga.

## Pruebas previstas

Registraremos el paso completo de una lata y después de dos, con vistas laterales y frontales. Probaremos el avance frente a montículos de arena y documentaremos si las barras dejan pasar material, se flexionan, aparece un bloqueo o se levanta el frente. Mediremos las latas recuperadas, los atascos, las pérdidas y la arena transportada.

Para probar el sensor de color, ensayaremos ambas clases de lata en diferentes orientaciones y condiciones de iluminación, con una y dos latas en el compartimento. Registraremos los resultados en [Integración y pruebas](pruebas.html).
