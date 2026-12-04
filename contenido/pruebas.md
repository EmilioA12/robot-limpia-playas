# 5. Integración y pruebas

## Integración física

<div class="gallery">
<figure><img src="assets/evidencias/cableado-en-tolva.jpg" alt="Cableado instalado dentro de la tolva"><figcaption>Figura 26. Cableado de motores y sensores dentro de la tolva.</figcaption></figure>
<figure><img src="assets/evidencias/montaje-compartimento.jpeg" alt="Carrocería sobre las orugas con cables y motorreductor de la escobilla"><figcaption>Figura 27. Carrocería montada; cables de motores hacia la tolva.</figcaption></figure>
</div>

El cableado de motores y sensores se concentra en la tolva (figura 26). Los cables de potencia (VBAT y retornos de motor) se tienden separados de los de señal, como indica la [sección 3](electronica.html#alimentacion).

Pendiente: fotografía final con batería, placas y drivers instalados y señalados.

## Resultados de pruebas

| ID | Fecha | Prueba | Condición | Resultado | Acción |
|---|---|---|---|---|---|
| P-01 | 21/10/2026 | Desplazamiento (V0) | Arena exterior | **Falló:** no avanzó. Par del motor 0.2 N·m frente a ≈ 1 N·m estimado como necesario | Cambio a chasis de orugas con motores de 12 V (V1) |
| P-02 | 01/12/2026 | Captura de lata | Mesa, 1 lata | **Falló:** las cerdas no tuvieron agarre suficiente | Se añadieron más haces de cerdas |
| P-03 | 01/12/2026 | Control de orugas desde la app | Banco | **Correcto:** adelante, atrás y giro responden | — |
| P-04 | 02/12/2026 | Captura de lata con cerdas corregidas | Mesa, 1 lata | **Correcto:** la lata sube a la tolva | — |

<figure class="diagram"><video controls preload="metadata" poster="assets/evidencias/v0-atascado-arena.jpg" style="width:100%;border-radius:8px"><source src="assets/evidencias/v0-prueba-arena.mp4" type="video/mp4"></video><figcaption>Video 1. P-01: el prototipo V0 en arena seca. Las orugas giran pero el robot no avanza sin ayuda; se concluyó que los motores no tenían par suficiente (17 s).</figcaption></figure>

[Descargar resultados (CSV)](assets/resultados_pruebas.csv) · [Reporte de integración (PDF)](assets/evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf)

<div class="gallery">
<figure><img src="assets/evidencias/prueba-control-orugas.jpg" alt="Control de las orugas desde la app del teléfono en banco"><figcaption>Figura 28. P-03: control de orugas desde el teléfono.</figcaption></figure>
<figure><img src="assets/evidencias/prueba-recoleccion-lata.jpg" alt="Lata sobre la rampa durante la prueba de captura"><figcaption>Figura 29. P-04: captura de lata.</figcaption></figure>
</div>

## Integración electrónica y software

| Orden | Entrada | Salida eléctrica | Acción esperada | Estado |
|---|---|---|---|---|
| `D:F;` / `D:B;` | App → BLE → A | AIN/BIN y PWM en TB1 | Avance / retroceso | Verificado en banco (P-03) |
| `D:L;` / `D:R;` | App → BLE → A | Canales en sentidos opuestos | Giro sobre su eje | Verificado en banco (P-03) |
| `B:1;` / `B:0;` | App → A → latido UART → B | STBY de TB2 | Escobilla gira / se detiene | Pendiente |
| Lata frente al IR | E18 → divisor → B → A | `IR:1`; `TOTAL` + 1 | Conteo en la app | Pendiente |
| Lata frente al TCS230 | TCS230 → Q1 → B → A | `TIPO`; conteo `A`, `B` o `U` | Tipo en la app | Pendiente |
| `CAL:A;` / `CAL:B;` | App → A → OP → B | Referencia guardada en flash | `MSG:CAL_A_OK` | Pendiente |
| Mando soltado o desconexión BLE | Tiempo límite / evento BLE en A | STBY bajo en TB1; latido `b=0` | Paro | Pendiente |

## Modos de operación

El robot tiene un único modo de control, **teleoperado por BLE**, con tres funciones que se activan desde la app:

| Función | Acceso | Evidencia |
|---|---|---|
| Conducción (8 direcciones, velocidad 0–100 %) | Flechas `D:…;` y botones `V:…;` | Prueba de banco P-03 (figura 28); video pendiente de subir |
| Recolección (escobilla) | Botones `B:1;` / `B:0;` | Pendiente |
| Calibración de color y conteo | Botones `CAL:A;`, `CAL:B;`, `RESET;` | Pendiente |
| Paro total | Botón `STOP;` o desconexión | Pendiente |

## Prueba funcional completa

Protocolo: en una superficie de arena de 2 × 1 m, colocar dos latas (una de cada tipo) a 1 m del robot. Con un solo video continuo: conducir hasta la primera lata, encender la escobilla, capturarla, leer su color en la app; repetir con la segunda y recorrer 1 m con giros. Registrar tiempo total, latas capturadas, latas retenidas, clasificación mostrada y atascos.

| Métrica | Fórmula | Resultado |
|---|---|---|
| Eficiencia de captura | latas en tolva / latas colocadas | Pendiente |
| Retención | latas al final / latas capturadas | Pendiente |
| Acierto de color | lecturas correctas / lecturas | Pendiente |
| Velocidad media en arena | distancia / tiempo | Pendiente |

## Comparación de versiones

| Criterio | V0 · prototipo de movilidad | V1 · versión entregada |
|---|---|---|
| Estructura | Chasis de orugas pequeño con carcasa roja | Chasis de orugas de aluminio + piezas PLA |
| Motores de tracción | 0.2 N·m | 12 V, 170–350 rpm |
| Recolección | No incluida | Rampa de 6 barras + escobilla |
| Electrónica | Protoboard | Tarjetas perforadas Steren, ESP32-C3 |
| Movilidad en arena | No avanzó (P-01) | Pendiente de medir |
| Captura de lata | — | 1/1 en mesa (P-04) |

<div class="gallery">
<figure><img src="assets/evidencias/v0-prototipo-arena.jpg" alt="Prototipo V0 con carcasa roja sobre orugas pequeñas"><figcaption>Figura 30. V0 · prototipo de movilidad.</figcaption></figure>
<figure><img src="assets/evidencias/ensamble-en-laboratorio.jpg" alt="Versión V1 con carrocería blanca, rampa y escobilla"><figcaption>Figura 31. V1 · versión entregada.</figcaption></figure>
</div>

La V1 corrige la falta de par de la V0. La comparación quedará completa al medir la V1 en la misma arena que la V0.
