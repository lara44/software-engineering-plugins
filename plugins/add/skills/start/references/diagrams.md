# Diagramas

Referencia de la skill `start`. Se lee en el paso 6, en la sección 1 (diagrama de contexto) o cuando el arquitecto pide un diagrama por su cuenta.

## Diagramas

El arquitecto no tiene que pedir los diagramas: cada uno aparece en el momento de ADD que le corresponde.

| Momento | Diagrama | Pieza |
|---------|----------|-------|
| Sección 1 | Contexto (es la entrada del paso 3 de la iteración 1, CK24 §4.2.3) | `drivers` |
| Paso 6 de una iteración | Secuencia de los casos de uso primarios, con la tabla de métodos que sale de ella (las interfaces se identifican en el paso 5 y se registran en el 6, CK16 §4.3.3.4 y §4.3.3.5) | `design` |
| Paso 6 de una iteración | Las vistas que cambiaron las decisiones de los pasos 4 y 5 (CK24 §4.7) | `design` |

**El `spec.json` vive junto a su diagrama (regla del plugin).** Cada diagrama generado guarda su especificación en la misma carpeta, con el mismo nombre: `data-model.drawio` → `data-model.spec.json`, `seq-uc-01.drawio` → `seq-uc-01.spec.json`. Todo cambio al diagrama se hace en ese archivo y se vuelve a generar; el .drawio no se edita a mano. Si un diagrama no tiene su spec (por ejemplo, uno hecho antes de esta regla), se reconstruye una sola vez a partir del .drawio, se guarda junto a él y se dice en una línea. Al copiar un diagrama a `views/` al cerrar la iteración, se copia también su spec.

**Idioma de los diagramas (regla del plugin).** Todos los diagramas van en inglés: contexto, casos de uso, contenedores, componentes, secuencias, modelo de datos y despliegue. En inglés van los nombres de los elementos, las descripciones de las cajas, las etiquetas de las flechas, las entidades y atributos, las operaciones y los mensajes de la persona. Así el desarrollador copia los nombres tal cual al código y no los reinventa. Los IDs no cambian (UC-01, QA-05, CRN-5, ADR-001). La documentación (los .md, el documento de arquitectura y el registro) sigue en español y, cuando nombra un elemento, usa su nombre en inglés, el mismo del diagrama. El nombre en inglés de cada elemento se fija una sola vez, cuando se instancia en el paso 5, y queda en la tabla "Elemento | Responsabilidad" del paso 6 de esa iteración como `NombreEnInglés (nombre en español)`; después no se traduce de otra forma. Un diagrama con texto en español se corrige antes de entregarlo.

**Borradores y pruebas (regla del plugin).** Una prueba o alternativa para que el arquitecto compare va en `it-N/diagrams/drafts/` del proyecto, nunca en una carpeta temporal: el arquitecto debe poder abrirla. Al decidir, la elegida reemplaza a la vigente y la carpeta de borradores se vacía.

**Actores con el mismo camino (regla del plugin).** En los diagramas de contexto, contenedores y despliegue, los actores que tienen las mismas flechas van en un grupo y sale una sola flecha por camino. Cada skill de estilo dice cómo (`c4`: `group`; `aws`: `kind: "actors"`). Un actor con un camino distinto va suelto.

Si el arquitecto pide un diagrama por su cuenta:
- **Solo presentación** (mover cajas, corregir una etiqueta, mejorar el estilo, sin cambiar lo que muestra): es una corrección. Se hace con la skill de estilo sobre la vista vigente (`architecture/add/3-design-process/views/`, o el diagrama de la sección 1 o 2), se registra en el control del documento y no abre iteración. Las fotos de las iteraciones no se tocan.
- **Cambia lo que muestra** (un elemento, una relación, una responsabilidad): es diseño. Decir que requiere una iteración y ofrecer abrirla, para que la decisión quede registrada.
