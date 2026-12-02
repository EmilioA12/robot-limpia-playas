# Programación e interfaz

**Estado:** todavía no hemos incorporado el código del robot. En la entrega académica controlaremos a distancia las dos placas de desarrollo SuperMini ESP32-S3 desde la aplicación Arduino Bluetooth. Destinamos la placa A a la tracción y BLE, y la placa B a los sensores y el motor recolector; debemos comprobar este reparto contra el firmware cuando lo incorporemos. Aún debemos documentar el protocolo entre placas, los comandos y la implementación.

## Arquitectura por definir

Documentaremos cómo adquirimos las entradas, interpretamos las órdenes, controlamos la movilidad y la recolección, usamos la interfaz y manejamos fallas. Indicaremos qué funciones implementamos realmente y qué estados o datos intercambiamos entre las placas.

## Flujo funcional que proponemos implementar

Proponemos el siguiente flujo: inicialización → comprobación de condiciones → espera de orden → ejecución del modo seleccionado → actualización de entradas y salidas. Definiremos qué estado activaremos ante una orden de paro o una falla. Ajustaremos el diagrama definitivo para que corresponda al código que entreguemos.

## Interfaz y operación

**Mando que utilizamos:** aplicación Arduino Bluetooth y conexión Bluetooth con el controlador. **Modo de la entrega:** teleoperado. Aún debemos registrar la versión de la aplicación, el tipo de enlace, los comandos, las capturas, el emparejamiento y la respuesta ante una pérdida de comunicación. En el manual final incluiremos el encendido, la conexión, las maniobras, la recolección, el paro y el apagado.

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

Según el reglamento TMR, debemos desarrollar autonomía y evitar la comunicación externa durante la prueba. Nuestra demostración académica será remota; no la presentamos como firmware autónomo. Aún debemos definir la respuesta al sensor infrarrojo, la lectura del sensor de color sobre el compartimento, la comunicación de la clasificación y la descarga.
