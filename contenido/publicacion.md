# Publicar y actualizar

## Repositorio y página

- Publicamos el [repositorio del proyecto](https://github.com/EmilioA12/robot-limpia-playas).
- Consultamos la [documentación web](https://emilioa12.github.io/robot-limpia-playas/).
- Editamos las fuentes en `contenido/` y `datos/`.
- Generamos el sitio en `docs/`, dentro de la rama `main`.

## Configuración de GitHub Pages

En **Settings → Pages**, elegimos **Deploy from a branch**, la rama **main** y la carpeta **/docs**, y guardamos los cambios. Configuramos esto una sola vez; GitHub publica automáticamente las siguientes modificaciones que hagamos en esa carpeta. Con el archivo `.nojekyll` evitamos procesamiento adicional del sitio estático.

Antes de compartir el enlace, comprobamos que la ejecución de **pages build and deployment** haya terminado correctamente en **Actions**. Un commit subido no confirma por sí solo la publicación. Después revisamos la portada, la navegación, el visor y las descargas.

## Vista local

Desde la carpeta raíz ejecutamos:

```bash
python -m http.server 8000 --directory docs
```

Abrimos `http://localhost:8000`. Evitamos abrir el HTML directamente como archivo porque puede bloquear la carga del modelo; usamos el servidor local.

## Editar documentación

Editamos los textos en `contenido/*.md` y las tablas de registro en `datos/`. No modificamos únicamente el HTML generado porque lo reemplazamos al reconstruir.

```bash
python -m pip install -r requirements-docs.txt
python scripts/build_docs.py
python scripts/check_links.py
```

Subimos tanto las fuentes como la carpeta `docs/` actualizada. Gracias a las rutas relativas podemos cambiar el nombre del repositorio sin reescribir los enlaces del sitio.

## Evidencias

Guardamos los originales en `evidencias/` y preparamos las copias destinadas al sitio dentro de `docs/assets/evidencias/`. Las enlazamos desde el contenido. Para videos grandes usamos un alojamiento accesible y registramos su URL, fecha y versión del robot. No marcamos como completa evidencia que todavía no existe.

## Licencias

Todavía debemos decidir la licencia de nuestro trabajo original. Aunque publicamos el proyecto en GitHub, no otorgamos por ello una licencia de reutilización. Three.js se distribuye con su aviso MIT en `docs/assets/vendor/LICENSE-three.txt`. Citamos las fuentes docentes como referencias.
