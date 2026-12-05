# Redacción de escenarios

Referencia de la skill `drivers`. Se lee antes de proponer o redactar un escenario de calidad (sección 2).


Cada escenario se escribe dos veces, con el mismo contenido: como **frase completa** en el árbol de utilidad y como **ficha** debajo. El árbol debe poder leerse y evaluarse sin abrir las fichas.

**Frase del árbol.** Plantilla obligatoria:

> QA-xx: Cuando [fuente] [estímulo], en [ambiente], el sistema [respuesta] en/con [medida].

Nunca poner solo un título ("QA-01 Origen de un producto") en la columna Escenario.

**Reglas por campo de la ficha:**
- **Fuente:** quién o qué origina el estímulo, concreto (un rol, un sistema, "falla interna", "ente externo", "equipo de desarrollo").
- **Estímulo:** un evento puntual, con verbo ("consulta", "corrige", "deja de responder", "cambia la estructura"). No un estado. **Un solo estímulo por escenario**: si hay varios (o uno queda escondido en el ambiente), se separan en escenarios distintos, cada uno con su medida, o el arquitecto elige cuál se queda.
- **Ambiente:** la condición del sistema cuando llega el estímulo: "operación normal", "carga pico", "falla de un componente", "puesta en marcha", "mantenimiento". Para modificabilidad usar "mantenimiento" o "tiempo de diseño", no "desarrollo".
- **Artefacto:** la parte específica del sistema que recibe el estímulo (un componente, un módulo, un conjunto de datos). Nunca "sistema completo" ni "el sistema".
- **Respuesta:** lo que el sistema hace, observable y verificable. Nunca respuestas vacías como "el servicio responde" o "funciona correctamente". Dice **qué** hace el sistema, nunca **cómo** lo logra: un mecanismo, patrón, táctica, tecnología o forma de cálculo ("porque el riesgo se calcula al consultar", "con reintentos", "en una cola") es una decisión del paso 4. Se quita del escenario y se anota en "Notas para el diseño" como decisión candidata (Bass, Clements y Kazman, 2021, cap. 3).
- **Medida:** cómo se mide **esa respuesta a ese estímulo** (tiempo, porcentaje, conteo, esfuerzo). No mezclar con la meta de un objetivo de negocio. Una sola medida principal; si hay dos, deben medir la misma respuesta.
  - **Cada medida dice de dónde sale.** De una fuente ("según la entrevista del 2026-10-27", "FT-ADM-003: 15 a 23 remisiones por día") o de una razón del proyecto que el arquitecto puede juzgar. Si no sale de ninguna, se propone como "cifra propuesta sin fuente" y se ofrece registrarla como pregunta para el interesado en `sources/questions.md`; nunca se presenta como un dato del proyecto. Si el arquitecto la acepta, queda como decisión suya, con esa marca.
  - **Una sección aprobada no se completa por la puerta de atrás.** Agregar supuestos, cifras o escenarios a una sección ya aprobada es un cambio después de la aprobación (`../../start/references/changes-after-approval.md`): la sección vuelve a borrador y se pide aprobación de nuevo.
- **Caso de uso asociado:** UC-xx, o "transversal".
