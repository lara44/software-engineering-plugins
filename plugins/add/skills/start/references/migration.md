# Proyectos de versiones anteriores

Se lee cuando el proyecto tiene la estructura de una versión anterior del plugin.

## Detectar y avisar

**Cómo saber de qué versión es el proyecto:**

   - `decisions.md` o `diagrams/views.md` sin `iterations/`, `add/` ni `architecture/add/`: proyecto de la versión 1.x.
   - Si no, `drivers.md`, `iterations/`, `adr/`, `diagrams/`, `analysis/`, `validation.md` o `document/` en la raíz: proyecto de la versión 2.0.
   - Si no, una carpeta `add/` en la raíz, o `inputs/` o `questions.md` en la raíz: proyecto de la versión 2.1.
   - Si además ya existe `architecture/add/`: una reorganización que quedó a medias.



Mientras falte migrar, no se abre una iteración, no se cambia un archivo del proceso ni se genera un documento; sí se puede consultar. Toda migración se hace solo con aprobación y sigue `references/migration.md`.

**Versión 2.0 o 2.1 (o reorganización a medias).** Las iteraciones de esas versiones son del propio plugin: están cerradas y se conservan. La migración solo cambia archivos de lugar; no reabre iteraciones ni cambia decisiones, drivers ni documentos. Antes de cualquier otra cosa, avisar con este texto. Solo se adapta la versión y lo que se menciona del proyecto; la referencia al libro va siempre completa, con título, edición y autores, porque es la razón del cambio:

> Este proyecto tiene la estructura de la versión <2.0 | 2.1> del plugin. La versión 2.2 separa lo que el proyecto recibe de lo que produce: las fuentes y las preguntas van en `sources/`, y la arquitectura en `architecture/add/`, en el mismo orden de los casos de estudio de *Designing Software Architectures: A Practical Approach* (2.ª ed.), de Humberto Cervantes y Rick Kazman: 1. Caso de negocio, 2. Requisitos del sistema y 3. Proceso de diseño, más 4. Análisis y 5. Documentos. Para seguir hay que reorganizarlo. No cambia ningún contenido: las iteraciones cerradas, los ADR y los documentos quedan iguales, solo cambian de lugar.

Debajo, la tabla "archivo actual → archivo nuevo" con lo que hay en este proyecto (`references/migration.md`, "Desde la 2.0 o la 2.1"), y la pregunta: "¿Lo reorganizo?". Si quedó a medias, decir qué falta y retomarla desde ahí.

**Versión 1.x o nombres en español.** El diseño se hizo sin ADD: se archiva como insumo y el proceso empieza desde la iteración 1; sus decisiones se vuelven a tomar en las iteraciones, nunca se convierten en iteraciones inventadas ni se dan por tomadas (`references/migration.md`, "Desde la versión 1.x"). El resultado queda directamente en la estructura de la 2.2.

Mientras falte migrar, el bloque de estado muestra las secciones según los archivos que hay, con la línea `· falta reorganizar el proyecto` en la sección en curso. En un proyecto 1.x, la sección 4 se muestra pendiente aunque exista `validation.md`, porque valida el diseño anterior.


Referencia de `start`. Se lee solo cuando el proyecto tiene la estructura de la versión 2.0 o 2.1, archivos de la versión 1.x o nombres en español.

## Desde la 2.0 o la 2.1

La versión 2.2 separa lo que el proyecto recibe de lo que produce: las fuentes y las preguntas van en `sources/`, y la arquitectura en `architecture/add/`, con una carpeta por sección en el orden de los casos de estudio de *Designing Software Architectures: A Practical Approach* (2.ª ed.), de Humberto Cervantes y Rick Kazman (Addison-Wesley, 2024). El proceso no cambia.

**Alcance:** solo se mueven los archivos y carpetas que creó el plugin, por su nombre exacto. En la 2.0: `drivers.md`, `iterations/`, `adr/`, `diagrams/`, `analysis/`, `validation.md` y `document/`. En la 2.1: `add/`. En las dos: `inputs/` y `questions.md`. Si el proyecto tiene una carpeta con alguno de esos nombres que no creó el plugin (por ejemplo, un `diagrams/` con diagramas del código), se pregunta antes de incluirla. Nada más del proyecto se toca.

**Regla:** las iteraciones de esas versiones son del propio plugin. Esta migración **solo cambia archivos de lugar**: no reabre iteraciones, no rehace decisiones, no renumera ADR ni cambia drivers, versiones o documentos. Dentro de los archivos solo cambian las rutas que apuntan a otros archivos.

### Mapa desde la 2.0

| Versión 2.0 | Versión 2.2 |
|---|---|
| `inputs/` | `sources/` |
| `questions.md` | `sources/questions.md` |
| `drivers.md`, sección 1 (encabezado, "Insumos:", 1.1 a 1.3) | `architecture/add/1-business-case/business-case.md` |
| `drivers.md`, sección 2 (2.1 a 2.5 y "Notas para el diseño") | `architecture/add/2-requirements/requirements.md` |
| `drivers.md`, "Cambios después de la aprobación" | Cada fila al archivo de su sección (columna "Sección"); la columna se quita |
| `diagrams/c4-context.drawio` y su PNG | `architecture/add/1-business-case/diagrams/` y `diagrams/images/` |
| `diagrams/use-cases.drawio` y su PNG | `architecture/add/2-requirements/diagrams/` y `diagrams/images/` |
| Demás `.drawio` de `diagrams/`, sus PNG y `development-view.md` | `architecture/add/3-design-process/views/` y `views/images/` |
| `iterations/status.md` | `architecture/add/status.md` |
| `iterations/round-R/` (con `step-1.md`, `kanban.md` e `it-N/`) | `architecture/add/3-design-process/round-R/` |
| `adr/` | `architecture/add/3-design-process/adr/` |
| `analysis/<archivo>` | Si un `it-N.md` lo cita como su recorrido del paso 7: `architecture/add/3-design-process/round-R/it-N/analysis/<archivo>`. Todo lo demás es una fuente: `sources/<archivo>` |
| `validation.md` | `architecture/add/4-analysis/validation.md` |
| `document/` (con `source/` y `previous-versions/`) | `architecture/add/5-documents/` |
| `CLAUDE.md`, `AGENTS.md`, `domain/` | Se quedan donde están |

Al partir `drivers.md`, cada archivo lleva su propia línea `Estado:` con el estado y la fecha que tenía su sección. El texto de las secciones se copia tal cual.

### Mapa desde la 2.1

| Versión 2.1 | Versión 2.2 |
|---|---|
| `inputs/` | `sources/` |
| `questions.md` | `sources/questions.md` |
| `add/` (todo su contenido, sin cambios internos) | `architecture/add/` |
| `CLAUDE.md`, `AGENTS.md`, `domain/` | Se quedan donde están |

### Pasos

Proponer todo en una sola respuesta, con la tabla del mapa reducida a lo que hay en este proyecto, y hacerlo solo con aprobación:

1. **Respaldo.** Si el proyecto usa git, pedir al arquitecto que haga commit (el plugin nunca lo hace) y que no queden cambios sin confirmar antes de empezar y mover con `git mv` para conservar el historial. Si no usa git, pedir al arquitecto que haga una copia de la carpeta y esperar su confirmación.
2. **Mover** según el mapa (y, desde la 2.0, partir `drivers.md` en los dos archivos). Al terminar, borrar `drivers.md` y las carpetas que quedaron vacías.
3. **Actualizar las rutas** dentro de los archivos movidos:
   - Enlaces e imágenes de los `.md`. Las rutas relativas dentro de `architecture/add/` no cambian al mover `add/` completo. Desde la 2.0: el contexto en la iteración 1 pasa a `../../../1-business-case/diagrams/images/c4-context.png`, un enlace a su recorrido pasa a la carpeta `analysis/` de la propia iteración, y un enlace a algo que pasó a `sources/` apunta allí.
   - Las rutas de imágenes de `architecture/add/5-documents/source/document.json` y `record.json`.
   - Las menciones de `inputs/` y `questions.md` en los archivos del proceso (por ejemplo, la línea "Insumos:" de `business-case.md`).
   - El bloque de `CLAUDE.md`/`AGENTS.md` ("Al empezar: instrucciones del proyecto" en SKILL.md).

   Cambiar una ruta dentro de una iteración cerrada es una corrección de forma: no la reabre.
4. **Verificar** con `python3 <carpeta-de-esta-skill>/scripts/check_paths.py <proyecto>`: comprueba que cada enlace e imagen de los `.md` de `architecture/add/` y de los JSON de `architecture/add/5-documents/source/` apunta a un archivo que existe, y que no queda nada de la 2.0 ni de la 2.1 en la raíz. Mostrar su resultado en una línea ("42 rutas revisadas, todas existen"), o la lista de lo que falla, y corregirlo antes de seguir. Si no hay Python, hacer la misma revisión leyendo los archivos.
5. **Dejar constancia.** En `architecture/add/status.md`, la línea `Estructura: 2.2 (reorganizada el AAAA-MM-DD)`. En el control del documento, la próxima versión que se genere lleva la fila "Reorganización de los archivos: fuentes en sources/ y arquitectura por secciones del libro (plugin 2.2); sin cambios de contenido". Los Word ya generados no se regeneran ni cambian de nombre.

**Si se interrumpe.** Una carpeta `architecture/add/` junto a archivos de la 2.0 o la 2.1 en la raíz es una reorganización a medias. Al retomar, decir qué ya está en su lugar y qué falta, y seguir desde ahí con el mismo mapa; nunca mover dos veces ni sobrescribir un archivo que ya está en su destino. Si un archivo existe en los dos lugares con contenido distinto, no elegir: mostrar la diferencia y preguntar.

**Plugin `ddd`.** Si el proyecto tiene `domain/` del plugin `ddd` en su estructura anterior (`domain/event-storming.md` sin `domain/ddd/`), no se toca aquí: lo reorganiza `ddd` al retomarlo. Mientras tanto, `add` lo lee donde esté.

## Desde la versión 1.x

El resultado de esta migración queda directamente en la estructura de la 2.2: el diagrama de contexto en `architecture/add/1-business-case/diagrams/`, los requisitos repartidos en `architecture/add/1-business-case/business-case.md` y `architecture/add/2-requirements/requirements.md`, los ADR en `architecture/add/3-design-process/adr/` y los documentos en `architecture/add/5-documents/`.

Un proyecto de la versión 1.x tiene `decisions.md` o `diagrams/views.md` y no tiene `iterations/`.

**Regla:** el proceso ADD empieza siempre desde la iteración 1. El diseño anterior se hizo sin ADD y sirve como **insumo**, no como decisiones tomadas: cada decisión se vuelve a tomar en su iteración, con el arquitecto. Una decisión anterior se puede proponer como alternativa solo si atiende un driver vigente de la iteración; si depende de algo que está en "Fuera de alcance" o de un supuesto que se quitó, no se propone. Al proponerla se dice que viene del diseño anterior, y el arquitecto elige entre al menos dos alternativas. Tampoco se copian iteraciones de registros hechos fuera del plugin (un Word, un PDF): si existen, son insumos como cualquier otro documento. La única continuidad que el plugin respeta son sus propias iteraciones: un proyecto que ya tiene iteraciones del plugin (`iterations/` en la 2.0, `add/3-design-process/` en la 2.1, `architecture/add/3-design-process/` en la 2.2) no se migra desde la 1.x: sigue con iteraciones o rondas nuevas, y si es de la 2.0 o la 2.1 solo se reorganiza ("Desde la 2.0 o la 2.1").

Mientras no haya iteraciones cerradas con el plugin, no hay nada cerrado que proteger: empezar desde la iteración 1 no borra historia del proceso, y lo anterior sigue en git y en los documentos ya entregados.

Proponer estos pasos en una sola respuesta y hacerlos solo con aprobación (con `git mv` si el proyecto usa git):

1. **Archivar el diseño anterior como insumo.** `decisions.md`, `diagrams/views.md`, `validation.md` y las vistas de `diagrams/` (con sus PNG) se mueven a `sources/previous-design/`. El diagrama de contexto no se archiva: va a `architecture/add/1-business-case/diagrams/`, porque es parte de la sección 1. Si hay un registro de iteraciones hecho fuera del plugin, también va a `sources/previous-design/`.
2. **Convertir `drivers.md`** al formato vigente cargando `drivers`, repartido en `architecture/add/1-business-case/business-case.md` y `architecture/add/2-requirements/requirements.md` (secciones 1 y 2 con una línea de estado cada una, preocupaciones CRN, caso de uso asociado en cada escenario). La conversión se escribe directamente en esos archivos (nunca en una copia temporal) y se resume en la respuesta; las secciones quedan en `borrador` y lo nuevo marcado `[Propuesta]` hasta que el arquitecto lo apruebe. Es el momento de revisar si algo de los requisitos depende de lo que está "Fuera de alcance" o de un supuesto que no es driver (actores, casos de uso o supuestos que solo existen para ello) y proponer quitarlo; lo que se quite se registra en "Cambios después de la aprobación".
3. **No crear ADR desde los anteriores.** `architecture/add/3-design-process/adr/` empieza vacía; los ADR nacen en las iteraciones, numerados desde ADR-001. Las decisiones anteriores no entran en bloque como alternativas: el diseño anterior es un insumo para consultar, y cada una se propone solo con la regla de arriba.
4. **Ronda 1 de un sistema nuevo** (si el software no se ha construido): el paso 1 toma los drivers y el tablero empieza con todos en "No abordado". Solo si hay software construido que se modifica es un sistema existente (CK24 §4.3.3); aun así, el diseño anterior en documentos sigue siendo insumo.
5. **La validación** se hace de nuevo en la sección 4, sobre el diseño nuevo.
6. **Actualizar el bloque** de `CLAUDE.md`/`AGENTS.md` ("Al empezar: instrucciones del proyecto" en SKILL.md).
7. **Numerar los documentos** a partir del siguiente número mayor libre, si `document/` ya tiene versiones (ver abajo).

**Artefactos del diseño anterior que tienen su propio lugar** (código, contratos de API, una demo): no se mueven ni se copian. Se registran en la línea "Insumos" de `business-case.md` y en el bloque de `CLAUDE.md`/`AGENTS.md` como insumo del diseño anterior: no cuentan como decisiones tomadas y se revisan en las iteraciones con la misma regla de alternativas.

**Documentos ya generados.** Los Word y PDF del diseño anterior pasan a `architecture/add/5-documents/previous-versions/` sin cambios de contenido. Para que las versiones nuevas no choquen con ellas, la ronda 1 toma como número mayor el siguiente libre (si la última fue 2.4, la ronda 1 se numera 3: 3.0, 3.1…), y cada ronda nueva suma uno. Se anota en `architecture/add/status.md` con la línea "Número mayor de la ronda 1: 3". El control del documento conserva las filas anteriores y la primera fila nueva dice "Migración a ADD 3.0: el diseño se rehace por iteraciones".

`diagrams/drafts/` se revisa con el arquitecto (lo que sirva va a `sources/previous-design/`, el resto se descarta con su aprobación).

### Nombres en español

Los nombres de carpetas y archivos del proceso van en inglés; su contenido sigue en el idioma del proyecto. Si el proyecto usa nombres en español de versiones anteriores, renombrarlos es parte de la migración y se propone antes de los demás pasos, con la aprobación del arquitecto y con `git mv` si el proyecto usa git:

| Anterior | Actual |
|---|---|
| `insumos/`, `analisis/` | `sources/` (las dos) |
| `diagramas/` | `diagrams/` (sus PNG en `diagrams/images/`) |
| `diagramas/borradores/`, `diagrams/drafts/` | Se revisa con el arquitecto (punto 3) |
| `documento/` | `document/` |
| `documento/png/` (imágenes del generador anterior) | No se migra: los Word ya traen sus imágenes. Se propone borrarla, con aprobación del arquitecto (queda en el historial de git) |
| `documento/fuentes/` y los JSON y PNG de portada sueltos en `documento/` | `document/source/` |
| `Documento-Arquitectura-v<versión>.docx` y su PDF | `document/previous-versions/v<versión>/Architecture-Document-v<versión>.docx` y su PDF (con el nombre nuevo) |
| `decisiones.md`, `validacion.md`, `preguntas.md` | `decisions.md`, `validation.md`, `sources/questions.md` |
| `vistas.md`, `vista-desarrollo.md` | `views.md`, `development-view.md` |
| `c4-contexto`, `c4-contenedores`, `c4-componentes` | `c4-context`, `c4-containers`, `c4-components` |
| `estilo-arquitectonico`, `modelo-datos`, `despliegue-<nube>` | `architectural-style`, `data-model`, `deployment-<cloud>` |
| `recorrido-<caso>` | `walkthrough-<case>` |
| `documento.json`, `portada.json`, `portada.png` | `document.json`, `cover.json`, `cover.png` |

- Después de renombrar, actualizar las rutas que los nombran: enlaces entre archivos del proceso, `CLAUDE.md`/`AGENTS.md` y las rutas de imágenes de `document.json` (sus claves internas no cambian).
- Los Word ya generados se renombran con su misma versión; su contenido no cambia.
- Los nombres de la columna "Actual" son los de la versión 1.x en inglés. Después de renombrar, los pasos de "Desde la versión 1.x" los llevan a su lugar en `architecture/add/` (por ejemplo, `document/` pasa a `architecture/add/5-documents/`).
