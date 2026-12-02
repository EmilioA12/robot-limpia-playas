# Fabricación y ensamblaje

## Materiales y fabricación reportados

El equipo informa que la estructura propia del robot se fabricó en **PLA mediante impresión 3D**. Se entregaron cuatro pares STEP/STL: carrocería, base hueca, rampa y eje. El panel del chasis comercial de orugas se describe por separado como aluminio de 2 mm.

Las vistas de las piezas y sus descargas están en el [catálogo mecánico](mecanica.html#catalogo-de-piezas). También se recibieron fotografías del robot ensamblado y del mecanismo en laboratorio; no son fotografías individuales de cada pieza impresa, por lo que las vistas CAD siguen siendo la referencia identificada de cada componente.

## Registro por pieza

| Identificador | Pieza | Archivo disponible | Material documentado | Registro pendiente |
|---|---|---|---|---|
| MEC-01 | Carrocería | STEP y STL; 190 × 200 × 120 mm | PLA, según declaración de estructura del equipo | Impresora, perfil, tiempo, ajustes y foto |
| MEC-02 | Base hueca | STEP y STL; 138 × 72 × 20 mm | PLA, según declaración de estructura del equipo | Impresora, perfil, tiempo, ajustes y foto |
| MEC-03 | Rampa de seis barras | STEP y STL; 35° | Material individual por confirmar | Perfil, orientación, refuerzos, holguras y foto |
| MEC-04 | Eje recolector | STEP y STL; longitud 200 mm | Material individual por confirmar | Perfil, apoyos, acople, fijación de cerdas y foto |

Las cantidades y materiales finales se consolidarán con el montaje. La [lista de materiales mecánicos](assets/bom_mecanica.csv) identifica piezas, origen de cada dato y campos aún no conocidos.

## Fotografías de las piezas impresas

| Nombre para identificar la evidencia | Foto necesaria | Estado |
|---|---|---|
| MEC-01 · Carrocería | Vista exterior e interior; incluir referencia de tamaño | Pendiente |
| MEC-02 · Base hueca | Vista superior e inferior; fijaciones visibles | Pendiente |
| MEC-03 · Rampa de barras | Vista general y detalle de barras y separación | Pendiente |
| MEC-04 · Eje recolector | Vista completa, acople y apoyos | Pendiente |
| MEC-05 · Cerdas y eje montados | Detalle de unión de cerdas, fijación y paso entre barras | Pendiente |
| MEC-06 · Chasis de orugas | Panel, ruedas, orugas y unión a la estructura PLA | Pendiente |
| MEC-07 · Compartimento y sensor | Dos latas colocadas y posición del sensor de color | Pendiente |

## Parámetros de impresión por completar

Para cada pieza registrar: impresora, material y marca, diámetro de boquilla, altura de capa, paredes, relleno, temperaturas de boquilla y cama, orientación, soportes, tiempo de impresión y ajustes posteriores. Identificar también el STL y perfil de laminado usados realmente. No se asignan parámetros por defecto como si fueran los de fabricación.

## Orden de montaje propuesto

Este orden sirve para organizar la documentación y deberá ajustarse al procedimiento realizado por el equipo:

1. Revisar el chasis de orugas y definir la fijación de la base impresa al panel de aluminio.
2. Instalar base y carrocería, registrando tornillería, apoyos y accesos.
3. Colocar la rampa de barras y comprobar despeje respecto al suelo.
4. Instalar el eje de 200 mm, sus apoyos y el acople al motorreductor.
5. Unir y fijar las cerdas de escoba, verificando que pasen entre las barras y empujen hacia arriba de la rampa.
6. Comprobar el ingreso y alojamiento de dos latas; montar el sensor de color sobre el compartimento.
7. Fijar electrónica y alimentación, documentar el cableado y probar cada subsistema.

## Versiones y correspondencia de archivos

Se solicita una versión física para la entrega del **2 de diciembre de 2026**. Los sufijos entre paréntesis de los archivos adjuntados no se interpretan como versiones físicas distintas.

El ensamble general recibido sigue siendo el de referencia y representa un eje diferente del STEP individual de 200 mm. Se debe actualizar el ensamble final para que coincida con las piezas fabricadas. B29, comparación de versiones, conserva pendiente su aplicación con los docentes; se documentarán las iteraciones reales que existan.

## Planos y evidencias por completar

Faltan planos acotados de fabricación, fotos del proceso y del ensamblaje terminado, detalles de fijación y pruebas mecánicas. Los STEP y STL aportados ya están disponibles, pero aún se debe confirmar qué archivo y escala se utilizaron en cada impresión.
