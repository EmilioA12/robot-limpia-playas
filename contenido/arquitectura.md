# Arquitectura general

## Organización funcional

La arquitectura reúne las decisiones comunicadas por el equipo para una versión física teleoperada. El mando llega desde Arduino Bluetooth a la placa mini ESP32. Las etapas de potencia, alimentación y detalles de conexión se completarán al recibir las especificaciones electrónicas.

![Diagrama funcional del robot teleoperado, con módulos confirmados y módulos pendientes](assets/arquitectura-funcional.svg)

El diagrama representa relaciones funcionales, no un esquemático eléctrico ni conexiones de pines. Se confirma un sensor de color sobre el compartimento; su modelo y la descarga siguen por definir.

## Subsistemas e interfaces

| Subsistema | Función | Relación con el resto del robot | Estado documental |
|---|---|---|---|
| Operador e interfaz | Enviar órdenes desde Arduino Bluetooth | Enlace Bluetooth con mini ESP32 | Aplicación indicada; versión y comandos pendientes |
| Procesamiento | Interpretar órdenes y coordinar las acciones | Mini ESP32 conectado a percepción y etapas de accionamiento | Familia de placa indicada; modelo, protocolo y firmware pendientes |
| Movilidad | Desplazar el robot en arena | Accionamientos de tracción y orugas | Orugas seleccionadas; motores y drivers pendientes |
| Detección de obstáculos | Detectar objetos | Sensor infrarrojo hacia el sistema de control | Modelo, ubicación y comportamiento de evasión pendientes |
| Recolección | Elevar las latas mediante cerdas y rampa | Motorreductor amarillo, eje transversal y rampa | Principio confirmado; especificaciones y pruebas pendientes |
| Almacenamiento | Retener las latas durante el transporte | Compartimento interior de la carrocería | Ubicación confirmada; dos latas ajustadas según el equipo |
| Clasificación de color | Distinguir las dos clases de latas | Percepción y decisión de destino | Sensor sobre el compartimento confirmado; modelo y pruebas pendientes |
| Descarga | Entregar las latas al depósito rojo o verde | Compartimento y mecanismo de entrega | Función requerida; mecanismo pendiente |
| Alimentación | Suministrar energía a lógica y actuadores | Fuente, regulación y distribución | Componentes pendientes |
| Estructura | Soportar y unir los subsistemas | Base, carrocería, chasis, soportes y fijaciones | CAD y bocetos disponibles; montaje final pendiente |

## Flujo de material

La secuencia prevista es: las cerdas en rotación elevan la lata por la rampa; la lata entra al compartimento interior; el robot la transporta; finalmente se entrega al depósito externo correspondiente. El color se detectará desde arriba del compartimento. El modo de presentar cada lata al sensor, separar y descargar las latas está por definir.

## Alcance del control

En la entrega académica se utiliza mando remoto por Bluetooth. Falta precisar si el sensor infrarrojo generará una señal para el operador, un paro automático o una maniobra de evasión programada. La autonomía exigida por la competencia se conserva como referencia de desarrollo posterior, sin atribuirla al firmware de esta entrega.

## Interfaces por completar

| Interfaz | Información pendiente |
|---|---|
| Aplicación y mini ESP32 | Enlace de la aplicación, modelo exacto de placa, tipo de Bluetooth, emparejamiento y comandos |
| Mini ESP32 y motores | Drivers, número de canales, señales, tensiones lógicas y pinout |
| Sensor infrarrojo y control | Modelo, alimentación, señal, alcance y lógica de respuesta |
| Identificación de color y decisión | Modelo del sensor situado sobre el compartimento, distancia, soporte y calibración |
| Alimentación y cargas | Batería, regulación, corrientes, protecciones y distribución |
| Compartimento y descarga | Accionamiento, geometría y procedimiento de vaciado |

**B04:** arquitectura funcional documentada con los datos disponibles. **B13:** el diagrama electrónico con alimentación y conexiones reales se completará cuando se reciban los componentes.
