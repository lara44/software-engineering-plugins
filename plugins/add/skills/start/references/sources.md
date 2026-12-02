# Leer las fuentes

Referencia de la skill `start`. Se lee antes de la primera lectura de fuentes de cada sesión.


Las fuentes se convierten a texto **una sola vez**, no en cada sesión. Lo hace `extract_sources.py`, en la carpeta `scripts/` de la skill `start`, que escribe en `.source-text/` de la raíz del proyecto y nunca toca `sources/`.

1. **Antes de la primera lectura de fuentes de la sesión** (secciones 1 y 2, o cuando una respuesta necesita un dato de las fuentes), correr `python3 <carpeta de start>/scripts/extract_sources.py` desde la raíz del proyecto. Solo convierte las fuentes nuevas o cambiadas y dice cuáles tienen la columna "Temas" por completar.
2. **Leer `.source-text/index.md`.** Si hay temas `[pendiente]`, completarlos en el mismo turno: una frase con qué trae la fuente y de qué secciones habla (por ejemplo, "Formato de entrada de productos: campos de la recepción; secciones 1 y 2"). Para eso basta con leer el comienzo de cada texto nuevo, no el texto completo.
3. **Abrir solo lo que hace falta.** Con el índice se elige la fuente; dentro de ella se busca y se lee solo el rango necesario (Read con `offset` y `limit`). Un texto de más de 50 KB (la columna KB del índice) nunca se lee entero.
4. **Las fuentes que no tienen texto** (imágenes, diagramas, pdf escaneados) se abren en su original, solo cuando el índice dice que tratan el tema que se necesita. Los .drawio sí tienen texto: el script los convierte a una tabla de elementos (con el grupo que los contiene) y otra de relaciones por página; se lee ese texto, no el original (regla del plugin).
5. `.source-text/` es derivado: si se borra, se regenera. No se versiona. Si el proyecto usa git y `.gitignore` no la excluye, proponer agregarla una sola vez; el archivo es del proyecto, así que solo con aprobación.
6. Las fuentes de texto (md, txt, csv, json) no se copian: el índice apunta al original en `sources/`.
