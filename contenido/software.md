# 4. Programación e interfaz

## Arquitectura

<figure class="diagram"><a href="assets/diagramas/arquitectura-software.svg"><img src="assets/diagramas/arquitectura-software.svg" alt="Arquitectura del software: app, firmware de la placa A y módulos de la placa B"></a><figcaption>Figura 22. Módulos del firmware y mensajes entre la app y las dos placas.</figcaption></figure>

El firmware está escrito en **MicroPython** y corre en las dos ESP32-C3 SuperMini como programas independientes (`main.py` en cada placa).

- **Placa A** (`firmware/placa_a/main.py`, integración V8.2): servidor BLE compatible con HM-10, intérprete de órdenes de texto, conducción diferencial con rampas de aceleración y enlace UART con la placa B. Publica en la app un resumen del estado cada segundo.
- **Placa B**: controla la escobilla, lee el sensor IR y el sensor de color, cuenta y clasifica las latas y atiende la calibración. Su código se incorporará al repositorio; las funciones descritas aquí se deducen del protocolo que usa la placa A.

## Protocolo de comandos

Cada orden de la app es texto terminado en `;`.

| Orden | Acción |
|---|---|
| `D:F;` `D:B;` `D:L;` `D:R;` | Avanzar, retroceder, girar a la izquierda o a la derecha |
| `D:FL;` `D:FR;` `D:BL;` `D:BR;` | Avance o retroceso en diagonal |
| `S;` | Soltar el mando: detiene las orugas, la escobilla sigue igual |
| `B:1;` / `B:0;` | Encender / apagar la escobilla |
| `V:55;` | Velocidad máxima en % (0–100; inicial 55 %) |
| `J:x,y;` · `{"x":…,"y":…}` | Joystick analógico (±100) |
| `STOP;` | Paro total: orugas y escobilla |
| `CAL:A;` / `CAL:B;` / `RESET;` | Calibrar la referencia de color del tipo A o B / operación de reinicio en la placa B |
| `INFO;` | Imprime el estado completo en la consola |

Las órdenes de dirección deben repetirse mientras se mantiene el botón: si no llega una nueva en 600 ms (350 ms en modo flechas, 800 ms en joystick) las orugas se detienen solas.

**Enlace entre placas.** UART1 a 115200 baud. Cada trama es `@{JSON}*CRC16\n`; el CRC descarta tramas dañadas por ruido. La placa A envía cada 200 ms un **latido** `H` con la orden de escobilla (`b`) y, cuando se pide, una operación `OP` (calibración o reinicio). La placa B responde con tramas de **estado** `S` y confirmaciones `ACK`. Cada placa genera un identificador de sesión al arrancar, para que un mensaje viejo no reactive la escobilla tras un reinicio.

**Estado mostrado en la app** (líneas de ≤ 20 bytes): `TOTAL`, `A`, `B`, `U` (latas contadas por tipo), `IR`, `BR` (escobilla), `VL`/`VR` (velocidad de cada oruga), `TIPO`, `LINK_B`, `CAL`, `FR`/`FG`/`FB`/`FC` (frecuencias del sensor de color) y `MSG`.

## Diagrama de flujo

<figure class="diagram"><a href="assets/diagramas/flujo-firmware.svg"><img src="assets/diagramas/flujo-firmware.svg" alt="Diagrama de flujo del lazo principal de la placa A"></a><figcaption>Figura 23. Lazo principal de la placa A (`RobotA.paso`, cada 2 ms).</figcaption></figure>

## Organización en funciones

| Clase o función | Entrada | Salida | Propósito |
|---|---|---|---|
| `EnlaceUART` · `enviar`, `atender_tx`, `recibir`, `crc` | Diccionarios / bytes UART | Tramas `@JSON*CRC` | Enlace con la placa B sin bloquear el lazo |
| `ConsolaUSB.atender` | Texto desde Thonny | `comando()` | Probar órdenes sin teléfono |
| `zona_muerta(v)` | −1…1 | −1…1 | Ignora valores pequeños del joystick (8 %) |
| `mezclar(x, y, limite)` | Giro y avance | Consigna de cada oruga | Conducción diferencial con ganancia de giro 0.75 |
| `MotorSuave.actualizar` | Consigna, dt | IN1, IN2, PWM | Rampa de aceleración (0.85/s) y frenado (1.8/s); pausa de 50 ms al invertir |
| `EnlaceBLE` · `irq`, `poner`, `atender` | Eventos BLE | Cola de órdenes, notificaciones | Servicio FFE0/FFE1; un solo teléfono |
| `RobotA.comando(texto)` | Orden de texto | Consignas, escobilla, operaciones | Intérprete del protocolo |
| `RobotA.latido` · `enviar_b` · `recibir_b` | Estado interno / tramas de B | Tramas H, OP | Coordinación con la placa B |
| `RobotA.controlar(ahora)` | Consignas y tiempos | TB1 | Tiempos límite del mando, mezcla y rampas |
| `RobotA.estado()` | Estado de B y motores | Líneas para la app | Telemetría cada segundo |
| `RobotA.paso` / `ejecutar` / `cerrar` | — | — | Lazo principal y apagado seguro |

Parámetros ajustables al inicio del archivo: pines, `VELOCIDAD_INICIAL`, `GANANCIA_GIRO`, `ACELERACION`, `DECELERACION`, `PWM_HZ` (20 kHz) y tiempos límite.

**Bandera de seguridad.** `TRACCION_VALIDADA = False` mantiene las orugas deshabilitadas hasta comprobar la corriente de los motores 33GB-520-18.7F con el TB6612FNG (prueba E-03). Para conducir hay que cambiarla a `True`.

## Librerías y herramientas

| Recurso | Versión | Uso |
|---|---|---|
| MicroPython `ESP32_GENERIC_C3` | v1.29.0 | Intérprete de ambas placas |
| `machine` (`Pin`, `PWM`, `UART`) | Incluido | GPIO, PWM a 20 kHz, UART1 |
| `bluetooth` | Incluido | Servidor BLE |
| `json` / `ujson`, `select` / `uselect`, `sys`, `time`, `os` | Incluido | Tramas, consola USB, tiempos, identificador de sesión |
| Thonny | 4.x | Cargar `main.py` y consola |
| esptool | 4.x | Grabar MicroPython |
| Arduino Bluetooth Control (broxcode) | Android, modo BLE | Mando del operador |

No se usan librerías externas.

## Interfaz y operación

La interfaz es la app **Arduino Bluetooth Control** en modo BLE, conectada al dispositivo `PLAYA-C3-A` (servicio `FFE0`, característica `FFE1`, como un módulo HM-10).

**Configuración (una vez).** En el mando de flechas asignar `D:F;`, `D:B;`, `D:L;`, `D:R;` y, al soltar, `S;`, con repetición mientras se mantiene presionado. Crear botones `B:1;`, `B:0;`, `STOP;`, `V:40;`, `V:70;` y `V:100;`.

**Operación.**

1. Revisar la batería cargada y el XL4015 en 5.0 V.
2. Colocar el robot en el suelo y encender el interruptor general.
3. Conectar la app a `PLAYA-C3-A`; esperar `LINK_B:1` en la pantalla.
4. Elegir velocidad y conducir con las flechas.
5. Cerca de la lata, encender la escobilla (`B:1;`) y avanzar despacio hasta que la lata entre a la tolva.
6. Leer `TIPO` y el conteo `TOTAL` en la app.
7. Apagar la escobilla (`B:0;`). Ante cualquier problema, `STOP;`.
8. Al terminar, apagar el interruptor y desconectar la batería.

Pendiente: capturas de pantalla de la app configurada.

## Código fuente

- [Placa A · `main.py`](assets/firmware/placa_a_main.py) · [Firmware completo (ZIP)](assets/firmware/firmware-limpia-playas.zip)
- Placa B · pendiente de incorporar.

**Carga.** Grabar MicroPython (`esptool.py --baud 460800 write_flash 0 ESP32_GENERIC_C3-…-v1.29.0.bin`); en Thonny, elegir *MicroPython (ESP32)*, guardar el archivo en la placa como `main.py` y reiniciar. La consola muestra `ESP A / PCB V8 / INTEGRACION V8.2`. Desconectar la batería del robot mientras la placa está conectada por USB.
