# Fabricación y ensamblaje

## Lista de materiales mecánicos

La [lista de materiales mecánicos](assets/bom_mecanica.csv) separa descripción, cantidad, material, dimensiones, proveedor, costo y evidencia. Los campos desconocidos quedan vacíos. Los nombres del CAD no se convierten automáticamente en materiales o componentes confirmados.

## Versiones

| Versión | Tipo | Disponible | Estado |
|---|---|---|---|
| CAD recibido v1 | Modelo digital | Ensamble STEP | Inspeccionado |
| Prototipo físico de la entrega | Una versión solicitada, según el equipo | Bocetos y CAD disponibles; fotos físicas pendientes | Fabricación por documentar |

No confundir versiones del repositorio con versiones fabricadas. El equipo indica una versión física solicitada. B09 y B11 requieren sus registros y fotos; B29 se conserva pendiente de aclarar frente a la rúbrica, sin inventar una segunda versión.

## Registro de fabricación

Por cada pieza: ID, revisión, archivo utilizado, material, máquina, proceso, parámetros, orientación, tiempo, ajustes, autor y fotografía. Usar `plantillas/registro_fabricacion.md`. Para impresión 3D añadir boquilla, altura de capa, relleno y temperaturas reales; para corte o mecanizado registrar los parámetros correspondientes.

## Orden de montaje propuesto

Este orden deberá ajustarse y acompañarse con fotografías del montaje real:

1. Verificar dimensiones del chasis y puntos de fijación.
2. Preparar piezas estructurales y comprobar sus ajustes.
3. Montar base y carrocería, registrando tornillería y uniones.
4. Instalar rampa, soportes y eje de recolección; verificar giro y holguras sin alimentación.
5. Instalar los accionamientos seleccionados y comprobar alineación.
6. Fijar electrónica y alimentación; registrar el recorrido del cableado.
7. Realizar pruebas por subsistemas antes de la integración completa.

## Planos y archivos finales

Pendientes los planos acotados y archivos de fabricación por pieza. No se incluye un STL del ensamble completo como si fuera una pieza lista para imprimir. Cada archivo final deberá identificar su revisión y la versión física en la que se utilizó.
