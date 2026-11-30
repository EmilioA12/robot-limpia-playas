# Arquitectura general

## Descomposición funcional propuesta

Esta arquitectura es conceptual. La electrónica y las interfaces se actualizarán cuando se confirmen los componentes reales.

| Subsistema | Función | Entradas | Salidas e interfaces | Estado |
|---|---|---|---|---|
| Estructura | Soportar e integrar el robot | Cargas mecánicas | Fijaciones y envolvente | Representado en CAD |
| Movilidad | Desplazar el conjunto | Energía y orden de movimiento | Movimiento sobre el terreno | Orugas representadas; actuadores pendientes |
| Recolección | Introducir residuos al sistema | Residuos, movimiento y energía | Material recolectado | Rampa y eje representados; motorreductor amarillo y compartimento interior para latas confirmados por el equipo; validación pendiente |
| Alimentación | Distribuir energía | Fuente por definir | Ramas de potencia y control | Pendiente |
| Control e interfaz | Interpretar órdenes y coordinar acciones | Operador y sensores por definir | Órdenes a accionamientos y estado | Pendiente |

## Relaciones previstas

El operador entrega órdenes al control; el control solicita movimiento y recolección; la alimentación suministra energía a ambos accionamientos y a la electrónica. La estructura conecta físicamente estos elementos. La realimentación mediante sensores depende de los componentes que finalmente se seleccionen.

**Pendiente B04:** reemplazar esta descripción por un diagrama del sistema confirmado. **Pendiente B13:** elaborar además un diagrama electrónico con tensiones, señales, protecciones y conexiones reales.

## Interfaces por cerrar

| Interfaz | Dato que debe fijarse |
|---|---|
| Control → movilidad | Número de canales, señales, tensión lógica y driver |
| Control → recolector | Motor, señal, regulación y sentido |
| Fuente → potencia | Rango de tensión, corriente continua y de arranque |
| Fuente → lógica | Regulación y referencia eléctrica |
| Mecanismo → chasis | Puntos de fijación, tolerancias, cargas y holguras |
| Operador → interfaz | Medio de control, comandos y comportamiento ante pérdida de enlace |
