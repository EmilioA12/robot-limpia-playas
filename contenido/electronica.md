# Electrónica

## Documentación recibida y versión

El equipo reporta dos placas SuperMini ESP32-S3, dos motores para las orugas, un motorreductor amarillo de 12 V para el recolector, dos módulos TB6612FNG, sensores E18-D80NK y TCS230, una batería LiPo y un regulador XL4015. También se reportan resistencias y un transistor, cuyos valores aparecen en el diagrama.

El PDF V8, fechado el 27/11/2026, dibuja dos placas **ESP32-C3 HW-466AB**, un motor TT de 3–6 V para la escobilla y dos convertidores DC/DC separados (5 V y 6 V). Esto no coincide con la lista de hardware que el equipo reporta como instalado (ESP32-S3, motorreductor de 12 V y un XL4015). Por esa razón, el PDF se conserva como **diagrama de referencia, no como esquemático verificado del montaje final**.

[Descargar diagrama completo V8 — 5 páginas](assets/electronica/Diagrama_Conexion_Dos_ESP32_V8.pdf).

## Identificación de las placas: discrepancia por resolver

La descripción enviada por el equipo indica **dos placas de desarrollo SuperMini ESP32-S3**. En cambio, el diagrama V8 identifica las dos placas como **ESP32-C3 SuperMini HW-466AB**. El nombre comercial por sí solo no confirma qué microcontrolador está montado en las placas físicas. Hasta revisar fotografías legibles de ambas placas o su referencia exacta, el modelo se registra como **pendiente de confirmación**.

No se deben trasladar los GPIO del diagrama V8 a una placa S3: el pinout de las secciones posteriores corresponde únicamente al C3 mostrado en ese documento. La aplicación de control reportada es **Arduino Bluetooth**; faltan su versión y la confirmación del protocolo usado.

## Arquitectura que propone el diagrama V8

- Controlador A: enlace BLE con el operador y control de los motores izquierdo y derecho de las orugas mediante TB1.
- Controlador B: lectura de los sensores infrarrojo y de color, y control del motor recolector mediante TB2.
- Comunicación entre controladores: UART con TX/RX cruzados y GND común.
- TB1: dos canales para la tracción. TB2: un canal conectado al motor recolector; el segundo canal queda sin uso.

Esta arquitectura describe el **V8**; su correspondencia con el montaje físico aún no está verificada. En ese diagrama, los sensores entran al controlador B mediante circuitos de adaptación y no se conectan a las salidas del puente H. TB2 tiene PWM fijo alto y se habilita por STBY, por lo que el circuito representado documenta encendido y apagado del motor, no regulación de velocidad mediante PWM.

## Motores y drivers

| Elemento | Cantidad | Datos aportados por el equipo |
|---|---:|---|
| Motores de orugas | 2 | 6–12 V; nominal 12 V CC; 170–350 rpm sin carga; 100 mA sin carga; 100 g por motor |
| Motorreductor amarillo de cerdas | 1 | 12 V reportados; referencia, velocidad y corriente pendientes |
| Módulos TB6612FNG | 2 | Uno para tracción y otro para el recolector |

Los 100 mA corresponden a corriente **sin carga**, no a corriente de arranque o bloqueo. Por ello, los datos disponibles no bastan para verificar que los TB6612FNG sean adecuados para los motores instalados. Antes de validar el circuito se debe confirmar el modelo de los motores y su corriente de bloqueo, y contrastarla con los límites del driver y las condiciones de disipación.

## Sensores

### Infrarrojo E18-D80NK

El modelo reportado es **E18-D80NK**. En el V8 se representa como detector digital de presencia: detección en LOW, no como una lectura numérica de distancia. Sus conexiones dibujadas son marrón a +5 V, azul a GND y negro hacia el adaptador de nivel. El alcance real y la estrategia de evasión no se han medido.

![Referencia comercial aportada del sensor E18-D80NK](assets/electronica/sensor-E18-D80NK.jpeg)

El V8 dibuja un pull-up R5 de 10 kΩ a 5 V y un divisor R6 de 100 kΩ / R7 de 150 kΩ; indica aproximadamente 2.88 V en la entrada sin detección. Esa adaptación forma parte del diagrama y no se presenta como conexión física comprobada.

### Color TCS230

El modelo reportado es **TCS230**, colocado encima del compartimento para detectar las latas negras mate y las negras con franja amarilla. En V8, el módulo recibe 5 V y entrega pulsos por OUT; S2/S3 seleccionan el filtro. El transistor Q1 (2N3904) y sus resistencias adaptan esa señal a 3.3 V e invierten el pulso, según el diseño. Faltan calibración con las latas reales y pruebas con distintas orientaciones e iluminación.

## Alimentación

| Componente | Identificación reportada | Estado |
|---|---|---|
| Batería | Gens Ace LiPo 3300 mAh, 11.1 V, 50C, 3S1P, XT60 | Datos de etiqueta aportados; autonomía sin medir |
| Regulador | XL4015, módulo anunciado como 50 W / 5 A | Uno reportado; salida y capacidad bajo carga sin medir |

La batería reportada es una Gens Ace LiPo de 3S1P, 11.1 V nominales y 3300 mAh. El equipo reporta un XL4015, pero el V8 dibuja dos convertidores separados: uno de 5 V para las placas y sensores y otro de 6 V para un motor TT de 3–6 V. Además, el motor recolector se reporta ahora como de 12 V. La cantidad y salida real de los convertidores deben confirmarse para que el esquema describa el montaje. La potencia anunciada del XL4015 no sustituye la medición de tensión y corriente bajo carga.

En V8, J1 recibe 5 V regulados, las redes 3V3_A y 3V3_B se mantienen separadas y GND es común. El diagrama también muestra retornos de motor directos al punto común. Estas indicaciones corresponden al diseño C3 del PDF y deben revisarse frente a las placas, la fuente y el cableado reales.

## Resistencias, transistor y desacoplo del V8

Las referencias A y B pertenecen a placas distintas.

| Referencia | Valor / componente | Función |
|---|---|---|
| A:R1, B:R1 | 220 Ω, dos unidades | Serie UART |
| A:R2, B:R8 | 10 kΩ, dos unidades | Pull-down STBY |
| B:R2 | 47 kΩ | Base de Q1 |
| B:R3 | 10 kΩ | Pull-up de colector a 3.3 V |
| B:R4 | 100 kΩ | Base a GND |
| B:R5 | 10 kΩ, 1 % | Pull-up infrarrojo |
| B:R6 | 100 kΩ, 1 % | Divisor infrarrojo |
| B:R7 | 150 kΩ, 1 % | Divisor infrarrojo |
| B:R9, B:R10 | 0 Ω, dos unidades | Uniones de masa PCB B |
| Q1 | 2N3904, uno | Adaptación de OUT del TCS230 |
| A:C1, B:C1 | 470 µF, ≥10 V, dos unidades | Desacoplo 5V_MCU |
| A:C2, B:C2, B:C3, B:C4 | 100 nF, cuatro unidades | Desacoplo 3.3 V y 5 V |

El PDF representa Q1 como 1=E, 2=B, 3=C; comprobar el encapsulado adquirido antes de soldar. Los componentes anteriores se transcriben del V8; no constituyen evidencia de montaje físico.

## Conexiones del V8 — solo ESP32-C3

| Placa | Señal | GPIO en V8 |
|---|---|---|
| A | AIN1 / AIN2 / PWMA | 0 / 1 / 3 |
| A | BIN1 / BIN2 / PWMB | 5 / 6 / 10 |
| A | STBY TB1 | 4 |
| A y B | TX / RX UART | 21 / 20 |
| B | S2 / S3 TCS230 | 4 / 3 |
| B | Color adaptado / IR adaptado | 1 / 0 |
| B | STBY TB2 | 10 |

## Estado de la documentación electrónica

Se cuenta con el diagrama V8 y con una lista inicial de componentes reportados. Para cerrar B13–B18 faltan un diagrama que corresponda al hardware físico, confirmar modelos y alimentación, un esquemático editable, los archivos y evidencias de fabricación de la tarjeta si se desarrolló una, fotografías del montaje y resultados de pruebas eléctricas. El PDF por sí solo no demuestra que el circuito se haya construido ni probado.

[Descargar BOM electrónica](assets/bom_electronica.csv).

## Referencias técnicas

- [Espressif: ESP32-S3](https://www.espressif.com/products/socs/esp32-s3).
- [Toshiba: TB6612FNG](https://toshiba.semicon-storage.com/us/semiconductor/product/motor-driver-ics/brushed-dc-motor-driver-ics/detail.TB6612FNG.html).
- Diagrama V8 y descripción del equipo: fuentes de configuración del proyecto.
