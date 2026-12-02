# Robot limpia playas

<p class="lead">Diseño e integración de un robot limpia playas con movilidad por orugas y un mecanismo de rampa y cerdas para recoger latas y transportarlas en un compartimento interior.</p>

<div class="hero-actions"><a class="button" href="mecanica.html">Explorar el diseño 3D</a><a class="button secondary" href="evaluacion.html">Consultar los 31 criterios</a></div>

<figure class="cover"><img src="assets/modelo-cad.png" alt="Vista del ensamble CAD del robot con orugas, carrocería y mecanismo recolector"><figcaption>Ensamble CAD del proyecto. Representación digital; no es una fotografía del prototipo.</figcaption></figure>

## Acerca del proyecto

Desarrollamos hardware para recolectar y separar latas en arena. Para la entrega académica, operaremos el robot **a distancia mediante Bluetooth** desde la aplicación Arduino Bluetooth. Utilizamos dos placas de desarrollo SuperMini ESP32-S3. No tomamos el diagrama V8 que recibimos como referencia definitiva para identificar los componentes ni el pinout.

Diseñamos el robot con orugas para desplazarnos sobre arena, un sensor infrarrojo E18-D80NK para detectar objetos y un sensor de color TCS230 sobre el compartimento. Recolectamos las latas con una rampa de barras y un eje con cerdas que gira para subirlas; reportamos que el compartimento admite dos latas ajustadas. Aún debemos integrar y probar la clasificación y el mecanismo de descarga. Imprimimos la estructura en PLA y la montamos sobre un chasis de orugas con panel de aluminio.

**Alcance académico:** demostrar que podemos operar el prototipo a distancia. **Objetivo de diseño:** preparar el hardware para desplazarnos sobre arena, detectar obstáculos, recolectar y clasificar latas. La detección no demuestra por sí sola que evadimos obstáculos, y la teleoperación no demuestra autonomía para competir.

<div class="notice"><strong>Documentación en desarrollo.</strong> Organizamos la página en torno a los 31 criterios de la evaluación. Los espacios pendientes indican qué información o evidencia aún debemos incorporar; no representan resultados ni criterios acreditados.</div>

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
| Fecha de entrega | 2 de diciembre de 2026 |
| Versión solicitada | Una versión física con hardware orientado a las tareas de la competencia |
| Operación académica | Control remoto por Bluetooth con Arduino Bluetooth |

## Avance mecánico

Ya incorporamos las [cuatro piezas con vistas CAD, medidas y descargas STEP/STL](mecanica.html#catalogo-de-piezas). En la [descripción del recolector](recoleccion.html#por-que-elegimos-una-rampa-de-barras) explicamos la función de la rampa abierta, el paso de las cerdas y el almacenamiento de dos latas. En el [apartado de electrónica](electronica.html) documentamos la configuración que confirmamos; todavía debemos completar el esquema de conexiones.

## Referencias del proyecto

- [Reglamento de Robots Limpiadores de Playa, TMR 2026](assets/reglamento-tmr-2026.pdf), que usamos como referencia.
- [Nuestros bocetos originales](assets/bocetos-originales.jpg), incorporados el 1 de diciembre de 2026.

- [Criterios oficiales de evaluación](https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html). Rúbrica resumida, versión 1.0.0; consultada el 30 de noviembre de 2026.
- [Página de referencia: documentación CNC](https://hubergiron.github.io/cnc/diseno-mecanico-cnc/). Referencia de organización y navegación.
- Incorporamos el ensamble `Robot_recolector_ensamble_v1(5).step`. Coincide con el modelo anterior; no modificamos su geometría.

Preparamos esta documentación con asistencia de IA para organizar y redactar el contenido y presentar el CAD. Nosotros revisamos las decisiones de ingeniería y aportamos las evidencias experimentales.
