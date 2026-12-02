# Bitácora y pendientes

## 27/11/2026 · Documentación v0.1

- Se consultaron la evaluación resumida y el ejemplo CNC.
- Se recibió un ensamble STEP y se conservaron sus bytes originales.
- Se inspeccionaron unidad, número de sólidos y extensiones geométricas.
- Se prepararon documentación, visor, matriz y formatos de registro.
- El reporte de integración incluye resultados de banco y fotos del prototipo; las mediciones de desempeño y el código siguen pendientes.

## 30/11/2026 · Actualización de especificaciones

- Cuenta confirmada: `EmilioA12`; nombre elegido: `robot-limpia-playas`.
- El equipo confirma que un motorreductor amarillo acciona el eje recolector.
- Las latas se almacenan en un compartimento específico dentro de la carrocería.
- Las especificaciones del motor y de los demás componentes se recibirán posteriormente.
- Repositorio remoto creado; documentación preparada para publicar desde `main` y `/docs`.

## Pendientes actuales

1. Fotografías de las piezas impresas, del montaje completo y de la electrónica instalada; parámetros reales de impresión.
2. Confirmar con fotografías el modelo de las placas y aclarar la diferencia entre el hardware reportado y el diagrama V8; documentar motores y alimentación del montaje.
3. Esquemático final, conexiones verificadas, firmware, capturas de la aplicación y procedimiento de operación.
4. Calibración del TCS230, lógica de evasión, mecanismo de descarga y pruebas del robot.
5. Aclarar con los docentes cómo aplicar B29 si se solicita una sola versión física.

## 30/11/2026 · Estructura de la página

- Se contrastaron los 31 criterios con la rúbrica vigente.
- Cada criterio tiene un apartado identificable para incorporar su evidencia.
- Se incorporaron índice por página, búsqueda y navegación entre capítulos.
- El archivo STEP adjuntado coincide con el ensamble existente.

## 01/12/2026 · Equipo, concepto y bocetos

- Integrantes: Emilio Acuña, Joel Riovalle y Alonso Cruz; Universidad Iberoamericana.
- Materia: Integración Mecatrónica. Docentes: Huber Giron y Janet Lopez.
- Fecha comunicada inicialmente como 12/2/2026; confirmada el 02/12 como 2 de diciembre de 2026.
- En la comunicación inicial se indicó control por Bluetooth y una placa mini ESP32. El 02/12 el equipo confirmó que utiliza dos placas SuperMini ESP32-S3; esta especificación actualiza la nota inicial.
- Se documentaron orugas, sensor infrarrojo para objetos y elevación de latas por rampa y cerdas.
- Se incorporaron los bocetos originales y el reglamento aportados.
- En esa fecha, el modelo del sensor de color, la descarga y la detección del borde seguían por especificar; el equipo reportó después el TCS230, pero la descarga y detección del borde siguen pendientes.

## 02/12/2026 · Mecánica, fabricación y alternativas

- Fecha confirmada: 2 de diciembre de 2026.
- Alternativa considerada: coche con ruedas grandes y anchas, más una garra para levantar latas.
- Estructura impresa en PLA reportada; ficha del chasis comercial con panel de aluminio y ruedas recibida.
- Cuatro pares STEP/STL incorporados: carrocería, base, rampa y eje. Se verificaron sus dimensiones y coincidencia de cajas envolventes.
- Rampa: seis barras, ancho 10 mm, separación libre 25 mm e inclinación de 35° en el CAD.
- Cerdas formadas por unión de dos cerdas de escoba; giran hacia arriba de la rampa pasando entre las barras.
- Capacidad reportada: dos latas ajustadas. Sensor de color situado encima del compartimento.
- El ensamble adjuntado coincide con el anterior y mantiene un eje representativo de 230 mm; la pieza individual mide 200 mm. Actualización del ensamble final pendiente.
- Fotos de piezas impresas, parámetros de impresión, fijaciones y pruebas pendientes.

## Electrónica recibida — 2 de diciembre de 2026

El equipo confirma dos placas SuperMini ESP32-S3, dos motores de tracción de 12 V, un motorreductor amarillo de 12 V, dos drivers TB6612FNG, sensores E18-D80NK y TCS230, una batería Gens Ace LiPo 3S y un módulo XL4015. El diagrama V8 se conserva como referencia no validada para el pinout y la distribución eléctrica; la lista confirmada del equipo es la fuente de la configuración documentada.

## Reporte de integración recibido — 2 de diciembre de 2026

- Se incorporaron fotos y cuatro resultados reportados: una prueba fallida de desplazamiento en arena, un ajuste de cerdas tras una captura fallida, control direccional en banco y captura de una lata hacia la tolva.
- El reporte también contiene referencias históricas que contradicen la lista vigente del equipo: ESP32-C3, regulador HW-064, PETG y dos motorreductores de rodillo. Se conservaron las imágenes como evidencia de proceso, sin usarlas para corregir la configuración confirmada de ESP32-S3, XL4015, PLA y un motor recolector.
- Continúan pendientes el video continuo del ciclo, la clasificación probada, la descarga a depósitos y las mediciones de velocidad, autonomía y consumo.
