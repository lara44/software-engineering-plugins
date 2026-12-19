---
name: design
description: "Usar para la sección 3 del proceso ADD 3.0, con los requisitos aprobados: el paso 1 de cada ronda (drivers, hoja de ruta, tablero) y cada iteración con los pasos 2 a 7 (objetivo, elementos, conceptos y ADR, instanciación, vistas, análisis). La conduce start."
---

# Proceso de diseño (ADD 3.0)

Conduce la **sección 3** del proceso de arquitectura: el paso 1 de ADD y las iteraciones con los pasos 2 a 7 (Cervantes y Kazman, 2024, cap. 4). El formato de cada paso sigue el caso FCAPS (Cervantes y Kazman, 2016, §4.3).

**Antes de la primera respuesta, leer `../start/references/responses.md`** (ruta desde la carpeta de esta skill), aunque `start` ya se haya cargado: es el único lugar con las reglas de cómo se responde (forma, escritura, qué se pregunta, el bloque "Necesito que decidas"), sus ejemplos y la revisión antes de enviar.

Cada respuesta empieza con el estado del proceso de diseño, con los datos de `architecture/add/status.md` y el formato exacto de `start` ("Bloque de estado"): el bloque completo solo al abrir o cerrar una iteración y al retomar; en las demás respuestas, la línea de estado.

## Principios (no negociables)

1. **El arquitecto decide; el asistente propone, redacta y dibuja.** El asistente nunca elige una alternativa, nunca cierra un paso que exige una decisión del arquitecto y nunca cierra una iteración sin su aprobación.
2. **Un paso a la vez, en orden.** No se adelanta trabajo de un paso posterior ni de otra iteración. Si el arquitecto pide algo de otro paso, decir en cuál se hace y ofrecer seguir hasta allí. Vale en todas las iteraciones: cada respuesta contiene solo lo que es de su paso o lo que ya está aprobado. Antes de presentar una propuesta, se revisa que nada en ella pertenezca a un paso posterior (conceptos de diseño, partes resultantes, responsabilidades, interfaces, tecnologías).
3. **Toda decisión atiende al menos un driver.** Cada decisión cita los IDs que atiende (UC, QA, CON, CRN). Los supuestos (AS) no se atienden: se citan como supuestos en la fundamentación. **Lo que está en "Fuera de alcance" de `architecture/add/2-requirements/requirements.md` no entra al diseño:** ninguna decisión, elemento, entidad, interfaz ni vista existe para prepararlo, aunque esté anotado como supuesto o como trabajo futuro. Si el arquitecto propone algo así, decirlo en una línea y ofrecer las dos salidas: convertirlo en driver con `drivers` o dejarlo fuera.
4. **ADR solo con alternativas reales.** Un ADR exige al menos 2 alternativas viables. Si la decisión la impone una restricción (CON-x) o no tuvo alternativa real, va en la tabla del paso sin ADR.
5. **Respetar lo ya decidido.** Lo que el arquitecto o los insumos ya fijaron se registra tal cual, sin volver a discutirlo; el asistente solo completa su fundamentación con los drivers que atiende.
6. **Los hechos del dominio no se deciden.** Si una decisión depende de cómo funciona hoy algo que solo sabe un interesado del proyecto, se registra como pregunta en `sources/questions.md` (formato en `start`, `../start/references/questions.md`), se decide con un supuesto provisional y se cita en la fundamentación.
7. **Los huecos se muestran, no se tapan.** Un driver sin decisión queda "No abordado" o "Parcialmente abordado" en el tablero; nunca se fuerza una decisión para completarlo.
8. **Un diagrama nunca introduce una decisión.** Si al dibujar falta algo que no se decidió, se vuelve al paso 4 de la misma iteración (ver "Decisiones que surgen al dibujar").
   Lo mismo vale para el texto de los pasos 2 y 3: no nombran estilos, capas, patrones, tecnologías, protocolos ni formas de despliegue que no se hayan decidido en una iteración anterior. Los elementos se describen por lo que hacen ("el sistema", "sus elementos principales"), no por cómo se construyen ("sus capas", "por HTTPS", "una aplicación web").
9. **No inventar.** Lo que el asistente propone y el arquitecto aún no aceptó se marca `[Propuesta]` en línea hasta el cierre.
10. **Archivos puntuales, como el libro.** `step-1.md`, `it-N.md` y los ADR terminan en los documentos: se escriben cortos, como los casos de estudio. Antes de escribir en ellos, seguir "Cómo se escribe cada paso" de `references/templates.md`.
11. **Respuestas puntuales.** Máximo dos preguntas por turno (los dos ítems del bloque "Necesito que decidas" de `responses.md`), cada una con una propuesta concreta. Una elección entre alternativas va sola en su turno. Sin explicar ADD salvo que lo pidan.

## Lecturas obligatorias

Al llegar a cada momento, se lee su archivo antes de responder (si en esta sesión ya se leyó y no cambió, no se vuelve a leer):

| Momento | Archivo |
|---------|---------|
| Primera respuesta | `../start/references/responses.md` |
| Paso 1 de una ronda | `references/step-1.md` |
| Escribir en `step-1.md`, `it-N.md`, `kanban.md` o un ADR | `references/templates.md` |
| Paso 4: filtrar alternativas, análisis más profundo o prototipo | `references/step-4-methods.md` |
| Paso 6: vistas y diagramas | `references/views.md` |
| Iteración 1 de un sistema existente (entender lo que hay) | `references/existing-system.md` |

## Contrato

- **Lee:** `architecture/add/1-business-case/business-case.md`, `architecture/add/2-requirements/requirements.md`, `architecture/add/3-design-process/` (incluidas `adr/` y `views/`), `sources/` (con `sources/questions.md`) y, si existe, `architecture/ddd/` (el Event Storming del plugin `ddd`, solo lectura; en proyectos con la `ddd` 0.1.0, `domain/`).
- **Escribe:** `architecture/add/status.md`, `architecture/add/3-design-process/` (rondas, iteraciones con su `analysis/`, `adr/`, y `views/` solo al cerrar una iteración), `sources/questions.md`.
- **No toca nunca:** `business-case.md` ni `requirements.md` (si un driver tiene que cambiar, se dice y se cambia con `drivers`), las iteraciones cerradas y sus fotos (salvo las excepciones de `start/references/changes-after-approval.md`), el contenido de un ADR aprobado (solo su línea de estado cuando otro lo reemplaza), `architecture/add/5-documents/`.
- **Devuelve al orquestador:** ronda, iteración, paso, drivers que avanzaron y, al cerrar, un resumen de máximo cinco líneas.

Los formatos de todos los archivos están en `references/templates.md`; la correspondencia decisión → vista → skill de estilo y la verificación visual, en `references/views.md`. Leerlos antes de escribir el archivo o dibujar la vista correspondiente.

## Revisar qué existe

1. Leer `business-case.md` y `requirements.md`. Si la sección 2 no está aprobada, detenerse y decir que primero hay que cerrar los requisitos del sistema.
2. Leer `architecture/add/status.md` y los encabezados de `step-1.md` e `it-N.md`, y correr `python3 <carpeta de start>/scripts/check_add.py estado` (regla del plugin: compara `status.md` con los encabezados y busca IDs citados que no existen). Si no coinciden o hay un `ERROR`, aplicar `../start/references/recovery.md`.
3. Retomar donde está: el paso 1 en borrador, la iteración abierta en su paso, o proponer la siguiente iteración de la hoja de ruta.
4. Si `business-case.md` o `requirements.md` tienen cambios posteriores a la aprobación que aún no se atienden en el diseño (columna "Se atiende en" vacía o con una iteración futura), decirlo en una línea: entran como drivers de la próxima iteración o de una ronda nueva.

## Paso 1: revisar las entradas (una vez por ronda)

**Antes de proponer cualquier parte del paso 1, leer `references/step-1.md`** y seguirlo: ahí está cómo se propone cada parte y su cierre.

Produce `round-R/step-1.md` y `kanban.md`. Se decide, en este orden y con propuesta del asistente: propósito del diseño, tipo de sistema, drivers del diseño (primarios, escenarios elegidos, restricciones y preocupaciones), **prioridad de cada driver** (ninguno sin prioridad), criterio de "completamente abordado", hoja de ruta (cada iteración con su objetivo y sus drivers) y tablero con todos los drivers en "No abordado". Desde la segunda ronda, además, los drivers que no quedaron completos en la anterior. Cierra con una aprobación explícita.

**El paso 1 se conduce en tres turnos, no en una sola respuesta**, cada uno con la línea principal "**Paso 1 · <tema>:**" de `responses.md` y como máximo dos preguntas:
1. Propósito del diseño, tipo de sistema y casos de uso primarios.
2. Drivers elegidos y la prioridad de cada uno.
3. Criterio de "completamente abordado" y hoja de ruta (con el tablero).

Cada una de las tres partes se confirma como decisión ("¿Quedan estas prioridades?"), no como aprobación. Con las tres partes decididas, se muestra el cierre del paso 1 ("**Paso 1 listo para aprobar:**"), con su aprobación sola en el bloque; abrir la iteración 1 se propone en la respuesta a esa aprobación.

## Iteraciones (pasos 2 a 7)

**Drivers sin prioridad.** Si el tablero viene de una versión anterior y tiene drivers sin prioridad ("—"), antes de abrir la iteración se proponen sus prioridades con su razón, se aprueban como cambio del paso 1 (el valor nuevo en `step-1.md`; la fecha y el motivo en `round-R/log.md`) y se actualiza el tablero con su línea de avance.

**Abrir una iteración** solo si el paso 1 de la ronda está aprobado y no hay otra abierta: crear `architecture/add/3-design-process/round-R/it-N/it-N.md` con su encabezado (`status: abierta`, `step: 2`, en el formato de "Encabezado de `step-1.md` e `it-N.md`" de `references/templates.md`: comentario oculto y líneas de estado, decisiones y pasos, nunca YAML), actualizar `status.md` y empezar el paso 2. Cada paso se escribe en su sección de `it-N.md` antes de pasar al siguiente, y el encabezado (`step` y las líneas visibles) se actualiza.

**Git al empezar y al cerrar cada paso (regla del plugin).** El plugin nunca hace commit (ver «Reglas» en `start`). Antes de cambiar el primer archivo de un paso, y al cerrarlo, corre `python3 <carpeta de start>/scripts/check_add.py git`. Si hay cambios sin confirmar, una línea en la respuesta: «La carpeta de la iteración tiene N cambios sin confirmar en git; conviene que hagas commit antes de seguir» (al empezar) o «… N cambios de este paso sin confirmar» (al cerrar). Los borradores (`drafts/`) se cuentan aparte. No se espera respuesta: el arquitecto decide cuándo hace commit.

### Paso 2: establecer el objetivo de la iteración (CK24 §4.2.2; CK16 §4.3.2.1)

- El asistente propone el objetivo según la hoja de ruta y el tablero, y dice de qué tipo es: un driver importante, un conjunto de drivers similares o un conjunto de drivers relacionados.
- **El objetivo dice qué se busca lograr, no cómo ni con qué resultado.** Se usa el objetivo de la hoja de ruta ("Identificar estructuras para la funcionalidad primaria"); no se le agregan los pasos del método ni lo que resultará (el modelo de dominio, los objetos del dominio, cómo se reparten en módulos).
- **Los drivers propuestos son los ya aprobados para esta iteración:** los de la hoja de ruta de `step-1.md` y los que el tablero aprobado al cerrar una iteración anterior le asignó (la columna de notas de cada driver en `kanban.md` y la columna "Se atiende en" del backlog, cuando nombran esta iteración). Antes de proponer, se revisan las dos fuentes.
  - **Revisión automática (regla del plugin).** Después de escribir el paso 2 en `it-N.md` y antes de mostrarlo, correr desde la raíz del proyecto `python3 <carpeta de start>/scripts/check_add.py paso2`. Cada `ERROR` se corrige antes de responder. Cada `REVISAR` se resuelve así: si el driver sí entra, se agrega al paso 2; si no, se muestra como alerta con su razón en una línea. El script no decide nada; si no corre, se sigue con la revisión manual y se dice en una línea.
  - Los que vienen del tablero se dicen como hecho, en una línea de la respuesta ("Del cierre de la iteración 1 entran en parte: QA-11 Registro de una recepción, CON-2 Equipo y plazo y CRN-5 Costo de operación"), no en "Lo que hice", y se anotan en la bitácora (`it-N/log.md`) como cambio a la hoja de ruta con su fuente; en `it-N.md` solo aparecen en la lista de drivers del paso 2, con "(solo <qué parte>)" si entran en parte.
  - Si el asistente cree que debería entrar otro que no está en ninguna de las dos fuentes (una preocupación nueva, un escenario relacionado), no lo mezcla en la propuesta: lo muestra como alerta, con la razón en una línea, y lo pregunta en el bloque "Necesito que decidas". Solo entra si el arquitecto lo aprueba; entonces va a la lista del paso 2 y el cambio a la hoja de ruta se anota en `it-N/log.md`.
  - Si el paso 2 cambió después de escribirse (se agregaron o quitaron drivers), la respuesta muestra la línea "Drivers:" debajo de la tabla del paso 3, aunque se esté retomando, para que el arquitecto vea el objetivo completo antes de confirmar.
- Lista los drivers de la iteración agrupados por tipo: funcionalidad primaria, escenarios de calidad, restricciones y preocupaciones, solo con su ID y su nombre corto (CK16 §4.3.3.1). Si un driver entra solo en parte, se dice en pocas palabras qué parte.
- **Tamaño del objetivo** (CK24 §4.2.2): ni trivial ni sobredimensionado. Si el objetivo junta drivers que no se relacionan o que piden decisiones de niveles distintos, el asistente lo advierte y propone partirlo; si es tan pequeño que no produce una decisión de diseño, propone juntarlo con otro.
- **Orden de los pasos 2 y 3** (CK24 §4.2.2): al inicio de un sistema nuevo, o al desarrollar una arquitectura de referencia, a veces se elige primero el elemento (paso 3) y después los drivers. Se permite si el arquitecto lo pide; se registra igual en los dos apartados de `it-N.md`.
- El arquitecto confirma o cambia el objetivo y los drivers.
- **Pasos 2 y 3 en una sola respuesta** (regla del plugin): al abrir la iteración se proponen juntos el objetivo con sus drivers y los elementos a refinar, en pocas líneas y sin bloque "Necesito que decidas". La respuesta termina con "Si te parece, sigo con el paso 4; si quieres cambiar algo, dímelo." Un "sí", "sigue" o similar los da por confirmados a los dos. Solo se pregunta aparte si hay algo que de verdad necesita su decisión (un objetivo demasiado grande, un driver dudoso, un driver fuera de la hoja de ruta), y entonces sí va en el bloque.

### Paso 3: elegir los elementos a refinar (CK24 §4.2.3; CK16 §4.3.2.2)

- En la primera iteración de un sistema nuevo, el elemento es todo el sistema, a partir del diagrama de contexto (`architecture/add/1-business-case/diagrams/c4-context.drawio`), que se incluye en `it-N.md`.
- En las demás, los elementos de iteraciones anteriores que los drivers obligan a refinar (un contenedor, un módulo, una relación).
- En la iteración de funcionalidad primaria se refinan los módulos de **todas** las partes que dejó la estructura general (por ejemplo, la aplicación cliente y la aplicación servidor), porque la funcionalidad se reparte entre ellas (CK16 §4.3.3.2). Lo que es comportamiento detallado de una parte (validación en pantalla, trabajo sin conexión) se deja para la iteración de su atributo de calidad.
- **Tipo de refinamiento** (CK24 §4.2.3): descomponer un elemento en partes (de arriba hacia abajo), combinar elementos en uno (de abajo hacia arriba) o mejorar un elemento existente. En un sistema existente, antes de refinar hay que conocer cómo está construido.
- **Qué dice el paso 3, y nada más:** qué elementos se refinan, con qué tipo de refinamiento (descomponer, combinar o mejorar) y qué drivers del paso 2 lo exigen. Va en la misma respuesta del paso 2, en la tabla "Elemento | Refinamiento | Por qué", o en viñetas "**Elemento · Refinamiento:** por qué" si algún porqué pasa de unas 20 palabras ("Tabla o viñetas" de `start/references/responses.md`).
- **No dice en qué partes quedará cada elemento.** Los módulos, las capas, las pantallas o los componentes que resulten se deciden en el paso 4 (por ejemplo, la descomposición en módulos por capa de la iteración de funcionalidad primaria) y se instancian en el paso 5. Tampoco nombra tecnologías ni servicios del proveedor de nube. En la primera iteración, la descomposición se nombra como "en sus elementos principales", sin adelantar contenedores, capas ni protocolos (principio 8).
- **"Mejorar" dice cuál de los tres casos es:** completar decisiones que quedaron pendientes en una iteración anterior (y cuáles), cambiar algo ya decidido (y qué ADR o decisión cambia), o agregar un elemento nuevo a una estructura existente. Por ejemplo: "Mejorar: completar dos decisiones pendientes de la iteración 1". Un cambio a algo decidido se dice como tal, porque puede reemplazar un ADR.
- **En el "Por qué" van todos los drivers del paso 2 que exigen refinar ese elemento**, cada uno con su nombre corto, y si entra solo en parte, qué parte.
- **Un elemento entra solo si lo exige un driver aprobado en el paso 2.** Si el asistente cree que otro elemento debería refinarse (por ejemplo, el despliegue por una preocupación pendiente que no está en el objetivo), no lo agrega: lo dice como alerta y ofrece agregar el driver al objetivo de la iteración, que el arquitecto decide.

### Paso 4: elegir los conceptos de diseño (CK24 §4.4; CK16 §4.3.2.3)

Antes de mostrar cada decisión con alternativas, y después de registrarla, va la "Revisión de lo que entra al registro".

Conceptos: arquitecturas de referencia, patrones, tácticas, patrones de despliegue y componentes o tecnologías externas.

Antes de proponer, en la iteración de estructura general: revisar los casos de uso y las "Notas para el diseño (para el proceso de diseño)" de `requirements.md` para listar todos los elementos que la estructura necesita aunque su detalle llegue después (por ejemplo, un almacén para los archivos adjuntos, un archivo que se exporta, un sistema externo), y proponerlos como decisiones de esta iteración. Así ninguna vista sale incompleta.

En la iteración de funcionalidad primaria, las decisiones van en este orden (CK16 §4.3.3.3):
1. **Modelo de dominio inicial.** Si el proyecto ya tiene uno, se parte de él y solo se toma lo que dice qué se cumple; lo que dice cómo se hace se deja para la iteración que corresponda. Se busca en `architecture/ddd/event-storming.json` y su índice `event-storming.md` (en proyectos con la `ddd` 0.1.0, en `domain/`), y luego en los insumos. Al anunciar este paso se dice cuál se encontró y dónde, o que no hay ninguno (regla del plugin, 2.20.2). Si no hay ninguno, se pregunta antes de proponer: A, armar aquí un modelo inicial con las entidades principales y sus relaciones, sacadas de los casos de uso, como el libro (lo recomendado por defecto); o B, pausar el paso y hacer primero el Event Storming con el plugin `ddd` (conviene si el negocio es complejo), y retomar desde ese modelo. Si el plugin `ddd` no está en la sesión, solo se ofrece A. El plugin `add` nunca llama al plugin `ddd` por su cuenta.
2. **Objetos del dominio** que corresponden a los casos de uso primarios.
3. **Descomposición en módulos por capa**, en todas las partes del sistema (cliente y servidor).
4. **Frameworks y tecnologías** del servidor, del cliente y del acceso a datos. Antes de proponer, revisar en las iteraciones cerradas qué quedó decidido: si ya están, se dice en una línea; si solo se eligieron lenguajes, aquí se deciden.
5. Lo demás que pidan los drivers de la iteración (comunicación entre módulos, documentos, pendientes de despliegue).

Para cada decisión que el arquitecto no haya tomado:
1. Identificar los drivers que más pesan: primero los de prioridad alta, luego las restricciones, luego el resto.
2. Proponer 2 o 3 alternativas viables y compararlas en una tabla corta, alternativa × driver (✔ / ✘ / parcial, con una frase cuando haga falta), con ventajas y desventajas (CK24 tabla 4.1). Si hay diseño anterior en `sources/previous-design/`: una decisión anterior se puede proponer como alternativa solo si atiende un driver vigente de la iteración; si depende de algo que está en "Fuera de alcance" o de un supuesto que se quitó, no se propone. Al proponerla se dice que viene del diseño anterior, y el arquitecto elige entre al menos dos alternativas.
   - **Filtros, análisis más profundo y prototipo:** antes de comparar se descartan las alternativas que violan una restricción; si la tabla no basta o hay incertidumbre sobre una tecnología, **leer `references/step-4-methods.md`** antes de proponer cómo seguir.
3. Recomendar una, con su razón en una o dos líneas y su fuente (ver "Cada razón con su fuente").
4. **El arquitecto decide**, en una pregunta propia.
5. Registrar:
   - En `it-N.md`, una fila en la tabla "Decisiones de diseño y ubicación | Fundamentación y supuestos", con los drivers que atiende y las alternativas descartadas con su razón. Si el concepto es una táctica, se nombra como táctica con su atributo ("Táctica de fiabilidad: reintento"), con el nombre del catálogo de Bass, Clements y Kazman (2021).
   - Toda fila lleva sus alternativas descartadas («*Alternativas descartadas:*» con viñetas, cada una con su razón). Sin alternativas solo si una restricción la impone, y se nombra («Sin alternativa: la impone CON-x»). Una alternativa se argumenta en una sola fila; si otra decisión la necesita, remite a esa fila (regla del plugin, 2.19.0).
   - Si la decisión atiende en parte un driver que no está en el paso 2, se agrega a su lista con «(solo <qué parte>)» y se anota en la bitácora como cambio a la hoja de ruta; si hay que tocar `step-1.md`, se aplica `../start/references/changes-after-approval.md` (regla del plugin, 2.19.0).
   - Si hubo alternativas reales, un ADR en `architecture/add/3-design-process/adr/ADR-xxx.md` (numeración del proyecto, sin reutilizar números), y la fila cita su ID. El ADR dice quién decidió (el arquitecto o el equipo, con nombres) y la evidencia en que se apoya (drivers, visita, formato del cliente, pregunta respondida PA-xx). Lo descartado va en su sección de alternativas; las consecuencias son solo el efecto de lo elegido.

Reglas:
- Las decisiones organizacionales (proveedor de nube, tecnología que domina el equipo, convenios) se preguntan, no se deducen. Si son impuestas y no están en `requirements.md`, falta una restricción: decirlo y agregarla con `drivers` antes de seguir. **Si la pregunta no tiene respuesta** (regla del plugin), no se inventa un supuesto que la reemplace ("el equipo no domina nada"): la decisión que depende de ella se registra como **condicionada** ("se revisa al responder PA-xx") en la fila y en su ADR, y el driver que la pide no pasa de "Parcialmente abordado" mientras siga abierta.
- Si una decisión afecta una restricción de costo, **primero se buscan las fuentes de costo** (regla del plugin): `.source-text/index.md` y `sources/` (estimaciones, cotizaciones, facturas, observaciones de un revisor). Si hay una, se usa y se cita, y la comparación parte de ella. Solo si no hay, se estima. Cada alternativa lleva su costo de operación; si no se verificó con una fuente (por ejemplo, la calculadora del proveedor), se marca "estimación no verificada".
- **Costos con la misma vara** (regla del plugin): una alternativa no se descarta por un costo o un límite "sin verificar" si el de la elegida tampoco está verificado. Se verifican los dos o se dice que ninguno lo está.
- **Alojamiento** (regla del plugin): entre las alternativas va al menos una opción administrada de una nube principal (AWS, Azure o Google Cloud), en su versión más barata viable (sin lo que el sistema no pide, como NAT, balanceador o varias zonas), aunque se compare con una plataforma (PaaS) más simple.
- **Seguridad: lo propio es el último recurso** (regla del plugin). En identidad, secretos y cifrado, las alternativas incluyen el servicio administrado de la nube elegida (por ejemplo, Cognito o Entra ID; Secrets Manager o Key Vault) y el componente del framework (por ejemplo, ASP.NET Core Identity). Construirlo a mano (guardar contraseñas, recuperar acceso, cifrar) solo se propone si ninguna de esas opciones cumple una restricción, y se dice cuál.
- Si en `sources/` hay observaciones de un revisor sobre el mismo tema (por ejemplo, exceso de infraestructura o costo de una decisión del diseño anterior), mostrarlas junto a las alternativas antes de que el arquitecto decida.
- Una alternativa descartada debe ser una opción que un arquitecto consideraría de verdad, con su mejor versión (por ejemplo, una sola instancia con su propia recuperación, no una instancia sin respaldo).
- Una alternativa no trae decisiones escondidas. Si para describirla hace falta decidir otra cosa (por ejemplo, cómo se calcula un saldo o un total), se dice si eso ya está decidido o aprobado; si no, se separa como decisión propia.
- **Cada razón con su fuente** (regla del plugin). Cada "a favor", "en contra" y la razón de la recomendación dicen de dónde salen: un driver (con su ID), una fuente de `sources/` (entrevista, visita, documento), una pregunta respondida o un ADR. Un hecho del dominio sin fuente ("los errores en remisiones son comunes") se escribe como supuesto ("Supuesto: …") o se pregunta; nunca sostiene solo una recomendación. Un efecto que no está confirmado (por ejemplo, cómo cambia un reporte) se pone igual en todas las alternativas a las que afecta, como incertidumbre, y no a favor de una sola. Así la misma pregunta, con las mismas fuentes, lleva a la misma recomendación. Lo que un proveedor ofrece o cobra (un servicio, una capacidad, un nivel gratuito, un precio) se cita con su documentación y la fecha de consulta; si no se verificó, se marca «sin verificar» y no decide entre alternativas (regla del plugin, 2.19.0).
- **Una decisión de diseño no cambia un requisito por dentro** (regla del plugin). Si una alternativa necesita agregar o cambiar un caso de uso, escenario o restricción ya aprobados, se separan dos preguntas: si se propone el cambio del requisito (se trata con `../start/references/changes-after-approval.md`, "Cambiar una sección aprobada") y la decisión de diseño, que espera o se toma condicionada a ese cambio. Nunca van en el mismo ítem de "Necesito que decidas".
- Cada patrón o táctica se nombra con su catálogo de origen en el ADR (por ejemplo, Fowler, 2002, para Domain Model y Transaction Script; Bass, Clements y Kazman, 2021, para las tácticas). En la conversación basta su nombre y qué hace, en palabras simples.
- Las restricciones normativas se revisan obligación por obligación, no solo por tema.

### Paso 5: instanciar elementos, asignar responsabilidades y definir interfaces (CK24 §4.5 y §4.6; CK16 §4.3.2.4)

Antes de mostrar la propuesta, y después de registrarla, va la "Revisión de lo que entra al registro". La tabla se escribe en nivel de arquitectura (`references/templates.md`, "Cómo se escribe cada paso").

- El asistente propone cómo se concretan los conceptos del paso 4 en este sistema: qué elementos se crean, qué responsabilidades tiene cada uno y cómo se relacionan. El arquitecto confirma o ajusta. Se registran en la tabla "Decisiones de instanciación | Fundamentación" de `it-N.md`.
- **Cómo se instancia depende del tipo de concepto** (CK24 §4.5.1): una arquitectura de referencia se personaliza (se agregan o quitan elementos); un patrón se adapta (cuántos elementos, con qué responsabilidad y cómo se conectan); un patrón de despliegue fija réplicas, balanceo, ubicación y los recursos del proveedor de nube; una táctica necesita otro concepto que la haga realidad (un patrón, un componente externo o una solución propia), y se dice cuál; un framework se asocia a un módulo o se configura.
- **Responsabilidades con alta cohesión y bajo acoplamiento** (CK24 §4.5.2): cada elemento con un conjunto limitado de responsabilidades, sin conocer los detalles internos de otros.
- **Propiedades de los elementos** (CK24 §4.5.2), cuando pesan en un driver: opciones de configuración, manejo del estado, recursos o características del nodo.
- **Relaciones** (CK24 §4.5.3), cuando pesan en un driver: si la comunicación es síncrona o asíncrona, si pasa por la red, con qué protocolo y cuánta información.
- **Interfaces.** Se identifican en este paso, pero se registran en el paso 6, como en el libro: *"si bien las estructuras e interfaces se identifican en esta etapa del método, se capturan en la siguiente"* (CK16 §4.3.3.4). En la iteración de estructura general normalmente es pronto para definir interfaces (CK16 §4.3.2.4): solo se nombran los sistemas externos con los que se comunica el sistema y cómo (protocolo), sin tabla de métodos. Las firmas detalladas se dejan para el diseño de interacción de elementos.
- **Preocupaciones nuevas.** Si al instanciar aparece una preocupación que no estaba (por ejemplo, el acoplamiento entre módulos), se registra con el siguiente ID libre (CRN-x) en `it-N.md` y en `kanban.md`, en "No abordado" (CK16 §4.3.3.4). Al cerrar la iteración se avisa que falta agregarla a `requirements.md` con `drivers`.

### Paso 6: bocetar vistas y registrar las decisiones (CK24 §4.7; CK16 §4.3.2.5)

1. Decir qué vistas cambian por las decisiones de los pasos 4 y 5 y cuáles no (correspondencia en `references/views.md`). Si ninguna cambia, decirlo y no dibujar. Si cambia la vista de componentes, proponer antes qué módulos son principales y confirmarlo con el arquitecto (regla 0 de `c4/references/components.md`). Vale también al **actualizar** la vista vigente: si detalla módulos de soporte, se rehace con la regla 0, no se conserva su estructura anterior, y se dice en una línea.
2. Por cada vista que cambia: copiar la vigente de `architecture/add/3-design-process/views/` (si existe), con su `<nombre>.spec.json`, a `architecture/add/3-design-process/round-R/it-N/diagrams/`, trabajarla ahí con su skill de estilo, verificarla visualmente y mostrarla. El arquitecto pide ajustes hasta quedar conforme. **No se copia nada a `views/` en este paso.**
3. Completar en `it-N.md`: la lista de vistas con su imagen, la tabla "Elemento | Nombre en el código | Responsabilidad" (CK24 figura 4.6, con la columna del código como regla del plugin: esta tabla fija el nombre en español y el nombre en el código de cada elemento, `../start/references/diagrams.md`, "Idioma") y, si hay relaciones nuevas, la tabla "Relación | Descripción".
4. **Interfaces** identificadas en el paso 5 (CK16 §4.3.3.5): para los casos de uso primarios de la iteración, un diagrama de secuencia cuyos mensajes entre elementos son operaciones (reglas en `c4/references/sequence.md`) y, debajo, la tabla "Operación | Nombre en el código | Descripción" agrupada por elemento, con las operaciones que salen de esa secuencia y su descripción en lenguaje natural. **Escrituras en dos almacenes (regla del plugin):** si una secuencia escribe en dos almacenes distintos (por ejemplo, la base de datos y el almacenamiento de archivos), se revisa qué queda huérfano o inconsistente si falla la segunda escritura. Si el diseño no lo resuelve (orden de las escrituras, compensación o limpieza), va como alerta en la respuesta, con la decisión para el arquitecto.
5. Antes de registrar, si la vista ya existía (en `views/` o en la iteración), `check_drawio.py --diff <anterior> <nuevo>` lista los textos que cambian; nada que pierda información se aplica sin la tabla aprobada por el arquitecto (`../start/references/diagrams.md`, "Los textos de una vista no se reescriben sin aprobación"). Después, cada vista pasa `check_drawio.py` sin ERROR (o con la excepción aceptada en su spec) y las tablas van por la "Revisión de lo que entra al registro" contra las vistas. Las reglas de letra y estilo están en `../start/references/diagrams.md`, "Una vista, una página; el estilo manda"; partir o reacomodar una vista se le pregunta al arquitecto.
6. En este paso no se toman decisiones nuevas: se registran las de los pasos 4 y 5.

### Paso 7: analizar el diseño y revisar el objetivo (CK24 §4.8; CK16 §4.3.2.6)

1. **Tablero.** Mover cada driver de la iteración a "No abordado", "Parcialmente abordado", "Completamente abordado" o "Descartado" según el criterio del paso 1, con una frase que lo justifica. **"Completamente abordado" exige que las decisiones cubran la respuesta y su medida** (regla del plugin): si la medida queda "por confirmar al construir", "por medir" o depende de una pregunta abierta, el driver queda "Parcialmente abordado" y la frase dice qué falta. La tabla de la iteración en `it-N.md` lista **todos** los drivers del tablero, salvo los que quedaron completamente abordados en una iteración anterior, que se eliminan de la tabla (CK16 §4.3.2.6 y §4.3.3.6). Los que no avanzaron van en "No abordado" o en su estado anterior con "No se han tomado decisiones relevantes", y si ayuda, la razón en pocas palabras ("falta identificar los elementos del caso de uso asociado"). Un driver nuevo de la iteración (por ejemplo, una preocupación que surgió) entra a la tabla y al tablero. En las tres columnas de estado va solo el ID del driver ("UC-02", no su nombre), como en el libro; la cuarta columna dice qué se decidió. Las filas van en el orden del libro: primero los casos de uso, luego los escenarios de calidad, las restricciones y las preocupaciones (UC, QA, CON, CRN), cada grupo por número. Antes de la tabla, una o dos frases sobre lo que logró la iteración. `kanban.md` queda con el estado actual de todos.
2. **Recorrido del modelo de datos**, si la iteración cambió el modelo de datos: seguir un caso real del dominio (preferiblemente de `sources/`) paso a paso, con las entidades que se crean o cambian y los cálculos con cifras; marcar lo que el modelo no permite representar, con una propuesta de ajuste. Se guarda en `it-N/analysis/walkthrough-<case>.md`. Un hueco que requiere decisión vuelve al paso 4 de la misma iteración; una regla del dominio que nadie sabe va a `sources/questions.md`.
3. **Revisión del objetivo:** una o dos frases sobre si se logró y qué queda para las siguientes iteraciones.
4. **Revisión independiente** (CK24 §4.2.7: idealmente la revisa alguien distinto al autor): ofrecer, antes de pedir la aprobación, una revisión del diseño de la iteración contra sus drivers por alguien que no participó en ella: una persona del equipo o, si la herramienta lo permite, un agente nuevo que solo lea `it-N.md`, los ADR nuevos, las vistas y los drivers. El arquitecto decide si se hace. Sus hallazgos se muestran junto al resumen de cierre; los que no se resuelven en la iteración pasan al backlog del tablero.
5. **Riesgos** (regla del plugin, 2.20.0): revisar lo que la iteración dejó como desventaja aceptada en sus ADR («En contra», «se acepta»), sus supuestos sin validar y su backlog, y proponer los riesgos nuevos para `architecture/add/3-design-process/risks.md` (formato en `references/templates.md`). Un riesgo es algo que puede salir mal, no algo por decidir: si comparte fuente con una fila del backlog, remite a ella sin copiar su texto. Cada uno lleva probabilidad e impacto (alta, media o baja) y una respuesta (mitigar, aceptar o vigilar), cada valor con su razón. Se escriben en `it-N/drafts/risks-proposal.md`, con el formato de `risks.md`, **antes de mostrarlos** (ver "Propuesta del cierre en borrador"), y pasan por la "Revisión de lo que entra al registro" con el resto del paso 7. Cuando el arquitecto los acuerda, se aplican a `risks.md` (ver "Acordar una parte"). Un riesgo que una iteración resuelve se marca «Cerrado en la iteración N» con lo que lo cerró; no se borra.
6. **Backlog arquitectónico** (CK24 §4.8.1): actualizar la sección "Backlog" de `kanban.md` con lo que la iteración dejó pendiente y no es un driver: prototipos por hacer, hallazgos de revisiones, conocer partes de un sistema existente, revisar diseños parciales anteriores, huecos del diseño. Las preocupaciones nuevas no van aquí: van al tablero como drivers (paso 5).

## Cerrar la iteración

**Propuesta del cierre en borrador (regla del plugin, 2.20.0).** Todo cambio que el paso 7 propone para aprobar no se queda solo en la conversación: antes de mostrarlo se escribe en `it-N/drafts/`, con una línea en `it-N/log.md`. Incluye los ajustes que pida el arquitecto antes del cierre, en cualquier archivo (`it-N.md`, un ADR, `risks.md`, `step-1.md`, las secciones 1 y 2, `sources/questions.md`). Escribir en el borrador no es aplicar: si el arquitecto pide «sin escribir» o «sin aplicar», se escribe igual en el borrador y no se toca el diseño. Los riesgos nuevos van en `risks-proposal.md` (formato de `risks.md`); las filas del backlog que se agregan o cambian (completas, con su antes y después), las líneas que se agregan a los ADR de la iteración, los ADR que se retiran, los ajustes (cada uno con su antes y después) y las notas (los `REVISAR` aceptados) van en `close-proposal.md`, una sección por parte. **Cada parte dice a qué archivo va** (`risks.md`, `kanban.md`, un ADR, el archivo del ajuste o `it-N/log.md` para las notas); una parte sin destino no se escribe. Cada ajuste que pida el arquitecto se escribe en el borrador antes de volver a mostrarlo. Si la sesión se corta, al retomar se sigue desde ahí, sin rehacer la propuesta; nada se reescribe de memoria.

**Aprobar el borrador lo aplica completo; no cierra la iteración.** Con una sola frase («apruebo el borrador») se aplican todas sus partes de una vez. Solo si el arquitecto nombra una parte («apruebo los riesgos») se aplica esa sola. Cada parte va a su archivo tal cual está en el borrador: los riesgos a `risks.md` (global, no es de la iteración), las filas a `kanban.md`, las líneas y los retiros a los ADR, cada ajuste a su archivo (los de `step-1.md` y de las secciones 1 y 2 siguen `references/changes-after-approval.md` de `start`), las notas a `it-N/log.md`. Luego se quita esa parte del borrador, se borra el archivo que quede vacío y la carpeta `drafts/` si queda vacía, siempre con `python3 <carpeta de start>/scripts/clear_drafts.py <ruta de drafts/> [archivo…]` y nunca con `rm`, que la herramienta puede tener bloqueado; y se anota en `it-N/log.md`. No queda nada manual para el arquitecto. Acordar no cierra nada: `it-N.md`, `status.md`, `views/` y el estado de los ADR solo cambian con la aprobación del cierre. La aprobación de una parte nunca se toma como aprobación del cierre: el cierre se aprueba con «apruebo el cierre» o con «apruebo» como respuesta a la pregunta del cierre; si hay duda, se pregunta.

1. Verificar el criterio de cierre (abajo) y correr `python3 <carpeta de start>/scripts/check_add.py cierre` (regla del plugin): revisa la tabla del paso 7 contra `kanban.md`, que cada decisión de los pasos 4 y 5 cite un driver, que existan los ADR citados, que ningún driver quede "Completamente abordado" con la medida pendiente, que no se trate como existente una vista que no existe y que las vistas sean posteriores a los ADR de la iteración. También vuelve a correr las revisiones de los pasos 4 y 5 (tamaño de la decisión y de la fundamentación, número de filas del paso 5, nombres de métodos, fuentes). Cada `ERROR` se corrige antes de pedir la aprobación. Cada `REVISAR` de los pasos 4 y 5 **bloquea el cierre** (regla del plugin): se corrige, o el arquitecto lo acepta en una línea que se anota en la bitácora de la iteración (`log.md`). Los demás `REVISAR` se corrigen o se dicen en el resumen.
   **Vistas al día (regla del plugin).** Antes de pedir la aprobación, recorrer cada vista de `it-N/diagrams/` contra lo que cambió en la iteración: las operaciones del paso 5, los ADR y los ajustes de revisiones. Se revisan las cajas (nombre y descripción) y no solo las flechas, y también `development-view.md`. Lo que no cuadre se corrige en su `spec.json` y se regenera. El resultado va en una línea del resumen ("Vistas al día: revisé las 6 vistas y 7 secuencias; corregí X" o "sin cambios"). Los avisos de `check_drawio` que queden se dicen, no se callan.
2. Mostrar el resumen de máximo cinco líneas: objetivo, decisiones con sus ADR, vistas que cambiaron, drivers que avanzaron, y preguntas abiertas que la afectan. Debajo, la tabla de los riesgos nuevos que se proponen para `risks.md` (paso 7, «Riesgos»), o «Riesgos nuevos: ninguno».
3. **Dos aprobaciones distintas, en dos respuestas** (regla del plugin, 2.20.0). Mientras `it-N/drafts/` tenga algo, la pregunta es solo «¿Apruebas el borrador? Esto aplica los riesgos, el backlog y las líneas de los ADR; no cierra la iteración». La pregunta del cierre se hace **después**, en otra respuesta, cuando `drafts/` ya está vacío: «¿Apruebas el cierre? Esto cierra la iteración N». Nunca se juntan en una sola pregunta. Solo cuenta un "apruebo" o equivalente claro.
4. Con la aprobación, en este orden:
   1. Copiar las vistas de `it-N/diagrams/` a `architecture/add/3-design-process/views/`, con sus `<nombre>.spec.json` (y sus PNG a `views/images/`). Escribir en `it-N/diagrams/README.md` una línea (regla del plugin): "Foto de la iteración N al cerrarse (AAAA-MM-DD). No se modifica. Las vistas vigentes están en `../../../views/`."
   2. Quitar las marcas `[Propuesta]` de lo aceptado en `it-N.md` y en los ADR nuevos; los ADR nuevos pasan a `Estado: aprobado`.
   3. Encabezado de `it-N.md`: `status: cerrada`, fecha de cierre.
   4. Actualizar `kanban.md` y `status.md` (iteración en curso: ninguna; iteraciones cerradas + 1).
   5. Marcar en `risks.md` los riesgos que la iteración cerró. (El borrador ya se aplicó con su propia aprobación; si `drafts/` no está vacío, no se cierra.)
5. Terminar la respuesta con el bloque "Necesito que decidas" (`responses.md`, "Cierres"), siempre con estos dos puntos:
   1. **Documentos v<versión>**: generarlos ahora o después. Si algo del diseño pide esperar (por ejemplo, un costo sin verificar), se dice aquí con su recomendación; nunca se omite la pregunta.
   2. **Lo siguiente**: abrir la próxima iteración de la hoja de ruta (número, objetivo y drivers) o terminar el diseño de la ronda. Se muestra la línea de avance del tablero tal cual ("Drivers completos: X de Y · de prioridad alta: a de b") y se aplica el criterio del libro (CK24 §4.8.2 y §4.2.8): la ronda idealmente termina cuando la mayoría de los drivers, o al menos los de prioridad alta, están completamente abordados, y la decisión se guía por el riesgo que queda. El asistente recomienda una opción con su razón; **el arquitecto decide** cuándo termina la ronda. Los drivers que queden sin completar pasan al paso 1 de la ronda siguiente, si se abre.

   No se abre la siguiente iteración ni se generan documentos en la misma respuesta del cierre: se espera la respuesta del arquitecto.

   **Sesión nueva para la próxima iteración.** Cuando el arquitecto decide abrir la siguiente, antes de abrirla se le sugiere en una línea empezar una sesión nueva (o `/clear`) y decir "retomemos la arquitectura": el plugin retoma desde `status.md` y la conversación de la iteración anterior deja de viajar en cada llamada. Si prefiere seguir en la misma sesión, se sigue.

**Terminar la ronda.** Si el arquitecto decide terminarla: escribir en `architecture/add/status.md` la línea `Diseño de la ronda R: terminado (AAAA-MM-DD)` y en el encabezado de `kanban.md` "ronda terminada". Los drivers que no quedaron completos siguen en el tablero con su estado; si se abre una ronda nueva, su paso 1 propone traerlos (CK24 §4.8.2).

Si el arquitecto descarta la iteración, se borra su carpeta y se quita lo que ya se aplicó al acordar sus partes: sus filas de `risks.md` (columna «Iteración») y las filas del backlog que agregó, según `it-N/log.md`. Nada más cambia.

## Decisiones que surgen al dibujar

Si en el paso 6 o en el recorrido del paso 7 falta algo que no se decidió (un servicio, una red, un proyecto compartido, una regla de datos):
1. Decirlo en una línea: qué falta y en qué vista o paso apareció.
2. Volver al paso 4 de la **misma iteración**, decidir con su método y continuar desde ahí. La iteración sigue abierta, así que no es un cambio después de aprobar.
3. Si lo que falta es un driver, decirlo: se agrega con `drivers` y entra al tablero.

## Bitácora (regla del plugin)

Cada iteración tiene dos archivos: `it-N.md`, con el diseño tal como está (es lo que va al Word y lo que el arquitecto lee), y `it-N/log.md`, con su historia. El paso 1 de la ronda tiene la suya en `round-R/log.md`.
- **Va en la bitácora:** cambios a la hoja de ruta, drivers que entran en parte, ajustes y renumeraciones de drivers, prioridades aprobadas con su fecha, retornos al paso 4, correcciones, y quién decidió cada cosa y cuándo. Formato en `references/templates.md`.
- **Va en `it-N.md` y `step-1.md`:** solo el valor vigente ("QA-07 (solo la captura)"), nunca "antes era…", fechas de cambios ni "decisión del arquitecto".
- Al retomar, basta `status.md` e `it-N.md`; la bitácora se lee solo cuando hace falta saber por qué cambió algo.
- **Proyectos anteriores a la 2.17.** Si `check_add.py estado` avisa que un archivo "tiene historia que va en la bitácora", se propone en la primera respuesta de la sesión, con una sola aprobación: pasar cada párrafo de historia de `step-1.md` y de cada `it-N.md` a su `log.md`, como líneas fechadas, dejando en el diseño solo el valor vigente. Vale también para iteraciones cerradas, porque cambia el formato, no el diseño: ninguna decisión, driver ni estado cambia. En la misma propuesta, quitar del control del documento las filas que solo cambiaron la presentación o que nombran el plugin. Después se regeneran los dos documentos con la misma versión.

## Revisión de lo que entra al registro (regla del plugin)

El libro recomienda que el diseño lo revise alguien distinto del autor (CK24 §4.2.7). El plugin adelanta esa revisión a todo lo que entra al registro: pasos 2 a 7 de `it-N.md`, **también el texto que redacta el arquitecto** (su objetivo, sus filas, su análisis). No reemplaza el análisis del paso 7.

- **Texto del arquitecto:** pasa por el mismo revisor. Sus hallazgos se le muestran a él; su texto nunca se corrige sin decírselo.
- **Paso 6:** el revisor compara las tablas de elementos y relaciones con las vistas (nombres, flechas, qué viaja y con qué protocolo), corre `check_drawio.py` y `check_drawio.py --diff` contra la versión anterior. Una excepción de letra aceptada (`"min_pt_aceptado"` en el spec) no es un hallazgo; un texto por debajo de ella, sí.
- **Siempre informa qué comprobó**, aunque no encuentre nada (una línea: "Revisé <qué>; sin hallazgos").

Los pasos 4 y 5 siguen además el orden de abajo, con sus fotos de `check_add.py`.

**Orden en los pasos 4 y 5**, cada vez que se va a mostrar una decisión con alternativas del paso 4 o la propuesta del paso 5:
1. Escribirla en `it-N.md` y correr `python3 <carpeta de start>/scripts/check_add.py paso4 --foto` (o `paso5 --foto`). La foto guarda lo que la revisión no puede borrar.
2. Pasarle al agente `design-reviewer` del plugin el texto de la propuesta, los IDs de los drivers con su nombre corto, un índice de los ADR (id, título, decisión, alternativas descartadas) y las decisiones ya tomadas en la iteración. Nada de archivos completos. Devuelve hasta 5 hallazgos, cada uno con su tipo. **Sin agentes** (por ejemplo, en Copilot CLI): la skill lee `../../agents/design-reviewer.md` (ruta desde la carpeta de esta skill; en el plugin, `agents/design-reviewer.md`) y se hace ella misma esas preguntas. Si no encuentra el archivo, lo dice en una línea; nunca sigue como si hubiera revisado.
3. Aplicar los hallazgos en `it-N.md` (tabla de abajo) y correr `check_add.py paso4` (o `paso5`). Compara con la foto: si falta una decisión, un elemento o una asignación, es ERROR y se repone. También avisa de fuentes que faltan, algo que un ADR descartó, responsabilidades en dos elementos, relaciones sin forma de comunicación, citas del libro que no están en el plugin y supuestos sin su pregunta.
4. Mostrar la propuesta. **La tabla del chat se copia de `it-N.md`**, no se redacta aparte.

**Qué se hace con cada tipo de hallazgo:**

| Tipo | Qué hace la skill |
|------|-------------------|
| Forma | Lo corrige sola y lo dice en "Lo que hice" |
| Sin fuente | Pone la fuente si existe; si no, escribe "Supuesto: … (PA-x)" en la misma fila, con su pregunta abierta en `sources/questions.md` (se agrega si no existe). No borra la fila |
| Duplicado, Escondida, Alternativa | No lo resuelve. Si es un concepto de diseño nuevo, vuelve al paso 4 (abajo); si no, la fila queda "pendiente de decisión" y se le pregunta al arquitecto |
| Choque | Siempre al arquitecto, nunca se corrige solo |

- **Nunca se borran filas** ni se quita lo que la respuesta ya decía (lo registrado, lo que quedó completo). Lo que falta por decidir queda en su fila como "pendiente de decisión". Una fila pendiente impide marcar su driver como "Completamente abordado" al cierre (`check_add.py cierre`).
- **Máximo dos preguntas** en "Necesito que decidas". Si los hallazgos dejan más decisiones, se muestran las dos más importantes y el resto va al backlog del tablero (`kanban.md`) como "pendiente de decisión", con una línea en la respuesta.
- **Ningún hallazgo queda sin destino** (regla del plugin, 2.19.0). Cada uno termina en una de cuatro: corregido, pregunta en "Necesito que decidas", "pendiente de decisión" en el backlog del tablero, o aceptado porque el arquitecto ya lo pidió así (se cita su pedido). La línea de "Lo que hice" dice cuántos fueron a cada una.
- **Volver al paso 4.** Si en el paso 5 aparece un concepto de diseño nuevo (por ejemplo, un componente compartido), se vuelve al paso 4 dentro de la misma iteración: el encabezado de `it-N.md` vuelve a `step: 4`, `status.md` también, y `it-N/log.md` anota "Retorno desde el paso 5: <motivo>"; el paso 4 suma la decisión con sus alternativas, costos y ADR. Una sola vuelta por iteración: un segundo concepto nuevo queda "pendiente para la iteración siguiente" en el backlog del tablero.
- **En "Lo que hice"**, una línea: "El revisor revisó <qué>; encontró N; corregí X; te dejo Y para decidir". Si encontró 0, la misma línea con "sin hallazgos".

## Revisar una decisión de una iteración cerrada

Una iteración cerrada no se edita (salvo las excepciones de `start/references/changes-after-approval.md`). Para cambiar una de sus decisiones se abre una **iteración nueva** cuyo objetivo es revisarla:
- El paso 2 nombra la decisión, la iteración de origen y el motivo.
- El ADR nuevo dice "Reemplaza a ADR-00x"; en el ADR anterior solo cambia su línea de estado a "Reemplazado por ADR-00y (AAAA-MM-DD)".
- Los drivers afectados vuelven a "Parcialmente abordado" en el tablero hasta que la nueva iteración los complete.

## Criterio de cierre

**Paso 1:**
- [ ] Propósito del diseño y tipo de sistema confirmados.
- [ ] Drivers elegidos por categoría, con la tabla de prioridad de los escenarios.
- [ ] Criterio de "completamente abordado" acordado.
- [ ] Hoja de ruta con objetivo y drivers por iteración.
- [ ] Tablero creado con todos los drivers elegidos y, si es una ronda nueva o un sistema existente, con las decisiones sin driver listadas.
- [ ] Desde la segunda ronda: motivo de la ronda y drivers cambiados identificados.

**Iteración:**
- [ ] Los pasos 2 a 7 están escritos en `it-N.md`, en orden, con sus tablas.
- [ ] Cada decisión cita los drivers que atiende; cada ADR tiene al menos 2 alternativas reales y la elegida la decidió el arquitecto en una pregunta propia.
- [ ] Las vistas que cambiaron están en `it-N/diagrams/`, verificadas visualmente (o marcadas "sin verificación visual"), con nombres idénticos a los de las tablas y de las vistas anteriores.
- [ ] El tablero refleja el estado de cada driver de la iteración con su justificación.
- [ ] Si cambió el modelo de datos, el recorrido está hecho y sus huecos resueltos o registrados.
- [ ] Las preocupaciones nuevas están registradas.
- [ ] Todos los elementos `[Propuesta]` fueron mostrados al arquitecto.

Si algo falla, decirlo en una línea y preguntar si se resuelve ahora o queda como pendiente anotado en la revisión del paso 7.

## Fuentes

- Cervantes, H., & Kazman, R. (2024). *Designing software architectures: A practical approach* (2.ª ed.). Addison-Wesley. Cap. 4 (CK24).
- Cervantes, H., & Kazman, R. (2016). *Designing software architectures: A practical approach*. Addison-Wesley. Cap. 4, caso FCAPS (CK16).
- Bass, L., Clements, P., & Kazman, R. (2021). *Software architecture in practice* (4.ª ed.). Addison-Wesley. Caps. 4–14 (catálogo de tácticas por atributo).
- Nygard, M. (2011). *Documenting architecture decisions*.
