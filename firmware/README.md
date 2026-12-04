# Firmware

Código MicroPython de las dos placas ESP32-C3 SuperMini.

| Archivo | Placa | Función |
|---|---|---|
| `placa_a/main.py` | ESP A | BLE (FFE0/FFE1), intérprete de órdenes, conducción diferencial con rampas (TB1), enlace UART con B |
| `placa_b/main.py` | ESP B | Escobilla (TB2), sensor IR, sensor de color, conteo y calibración (sin Bluetooth) |

## Requisitos

| Recurso | Versión | Uso |
|---|---|---|
| MicroPython `ESP32_GENERIC_C3` | v1.29.0 | Intérprete en cada placa |
| esptool | 4.x | Grabar MicroPython |
| Thonny | 4.x | Copiar `main.py` y consola |
| Arduino Bluetooth Control (broxcode) | Android, modo BLE | Mando del operador |

Solo módulos incluidos en MicroPython: `machine`, `bluetooth`, `json`, `select`, `sys`, `time`, `os`.

## Carga

1. Desconectar la batería del robot y conectar la placa por USB-C.
2. Grabar MicroPython (solo la primera vez):

   ```bash
   esptool.py erase_flash
   esptool.py --baud 460800 write_flash 0 ESP32_GENERIC_C3-<fecha>-v1.29.0.bin
   ```

3. En Thonny, guardar el archivo en la placa como `main.py` y reiniciar.

## Antes de conducir

`TRACCION_VALIDADA` (placa A) habilita las orugas; está en `True`. Con `False` las orugas quedan bloqueadas y el resto funciona. Falta registrar la corriente de los motores 33GB-520-18.7F con el TB6612FNG.

## Calibración del color

Con cada tipo de lata frente al sensor, enviar `CAL:A;` y `CAL:B;` desde la app (o desde la consola de la placa B si la placa A no está conectada). Las referencias se guardan en `calibracion_latas_v8.json` en la flash de la placa B.

## Órdenes de la app

`D:F;` `D:B;` `D:L;` `D:R;` `D:FL;` `D:FR;` `D:BL;` `D:BR;` · `S;` soltar · `B:1;` / `B:0;` escobilla · `V:55;` velocidad · `STOP;` paro total · `CAL:A;` `CAL:B;` calibrar color · `RESET;` conteos en cero · `INFO;`.

Los pines están al inicio de cada `main.py` y deben coincidir con `datos/conexiones.csv`.
