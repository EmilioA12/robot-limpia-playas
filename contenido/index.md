# Robot limpia playas

<p class="lead">Diseño e integración de un robot limpia playas con movilidad por orugas y un mecanismo de rampa y cerdas para recoger latas y transportarlas en un compartimento interior.</p>

<div class="hero-actions"><a class="button" href="mecanica.html">Explorar el diseño 3D</a><a class="button secondary" href="evaluacion.html">Consultar los 31 criterios</a></div>

<figure class="cover"><img src="assets/modelo-cad.png" alt="Vista del ensamble CAD del robot con orugas, carrocería y mecanismo recolector"><figcaption>Ensamble CAD del proyecto. Representación digital; no es una fotografía del prototipo.</figcaption></figure>

## Acerca del proyecto

El proyecto desarrolla hardware para una tarea de recolección y separación de latas en arena. Para la entrega académica, el robot se operará **a distancia mediante Bluetooth** desde la aplicación Arduino Bluetooth. El equipo reporta dos placas SuperMini ESP32-S3; sin embargo, el diagrama V8 identifica las placas como ESP32-C3 HW-466AB. El modelo físico queda pendiente de confirmar antes de fijar el pinout del sistema.

El diseño contempla orugas para desplazarse sobre arena, un sensor infrarrojo E18-D80NK para detectar objetos y un sensor de color TCS230 sobre el compartimento. La recolección se realiza con una rampa de barras y un eje con cerdas que gira para subir las latas; el compartimento admite dos latas ajustadas, según el equipo. La clasificación y el mecanismo de descarga todavía requieren integración y pruebas. La estructura impresa se reporta en PLA y se monta con un chasis de orugas cuyo panel es de aluminio.

**Alcance académico:** demostrar la operación teleoperada del prototipo. **Objetivo de diseño:** preparar hardware para desplazarse en arena, detectar obstáculos, recolectar y clasificar latas. La detección no demuestra por sí sola evasión, y la teleoperación no demuestra autonomía para competir.

<div class="notice"><strong>Documentación en desarrollo.</strong> La estructura contempla los 31 criterios de la evaluación. Los espacios pendientes indican qué información o evidencia falta; no representan resultados ni criterios acreditados.</div>

## Contenido del proyecto

<div class="chapter-grid">
<a href="concepto.html"><span>Concepto y definición</span><p>Problema, objetivos, requisitos, bocetos y elección de la solución.</p></a>
<a href="mecanica.html"><span>Mecánica y fabricación</span><p>Ensamble 3D, dimensiones, materiales, planos y construcción.</p></a>
<a href="electronica.html"><span>Electrónica</span><p>Alimentación, componentes, circuitos, tarjeta y verificaciones.</p></a>
<a href="software.html"><span>Programación e interfaz</span><p>Arquitectura, lógica, operación y código del robot.</p></a>
<a href="pruebas.html"><span>Integración y pruebas</span><p>Montaje, ensayos, mediciones y comparación de versiones.</p></a>
<a href="conclusiones.html"><span>Conclusiones y entrega</span><p>Resultados, limitaciones y coherencia de las evidencias.</p></a>
</div>

## Equipo

| Información | Dato |
|---|---|
| Proyecto | Robot limpia playas |
| Integrantes | Emilio Acuña, Joel Riovalle |
| Institución | Universidad Iberoamericana |
| Asignatura | Integración Mecatrónica |
| Docentes | Huber Giron y Janet Lopez |
| Grupo | Pendiente de indicar |
| Fecha de entrega | 2 de diciembre de 2026 |
| Versión solicitada | Una versión física con hardware orientado a las tareas de la competencia |
| Operación académica | Control remoto por Bluetooth con Arduino Bluetooth |

## Avance mecánico

Ya están disponibles las [cuatro piezas con vistas CAD, medidas y descargas STEP/STL](mecanica.html#catalogo-de-piezas). La [descripción del recolector](recoleccion.html#por-que-se-eligio-una-rampa-de-barras) explica la función de la rampa abierta, el paso de las cerdas y el almacenamiento de dos latas. El [apartado de electrónica](electronica.html) distingue el hardware reportado por el equipo de las diferencias que aún deben resolverse con el diagrama V8.

## Referencias del proyecto

- [Reglamento de Robots Limpiadores de Playa, TMR 2026](assets/reglamento-tmr-2026.pdf). Documento aportado por el equipo.
- [Bocetos originales del equipo](assets/bocetos-originales.jpg), incorporados el 1 de diciembre de 2026.

- [Criterios oficiales de evaluación](https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html). Rúbrica resumida, versión 1.0.0; consultada el 30 de noviembre de 2026.
- [Página de referencia: documentación CNC](https://hubergiron.github.io/cnc/diseno-mecanico-cnc/). Referencia de organización y navegación.
- Ensamble aportado por el equipo: `Robot_recolector_ensamble_v1(5).step`. Coincide con el modelo ya incorporado; geometría sin modificaciones.

La documentación se prepara con asistencia de IA para organización, redacción y presentación del CAD. Las decisiones de ingeniería y las evidencias experimentales deben ser revisadas y aportadas por el equipo.
