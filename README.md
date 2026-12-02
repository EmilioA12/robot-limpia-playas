# Robot limpia playas

Base documental v0.1 para un proyecto de Integración Mecatrónica, alineada con los 31 criterios de la [rúbrica resumida](https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html).

**En desarrollo:** incorporamos el CAD que recibimos, la configuración electrónica que confirmamos, fotografías del prototipo y resultados iniciales de nuestro reporte de integración. Todavía debemos añadir el firmware, las mediciones de desempeño y la evidencia para acreditar los criterios. Creamos el repositorio remoto y publicamos el sitio desde `main`, carpeta `/docs`.

![Vista del CAD recibido](docs/assets/modelo-cad.png)

## Nuestro equipo y alcance · 02/12/2026

Emilio Acuña, Joel Riovalle y Alonso Cruz. Universidad Iberoamericana, Integración Mecatrónica. Docentes: Huber Giron y Janet Lopez.

Desarrollamos una versión física con hardware orientado a la competencia: orugas, sensor infrarrojo E18-D80NK, recolección mediante rampa y eje con cerdas, y sensor TCS230 sobre el compartimento para clasificar latas. Reportamos que en el compartimento caben dos latas ajustadas. Operaremos el robot a distancia desde Arduino Bluetooth para la entrega académica. Confirmamos que utilizamos dos placas SuperMini ESP32-S3, dos motores de 12 V para las orugas, un motorreductor amarillo de 12 V para el recolector, dos drivers TB6612FNG, una batería Gens Ace LiPo 3S y un módulo XL4015. Conservamos el diagrama V8 como referencia no validada para el pinout y la distribución eléctrica. Nuestra fecha de entrega es el 2 de diciembre de 2026; incorporamos los bocetos y el reglamento en la página.

## Lo que confirmamos el 30/11/2026

Elegimos el repositorio `EmilioA12/robot-limpia-playas`. Accionamos el eje recolector con un motorreductor amarillo, cuyas especificaciones aún debemos completar. Almacenamos las latas en un compartimento dentro de la carrocería. En esa etapa todavía debíamos confirmar sus dimensiones, capacidad y evidencia de funcionamiento.

## Página del proyecto

[Ver documentación](https://emilioa12.github.io/robot-limpia-playas/) · [Repositorio](https://github.com/EmilioA12/robot-limpia-playas)

## Empezar

Preparamos la página en `docs/`. Para verla:

```bash
python -m http.server 8000 --directory docs
```

Abrimos http://localhost:8000. Para publicar en GitHub, seguimos [nuestra guía](contenido/publicacion.md).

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

Editamos el Markdown y los datos, reconstruimos el sitio y subimos también `docs/`. Revisamos nuestros [pendientes](contenido/bitacora.md). Los enlaces `.html` de las fuentes se resuelven en la página generada.

## Criterios y evidencias

[Consultamos nuestra evaluación](contenido/evaluacion.md) y la [matriz CSV](datos/matriz_evaluacion.csv). No asignamos puntos por crear una sección; debemos presentar evidencia completa y coherente con el prototipo físico.

## Nuestra autoría y licencia

Ya identificamos a los integrantes; todavía debemos confirmar la licencia del proyecto. Usamos asistencia de IA para estructurar la documentación, inspeccionar la geometría y preparar las herramientas del sitio. Nosotros revisamos y validamos técnicamente el contenido. Respetamos las licencias de las dependencias de terceros.

## Actualizar el CAD

Para derivar el CAD de forma opcional usamos `cadquery==2.7.0`: ejecutamos `python scripts/derive_cad.py` y luego `python scripts/build_docs.py`. Si cambiamos el STEP, también revisamos la imagen, las dimensiones, la descripción y la versión en los textos; el script no reescribe esas afirmaciones.

## Mecánica incorporada el 02/12/2026

Incorporamos cuatro pares STEP/STL en `docs/assets/piezas/`, junto con vistas CAD y el reporte de inspección. Reportamos que fabricamos la estructura en PLA. También documentamos nuestra alternativa de ruedas grandes y anchas con garra. El ensamble general todavía representa un eje anterior; el eje individual que recibimos mide 200 mm.
