# Robot limpia playas

Base documental v0.1 para un proyecto de Integración Mecatrónica, alineada con los 31 criterios de la [rúbrica resumida](https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html).

**En desarrollo:** contiene el CAD recibido y documentación inicial. Electrónica, firmware, fabricación, resultados y cumplimiento de criterios quedan pendientes de confirmación. El repositorio remoto está creado; el sitio se publica desde `main`, carpeta `/docs`.

![Vista del CAD recibido](docs/assets/modelo-cad.png)

## Datos del equipo y alcance · 01/12/2026

Emilio Acuña, Joel Riovalle y Alonso Cruz. Universidad Iberoamericana, Integración Mecatrónica. Docentes: Huber Giron y Janet Lopez.

Una versión física, teleoperada desde Arduino Bluetooth mediante mini ESP32, con orugas, detección infrarroja de objetos y recolección mediante rampa y eje con cerdas. Sensor de color sobre el compartimento con capacidad reportada de dos latas ajustadas; modelo y descarga pendientes. Fecha de entrega confirmada: 2 de diciembre de 2026. El reglamento TMR exige autonomía para competir; la entrega académica utiliza control remoto. Bocetos y reglamento disponibles en la página.

## Datos confirmados el 30/11/2026

Repositorio elegido: `EmilioA12/robot-limpia-playas` . El eje recolector utiliza un motorreductor amarillo, aún sin especificaciones. Las latas se almacenan en un compartimento específico dentro de la carrocería. Pendientes las dimensiones, capacidad y evidencia de funcionamiento.

## Página del proyecto

[Ver documentación](https://emilioa12.github.io/robot-limpia-playas/) · [Repositorio](https://github.com/EmilioA12/robot-limpia-playas)

## Empezar

La página está lista en `docs/`. Para verla:

```bash
python -m http.server 8000 --directory docs
```

Abrir http://localhost:8000. Para publicar en GitHub, consultar [la guía](contenido/publicacion.md).

## Organización

| Carpeta | Contenido |
|---|---|
| `contenido/` | Documentación editable en Markdown |
| `docs/` | Página estática lista para GitHub Pages y visor 3D |
| `cad/original/` | STEP recibido, conservado sin alterar geometría |
| `cad/derivados/` | Malla de visualización e inspección geométrica |
| `datos/` | Matriz de evaluación, BOM, conexiones y resultados |
| `electronica/` | Espacio para esquemático, tarjeta y fabricación |
| `firmware/` | Espacio para código real del robot |
| `evidencias/` | Evidencias reales por incorporar |
| `plantillas/` | Registros de pruebas, fabricación y decisiones |
| `scripts/` | Construcción y comprobación de documentación |

## Actualizar

```bash
python -m pip install -r requirements-docs.txt
python scripts/build_docs.py
python scripts/check_links.py
```

Editar Markdown y datos, reconstruir y subir también `docs/`. Ver [pendientes](contenido/bitacora.md). Los enlaces `.html` de los fuentes se resuelven en la página generada.

## Criterios y evidencias

[Vista de evaluación](contenido/evaluacion.md) · [Matriz CSV](datos/matriz_evaluacion.csv). El borrador no asigna puntos por tener una sección creada; el cumplimiento exige evidencia completa y coherente con el prototipo físico.

## Autoría y licencia

Integrantes y licencia del proyecto: pendientes de confirmar. Asistencia de IA para estructura documental, inspección geométrica y herramientas del sitio; revisión y validación técnica a cargo del equipo. Dependencias de terceros conservan sus licencias.

## Actualizar el CAD

La derivación opcional usa `cadquery==2.7.0`: ejecutar `python scripts/derive_cad.py` y luego `python scripts/build_docs.py`. Si cambia el STEP, revisar también la imagen, dimensiones, descripción y versión de los textos; el script no reescribe esas afirmaciones.

## Mecánica incorporada el 02/12/2026

Cuatro pares STEP/STL disponibles en `docs/assets/piezas/`, junto con vistas CAD y reporte de inspección. Estructura PLA reportada. Alternativa documentada: ruedas grandes y anchas con garra. El ensamble general sigue representando un eje anterior; el eje individual recibido mide 200 mm.
