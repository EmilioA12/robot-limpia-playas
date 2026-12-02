# Arquitectura general

## Organización funcional

En esta arquitectura reunimos las decisiones para nuestra versión física teleoperada. Enviaremos las órdenes desde Arduino Bluetooth por Bluetooth LE al sistema de control. Utilizamos dos placas de desarrollo SuperMini ESP32-S3. Según el reparto funcional indicado en el diagrama V8, destinamos la placa A a la tracción y BLE, y la placa B a los sensores y el motor recolector. Esta distribución no valida el cableado ni los pines del diagrama; documentaremos las conexiones reales de nuestras placas S3.

![Diagrama funcional del robot teleoperado, con módulos confirmados y módulos pendientes](assets/arquitectura-funcional.svg)

Con el diagrama mostramos relaciones funcionales, no un esquemático eléctrico ni conexiones de pines. Colocamos el sensor de color TCS230 sobre el compartimento. Aún debemos definir cómo descargaremos las latas.

## Subsistemas e interfaces

| Subsistema | Función | Relación con el resto del robot | Estado documental |
|---|---|---|---|
| Operador e interfaz | Enviar órdenes desde Arduino Bluetooth | Enlace BLE 5.0 con el sistema de control | Aplicación indicada; versión y comandos pendientes |
| Procesamiento | Interpretar órdenes y coordinar las acciones | Placa A: tracción y BLE. Placa B: sensores y motor recolector. Comunicación entre placas por documentar | Reparto funcional reportado; firmware, protocolo y conexiones pendientes |
| Movilidad | Desplazar el robot en arena | Dos motores de tracción, driver y orugas | Reportamos los motores; debemos confirmar el modelo exacto y probarlos |
| Detección de obstáculos | Detectar objetos y apoyar la evasión | Sensor infrarrojo E18-D80NK hacia el sistema de control | Modelo reportado; ubicación, lógica de evasión y pruebas pendientes |
| Recolección | Elevar las latas mediante cerdas y rampa | Motorreductor amarillo, eje transversal y rampa | Principio confirmado; especificaciones y pruebas pendientes |
| Almacenamiento | Retener las latas durante el transporte | Compartimento interior de la carrocería | Colocamos el compartimento en la carrocería; reportamos capacidad para dos latas ajustadas |
| Clasificación de color | Distinguir las dos clases de latas | Sensor TCS230 reportado sobre el compartimento y decisión de destino | Modelo y posición reportados; calibración, integración y pruebas pendientes |
| Descarga | Entregar las latas al depósito rojo o verde | Compartimento y mecanismo de entrega | Función requerida; mecanismo pendiente |
| Alimentación | Suministrar energía a lógica y actuadores | Batería LiPo 3S y un módulo XL4015 | Confirmamos estos componentes; debemos documentar la distribución, medir la salida y registrar resultados |
| Estructura | Soportar y unir los subsistemas | Base, carrocería, chasis, soportes y fijaciones | CAD y bocetos disponibles; montaje final pendiente |

## Flujo de material

Nuestra secuencia prevista es: las cerdas en rotación elevan la lata por la rampa; la lata entra al compartimento interior; la transportamos y, finalmente, la entregamos en el depósito externo correspondiente. Detectaremos el color desde arriba del compartimento. Aún debemos definir cómo presentaremos cada lata al sensor, cómo las separaremos y cómo las descargaremos.

## Alcance del control

En la entrega académica utilizaremos mando remoto por Bluetooth. Aún debemos definir si el sensor infrarrojo enviará una señal al operador, activará un paro automático o ejecutará una maniobra de evasión programada. Conservamos la autonomía exigida por la competencia como referencia para un desarrollo posterior; no la atribuimos al firmware de esta entrega.

## Interfaces por completar

| Interfaz | Información pendiente |
|---|---|
| Aplicación y placas | Usamos Arduino Bluetooth y dos placas SuperMini ESP32-S3 con BLE 5.0; debemos registrar la versión de la aplicación, el emparejamiento y los comandos |
| Placas y motores | Usamos dos drivers TB6612FNG; debemos definir las señales y el pinout, y verificar las corrientes |
| Sensor infrarrojo y control | Usamos el E18-D80NK; debemos confirmar el montaje, la señal y la respuesta de evasión |
| Identificación de color y decisión | Colocamos el TCS230 sobre el compartimento; debemos medir la distancia y calibrarlo |
| Alimentación y cargas | Usamos una batería Gens Ace 3S y un XL4015; debemos medir la salida, corrientes y documentar protecciones y distribución |
| Compartimento y descarga | Debemos definir el accionamiento, la geometría y el procedimiento de vaciado |

**B04:** documentamos la arquitectura funcional con los datos disponibles. **B13:** debemos ajustar el diagrama electrónico para que represente los componentes y las conexiones de nuestro montaje real.
