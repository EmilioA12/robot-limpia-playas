# Electrónica

## Documentación recibida y versión

Esta sección registra los componentes que el equipo confirma utilizar en el prototipo. El diagrama V8 recibido se conserva como referencia documental, pero no se toma como autoridad para identificar la versión de las placas, los motores, la alimentación ni el pinout. La asignación final de señales deberá documentarse en un esquema corregido que corresponda al montaje.

[Consultar el diagrama V8 recibido](assets/electronica/Diagrama_Conexion_Dos_ESP32_V8.pdf). Su información de conexión no se considera validada.

## Componentes reportados por el equipo

| Subsistema | Componente | Cantidad | Especificación disponible |
|---|---|---:|---|
| Control | Placa de desarrollo SuperMini ESP32-S3 | 2 | Wi-Fi de 2.4 GHz y BLE 5.0; compatible con Arduino y MicroPython |
| Tracción | Motorreductor de corriente continua para oruga | 2 | 6–12 V; 12 V nominales; 170–350 rpm sin carga; 100 mA sin carga; 100 g por motor |
| Recolección | Motorreductor amarillo | 1 | 12 V; marca, modelo, velocidad y corriente por confirmar |
| Potencia | TB6612FNG | 2 | Un módulo para los motores de tracción y otro para el motor del recolector |
| Detección de objetos | Sensor infrarrojo E18-D80NK | 1 | Se usa para detectar objetos; alcance efectivo en el robot por medir |
| Clasificación | Sensor de color TCS230 | 1 | Montado sobre el compartimento; calibración pendiente |
| Alimentación | Batería Gens Ace LiPo 3S1P con XT60 | 1 | 11.1 V nominales, 3300 mAh y 50C, según los datos de producto |
| Regulación | Módulo step-down XL4015 | 1 | Anunciado como 50 W y 5 A; tensión de salida y corriente bajo carga por medir |
| Adaptación de señales | Resistencias y transistor | Según el montaje | El equipo indica que usa componentes incluidos en el diagrama; confirmar referencias y cantidades físicas |

Los motores de tracción se especifican con corriente **sin carga**. Ese valor no representa la corriente de arranque o bloqueo, por lo que todavía no permite verificar que los TB6612FNG sean adecuados para los motores elegidos. Se necesita el modelo exacto del motor o una medición de corriente bajo carga.

## Función de los controladores y sensores

De acuerdo con el reparto funcional indicado en el diagrama V8, la **placa A** se encarga de la tracción y del enlace BLE con la aplicación Arduino Bluetooth; la **placa B** procesa el sensor infrarrojo y el TCS230, y controla el motor del recolector. Este reparto describe funciones, no un pinout verificado. El diagrama y las fotos del reporte mencionan ESP32-C3, mientras que el equipo confirma que el montaje actual usa dos SuperMini ESP32-S3. Por esa diferencia no se trasladan los GPIO ni la conexión entre placas del V8: falta documentar el cableado real de las S3.

Los módulos TB6612FNG son puentes H para accionar motores: uno controla los dos motores de las orugas y el otro el motorreductor del eje recolector. Los sensores no se conectan a las salidas de potencia del puente H; sus señales deben llegar a entradas de las placas ESP32-S3, con adaptación de nivel cuando corresponda.

- **E18-D80NK:** detecta la presencia de objetos. La respuesta del robot ante una detección —aviso al operador, paro o maniobra— queda por definir y probar.
- **TCS230:** mide el color de la lata sobre el compartimento. Se requiere calibrarlo con las latas negras mate y las negras con franja amarilla, bajo las condiciones de iluminación de uso.

## Alimentación

El equipo confirma una batería LiPo 3S1P de 11.1 V nominales y un módulo XL4015. La conexión de la batería, las tensiones distribuidas a las placas, sensores y motores, y el ajuste real de salida del regulador deben reflejarse en el esquema definitivo. La capacidad anunciada de 5 A no sustituye una medición de corriente en el prototipo. El PDF de integración describe un HW-064 ajustado a 5 V; esa referencia no corresponde al XL4015 que el equipo confirmó y no se usa como especificación del montaje actual.

## Resistencias y transistor

El equipo indica que utiliza resistencias y un transistor del circuito documentado. La tabla resume los valores que aparecen en el V8; falta confirmar cuáles y cuántos están instalados en el prototipo. El diagrama identifica Q1 como un transistor 2N3904.

| Referencias del V8 | Valor o componente | Cantidad indicada | Uso dibujado |
|---|---|---:|---|
| A:R1, B:R1 | 220 Ω | 2 | Serie en las líneas UART |
| A:R2, B:R8, B:R3, B:R5 | 10 kΩ | 4 | STBY, adaptación de color y señal infrarroja |
| B:R2 | 47 kΩ | 1 | Base de Q1 |
| B:R4, B:R6 | 100 kΩ | 2 | Polarización de Q1 y adaptación de señal infrarroja |
| B:R7 | 150 kΩ | 1 | Adaptación de señal infrarroja |
| B:R9, B:R10 | 0 Ω | 2 | Uniones de masa en la tarjeta B |
| Q1 | 2N3904 | 1 | Adaptación de la salida del sensor TCS230 |

Estos valores se transcriben como referencia del diagrama, no como una inspección de la tarjeta fabricada. El V8 también muestra capacitores; no se incluyen como componentes confirmados porque el equipo aún no indicó si están instalados.

## Estado de la documentación electrónica

El reporte fotográfico se conserva como evidencia del proceso de integración, pero sus etiquetas identifican componentes de una configuración anterior (ESP32-C3 y HW-064). No se emplean esas imágenes para cambiar la lista actual de componentes ni para validar el cableado de las placas S3.

Para cerrar los criterios de evaluación de electrónica se necesita:

- Un diagrama de bloques y un esquemático legible y editable que correspondan a los componentes instalados.
- El pinout real de las dos placas, las conexiones entre ellas y la distribución de alimentación.
- Modelos y corrientes de los motores, y la tensión ajustada en el XL4015.
- Confirmar las referencias y cantidades físicas de resistencias, transistor y otros componentes pasivos.
- Si se fabricó una tarjeta propia: archivos de diseño y fabricación, más fotos del ensamblaje. Si no se fabricó, documentar qué tarjeta o módulos se utilizaron.
- Fotos del montaje y resultados de pruebas de alimentación, motores y sensores.

No se reportan aún mediciones ni resultados de pruebas eléctricas. La documentación se actualizará cuando se disponga del circuito final y de evidencia del prototipo.

## Referencias

- [Espressif: ESP32-S3](https://www.espressif.com/products/socs/esp32-s3).
- [Toshiba: TB6612FNG](https://toshiba.semicon-storage.com/us/semiconductor/product/motor-driver-ics/brushed-dc-motor-driver-ics/detail.TB6612FNG.html).
- Diagrama de conexiones V8 recibido del equipo; conservado como referencia no validada para el pinout.
