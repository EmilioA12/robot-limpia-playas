# Publicar y actualizar

## Repositorio y página

- [Repositorio del proyecto](https://github.com/EmilioA12/robot-limpia-playas).
- [Documentación web](https://emilioa12.github.io/robot-limpia-playas/).
- Fuentes editables: `contenido/` y `datos/`.
- Salida del sitio: `docs/`, en la rama `main`.

## Configuración de GitHub Pages

En **Settings → Pages**, elegir **Deploy from a branch**, rama **main**, carpeta **/docs** y guardar. Esta configuración se realiza una sola vez; los siguientes cambios en esa carpeta se publican automáticamente. El archivo `.nojekyll` conserva el sitio estático sin procesamiento adicional.

Antes de compartir el enlace, comprobar que la ejecución de **pages build and deployment** ha terminado correctamente en **Actions**. Un commit subido no confirma por sí solo la publicación. Después comprobar la portada, navegación, visor y descargas.

## Vista local

Desde la carpeta raíz ejecutar:

```bash
python -m http.server 8000 --directory docs
```

Abrir `http://localhost:8000`. Abrir HTML directamente como archivo puede bloquear la carga del modelo; usar el servidor local.

## Editar documentación

Los textos editables están en `contenido/*.md`; las tablas de registro están en `datos/`. No editar solo el HTML generado porque se reemplaza al reconstruir.

```bash
python -m pip install -r requirements-docs.txt
python scripts/build_docs.py
python scripts/check_links.py
```

Subir tanto los fuentes como la carpeta `docs/` actualizada. Las rutas relativas permiten cambiar el nombre del repositorio sin reescribir los enlaces del sitio.

## Evidencias

Guardar originales en `evidencias/` y preparar las copias destinadas al sitio dentro de `docs/assets/evidencias/`. Enlazarlas desde el contenido. Para videos grandes usar un alojamiento accesible y registrar su URL, fecha y versión del robot. No registrar archivos inexistentes como evidencia completa.

## Licencias

La licencia del trabajo original del equipo queda pendiente de su decisión. La presencia en GitHub no otorga por sí sola una licencia de reutilización. Three.js se distribuye con su aviso MIT en `docs/assets/vendor/LICENSE-three.txt`. Las fuentes docentes se citan como referencias.
