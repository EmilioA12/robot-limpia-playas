# Electrónica

## Documentación recibida y versión

En esta sección registramos los componentes que confirmamos utilizar en el prototipo. Conservamos el diagrama V8 como referencia documental, pero no lo usamos para identificar la versión de las placas, los motores, la alimentación ni el pinout. Aún debemos documentar la asignación final de señales en un esquema corregido que corresponda a nuestro montaje.

[Consultar el diagrama V8 que recibimos](assets/electronica/Diagrama_Conexion_Dos_ESP32_V8.pdf). Aún no validamos sus conexiones.

## Componentes que utilizamos

| Subsistema | Componente | Cantidad | Especificación disponible |
|---|---|---:|---|
| Control | Placa de desarrollo SuperMini ESP32-S3 | 2 | Wi-Fi de 2.4 GHz y BLE 5.0; compatible con Arduino y MicroPython |
| Tracción | Motorreductor de corriente continua para oruga | 2 | 6–12 V; 12 V nominales; 170–350 rpm sin carga; 100 mA sin carga; 100 g por motor |
| Recolección | Motorreductor amarillo | 1 | 12 V; marca, modelo, velocidad y corriente por confirmar |
| Potencia | TB6612FNG | 2 | Un módulo para los motores de tracción y otro para el motor del recolector |
| Detección de objetos | Sensor infrarrojo E18-D80NK | 1 | Lo usamos para detectar objetos; aún debemos medir su alcance efectivo en el robot |
| Clasificación | Sensor de color TCS230 | 1 | Montado sobre el compartimento; calibración pendiente |
| Alimentación | Batería Gens Ace LiPo 3S1P con XT60 | 1 | 11.1 V nominales, 3300 mAh y 50C, según los datos de producto |
| Regulación | Módulo step-down XL4015 | 1 | Anunciado como 50 W y 5 A; tensión de salida y corriente bajo carga por medir |
| Adaptación de señales | Resistencias y transistor | Según nuestro montaje | Indicamos que usamos componentes del diagrama; debemos confirmar sus referencias y cantidades físicas |

Especificamos los motores de tracción con corriente **sin carga**. Ese valor no representa la corriente de arranque o bloqueo, por lo que todavía no podemos verificar que los TB6612FNG sean adecuados para los motores elegidos. Debemos confirmar el modelo exacto del motor o medir la corriente bajo carga.

## Función de los controladores y sensores

De acuerdo con el reparto funcional indicado en el diagrama V8, destinamos la **placa A** a la tracción y al enlace BLE con la aplicación Arduino Bluetooth; asignamos a la **placa B** el sensor infrarrojo, el TCS230 y el control del motor recolector. Este reparto describe funciones, no un pinout verificado. En el diagrama y en las fotos del reporte encontramos referencias a ESP32-C3, mientras que nosotros confirmamos que el montaje actual utiliza dos SuperMini ESP32-S3. Por esa diferencia no trasladamos los GPIO ni la conexión entre placas del V8: aún debemos documentar el cableado real de nuestras S3.

Usamos los módulos TB6612FNG como puentes H para accionar los motores: uno controla los dos motores de las orugas y el otro el motorreductor del eje recolector. No conectamos los sensores a las salidas de potencia de los puentes H; sus señales deben llegar a entradas de las placas ESP32-S3, con adaptación de nivel cuando corresponda.

- **E18-D80NK:** lo usamos para detectar objetos. Aún debemos definir y probar cómo responderemos ante una detección: avisaremos al operador, detendremos el robot o ejecutaremos una maniobra.
- **TCS230:** lo usamos para medir el color de la lata sobre el compartimento. Debemos calibrarlo con latas negras mate y negras con franja amarilla, bajo las condiciones de iluminación de uso.

## Alimentación

Utilizamos una batería LiPo 3S1P de 11.1 V nominales y un módulo XL4015. En el esquema definitivo debemos mostrar la conexión de la batería, las tensiones distribuidas a las placas, sensores y motores, y la salida real del regulador. La capacidad anunciada de 5 A no sustituye una medición de corriente en nuestro prototipo. En el PDF de integración leemos que se usó un HW-064 ajustado a 5 V; esa referencia no corresponde al XL4015 que confirmamos y no la usamos como especificación del montaje actual.

## Resistencias y transistor

Utilizamos resistencias y un transistor del circuito documentado. Resumimos en la tabla los valores del V8; debemos confirmar cuáles y cuántos instalamos en el prototipo. En el diagrama identificamos Q1 como un transistor 2N3904.

| Referencias del V8 | Valor o componente | Cantidad indicada | Uso dibujado |
|---|---|---:|---|
| A:R1, B:R1 | 220 Ω | 2 | Serie en las líneas UART |
| A:R2, B:R8, B:R3, B:R5 | 10 kΩ | 4 | STBY, adaptación de color y señal infrarroja |
| B:R2 | 47 kΩ | 1 | Base de Q1 |
| B:R4, B:R6 | 100 kΩ | 2 | Polarización de Q1 y adaptación de señal infrarroja |
| B:R7 | 150 kΩ | 1 | Adaptación de señal infrarroja |
| B:R9, B:R10 | 0 Ω | 2 | Uniones de masa en la tarjeta B |
| Q1 | 2N3904 | 1 | Adaptación de la salida del sensor TCS230 |

Transcribimos estos valores como referencia del diagrama, no como resultado de inspeccionar la tarjeta fabricada. En el V8 también aparecen capacitores; no los incluimos como componentes confirmados porque aún no verificamos si están instalados.

## Diseños de PCB que no alcanzamos a fabricar

Antes de terminar el proyecto preparamos en KiCad dos propuestas de PCB para reemplazar las tarjetas perforadas: una para controlar los motores de las orugas y otra para leer los sensores y accionar el motorreductor del eje con cerdas. Por falta de organización y tiempo no alcanzamos a fabricar ni montar las placas; únicamente generamos los archivos de diseño.

| Diseño | Función prevista | Archivos incluidos |
|---|---|---|
| [Tracción C3 V8](assets/evidencias/Traccion_C3_V8.zip) | Control de los motores izquierdo y derecho de las orugas mediante señales para un TB6612FNG | Proyecto KiCad (`.kicad_pro`), esquemático (`.kicad_sch`), diseño de PCB (`.kicad_pcb`), lista de materiales, mapa pin a pin y datos JSON |
| [Recolección C3 V8](assets/evidencias/Recoleccion_C3_V8.zip) | Lectura prevista del E18-D80NK y TCS230, comunicación UART y control del motor del recolector mediante señales para un TB6612FNG | Proyecto KiCad (`.kicad_pro`), esquemático (`.kicad_sch`), diseño de PCB (`.kicad_pcb`), lista de materiales, mapa pin a pin y datos JSON |

### Vistas de los diseños

Las siguientes vistas vectoriales se generaron a partir de los diseños `.kicad_pcb` incluidos en cada ZIP. Muestran la distribución de las pistas, los pads y los componentes; no son fotografías de placas fabricadas.

<figure class="cover">
  <img src="assets/evidencias/pcb-traccion-c3-v8.svg" alt="Vista superior del diseño KiCad de la PCB de tracción para controlar las orugas">
  <figcaption>Diseño KiCad de la PCB de tracción. Es una propuesta digital; no alcanzamos a fabricarla.</figcaption>
</figure>

<figure class="cover">
  <img src="assets/evidencias/pcb-recoleccion-c3-v8.svg" alt="Vista superior del diseño KiCad de la PCB de recolección para sensores y motor del eje con cerdas">
  <figcaption>Diseño KiCad de la PCB de recolección. Es una propuesta digital; no alcanzamos a fabricarla.</figcaption>
</figure>

Estos archivos describen un diseño preliminar, no dos tarjetas terminadas. Los proyectos indican placas **ESP32-C3** y sus GPIO; nuestro hardware confirmado para el prototipo usa **SuperMini ESP32-S3**. Por eso no presentamos esos pinouts como conexiones verificadas ni afirmamos que las PCBs sean directamente compatibles con las placas instaladas. Antes de retomarlas debemos revisar el diseño para el controlador real, comprobar el esquemático y las huellas, y generar los archivos de fabricación que falten. En los ZIP no incluimos Gerber ni archivos de perforación, y no hicimos pruebas eléctricas de estas PCBs.

Este trabajo quedó incompleto: alcanzamos a diseñar las placas, pero no a fabricarlas ni integrarlas al robot. Por lo tanto, el montaje físico documentado sigue usando tarjetas perforadas y cableado de prueba donde corresponde; los diseños KiCad son evidencia de trabajo realizado, no evidencia de funcionamiento de las PCBs.

## Estado de la documentación electrónica

Conservamos el reporte fotográfico como evidencia de nuestro proceso de integración; en sus etiquetas aparecen componentes de una configuración anterior (ESP32-C3 y HW-064). No usamos esas imágenes para cambiar nuestra lista actual de componentes ni para validar el cableado de las placas S3.

Para completar los criterios de evaluación de electrónica, aún debemos:

- Un diagrama de bloques y un esquemático legible y editable que correspondan a los componentes instalados.
- El pinout real de las dos placas, las conexiones entre ellas y la distribución de alimentación.
- Modelos y corrientes de los motores, y la tensión ajustada en el XL4015.
- Confirmar las referencias y cantidades físicas de resistencias, transistor y otros componentes pasivos.
- Si fabricamos una tarjeta propia: entregar sus archivos de diseño y fabricación, además de fotos del ensamblaje. Si no la fabricamos, documentar qué tarjeta o módulos utilizamos.
- Fotos del montaje y resultados de pruebas de alimentación, motores y sensores.

Todavía no registramos mediciones ni resultados de pruebas eléctricas. Actualizaremos la documentación cuando tengamos el circuito final y evidencia del prototipo.

## Referencias

- [Espressif: ESP32-S3](https://www.espressif.com/products/socs/esp32-s3).
- [Toshiba: TB6612FNG](https://toshiba.semicon-storage.com/us/semiconductor/product/motor-driver-ics/brushed-dc-motor-driver-ics/detail.TB6612FNG.html).
- Diagrama de conexiones V8 que recibimos; lo conservamos como referencia no validada para el pinout.
