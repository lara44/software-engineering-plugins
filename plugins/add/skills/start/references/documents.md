# Generar los documentos

Referencia de la skill `start`. Se lee cuando el arquitecto pide los documentos o se le pregunta si se generan.

## Generar los documentos

Los dos documentos se generan siempre juntos y con la misma versión (regla del plugin), también cuando el arquitecto pide uno solo: primero `document` (calcula la versión, el control del documento y archiva las versiones anteriores) y después `record`, que los toma de él. Nunca queda un documento sin su registro.

- `Architecture-Document-vX.docx`: el diseño vigente (caso de negocio, requisitos, vistas de `architecture/add/3-design-process/views/`, ADR vigentes) y una sección de pendientes tomada del tablero.
- `ADD-Design-Record-vX.docx`: las secciones 1 y 2, el paso 1 y todas las iteraciones cerradas con sus fotos (por rondas, si hay más de una).

**Cuándo:**
- Al aprobar el cierre de una iteración, preguntar siempre, en el bloque "Necesito que decidas": "¿Genero los documentos v<versión>?". Si algo del diseño pide esperar, decirlo ahí con la recomendación; nunca omitir la pregunta.
- Cuando el arquitecto lo pida, en cualquier momento. Si hay una iteración abierta, decirlo: el documento sale con las iteraciones cerradas y las vistas de `architecture/add/3-design-process/views/`, que no incluyen el trabajo en curso.

**Versión:** `<ronda>.<última iteración cerrada>` (1.5 = ronda 1, iteración 5). En un proyecto migrado que ya tenía documentos, el número mayor parte del siguiente libre ("Número mayor de la ronda 1" en `status.md`; ver `references/migration.md`). Antes de cerrar la primera iteración de la ronda, la versión es `<ronda>.0` (1.0 = secciones 1 y 2, sin diseño todavía). Si esa versión ya existe y desde entonces hubo correcciones sin iteración nueva, se agrega un tercer número (1.5.1, 1.5.2). Los documentos anteriores nunca se sobrescriben.

**Control del documento:** cada versión agrega una fila. El comentario sale del objetivo de la iteración ("Iteración 5: integración con el sistema de pagos") o de la corrección hecha; desde la ronda 2, la primera versión de la ronda nombra lo que la abrió ("Ronda 2: ajustes tras la reunión con el cliente del 2026-11-15").

Al generar, actualizar "Último documento generado" en `status.md`. En la raíz de `architecture/add/5-documents/` queda solo la versión actual; las anteriores se mueven a `architecture/add/5-documents/previous-versions/v<X>/` antes de generar (lo hace `document`), nunca se borran.
