# Diseño mecánico y CAD

## Ensamble recibido

El archivo contiene una estructura organizada como `Robot_recolector_v1`, con carrocería y base, chasis representativo y conjunto de recolección. Los nombres internos identifican orugas laterales, ruedas, soportes, seis barras de rampa, eje colector, bujes, portacerdas y tres filas de cerdas.

Los nombres describen la intención del modelo; no certifican materiales, piezas comerciales ni fabricación.

<div class="viewer"><iframe src="assets/visor.html" title="Visor 3D del ensamble del robot" loading="lazy"></iframe></div>

Arrastra para girar; usa la rueda para acercar; clic derecho para desplazar. El visor muestra la geometría del STEP. En pantallas táctiles, arrastra para girar y usa dos dedos para acercar. Puedes restablecer la vista con el botón del visor.

## Inspección geométrica

| Dato | Resultado |
|---|---|
| Unidad declarada en STEP | Milímetro |
| Extensión en eje X del CAD | 280.58 mm |
| Extensión en eje Y del CAD | 230.00 mm |
| Extensión en eje Z del CAD | 185.40 mm |
| Sólidos importados | 65 |
| Archivo fuente | Robot_recolector_ensamble_v1(3).step |

Las extensiones son la caja envolvente del ensamble completo en sus coordenadas originales. No se asignan todavía a largo, ancho y altura funcionales. Los 65 sólidos no equivalen a 65 piezas de fabricación ni a cantidades definitivas de la BOM.

## Descargas

- [Ensamble STEP original](assets/Robot_recolector_ensamble_v1.step).
- [Informe de inspección y huella SHA-256](assets/inspeccion.json).
- [Vista del CAD](assets/modelo-cad.png).

El STEP permite intercambio geométrico, pero no necesariamente conserva el árbol paramétrico del programa de origen. Para B07 se deben incorporar también los archivos nativos editables y los archivos efectivamente usados en fabricación, por versión.

## Alcance y pendientes del diseño

1. Confirmar qué partes del chasis representativo corresponden al equipo comprado.
2. Documentar accionamientos, transmisiones, fijaciones y tolerancias reales.
3. Confirmar diámetro y longitud del eje: su nombre interno incluye `D6_L230`, pero esto no constituye un plano ni una aprobación de esas medidas.
4. Añadir planos acotados, materiales y ajustes de cada pieza relevante.
5. Medir el robot ensamblado y contrastar dimensiones con el CAD.

**Pendientes B05–B08:** especificación mecánica completa, BOM validada, piezas editables finales y planos. El modelo recibido es una base, no una demostración de cumplimiento de todos estos puntos.
