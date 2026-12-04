# 6. Conclusiones

## Cumplimiento de requisitos

| ID | Requisito | Evidencia | Estado |
|---|---|---|---|
| R01 | Avanzar sobre arena | P-01 (V0 falló); V1 sin probar en arena | Pendiente |
| R02 | Levantar una lata | P-04 | Cumplido en mesa |
| R03 | Almacenar dos latas | Capacidad de la tolva | Cumplido |
| R04 | Detectar y contar cada lata | Conteo por flanco del IR en la placa B; E-06 | Pendiente de probar |
| R05 | Clasificar por color | Calibración `CAL:A` / `CAL:B`; E-07 | Pendiente de calibrar |
| R06 | Operar por BLE con paro | P-03; paro por pérdida de mando en el firmware | Parcial |
| R07 | Autonomía ≥ 5 min | Estimación ≈ 1.3 h | Pendiente de medir |
| R08 | Caber en 50 cm | CAD 28 × 23 × 19 cm | Cumplido |

## Conclusiones

1. **Movilidad.** La prueba de la V0 mostró que el par era el factor limitante en arena (0.2 N·m frente a ≈ 1 N·m). La V1 usa un chasis de orugas con motores de 12 V, que reparte la carga y aumenta la tracción; su desempeño en arena aún debe medirse.
2. **Recolección.** La combinación de rampa de barras y escobilla levanta una lata con un solo actuador encendido/apagado. El agarre depende de la densidad de cerdas: con pocas cerdas la captura falló y con más haces funcionó. La separación libre de 27 mm entre barras deja pasar arena y cerdas sin que la lata (≈ 66 mm) se caiga.
3. **Electrónica.** Repartir el control en dos ESP32-C3 separa la tracción (con BLE) de los sensores y la escobilla, y deja pines libres para añadir autonomía. Los adaptadores de nivel protegen las entradas de 3.3 V frente a sensores de 5 V.
4. **Software.** El firmware prioriza la seguridad: rampas de aceleración, paro al soltar el mando o perder la conexión, escobilla condicionada a un latido reciente y a que haya operador, y tramas UART con CRC y número de secuencia. La clasificación por proporciones RGB/C con calibración guardada en flash tolera cambios de intensidad de luz, pero no de color de la luz ni de orientación de la lata.

## Limitaciones y trabajo futuro

- El robot no es autónomo; para competir en el TMR falta la lógica de navegación, la detección del borde arena/lona y un mecanismo de descarga hacia los depósitos.
- La clasificación por color mira la lata desde arriba, mientras la franja amarilla está en el 25 % inferior; según la orientación de la lata puede no ser visible.
- Si el motorreductor amarillo fuera la versión común de 3–6 V, alimentado con VBAT trabajaría sobrevoltado; en ese caso conviene conectar PWMA de TB2 a un GPIO y limitar el ciclo útil al 50 %.
- Faltan fusible en VBAT y monitoreo de voltaje de la batería.
- Las PCB diseñadas en KiCad no se fabricaron; generar Gerber y ajustar la alimentación de TB2 (en el diseño V8 venía de un convertidor de 6 V, en el robot sale de la batería).

## Índice de evidencias

| Evidencia | Archivo | Criterios |
|---|---|---|
| Bocetos | [bocetos-originales.jpg](assets/bocetos-originales.jpg) | B02 |
| CAD de piezas (STEP/STL) | [Diseño mecánico](mecanica.html#piezas-disenadas) | B05, B07 |
| Ensamble CAD | [Robot_recolector_ensamble_v1.step](assets/Robot_recolector_ensamble_v1.step) | B05, B07 |
| BOM mecánica y electrónica | [bom_mecanica.csv](assets/bom_mecanica.csv) · [bom_electronica.csv](assets/bom_electronica.csv) | B06, B14 |
| Fotografías de armado | [Fabricación](fabricacion.html#evidencia-del-ensamble) | B10, B11 |
| Diagramas eléctricos | [Electrónica](electronica.html) · [conexiones.csv](assets/conexiones.csv) | B13, B15 |
| Proyectos KiCad | [Tracción](assets/electronica/Traccion_C3_V8.zip) · [Recolección](assets/electronica/Recoleccion_C3_V8.zip) | B16 |
| Planos de fabricación | [planos-robot-limpia-playas.pdf](assets/planos/planos-robot-limpia-playas.pdf) | B08 |
| Firmware | [Placa A](assets/firmware/placa_a_main.py) · [Placa B](assets/firmware/placa_b_main.py) | B19–B24 |
| Video prueba en arena V0 | [v0-prueba-arena.mp4](assets/evidencias/v0-prueba-arena.mp4) | B12, B29 |
| Reporte de integración | [PDF](assets/evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf) | B12, B25–B29 |
| Resultados de pruebas | [resultados_pruebas.csv](assets/resultados_pruebas.csv) | B12, B26–B28 |

## Pendientes para la entrega final

- [ ] Registrar las pruebas E-01 a E-08, en especial la corriente de los motores (la bandera `TRACCION_VALIDADA` ya está en `True`).
- [ ] Calibrar A y B con latas reales y medir el acierto de clasificación.
- [ ] Prueba de movilidad en arena y prueba funcional completa en video.
- [ ] Capturas de la app configurada.
- [ ] Planos acotados en PDF y parámetros de impresión.
- [ ] Foto final de la integración con batería y elementos señalados.
- [ ] Subir el video del control de orugas desde la app (`v01_orugas_app_control.mp4`).
