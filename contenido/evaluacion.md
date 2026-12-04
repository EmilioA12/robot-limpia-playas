# Autoevaluación

<p class="lead">Estado de la evidencia frente a los 31 criterios de la <a href="https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html">rúbrica resumida</a>. Un criterio se marca <em>Cumple</em> solo si toda su evidencia está publicada y corresponde a la versión física presentada.</p>

| Estado | Criterios | Peso |
|---|---:|---:|
| <span class="estado cumple">Cumple</span> | 7 | 21 |
| <span class="estado parcial">Parcial</span> | 21 | 69 |
| <span class="estado pendiente">Pendiente</span> | 3 | 10 |
| **Total** | **31** | **100** |

Puntaje acreditable con la evidencia actual (solo criterios que cumplen): **21 / 100**.

[Descargar matriz en CSV](assets/matriz_evaluacion.csv)

## 1. Concepto y definición

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B01 | Problema, objetivos y requisitos | 3 | <span class="estado cumple">Cumple</span> | [Problema, objetivos, alcance y tabla de requisitos con método de verificación.](concepto.html#requisitos-y-restricciones) | — |
| B02 | Bocetos de la solución | 3 | <span class="estado cumple">Cumple</span> | [Lámina de bocetos con vistas lateral, superior y perspectiva.](concepto.html#bocetos) | — |
| B03 | Alternativas y selección | 3 | <span class="estado cumple">Cumple</span> | [Comparación ruedas + garra frente a orugas + rampa con escobilla y justificación.](concepto.html#alternativas-y-seleccion) | — |
| B04 | Arquitectura general | 3 | <span class="estado cumple">Cumple</span> | [Diagrama de subsistemas y tabla de interfaces.](concepto.html#arquitectura-general) | — |

## 2. Mecánica y fabricación

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B05 | Arquitectura y dimensiones mecánicas | 3 | <span class="estado parcial">Parcial</span> | [Dimensiones CAD, geometría de la rampa, chasis y accionamiento.](mecanica.html#configuracion-general) | Detalle de uniones y acople motor-eje. |
| B06 | Lista de materiales mecánicos | 4 | <span class="estado parcial">Parcial</span> | [BOM con piezas, cantidades, material y dimensiones.](mecanica.html#lista-de-materiales-mecanicos) | Proveedor y costo. |
| B07 | Archivos editables y de fabricación | 4 | <span class="estado parcial">Parcial</span> | [STEP y STL de cuatro piezas y del ensamble.](mecanica.html#piezas-disenadas) | Archivo CAD nativo y ensamble actualizado con el eje de 200 mm. |
| B08 | Planos de fabricación | 4 | <span class="estado pendiente">Pendiente</span> | [Ver sección](mecanica.html#planos-de-fabricacion) | Planos acotados de carrocería, base, rampa y eje. |
| B09 | Registro de fabricación por versión | 3 | <span class="estado parcial">Parcial</span> | [Proceso y material por pieza.](fabricacion.html#registro-de-fabricacion) | Impresora, parámetros, tiempos y ajustes. |
| B10 | Secuencia de construcción y ensamblaje | 3 | <span class="estado parcial">Parcial</span> | [Secuencia de montaje en seis pasos con fotografías.](fabricacion.html#secuencia-de-ensamblaje) | Fotografía de cada paso. |
| B11 | Evidencia de las versiones ensambladas | 4 | <span class="estado parcial">Parcial</span> | [Fotografías del robot ensamblado, del chasis y del mecanismo.](fabricacion.html#evidencia-del-ensamble) | Foto final con batería y elementos señalados. |
| B12 | Pruebas mecánicas | 3 | <span class="estado parcial">Parcial</span> | [Ensayos de movilidad en arena y de captura de lata con ajustes.](pruebas.html#resultados-de-pruebas) | Prueba de movilidad en arena con la versión actual. |

## 3. Electrónica

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B13 | Diagrama de bloques electrónico | 3 | <span class="estado cumple">Cumple</span> | [Diagrama de bloques con alimentación, control, entradas y salidas.](electronica.html#diagrama-de-bloques) | — |
| B14 | Lista de materiales electrónicos | 3 | <span class="estado parcial">Parcial</span> | [BOM con número de parte, cantidad y especificación.](electronica.html#lista-de-materiales-electronicos) | Referencias de compra de cada componente. |
| B15 | Esquemático completo y editable | 4 | <span class="estado parcial">Parcial</span> | [Diagramas de conexión del circuito instalado (generados de un CSV) y esquemático KiCad V8.](electronica.html#conexiones-de-la-placa-a) | Actualizar en KiCad la alimentación de TB2 desde la batería. |
| B16 | Diseño de tarjeta y archivos de fabricación | 4 | <span class="estado parcial">Parcial</span> | [Proyectos KiCad de las dos tarjetas con vistas de PCB.](electronica.html#tarjetas) | Archivos Gerber y de perforación. |
| B17 | Manufactura y montaje electrónico | 3 | <span class="estado parcial">Parcial</span> | [Fotografías de las tarjetas perforadas Steren y pruebas de banco.](electronica.html#tarjetas) | Foto de la tarjeta B terminada y correcciones hechas. |
| B18 | Pruebas electrónicas por bloques | 3 | <span class="estado pendiente">Pendiente</span> | [Protocolo de pruebas por bloque definido.](electronica.html#pruebas-por-bloques) | Mediciones registradas. |

## 4. Programación e interfaz

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B19 | Arquitectura del software | 3 | <span class="estado cumple">Cumple</span> | [Diagrama de módulos de ambas placas, protocolo de órdenes y enlace UART.](software.html#arquitectura) | — |
| B20 | Diagrama de flujo | 3 | <span class="estado parcial">Parcial</span> | [Diagrama de flujo del lazo principal de la placa A.](software.html#diagrama-de-flujo) | Diagrama de la placa B. |
| B21 | Interfaz y procedimiento de operación | 3 | <span class="estado parcial">Parcial</span> | [Configuración de la app, órdenes y procedimiento de operación.](software.html#interfaz-y-operacion) | Capturas de pantalla de la app. |
| B22 | Librerías y dependencias | 3 | <span class="estado cumple">Cumple</span> | [Tabla de herramientas, módulos y versiones.](software.html#librerias-y-herramientas) | — |
| B23 | Organización en funciones | 4 | <span class="estado parcial">Parcial</span> | [Tabla de clases y funciones de la placa A.](software.html#organizacion-en-funciones) | Funciones de la placa B. |
| B24 | Código fuente final descargable | 4 | <span class="estado parcial">Parcial</span> | [Código MicroPython de la placa A con instrucciones de carga.](software.html#codigo-fuente) | Código de la placa B. |

## 5. Integración y pruebas

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B25 | Integración física de subsistemas | 3 | <span class="estado parcial">Parcial</span> | [Fotografías del cableado en la tolva y del montaje.](pruebas.html#integracion-fisica) | Foto con batería, placas y drivers instalados. |
| B26 | Integración entre electrónica y software | 3 | <span class="estado parcial">Parcial</span> | [Tabla orden → acción; control de orugas en banco verificado.](pruebas.html#integracion-electronica-y-software) | Verificar escobilla, IR y color en el robot. |
| B27 | Pruebas de los modos de operación | 4 | <span class="estado parcial">Parcial</span> | [Modo teleoperado probado en banco.](pruebas.html#modos-de-operacion) | Video de cada modo enlazado. |
| B28 | Prueba funcional completa | 3 | <span class="estado pendiente">Pendiente</span> | [Protocolo definido.](pruebas.html#prueba-funcional-completa) | Video continuo: avance, captura y almacenamiento. |
| B29 | Comparación de las versiones fabricadas | 3 | <span class="estado parcial">Parcial</span> | [Comparación V0 (prototipo de movilidad) y V1.](pruebas.html#comparacion-de-versiones) | Mediciones de V1 en las mismas condiciones. |

## 6. Conclusiones y entrega

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B30 | Conclusiones técnicas | 2 | <span class="estado parcial">Parcial</span> | [Conclusiones con requisitos, problemas y limitaciones.](conclusiones.html#conclusiones) | Actualizar con las pruebas finales. |
| B31 | Evidencias coherentes con la entrega | 2 | <span class="estado parcial">Parcial</span> | [Índice de evidencias y archivos.](conclusiones.html#indice-de-evidencias) | Videos y fotos de la versión final. |
