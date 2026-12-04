# Firmware

Código MicroPython de las dos placas ESP32-S3 SuperMini.

| Carpeta | Placa | Función |
|---|---|---|
| `placa_a/main.py` | ESP A | Servidor BLE, decodificación de órdenes, tracción (TB1) y reenvío a la placa B |
| `placa_b/main.py` | ESP B | Escobilla (TB2), sensor IR E18-D80NK y sensor de color TCS230 |

## Requisitos

| Recurso | Versión | Uso |
|---|---|---|
| MicroPython `ESP32_GENERIC_S3` | v1.29.0 | Intérprete en cada placa |
| esptool | 4.x o superior | Grabar el intérprete |
| Thonny (o `mpremote`) | 4.x | Copiar `main.py` y ver la consola |
| Arduino Bluetooth Control (broxcode) | Android, modo BLE | Mando del operador |

Módulos usados (incluidos en MicroPython): `machine` (`Pin`, `PWM`, `UART`, `time_pulse_us`), `bluetooth`, `micropython`, `time`. No se requieren librerías externas.

## Carga

1. Conectar la placa por USB-C **sin** la batería conectada al robot.
2. Grabar MicroPython (solo la primera vez):

   ```bash
   esptool.py erase_flash
   esptool.py --baud 460800 write_flash 0 ESP32_GENERIC_S3-20260824-v1.29.0.bin
   ```

   Si el puerto no aparece, mantener **BOOT** presionado al conectar el cable.
3. En Thonny, elegir *MicroPython (ESP32)*, abrir `placa_a/main.py` (o `placa_b/main.py`) y guardarlo en la placa como `main.py`.
4. Reiniciar la placa. La consola debe mostrar `Placa A lista` o `Placa B lista`.

## Configuración de la app

1. En Arduino Bluetooth Control, conectar por **BLE** al dispositivo `LimpiaPlayas`.
2. Seleccionar como característica de escritura `6E400002-…` y como notificación `6E400003-…` (servicio UART de Nordic).
3. En el modo *Arrow keys* asignar: arriba `F`, abajo `B`, izquierda `L`, derecha `R` y, al soltar, `S`.
4. En el modo *Buttons* asignar: `C` (escobilla ON), `c` (escobilla OFF), `X` (paro total) y `3`, `6`, `9` (velocidad).

## Calibración del color

Con la placa B conectada a Thonny, colocar una lata negra y luego una con franja amarilla bajo el sensor. La consola imprime `R=… G=… B=… -> clase` cada segundo. Ajustar `UMBRAL_AMARILLO` en `placa_b/main.py` a un valor intermedio entre las razones `(R+G)/2/B` medidas para cada tipo.

## Pines

Los pines están declarados al inicio de cada `main.py` y deben coincidir con `datos/conexiones.csv`, de donde se generan los diagramas de la documentación.
