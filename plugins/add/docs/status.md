# Estado del plugin add

Versión publicada: **2.20.1**: registro hasta el paso 7, como el caso del libro (sin evolución ni anexo de ADR; los ADR se quedan en `adr/`); alternativas descartadas en viñetas; «Elaboración propia, con el formato de…» debajo de tablas y pasos; «Node.js» ya no se toma por un archivo. El detalle de cada hallazgo está en `backlog.md`.

En preparación: **2.20.2**: la ventana de corrección lleva a la última iteración cerrada una corrección aprobada de los requisitos.

## Cómo se trabaja

1. Lo que se nota al usar el plugin (tesis, sistema existente o banco de pruebas) se anota en `backlog.md` con su número.
2. Se arregla de inmediato solo un vacío o una contradicción segura de las reglas, o lo que bloquea el trabajo.
3. Lo demás se arregla en lotes. Cada lote pasa por el banco de pruebas y sale como una sola versión, con zip, diff y el número en los dos `plugin.json` y en el marketplace.
4. Ninguna regla con un comando o un número sale sin haberla ejecutado.
5. Cada regla vive en un solo lugar; las demás skills apuntan a ese lugar.

## Dónde vive cada cosa (desde la 2.15.0)

| Tema | Único lugar |
|------|-------------|
| Cómo se responde: forma, escritura, qué se pregunta, "Necesito que decidas", ejemplos y revisión antes de enviar | `skills/start/references/responses.md` |
| Exportar a PNG, `check_drawio.py`, revisión del PNG y ciclos de corrección | `skills/start/references/diagrams.md`, "Renderizar y revisar" |
| Idioma de diagramas, documentos y respuestas | `skills/start/references/diagrams.md`, "Idioma" (desde la 2.18.0) |
| Marcas NEW, CHANGED y REMOVED de un sistema existente | `skills/start/references/diagrams.md`, "Sistema existente" |
| Reglas de cada tipo de diagrama C4 | `skills/c4/references/` (`context.md`, `components.md`, `use-cases.md`, `sequence.md`); contenedores, en `c4/SKILL.md` |
| Drivers de un sistema existente | `skills/drivers/references/existing-system.md` |
| Cambios después de aprobar (diseño y secciones 1 y 2), con las excepciones a «lo cerrado no se edita» | `skills/start/references/changes-after-approval.md` |
| Qué agrega fila al control del documento | `skills/document/SKILL.md`, "Versión y control del documento" (desde la 2.17.1) |
| Bitácora: historia de cada iteración y del paso 1 | `round-R/it-N/log.md` y `round-R/log.md` del proyecto; reglas en `skills/design/SKILL.md`, "Bitácora" |
| Revisión de lo que entra al registro | `skills/design/SKILL.md`, "Revisión de lo que entra al registro"; `agents/design-reviewer.md`; `check_add.py paso4`/`paso5` |
| Una vista, una página; el estilo manda; letra de 5 pt (7 pt hasta la 2.19.3) y excepciones; sin páginas horizontales; textos sin reescribir sin aprobación | `skills/start/references/diagrams.md`, "Una vista, una página; el estilo manda" (desde la 2.19.0) |
| Riesgos del diseño | `architecture/add/3-design-process/risks.md`; reglas en `skills/design/SKILL.md`, paso 7, «Riesgos», y formato en `design/references/templates.md` (desde la 2.20.0) |
| Hoja del documento | `architecture/add/page.json` del proyecto; `skills/start/scripts/page_config.py` y `doc_style.js` (desde la 2.19.0) |
| El plugin nunca hace commit; borradores dentro del proyecto | `skills/start/SKILL.md`, "Reglas"; `check_add.py git` (desde la 2.19.0); `clear_drafts.py` los borra sin `rm` (desde la 2.20.0) |
| Rutas de los scripts limitadas al proyecto | `skills/start/scripts/project_path.py`; regla en `skills/start/SKILL.md`, "Reglas" (desde la 2.18.1) |
| Flechas hacia elementos que existen | `skills/start/scripts/edge_refs.py` (lo usan los generadores y `check_drawio.py`) |
| Iteración de entendimiento de un sistema existente | `skills/design/references/existing-system.md` |

## Lo atendido, por etapa

| Versiones | Qué se atendió |
|-----------|----------------|
| 2.6 – 2.9 | Pasos de ADD uno a la vez; forma de cada respuesta; costo por turno (fuentes convertidas una vez, sesión nueva por iteración, documentos armados por script) |
| 2.10 – 2.12 | Revisión automática del método (`check_add.py`); secuencias con tabla de métodos; diagramas en inglés y documentos en español; rutas de los scripts limitadas al proyecto |
| 2.13 | Sistema existente: iteración de entendimiento, ADR heredados, lo existente como drivers, reconstrucción de diagramas, marcas NEW/CHANGED/REMOVED, lectura del código en su lugar |
| 2.14 | Costos con fuente, decisiones condicionadas, vistas que no pueden faltar; un spec por diagrama con varias páginas; exportación corregida |
| 2.15.1 | Línea principal del paso 4 con el problema (91); ejemplos y reglas sin contradicciones (92, 93); flechas hacia elementos que no existen (94); razones del paso 4 con su fuente (95); cambio de requisito aparte (96) |
| 2.17.0 | Registro conciso: bitácora aparte que no va al Word, pasos con el tamaño del libro, Word sin rutas, control del documento solo con contenido, regla 0 al actualizar (105 a 110) |
| 2.17.1 | Cada vista completa una sola vez en el registro, con una línea corta de qué cambió; control del documento en una línea por fila y sin columna de autores; aviso de imagen cortada por draw.io; la presentación no agrega fila al control; las fotos de iteraciones cerradas no se limpian; límite de la decisión en los pasos 4 y 5, y el cierre vuelve a revisarlos; ventana de corrección de la última iteración cerrada (111 a 117, 120 a 126) |
| 2.18.0 | Todo en español: el inglés solo en la columna «Nombre en el código» y en la pestaña 2 del modelo de datos; etiquetas de C4 en español; comparación de vistas por id; anexo del modelo de datos para el código; la sección 7 sin pendientes hechos; los diagramas de las secciones 1 y 2 también pasan a español (128, 130, 131) |
| 2.18.1 – 2.19.0 | Los scripts solo leen y escriben dentro del proyecto (132); una vista, una página, con el estilo primero; letra de 7 pt sin encoger el dibujo (Nota., acortar, `font_scale`, horizontal) y excepciones aceptadas en el spec; hoja en `page.json`; revisor de todo lo que entra al registro; el plugin nunca hace commit; imágenes completas al convertir el Word; textos de las vistas sin pérdidas y `check_drawio.py --diff`; estilo HTML bien formado; lista de lo pedido y de los cambios que no se pidieron; aviso de etiquetas que se salen de su grupo; fondo de las etiquetas del despliegue del color del área; toda decisión con sus descartadas o la restricción que la impone, cada alternativa en una sola fila y en su sección del ADR, capacidades y precios del proveedor con fuente y fecha, drivers atendidos en parte registrados, ningún hallazgo del revisor sin destino; flechas que salen de quien hace la relación, el mismo texto entre vistas, estilos con un solo significado y tipos de recurso en español (132 a 159, salvo 146) |
| 2.19.1 – 2.19.3 | SonarCloud: nombre del Word sin carpetas, avisos en una línea, `git status` solo con rutas del proyecto, `git_pending` sin valor de retorno fijo, dos expresiones regulares sin retroceso y estilo de código; salida idéntica a la 2.19.0 (160); en la 2.19.2, los avisos de imagen como en la 2.19.0, porque limpiarlos no satisface a Sonar (161); en la 2.19.3, SHA-1 marcado como huella y los demás hallazgos de seguridad marcados en SonarCloud con su razón (162) |
| 2.20.0 | Documento: lista de ADR al final de la sección 3, sección 5 «Herramientas y tecnologías» con su fuente, sección final «Riesgos y pendientes», texto antes del diagrama de casos de uso; registro: anexo con todos los ADR; `risks.md` global; `build_json.py verificar` (129, 164 a 167). Cierre: dos aprobaciones en dos respuestas, borrador en `it-N/drafts/` con todo lo que se propone (también los ajustes del arquitecto), `clear_drafts.py` sin `rm` y `--aplicados` al retomar; `check_add.py preguntas`; fechas sin «ayer» ni «hoy» (170 a 187). Diagramas: sin páginas horizontales, nota y fuente con su figura, mínimo de 5 pt, persona de 140 de ancho y alto según su nombre, `page.json` desde subcarpetas (192, 200, 203, 205, 206); las demás reglas de diagramas de ese día se revirtieron (204) |
| 2.20.1 | Registro hasta el paso 7, como el caso del libro: sin «Evolución del diseño» ni anexo de ADR; los ADR completos se quedan en `adr/` y el documento de arquitectura tiene su lista; propuestas de ADR descartadas solo en la bitácora; alternativas descartadas del paso 4 en viñetas sin negrita, con aviso sobre unas 70 palabras desde la iteración 2; «Ver ADR-xxx» después de la lista ya no sale como alternativa; debajo de cada paso y tabla, «Elaboración propia, con el formato de…» en vez de «Fuente:»; «Node.js» ya no se toma por un archivo (193, 208, 209, 210, 211) |
| 2.20.2 | La ventana de corrección también lleva a la última iteración cerrada y a `views/` una corrección aprobada de las secciones 1 y 2; `check_add ventana` revisa que no cambien las relaciones del paso 6 ni las cajas y flechas de los diagramas; la sección 2.4 del documento muestra la nota de prioridad provisional de los requisitos; una línea debajo de la lista de ADR explica los números que faltan; un ADR con varias decisiones las muestra todas en la lista; el modelo de dominio se busca en `architecture/ddd/` (plugin `ddd` 0.2.0), se dice cuál se encontró y, si no hay, se pregunta A o B; `check_drawio` da ERROR si un diagrama tiene algo que su spec no produce; secciones 1 y 2 con texto limpio y leyenda de la escala de respaldo, revisado con `check_add.py textos`; el formato de respuesta manda sobre cualquier instrucción y los reportes van a un archivo (212 a 219) |
| 2.16.0 | Revisor de diseño en los pasos 4 y 5: agente `design-reviewer` y `check_add paso4`/`paso5` (103) |
| 2.15 | Consolidación: cada regla en un solo lugar y `c4` por tipo de diagrama (ver "Medición de la 2.15.0"). Imágenes del documento solo en PNG a escala 2, con aviso si quedan por debajo de 200 ppp (el SVG de la 2.14.4 se veía borroso). Los dos documentos se generan siempre juntos. Cierre: backlog 41, 65, 69, 76, 78 y 83. Vista de componentes solo con el detalle de los módulos principales |

El backlog tiene 220 entradas; las abiertas son las de la tabla «Abiertos»; la 103 (revisor) está publicada sin medición formal.

## Abiertos

| # | Qué | Tipo | Propuesta |
|---|-----|------|-----------|
| 2 | Texto entre comandos antes del estado (reincide) | Forma | Medir con el banco si la regla en `responses.md` basta; si no, revisarla en `check_add.py` |
| 3 | "Queda para la iteración N" omitió un driver | Método | Ver si reincide |
| 11 | `ddd` 0.2.0 sin probar | Otro plugin | Fuera de este plugin |
| 17 | Retomar sin bloque de estado | Forma | Esperar: no ha reincidido desde la 2.8 |
| 19 | Hechos del dominio propuestos como supuestos | Método | Revisar en una corrida |
| 23, 24 | Detalle en dos formas; falta la línea de las dos recomendaciones | Forma | La regla existe; medir con el banco |
| 45, 47 | Complejidad de `build_json.py` y `check_add.py` (Sonar) | Código | Refactorizar en un lote aparte, con el banco como control |
| 63 | Dijo que revisó las herramientas sin que faltara nada | Forma | La 2.15.0 quitó la regla que lo contradecía; verificar |
| 97 | Revisión automática de la forma de cada respuesta | Forma | 2.16 |
| 98 | Reglas 73 a 81 de una sola corrida | Método | 2.16: segunda corrida del banco |
| 99 | Posible sesgo de alojamiento y seguridad en el paso 4 | Método | Verlo primero en una corrida |
| 100 | Sección 4: análisis estilo ATAM | Método | 2.16 o después |
| 101 | Layout automático de diagramas | Diagramas | Al final |
| 104 | Revisión a pedido de una iteración cerrada | Método | Próximo lote |
| 114 | Caso de uso repartido entre dos módulos al proponer los principales | Método | Vigilar |
| 119 | Columnas del paso 7 | Documentos | Estrechar las de estado |
| 168 | Tácticas sin nombre en el paso 4 | Método | El revisor pide nombrarla cuando el driver es un escenario de calidad |
| 169 | «Tácticas por atributo» sin marca de regla del plugin | Documentos | Marcarla en `document/SKILL.md` |
| 163 | `image()` de `doc_style.js` lee la imagen sin `inProject()` | Código | Agregarlo cuando un documento de prueba confirme que ninguna imagen está fuera del proyecto |
| 146 | El revisor estima el ancho de las etiquetas de más | Diagramas | Calibrar contra imágenes renderizadas (hace falta draw.io para medir) |
| 183 | Recomendó aceptar los REVISAR «ADR cambió después de la vista» sin recorrer las vistas | Método | Exigir el recorrido antes de recomendar aceptarlo |
| 188, 189, 191 | Fechas abreviadas, conteo de preguntas sin copiar la línea del script, un comando fallido sin decir cuál, cita del libro en el estado, permiso para cargar `design` | Forma | Medir si reincide |
| 190 | Cierre sin fin: cada revisión traía hallazgos nuevos | Método | Después de la revisión independiente, un solo borrador o al backlog; solo bloquea una contradicción o un error |
| 198 | `check_drawio` no avisa un elemento que toca el borde de su límite ni una caja sobre la etiqueta del límite | Diagramas | Agregarlo en un lote de diagramas |

Atendidos, por verificar con el banco: 41, 65, 69, 76, 78, 83 y 90 (2.15.0); 91, 95 y 96 (2.15.1).

## Medición de la 2.15.0

Texto que el modelo carga (bytes), comparado con la 2.14.5:

| | 2.14.5 | 2.15.0 |
|-|--------|--------|
| Los ocho `SKILL.md` | 192.705 | 167.241 (−13 %) |
| Sesión de diseño | ~125 KB | ~122 KB (−2 %) |
| Secciones 1 y 2, sistema nuevo | ~94 KB | ~91 KB (−4 %) |
| Diagrama de contenedores | ~91 KB | ~81 KB (−11 %) |

En una sesión de diseño casi no baja porque las reglas que salieron de `start` se cargan igual desde `responses.md`. Lo que se ganó ahí es una sola versión de cada regla. El costo mayor sigue siendo el número de herramientas por turno y el largo de la conversación.
