# Programación e interfaz

**Estado:** no se ha recibido código del robot. El modo académico confirmado es el control remoto desde la aplicación Arduino Bluetooth hacia las dos placas de desarrollo SuperMini ESP32-S3 reportadas por el equipo. El reparto funcional indicado es placa A para tracción y BLE, y placa B para sensores y motor recolector; falta comprobarlo contra el firmware, que aún no se ha recibido. El protocolo entre placas, los comandos y la implementación siguen pendientes.

## Arquitectura por definir

Documentar adquisición de entradas, interpretación de órdenes, control de movilidad, control de recolección, interfaz y manejo de fallas. Indicar qué funciones existen realmente en el código y qué estado o datos intercambian entre las placas.

## Flujo funcional propuesto, pendiente de implementación

Inicialización → comprobación de condiciones → espera de orden → ejecución del modo seleccionado → actualización de entradas y salidas. La orden de paro o una falla definida debe conducir al estado acordado por el equipo. El diagrama definitivo deberá corresponder al código entregado.

## Interfaz y operación

**Mando reportado:** aplicación Arduino Bluetooth y conexión Bluetooth con el controlador. **Modo de la entrega:** teleoperado. Pendientes: versión de la aplicación, tipo de enlace, comandos, capturas, emparejamiento y respuesta ante pérdida de comunicación. El manual final debe incluir encendido, conexión, maniobras, recolección, paro y apagado.

## Código y dependencias del robot

| Campo | Estado |
|---|---|
| Plataforma y placa | Dos placas SuperMini ESP32-S3; comunicación BLE 5.0 reportada |
| IDE / compilador y versión | Pendiente |
| Bibliotecas, versiones y función | Pendiente |
| Funciones y archivos principales | Pendiente |
| Instrucciones de compilación y carga | Pendiente |
| Firmware de la versión demostrada | Pendiente |

## Alcance frente a la competencia

El reglamento TMR requiere autonomía y prohíbe la comunicación externa durante la prueba. La demostración académica será remota; no se presenta como firmware autónomo. Falta definir la respuesta al sensor infrarrojo, la lectura del sensor de color situado sobre el compartimento, la comunicación de la clasificación y la descarga.
