# Diseño 2.21.0 — Registro de hechos para las secciones 1 y 2

Estado: propuesta para revisión del arquitecto · 2026-12-19
Backlog: 220 (nuevo). Regla del plugin: el libro dice qué entradas necesita el diseño, no cómo sacarlas de las fuentes del proyecto.

## 1. El problema

En el caso de prueba de consultoría, el caso de negocio y los requisitos tuvieron unos 60 cambios en dos días (35 y 25, según sus historiales). Por causa:

| Causa | Cambios, aprox. |
|---|---|
| Se atribuyó al cliente algo que no dijo, o que dijo distinto (una pregunta tomada como hecho, algo de SoftwareOne tomado como del banco) | 23 |
| Se agregaron drivers sin respaldo y después salieron (QA-05, QA-07, QA-08, QA-16; sesión, identidad y auditoría en la capa intermedia) | 8 |
| Cambiaron las reglas a mitad del trabajo (niveles, árbol con ISO, citas que entraron y salieron) | 7 |
| Ajustes legítimos del contenido | 20 |

La causa está en las reglas actuales del plugin (comprobado en los archivos):

- `start/references/sources.md`, punto 3: «Abrir solo lo que hace falta»: se lee por partes, para ahorrar, y se escapan cosas.
- `drivers/SKILL.md`, «Revisar qué existe», punto 4: «Pre-llenar con lo que digan los insumos»: se escribe la sección de una vez, sin clasificar antes quién dijo qué ni qué tipo de afirmación es.
- Nada obliga a que cada driver muestre de qué fuente sale, ni a que cada pedido del cliente termine en algún lugar.

## 2. Lo que no cambia (fidelidad al libro)

- El tablero: 1. Caso de negocio, 2. Requisitos del sistema, 3. Proceso de diseño, 4. Análisis, 5. Documentos.
- Los siete pasos de cada iteración. El paso 1, «Revisar entradas», sigue revisando los drivers aprobados en la sección 2.
- El formato de `business-case.md` y `requirements.md`: contexto, objetivos, actores, casos de uso, escenarios con sus seis partes, árbol de utilidad (atributo → refinamiento → escenario), restricciones, preocupaciones y supuestos.
- La importancia de los escenarios la dan los interesados (taller de atributos de calidad); mientras tanto queda provisional, como hoy.
- Lo que va al Word.
- **El formato de respuesta** (`start/references/responses.md`): toda respuesta de este trabajo, también la extracción y «lo esencial», lleva el estado (en qué sección y paso vas), una línea con el resultado, una tabla como máximo, las alertas y «Necesito que decidas» (dos ítems como máximo), en unas 15 líneas. El registro completo y cualquier detalle largo quedan en sus archivos, nunca en la respuesta.

## 3. Dónde entra en el flujo

| Parte del flujo | Qué cambia |
|---|---|
| 1. Caso de negocio | Empieza con el análisis de las fuentes: se arma el registro y el arquitecto confirma «lo esencial» en una respuesta. Después se escribe la sección desde el registro. |
| 2. Requisitos del sistema | Se escribe desde el mismo registro: cada caso de uso, escenario, restricción, preocupación y supuesto nombra sus filas. |
| Preguntas al cliente | Las filas de tipo pregunta o con una contradicción pasan a `sources/questions.md` como PA, con su fila. |
| 3. Proceso de diseño | Nada. Si llega una fuente nueva durante el diseño, sus filas entran al registro y el plugin dice qué drivers o decisiones toca; el cambio sigue `changes-after-approval.md`. |
| 4. Análisis y 5. Documentos | Nada. El registro no va al Word. |

## 4. El registro

Un solo archivo: `architecture/add/facts.md` (interno, no va al Word).

| Columna | Qué lleva |
|---|---|
| ID | H-01, H-02… No se reutiliza. |
| Fuente y ubicación | Archivo de `sources/` y minuto, página o sección; «arquitecto, fecha» si salió de la entrevista. |
| Quién | Rol (y nombre si la fuente lo da). |
| Frase | La oración completa, tal cual, que se entienda sola. |
| Tipo | pedido · hecho · restricción · pregunta · opinión · ejemplo · aceptación · propuesta del arquitecto. |
| Destino | Los códigos que respalda (UC, QA, CON, CRN, AS, objetivo), PA-n, «descartado: razón» o «pendiente». |
| Contradice | H-n, si choca con otra fila. |

Cómo se llena, según el proyecto:

- **Pocas fuentes:** la entrevista de hoy. Cada respuesta del arquitecto es una fila, de fuente «arquitecto».
- **Muchas fuentes** (reuniones, formatos, documentos): se recorre cada fuente completa, por partes, una sola vez. Una fila por afirmación que toca el sistema; la charla que no aporta no entra. Lo extraído queda en el registro, así que no se vuelve a leer la fuente en cada sesión.
- **Mejoras del arquitecto:** filas de tipo «propuesta del arquitecto». Son válidas y quedan como suyas, no del cliente.

## 5. Lo esencial

Antes de escribir la sección 1, una sola respuesta, con el formato de siempre: el estado, una línea («Encontré N hechos en M fuentes; estos son los esenciales»), una tabla con 10 a 15 filas (los pedidos y las restricciones explícitas del cliente, y las contradicciones) y «Necesito que decidas» con la confirmación. El arquitecto confirma, corrige o agrega. El resto queda en el registro, en su archivo.

## 6. Escribir desde el registro

- Cada driver nombra sus filas (en el texto, solo el código; las filas van en el registro, en su columna Destino).
- No entra ningún driver sin fila, salvo una propuesta del arquitecto. El plugin no «completa» el árbol con buenas prácticas por su cuenta: las propone, y entran solo si el arquitecto las acepta.
- Cada pedido del cliente termina en un destino: un driver, una PA o «descartado: razón».
- Si el proyecto usa una escala de respaldo (2.20.2), el nivel sale del tipo y de quién lo dijo, con la correspondencia que el proyecto fije una vez.

## 7. Revisión, sin revisor externo

- **En código** (`check_add.py registro`): códigos de las secciones sin fila en el registro; filas citadas que no existen; pedidos sin destino; fuentes nombradas que no existen.
- **Revisor interno:** un agente `drivers-reviewer`, como el `design-reviewer` de los pasos 4 y 5: con la mente en blanco, compara cada driver con sus filas (¿lo dijo quien se dice?, ¿es un pedido o una pregunta?, ¿falta algo de la fila?) antes de pedir la aprobación de la sección. Devuelve solo los problemas.
- El revisor externo queda para una auditoría al final, si se quiere.

## 8. Lo que desaparece

Nada: el `evidence.md` que se probó se quitó de la 2.20.2 antes de publicarla (decisión del arquitecto, 2026-12-19). Si un proyecto ya lo tiene, sus filas se pasan al registro.

## 9. Costo y límites

- Para el arquitecto: una aprobación más al principio («lo esencial»). A cambio, menos vueltas.
- Tokens: la extracción completa cuesta una vez; después se trabaja con el registro.
- Límite: la extracción puede clasificar mal una frase. Lo atajan el arquitecto (en lo esencial) y el revisor interno; no desaparece del todo.

## 10. Qué se construye

| Archivo | Cambio |
|---|---|
| `skills/drivers/SKILL.md` | Análisis de fuentes al empezar la sección 1; escribir desde el registro; «lo esencial» |
| `skills/drivers/references/facts.md` (nuevo) | Formato y reglas del registro |
| `skills/start/references/sources.md` | En las secciones 1 y 2, recorrer cada fuente completa una vez para el registro |
| `skills/start/scripts/check_add.py` | Modo `registro` |
| `agents/drivers-reviewer.md` (nuevo) | Revisor interno de las secciones 1 y 2 |
| Banco de pruebas | Probar con el caso de consultoría y con la tesis: mismos drivers, todos con fila, y cuántos cambios evita |

## 11. Decisiones del arquitecto

1. ¿Se publica la 2.20.2 sin `evidence.md` (queda el texto limpio y la leyenda), para no sacar algo que después se quita?
2. ¿El registro va en `architecture/add/facts.md`, o prefieres otro lugar?
