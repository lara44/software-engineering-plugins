# Preparar el proyecto

Referencia de la skill `start`. Se lee en un proyecto sin `architecture/add/`, cuando aparecen documentos fuera de `sources/` o cuando faltan las instrucciones del proyecto (`CLAUDE.md` o `AGENTS.md`).

## Reunir las fuentes

Las secciones leen las fuentes de `sources/`, para encontrarlas siempre en el mismo lugar. Lo normal es un repositorio limpio, solo para la documentación: ahí no hay nada que reunir y el arquitecto pone sus fuentes en `sources/`. Si el plugin se abre en una carpeta que ya tiene archivos, antes de cualquier otra cosa reúne lo que le sirve, **sin mover ni copiar nada sin autorización**.

1. **Revisar** la carpeta (sin entrar a `sources/`, `architecture/` ni `domain/` de la `ddd` 0.1.0) y quedarse solo con lo que sirve como fuente: documentos que describen el negocio, el problema, los usuarios, los requisitos o el diseño anterior (anteproyecto, RFP, caracterizaciones, actas, entrevistas, transcripciones, guías de visita, formatos, planillas, preguntas y respuestas, diagramas hechos fuera del proceso). Código, configuraciones, dependencias, archivos de compilación, `CLAUDE.md`, `AGENTS.md`, `README` y lo de control de versiones no se mencionan.
   **Código de un sistema existente (regla del plugin).** Si el sistema ya existe y hay código en la carpeta (repositorios de servicios, de la aplicación o de despliegue), no se copia ni se mueve: se dice en una línea que **se leerá en su lugar** en la iteración 1, sin modificarlo, y su ruta queda en la línea "Insumos:" de `business-case.md`, por ejemplo `codigo/ (código del sistema, se lee en su lugar)`. No necesita aprobación, porque no se toca nada.
2. **Proponer** en una tabla corta: archivo, qué aporta en una frase y la acción propuesta. La frase dice lo que el archivo trae, sin calificarlo: no se llama "actual" o "vigente" a algo que el archivo no dice que lo es. Si trae vistas TO-BE, propuestas o variantes ("con X y sin X"), la frase lo dice; qué está en producción se pregunta en la sección 1 (regla del plugin).
   **Sistema existente (regla del plugin).** Si las fuentes describen un sistema que ya existe (documento de arquitectura, vistas, diagramas de despliegue), la línea principal lo dice: "Es un sistema existente: los drivers de esta ronda serán los cambios, y la primera iteración entenderá la arquitectura que ya tiene".
   - **Copiar** a `sources/` es la acción por defecto: en un proyecto en curso, mover un archivo puede dañar algo que el equipo usa (enlaces, scripts, otras herramientas).
   - **Mover** a `sources/` se propone solo para documentos sueltos en la raíz que claramente no usa nada más, o para archivos dentro de `architecture/add/` que no son de la convención.
3. **Hacer solo lo aprobado.** El arquitecto puede aprobar todo, una parte o nada, y cambiar copiar por mover o al revés. Para mover, si el proyecto usa git, `git mv`.
4. **Dejar constancia** en la línea "Insumos:" de `business-case.md`: cada fuente con su ruta en `sources/` y, si es copia, de dónde salió (`sources/anteproyecto-v5.docx (copia de docs/tesis/)`), para saber qué revisar si el original cambia. Lo que no se aprobó no se vuelve a proponer.
5. **Actualizar las referencias** de lo que se movió en los archivos del proceso y en `CLAUDE.md`/`AGENTS.md`. Es el único cambio que el orquestador hace en esos archivos sin cargar la skill que le corresponde, porque no cambia su contenido.

Esto se hace una vez, al iniciar. Después, si aparece un documento nuevo fuera de `sources/`, solo se menciona y se pregunta si se copia; la carpeta completa no se vuelve a revisar.

## Instrucciones del proyecto

Para que cualquier sesión futura use este proceso aunque el pedido no lo nombre, el proyecto debe tener sus instrucciones. Si `CLAUDE.md` (Claude Code) o `AGENTS.md` (Copilot, OpenCode) no existen, no mencionan el proceso o tienen el bloque de la versión anterior, proponer al arquitecto este bloque, y escribirlo solo con su aprobación:

```markdown
## Arquitectura
Este proyecto diseña su arquitectura con el método ADD 3.0 (Cervantes y Kazman, 2024), conducido por el plugin `add` en secciones: 1. Caso de negocio → 2. Requisitos del sistema → 3. Proceso de diseño (paso 1 e iteraciones con los pasos 2 a 7) → 4. Análisis → 5. Documentos.
- Para cualquier trabajo de arquitectura (avanzar una iteración, revisar, cambiar drivers, decisiones o diagramas, generar el documento), empezar con la skill `start`.
- El estado del proceso está en `architecture/add/status.md`.
- Los archivos del proceso están en `architecture/add/`, una carpeta por sección: `1-business-case/`, `2-requirements/`, `3-design-process/`, `4-analysis/` y `5-documents/`.
- No editar a mano nada de `architecture/add/` ni `sources/questions.md`: cada archivo se modifica con la skill que le corresponde.
- Una iteración cerrada no se edita; un cambio de diseño es una iteración o una ronda nueva.
- Las fuentes del proyecto y las preguntas (`sources/questions.md`) están en `sources/`; todo lo que no produce el proceso va ahí. Las vistas vigentes están en `architecture/add/3-design-process/views/`.
```

