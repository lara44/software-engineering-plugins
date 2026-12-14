# Formatos de la sección 3

Referencia de `design`. Leer la plantilla antes de crear o actualizar el archivo correspondiente.

Contenido:
- `architecture/add/status.md`: estado del proceso
- `architecture/add/3-design-process/round-R/step-1.md`: paso 1 y hoja de ruta
- `architecture/add/3-design-process/round-R/kanban.md`: tablero de drivers
- Encabezado de `step-1.md` e `it-N.md`: estado oculto y líneas visibles
- `architecture/add/3-design-process/round-R/it-N/it-N.md`: pasos 2 a 7
- `architecture/add/3-design-process/adr/ADR-xxx.md`: registro de decisión

## `architecture/add/status.md`

```markdown
# Estado del proceso de arquitectura
Método: ADD 3.0 (Cervantes y Kazman, 2024)
Sección: 3 — Proceso de diseño
Ronda: 1 — Diseño inicial
Iteración en curso: 2 — Identificar estructuras para la funcionalidad primaria   ← "ninguna" entre iteraciones
Paso en curso: 4 — Elegir los conceptos de diseño                                ← vacío entre iteraciones
Iteraciones cerradas: 1
Último documento generado: v1.1 (AAAA-MM-DD)
Número mayor de la ronda 1: 1                 ← solo en proyectos migrados con documentos anteriores
Estructura: 2.2 (reorganizada el AAAA-MM-DD)  ← solo en proyectos que venían de la 2.0 o la 2.1
Diseño de la ronda 1: terminado (AAAA-MM-DD)  ← solo cuando el arquitecto la termina
Actualizado: AAAA-MM-DD
```

## `architecture/add/3-design-process/round-R/step-1.md`

```markdown
<!-- estado
method: ADD 3.0
round: 1
status: borrador
approved:
-->
# Paso 1: revisar las entradas

**Borrador** · Ronda 1                ← aprobado: **Aprobado** · Ronda 1 · 4 nov 2026

---

<Solo desde la ronda 2:>
## Motivo de la ronda
<Qué la abrió (visita, revisión, cambio) y cuándo.>
Drivers que cambiaron: <IDs, con una frase cada uno>. Afectan decisiones de: <iteraciones y ADR>.

| Categoría | Detalles |
|-----------|----------|
| Propósito del diseño | Se trata de un sistema <nuevo en un dominio conocido / nuevo en un dominio desconocido / existente>. El objetivo es <un diseño suficiente para…>. |
| Requisitos funcionales principales | De los casos de uso de la sección 2.1, se determinó que los principales son:<br>UC-01: <razón en pocas palabras>.<br>UC-03: <razón>. |
| Escenarios de atributos de calidad | Los escenarios se describieron en la sección 2.2. Su prioridad es la siguiente: (tabla de prioridad). Se seleccionan como drivers <QA-01, QA-02… / los N>. |
| Restricciones | Todas las restricciones de la sección 2.3 se incluyen como drivers. <O: todas, salvo CON-x, porque…> |
| Preocupaciones arquitectónicas | Todas las preocupaciones de la sección 2.4 se incluyen como drivers. <O: todas, salvo CRN-x, porque…> |

| Escenario | Importancia para el negocio | Dificultad técnica |
|-----------|-----------------------------|--------------------|
| QA-01 | Alta | Alta |

Criterio de "completamente abordado": <una frase>.

## Hoja de ruta
| Iteración | Objetivo | Drivers |
|-----------|----------|---------|
| 1 | Establecer una estructura general del sistema | CRN-1, QA-xx, CON-x |
| 2 | Identificar estructuras para la funcionalidad primaria | UC-xx, CRN-x |
| 3 | <…> | <…> |
```

Reglas de la tabla del paso 1 (como el caso FCAPS, CK16 §4.3.1):
- Solo esas cinco categorías, con esos nombres. No se agregan filas (ni "Entradas", ni "Tipo de sistema": el tipo de sistema va en la primera frase del propósito).
- Cada celda es corta: una o dos frases que remiten a la sección de requisitos. Cada caso de uso principal va en una línea, `UC-xx: <razón en pocas palabras>`, sin repetir su nombre ni su descripción. Los no principales no se listan ni se justifican.
- Si se incluyen todas las restricciones o todas las preocupaciones, basta una frase. Solo se explica lo que se excluye.
- El criterio y la hoja de ruta van después de la tabla, cortos: el criterio en una frase y la hoja de ruta en su tabla, con el objetivo de cada iteración en pocas palabras.

## `architecture/add/3-design-process/round-R/kanban.md`

```markdown
# Tablero de drivers — Ronda R
Actualizado: AAAA-MM-DD · después de la iteración N

| Driver | Prioridad | Estado | Iteración | Justificación |
|--------|-----------|--------|-----------|---------------|
| UC-01 Registrar pedido | Alta (primario) | Completamente abordado | 2 | <frase> |
| QA-01 <nombre corto> | Alta (A, A) | Parcialmente abordado | 3 | <qué falta> |
| CON-1 <nombre corto> | Media | No abordado | — | |
| CRN-4 <nombre corto> | Alta | No abordado | — | Nueva en la iteración 2 |

Drivers completos: X de Y · de prioridad alta: a de b.

## Backlog
| Pendiente | Tipo | Drivers | Se atiende en | Registrado |
|-----------|------|---------|---------------|------------|
| <qué hay que hacer> | Prototipo · Hallazgo de revisión · Sistema existente · Diseño parcial · Hueco del diseño | <IDs con nombre> | <iteración N, paso X> | AAAA-MM-DD |

## Decisiones sin driver
| Decisión | Dónde está | Qué se hace |
|----------|------------|-------------|
| <decisión> | <ADR-xxx o software existente> | <Agregar driver con drivers / revisar en la iteración N / pendiente de decidir> |
```

La sección "Decisiones sin driver" solo aparece si hay alguna.

Estados: No abordado · Parcialmente abordado · Completamente abordado (CK24 §4.8.2) · Descartado (regla del plugin: el driver se retiró de los requisitos; lleva su razón). La prioridad de cada driver es la que aprobó el paso 1 (Alta, Media o Baja; nunca vacía). La línea de avance se cuenta sobre la tabla, sin interpretar: Y = todos los drivers salvo los descartados; b = los de prioridad Alta salvo los descartados. Un tablero de una versión anterior con la sección "Pendientes" se lee como el backlog.

## Encabezado de `step-1.md` e `it-N.md`

El estado va en un comentario HTML (`<!-- estado … -->`) antes del título: el plugin lo lee y ningún visor lo muestra. Nunca usar un encabezado YAML (`---` … `---`), porque GitHub y otros visores lo muestran como tabla. Los valores posibles: `status` en `step-1.md`, `borrador` o `aprobado`; en `it-N.md`, `abierta` o `cerrada`; `step` es el paso en curso mientras la iteración está abierta.

Debajo del título van las líneas que lee el arquitecto, cada una en su párrafo, y una línea horizontal (`---`) antes del primer paso:

1. Estado: `**En curso · paso N de 7** · Ronda R · desde el <fecha>` o `**Cerrada** · Ronda R · <fecha de cierre>`. En `step-1.md`: `**Borrador** · Ronda R` o `**Aprobado** · Ronda R · <fecha>`.
2. Solo en `it-N.md`: `**Decisiones:** ADR-xxx · ADR-yyy`, o `**Decisiones:** ninguna por ahora`.
3. Solo en `it-N.md`: los seis pasos (Objetivo, Elementos, Conceptos, Instanciación, Vistas, Análisis) con `[✔]`, `[>]` o `[ ]`. Los pasos con contenido enlazan a su sección; el paso en curso va en negrita; los que no han empezado van sin enlace.

Fechas como `4 nov 2026`. El método no se muestra (queda en el comentario). Cada vez que cambian el paso, el estado o los ADR, se actualizan el comentario y las líneas visibles. Si un archivo tiene el encabezado YAML anterior, se convierte a este formato la próxima vez que se escriba, sin pedir aprobación y sin cambiar los datos.

## `architecture/add/3-design-process/round-R/it-N/it-N.md`

```markdown
<!-- estado
method: ADD 3.0
round: 1
iteration: 2
status: abierta
step: 4
opened: AAAA-MM-DD
closed:
adrs: [ADR-003, ADR-004]
-->
# Iteración 2: <objetivo en pocas palabras>

**En curso · paso 4 de 7** · Ronda 1 · desde el 5 nov 2026

**Decisiones:** ADR-003 · ADR-004

[✔] [Objetivo](#paso-2-establecer-el-objetivo-de-la-iteración) · [✔] [Elementos](#paso-3-elegir-los-elementos-a-refinar) · [>] **[Conceptos](#paso-4-elegir-los-conceptos-de-diseño)** · [ ] Instanciación · [ ] Vistas · [ ] Análisis

---

## Paso 2: establecer el objetivo de la iteración
<Objetivo en una o dos frases: qué se busca, de qué tipo es y por qué ahora.>

- Funcionalidad primaria: UC-xx <nombre corto>, UC-yy <nombre corto>
- Escenarios de calidad: QA-xx <nombre corto> <si entra en parte: (solo <qué parte>)>
- Restricciones: CON-x <nombre corto>, CON-y <nombre corto>
- Preocupaciones arquitectónicas: CRN-x <nombre corto>

## Paso 3: elegir los elementos a refinar
<Una o dos frases: el elemento a refinar y el tipo de refinamiento.> <En la iteración 1 de un sistema nuevo: ![Contexto](../../../1-business-case/diagrams/images/c4-context.png)>

## Paso 4: elegir los conceptos de diseño
<Una frase: cómo se eligieron los conceptos (en la primera iteración, según la hoja de ruta).> La siguiente tabla resume las decisiones de diseño.

| Decisiones de diseño y ubicación | Fundamentación y supuestos |
|----------------------------------|----------------------------|
| <Frase en imperativo que nombra el concepto, sin negritas; si es una táctica: "Táctica de <atributo>: <nombre>"> | <Prosa de dos a cuatro frases con el porqué y los drivers entre paréntesis (CON-x, QA-y); supuestos (AS-x).> Ver ADR-00x.<br>*Alternativas descartadas:*<br>- <alternativa>: <razón para descartarla, de una a tres frases><br>- <alternativa>: <razón> |
| <Decisión sin alternativas reales> | <Prosa con el porqué (CRN-x).><br>Sin alternativa: la impone CON-x, porque <razón>. |

## Paso 5: instanciar elementos, asignar responsabilidades y definir interfaces
Las decisiones de instanciación tomadas en esta iteración se resumen en la siguiente tabla:

| Decisión de diseño y ubicación | Razón fundamental |
|--------------------------------|-------------------|
| <Una decisión corta: un elemento, una responsabilidad o una relación> | <Prosa de una a tres frases con el porqué y los drivers entre paréntesis (QA-x, CON-y).> |

Los resultados de estas decisiones de instanciación se registran en el siguiente paso. <En la iteración de estructura general: los sistemas externos con su protocolo.>

Preocupaciones nuevas: <CRN-x: frase, o "Ninguna">

## Paso 6: bocetar vistas y registrar las decisiones
Vistas que cambiaron: <lista; o "Ninguna: las decisiones no cambian las vistas">
![<Vista>](diagrams/images/<vista>.png)

| Elemento | Nombre en el código | Responsabilidad |
|----------|---------------------|-----------------|
| <Nombre en español> | <NameInCode> | <Responsabilidad> |

| Relación | Descripción |
|----------|-------------|
| <A y B> | <Cómo se comunican> |

<Solo si la iteración define interfaces (no en la de estructura general):>
![Secuencia UC-xx](diagrams/images/seq-uc-xx.png)

| N.º | Mensaje | Elemento | Nombre en el código | Descripción |
|-----|---------|----------|---------------------|-------------|
| <n> | <Mensaje en español, con sus parámetros> | <elemento que lo recibe> | `<operationName(params)>` | <qué hace> |

| Operación | Nombre en el código | Descripción |
|-----------|---------------------|-------------|
| **Elemento: <nombre>** | | |
| <Operación en español> | `<operationName>` | <qué hace, quién la llama> |

## Paso 7: analizar el diseño y revisar el objetivo
<Una o dos frases sobre lo que logró la iteración.>

| No abordado | Parcialmente abordado | Completamente abordado | Decisiones de diseño tomadas durante la iteración |
|-------------|-----------------------|------------------------|---------------------------------------------------|
| | QA-xx | | <frase> |
| | | UC-xx | <frase> |
| QA-yy | | | No se han tomado decisiones relevantes. |

En las columnas de estado, solo el ID (como el libro).

Todos los drivers del tablero, salvo los completamente abordados en iteraciones anteriores (CK16 §4.3.3.6), en el orden UC, QA, CON, CRN, cada grupo por número.

Recorrido del modelo de datos: <`it-N/analysis/walkthrough-<case>.md`, o "No aplica: el modelo no cambió">

Revisión: <Se logró el objetivo / qué queda y para qué iteración.>
```

## `architecture/add/3-design-process/risks.md`: riesgos del diseño (regla del plugin, 2.20.0)

Un solo archivo para todo el diseño. Se alimenta en el paso 7 de cada iteración, con lo que aprueba el arquitecto.

```markdown
# Riesgos del diseño

| ID | Riesgo | Fuente | Iteración | Probabilidad | Impacto | Respuesta | Estado |
|----|--------|--------|-----------|--------------|---------|-----------|--------|
| RSK-01 | <qué puede salir mal, en una frase> | <ADR-xxx, AS-x o fila del backlog> | <N> | <Alta, Media, Baja o Sin estimar>: <razón> | <Alta, Media o Baja>: <razón> | <Mitigar, Aceptar o Vigilar>: <razón> | Abierto |
```

Reglas: `RSK-nn` no se reutiliza. «Sin estimar» solo cuando falta el dato para estimar la probabilidad, y la razón dice cuál falta. Cada cambio a `risks.md` se anota en `it-N/log.md` mientras la iteración está abierta, y en `round-R/log.md` después de su cierre. Un riesgo resuelto queda con `Cerrado en la iteración N: <qué lo cerró>`. El documento de arquitectura muestra solo los abiertos (sección «Riesgos y Pendientes»).

## `round-R/it-N/log.md` y `round-R/log.md`: la bitácora (regla del plugin)

```markdown
# Bitácora de la iteración N        ← en round-R/log.md: "# Bitácora del paso 1 de la ronda R"

- AAAA-MM-DD · <qué cambió, en una frase> · <motivo o fuente> · <quién lo decidió>
```

Una línea por cambio, la más reciente al final. Ejemplos: "2026-12-02 · Entra QA-07 en parte (solo la captura) · cierre de la iteración 3 · arquitecto"; "2026-12-04 · Retorno desde el paso 5: componente compartido de documentos · hallazgo del revisor · arquitecto". No va al Word.

Rutas de imágenes: relativas al archivo. Las de la iteración apuntan a su propia carpeta `diagrams/images/`, nunca a `architecture/add/3-design-process/views/` (salvo el contexto en la iteración 1, que es entrada, está en `architecture/add/1-business-case/diagrams/` y no se modifica).

## `architecture/add/3-design-process/adr/ADR-xxx.md`

```markdown
# ADR-xxx — <Título de la decisión>
Estado: propuesto | aprobado | reemplazado por ADR-yyy (AAAA-MM-DD) | retirado (AAAA-MM-DD) · consolidado en ADR-yyy
Fecha: AAAA-MM-DD · Iteración: <ronda.iteración> · Reemplaza a: <ADR-zzz, si aplica>
Decidió: <arquitecto o equipo, con nombres>
Evidencia: <drivers, visita, formato del cliente, PA-xx respondida>

## Contexto
<Qué drivers fuerzan esta decisión, citando sus IDs, y los supuestos que la condicionan.>

## Alternativas
### 1. <Título>
- Descripción:
- Ventajas:
- Desventajas:

### 2. <Título> (elegida)
- Descripción:
- Ventajas:
- Desventajas:

## Decisión
<Qué se decidió.>

## Consecuencias
<Implicaciones, incluidas las que dejan algo pendiente.>
```

Reglas: mínimo 2 alternativas, cada una con descripción, ventajas y desventajas; la elegida marcada "(elegida)"; campos en este orden. Un ADR aprobado no se reescribe: solo cambia su línea de estado cuando otro lo reemplaza. **Un ADR aprobado no se borra nunca** (regla del plugin, 2.20.0): cuando otro lo reemplaza, queda con `Estado: reemplazado por ADR-yyy`. Si se borró uno aprobado, se recupera de git (`git log --diff-filter=D -- <ruta>` y `git show <commit>^:<ruta>`, solo lectura) y se anota en la bitácora. **Un ADR propuesto que se descarta antes de aprobarse no es una decisión** (regla del plugin, 2.20.1): se anota en una línea en `it-N/log.md`, su archivo queda con `Estado: retirado (AAAA-MM-DD)` (y `· consolidado en ADR-yyy` si aplica) solo como archivo de trabajo, y no sale en ningún documento; su número no se reutiliza.

**ADR heredado** (sistema existente, iteración 1; regla del plugin). Registra una decisión que el sistema ya tiene. No lleva alternativas: la decisión es anterior al proceso y no se inventa una comparación.

```markdown
# ADR-xxx — <Título de la decisión>
Estado: heredado (AAAA-MM-DD) | reemplazado por ADR-yyy (AAAA-MM-DD)
Fecha: AAAA-MM-DD · Iteración: <ronda.iteración de entendimiento>
Decidió: sistema existente (<quién, si se sabe>)
Evidencia: <documento y sección, diagrama, archivo de código o configuración donde se ve>

## Contexto
<Qué drivers atiende hoy, citando sus IDs. Si no atiende ninguno: "Sin driver" (se revisa en el paso 1, "Decisiones sin driver").>

## Decisión
<Qué está decidido en el sistema, en una o dos frases.>

## Consecuencias
<Qué restringe para los cambios de esta ronda.>
```

Un ADR heredado se cambia como cualquier otro: un ADR nuevo, con alternativas, lo reemplaza en la iteración que atiende el driver que lo exige.

## Cómo se escribe cada paso

`step-1.md`, `it-N.md` y los ADR terminan en los documentos, así que se escriben como el caso FCAPS (CK16 §4.3.2 a §4.3.4): **solo el estado actual del diseño, nunca su historia.** Lo que cambió, cuándo y quién lo decidió va en la bitácora (`log.md`), no en estos archivos (regla del plugin). `check_add.py` avisa si encuentra historia o un paso más largo que el libro.
   - Paso 2: el objetivo en una o dos frases (máximo unas 45 palabras) y la lista de IDs de los drivers, agrupados por tipo, sin describirlos (ya están en `requirements.md`).
   - Paso 3: una o dos frases que **nombran** cada elemento a refinar y el tipo de refinamiento ("Se mejoran Inventario, Distribución y la aplicación web"), nunca solo cuántos son.
   - Paso 4 (CK16 §4.3.2.3): una frase antes de la tabla que dice cómo se eligieron los conceptos (en la primera iteración, según la hoja de ruta). En la tabla, la decisión es una frase en imperativo que nombra el concepto ("Estructure la aplicación servidor como un monolito modular…"), sin negritas, de unas 30 palabras como máximo (regla del plugin; `check_add` avisa). La fundamentación es prosa de dos a cuatro frases (máximo unas 100 palabras, sin contar las alternativas) que explica el porqué, con los drivers y supuestos entre paréntesis ("…mantiene bajo el costo (CON-2, CRN-5)"), nunca una lista "CON-7: …"; termina con "Ver ADR-xxx" si hay ADR. Después, en la misma celda, "*Alternativas descartadas:*" en cursiva y una viñeta por alternativa, "alternativa: razón para descartarla", aunque sea una sola; la razón va de una a tres frases, unas 70 palabras como máximo, como en el libro (regla del plugin, 2.20.1; `check_add` avisa). En el registro sale como viñetas, sin negrita. Si no hubo alternativas: "Sin alternativa: la impone CON-x, porque…" (regla del plugin, 2.19.0; `check_add` lo revisa). El ADR guarda la comparación detallada.
   - Paso 5 (CK16 §4.3.2.4 y §4.3.3.4): una frase antes de la tabla. Cada fila es una decisión corta (un elemento, una responsabilidad, una relación o la asignación de un elemento a un nodo de despliegue; unas 30 palabras como máximo, regla del plugin), con su razón en prosa de una a tres frases y los drivers entre paréntesis; nunca solo una lista de IDs. Una decisión que agrupa muchos elementos se parte en varias filas. **Nivel de arquitectura** (regla del plugin): elementos, responsabilidades y relaciones; sin nombres de métodos (van en las interfaces del paso 6), ni de librerías o componentes de la interfaz, salvo que sean un concepto decidido con ADR. Como en el libro, pocas filas: si pasan de unas 12, probablemente hay diseño detallado. Al final: "Los resultados de estas decisiones de instanciación se registran en el siguiente paso" y, en la iteración de estructura general, los sistemas externos con su protocolo.
   - Pasos 6 y 7: responsabilidades y decisiones en una frase por fila.
   - No se repite en una tabla lo que ya dijo otra, ni se explica cómo se llegó a la decisión (eso queda en la conversación).
