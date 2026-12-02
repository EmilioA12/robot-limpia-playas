# Robot limpia playas

<p class="lead">Diseño e integración de un robot sobre orugas para recolectar latas y almacenarlas en un compartimento dentro de la carrocería.</p>

<div class="hero-actions"><a class="button" href="mecanica.html">Explorar el diseño 3D</a><a class="button secondary" href="evaluacion.html">Consultar los 31 criterios</a></div>

<figure class="cover"><img src="assets/modelo-cad.png" alt="Vista del ensamble CAD del robot con orugas, carrocería y mecanismo recolector"><figcaption>Ensamble CAD del proyecto. Representación digital; no es una fotografía del prototipo.</figcaption></figure>

## Acerca del proyecto

El equipo desarrolla una **versión física teleoperada por Bluetooth**, desde la aplicación **Arduino Bluetooth** hacia una placa descrita como **mini ESP32**. El diseño utiliza orugas para desplazarse en arena, un sensor infrarrojo previsto para detectar obstáculos y una rampa con eje de cerdas que eleva las latas al girar.

La preparación del hardware toma como referencia la categoría Robots Limpiadores de Playa del TMR 2026: recoger latas negras mate y distinguirlas de las negras con franja amarilla, para entregarlas en los depósitos rojo y verde. El sensor de color se sitúa sobre el compartimento interior, que admite dos latas ajustadas según el equipo. El modelo del sensor y el mecanismo de descarga están por especificar. La estructura propia se fabrica en PLA y se monta sobre el chasis de orugas con panel de aluminio.

**Alcance académico:** demostrar el prototipo bajo control remoto. **Referencia de competencia:** completar la tarea de forma autónoma, sin comunicación con teléfonos u otros dispositivos externos durante la prueba. La teleoperación de esta entrega no demuestra todavía ese requisito de participación.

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
| Integrantes | Emilio Acuña, Joel Riovalle y Alonso Cruz |
| Institución | Universidad Iberoamericana |
| Asignatura | Integración Mecatrónica |
| Docentes | Huber Giron y Janet Lopez |
| Grupo | Pendiente de indicar |
| Fecha de entrega comunicada | 2 de diciembre de 2026 |
| Versión solicitada | Una versión física con hardware orientado a las tareas de la competencia |
| Operación de esta entrega | Control remoto por Bluetooth con Arduino Bluetooth y mini ESP32 |

## Avance mecánico

Ya están disponibles las [cuatro piezas con vistas CAD, medidas y descargas STEP/STL](mecanica.html#catalogo-de-piezas). La [descripción del recolector](recoleccion.html#por-que-se-eligio-una-rampa-de-barras) explica la elección de barras separadas, el paso de las cerdas y el almacenamiento de dos latas.

## Referencias del proyecto

- [Reglamento de Robots Limpiadores de Playa, TMR 2026](assets/reglamento-tmr-2026.pdf). Documento aportado por el equipo.
- [Bocetos originales del equipo](assets/bocetos-originales.jpg), incorporados el 1 de diciembre de 2026.

- [Criterios oficiales de evaluación](https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html). Rúbrica resumida, versión 1.0.0; consultada el 30 de noviembre de 2026.
- [Página de referencia: documentación CNC](https://hubergiron.github.io/cnc/diseno-mecanico-cnc/). Referencia de organización y navegación.
- Ensamble aportado por el equipo: `Robot_recolector_ensamble_v1(5).step`. Coincide con el modelo ya incorporado; geometría sin modificaciones.

La documentación se prepara con asistencia de IA para organización, redacción y presentación del CAD. Las decisiones de ingeniería y las evidencias experimentales deben ser revisadas y aportadas por el equipo.
