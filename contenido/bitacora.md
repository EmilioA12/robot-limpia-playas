# Nuestra bitácora y pendientes

## 27/11/2026 · Nuestra documentación v0.1

- Consultamos la evaluación resumida y el ejemplo CNC.
- Recibimos un ensamble STEP y conservamos sus bytes originales.
- Inspeccionamos las unidades, el número de sólidos y las extensiones geométricas.
- Preparamos la documentación, el visor, la matriz y los formatos de registro.
- Incorporamos del reporte de integración los resultados de banco y las fotos del prototipo; todavía debemos registrar las mediciones de desempeño y añadir el código.

## 30/11/2026 · Actualización de especificaciones

- Confirmamos la cuenta `EmilioA12` y elegimos el nombre `robot-limpia-playas`.
- Confirmamos que un motorreductor amarillo acciona el eje recolector.
- Almacenamos las latas en un compartimento específico dentro de la carrocería.
- Aún debemos registrar las especificaciones del motor y de los demás componentes.
- Creamos el repositorio remoto y preparamos la documentación para publicarla desde `main` y `/docs`.

## Lo que aún debemos completar

1. Debemos fotografiar las piezas impresas, el montaje completo y la electrónica instalada, y registrar los parámetros reales de impresión.
2. Debemos confirmar con fotografías el modelo de las placas, aclarar la diferencia entre el hardware instalado y el diagrama V8, y documentar los motores y la alimentación.
3. Nos falta el esquemático final, las conexiones verificadas, el firmware, las capturas de la aplicación y el procedimiento de operación.
4. Debemos calibrar el TCS230, definir la lógica de evasión y el mecanismo de descarga, y probar el robot.
5. Debemos aclarar con los docentes cómo aplicar B29 si presentamos una sola versión física.

## 30/11/2026 · Estructura de la página

- Contrastamos los 31 criterios con la rúbrica vigente.
- Creamos un apartado identificable para incorporar la evidencia de cada criterio.
- Incorporamos un índice por página, búsqueda y navegación entre capítulos.
- Comprobamos que el archivo STEP adjunto coincide con el ensamble existente.

## 01/12/2026 · Equipo, concepto y bocetos

- Somos Emilio Acuña, Joel Riovalle y Alonso Cruz; estudiamos en la Universidad Iberoamericana.
- Cursamos Integración Mecatrónica con Huber Giron y Janet Lopez.
- Inicialmente comunicamos la fecha como 12/2/2026; el 02/12 confirmamos que la entrega es el 2 de diciembre de 2026.
- Inicialmente indicamos que controlaríamos el robot por Bluetooth con una placa mini ESP32. El 02/12 confirmamos que utilizamos dos placas SuperMini ESP32-S3; actualizamos con ello la especificación inicial.
- Documentamos nuestras orugas, el sensor infrarrojo para detectar objetos y la elevación de latas mediante la rampa y las cerdas.
- Incorporamos nuestros bocetos originales y el reglamento que usamos como referencia.
- En esa fecha todavía debíamos definir el modelo del sensor de color, la descarga y la detección del borde. Posteriormente confirmamos el TCS230; aún nos faltan la descarga y la detección del borde.

## 02/12/2026 · Nuestra mecánica, fabricación y alternativas

- Confirmamos que la fecha de entrega es el 2 de diciembre de 2026.
- Alternativa considerada: coche con ruedas grandes y anchas, más una garra para levantar latas.
- Reportamos que imprimimos la estructura en PLA y recibimos la ficha del chasis comercial con panel de aluminio y ruedas.
- Incorporamos cuatro pares STEP/STL: carrocería, base, rampa y eje. Verificamos sus dimensiones y la coincidencia de sus cajas envolventes.
- Diseñamos la rampa con seis barras, 10 mm de ancho, 25 mm de separación libre e inclinación CAD de 35°.
- Formamos las cerdas uniendo dos cerdas de escoba; giran hacia arriba de la rampa y pasan entre las barras.
- Reportamos que caben dos latas ajustadas y colocamos el sensor de color encima del compartimento.
- Comprobamos que el ensamble adjunto coincide con el anterior y mantiene un eje representativo de 230 mm; la pieza individual mide 200 mm. Aún debemos actualizar el ensamble final.
- Todavía debemos añadir fotos de las piezas impresas, parámetros de impresión, fijaciones y pruebas.

## Electrónica que confirmamos — 2 de diciembre de 2026

Confirmamos que utilizamos dos placas SuperMini ESP32-S3, dos motores de tracción de 12 V, un motorreductor amarillo de 12 V, dos drivers TB6612FNG, sensores E18-D80NK y TCS230, una batería Gens Ace LiPo 3S y un módulo XL4015. Conservamos el diagrama V8 como referencia no validada para el pinout y la distribución eléctrica; usamos nuestra lista confirmada como fuente de la configuración documentada.

## Reporte de integración que recibimos — 2 de diciembre de 2026

- Incorporamos fotos y cuatro resultados: una prueba fallida de desplazamiento en arena, un ajuste de cerdas tras una captura fallida, el control direccional en banco y la captura de una lata hacia la tolva.
- El reporte también contiene referencias históricas que contradicen nuestra lista vigente: ESP32-C3, regulador HW-064, PETG y dos motorreductores para el rodillo. Conservamos las imágenes como evidencia del proceso, sin usarlas para cambiar la configuración que confirmamos: ESP32-S3, XL4015, PLA y un motor recolector.
- Todavía debemos grabar un video continuo del ciclo, probar la clasificación y la descarga a los depósitos, y medir la velocidad, autonomía y consumo.
