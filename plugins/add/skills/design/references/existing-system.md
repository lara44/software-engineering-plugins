# Iteración 1 de un sistema existente: entender lo que hay

Referencia de la skill `design`. Se lee al abrir la iteración 1 de una ronda cuyo paso 1 clasificó el sistema como existente.

**Del libro (CK24 §4.3.3):** en un sistema existente, el primer objetivo es entender la arquitectura existente (elementos, relaciones y código); después se diseña como en un sistema nuevo, sin redefinir la estructura general salvo en una reestructuración mayor. **Regla del plugin:** cómo se recorren los pasos 2 a 7 en esa iteración, qué se escribe y qué no.

**Esta iteración no rediseña.** No se proponen alternativas ni se toman decisiones nuevas: se documenta lo que el sistema ya es, con su evidencia. Lo que se quiera cambiar va a las iteraciones siguientes.

## Insumos

- Documentos y diagramas del sistema en `sources/` (lo que el arquitecto haya puesto; por ejemplo, en `sources/existing-system/`). `extract_sources.py` convierte los .drawio a texto (cajas, grupos y flechas por página): se lee ese texto, no la imagen. Las imágenes de diagramas se abren directamente.
- El código y la configuración, leídos en su lugar y sin modificarlos. Primero se busca su ruta en la línea "Insumos:" de `business-case.md`; si no está, se pide en la primera respuesta de la iteración (una de las dos preguntas del turno), con la propuesta de qué se leerá. Si no hay acceso al código, se dice en el paso 7 que la comparación se hizo solo contra documentos y diagramas. Se lee solo para confirmar o corregir lo que dicen los documentos, y solo lo que hace falta:

  | Qué hay | Qué confirma |
  |---------|--------------|
  | Repositorio de despliegue (GitOps, manifiestos, Helm, Terraform, pipelines) | Qué corre en producción y dónde: servicios, réplicas, entornos, conexiones a bases de datos y servicios externos. Decide entre variantes ("con X y sin X") |
  | Repositorio de cada servicio o de la aplicación | Sus componentes (proyectos, módulos, capas), sus interfaces (controladores, contratos, eventos) y sus dependencias |
  | Esquemas o migraciones de base de datos | Las entidades y relaciones del modelo de datos |

  Las lecturas se agrupan en pocos comandos (listados y búsquedas), no archivo por archivo. Cada hallazgo cita su ruta como evidencia (en el ADR heredado o en la tabla de diferencias del paso 7).
- Lo que el arquitecto diga en la conversación, que se anota en `sources/questions.md` como respuesta.

**Solo se reconstruye lo que está en producción (regla del plugin).** Las fuentes pueden traer, junto a lo que existe, diseños que todavía no se construyen: vistas TO-BE, propuestas, variantes ("con X y sin X"), versiones futuras. Antes de reconstruir, cada vista o sección se clasifica:

| Lo que muestra | Cómo se usa |
|----------------|-------------|
| Lo que está en producción (AS-IS, vigente) | Se reconstruye en esta iteración, con `"status": "existing"`, y sus conceptos van a ADR heredados |
| Un diseño propuesto o futuro (TO-BE, propuesta, roadmap) | No se reconstruye ni lleva ADR heredado. Cada decisión que trae va a "Notas para el diseño" de `requirements.md` como decisión candidata, con su fuente; se decide en el paso 4 de la iteración que atiende su driver |
| Variantes del mismo diseño ("con X y sin X") | Se pregunta cuál está en producción; esa se reconstruye y la otra va a "Notas para el diseño" como alternativa |

Si una fuente no dice si algo está construido, se pregunta al arquitecto (por ejemplo, "¿el componente X ya está en producción?"); nunca se supone. Lo que el arquitecto no sabe se registra en `sources/questions.md` y queda fuera de la reconstrucción hasta que se confirme.

El título de la iteración es «Entendimiento de la arquitectura existente» (`# Iteración 1: Entendimiento de la arquitectura existente`); así aparece en el documento y en el registro.

## Cómo se recorre cada paso

| Paso | Qué se hace | Qué queda escrito |
|------|-------------|-------------------|
| 2 | Objetivo: "Entender la arquitectura existente". Drivers: los nuevos o cambiados de la ronda, solo para saber qué partes hay que entender con más detalle | Objetivo y drivers, como en cualquier iteración |
| 3 | Elemento: el sistema completo, con tipo "Entender" (no es descomponer, combinar ni mejorar) | La tabla del paso 3 con esa fila |
| 4 | Identificar los conceptos que el sistema **ya usa** (estilo, patrones, tecnologías, servicios externos), cada uno con su evidencia. Cada uno se registra como **ADR heredado** (`references/templates.md`) | La tabla del paso 4 con una fila por concepto: "Se mantiene <concepto> (heredado)", su evidencia y "Ver ADR-xxx". Sin alternativas descartadas |
| 5 | Inventario de los elementos existentes: responsabilidades, relaciones e interfaces principales, con los nombres que usa el sistema | La tabla del paso 5, con "(existente)" en cada elemento |
| 6 | Reconstruir las vistas actuales (solo lo que está en producción, ver "Insumos") con las skills de estilo (`c4`, `data`, `aws`): contexto, contenedores, componentes de las partes que tocan los drivers, modelo de datos y despliegue. Se arma el `spec.json` de cada una a partir del texto de los diagramas y de los documentos, y se genera; nunca se copia el .drawio original. Todos los elementos van con `"status": "existing"`. La tabla "Elemento \| Responsabilidad" fija el nombre en inglés de cada elemento (`NombreEnInglés (nombre en español)`) | Las vistas en `it-1/diagrams/` con su `spec.json`, la tabla de elementos y los ADR heredados |
| 7 | Comparar lo reconstruido con sus fuentes y listar las **diferencias** (el documento dice una cosa y el código otra, un elemento sin responsabilidad clara, una decisión sin driver). Las diferencias no se resuelven aquí: van al backlog o a "Decisiones sin driver" del tablero. Los drivers de la ronda quedan en "No abordado": entender no los atiende | La tabla del paso 7 sin cambios de estado, las diferencias y el backlog |

## Lo que no se hace en esta iteración

- Proponer alternativas, cambiar una decisión o agregar elementos nuevos.
- Dar un driver por abordado.
- Inventar elementos o relaciones que ninguna fuente muestra. Lo que falta se pregunta en `sources/questions.md`.
- Traducir los nombres de forma distinta a la tabla de elementos.

## Al cerrar

Cierre normal de la iteración (aprobación, documentos). Las vistas de esta iteración pasan a `views/` y son la base que refinan las siguientes. En las iteraciones 2 en adelante, cada elemento nuevo va con `"status": "new"`, cada uno que cambia con `"changed"` y cada uno que se retira con `"removed"`; lo demás sigue `"existing"`.
