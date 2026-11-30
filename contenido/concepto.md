# Concepto y requisitos

## Necesidad y propósito — borrador para confirmar

El proyecto busca apoyar la recolección de residuos en una playa mediante un robot móvil con mecanismo recolector. La validación deberá establecer qué residuos puede recoger, en qué condiciones de arena y con qué desempeño. No se ha documentado una caracterización del sitio ni entrevistas con usuarios.

**Objetivo general propuesto:** diseñar, construir e integrar un prototipo capaz de desplazarse sobre la superficie de prueba y recoger los residuos definidos por el equipo, demostrando el funcionamiento con mediciones y evidencia real.

**Objetivos específicos propuestos:** integrar movilidad y recolección; desarrollar alimentación y control; documentar fabricación reproducible; evaluar desplazamiento, recolección, consumo y facilidad de operación.

## Requisitos verificables

Los siguientes requisitos son una propuesta de trabajo, no especificaciones aprobadas. Antes de ensayar se deben fijar sus umbrales.

| ID | Requisito propuesto | Métrica y verificación | Valor objetivo |
|---|---|---|---|
| R01 | Desplazarse en la superficie acordada | Distancia, tiempo y atascos; prueba P01 | Pendiente |
| R02 | Recoger los residuos objetivo | Unidades recuperadas / unidades colocadas; P02 | Pendiente |
| R03 | Retener los residuos recogidos | Unidades conservadas tras recorrido; P03 | Pendiente |
| R04 | Operar durante el tiempo acordado | Tiempo, tensión y corriente bajo carga; P04 | Pendiente |
| R05 | Detener accionamientos mediante el control definido | Tiempo y distancia de detención; P05 | Pendiente |
| R06 | Permitir reproducción del prototipo | Archivos, BOM, planos y montaje verificados | Pendiente |
| R07 | Ejecutar los modos exigidos en clase | Ensayo por cada modo; P06 | Modos por confirmar |

## Restricciones por confirmar

Tipo y tamaño de residuos; arena seca/húmeda y profundidad; dimensiones y masa máximas; presupuesto; tiempo de operación; métodos de fabricación; número y materiales de versiones obligatorias; tarjeta electrónica requerida; fecha de entrega. No se presume operación en agua ni impermeabilidad.

## Bocetos

**Pendiente B02:** incorporar los bocetos originales con fecha, autor y disposición de subsistemas. El render CAD no sustituye automáticamente el boceto solicitado.

## Alternativas y selección

**Pendiente B03:** reconstruir las alternativas realmente consideradas por el equipo. Si la comparación se realiza ahora, registrarla como revisión posterior al CAD.

| Función | Opciones a discutir, no decisiones históricas | Criterios de selección |
|---|---|---|
| Movilidad | Orugas / ruedas | Tracción en arena, maniobra, consumo, fabricación |
| Recolección | Eje con cerdas y rampa / banda / pala | Residuos admitidos, arena arrastrada, atascos, par |
| Operación | Mando directo / teleoperación / autonomía | Requisitos de clase, complejidad y pruebas |

Registrar la opción elegida, cálculos o pruebas que la justifican, costo, limitaciones y responsable. No asignar puntuaciones sin fundamento.
