# Electrónica

**Estado:** el equipo identifica una placa mini ESP32, enlace Bluetooth, un sensor infrarrojo para objetos, un sensor de color sobre el compartimento y un motorreductor amarillo para el recolector. Los modelos exactos, alimentación, drivers, esquemático y tarjeta están pendientes de documentar.

## Accionamiento confirmado

El eje de recolección usa un motorreductor amarillo, según el equipo el 30/11/2026. Su número de parte y datos eléctricos están pendientes. No se asignan valores por apariencia. Se incorporó una entrada provisional a la BOM; no representa una selección eléctrica validada.

## Control y percepción confirmados

La aplicación indicada es **Arduino Bluetooth**, conectada al Bluetooth de la placa **mini ESP32** para el mando remoto. Hace falta identificar la variante exacta de la placa, el enlace o versión de la aplicación y el tipo de Bluetooth utilizado para comprobar compatibilidad.

El sensor infrarrojo está previsto para detectar objetos; no se le atribuye identificación de color. La detección de latas negras y negras con franja amarilla utiliza un sensor de color colocado sobre el compartimento. Faltan modelo, alimentación, interfaz, distancia de lectura y calibración. Tampoco se ha definido todavía el hardware para reconocer el borde de arena.

## Datos que necesitamos primero

Microcontrolador y placa exacta; cantidad y modelo de motores; drivers; batería o fuente; reguladores; sensores; interfaz de usuario; conectores y protecciones. Para motores, registrar tensión, corriente, reducción y encoder si existe.

## Entregables B13–B18

| Criterio | Archivo o evidencia a incorporar |
|---|---|
| B13 | Diagrama de bloques: alimentación, lógica, entradas y salidas |
| B14 | BOM con números de parte, valores, cantidades y adquisición |
| B15 | Esquemático completo editable y exportación legible |
| B16 | Proyecto editable de tarjeta, disposición y archivos de fabricación |
| B17 | Fotos del proceso, soldadura, montaje y correcciones |
| B18 | Registro de pruebas eléctricas por bloque con instrumentos y resultados |

La rúbrica incluye el desarrollo y fabricación de una tarjeta. Usar módulos o protoboard no permite marcar automáticamente B16 y B17 como cumplidos; confirmar el alcance exacto exigido por el curso.

## Tablas a completar

| Circuito | Tensión nominal / rango | Corriente típica / máxima | Fuente del dato |
|---|---|---|---|
| Lógica | Pendiente | Pendiente | Pendiente |
| Tracción | Pendiente | Pendiente | Pendiente |
| Recolección | Pendiente | Pendiente | Pendiente |
| Sensores e interfaz | Pendiente | Pendiente | Pendiente |

Registrar el pinout en la [tabla de conexiones](assets/conexiones.csv): origen, pin, destino, señal, tensión y función. No energizar basándose en una tabla incompleta.

## Verificación por bloques propuesta

Inspección del montaje y continuidad; comprobación de fuentes y reguladores; lectura de entradas; accionamiento individual de salidas; medición de consumo con carga; verificación de paro y fallas previstas. Documentar condiciones, instrumentos, valores esperados y medidos, y correcciones.

[Descargar lista de materiales electrónicos](assets/bom_electronica.csv).
