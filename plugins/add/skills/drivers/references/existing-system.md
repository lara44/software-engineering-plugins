# Sistema existente (regla del plugin)

Referencia de la skill `drivers`. Se lee antes de la primera pregunta cuando el sistema ya existe (lo dicen las fuentes o el arquitecto).

Si el sistema ya existe (lo dicen las fuentes o el arquitecto), los drivers de la ronda son **los cambios**, no todo lo que el sistema ya hace (CK24 §4.3.3: en un sistema existente se diseña para lo nuevo sin redefinir lo que funciona). Antes del bloque 1 se hacen estas preguntas, con la propuesta que salga de las fuentes, máximo dos por turno:

1. **Qué cambia.** Funciones nuevas, cambios de las actuales o de su uso (más usuarios, más sedes, otra plataforma).
2. **Qué falla hoy.** Lo que los usuarios o la operación sufren: lentitud, caídas, errores, tareas manuales. Si hay mediciones de producción (tiempos, disponibilidad, incidentes), se piden: son la medida del escenario de calidad.
3. **Deuda técnica conocida.** Lo que el equipo sabe que está mal hecho y estorba el cambio. Va como preocupación (CRN) si afecta el diseño de esta ronda.

Lo que ya está definido para el sistema (en su documento de arquitectura o en el código) no se descarta: cada cosa se clasifica así, con su origen ("del documento de arquitectura vX, RNF-005"):

| Lo existente | Dónde va en `requirements.md` |
|--------------|-------------------------------|
| Restricciones vigentes (estilo, plataforma, lenguajes, proveedor de identidad, base de datos) | **Restricciones** (CON), como cualquier otra: siguen obligando en esta ronda |
| Restricciones que esta ronda cambia (por ejemplo, "sin integración con otros sistemas" cuando se integra un servicio de correo) | Restricciones, con la nueva redacción y "(reemplaza a <la anterior>, por <el cambio>)" |
| Atributos de calidad que un cambio de la ronda puede romper (la autorización por proyecto frente a usuarios nuevos; el tiempo de respuesta frente a un proceso nuevo) | **Escenarios de calidad** (QA), con el cambio que los pone en riesgo en el ambiente o el estímulo. Son drivers: el diseño tiene que conservarlos |
| Atributos de calidad y funciones que ningún cambio toca | "Lo que ya cumple el sistema": contexto, sin ID y fuera del tablero |
| Supuestos que siguen valiendo | Supuestos (AS), con su origen |
| Decisiones (ADR, estilo, tecnologías) | No van aquí: son ADR heredados de la iteración 1 (`design`) |

Ante la duda de si un cambio toca un atributo, se pregunta al arquitecto; no se descarta en silencio.

**Diagrama de contexto.** Muestra el sistema completo: los actores y sistemas externos que ya tiene y los que trae la ronda. Los nuevos llevan `"status": "new"` en el `spec.json` (marca y leyenda de `../../start/references/diagrams.md`); en la lista de actores, lo nuevo se dice ("en esta ronda, también…" o "nuevo en esta ronda").

El contexto de la sección 1 describe la operación actual con el sistema existente, y qué no se puede hacer con él. Si las fuentes traen diseños que aún no se construyen (vistas TO-BE, propuestas, variantes), no son requisitos ni describen el sistema actual: cada decisión que traen va a "Notas para el diseño" como candidata, con su fuente; si no está claro qué está en producción, se pregunta.
