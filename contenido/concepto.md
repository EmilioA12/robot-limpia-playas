# 1. Concepto y arquitectura

## Problema

La basura sólida en las playas, en particular latas y envases, es difícil de recoger de forma manual en grandes extensiones. Se busca un vehículo pequeño capaz de desplazarse sobre arena suelta, levantar latas sin cargar arena en exceso y transportarlas a un punto de depósito.

Como escenario de referencia se usó el reglamento de la categoría *Robots Limpiadores de Playa* del TMR 2026 ([reglamento](assets/reglamento-tmr-2026.pdf)): una isla de arena de construcción de 11 × 5 m con montículos de 5 a 10 cm, iluminación exterior variable, 20 latas de 355 ml (15 negras y 5 negras con franja amarilla en el 25 % inferior) y dos depósitos circulares de 75 cm (rojo y verde).

## Objetivos

**General.** Diseñar, fabricar e integrar un robot teleoperado que se desplace sobre arena, recoja latas, las almacene y distinga su tipo por color.

**Específicos.**

1. Desplazar el robot sobre arena con un chasis de orugas.
2. Levantar latas mediante una rampa de barras y un eje con cerdas.
3. Almacenar al menos dos latas durante el recorrido.
4. Detectar y contar cada lata que entra con un sensor infrarrojo.
5. Clasificar la lata almacenada (negra o con franja amarilla) con un sensor de color.
6. Operar el robot desde un teléfono mediante BLE.

## Alcance

El reglamento TMR exige un robot **autónomo**. En este curso el robot se entrega **teleoperado**: el operador conduce y activa la escobilla desde la app, mientras los sensores informan su estado en pantalla. El hardware se seleccionó para que la autonomía pueda añadirse después solo con cambios de software. La descarga automática en los depósitos queda fuera del alcance de esta versión.

## Requisitos y restricciones

| ID | Requisito | Origen | Verificación | Estado |
|---|---|---|---|---|
| R01 | Avanzar sobre arena seca e irregular | TMR | Recorrido de 2 m en arena; sin atasco durante 30 s | Pendiente con V1 |
| R02 | Levantar una lata de 355 ml desde el suelo | Proyecto | Captura de lata en mesa y en arena | No cumplido; el mecanismo sube papel |
| R03 | Almacenar dos latas durante el recorrido | Proyecto | Recorrido con giros y dos latas cargadas | Capacidad verificada |
| R04 | Detectar y contar cada lata recogida | Proyecto | Conteo `TOTAL` frente a los objetos que pasan | Cumplido en banco |
| R05 | Distinguir dos tipos de lata por color | TMR (modalidad con separación) | 10 lecturas por tipo; porcentaje de acierto | Parcial: calibrado con gris y rojo; acierto sin medir |
| R06 | Operar por BLE con paro inmediato | Curso | Respuesta a cada orden y paro al desconectar | Parcial (banco) |
| R07 | Autonomía de batería ≥ 5 min (duración de una ronda TMR) | TMR | Ronda continua con batería cargada | Pendiente |
| R08 | Caber en un cubo de 50 cm | TMR | Medición del prototipo | Cumplido en CAD (28 × 23 × 19 cm) |

**Restricciones.** Presupuesto estudiantil, fabricación con impresión 3D en PLA, componentes disponibles en el mercado local y un plazo de un semestre.

## Bocetos

<figure class="cover"><a href="assets/bocetos-originales.jpg"><img src="assets/bocetos-originales.jpg" alt="Bocetos: vista superior de la base con orugas, vistas laterales con carrocería inclinada, escobilla frontal y motorreductor, y perspectiva de la carrocería"></a><figcaption>Figura 2. Bocetos del concepto: base con orugas, carrocería con frente inclinado, escobilla frontal con su motorreductor y cotas iniciales en pulgadas (longitud ≈ 7.5 in).</figcaption></figure>

Los bocetos fijan la disposición general que se conservó en el prototipo: orugas bajo una carrocería con frente inclinado, el eje de la escobilla al frente, accionado por un motorreductor lateral, y el volumen interior como tolva.

## Alternativas y selección

Se compararon dos conceptos para las funciones de desplazamiento y captura.

| Criterio | A · Ruedas anchas y garra | B · Orugas, rampa y escobilla (elegida) |
|---|---|---|
| Tracción en arena | Las ruedas concentran la carga y tienden a hundirse | Mayor área de contacto y menor presión sobre la arena |
| Captura de lata | Requiere alinear, cerrar, elevar y soltar | Un solo movimiento continuo: la escobilla empuja la lata rampa arriba |
| Tolerancia a la posición | Baja: la garra necesita la lata centrada | Alta: cualquier lata frente a la rampa es arrastrada |
| Actuadores | 2 de tracción + 2 o 3 de garra | 2 de tracción + 1 de escobilla |
| Control | Secuencia de varios pasos | Encendido/apagado de la escobilla |
| Riesgos | Lata que se resbala de la garra | Arena arrastrada; atasco de cerdas entre barras |

Se eligió **B** porque reduce el número de actuadores, simplifica el control y tolera errores de posición del operador. La rampa se hizo de barras separadas en lugar de una placa continua para que la arena pase entre ellas y el frente no actúe como pala.

## Arquitectura general

<figure class="diagram"><a href="assets/diagramas/arquitectura-general.svg"><img src="assets/diagramas/arquitectura-general.svg" alt="Arquitectura general: operador, control, movilidad, recolección, percepción, tolva, energía y estructura"></a><figcaption>Figura 3. Subsistemas del robot y sus relaciones de información, energía y material.</figcaption></figure>

| Subsistema | Componentes | Entradas | Salidas |
|---|---|---|---|
| Control | ESP32-C3 A y B | Órdenes BLE, señales de sensores | PWM y sentido a los drivers, estado a la app |
| Movilidad | 2 motores de 12 V, TB6612FNG (TB1), orugas | PWM, sentido, VBAT | Avance y giro |
| Recolección | Rampa, eje con cerdas, motor TT, TB6612FNG (TB2) | Habilitación (STBY), VBAT | Lata elevada hacia la tolva |
| Almacenamiento | Tolva interior | Lata | Lata retenida |
| Percepción | E18-D80NK, TCS230 | Luz reflejada | Lata presente sí/no; frecuencias R, G, B, C |
| Energía | LiPo 3S, interruptor, XL4015 | — | VBAT a motores; 5 V a lógica y sensores |
| Estructura | Piezas PLA y chasis de aluminio | — | Soporte y posición de todos los elementos |
