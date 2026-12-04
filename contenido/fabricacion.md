# 2.1 Fabricación y ensamblaje

## Registro de fabricación

Las piezas propias se fabricaron por **impresión 3D FDM en PLA**; el chasis de orugas y las ruedas son comerciales.

| Pieza | Archivo | Proceso | Material | Impresora · parámetros | Ajustes posteriores |
|---|---|---|---|---|---|
| Carrocería | `Carroceria_RC_190x200x120_v1.stl` | FDM | PLA blanco | Por registrar | Por registrar |
| Base hueca | `Base_hueca_RC_138x72x20_v1.stl` | FDM | PLA | Por registrar | — |
| Rampa | `Rampa_peine_6_barras_35grados_v1.stl` | FDM | PLA negro | Por registrar | — |
| Eje | `Eje_recolector_200mm_v1.stl` | FDM | PLA negro | Por registrar | Fijación de los haces de cerdas |

Las medidas de cada pieza están en los [planos de fabricación](mecanica.html#planos-de-fabricacion). Para cada pieza falta anotar: impresora, boquilla, altura de capa, relleno, temperaturas, orientación, soportes y tiempo de impresión.

<figure class="cover"><img src="assets/evidencias/piezas-listas-ensamble.jpg" alt="Piezas impresas listas para ensamblar: base hueca, carrocería blanca y chasis de orugas con motores"><figcaption>Figura 7. Piezas listas para el ensamble: base hueca (arriba a la izquierda), chasis de orugas con sus motores (arriba a la derecha) y carrocería con tolva (abajo).</figcaption></figure>

## Secuencia de ensamblaje

<div class="gallery">
<figure><img src="assets/evidencias/orugas-armado.jpg" alt="Orugas y ruedas desmontadas durante el armado"><figcaption>Figura 8. Paso 1: armado de orugas y ruedas.</figcaption></figure>
<figure><img src="assets/evidencias/vista-inferior-chasis.jpg" alt="Vista inferior: panel de aluminio con los dos motores de tracción y la rampa"><figcaption>Figura 9. Pasos 1–2: motores de tracción en el chasis y base montada.</figcaption></figure>
<figure><img src="assets/evidencias/montaje-compartimento.jpeg" alt="Carrocería montada sobre las orugas con el motorreductor amarillo a un lado"><figcaption>Figura 10. Paso 3: carrocería sobre el chasis; motorreductor de la escobilla.</figcaption></figure>
<figure><img src="assets/evidencias/cableado-en-tolva.jpg" alt="Rampa instalada y cableado dentro de la tolva"><figcaption>Figura 11. Pasos 4 y 6: rampa instalada y cableado en la tolva.</figcaption></figure>
</div>

Secuencia reconstruida a partir de las fotografías del armado.

1. **Chasis.** Armar las orugas con sus ruedas de conducción y tensoras; fijar los dos motorreductores de 12 V al panel de aluminio.
2. **Base.** Fijar la base hueca al panel de aluminio.
3. **Carrocería.** Montar la carrocería sobre la base y fijar el motorreductor TT en el costado.
4. **Rampa.** Fijar la rampa al frente de la carrocería, con la punta de las barras a ras del suelo.
5. **Escobilla.** Insertar el eje con los haces de cerdas, acoplar un extremo al motorreductor y apoyar el otro en la carrocería; verificar que las cerdas pasen entre las barras sin trabarse.
6. **Electrónica.** Instalar las placas perforadas, el XL4015, el interruptor y la batería; cablear según la [sección 3](electronica.html) y probar cada bloque antes de cerrar.

## Evidencia del ensamble

<div class="gallery">
<figure><img src="assets/evidencias/ensamble-en-laboratorio.jpg" alt="Robot completo con escobilla y rampa"><figcaption>Figura 12. V1 ensamblada: orugas, carrocería PLA, rampa de barras, eje con cerdas y motorreductor TT (amarillo, a la izquierda).</figcaption></figure>
<figure><img src="assets/evidencias/prueba-recoleccion-lata.jpg" alt="Robot con lata sobre la rampa"><figcaption>Figura 13. V1 con una lata en la rampa, previa a la captura.</figcaption></figure>
</div>

## Versiones

| Versión | Fecha | Descripción | Resultado |
|---|---|---|---|
| V0 | Oct. 2026 | Prototipo de movilidad: chasis de orugas pequeño con carcasa roja, motores de 0.2 N·m | No avanzó en arena ([video](assets/evidencias/v0-prueba-arena.mp4)); se cambiaron los motores |
| V1 | Dic. 2026 | Chasis de orugas con motores de 12 V, carrocería PLA, rampa y escobilla | Versión entregada |

La comparación entre versiones está en [Integración y pruebas](pruebas.html#comparacion-de-versiones).
