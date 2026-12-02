# Arquitectura general

## Organización funcional

La arquitectura reúne las decisiones comunicadas por el equipo para una versión física teleoperada. El mando se enviará desde Arduino Bluetooth por Bluetooth LE al sistema de control. El equipo confirma dos placas de desarrollo SuperMini ESP32-S3. Según el reparto funcional indicado en el diagrama V8, la placa A atenderá la tracción y BLE; la placa B atenderá los sensores y el motor del recolector. Esta distribución no valida el cableado ni los pines del diagrama, que se documentarán para las placas S3 instaladas.

![Diagrama funcional del robot teleoperado, con módulos confirmados y módulos pendientes](assets/arquitectura-funcional.svg)

El diagrama representa relaciones funcionales, no un esquemático eléctrico ni conexiones de pines. El equipo reporta un sensor de color TCS230 sobre el compartimento. La descarga de las latas sigue por definir.

## Subsistemas e interfaces

| Subsistema | Función | Relación con el resto del robot | Estado documental |
|---|---|---|---|
| Operador e interfaz | Enviar órdenes desde Arduino Bluetooth | Enlace BLE 5.0 con el sistema de control | Aplicación indicada; versión y comandos pendientes |
| Procesamiento | Interpretar órdenes y coordinar las acciones | Placa A: tracción y BLE. Placa B: sensores y motor recolector. Comunicación entre placas por documentar | Reparto funcional reportado; firmware, protocolo y conexiones pendientes |
| Movilidad | Desplazar el robot en arena | Dos motores de tracción, driver y orugas | Motores reportados; modelo exacto y pruebas pendientes |
| Detección de obstáculos | Detectar objetos y apoyar la evasión | Sensor infrarrojo E18-D80NK hacia el sistema de control | Modelo reportado; ubicación, lógica de evasión y pruebas pendientes |
| Recolección | Elevar las latas mediante cerdas y rampa | Motorreductor amarillo, eje transversal y rampa | Principio confirmado; especificaciones y pruebas pendientes |
| Almacenamiento | Retener las latas durante el transporte | Compartimento interior de la carrocería | Ubicación confirmada; dos latas ajustadas según el equipo |
| Clasificación de color | Distinguir las dos clases de latas | Sensor TCS230 reportado sobre el compartimento y decisión de destino | Modelo y posición reportados; calibración, integración y pruebas pendientes |
| Descarga | Entregar las latas al depósito rojo o verde | Compartimento y mecanismo de entrega | Función requerida; mecanismo pendiente |
| Alimentación | Suministrar energía a lógica y actuadores | Batería LiPo 3S y un módulo XL4015 reportados | Componentes confirmados por el equipo; distribución, salida y mediciones pendientes |
| Estructura | Soportar y unir los subsistemas | Base, carrocería, chasis, soportes y fijaciones | CAD y bocetos disponibles; montaje final pendiente |

## Flujo de material

La secuencia prevista es: las cerdas en rotación elevan la lata por la rampa; la lata entra al compartimento interior; el robot la transporta; finalmente se entrega al depósito externo correspondiente. El color se detectará desde arriba del compartimento. El modo de presentar cada lata al sensor, separar y descargar las latas está por definir.

## Alcance del control

En la entrega académica se utiliza mando remoto por Bluetooth. Falta precisar si el sensor infrarrojo generará una señal para el operador, un paro automático o una maniobra de evasión programada. La autonomía exigida por la competencia se conserva como referencia de desarrollo posterior, sin atribuirla al firmware de esta entrega.

## Interfaces por completar

| Interfaz | Información pendiente |
|---|---|
| Aplicación y placas | Arduino Bluetooth y dos placas SuperMini ESP32-S3 con BLE 5.0; faltan versión de la aplicación, emparejamiento y comandos |
| Placas y motores | Dos drivers TB6612FNG reportados para los motores; faltan asignación de señales, pinout y verificación de corrientes |
| Sensor infrarrojo y control | E18-D80NK reportado; confirmar montaje, señal y respuesta de evasión |
| Identificación de color y decisión | TCS230 reportado sobre el compartimento; faltan distancia, soporte y calibración |
| Alimentación y cargas | Batería Gens Ace 3S y un XL4015 reportados; faltan tensión de salida, corrientes, protecciones y distribución |
| Compartimento y descarga | Accionamiento, geometría y procedimiento de vaciado |

**B04:** arquitectura funcional documentada con los datos disponibles. **B13:** falta ajustar el diagrama electrónico para que represente los componentes y conexiones del montaje real.
