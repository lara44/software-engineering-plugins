# Contratos de las skills

Referencia de la skill `start`. Se lee antes de delegar a una skill o cuando hay duda de qué puede leer o escribir una pieza.

## Contratos de las skills

| Pieza | Lee | Escribe | No toca nunca | Devuelve al orquestador |
|-------|-----|---------|---------------|-------------------------|
| `drivers` | `sources/` (con `sources/questions.md`), `architecture/ddd/` (solo lectura; `domain/` con la `ddd` 0.1.0), `architecture/add/1-business-case/`, `architecture/add/2-requirements/` | `architecture/add/1-business-case/` y `architecture/add/2-requirements/` (archivo y diagramas de cada sección), `sources/questions.md` | `architecture/add/3-design-process/`, `architecture/add/5-documents/` | estado de cada sección y resumen de cierre (máx. 5 líneas) |
| `design` | `architecture/add/1-business-case/`, `architecture/add/2-requirements/`, `architecture/add/3-design-process/`, `sources/` (con `sources/questions.md`), `architecture/ddd/` (solo lectura; `domain/` con la `ddd` 0.1.0) | `architecture/add/status.md`, `architecture/add/3-design-process/` (rondas, iteraciones con su `analysis/`, `adr/`, y `views/` solo al cerrar una iteración), `sources/questions.md` | `architecture/add/1-business-case/`, `architecture/add/2-requirements/`, iteraciones cerradas y sus fotos, `architecture/add/5-documents/` | ronda, iteración, paso, drivers que avanzaron y resumen de cierre (máx. 5 líneas) |
| `analysis` | todo lo anterior | `architecture/add/4-analysis/`, `sources/questions.md` | los demás archivos del proceso | hallazgos y estado |
| `document` | `architecture/add/1-business-case/`, `architecture/add/2-requirements/`, iteraciones cerradas (decisiones vigentes) y `kanban.md`, `architecture/add/3-design-process/adr/`, `architecture/add/3-design-process/views/`, `architecture/add/4-analysis/validation.md` | `architecture/add/5-documents/Architecture-Document-*`, `architecture/add/5-documents/source/` (salvo `record.json`), "Último documento generado" de `status.md` | todo lo demás | versión y ruta del Word |
| `record` | `architecture/add/1-business-case/`, `architecture/add/2-requirements/`, `step-1.md` aprobados, iteraciones cerradas y sus fotos, `architecture/add/3-design-process/adr/`, `architecture/add/5-documents/source/document.json` | `architecture/add/5-documents/ADD-Design-Record-*`, `architecture/add/5-documents/source/record.json` y `record-cover.*` | todo lo demás | versión y ruta del Word |
| Skills de estilo (C4, AWS, modelo de datos) | la especificación que reciben | el `.drawio` y el PNG en la ruta que se les indica | todo lo demás | ruta del archivo y verificación visual |

El orquestador escribe solo `status.md` (sección, ronda, documento), el bloque de `CLAUDE.md`/`AGENTS.md` con aprobación, las copias y movimientos de fuentes aprobados y `sources/questions.md` al preparar reuniones o registrar respuestas.
