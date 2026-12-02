# Electrónica

## Documentación recibida y versión

El equipo reporta dos controladores SuperMini, dos drivers TB6612FNG, tres motores, sensores E18-D80NK y TCS230, batería LiPo y regulador XL4015. El diagrama V8 está fechado el 27/11/2026; la descripción de componentes se recibió el 2/12/2026. **Existen diferencias entre ambas fuentes: el PDF se conserva como referencia, no como cableado final validado.**

[Descargar diagrama completo V8 — 5 páginas](assets/electronica/Diagrama_Conexion_Dos_ESP32_V8.pdf).

## Identificación de los controladores

Se utilizan **dos placas**; “de 3 piezas” corresponde al texto del paquete comercial y no a la cantidad instalada. El anuncio aportado dice **SuperMini ESP32-S3**, mientras que las cinco hojas del diagrama identifican **ESP32-C3 SuperMini HW-466AB**. No se ha recibido fotografía legible del chip ni enlace de compra para resolver esta diferencia. El modelo instalado permanece pendiente de confirmación y no se traslada el pinout del C3 a un S3.

Espressif confirma Wi-Fi de 2.4 GHz y Bluetooth LE para la familia S3. Estas características comerciales no identifican por sí solas una placa. La app indicada por el equipo es Arduino Bluetooth; falta su enlace o versión y confirmar el funcionamiento BLE utilizado.

## Arquitectura del diagrama V8

- Controlador A: enlace BLE con el operador y control de los dos motores de las orugas mediante TB1.
- Controlador B: lectura del infrarrojo y del color, y accionamiento del recolector mediante TB2.
- Comunicación A–B: UART con TX/RX cruzados y masa común; una resistencia de 220 Ω en cada transmisión.
- TB1: canales A y B para tracción izquierda y derecha. TB2: canal A para escobilla, canal B sin motor.

**Los sensores se conectan al controlador B mediante sus circuitos de adaptación; no son controlados ni alimentados desde las salidas del puente H.** En V8, TB2 tiene PWM fijo alto y se habilita por STBY: documenta encendido/apagado, no regulación PWM de velocidad desde ese pin PWM.

## Motores y drivers

| Elemento | Cantidad | Datos aportados por el equipo |
|---|---:|---|
| Motores de orugas | 2 | 6–12 V; nominal 12 V CC; 170–350 rpm sin carga; 100 mA sin carga; 100 g por motor |
| Motorreductor amarillo de cerdas | 1 | Reportado como 12 V; referencia, velocidad y corriente pendientes |
| Módulos TB6612FNG | 2 | Uno para tracción y otro para el recolector |

Los 100 mA son corriente **sin carga**, no corriente de arranque o bloqueo. Toshiba especifica 1.2 A promedio y 3.2 A de pico para el integrado, bajo las condiciones de su ficha; el pico no es capacidad continua del módulo. Falta contrastar corriente de bloqueo y disipación del montaje. El PDF menciona motores Pololu y una advertencia condicional para 37D, pero esa marca y ese modelo **no están confirmados** por los datos actuales.

## Sensores

### Infrarrojo E18-D80NK

La imagen aportada identifica **E18-D80NK** y anuncia un alcance ajustable de 3–80 cm. Es una referencia comercial, no una medición del robot. En el V8 se usa como detector digital de presencia: detección en LOW, no como una lectura numérica de distancia. Marrón: +5 V; azul: GND; negro: salida hacia el adaptador de niveles.

![Referencia comercial aportada del sensor E18-D80NK](assets/electronica/sensor-E18-D80NK.jpeg)

El V8 lleva pull-up R5 de 10 kΩ a 5 V y divisor R6 de 100 kΩ / R7 de 150 kΩ; indica aproximadamente 2.88 V en la entrada sin detección. La imagen comercial no sustituye ese adaptador para conectar con la lógica del ESP.

### Color TCS230

El modelo reportado es **TCS230**, situado encima del compartimento para dos latas. En V8 recibe 5 V y entrega pulsos mediante OUT; S2/S3 seleccionan el filtro. Q1 adapta la salida a 3.3 V e invierte los pulsos conservando su frecuencia. Falta calibrar las latas negras y las negras con franja amarilla, controlar iluminación y verificar ocultamientos entre las dos latas.

## Alimentación

| Componente | Identificación reportada | Estado |
|---|---|---|
| Batería | Gens Ace LiPo 3300 mAh, 11.1 V, 50C, 3S1P, XT60 | Datos de etiqueta aportados; autonomía sin medir |
| Regulador | XL4015, módulo anunciado como 50 W / 5 A | Cantidad reportada: uno; tensión de salida y corriente real pendientes |

El V8 dibuja **dos convertidores**, a 5 V para lógica/sensores y a 6 V para un motor TT de 3–6 V. La descripción actual indica un motor de **12 V** y un XL4015. Debe confirmarse cuál es la configuración instalada antes de presentar un esquema definitivo. La potencia comercial del módulo no demuestra entrega continua de 5 A en las condiciones del robot.

Según V8: J1 recibe únicamente 5 V regulados; las redes 3V3_A y 3V3_B permanecen separadas, con GND común. Los retornos de motores van por cables directos al punto común. JP1 se abre antes de conectar el USB de la placa correspondiente. Estas indicaciones pertenecen al diseño C3 del PDF y deben revisarse con la placa real.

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

## Evidencias y pendientes B13–B18

Disponibles: diagrama PDF, identificación de componentes y BOM documental. Pendientes: resolver C3/S3 y alimentación del recolector, referencia exacta de motores, esquema editable, proyecto editable de tarjeta, fotos de fabricación y mediciones eléctricas. No se declaran pruebas aprobadas ni tarjeta fabricada a partir de un dibujo.

[Descargar BOM electrónica](assets/bom_electronica.csv).

## Referencias técnicas

- [Espressif: ESP32-S3](https://www.espressif.com/products/socs/esp32-s3).
- [Toshiba: TB6612FNG](https://toshiba.semicon-storage.com/us/semiconductor/product/motor-driver-ics/brushed-dc-motor-driver-ics/detail.TB6612FNG.html).
- Diagrama V8 y descripción del equipo: fuentes de configuración del proyecto.
