# 4. Programación e interfaz

## Arquitectura

<figure class="diagram"><a href="assets/diagramas/arquitectura-software.svg"><img src="assets/diagramas/arquitectura-software.svg" alt="Arquitectura del software: app, firmware de la placa A y firmware de la placa B con sus módulos"></a><figcaption>Figura 22. Módulos del firmware y mensajes entre la app y las dos placas.</figcaption></figure>

El firmware está escrito en **MicroPython** y se divide en dos programas independientes, uno por placa:

- **Placa A** (`firmware/placa_a/main.py`): publica un servicio BLE tipo UART, decodifica las órdenes de un carácter, controla TB1 y reenvía a la placa B las órdenes de la escobilla. También reenvía a la app los mensajes de estado que llegan de B.
- **Placa B** (`firmware/placa_b/main.py`): atiende las órdenes UART, enciende o apaga la escobilla, vigila el sensor IR y mide el color cada segundo.

## Protocolo de comandos

| Carácter | Origen → destino | Acción |
|---|---|---|
| `F` `B` `L` `R` | App → A | Avanzar, retroceder, girar a la izquierda, girar a la derecha |
| `S` | App → A | Detener las orugas |
| `1` … `9` | App → A | Velocidad del 20 % al 100 % (se aplica al movimiento en curso) |
| `C` / `c` | App → A → B | Encender / apagar la escobilla |
| `X` | App → A → B | Paro total; también se genera al perder la conexión BLE |
| `IR:1` / `IR:0` | B → A → App | Objeto detectado / zona libre |
| `COL:N` / `COL:A` | B → A → App | Lata negra / lata con franja amarilla |
| `VEL:n` | A → App | Confirmación de la velocidad en % |

La clasificación compara la razón (R + G) / 2 / B de las frecuencias del TCS230 con un umbral (`UMBRAL_AMARILLO`) que se calibra con latas reales.

## Diagrama de flujo

<figure class="diagram"><a href="assets/diagramas/flujo-firmware.svg"><img src="assets/diagramas/flujo-firmware.svg" alt="Diagrama de flujo del lazo principal de la placa A y de la placa B"></a><figcaption>Figura 23. Lazo principal de cada placa.</figcaption></figure>

## Organización en funciones

| Archivo | Clase o función | Entrada | Salida | Propósito |
|---|---|---|---|---|
| `placa_a/main.py` | `Motor.mover(vel)` | Velocidad −100…100 % | Pines IN1/IN2 y PWM | Un canal del TB6612FNG |
| | `Traccion.orden(c)` | `F B L R S` | Velocidad de cada oruga | Tabla de movimientos diferenciales |
| | `Traccion.aplicar(izq, der)` | Velocidades | STBY y motores | Habilita TB1 solo si hay movimiento |
| | `EnlaceBLE` | Eventos BLE | Cola de caracteres; `enviar()` | Servicio UART BLE, anuncio y paro al desconectar |
| | `procesar(c, …)` | Un carácter | Tracción, UART o mensaje | Decodificador de órdenes |
| | `main()` | — | — | Inicialización y lazo principal |
| `placa_b/main.py` | `frecuencia(pin)` | Señal del TCS230 | Hz | Mide n periodos con `time_pulse_us` |
| | `leer_color(…)` | Pines S2, S3, OUT | (R, G, B) en Hz | Recorre los tres filtros |
| | `clasificar(r, g, b)` | Frecuencias | `N`, `A` o `?` | Decide el tipo de lata |
| | `main()` | UART, IR, color | STBY, mensajes | Lazo principal |

Los pines y constantes de calibración están al inicio de cada archivo.

## Librerías y herramientas

| Recurso | Versión | Uso |
|---|---|---|
| MicroPython `ESP32_GENERIC_S3` | v1.29.0 | Intérprete de ambas placas |
| `machine` (`Pin`, `PWM`, `UART`, `time_pulse_us`) | Incluido | GPIO, PWM a 1 kHz, UART1 y medición de pulsos |
| `bluetooth`, `micropython.const` | Incluido | Servidor BLE (servicio UART de Nordic) |
| `time` | Incluido | Retardos y temporización |
| esptool | 4.x | Grabar MicroPython |
| Thonny | 4.x | Cargar `main.py` y consola serie |
| Arduino Bluetooth Control (broxcode) | Android | Mando del operador por BLE |

No se usan librerías externas.

## Interfaz y operación

La interfaz es la app **Arduino Bluetooth Control** en modo BLE: el modo *Arrow keys* para conducir y el modo *Buttons* para la escobilla, el paro y la velocidad.

**Configuración (una vez).** Conectar por BLE a `LimpiaPlayas`; seleccionar la característica de escritura `6E400002-…` y la de notificación `6E400003-…`; asignar `F`, `B`, `L`, `R` a las flechas y `S` al soltar; crear botones `C`, `c`, `X`, `3`, `6`, `9`.

**Operación.**

1. Verificar la batería cargada y el XL4015 en 5.0 V.
2. Colocar el robot en el suelo y encender el interruptor general.
3. Abrir la app y conectar a `LimpiaPlayas`; la app muestra `IR:0` cuando B reporta.
4. Elegir velocidad (`3`, `6` o `9`) y conducir con las flechas.
5. Antes de llegar a la lata, encender la escobilla (`C`) y avanzar despacio hasta que la lata suba a la tolva.
6. Leer `COL:N` o `COL:A` para saber el tipo de lata almacenada.
7. Apagar la escobilla (`c`). Ante cualquier problema, `X` detiene todo.
8. Al terminar, apagar el interruptor y desconectar la batería.

Pendiente: capturas de pantalla de la app configurada.

## Código fuente

- [Descargar firmware completo (ZIP)](assets/firmware/firmware-limpia-playas.zip)
- [Placa A · `main.py`](assets/firmware/placa_a_main.py) · [Placa B · `main.py`](assets/firmware/placa_b_main.py)
- [Instrucciones de carga y calibración](https://github.com/EmilioA12/robot-limpia-playas/tree/main/firmware)

**Carga.** Grabar MicroPython con `esptool.py --baud 460800 write_flash 0 ESP32_GENERIC_S3-20260824-v1.29.0.bin`; luego, desde Thonny, guardar cada archivo en su placa con el nombre `main.py` y reiniciar. La consola debe mostrar `Placa A lista` o `Placa B lista`.
