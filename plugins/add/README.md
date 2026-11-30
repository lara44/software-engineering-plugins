# add

**Diseño de arquitectura de software con ADD 3.0**, para Claude Code y GitHub Copilot CLI.

Asistente de arquitectura de software: conduce el diseño con el método **ADD 3.0** (Attribute-Driven Design; Cervantes y Kazman, 2024), desde el caso de negocio hasta el documento de arquitectura, iteración por iteración.

El arquitecto decide; el asistente propone, redacta, dibuja y verifica la coherencia. Tú hablas con un solo agente, el orquestador, y él activa la skill que corresponde en cada momento.

## ¿Qué hace?

El plugin sigue las secciones de los casos de estudio de *Designing Software Architectures: A Practical Approach* (2.ª ed.), de Humberto Cervantes y Rick Kazman: caso de negocio, requisitos del sistema y proceso de diseño. Cada sección tiene su carpeta dentro de `architecture/add/`, en el mismo orden del libro, y requiere tu aprobación.

En tu proyecto, el plugin separa lo que recibe de lo que produce:

```
mi-proyecto/
├── sources/          ← tus fuentes (actas, RFP, entrevistas, formatos) y questions.md
├── .source-text/     ← el texto de tus fuentes, convertido una sola vez (derivado; se regenera)
└── architecture/
    └── add/          ← la arquitectura, una carpeta por sección
```

`sources/` es del proyecto, no del método: la comparten otros métodos y plugins, como `ddd`.

![Flujo de ADD 3.0 y cómo lo atiende el plugin: entradas, pasos 1 a 7 con la iteración de los pasos 2 a 7 y la ronda nueva, salida; para cada paso, lo que decide el arquitecto, la skill que actúa y el archivo que queda](docs/flujo.svg)

A la izquierda, los pasos de ADD 3.0 (Cervantes y Kazman, 2024, cap. 4); a la derecha, lo que decides en cada paso, la skill que actúa y el archivo que queda. Los pasos 2 a 7 se repiten por cada iteración.

| # | Sección | Qué produce |
|---|---------|-------------|
| 1 | Caso de negocio | `architecture/add/1-business-case/`: `business-case.md` y el diagrama de contexto |
| 2 | Requisitos del sistema | `architecture/add/2-requirements/`: `requirements.md` con casos de uso, escenarios de calidad con árbol de utilidad, restricciones, preocupaciones y supuestos, y el diagrama de casos de uso |
| 3 | Proceso de diseño | Paso 1 de ADD (propósito, drivers, hoja de ruta y tablero) y una iteración por objetivo, con los pasos 2 a 7: decisiones, ADR, diagramas y avance de los drivers. En `architecture/add/3-design-process/`: rondas e iteraciones, `adr/` y `views/` (vistas vigentes) |
| 4 | Análisis | `architecture/add/4-analysis/`: `validation.md` (en construcción) |
| 5 | Documentos | Documento de arquitectura (diseño vigente) y registro de diseño ADD (todas las iteraciones), en Word y con la misma versión, en `architecture/add/5-documents/` |

**Principios:**
- **El modelo propone; el arquitecto decide.** Ninguna decisión, aprobación ni cierre ocurre sin ti.
- **Los archivos demuestran el estado.** Cada respuesta empieza con un bloque de estado que muestra las cinco secciones y, en el proceso de diseño, los siete pasos de la iteración en curso. Cuando hay algo que decidir, la respuesta termina con un bloque "Necesito que decidas".
- **Lo cerrado no se reabre.** Cambiar una decisión es una iteración nueva; información nueva después del diseño abre una ronda nueva. Así queda la historia del diseño.
- **Nada se inventa.** Lo que propone el asistente queda marcado como `[Propuesta]` hasta que lo apruebes; lo que solo sabe el cliente va a `sources/questions.md`.

## Inicio rápido

1. Instala el plugin en Claude Code:
   ```
   /plugin marketplace add lara44/software-engineering-plugins
   /plugin install add@luisrojas-plugins
   ```
2. Crea una carpeta para tu proyecto (opcional: agrega documentos en `sources/`, como actas, requisitos o entrevistas) y abre Claude Code en ella. Si la abres en una carpeta que ya tiene archivos, el plugin revisa cuáles le sirven como fuente y te propone copiarlos a `sources/`; no mueve ni copia nada sin tu aprobación:
   ```bash
   mkdir mi-proyecto && cd mi-proyecto
   claude
   ```
3. Escribe: **"Arranquemos la arquitectura de este proyecto"**, o usa `/add:start`.

Para retomar otro día, abre la misma carpeta y escribe **"¿En qué vamos con la arquitectura?"**.

## Actualizar el plugin

Cuando se publica una nueva versión, en Claude Code:

1. Descarga la versión nueva del marketplace:
   ```
   /plugin marketplace update luisrojas-plugins
   ```
2. Actualiza el plugin: abre `/plugin`, entra a los plugins instalados, selecciona `add` y elige actualizar.
3. Reinicia Claude Code (`/exit` y luego `claude`), porque las skills se cargan al iniciar la sesión.
4. Verifica en `/plugin` que aparezca la versión nueva.

Si la versión no cambia, reinstálalo:
```
/plugin uninstall add@luisrojas-plugins
/plugin install add@luisrojas-plugins
```

Tus proyectos no se modifican solos al actualizar. Al retomar un proyecto de una versión anterior, el orquestador lo detecta y te avisa antes de seguir:
- **De la 2.0 o la 2.1:** propone reorganizarlo: las fuentes y `questions.md` a `sources/`, y la arquitectura a `architecture/add/`, por secciones. Solo cambian de lugar: las iteraciones cerradas, los ADR y los documentos quedan iguales.
- **De la 1.x** (con `decisions.md` y `diagrams/views.md`): propone migrarlo y conserva el diseño anterior como insumo.

**Si tenías instalado `architecture` (versión 1.x):** desde la 2.0 el plugin se llama `add`. Para el marketplace es un plugin distinto, así que no se actualiza solo:
```
/plugin uninstall architecture@luisrojas-plugins
/plugin install add@luisrojas-plugins
```

## Ejemplo

```
ADD 3.0 · Proceso de diseño
  [✔] 1. Caso de negocio
  [✔] 2. Requisitos del sistema
  [>] 3. Proceso de diseño · iteración 2 de 6: Identificar estructuras para la funcionalidad primaria
        [✔] Paso 1: Revisar entradas
        [✔] Paso 2: Objetivo de la iteración
        [✔] Paso 3: Elegir elementos
        [>] Paso 4: Elegir conceptos de diseño · en curso
        [ ] Paso 5: Instanciar elementos, asignar responsabilidades e interfaces
        [ ] Paso 6: Bocetar vistas y registrar decisiones
        [ ] Paso 7: Analizar el diseño y revisar el objetivo
  [ ] 4. Análisis
  [ ] 5. Documentos
```

## Comandos

Cada skill se llama con el nombre del plugin delante (`/add:<skill>`). Las skills de **proceso** conducen una sección; las de **documento** y **diagrama** definen cómo se ve un entregable.

| Comando | Tipo | Para qué |
|---|---|---|
| `/add:start` | Proceso | Arranca o retoma: ubica el proyecto (sección, iteración y paso), activa la skill que corresponde, hace respetar el orden de ADD y pide las aprobaciones. **Es el único que necesitas.** |
| `/add:drivers` | Proceso (secciones 1 y 2) | Caso de negocio y requisitos del sistema con una entrevista breve; produce `business-case.md`, `requirements.md`, el diagrama de contexto y el de casos de uso. |
| `/add:design` | Proceso (sección 3) | Paso 1 de ADD y las iteraciones con los pasos 2 a 7; produce `architecture/add/3-design-process/`, `architecture/add/3-design-process/adr/` y los diagramas. |
| `/add:document` | Documento | Documento de arquitectura en Word con el diseño vigente; define el estilo común. |
| `/add:record` | Documento | Registro de diseño ADD en Word, con la estructura de los casos de estudio del libro. |
| `/add:c4` | Diagrama | Diagramas C4 (contexto, contenedores, componentes), de casos de uso y de secuencia en draw.io. |
| `/add:aws` | Diagrama | Diagramas de despliegue en AWS en draw.io. |
| `/add:data` | Diagrama | Diagramas de modelo de datos en draw.io. |

También funcionan con lenguaje natural: *"Arranquemos la arquitectura"*, *"¿En qué vamos con la arquitectura?"*, *"Genera los documentos"*. Usa `/add:start` para el proceso: si llamas otra skill de proceso directamente, te saltas el orden de ADD y las aprobaciones. Las de diagrama sí se pueden usar solas.

## Metodología

- **[Cómo funciona el plugin](docs/guide.md):** paso por paso, qué dice el libro, qué hace el plugin, qué decides tú y qué queda escrito.
- **[Referencia del método](docs/add-method.md):** resumen de ADD 3.0 para consulta (hoja de ruta, selección de conceptos, estructuras, tablero).

- **Diseño con ADD 3.0** (Cervantes y Kazman, 2024, cap. 4): paso 1 para revisar las entradas y elegir los drivers; iteraciones con los pasos 2 a 7 (objetivo, elementos a refinar, conceptos de diseño, instanciación e interfaces, bocetos de las vistas y análisis), y un tablero que muestra el avance de cada driver con su prioridad. La ronda termina cuando el arquitecto lo decide, con el criterio del libro: la mayoría de los drivers, o al menos los de prioridad alta, completamente abordados. En el paso 4, si la comparación no basta, el plugin propone un análisis costo-beneficio, una matriz DOFA o un prototipo desechable; en el paso 7 ofrece una revisión independiente. La presentación sigue los casos de estudio del libro.
- **Colaboración modelo–arquitecto**: el modelo propone y el arquitecto supervisa y decide, como en el enfoque de diseño asistido por LLM con ADD de Cervantes, Kazman y Cai (2025).
- **Árbol de utilidad de ATAM** (atributo → refinamiento → escenario, con prioridad de negocio y dificultad técnica) y escenarios de calidad de seis partes.
- **ADR** con al menos dos alternativas reales; un ADR reemplazado cambia de estado, no de contenido (Nygard, 2011).
- **Normas de referencia**: ISO/IEC 25010 para atributos del producto e ISO/IEC 25012 para atributos de datos.

Este plugin aplica el método ADD 3.0 según Cervantes y Kazman (2016, 2024) y el árbol de utilidad de ATAM. No está afiliado ni respaldado por el Software Engineering Institute ni por Carnegie Mellon University. ATAM es marca de servicio de Carnegie Mellon University.

## Requisitos

Al iniciar, el plugin revisa estas herramientas y te avisa solo si falta alguna, con lo que deja de funcionar.

- Python 3, para los scripts que generan los diagramas (.drawio).
- Node.js con la librería `docx`, LibreOffice y poppler, para generar los documentos en Word.
- draw.io Desktop, para exportar los diagramas a PNG (`drawio -x -f png archivo.drawio`).
- Recomendado: la fuente Calibri (viene con Microsoft Office). Si no está, LibreOffice usa Carlito, que tiene sus mismas medidas.

## Con el plugin `ddd`

Si también usas `ddd` (Event Storming), los dos comparten `sources/` y `sources/questions.md`, y el modelo de dominio de `ddd` (`domain/ddd/event-storming.md`) sirve de insumo para el proceso de diseño: cada contexto es candidato a módulo. Ninguno depende del otro. `ddd` trabaja en `domain/ddd/`, y `add` lo lee sin modificarlo.

