# Programación e interfaz

**Estado:** no se ha recibido código del robot. Este repositorio contiene herramientas para la documentación, pero esas herramientas no constituyen el firmware exigido por B24.

## Arquitectura por definir

Documentar adquisición de entradas, interpretación de órdenes, control de movilidad, control de recolección, interfaz y manejo de fallas. Indicar qué funciones existen realmente y qué estado o datos intercambian.

## Flujo funcional propuesto, pendiente de implementación

Inicialización → comprobación de condiciones → espera de orden → ejecución del modo seleccionado → actualización de entradas y salidas. La orden de paro o una falla definida debe conducir al estado acordado por el equipo. El diagrama definitivo deberá corresponder al código entregado.

## Interfaz y operación

Pendientes: tipo de mando, comunicación, controles, modos exigidos, capturas y procedimiento de conexión. El manual final debe incluir encendido, acceso, inicio, maniobras, recolección, paro y apagado. No publicar contraseñas personales; usar parámetros de ejemplo cuando corresponda.

## Código y dependencias del robot

| Campo | Estado |
|---|---|
| Plataforma y placa | Pendiente |
| IDE / compilador y versión | Pendiente |
| Bibliotecas, versiones y función | Pendiente |
| Funciones y archivos principales | Pendiente |
| Instrucciones de compilación y carga | Pendiente |
| Firmware de la versión demostrada | Pendiente |

## Herramientas de esta documentación

- Python 3.11 o posterior y Markdown 3.10: generación de páginas desde `contenido/`.
- Three.js 0.170.0 y OrbitControls: visor 3D; copias locales con licencia MIT en `docs/assets/vendor/`.
- CadQuery 2.7.0: inspección del STEP y derivación de la malla en la preparación inicial; consultar la versión registrada en `datos/herramientas.json`.

Las dependencias del robot se mantendrán separadas de estas herramientas.
