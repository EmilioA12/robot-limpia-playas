# Validación de la entrega inicial

Fecha: 27/11/2026.

- 13 páginas de documentación generadas y un HTML adicional para el visor.
- 31 criterios únicos; pesos totales de 100 puntos.
- 253 enlaces internos revisados sin archivos o anclas ausentes.
- STEP original idéntico al adjunto, comprobado mediante SHA-256.
- Malla derivada validada: 65 sólidos, 553964 triángulos; índices y coordenadas válidos.
- Sintaxis JavaScript del visor revisada.
- La vista PNG del CAD fue inspeccionada.

## Comprobación del 30/11/2026

- Portada y navegación comprobadas visualmente en navegador.
- 13 páginas reconstruidas y 253 enlaces internos sin errores.
- Mejora de legibilidad de navegación, tablas y controles.
- El navegador de prueba no ofrece WebGL: no se pudo verificar giro/zoom del visor interactivo. Se incorpora imagen CAD de respaldo y descarga STEP cuando no se puede inicializar el visor.
- El STEP fuente se conserva; no se modifica la geometría del robot.
- Los resultados del prototipo, electrónica y firmware siguen pendientes de evidencias del equipo.

La publicación se configura desde `main`, carpeta `/docs`; su estado se comprueba en GitHub Actions. Las comprobaciones documentales no constituyen ensayos del robot físico.
