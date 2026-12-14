# Cómo funciona el plugin `add`

Esta guía explica qué hace el plugin en cada momento del proceso, en qué se apoya del libro, qué decides tú y qué queda escrito. El método en detalle (con la selección de conceptos, la hoja de ruta y las estructuras) está en [add-method.md](add-method.md).

El plugin aplica ADD 3.0 según Cervantes y Kazman (2024), *Designing Software Architectures: A Practical Approach* (2.ª ed.). Las referencias "Sec. x.y" remiten a ese libro. Lo que no viene del libro se marca como **regla del plugin**.

---

## Antes de empezar

### Cómo trabaja contigo

- **El plugin propone y tú decides.** Cada propuesta llega con su razón; nada queda aprobado sin un "apruebo" claro tuyo. "Sigamos" o el silencio no aprueban.
- **Todas las respuestas tienen la misma forma.** Estado, una línea en negrita con lo principal ("Paso 3 · Propuesta:", "Paso 4 · Recomiendo:", "Encontré:", "Listo:"), el detalle en una tabla, lo que queda para después y, al final, lo que se espera de ti: el bloque "Necesito que decidas" o "Si te parece, sigo…". Basta con mirar la línea en negrita y el final. Los ejemplos de cada tipo están en `skills/start/references/responses.md`.
- **Siempre sabes dónde vas.** Cada respuesta empieza con una línea de estado, por ejemplo `ADD 3.0 · Iteración 2 de 6 · Paso 4 de 7: elegir conceptos de diseño`. El bloque completo, con las cinco secciones y los siete pasos, aparece al retomar, al abrir o cerrar una iteración y al aprobar una sección.
  ```
  ADD 3.0 · Proceso de diseño
    [✔] 1. Caso de negocio
    [✔] 2. Requisitos del sistema
    [>] 3. Proceso de diseño · iteración 2 · en curso
          [✔] Paso 2: Objetivo de la iteración
          [>] Paso 3: Elegir elementos
          …
    [ ] 4. Análisis
    [ ] 5. Documentos
  ```
- **Lo que te toca decidir va al final,** en un bloque "Necesito que decidas", con la opción recomendada primero.
- **Lo que solo sabe el cliente no se inventa:** se registra como pregunta en `sources/questions.md` y se sigue con un supuesto marcado.

### Tu proyecto

El plugin separa lo que el proyecto **recibe** de lo que **produce** (regla del plugin):

```
mi-proyecto/
├── sources/                 ← tus fuentes (actas, RFP, entrevistas, formatos) y questions.md
├── .source-text/            ← el texto de tus fuentes, convertido una sola vez, con un índice
├── domain/                  ← modelo de dominio de otro plugin, como ddd (solo se lee)
└── architecture/
    └── add/
        ├── status.md
        ├── 1-business-case/
        ├── 2-requirements/
        ├── 3-design-process/
        ├── 4-analysis/
        └── 5-documents/
```

Las carpetas de `architecture/add/` siguen el orden de los casos de estudio del libro: primero el caso de negocio, luego los requisitos del sistema y después el proceso de diseño.

### Al abrir el plugin

Escribe "¿En qué vamos con la arquitectura?" o usa `/add:start`.

- **Herramientas:** revisa si tienes Python, Node.js, draw.io y lo que usan los documentos Word. Solo te avisa si falta algo, con lo que deja de funcionar.
- **Carpeta nueva:** no revisa nada. Empieza por la sección 1, y tus fuentes van en `sources/`.
- **Carpeta con archivos:** antes de cualquier otra cosa, revisa qué documentos sirven como fuente y te muestra una tabla con el archivo, qué aporta y si propone copiarlo o moverlo a `sources/`. Por defecto copia, para no dañar lo que el equipo ya usa. Nunca propone carpetas ajenas, código ni configuraciones, y no hace nada sin tu aprobación, archivo por archivo.
- **Proyecto de una versión anterior del plugin:** te avisa y te propone reorganizarlo. Solo cambian archivos de lugar; no se reabren iteraciones ni cambia ningún contenido.
- **Proyecto en curso:** te muestra en qué sección y paso vas, el avance del tablero, las preguntas abiertas y lo que sigue.

---

## Sección 1 · Caso de negocio

**Qué dice el libro.** Sus casos de estudio empiezan con el caso de negocio: la organización, el problema y lo que se busca, antes de cualquier requisito. Cómo se obtuvo esa información queda fuera del método.

**Qué hace el plugin.** Convierte tus fuentes a texto una sola vez (en `.source-text/`, con un índice de qué trae cada una; si cambias o agregas una, solo convierte esa), lee lo que necesita y llena lo que puede. Luego te entrevista solo por lo que falta, en rondas de una o dos preguntas, cada una con una propuesta para aceptar o ajustar. Arma:
- el contexto, de uno a tres párrafos;
- hasta tres objetivos, cada uno con cómo se sabría que se logró;
- los actores y sistemas externos;
- el diagrama de contexto, que dibuja con la skill `c4` y verifica visualmente.

Si hay un documento que fija el alcance (una propuesta, un anteproyecto, un contrato), lo toma como referencia y te dice cuando algo se aparta de él.

**Qué decides tú.** Las propuestas de la entrevista y la aprobación de la sección.

**Qué queda escrito.** `architecture/add/1-business-case/business-case.md`, con su estado, y el diagrama de contexto en `1-business-case/diagrams/`.

---

## Sección 2 · Requisitos del sistema

**Qué dice el libro.** Los requisitos son la base de los drivers: casos de uso, escenarios de atributos de calidad, restricciones y preocupaciones arquitectónicas (Sec. 4.2.1). Los casos de estudio los presentan ya recopilados, como un resumen de los más relevantes.

**Qué hace el plugin.** Continúa la entrevista, en este orden:
1. **Casos de uso:** de 5 a 10, nombrados con verbo + objeto y descritos en una línea. Dibuja el diagrama de casos de uso.
2. **Restricciones:** decisiones ya tomadas que el diseño no puede negociar (cliente, normativa, plataforma, presupuesto, plazos, equipo).
3. **Preocupaciones:** lo que el diseño debe atender aunque el cliente no lo pida, como establecer una estructura general o aprovechar lo que el equipo ya sabe.
4. **Supuestos:** lo que se cree cierto sin estar confirmado, cada uno con su impacto si resulta falso. Un supuesto condiciona las decisiones, pero no las dirige (regla del plugin).
5. **Escenarios de calidad con árbol de utilidad** (ATAM): atributo → refinamiento → escenario, los tres niveles obligatorios. Cada escenario lleva su caso de uso asociado y una doble prioridad: importancia para el negocio y dificultad técnica.

**Qué decides tú.** Cada bloque, la prioridad de cada escenario y la aprobación de la sección.

**Qué queda escrito.** `architecture/add/2-requirements/requirements.md`, con su estado, y el diagrama de casos de uso en `2-requirements/diagrams/`.

---

## Sección 3 · Proceso de diseño

El diseño se hace en **rondas**, y cada ronda tiene un **paso 1** y varias **iteraciones** con los pasos 2 a 7 (Sec. 4.2). Mientras haya una sola ronda, el plugin no la menciona.

### Paso 1 · Revisar las entradas

**Qué dice el libro (Sec. 4.2.1, 4.3 y 4.8.2).** Antes de una ronda se confirma que los drivers existen y son correctos: el propósito del diseño, la funcionalidad primaria, los escenarios de calidad, las restricciones y las preocupaciones. Si no es la primera ronda, o si el sistema ya existe, la arquitectura existente es una entrada más. Según el tipo de sistema se planea una hoja de ruta de iteraciones. Todas las entradas pasan al tablero en "No abordado", cada una con su prioridad visible, y se define qué significa que un driver quede "completamente abordado".

**Qué hace el plugin.** Te propone:
- el propósito del diseño y el tipo de sistema;
- cuáles casos de uso son primarios, cada uno con su razón;
- qué escenarios entran como drivers;
- la **prioridad de cada driver** (alta, media o baja), sin dejar ninguno en blanco (regla del plugin);
- el criterio de "completamente abordado";
- la hoja de ruta: qué iteraciones se esperan, con su objetivo y sus drivers.

Desde la segunda ronda, además, dice qué abrió la ronda, qué drivers cambiaron y cuáles quedaron sin completar en la anterior.

**Qué decides tú.** Todo lo anterior, en una aprobación.

**Qué queda escrito.** `3-design-process/round-R/step-1.md` y el tablero `round-R/kanban.md`.

### Paso 2 · Objetivo de la iteración

**Qué dice el libro (Sec. 4.2.2).** Cada iteración ataca un objetivo: un driver importante, un grupo de drivers similares o un grupo de drivers relacionados. No debe ser trivial ni demasiado grande. A veces, al inicio de un sistema nuevo, se elige primero el elemento y después los drivers.

**Qué hace el plugin.** Propone el objetivo según la hoja de ruta y el tablero, con sus drivers agrupados por tipo. Te advierte si el objetivo es demasiado grande o demasiado pequeño.

**Qué decides tú.** El objetivo y sus drivers.

**Qué queda escrito.** Se abre `round-R/it-N/it-N.md` con el objetivo, y los drivers pasan a "Parcialmente abordado".

Los pasos 2 y 3 llegan juntos en una sola respuesta corta, sin preguntas formales: si estás de acuerdo, basta con decir "sigue". El objetivo y los drivers son los de la hoja de ruta, más los que el tablero que aprobaste al cerrar la iteración anterior le asignó (y te dice de dónde vienen); si el plugin cree que debería entrar otro driver, te lo pregunta aparte, nunca lo agrega por su cuenta. El paso 3 dice qué elementos se refinan y de qué tipo es el refinamiento, sin adelantar en qué partes quedarán.

### Paso 3 · Elegir los elementos a refinar

**Qué dice el libro (Sec. 4.2.3).** Se elige qué refinar: descomponer un elemento, combinar varios o mejorar uno existente. En un sistema nuevo se parte del sistema completo y su contexto; en uno existente, primero hay que conocer cómo está construido.

**Qué hace el plugin.** En la iteración 1 propone el sistema completo, a partir del diagrama de contexto. En las demás, los elementos que los drivers obligan a refinar.

**Qué decides tú.** Los elementos y el tipo de refinamiento.

**Qué queda escrito.** El apartado de elementos en `it-N.md`.

### Paso 4 · Elegir los conceptos de diseño

**Qué dice el libro (Sec. 4.4).** Se identifican alternativas (arquitecturas de referencia, patrones, tácticas, patrones de despliegue, componentes externos), se filtran por las restricciones y por compatibilidad con lo ya decidido, y se elige una. Si la comparación no basta, se usa un análisis costo-beneficio o una matriz DOFA; si hay incertidumbre tecnológica, un prototipo desechable.

**Qué hace el plugin.**
- Descarta primero lo que viola una restricción o choca con una decisión vigente, y dice por qué.
- Te muestra 2 o 3 alternativas en una tabla contra los drivers, con ventajas y desventajas, y te recomienda una.
- Si la decisión es costosa o las alternativas quedan parejas, te ofrece un análisis costo-beneficio o una matriz DOFA.
- Si una tecnología genera dudas, te hace las cinco preguntas del prototipo desechable.
- Las decisiones de la organización (proveedor de nube, tecnología que domina el equipo) te las pregunta, no las deduce.

**Qué decides tú.** La alternativa, y si se hace el análisis o el prototipo.

**Qué queda escrito.** Una fila en la tabla "Decisiones de diseño y ubicación" de `it-N.md` y, si hubo alternativas reales, un ADR en `3-design-process/adr/`, con quién decidió y la evidencia (Nygard, 2011).

### Paso 5 · Instanciar, asignar responsabilidades y definir interfaces

**Qué dice el libro (Sec. 4.5 y 4.6).** El concepto elegido se adapta al problema: se crean los elementos, se les asignan responsabilidades acotadas, se definen sus relaciones (síncronas o asíncronas, por red o locales) y se identifican las interfaces. Las externas salen del diagrama de contexto; las internas, de modelar el intercambio con diagramas de secuencia. El detalle crece con las iteraciones.

**Qué hace el plugin.** Propone los elementos, sus responsabilidades y sus relaciones. Si aparece una preocupación nueva, la agrega al tablero como driver.

**Qué decides tú.** Los ajustes a lo propuesto.

**Qué queda escrito.** La tabla de instanciación en `it-N.md`.

### Paso 6 · Bocetar vistas y registrar las decisiones

**Qué dice el libro (Sec. 4.7).** Se bocetan las vistas, sin documentación formal, anotando las responsabilidades al crear cada elemento, y se registran las decisiones con su justificación, supuestos y alternativas descartadas, en el momento de decidir.

**Qué hace el plugin.**
- Dice qué vistas cambian (contenedores, componentes, modelo de datos o despliegue) y solo dibuja esas, con sus skills de estilo: `c4`, `data` y `aws`.
- Trabaja sobre una copia en la carpeta de la iteración y verifica cada vista visualmente antes de mostrártela (regla del plugin).
- Para los casos de uso primarios, dibuja el diagrama de secuencia y lista las interfaces que salen de él.

**Qué decides tú.** Los ajustes a los diagramas.

**Qué queda escrito.** Las vistas en `it-N/diagrams/`, y en `it-N.md` las tablas de responsabilidades, relaciones e interfaces.

### Paso 7 · Analizar el diseño y revisar el objetivo

**Qué dice el libro (Sec. 4.2.7 y 4.8).** Se verifica que el diseño cumple el objetivo de la iteración, idealmente con un revisor distinto al autor. Cada driver que cumple la definición de "abordado" pasa a "Completamente abordado"; los demás siguen en "Parcialmente abordado". Lo pendiente que no es un driver (prototipos, hallazgos de revisión) va al backlog.

**Qué hace el plugin.**
- Mueve el tablero con el criterio del paso 1, con una frase por driver.
- Si la iteración cambió el modelo de datos, sigue un caso real del dominio paso a paso para comprobar que el modelo lo soporta.
- Te ofrece una revisión independiente, por una persona o por un agente que no participó.
- Actualiza el backlog del tablero.
- Propone los riesgos nuevos, cada uno con su fuente, probabilidad, impacto y respuesta (regla del plugin, 2.20.0).
- Escribe todo lo que propone para aprobar (riesgos, filas del backlog, líneas de los ADR y los ajustes que le pidas) en un **borrador** en `it-N/drafts/` antes de mostrártelo. Si la sesión se corta, sigue desde ahí. Pedir «sin aplicar» no impide guardar el borrador: solo que toque el diseño.

**Qué decides tú.** Si se hace la revisión independiente, la aprobación del borrador y la aprobación del cierre.

**Qué queda escrito.** `kanban.md`, con su línea de avance; `3-design-process/risks.md`, la lista de riesgos de todo el diseño; y el recorrido en `it-N/analysis/`.

### Cerrar la iteración

Son dos aprobaciones, en dos respuestas (regla del plugin, 2.20.0):
1. **«Apruebo el borrador».** Aplica todo y borra el borrador en la misma respuesta, con una línea de confirmación. No cierra la iteración.
2. **«Apruebo el cierre».** Cubre las decisiones, los diagramas y el tablero, con un resumen de máximo cinco líneas. No se pide mientras quede un borrador. Al aprobar:
- las vistas pasan de la carpeta de la iteración a `3-design-process/views/`, que siempre muestra la última iteración cerrada;
- los ADR nuevos quedan aprobados;
- la iteración queda cerrada y **no se reabre** (regla del plugin).

Después, el plugin te pregunta si genera los documentos y qué sigue: la próxima iteración o terminar la ronda.

### Terminar la ronda

**Qué dice el libro (Sec. 4.8.2 y 4.2.8).** Idealmente, la ronda termina cuando la mayoría de los drivers, o al menos los de mayor prioridad, están completamente abordados. La decisión se guía por el riesgo que queda.

**Qué hace el plugin.** Te muestra el avance tal como está en el tablero:
```
Drivers completos: 14 de 20 · de prioridad alta: 9 de 12
```
y te recomienda si seguir o terminar, con su razón.

**Qué decides tú.** Cuándo termina la ronda.

**Qué queda escrito.** "Diseño de la ronda R: terminado" en `status.md`. Los drivers sin completar quedan en el tablero para la ronda siguiente.

### Cambios después de aprobar

| Qué cambia | Cómo se trata |
|---|---|
| Algo que no altera ninguna decisión (redacción, nombre, presentación de un diagrama) | Corrección: se anota en el control del documento |
| Una decisión de una iteración cerrada, con la ronda abierta | Una iteración nueva para revisarla; la vieja no se toca |
| Información nueva después de terminar la ronda (visita, revisión, cambio de requisitos) | Una ronda nueva: se actualizan las secciones 1 y 2 si hace falta, y su paso 1 toma la arquitectura existente como entrada (Sec. 4.2.1) |
| Un ADR que se reemplaza | Cambia de estado ("Reemplazado por ADR-0xx"), no de contenido (Nygard, 2011) |

---

## Sección 4 · Análisis

Revisión del diseño completo, al terminar la ronda. Está **en construcción**: cuando esté lista, la conducirá un agente propio y dejará su resultado en `architecture/add/4-analysis/validation.md`.

---

## Sección 5 · Documentos

El plugin genera dos documentos en Word, juntos y con la misma versión (regla del plugin):

| Documento | Qué tiene |
|---|---|
| `Architecture-Document-vX.docx` | El diseño vigente: caso de negocio, requisitos, decisiones con la lista de ADR, vistas, herramientas y tecnologías con su fuente, riesgos y pendientes |
| `ADD-Design-Record-vX.docx` | Cómo se llegó al diseño: las secciones 1 y 2, el paso 1, cada iteración cerrada con sus pasos y sus bocetos, hasta su paso 7, como el caso del libro. Los ADR no van: están en la carpeta `adr/` y el documento de arquitectura tiene su lista |

- **Versión:** ronda.iteración (1.5 = ronda 1, iteración 5). Una corrección sin iteración nueva agrega un tercer número (1.5.1).
- **Cuándo:** el plugin te lo pregunta al cerrar cada iteración, o los generas cuando quieras. Solo entran las iteraciones cerradas.
- **Dónde:** `architecture/add/5-documents/`; las versiones anteriores pasan a `previous-versions/`.

---

## Resumen de aprobaciones

| Momento | Qué apruebas |
|---|---|
| Fin de la sección 1 | Caso de negocio y diagrama de contexto |
| Fin de la sección 2 | Requisitos del sistema |
| Paso 1 de cada ronda | Drivers con su prioridad, criterio de abordado, hoja de ruta y tablero |
| Borrador del cierre de cada iteración | Riesgos, filas del backlog y líneas de los ADR (no cierra) |
| Cierre de cada iteración | Decisiones, diagramas y tablero |
| Fin de la ronda | Tú decides cuándo termina |
| Fin de la sección 4 | El análisis del diseño |

En los pasos 2 a 6 no hay aprobaciones: decides el objetivo, los elementos, la alternativa y los ajustes a los diagramas, y el plugin sigue.

---

*Fuentes: Cervantes, H., y Kazman, R. (2024). Designing Software Architectures: A Practical Approach (2.ª ed.). Addison-Wesley. Nygard, M. (2011). Documenting architecture decisions. Árbol de utilidad de ATAM (Software Engineering Institute).*

**Ahorro en documentos y diagramas (desde la 2.9.0).** Los documentos los arma un script (`build_json.py`) copiando lo aprobado de los archivos del proceso; el asistente solo redacta lo que cambia y la fila del control. Los diagramas pasan primero por `check_drawio.py`, que calcula choques (cajas encimadas, texto que no cabe, flechas que cruzan cajas), y la revisión visual la hace el subagente `diagram-checker`, para que las imágenes no se queden en la conversación.

**Sistema existente (desde la 2.13.0).** Si el sistema ya existe, los drivers de la ronda son los cambios (qué cambia, qué falla hoy, deuda técnica) y lo que ya cumple queda como contexto en `requirements.md`. La iteración 1 entiende la arquitectura existente sin rediseñar (CK24 §4.3.3): los conceptos que ya usa quedan como ADR heredados con su evidencia y las vistas actuales se reconstruyen desde los .drawio, los documentos y el código. Desde la iteración 2, los diagramas marcan lo nuevo, lo que cambia y lo que se retira (`"status"` en el `spec.json`).

**Revisión automática del método (desde la 2.10.0).** `check_add.py`, en la carpeta `scripts/` de `start`, revisa los archivos del proceso sin decidir nada: al retomar (`estado`: `status.md` contra los encabezados e IDs que no existen), al escribir el paso 2 (`paso2`: drivers que la hoja de ruta, el tablero o el backlog asignan a la iteración y que faltan) y antes de cerrar la iteración (`cierre`: la tabla del paso 7 contra el tablero, decisiones sin driver y ADR citados). Los `ERROR` se corrigen antes de responder; los `REVISAR` se corrigen o se dicen como alerta. La revisión visual de diagramas usa un modelo más pequeño (Haiku) para gastar menos.
