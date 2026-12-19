---
name: drivers
description: "Usar para las secciones 1 y 2 del proceso ADD 3.0: el caso de negocio y los requisitos del sistema (casos de uso, escenarios de calidad, restricciones, preocupaciones, supuestos), con una entrevista breve al arquitecto. La conduce start."
---

# Caso de negocio y requisitos del sistema

Conduce las **secciones 1 y 2** del proceso de arquitectura, con la estructura del caso FCAPS de Cervantes y Kazman (2016, cap. 4): **1. Caso de negocio** y **2. Requisitos del sistema**. Cada sección tiene su archivo y su carpeta, en el mismo orden del libro: `architecture/add/1-business-case/business-case.md` (con el diagrama de contexto) y `architecture/add/2-requirements/requirements.md` (con el diagrama de casos de uso). Juntos son las entradas del paso 1 de ADD (CK24 §4.2.1).

**Marco metodológico:** se diseña con ADD y se evalúa con ATAM. Los requisitos son los drivers de ADD (funcionalidad primaria, escenarios de calidad, restricciones y preocupaciones arquitectónicas) y los atributos de calidad se organizan con el árbol de utilidad de ATAM. Convención de IDs de ADD: UC-xx (casos de uso), QA-xx (escenarios de calidad), CON-x (restricciones), CRN-x (preocupaciones) y AS-x (supuestos).

**Antes de la primera respuesta, leer `../start/references/responses.md`** (ruta desde la carpeta de esta skill), aunque `start` ya se haya cargado: es el único lugar con las reglas de cómo se responde (forma, escritura, qué se pregunta, el bloque "Necesito que decidas"), sus ejemplos y la revisión antes de enviar.

Cada respuesta empieza con el estado de las secciones, con el formato exacto de `start` ("Bloque de estado": bloque completo o línea de estado), con la sección 1 o la 2 en curso, completo o reducido según "Cuándo se muestra completo". Un escenario propuesto se muestra con la línea principal "**Sección 2 · Propuesta:**" y el escenario en una frase simple, y la tabla "Parte | Qué dice"; el texto formal queda en el archivo de la sección.

## Principios (no negociables)

1. **El arquitecto decide; el asistente redacta.** El arquitecto responde en frases cortas y corrige. El asistente convierte eso en casos de uso, escenarios, restricciones, preocupaciones y supuestos. El arquitecto nunca llena formatos.
2. **Breve.** Meta: 20–30 minutos de conversación por sección y entre las dos secciones, de 3 a 4 páginas. Mínimo suficiente, no exhaustivo.
3. **Proponer en vez de preguntar en abierto.** Mal: "¿Qué disponibilidad necesitas?". Bien: "Propongo 99,5 % en horario laboral porque la operación es de oficina. ¿Sí o ajusto?". Toda cifra propuesta dice de dónde sale (una fuente, o una razón del proyecto como en el ejemplo); si no tiene ninguna, se dice "cifra propuesta sin fuente" y se ofrece dejarla como pregunta para el interesado (ver `references/scenarios.md`, "Medida").
4. **Máximo dos preguntas por turno** (los dos ítems del bloque "Necesito que decidas" de `responses.md`), y solo sobre lo que falta.
5. **Nunca bloquear.** Si el arquitecto no sabe algo del proceso real, se ofrece dejarlo como pregunta para el interesado que corresponda en este proyecto ("¿lo sabes, o lo dejamos como pregunta para <interesado>?"). Se registra en `sources/questions.md` con el formato de `start` (`../start/references/questions.md`) y, si el diseño depende de ello, como supuesto AS-x por validar. Y se sigue.
6. **No inventar.** Lo que el asistente propone o infiere (y no dijo el arquitecto ni dicen explícitamente los insumos) se marca en línea con `[Propuesta]` mientras la sección está en borrador. La marca va al final de la frase que marca y nunca rompe el hilo del texto: un dato propuesto que no es parte del argumento va en su propia frase al final del párrafo. No se usan otras etiquetas de origen ni líneas "Origen:".
7. **Respetar lo que ya decidieron los insumos.** Si los documentos ya definen atributos de calidad, objetivos o alcance, se toman tal cual, con sus nombres. El asistente puede sugerir agregados, pero separados y marcados `[Propuesta]`, nunca mezclados ni reemplazando lo existente.
8. **No diseñar en estas secciones.** Si el arquitecto menciona estilo, patrones o tecnología: si es impuesto (cliente, normativa, plataforma obligatoria), va como restricción; si es una preferencia o conocimiento del equipo que conviene aprovechar, va como preocupación (CRN); si es una decisión candidata, va en "Notas para el diseño". Las decisiones se toman en el paso 4 de las iteraciones.
9. **Una sección a la vez.** La sección 2 empieza cuando la sección 1 está aprobada.

## Lecturas obligatorias

Al llegar a cada momento, se lee su archivo antes de responder (si en esta sesión ya se leyó y no cambió, no se vuelve a leer):

| Momento | Archivo |
|---------|---------|
| Primera respuesta | `../start/references/responses.md` |
| Primera lectura de fuentes | `../start/references/sources.md` |
| Escribir o completar `business-case.md` o `requirements.md` | `references/templates.md` |
| Proponer o redactar un escenario de calidad | `references/scenarios.md` |
| Cambiar algo de una sección ya aprobada | `../start/references/changes-after-approval.md`, "Cambiar una sección aprobada" |
| Sistema existente, antes de la primera pregunta | `references/existing-system.md` |

## Revisar qué existe

1. Si ya existen los archivos de las secciones, retomarlos: revisarlos contra el formato y el criterio de cierre de esta skill y mostrar en 3–4 líneas qué está completo y qué falta. Si el proyecto trae un `drivers.md` de la versión 1.x (una sola línea `Estado:`, sin secciones numeradas ni preocupaciones), convertirlo: repartirlo en las secciones 1 y 2, poner en cada archivo la línea de estado que tenía, agregar el bloque de preocupaciones con propuestas `[Propuesta]` y el caso de uso asociado de cada escenario. La conversión se escribe directamente en `architecture/add/1-business-case/business-case.md` y `architecture/add/2-requirements/requirements.md` con las secciones en `borrador` y se resume en la respuesta. Si el proyecto todavía tiene `drivers.md` en la raíz (estructura 2.0), no se convierte aquí: primero `start` reorganiza el proyecto (`../start/references/migration.md`, "Desde la 2.0 o la 2.1").
   Al retomar, revisar también si en `sources/` hay documentos nuevos o cambiados desde la última aprobación: `extract_sources.py` (paso 2) los informa como nuevos o cambiados, como observaciones de un revisor o una versión nueva de la propuesta del proyecto, y proponer los cambios que traen, uno por observación.
2. Buscar insumos en `sources/` (.md, .pdf, .docx, .xlsx, actas, transcripciones) como indica `../start/references/sources.md`: correr `extract_sources.py`, leer `.source-text/index.md` y abrir solo las partes que hacen falta, con búsquedas agrupadas en un solo comando. Si hay fuentes fuera de `sources/` que aún no se han reunido, reunirlas primero como indica `start` ("Reunir las fuentes"). Si `domain/` tiene el modelo de dominio de otro plugin (por ejemplo, `domain/ddd/event-storming.md`), también es insumo: se lee, no se modifica. Si existe el subagente `extractor`, delegarle la lectura; si no, leerlos directamente.
3. Si hay un documento que fija el alcance del proyecto (propuesta, anteproyecto, contrato), sus definiciones de atributos, cotas (número de escenarios o atributos), restricciones y exclusiones de alcance son la referencia: cada propuesta se contrasta con ellas y, si se aparta, se dice en qué y por qué.
4. Pre-llenar con lo que digan los insumos y armar la lista de vacíos. Registrar los insumos una sola vez, en la línea "Insumos:" del encabezado.
5. Decir en 2–3 líneas qué se encontró y cuántas rondas de preguntas faltan aproximadamente. Si la carpeta está vacía, decirlo y arrancar por el bloque 1.

## Sistema existente (regla del plugin)

Si el sistema ya existe, los drivers de la ronda son **los cambios**, no todo lo que el sistema ya hace (CK24 §4.3.3), y lo ya definido para el sistema se clasifica en vez de descartarse. Cómo: `references/existing-system.md`, que se lee antes de la primera pregunta.

## Entrevista

El orden de los bloques importa: cada uno alimenta las propuestas del siguiente. Saltar un bloque si los insumos ya lo cubren. El orden de la entrevista no es el orden del documento: el archivo siempre sigue el formato de abajo.

Cada ronda de preguntas tiene esta forma:
- 1–2 líneas de lo entendido hasta ahora.
- Una o dos preguntas, cada una con una propuesta concreta para aceptar o ajustar.

### Sección 1: Caso de negocio

1. **Contexto.** De uno a tres párrafos cortos, en este orden: qué hace hoy la organización y cómo lo registra; qué no puede hacer por eso (las consecuencias, con su causa); a quién le duele, por qué ahora y cuál es el problema central. Frases cortas, una idea por frase, sin cifras de volumen (lo que importe de volumen o carga va como supuesto). No habla del proyecto ni de la oportunidad de diseñar: el propósito del diseño se registra en el paso 1 de ADD (CK24 §4.2.2).
2. **Objetivos.** Máximo 3, cada uno con cómo se sabría que se logró. Sin IDs.
3. **Actores y sistemas externos.** Proponer la lista a partir de lo dicho y pedir corrección. Formato "Nombre: qué hace" (dos puntos, no flechas). De cada uno se sabe si es **de la organización** (su gente; sus sistemas, aunque el producto sea de un tercero, como su tenant de identidad o su correo corporativo) o de otra; si no se sabe, se pregunta (PA) y mientras tanto cuenta como de otra. Eso decide qué queda dentro del límite de la organización en el diagrama (regla del plugin).
4. **Diagrama de contexto.** Con los actores y sistemas externos aprobados, dibujarlo cargando la skill `c4` (nivel de contexto: el sistema como una sola caja, sin contenedores). Guardar `architecture/add/1-business-case/diagrams/c4-context.drawio` y su PNG en `architecture/add/1-business-case/diagrams/images/c4-context.png`, verificar visualmente la imagen, mostrarla e insertarla en `business-case.md` (1.3) para que se vea al abrir el archivo. Es la entrada del paso 3 de la primera iteración (CK24 §4.2.3).

Cerrar la sección 1 (ver "Cierre de cada sección") antes de pasar a la sección 2.

### Sección 2: Requisitos del sistema

5. **Casos de uso (CK16 §4.2.1).** Pedir los principales (5–10) en lenguaje de negocio. Cada uno se nombra con verbo + objeto ("Registrar pedido") y se describe en una línea que nombra al actor ("El vendedor registra…"). Con la tabla aprobada, dibujar el **diagrama de casos de uso** con el generador de `c4` (`scripts/usecase_drawio.py`): solo los actores que usan el sistema o los sistemas externos que interactúan con él, sin los casos retirados, y con los casos coloreados por área funcional (el asistente propone las áreas a partir del dominio y el arquitecto las confirma). Guardar `architecture/add/2-requirements/diagrams/use-cases.drawio` y su PNG en `architecture/add/2-requirements/diagrams/images/use-cases.png`, verificar visualmente la imagen e insertarla en `requirements.md` (2.1), antes de la tabla, como en el caso FCAPS (CK16 §4.2.1, figura 4.1). Aquí no se marca cuáles son primarios: como en el caso FCAPS, el modelo de casos de uso solo los lista y describe, y la **funcionalidad primaria** se elige en el paso 1 de ADD con `design` (CK16 §4.2.1 y §4.3.1).
6. **Restricciones (CK16 §4.2.3).** Una restricción es una decisión ya tomada que el arquitecto no puede negociar. Preguntar por cliente, normativa, plataforma o tecnología obligatoria, presupuesto, plazos y equipo. Cada una se escribe como una frase que dice qué limita al diseño. No es restricción: un supuesto (se cree cierto pero puede no serlo), un atributo de calidad (tiene grados y se mide), una preferencia del equipo (es una preocupación) ni una regla de negocio que no limita la arquitectura.
7. **Preocupaciones arquitectónicas (CK16 §4.2.4).** Aspectos que el diseño debe atender aunque no sean requisitos del cliente. En un sistema nuevo, el asistente propone las generales, como en el caso FCAPS: establecer una estructura general del sistema, aprovechar el conocimiento del equipo (nombrando las tecnologías que domina) y repartir el trabajo entre los miembros del equipo. A esas suma las propias del proyecto que hayan salido en la entrevista. La de conocimiento del equipo nombra lo que el arquitecto dice que el equipo domina, nunca lo que usaba un diseño anterior. El arquitecto confirma, ajusta o descarta. Si descarta una de las generales, el asistente dice en una línea qué decisiones quedarán sin driver (por ejemplo, sin la de conocimiento del equipo, la elección de tecnologías solo podrá apoyarse en restricciones o escenarios; sin la de repartir el trabajo, la división en módulos no considerará el tamaño del equipo) y pide confirmación. Más preocupaciones pueden aparecer durante las iteraciones; esas las registra `design`.
8. **Supuestos.** Algo que se cree cierto pero no está confirmado, y que si resulta falso afecta el diseño. El asistente los propone a partir de todo lo anterior (volúmenes, usuarios, conectividad, datos existentes, disponibilidad de terceros), cada uno con su impacto si resulta falso. El arquitecto confirma, corrige o descarta. Si el dato lo sabe un interesado y no el arquitecto, el supuesto queda "Por validar con <interesado> (PA-xx)". No es supuesto una regla de cálculo o de negocio: eso va en "Notas para el diseño" marcado `(para el modelo de dominio)`. Un supuesto **condiciona** decisiones (se cita en su fundamentación, como en la tabla "Decisiones de diseño y ubicación | Fundamentación y supuestos" de ADD), pero **ninguna decisión existe para atenderlo**: en ADD los supuestos no son drivers. Si un supuesto describe algo que podría pedirse en el futuro (una proyección, como operar con más clientes o sedes), el asistente le pregunta al arquitecto con estas tres opciones, y en cada una dice qué casos de uso, actores y supuestos cambian:
   1. **Driver:** el diseño lo soporta. Se escribe como escenario de calidad (por ejemplo, de modificabilidad, con su medida y su prioridad), y los requisitos que dependen de él se quedan.
   2. **Fuera del diseño, como supuesto (recomendada):** se quitan los requisitos que solo existen para la proyección. El supuesto se reescribe como el estado presente (por ejemplo, "El sistema opera para un solo cliente"), y la proyección queda en "Fuera de alcance". El supuesto condiciona las decisiones, pero ninguna decisión existe para atenderlo.
   3. **Quitarlo del todo:** se quitan los requisitos y el supuesto, y la proyección queda solo en "Fuera de alcance".

   En las opciones 2 y 3, lo quitado se anota en "Cambios después de la aprobación". Diseñar para algo que no es driver es generalidad especulativa (Fowler, 1999).
9. **Escenarios de calidad con árbol de utilidad (CK16 §4.2.2; ATAM).** Tres niveles obligatorios: atributo → refinamiento → escenario.
   - **Atributos (el "qué").** Si los insumos ya los definen, se respetan tal cual. Si no, el asistente deriva candidatos de los bloques anteriores (por ejemplo, datos sensibles → seguridad; integración externa → interoperabilidad) y el arquitecto elige de 3 a 6.
   - **Refinamientos (obligatorios).** Cada atributo se descompone en uno o más refinamientos. El refinamiento nombra el **aspecto del atributo** que importa en este sistema: responde "¿trazabilidad de qué?", "¿disponibilidad de qué?". Se redacta como un sustantivo abstracto, no como un resumen del escenario. Bien: "Procedencia de los productos", "Aislamiento de fallos". Mal: "Origen de lo entregado en < 5 s" (eso es el escenario). Un aspecto que parezca otro atributo pero sirva al mismo propósito va como refinamiento de ese atributo.
   - **Escenarios (la prueba medible de cada refinamiento).** Al menos uno por refinamiento, con su **caso de uso asociado** (el caso de uso en que ocurre el estímulo; "transversal" si no hay uno). Proponer y que el arquitecto ajuste, siguiendo "Redacción de escenarios".
   - **Doble prioridad por escenario**, cada una Alta (A), Media (M) o Baja (B): **importancia para el negocio** y **dificultad o riesgo técnico**. El asistente propone ambas con una razón de una línea; el arquitecto las fija. Los (A, A) se señalan. En ATAM la importancia para el negocio la asignan los interesados (Kazman, Klein y Clements, 2000): si el arquitecto la fija sin ellos, queda provisional y se abre en `sources/questions.md` una pregunta para la sesión de priorización con los interesados de la sección 1; cuando se hace, se anota en `requirements.md` la fecha y quiénes participaron. Si casi todos los escenarios tienen la misma importancia, el árbol no discrimina: decirlo y proponer cuáles bajar. Esta prioridad es la que usa el paso 1 para elegir los drivers del diseño.
   - **Normas de referencia.** ISO/IEC 25010 para atributos del producto. Si el atributo es sobre los datos (trazabilidad de registros, exactitud, completitud), ISO/IEC 25012. Si no encaja en ninguna, atributo propio del dominio con su justificación. No forzar mapeos.
   - **Medidas coherentes con las restricciones.** Si una restricción limita el alcance (por ejemplo, un prototipo), la medida debe ser realista para ese alcance o aclarar que aplica al diseño objetivo.

## Redacción de escenarios

**Antes de proponer o redactar un escenario de calidad, leer `references/scenarios.md`.**

## Redacción (regla del plugin, 2.20.2)

1. **Texto limpio.** `business-case.md` y `requirements.md` no llevan citas literales, minutos, referencias a filas o páginas de un registro, nombres de quien habló ni notas sobre la calidad de una transcripción. Las referencias son los códigos del método (UC, QA, CON, CRN, AS, PA, ADR) y las fuentes se nombran una sola vez, en «Insumos:». El historial de cambios tampoco lleva citas: nombra el código. Lo literal se queda en la fuente.
2. **Nivel de respaldo, si el proyecto lo usa.** La escala (cuántos niveles y cómo se llaman) la define cada proyecto; el plugin no fija ni nombres ni cantidad. Si el proyecto no tiene una y el arquitecto quiere usarla, el asistente la propone y el arquitecto la aprueba antes de usarla. Se declara una vez en el encabezado de la sección que la usa, con la línea «Escala de respaldo: <niveles y qué significa cada uno>» debajo de «Insumos:»; los documentos la copian al empezar la sección 1, para que el lector sepa qué significa cada nivel. En el texto va **solo el nivel** de cada código, entre paréntesis. «Análisis propio» (ninguna fuente lo dice) es un valor válido adicional para lo que no es un driver; el proyecto decide qué códigos lo pueden usar.
3. **Las fuentes no se editan.** Un registro de evidencias o una transcripción en `sources/` solo se lee.
4. **Antes de entregar una de estas secciones:** `python3 <carpeta de start>/scripts/check_add.py textos`. Avisa si el texto (también su historial) tiene minutos u horas, referencias a filas o páginas, citas literales o notas de transcripción. Una hora real de un requisito («de 7:00 a 17:00») también sale como aviso: se revisa y se deja.

## Escritura incremental

Actualizar el archivo de la sección al cerrar cada bloque, no solo al final, para que nada se pierda si la sesión se interrumpe y para que el arquitecto vea los requisitos mientras avanzan. Todo cambio se escribe directamente en ese archivo, en el proyecto, nunca en una copia temporal. Guardar no aprueba nada: la sección queda en `borrador` hasta su aprobación, y lo que espera una decisión del arquitecto queda marcado `[Propuesta]` o `[Pendiente]`. "Mostrar antes de guardar" significa resumir los cambios en la respuesta con el archivo ya actualizado.

## Formato de los archivos

**Antes de escribir o completar `business-case.md` o `requirements.md`, leer `references/templates.md`**: ahí están su formato, sus encabezados y sus tablas.

## Criterio de cierre

**Sección 1:**
- [ ] Contexto en uno a tres párrafos cortos; objetivos (máx. 3, con medida).
- [ ] Actores y sistemas externos definidos.
- [ ] Diagrama de contexto con exactamente esos actores y sistemas externos, verificado visualmente.
- [ ] Todos los elementos `[Propuesta]` de la sección fueron mostrados al arquitecto.

**Sección 2:**
- [ ] Casos de uso en formato ADD (ID, caso de uso y descripción de una línea).
- [ ] Cada objetivo tiene al menos un caso de uso que lo soporta.
- [ ] Todo actor nombrado en una descripción está en la lista de actores de la sección 1, y viceversa.
- [ ] Árbol de utilidad con 3 a 6 atributos; si los insumos ya los definían, se respetaron.
- [ ] Cada atributo tiene al menos un refinamiento, y cada refinamiento al menos un escenario.
- [ ] Los refinamientos nombran un aspecto del atributo, no resumen el escenario.
- [ ] Cada escenario aparece como frase completa en el árbol y como ficha con el mismo contenido, con su caso de uso asociado.
- [ ] Ninguna ficha tiene artefacto genérico, respuesta vacía ni una medida que en realidad es la meta de un objetivo.
- [ ] Cada escenario tiene su doble prioridad fijada por el arquitecto, y los (A, A) están señalados.
- [ ] Las medidas son coherentes con las restricciones.
- [ ] Restricciones (CON-x) sin supuestos, preferencias ni reglas de negocio mezclados.
- [ ] Preocupaciones (CRN-x) confirmadas por el arquitecto; al menos la de estructura general si el sistema es nuevo.
- [ ] Supuestos (AS-x) con impacto y estado.
- [ ] Ningún caso de uso, actor, escenario ni restricción contradice un supuesto (por ejemplo, un supuesto de "un solo cliente" frente a un caso de uso que registra clientes). Se cruzan antes de pedir la aprobación; si algo choca, se corrige uno de los dos o se pregunta (regla del plugin).
- [ ] Todos los elementos `[Propuesta]` de la sección fueron mostrados al arquitecto.

Si algo falla, decirlo en una línea y preguntar si se resuelve ahora o se deja como pregunta abierta.

## Cierre de cada sección

1. Mostrar un resumen de máximo cinco líneas.
   - Sección 1: problema, objetivos, actores y sistemas externos, y el diagrama de contexto.
   - Sección 2: casos de uso, escenarios (A, A), restricciones clave, preocupaciones, y supuestos y preguntas abiertas que la afectan.
   - Si la sección se reabrió para cambiarla: además, la lista completa de lo que cambió, una línea por cambio.
2. Pedir aprobación explícita de esa sección, una sola vez, al final. Mientras tanto, cada parte (los casos de uso, un escenario, los supuestos) se confirma como decisión ("¿Quedan estos diez casos de uso?"), nunca como aprobación ("¿Apruebas…?"). Se pide la aprobación de la sección cuando terminan sus cambios. Si el arquitecto sigue pidiendo ajustes, se hacen y la aprobación se pide de nuevo solo al terminar.
3. Con la aprobación: quitar las marcas `[Propuesta]` de lo aceptado en esa sección, sacar (o pasar a "Notas para el diseño") lo que el arquitecto no aceptó, poner la línea `Estado:` de su archivo en `aprobado` con la fecha.
4. En la respuesta a la aprobación, decir en una línea qué sigue (tras la sección 1, la sección 2; tras la sección 2, el paso 1 del proceso de diseño, que conduce `design`) y proponerlo en el bloque "Necesito que decidas". **No se empieza en esa misma respuesta:** no se escribe el archivo de la sección siguiente ni se proponen sus contenidos hasta que el arquitecto responda.

## Cambios después de la aprobación

Si algo cambia en una sección ya aprobada (una respuesta de un interesado, una revisión, un requisito nuevo), **leer `../start/references/changes-after-approval.md`** ("Cambiar una sección aprobada") antes de responder. Lo que no cambia: la sección vuelve a borrador hasta que el arquitecto la apruebe de nuevo.

## Fuentes

- Cervantes, H., & Kazman, R. (2016). *Designing software architectures: A practical approach*. Addison-Wesley. Cap. 4, caso FCAPS (CK16). La 2.ª edición lo incluye como "From Ch. 4 of Designing Software Architectures, First Edition: Case Study: FCAPS System".
- Cervantes, H., & Kazman, R. (2024). *Designing software architectures: A practical approach* (2.ª ed.). Addison-Wesley. Cap. 4 (CK24).
- Bass, L., Clements, P., & Kazman, R. (2021). *Software architecture in practice* (4.ª ed.). Addison-Wesley. Cap. 3 (escenarios de atributos de calidad).
- Fowler, M. (1999). *Refactoring: Improving the design of existing code*. Addison-Wesley (generalidad especulativa).
- ISO/IEC 25010 e ISO/IEC 25012, para los atributos de calidad.
- Kazman, R., Klein, M., & Clements, P. (2000). *ATAM: Method for architecture evaluation* (CMU/SEI-2000-TR-004). Software Engineering Institute.
