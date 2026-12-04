# 3. Electrónica

## Diagrama de bloques

<figure class="diagram"><a href="assets/diagramas/bloques.svg"><img src="assets/diagramas/bloques.svg" alt="Diagrama de bloques: batería, interruptor, XL4015, dos ESP32-C3, dos TB6612FNG, tres motores, sensor IR y sensor de color"></a><figcaption>Figura 14. Diagrama de bloques del hardware instalado. Clic para ampliar.</figcaption></figure>

El sistema tiene dos nodos de control. La **placa A** recibe las órdenes BLE y controla los dos motores de oruga a través de **TB1**. La **placa B** habilita el motor de la escobilla a través de **TB2** y lee el sensor IR y el sensor de color. Las placas intercambian órdenes y estados por UART.

## Lista de materiales electrónicos

| ID | Componente | Número de parte | Cant. | Especificación |
|---|---|---|---:|---|
| EL-01 | Placa de desarrollo | ESP32-C3 SuperMini (HW-466AB) | 2 | RISC-V 160 MHz · 4 MB flash · Wi-Fi 2.4 GHz · BLE 5.0 · lógica 3.3 V |
| EL-02 | Motorreductor de tracción | 33GB-520-18.7F · 12 V | 2 | 6–12 V · 170–350 rpm y 100 mA en vacío · 100 g |
| EL-03 | Motorreductor de escobilla | TT amarillo 12 V | 1 | Caja reductora de plástico |
| EL-04 | Puente H doble | TB6612FNG | 2 | VM 4.5–13.5 V · 1.2 A cont. / 3.2 A pico por canal |
| EL-05 | Sensor infrarrojo | E18-D80NK | 1 | 5 V · 3–80 cm ajustable · salida NPN |
| EL-06 | Sensor de color | TCS230 | 1 | 2.7–5.5 V · salida en frecuencia |
| EL-07 | Batería | Gens Ace 3S1P 3300 mAh 50C | 1 | LiPo 11.1 V (9.0–12.6 V) · XT60 |
| EL-08 | Convertidor reductor | XL4015 (módulo HW-064) | 1 | 8–36 V → 5.0 V ajustado · 5 A máx. |
| EL-09 | Transistor NPN | 2N3904 | 1 | Adaptador del TCS230 (Q1) |
| EL-10 | Resistencias | 220 Ω ×2 · 10 kΩ ×4 · 47 kΩ ×1 · 100 kΩ ×2 · 150 kΩ ×1 | 10 | 1/4 W; las del divisor IR al 1 % |
| EL-11 | Interruptor general | ≥ 5 A | 1 | En el positivo de la batería |

[Descargar BOM electrónica (CSV)](assets/bom_electronica.csv)

El módulo reductor tiene serigrafiado **HW-064**, que es el código de placa del módulo XL4015 de 5 A; no se trata de un componente distinto.

## Alimentación

<figure class="diagram"><a href="assets/diagramas/alimentacion.svg"><img src="assets/diagramas/alimentacion.svg" alt="Distribución de alimentación: VBAT a TB1, TB2 y XL4015; 5 V a placas y sensores"></a><figcaption>Figura 15. Rutas de potencia (VBAT) y de lógica (5 V y 3.3 V).</figcaption></figure>

| Riel | Origen | Cargas | Comprobación |
|---|---|---|---|
| VBAT 9.0–12.6 V | Batería tras el interruptor | VM de TB1 y TB2; entrada del XL4015 | Máximo 12.6 V < 13.5 V permitido en VM del TB6612FNG ✓ |
| 5 V | XL4015 | Pin 5V de ambas ESP32-C3, TCS230, E18-D80NK | Consumo estimado < 0.6 A frente a 5 A disponibles ✓ |
| 3.3 V A / 3.3 V B | Regulador interno de cada ESP | VCC lógico de su TB6612FNG; S1 del TCS230 y pull-up de Q1 (B) | Los dos 3.3 V no se unen entre sí |

**Corriente de los motores.** Cada motor de oruga (33GB-520-18.7F) consume 100 mA en vacío, muy por debajo de 1.2 A continuos por canal del TB6612FNG. La corriente de arranque y de bloqueo no está en la ficha del motor; debe medirse (prueba E-03) para confirmar que no supera 3.2 A de pico.

**Autonomía estimada.** Con la capacidad útil de la batería (80 % de 3.3 Ah) y una corriente media supuesta de 2 A para todo el robot en marcha: t ≈ 0.8 · 3.3 Ah / 2 A ≈ **1.3 h**. Este valor es una estimación; la medición queda en la prueba E-04.

**Procedimiento seguro.** Ajustar el XL4015 a 5.0 V con multímetro **antes** de conectar las placas; desconectar la batería para programar por USB-C; cargar la LiPo con cargador balanceador.

## Conexiones de la placa A

<figure class="diagram"><a href="assets/diagramas/conexiones-traccion.svg"><img src="assets/diagramas/conexiones-traccion.svg" alt="Conexiones de la ESP32-C3 A con el TB6612FNG de tracción y los dos motores"></a><figcaption>Figura 16. Placa A: tracción, enlace UART y alimentación.</figcaption></figure>

<!-- PINES:ESP A -->

TB1 maneja el motor izquierdo con el canal A y el derecho con el canal B. Con STBY en bajo (por la resistencia de 10 kΩ a GND) los motores quedan libres hasta que el programa arranca. Las tierras de potencia (PGND) van con cable directo al negativo de la batería para que la corriente de los motores no circule por la placa perforada.

## Conexiones de la placa B

<figure class="diagram"><a href="assets/diagramas/conexiones-recoleccion.svg"><img src="assets/diagramas/conexiones-recoleccion.svg" alt="Conexiones de la ESP32-C3 B con el E18-D80NK, el TCS230 y el TB6612FNG de la escobilla"></a><figcaption>Figura 17. Placa B: sensores, escobilla y enlace UART.</figcaption></figure>

<!-- PINES:ESP B -->

La escobilla solo gira en un sentido, así que TB2 usa el canal A con AIN1 y PWMA fijos a 3.3 V y AIN2 a GND; la placa B la enciende o apaga con STBY. El TCS230 trabaja con escala de frecuencia del 2 % (S0 = GND, S1 = 3.3 V). Los pines de la placa B corresponden al diagrama V8 y deben confirmarse con su código.

## Adaptación de señales

<figure class="diagram"><a href="assets/diagramas/adaptacion-senales.svg"><img src="assets/diagramas/adaptacion-senales.svg" alt="Divisor resistivo para el sensor IR y adaptador con transistor 2N3904 para el TCS230"></a><figcaption>Figura 18. Circuitos de adaptación de 5 V a 3.3 V.</figcaption></figure>

Los dos sensores se alimentan a 5 V y sus salidas no pueden entrar directamente al ESP32-C3, cuyas entradas toleran 3.3 V.

- **E18-D80NK.** Su salida es un transistor NPN de colector abierto. R5 la lleva a 5 V y el divisor R6–R7 baja el nivel alto a 5 · (250/260) · (150/250) ≈ **2.88 V**, que el ESP lee como HIGH. Al detectar una lata la salida se va a ≈ 0 V (LOW).
- **TCS230.** Q1 (2N3904) funciona como interruptor: con 5 V en la base (por R2) satura y lleva la entrada a 0 V; con 0 V queda en corte y R3 eleva la entrada a 3.3 V. La señal llega invertida pero con la misma frecuencia, que es la magnitud medida. Con I<sub>B</sub> ≈ 84 µA e I<sub>C</sub> = 0.33 mA, Q1 satura con holgura (β mínimo ≈ 4).

## Tarjetas

El circuito se soldó en **tarjetas perforadas Steren**: una para la placa A con TB1 y otra para la placa B con TB2, los adaptadores de señal y los conectores de los sensores. Antes se probó todo en protoboard.

<div class="gallery">
<figure><img src="assets/evidencias/protoboard-dos-placas.jpg" alt="Protoboard con las dos placas de control y el cableado de prueba"><figcaption>Figura 19. Prueba inicial en protoboard.</figcaption></figure>
<figure><img src="assets/evidencias/placa-perforada-alimentacion-driver.jpg" alt="XL4015 junto a la tarjeta perforada con TB6612FNG y ESP32-C3"><figcaption>Figura 20. Tarjeta perforada de tracción (ESP A + TB1) junto al XL4015.</figcaption></figure>
<figure><img src="assets/evidencias/prueba-driver-placa-perforada.jpg" alt="Tarjeta perforada del driver conectada con caimanes para prueba de banco"><figcaption>Figura 21. Prueba de banco de la tarjeta de tracción.</figcaption></figure>
<figure><img src="assets/evidencias/sensor-color-prueba.jpg" alt="Módulo TCS230 conectado a la protoboard para prueba"><figcaption>Figura 22. Prueba del sensor de color.</figcaption></figure>
</div>

### Diseño de PCB (no fabricado)

Para sustituir las tarjetas perforadas se diseñaron en KiCad dos PCB de una cara con el mismo circuito: **tracción** (ESP A + conectores de TB1) y **recolección** (ESP B, adaptadores, conectores de sensores y de TB2). Los diseños no se mandaron a fabricar; se presentan como propuesta de mejora.

<div class="gallery contain">
<figure><img src="assets/electronica/pcb-traccion-c3-v8.svg" alt="Vista de la PCB de tracción en KiCad"><figcaption>PCB de tracción · <a href="assets/electronica/Traccion_C3_V8.zip">proyecto KiCad</a></figcaption></figure>
<figure><img src="assets/electronica/pcb-recoleccion-c3-v8.svg" alt="Vista de la PCB de recolección en KiCad"><figcaption>PCB de recolección · <a href="assets/electronica/Recoleccion_C3_V8.zip">proyecto KiCad</a></figcaption></figure>
</div>

Cada ZIP contiene el proyecto (`.kicad_pro`), el esquemático (`.kicad_sch`), la PCB (`.kicad_pcb`), la lista de materiales y el mapa pin a pin. El [diagrama de conexiones V8 (PDF)](assets/electronica/Diagrama_Conexion_Dos_ESP32_V8.pdf) corresponde a este mismo circuito, con dos diferencias respecto al robot: el motor de la escobilla se alimenta de la batería (no de un convertidor de 6 V) y el regulador de 5 V es el XL4015.

Los pines de las figuras 16 y 17 se generan de [`conexiones.csv`](assets/conexiones.csv) y coinciden con el código de la placa A.

## Pruebas por bloques

Protocolo previo a la integración. Cada prueba se hace con el bloque aislado y se registra el valor medido.

| ID | Bloque | Procedimiento | Valor esperado | Resultado |
|---|---|---|---|---|
| E-01 | XL4015 | Medir OUT+ sin carga y con las dos placas conectadas | 5.0 ± 0.1 V | Pendiente |
| E-02 | 3.3 V de cada placa | Medir pin 3V3 con la placa en marcha | 3.3 ± 0.1 V | Pendiente |
| E-03 | TB1 + motores | Avance y giro desde la app; medir corriente en VM con oruga frenada | Pico < 3.2 A por canal (confirma `TRACCION_VALIDADA = True`) | Giro verificado en banco; corriente pendiente |
| E-04 | Batería | Medir VBAT al inicio y tras 5 min de operación | > 10.5 V tras 5 min | Pendiente |
| E-05 | TB2 + escobilla | Órdenes `B:1;` y `B:0;` desde la app | Gira / se detiene | Pendiente |
| E-06 | E18-D80NK | Acercar una lata y medir el GPIO | 2.9 V libre · < 0.3 V con lata; `IR:1` en la app | Pendiente |
| E-07 | TCS230 + Q1 | `CAL:A;` y `CAL:B;` con cada tipo de lata; leer `FR` `FG` `FB` `FC` | Referencias separadas (sin `REF_PARECIDAS`) | Pendiente |
| E-08 | UART A ↔ B | Enviar `INFO;` y revisar `LINK_B:1` | Enlace activo con CRC válido | Pendiente |
