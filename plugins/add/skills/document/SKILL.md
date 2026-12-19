---
name: "document"
description: "Usar para generar el documento de arquitectura en Word (.docx) con el diseño vigente, en la sección 5 del proceso con ADD 3.0 o cuando el arquitecto lo pida: estructura, portada, control del documento automático, tabla de contenido y estilo de tablas estándar. El registro de las iteraciones de ADD lo genera record."
---

# Documento de arquitectura (Word)

Genera `Architecture-Document-v<versión>.docx`: **el diseño vigente** (contexto, requisitos, decisiones, vistas, ADR vigentes, validación y pendientes), a partir de los archivos del proceso. Esta skill no decide nada nuevo: solo toma lo aprobado o cerrado, y de las decisiones, solo las vigentes.

El registro de cómo se llegó al diseño (las iteraciones) es otro documento, `ADD-Design-Record-v<versión>.docx`, y lo genera la skill `record` con la misma versión. **Los dos documentos se generan siempre juntos y con la misma versión (regla del plugin):** aunque se pida solo el documento de arquitectura, al terminar esta skill se carga `record` y se genera el registro con la misma versión, en el mismo turno, antes de responder. Nunca queda en la raíz de `architecture/add/5-documents/` un documento sin su registro.

Esta skill también define el estilo común (portada, títulos, tablas, fichas, tabla de contenido), que `record` reutiliza desde `scripts/doc_style.js`.

**Antes de la primera respuesta, leer `../start/references/responses.md`** (ruta desde la carpeta de esta skill), aunque `start` ya se haya cargado: es el único lugar con las reglas de cómo se responde (forma, escritura, qué se pregunta, el bloque "Necesito que decidas"), sus ejemplos y la revisión antes de enviar.

Cada respuesta empieza con la línea de estado de `start` ("Bloque de estado"), con la sección 5 en curso; el bloque completo solo si el arquitecto lo pide. Al generar, la línea principal es "**Listo:**" con lo que se generó.

Si piden otro formato (PDF, Google Docs) o un documento distinto (un ADR suelto, un caso narrativo), esta skill no aplica.

## Contrato

- **Lee:** `architecture/add/1-business-case/business-case.md`, `architecture/add/2-requirements/requirements.md`, `architecture/add/3-design-process/` (solo iteraciones con `status: cerrada`, para las decisiones vigentes, y `kanban.md`), `architecture/add/3-design-process/adr/`, `architecture/add/1-business-case/diagrams/images/`, `architecture/add/2-requirements/diagrams/images/`, `architecture/add/3-design-process/views/` (con `images/`), `architecture/add/3-design-process/views/development-view.md`, `architecture/add/4-analysis/validation.md`, `architecture/add/5-documents/source/`.
- **Escribe:** `architecture/add/5-documents/Architecture-Document-v<versión>.docx` y su PDF, `architecture/add/5-documents/previous-versions/v<X>/` (solo para mover ahí las versiones anteriores), `architecture/add/5-documents/source/document.json`, `cover.json`, `cover.png`, y la línea "Último documento generado" de `architecture/add/status.md`.
- **No toca nunca:** ningún otro archivo del proceso. Si algo falta o está mal en ellos, se dice; no se corrige aquí.
- **Devuelve al orquestador:** la versión y la ruta del Word.

## Generadores

En la carpeta `scripts/` de esta skill. Se ejecutan tal cual; no se leen, no se copian y no se reescriben:

```bash
node <carpeta-de-esta-skill>/scripts/make_cover.js architecture/add/5-documents/source/cover.json architecture/add/5-documents/source/cover.png
python3 <carpeta-de-esta-skill>/scripts/build_json.py document
node <carpeta-de-esta-skill>/scripts/gen_doc.js architecture/add/5-documents/source/document.json architecture/add/5-documents/
```

Si el generador imprime "AVISO: … ppp en la hoja", esa imagen se reexporta a escala 2 y se genera otra vez antes de entregar (regla del plugin).
Si imprime "AVISO: … salió cortada de draw.io", esa imagen se reexporta a escala 1 y se genera otra vez; un Word con una imagen cortada no se entrega (regla del plugin).
Si imprime "AVISO: el comentario de la versión … tiene N palabras", ese comentario se deja en una línea en `document.json` y se genera otra vez (cambio de presentación).
Si imprime "AVISO: el texto para el Word nombra «…»", esa frase se reescribe sin la ruta en el archivo de donde sale (las notas del documento o el archivo del proceso) y se genera otra vez: el Word no lleva rutas de archivos ni carpetas (regla del plugin).

```
document/
├── Architecture-Document-v<versión>.docx   ← un Word por versión, con su PDF
├── ADD-Design-Record-v<versión>.docx       ← lo genera record
└── source/
    ├── document.json                       ← contenido del documento de arquitectura (lo arma build_json.py)
    ├── document-notes.json                 ← la redacción del asistente y la fila nueva del control
    ├── record.json                         ← lo escribe record
    ├── cover.json
    └── cover.png
```

- `build_json.py`: arma `document.json` (y, con `record`, `record.json`) desde los archivos del proceso. **Lo que es copia lo hace el script, no el modelo:** contexto, objetivos, casos de uso, escenarios (con la nota de los requisitos que dice que su prioridad es provisional, 2.20.2), restricciones, supuestos, preocupaciones, ADR aprobados y los drivers del tablero que no están completamente abordados. Lo que es redacción lo escribe el asistente en `source/document-notes.json`: `introduccion`, `decisiones`, `vistas`, `tacticas`, `trazabilidad`, `validacion` y la fila nueva del control (`control_nueva`). Si una clave de redacción no está en las notas, se conserva la del `document.json` anterior, así que en una versión nueva solo se escriben las claves que cambiaron. Las filas anteriores del control se conservan solas.
- `make_cover.js`: portada como imagen a sangre completa. Requiere Playwright con Chromium. La misma portada la usa el registro de diseño ADD.
- `doc_style.js`: el estilo común (fuente, títulos, tablas, fichas, imágenes, portada, tabla de contenido en dos pasadas). Lo usan `gen_doc.js` y el generador de `record`; un cambio de estilo aquí cambia los dos documentos.
- `gen_doc.js`: todo el documento a partir de su JSON, con el estilo de `doc_style.js`: fuente Calibri de 11 pt con interlineado 1,15 (fijados en el estilo, para que Word y LibreOffice muestren lo mismo; donde no está Calibri, LibreOffice usa Carlito, que tiene sus mismas medidas), encabezados con espacio antes y después, párrafos justificados, tablas con encabezado negro y líneas grises finas, fichas de escenario y de ADR, tabla de contenido numerada en dos pasadas e imágenes con su tamaño real. Requieren la librería `docx`, LibreOffice (`soffice`) y poppler (`pdftotext`).
- Las imágenes se leen directamente de los PNG del proyecto (`architecture/add/1-business-case/diagrams/images/`, `architecture/add/2-requirements/diagrams/images/`, `architecture/add/3-design-process/views/images/` y `architecture/add/3-design-process/.../diagrams/images/`), con rutas relativas al JSON. No se copian.
- El Word se nombra con la versión de la última fila de `control`. Las versiones anteriores no se borran ni se sobrescriben; la única excepción es regenerar la **misma** versión por presentación, que reemplaza sus propios archivos (el contenido es el mismo).

**No se modifican por proyecto.** Si el arquitecto pide un ajuste de estilo, se propone como cambio a los scripts del plugin.

## Herramientas (revisar al empezar)

Comprobar `node`, `docx`, Playwright, `soffice` y `pdftotext`. Si falta algo, pedir permiso para instalarlo en ese momento:
- Mac: `brew install --cask libreoffice` y `brew install poppler`;
- en la carpeta del proyecto: `npm install docx playwright && npx playwright install chromium`.

Antes de instalar, buscar si ya están: en Mac, LibreOffice suele estar en `/Applications/LibreOffice.app/Contents/MacOS/soffice` y poppler en `/opt/homebrew/bin`. Sin `soffice` o `pdftotext`, el documento se genera igual, pero la tabla de contenido sale sin números de página: avisarlo.

## Versión y control del documento

**Versión:** `<ronda>.<última iteración cerrada>`, tomada de `architecture/add/status.md` y de los encabezados de las iteraciones. Si `status.md` tiene "Número mayor de la ronda 1: M" (proyecto migrado con documentos anteriores), el número mayor es `M + ronda − 1`.
- Antes de cerrar la primera iteración de la ronda: `<ronda>.0` (por ejemplo, 1.0 con solo las secciones 1 y 2 y el paso 1).
- Si esa versión ya existe en `architecture/add/5-documents/` y desde entonces hubo correcciones **de contenido** sin iteración nueva, se agrega un tercer número (1.5.1, 1.5.2). Si solo cambió la presentación, se regenera la misma versión (ver "Solo cambios de contenido").
- Si la versión ya existe y no cambió nada, decirlo y no generar.

**Control del documento:** es el mismo en los dos documentos (`record` lo copia de `document.json`). Se conservan todas las filas anteriores (de `architecture/add/5-documents/source/document.json`, si existe) y se agrega una por versión nueva. El comentario no se le pide al arquitecto: sale de los archivos.
- **Una línea por fila** (regla del plugin): hasta 15 palabras; el detalle está en el registro de diseño. `build_json.py` avisa las filas más largas.
- Una iteración cerrada: "Iteración N: <objetivo en pocas palabras>."
- Varias iteraciones cerradas desde la última versión: una fila con todas ("Iteraciones 2 y 3: <objetivos en pocas palabras>.").
- La primera versión de una ronda nueva: "Ronda R: <qué la abrió>."
- Una corrección **de contenido** (agrega, quita o cambia información: un requisito, una tabla a la que le faltaban drivers): qué se corrigió, en una línea ("Requisitos ajustados al anteproyecto v5.").
- **Qué no agrega fila** (regla del plugin): un cambio solo de presentación (formato, estilo, mover cajas, una etiqueta, reexportar un diagrama, regenerar por una versión nueva del plugin). Se regeneran los archivos de la versión actual. Este es el único lugar de esta regla; las demás skills apuntan aquí.
- Sin columna de autores: los autores van en la portada (`cover.json`, "Por"). La cuarta posición de cada fila (`["<versión>", "<fecha>", "<autores>", "<comentario>"]`) se conserva en el JSON, pero no va al Word.
- **Versiones anteriores a ADD** (proyecto migrado, con "Número mayor de la ronda 1: M" en `status.md`): una sola fila "1.0–<última>" con la fecha de la última y el comentario "Versiones anteriores al proceso con ADD."
- Acortar los comentarios de filas ya existentes o juntar las versiones anteriores a ADD es un cambio de presentación: no agrega fila ni número.
- **Solo cambios de contenido** (regla del plugin). Regenerar por formato, imágenes o una versión nueva del plugin, sin cambiar el diseño ni los requisitos, no agrega fila ni número: se regeneran los archivos de la versión actual. El control nunca nombra el plugin ni su versión.

**Idioma (regla del plugin).** Todo en español (`../start/references/diagrams.md`, "Idioma"). Los elementos se nombran en español, como en la columna «Elemento» de la tabla de la iteración; el nombre en el código solo va en las tablas. No se inventan traducciones.

## Documento de arquitectura: de dónde sale cada parte

| Sección | Contenido | Fuente |
|---|---|---|
| Portada | Título, subtítulo, Para, Por | `cover.json` (se pide una vez al arquitecto o se toma de `sources/`) |
| Control del Documento | Ver arriba | Automático |
| Introducción | Qué sistema, para quién, qué cubre, y una frase del método: "El diseño se elaboró con ADD 3.0 (Cervantes y Kazman, 2024) en R rondas y N iteraciones; el detalle, con cada ADR completo, está en el registro de diseño ADD v<versión>." | `business-case.md`, `requirements.md` y `architecture/add/3-design-process/` |
| 1. Contexto | 1.1 Situación actual, 1.2 Objetivo, 1.3 Vista de contexto C4 | `business-case.md` §1 y `architecture/add/1-business-case/diagrams/images/c4-context.png` |
| 2. Drivers | 2.1 Funcionalidades, 2.2 Restricciones, 2.3 Supuestos, 2.4 Atributos de calidad, 2.5 Preocupaciones arquitectónicas | `requirements.md` §2 (sin los elementos "Retirado") y las preocupaciones nuevas de las iteraciones |
| 3. Decisiones | 3.1 Estilo, 3.2 Patrones, Base de datos, Servicios cloud, Tácticas y, al final, Registros de decisión (ADR): una fila por ADR vigente con su tema, lo que se eligió y sus drivers (regla del plugin, 2.20.0) | Decisiones vigentes de las iteraciones cerradas (pasos 4 y 5); la lista, de `architecture/add/3-design-process/adr/` (aprobados y heredados) |
| 4. Definición | Contenedores, componentes, información, despliegue, desarrollo | `architecture/add/3-design-process/views/` vigente y `architecture/add/3-design-process/views/development-view.md` |
| 5. Herramientas y tecnologías (regla del plugin, 2.20.0) | Lo que antes era el stack de la sección 3: tecnologías y herramientas **decididas**, cada una con el ADR o la iteración de donde sale. Las que siguen por decidir dicen «Pendiente, ver la sección de pendientes» y no repiten su texto. Lo que nadie decidió no sale | Decisiones de las iteraciones cerradas |
| 6. Validación | Si existe | `architecture/add/4-analysis/validation.md` aprobado |
| 7. Riesgos y pendientes del diseño | 7.1 Riesgos abiertos, con probabilidad, impacto y respuesta (regla del plugin, 2.20.0); 7.2 Pendientes: drivers que no están completamente abordados, con su estado y qué falta, sin las entradas del backlog que ya están hechas. Sin riesgos, la sección se llama «Pendientes del diseño» | `architecture/add/3-design-process/risks.md` y `kanban.md` de la última ronda |
| Anexo A. Modelo de datos para el código (regla del plugin, 2.18) | La pestaña en inglés del modelo de datos, si existe `views/images/data-model.en.png` | Automático |

**Decisión vigente:** una decisión de una iteración cerrada que ninguna iteración posterior reemplazó. Para armar la sección 3, recorrer las iteraciones cerradas en orden y, si una revisó una decisión anterior (paso 2 o ADR "Reemplaza a"), quedarse con la nueva.

Reglas de contenido:
- **2.4 Atributos de calidad:** tabla del árbol de utilidad y una ficha por escenario, en orden SEI, copiadas de `requirements.md`.
- **3.1:** el título lleva dos puntos ("Estilo Arquitectónico: Monolito Modular") y el texto habla solo de la organización de alto nivel.
- **3.2:** un patrón por subsección, nunca agrupados.
- **Sección 3 sin citar ADR:** las decisiones no citan ADR en su texto; la lista de ADR, al final de la sección, los relaciona. Los ADR completos se quedan en la carpeta `adr/` del repositorio; el registro de diseño no los lleva (regla del plugin, 2.20.1). Si falta un número en la lista, una línea debajo de la tabla dice por qué; la arma `build_json.py` (regla del plugin, 2.20.2).
- **Riesgos antes de generar (regla del plugin, 2.20.0):** si `risks.md` no existe y hay iteraciones cerradas, antes de generar se proponen los riesgos de esas iteraciones como dice el paso 7 de `design` ("Riesgos") y el arquitecto los aprueba en la misma respuesta en que pide los documentos. Solo pasa una vez, con las iteraciones que cerraron antes de la 2.20.0; desde ahí, los riesgos se aprueban al cerrar cada iteración. Esos riesgos se escriben antes en `architecture/add/5-documents/drafts/risks-proposal.md` (no quedan solo en la conversación), pasan por el revisor, dicen en la columna «Iteración» «N (propuesto al generar los documentos, AAAA-MM-DD)», se aplican a `risks.md` cuando el arquitecto los acuerda, el borrador se borra con `<carpeta de start>/scripts/clear_drafts.py` y se anotan en la bitácora de la ronda (`round-R/log.md`), nunca en la de una iteración cerrada. Sin aprobación, el documento sale sin riesgos y se dice en el resumen.
- **Secciones opcionales:** si no hay nube, componentes, validación o pendientes, se omiten esas claves del JSON y el script ajusta la numeración.
- **No inventar.** Si falta algo, se marca como pendiente o se pide; no se crea en esta sección.

## Formato de document.json

Las rutas de imágenes son relativas al JSON (por ejemplo, `../../3-design-process/views/images/c4-containers.png`). Los textos aceptan un string o una lista de párrafos. El formato completo de `document.json` está en `references/document-json.md`; leerlo antes de escribirlo.

## Flujo de trabajo

1. Revisar las herramientas.
2. Calcular la versión y las filas nuevas de control (ver "Versión y control del documento"). Si hay una iteración abierta, decir en una línea que no entra.
3. Si no existe `cover.json`, pedir los datos de portada una vez y generar la portada.
4. Verificar que existan los PNG de todas las vistas que se van a usar. Si falta uno, convertir su `.drawio` a PNG como dice `../start/references/diagrams.md`, "Renderizar y revisar"; si no se puede, decirlo y seguir sin esa imagen, marcada como pendiente.
5. Archivar las versiones anteriores (no la que se regenera por presentación): mover cada `Architecture-Document-v<X>` y `ADD-Design-Record-v<X>` (Word y PDF) que haya en la raíz de `architecture/add/5-documents/` a `architecture/add/5-documents/previous-versions/v<X>/`, una subcarpeta por versión con los documentos de esa versión. Se mueven sin pedir aprobación; nunca se borran ni se sobrescriben. En la raíz de `architecture/add/5-documents/` queda solo la versión que se genera. Nada más de `architecture/add/5-documents/` se mueve.
6. Escribir en `document-notes.json` solo la redacción que cambió desde la versión anterior (con el formato de esas claves en `references/document-json.md`) y la fila nueva del control (`"control_nueva": ["<versión>", "<fecha>", "<autores>", "<cambios>"]`). No se copia a mano nada de los archivos del proceso. Correr `build_json.py document` y generar el Word.
7. Cargar `record` y generar el registro de diseño ADD con la misma versión (ver arriba). Si falla, se dice en la respuesta como alerta y no se da por terminado. Después correr `build_json.py verificar` (regla del plugin, 2.20.0): cada ADR vigente en la lista del documento, cada riesgo abierto y cada pendiente del tablero en el documento. Un `ERROR` se corrige antes de entregar.
8. Verificar (abajo), actualizar "Último documento generado" en `status.md` y devolver la versión y las rutas. El resumen para el arquitecto: versión, qué incluye y qué quedó pendiente, en máximo cinco líneas.

Si falla un generador, decir el error en una línea, no cambiar `status.md` y ofrecer reintentar.

## Verificación antes de entregar

Convertir el Word a PDF y mirar **todas** las páginas, no una muestra:

```bash
soffice --headless --convert-to pdf document/<archivo>.docx --outdir document
pdftoppm -jpeg -r 60 document/<archivo>.pdf <carpeta-temporal>/pagina
```

- [ ] Portada completa; control del documento con todas las filas anteriores y la nueva.
- [ ] Tabla de contenido con número en cada entrada y números que coinciden con las páginas.
- [ ] Títulos separados del texto; párrafos justificados; ningún título ni encabezado de tabla solo al pie de una página; ningún diagrama cortado ni ilegible.
- [ ] **Fuente:** Calibri 11 pt, interlineado 1,15. Si no están ni Calibri ni Carlito, LibreOffice usa otra fuente al numerar y la paginación puede variar en Word. Avisarlo.

- [ ] Sección 3 solo con decisiones vigentes; su lista de ADR, solo con los vigentes, y cada «Decisión» nombra lo elegido.
- [ ] Sección 5 sin herramientas que nadie decidió; las pendientes solo remiten a la sección de pendientes.
- [ ] `build_json.py verificar` en OK.
- [ ] Diagramas de `architecture/add/3-design-process/views/` (vigentes), no fotos de iteraciones.
- [ ] Sección 7: los riesgos abiertos de `risks.md` y los pendientes del tablero.
- [ ] **Numeración (2.20.0):** la lista de ADR ocupa el último número de la sección 3 y la sección 5 ya no es «ADRs». Un documento generado antes con la numeración anterior no coincide con el nuevo; en el control del documento, la fila nueva lo dice en pocas palabras.
