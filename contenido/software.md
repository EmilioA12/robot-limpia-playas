# Programación e interfaz

**Estado:** no se ha recibido código del robot. El modo académico confirmado es el control remoto desde Arduino Bluetooth hacia una placa mini ESP32. La variante exacta, protocolo y firmware se incorporarán cuando el equipo los proporcione.

## Arquitectura por definir

Documentar adquisición de entradas, interpretación de órdenes, control de movilidad, control de recolección, interfaz y manejo de fallas. Indicar qué funciones existen realmente y qué estado o datos intercambian.

## Flujo funcional propuesto, pendiente de implementación

Inicialización → comprobación de condiciones → espera de orden → ejecución del modo seleccionado → actualización de entradas y salidas. La orden de paro o una falla definida debe conducir al estado acordado por el equipo. El diagrama definitivo deberá corresponder al código entregado.

## Interfaz y operación

**Mando confirmado:** aplicación Arduino Bluetooth y enlace Bluetooth con mini ESP32. **Modo de la entrega:** teleoperado. Pendientes: versión de la aplicación, comandos, capturas, emparejamiento y respuesta ante pérdida de comunicación. El manual final debe incluir encendido, acceso, inicio, maniobras, recolección, paro y apagado. No publicar contraseñas personales; usar parámetros de ejemplo cuando corresponda.

## Código y dependencias del robot

| Campo | Estado |
|---|---|
| Plataforma y placa | Mini ESP32; variante exacta pendiente |
| IDE / compilador y versión | Pendiente |
| Bibliotecas, versiones y función | Pendiente |
| Funciones y archivos principales | Pendiente |
| Instrucciones de compilación y carga | Pendiente |
| Firmware de la versión demostrada | Pendiente |

## Alcance frente a la competencia

El reglamento TMR requiere autonomía y prohíbe la comunicación externa durante la prueba. La demostración académica será remota; no se presenta como firmware autónomo. Falta definir la respuesta al sensor infrarrojo, la lectura del sensor de color situado sobre el compartimento, la comunicación de la clasificación y la descarga.
