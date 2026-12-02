# Fabricación y ensamblaje

## Materiales y fabricación reportados

Fabricamos la estructura propia del robot en **PLA mediante impresión 3D**. Incorporamos cuatro pares STEP/STL: carrocería, base hueca, rampa y eje. Por separado, la ficha del chasis comercial de orugas describe un panel de aluminio de 2 mm.

Incluimos las vistas de las piezas y sus descargas en el [catálogo mecánico](mecanica.html#catalogo-de-piezas). También incorporamos fotografías de nuestro robot ensamblado y del mecanismo en el laboratorio; como no son fotografías individuales de cada pieza impresa, usamos las vistas CAD para identificar cada componente.

## Registro por pieza

| Identificador | Pieza | Archivo disponible | Material documentado | Registro pendiente |
|---|---|---|---|---|
| MEC-01 | Carrocería | STEP y STL; 190 × 200 × 120 mm | PLA, según lo que reportamos sobre la estructura | Debemos registrar impresora, perfil, tiempo, ajustes y foto |
| MEC-02 | Base hueca | STEP y STL; 138 × 72 × 20 mm | PLA, según lo que reportamos sobre la estructura | Debemos registrar impresora, perfil, tiempo, ajustes y foto |
| MEC-03 | Rampa de seis barras | STEP y STL; 35° | Material individual por confirmar | Perfil, orientación, refuerzos, holguras y foto |
| MEC-04 | Eje recolector | STEP y STL; longitud 200 mm | Material individual por confirmar | Perfil, apoyos, acople, fijación de cerdas y foto |

Consolidaremos las cantidades y los materiales finales a partir del montaje. En la [lista de materiales mecánicos](assets/bom_mecanica.csv) identificamos las piezas, el origen de cada dato y los campos que aún desconocemos.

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

Para cada pieza debemos registrar la impresora, el material y su marca, el diámetro de boquilla, la altura de capa, las paredes, el relleno, las temperaturas de boquilla y cama, la orientación, los soportes, el tiempo de impresión y los ajustes posteriores. También identificaremos el STL y el perfil de laminado que usamos. No asignaremos parámetros por defecto como si fueran los de fabricación.

## Orden de montaje propuesto

Usamos este orden para organizar la documentación; debemos ajustarlo al procedimiento que seguimos:

1. Revisar el chasis de orugas y definir la fijación de la base impresa al panel de aluminio.
2. Instalar base y carrocería, registrando tornillería, apoyos y accesos.
3. Colocar la rampa de barras y comprobar despeje respecto al suelo.
4. Instalar el eje de 200 mm, sus apoyos y el acople al motorreductor.
5. Unir y fijar las cerdas de escoba, verificando que pasen entre las barras y empujen hacia arriba de la rampa.
6. Comprobar el ingreso y alojamiento de dos latas; montar el sensor de color sobre el compartimento.
7. Fijar electrónica y alimentación, documentar el cableado y probar cada subsistema.

## Versiones y correspondencia de archivos

Para la entrega del **2 de diciembre de 2026** debemos presentar una versión física. No interpretamos los sufijos entre paréntesis de los archivos adjuntos como versiones físicas distintas.

Seguimos usando como referencia el ensamble general que recibimos, aunque representa un eje diferente del STEP individual de 200 mm. Debemos actualizar el ensamble final para que coincida con las piezas fabricadas. Aún debemos aclarar con los docentes cómo aplicar B29, comparación de versiones, y documentar las iteraciones reales que hayamos construido.

## Planos y evidencias por completar

Todavía debemos preparar planos acotados de fabricación, fotos del proceso y del ensamblaje terminado, detalles de fijación y pruebas mecánicas. Ya tenemos los STEP y STL, pero debemos confirmar qué archivo y escala utilizamos en cada impresión.
