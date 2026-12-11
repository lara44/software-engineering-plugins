# ADD 3.0 — Referencia del método para el plugin

> Resumen propio del método Attribute-Driven Design 3.0 a partir de Cervantes y Kazman (2024), *Designing Software Architectures: A Practical Approach*, 2.ª ed., cap. 4. No es transcripción del libro; las referencias "Sec. x.y" remiten al capítulo para consulta. Lo que es decisión del plugin se marca como tal.
>
> Para ver cómo aplica el plugin cada paso (qué hace, qué decides tú y qué queda escrito), lee [guide.md](guide.md).

---

## 1. Conceptos base

- **Driver arquitectónico:** lo que guía el diseño. Cinco tipos: propósito del diseño, funcionalidad primaria, escenarios de atributos de calidad, preocupaciones arquitectónicas (concerns) y restricciones (Sec. 4.2.1).
- **Ronda de diseño:** el diseño hecho dentro de un ciclo de desarrollo (p. ej. un sprint). En cascada, todo el diseño es una ronda (Sec. 4.2).
- **Iteración de diseño:** unidad dentro de una ronda con un objetivo concreto (un subconjunto de drivers). Ejecuta los pasos 2 a 7 (Sec. 4.2).
- **Micro-iteraciones:** idas y vueltas entre pasos, sobre todo entre el 3 y el 5. El método se presenta lineal, pero el diseño no lo es (Sec. 4.2).
- **Regla de calidad de entradas:** si los drivers están mal formados o mal priorizados, el diseño no puede salir bien. Validarlos es responsabilidad del arquitecto.
- **Estructura del proceso:** los casos de estudio del libro presentan primero el **caso de negocio**, luego los **requisitos del sistema** (casos de uso, escenarios de calidad, restricciones y preocupaciones) y después el **proceso de diseño** (paso 1 e iteraciones). El plugin sigue ese orden. Cómo se recopilan los requisitos queda fuera del alcance del método.

```mermaid
flowchart TB
    subgraph E["Entradas (drivers)"]
        P[Propósito del diseño]
        F[Funcionalidad primaria]
        Q[Escenarios de calidad]
        C[Concerns arquitectónicos]
        R[Restricciones]
    end

    S1["1 · Revisar entradas (Sec. 4.2.1)"]
    S2["2 · Definir objetivo de la iteración seleccionando drivers (Sec. 4.2.2)"]
    S3["3 · Elegir elementos a refinar (Sec. 4.2.3)"]
    S4["4 · Elegir conceptos de diseño (Sec. 4.2.4 y 4.4)"]
    S5["5 · Instanciar elementos, asignar responsabilidades y definir interfaces (Sec. 4.2.5, 4.5 y 4.6)"]
    S6["6 · Bosquejar vistas y registrar decisiones (Sec. 4.2.6 y 4.7)"]
    S7["7 · Analizar diseño y revisar objetivo y propósito (Sec. 4.2.7 y 4.8)"]
    OUT[/"Diseño arquitectónico (refinado)"/]

    P & F & Q & C & R --> S1
    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> OUT

    S7 -- "iterar si faltan drivers" --> S2
    S5 -. "micro-iteraciones" .-> S3
    OUT -. "nueva ronda o sistema existente" .-> S1

    classDef driver fill:#f3e8e8,stroke:#8b1e1e,color:#000
    classDef paso fill:#e6ecf7,stroke:#3b5ba5,color:#000
    classDef clave fill:#c9d6f0,stroke:#3b5ba5,color:#000
    classDef salida fill:#e3f1e3,stroke:#2e6b2e,color:#000

    class P,F,Q,C,R driver
    class S1,S2,S6,S7 paso
    class S3,S4,S5 clave
    class OUT salida
```

*Elaboración propia a partir del método ADD 3.0 (Cervantes y Kazman, 2024, cap. 4).*

---

## 2. Los 7 pasos

| Paso | Qué se hace | Criterio para avanzar | Sale |
|---|---|---|---|
| **1. Revisar entradas** (Sec. 4.2.1) | Verificar que los drivers existen, son correctos y están priorizados; revisar si faltaron stakeholders o cambió el negocio. Si el sistema ya existe o no es la primera ronda, incluir el diseño actual | Existen como mínimo: propósito, restricciones, concerns iniciales, casos de uso primarios y escenarios de calidad más importantes | Drivers validados en el Kanban, columna "No abordado" |
| **2. Objetivo de la iteración** (Sec. 4.2.2) | Elegir qué drivers atacar. Tamaño correcto: un driver importante, o un grupo de drivers similares, o un grupo de drivers relacionados (p. ej. historia + su escenario de calidad) | Objetivo ni trivial ni sobredimensionado; coherente con la hoja de ruta (apartado 3) | Objetivo escrito; drivers movidos a "Parcialmente abordado" |
| **3. Elementos a refinar** (Sec. 4.2.3) | Elegir qué refinar: descomponer (de arriba hacia abajo), combinar (de abajo hacia arriba) o mejorar. Sistema nuevo: se parte del sistema completo y su contexto. Sistema existente: conocer primero cómo está construido | Los elementos elegidos participan en los drivers del objetivo | Lista de elementos a refinar |
| **4. Conceptos de diseño** (Sec. 4.2.4, 4.4) | Identificar alternativas y seleccionar una (apartado 4) | Alternativas comparadas *(el plugin exige al menos 2)*; filtradas por restricciones y compatibilidad con decisiones previas | Concepto(s) seleccionado(s) con justificación |
| **5. Instanciar, responsabilidades, interfaces** (Sec. 4.2.5, 4.5, 4.6) | Adaptar el concepto al problema, asignar responsabilidades, definir relaciones e interfaces (apartado 5) | Cada elemento nuevo tiene responsabilidades; relaciones con tipo de comunicación; interfaces del nivel de detalle que corresponde | Estructuras (módulos, C&C, asignación) |
| **6. Vistas y decisiones** (Sec. 4.2.6, 4.7) | Bosquejar las vistas producidas y registrar decisiones con su justificación (apartado 6) | Vistas capturadas con sus responsabilidades; decisiones con su justificación, supuestos y alternativas descartadas *(el plugin exige además que cada vista se verifique visualmente)* | Bocetos + registro de decisiones |
| **7. Análisis y revisión** (Sec. 4.2.7, 4.8) | Verificar que el diseño cumple el objetivo; idealmente con un revisor distinto al autor. Revisar avance frente al propósito de la ronda | Se aplicó la Definición de Abordado a cada driver del objetivo | Kanban actualizado; decisión de iterar, cerrar ronda o abrir otra |

> La columna *Criterio para avanzar* es una propuesta para el plugin: el libro no define criterios de salida por paso. Vienen directamente del libro solo el mínimo del paso 1 (su regla práctica para empezar a diseñar) y la Definición de Abordado del paso 7.

**Orden 2↔3:** al inicio de un sistema nuevo o al desarrollar una arquitectura de referencia, a veces se elige primero el elemento (paso 3) y después los drivers (paso 2).

**Cuándo parar de iterar (Sec. 4.2.8):** se guía por riesgo. Como mínimo, los drivers de mayor prioridad deben estar satisfechos o con un diseño suficientemente bueno para ellos. En desarrollo iterativo se puede hacer una ronda por iteración del proyecto; las primeras atacan alta prioridad, las siguientes baja prioridad o drivers nuevos.

---

## 3. Hoja de ruta según el tipo de proyecto (Sec. 4.3)

| Contexto | Primer objetivo | Objetivos siguientes |
|---|---|---|
| **Sistema nuevo de un tipo conocido** (web empresarial, app móvil, escritorio, microservicio de una entidad) | Estructura general del sistema | Funcionalidad primaria → refinar para drivers restantes (ver diagrama) |
| **Sistema nuevo de un tipo poco conocido** (sin referentes ni herramientas maduras) | Refinar estructuras desde primeros principios | Prototipos para explorar soluciones, sobre todo de desempeño, escalabilidad y seguridad |
| **Sistema existente** (mantenimiento o reestructuración) | Entender la arquitectura existente (elementos, relaciones, código) | Igual que un sistema nuevo después de la iteración 1; no se redefine la estructura general salvo en una reestructuración mayor |
| **Reemplazo de legado** | Reemplazo gradual (p. ej. patrón Strangler Fig: el legado queda detrás de un proxy que va redirigiendo llamadas a lo nuevo) | Cada iteración diseña el reemplazo de uno o más servicios del legado |

```mermaid
flowchart TB
    subgraph I1["Iteración 1 · Establecer la estructura general del sistema"]
        direction LR
        A1["Arquitecturas de referencia"] --> A2["Patrones de despliegue (capas físicas)"]
        A1 --> A3["Componentes externos (opcional)"]
        A2 --> A3
    end

    subgraph I2["Iteración 2 · Estructuras que soportan la funcionalidad primaria"]
        direction LR
        B1["Patrones arquitectónicos (objetos / componentes de dominio)"] --> B2["Componentes externos (opcional)"]
    end

    subgraph I3["Iteraciones 3 a N · Refinar estructuras para cubrir los drivers restantes"]
        direction LR
        C1["Tácticas"] --> C2["Patrones arquitectónicos"]
        C1 --> C3["Patrones de despliegue"]
        C1 --> C4["Componentes externos"]
        C2 --> C4
        C3 --> C4
    end

    I1 ==> I2 ==> I3

    classDef concepto fill:#e6ecf7,stroke:#3b5ba5,color:#000
    classDef opcional fill:#ffffff,stroke:#3b5ba5,stroke-dasharray:4 3,color:#000

    class A1,A2,B1,C1,C2,C3,C4 concepto
    class A3,B2 opcional
```

*Hoja de ruta para un sistema nuevo de un tipo conocido (Sec. 4.3.1). Elaboración propia a partir de Cervantes y Kazman (2024, cap. 4).*

Reglas de la hoja de ruta:
- **Iteración 1:** se miran todos los drivers, pero pesan más las restricciones y los atributos de calidad que no dependen de una función concreta, porque son los que inclinan hacia una arquitectura de referencia o un tipo de despliegue.
- **Iteración 2:** asignar la funcionalidad primaria a elementos, descomponiendo los de la arquitectura de referencia (un caso de uso suele cruzar varias capas). Empezar a pensar en qué equipo construye qué módulo.
- **Iteraciones 3..N:** tácticas, patrones y componentes externos, más buenas prácticas (modularidad, alta cohesión, bajo acoplamiento).
- La hoja de ruta también sirve para estimación temprana.

---

## 4. Selección de conceptos de diseño (paso 4, Sec. 4.4)

**Tipos de concepto:** arquitecturas de referencia, patrones de despliegue, patrones arquitectónicos y de diseño, tácticas, componentes desarrollados externamente (frameworks, librerías, servicios). Un mismo problema suele combinar varios tipos.

**Fuentes de alternativas** (se combinan):

| Fuente | A favor | En contra |
|---|---|---|
| Catálogos y buenas prácticas documentadas | Muchas opciones y experiencia ajena | Toma tiempo; calidad y sesgos del autor desconocidos |
| Experiencia propia | Rápido y con confianza | Tendencia a repetir lo conocido aunque no sea lo mejor |
| Experiencia de pares (lluvia de ideas) | Aprovecha conocimientos distintos a los tuyos | (el libro no señala desventajas) |

**Métodos de selección**, de menos a más rigor:
1. Tabla de pros y contras por alternativa, contrastada con los drivers.
2. Análisis más profundo, cuando la tabla no basta o la decisión tiene consecuencias económicas grandes: **análisis costo-beneficio (CBAM)** o **matriz de debilidades, oportunidades, fortalezas y amenazas (DOFA)**.
3. **Prototipo desechable** cuando el análisis no alcanza.

**Análisis costo-beneficio (CBAM, *Cost-Benefit Analysis Method*):** elige entre alternativas comparando cuánto beneficio da cada una frente a lo que cuesta. Se pensó para aplicarse después de una evaluación ATAM, pero también puede usarse durante el diseño.
- Para cada escenario de calidad se define qué tan útil es cada nivel de resultado: el peor aceptable vale 0, el ideal vale 100, y los interesados estiman el valor del nivel actual y del deseado.
- Se estima qué resultado daría cada alternativa y, con eso, cuánta utilidad aporta.
- Se estima el costo de cada alternativa.
- Se elige la que da más beneficio por cada peso invertido.
- Ejemplo: para el tiempo medio entre fallas, comparar *sin redundancia*, *respaldo en frío* (se activa cuando falla el principal) y *respaldo en caliente* (ya está en ejecución y sincronizado); el caliente da mejor resultado pero cuesta más, y el análisis dice si la diferencia vale la pena.

**Matriz DOFA (en inglés SWOT):** para cada alternativa se listan sus **D**ebilidades y **F**ortalezas (internas: qué tiene la opción en sí) y sus **O**portunidades y **A**menazas (externas: qué puede pasar en el entorno, p. ej. soporte del proveedor, madurez de la comunidad, costos de licencia futuros). Es cualitativa y más rápida que el análisis costo-beneficio. El libro solo la menciona como alternativa; esta explicación es general.

**Hacer prototipo desechable si la mayoría de respuestas es "sí":**
- ¿La tecnología es emergente o nueva para la organización?
- ¿Hay drivers de calidad cuyo cumplimiento con esa tecnología es incierto?
- ¿Falta información confiable que respalde la tecnología?
- ¿Hay opciones de configuración que conviene probar?
- ¿No es claro si se integra con las demás tecnologías del proyecto?

El prototipo desechable se hace rápido, sin cuidar mantenibilidad, y no se convierte en base del producto. Cuesta entre 5 y 10 veces más que analizar, así que se reserva para estos casos; es especialmente útil para elegir componentes externos.

**Filtros obligatorios:** las restricciones descartan alternativas (p. ej. licencias no permitidas) y las decisiones previas limitan las siguientes por compatibilidad.

ADD guía el proceso pero no garantiza buenas decisiones: lo que más ayuda es razonar a fondo y considerar varias alternativas, no quedarse con la primera.

---

## 5. Producir estructuras e interfaces (paso 5, Sec. 4.5 y 4.6)

**Categorías de estructuras:**

| Categoría | Elementos | Existe en |
|---|---|---|
| Módulos | Archivos, módulos, clases | Desarrollo |
| Componentes y conectores (C&C) | Procesos, hilos, servicios en ejecución | Ejecución |
| Asignación | Software + infraestructura, sistemas de archivos, equipos | Ambos |

**Qué significa instanciar según el tipo de concepto:**

| Concepto | Instanciar es… |
|---|---|
| Arquitectura de referencia | Personalizarla: agregar o quitar elementos |
| Patrón arquitectónico o de diseño | Concretar su estructura genérica: cuántos elementos, responsabilidades, topología |
| Patrón de despliegue | Especificar infraestructura: réplicas, balanceo, ubicación, recursos del proveedor cloud |
| Táctica | Materializarla con otro concepto: código propio, un patrón o un componente externo |
| Componente externo | Crear elementos (p. ej. clases que extienden el framework) o solo elegir tecnología, asociarla a un elemento o fijar su configuración |

**Al instanciar, registrar también:**
- Responsabilidades acotadas por elemento (alta cohesión, bajo acoplamiento).
- Propiedades: configuración, estado, manejo de recursos, prioridad, hardware.
- Relaciones: síncrona o asíncrona, por red o local, protocolo, volumen y frecuencia.

**Interfaces:**
- **Externas:** APIs que el sistema consume (son restricciones) y APIs que ofrece. Se identifican desde el diagrama de contexto: al menos una por cada sistema externo relacionado.
- **Internas:** entre elementos instanciados. Se identifican modelando el intercambio en ejecución (diagramas de secuencia) para un caso de uso o escenario. Contenido típico: operaciones, parámetros, retornos, excepciones, pre/postcondiciones y, si aplica, acuerdos de calidad de servicio.
- **Detalle progresivo:** en iteraciones tempranas las interfaces de elementos abstractos (capas) quedan poco especificadas; se refinan cuando se diseña para escenarios concretos. Si un framework ya define las interfaces (p. ej. el de persistencia), especificarlas es casi inmediato.
- **Alcance:** el arquitecto define las interfaces que soportan la funcionalidad primaria. Las de casos de uso no primarios las define el equipo después (diseño de interacción de elementos), guiado por el arquitecto; técnica sugerida: **ARID**.

---

## 6. Documentación preliminar (paso 6, Sec. 4.7)

- Bocetos, no documentación formal; notación libre pero consistente y con leyenda.
- Anotar responsabilidades **en el momento** de crear cada elemento.
- Documentar según el propósito: análisis, construcción o formación.

**Paquete mínimo por escenario importante:**
- Mínimo recomendado: diagrama de la estructura, tabla de responsabilidades, decisiones relevantes con justificación.
- Opcional: diagrama de secuencia, especificación inicial de interfaces.

**Registro de decisiones:**
- Mínimo: *Decisión y ubicación* | *Justificación, supuestos y alternativas descartadas*.
- Si se quiere más detalle: evidencia que respalda la decisión, quién hizo qué, por qué se tomaron atajos y por qué se aceptaron tradeoffs.
- Prioridad: las decisiones que más afectan la medida de respuesta de un escenario de calidad.
- Registrar al decidir, no después.

---

## 7. Seguimiento del avance (Sec. 4.8)

**Backlog arquitectónico:** acciones de diseño pendientes. Incluye:
- Tareas para satisfacer drivers.
- Prototipos para probar tecnología o mitigar riesgos de calidad.
- Exploración de activos existentes (ingeniería inversa).
- Hallazgos de revisiones de diseño.
- Revisión de diseños parciales anteriores.
- Concerns nuevos que aparecen al decidir (p. ej. observabilidad al elegir una arquitectura de referencia).

Puede manejarse aparte o integrado al backlog del producto (p. ej. en Scrum).

**Kanban de diseño (Sec. 4.8.2):** columnas *No abordado → Parcialmente abordado → Completamente abordado*. *(El plugin agrega "Descartado" para los drivers que se retiran de los requisitos, con su razón.)*

| Paso ADD | Movimiento |
|---|---|
| 1 | Drivers de la ronda (y pendientes de rondas previas) entran a "No abordado" |
| 2 | Drivers del objetivo pasan a "Parcialmente abordado" |
| 7 | Si cumplen la **Definición de Abordado** pasan a "Completamente abordado"; si no, se quedan en "Parcialmente" y se piensa cómo asignarlos a los elementos que ya existen |

- La Definición de Abordado debe quedar clara y explícita, como la Definición de Hecho en Scrum (p. ej. "analizado" o "implementado en prototipo").
- Cada tarjeta: ID, descripción, tipo (escenario de calidad, caso de uso, restricción, concern) y prioridad visible.
- **Fin de ronda:** idealmente, cuando la mayoría de los drivers, o al menos los de mayor prioridad, están en "Completamente abordado".

---

## 8. Reglas operativas del plugin

> Estas reglas son **decisiones de diseño del plugin**, no del libro. El libro da guías y recomendaciones; aquí se convierten en reglas que las skills aplican.

**Proceso**
1. Las secciones siguen el orden de los casos de estudio del libro: 1. Caso de negocio, 2. Requisitos del sistema, 3. Proceso de diseño, y además 4. Análisis y 5. Documentos. Las secciones 1 y 2 se aprueban por separado.
2. No iniciar el paso 2 sin superar el umbral mínimo de entradas del paso 1.
3. **Dos aprobaciones al cerrar una iteración, en dos respuestas** (desde la 2.20.0): primero el **borrador del cierre** (riesgos, filas del backlog, líneas de los ADR), que se aplica sin cerrar; después el **cierre**, que cubre decisiones, vistas y tablero. En los pasos 2 a 6 el arquitecto decide sin aprobaciones formales.
4. **Una iteración cerrada no se reabre.** Revisar una de sus decisiones es una iteración nueva (si la ronda sigue abierta) o una ronda nueva (si la información llega después de terminarla). Un ADR reemplazado cambia de estado, no de contenido (Nygard, 2011).
5. **Ronda nueva:** se abre cuando llega información después de terminar la ronda (una visita, una revisión, un cambio de requisitos). Su paso 1 toma la arquitectura existente como entrada (Sec. 4.2.1) y propone traer los drivers que quedaron sin completar.

**Pasos**
6. Paso 1: **todos los drivers llevan prioridad** (Alta, Media o Baja), aprobada por el arquitecto. Si cambia después, se cambia en `step-1.md` con fecha.
7. Paso 2: sugerir el objetivo según el contexto y la hoja de ruta; advertir si es demasiado grande o demasiado pequeño.
8. Paso 4: exigir al menos dos alternativas y aplicar los filtros de restricciones y compatibilidad; ofrecer el análisis costo-beneficio o la matriz DOFA si la tabla no basta, y el checklist de prototipo cuando haya incertidumbre tecnológica. El arquitecto decide.
9. Paso 5: no aceptar elementos sin responsabilidades ni relaciones sin tipo de comunicación.
10. Paso 6: toda decisión lleva justificación y alternativas descartadas; cada vista se verifica visualmente antes de mostrarla.
11. Paso 7: aplicar la Definición de Abordado a cada driver del objetivo y mover el Kanban; ofrecer una revisión independiente; registrar concerns nuevos como drivers y lo demás en el backlog; proponer los riesgos nuevos, con probabilidad, impacto y respuesta. El libro guía el fin de la ronda por el riesgo que queda (Sec. 4.2.8); la lista explícita de riesgos y su formato son del plugin.

**Avance y cierre de la ronda**
12. El tablero muestra siempre la misma línea, contada sobre su propia tabla: "Drivers completos: X de Y · de prioridad alta: a de b". Los resúmenes la copian tal cual.
13. **El arquitecto decide cuándo termina la ronda.** El plugin muestra el avance y recomienda con el criterio del libro (la mayoría de los drivers, o al menos los de prioridad alta, guiándose por el riesgo que queda).

---

## 9. Cómo lo aplica el plugin

| Momento | Skill | Archivo |
|---|---|---|
| 1. Caso de negocio | `drivers` | `architecture/add/1-business-case/business-case.md` y el diagrama de contexto |
| 2. Requisitos del sistema | `drivers` | `architecture/add/2-requirements/requirements.md` y el diagrama de casos de uso |
| Paso 1 de cada ronda | `design` | `architecture/add/3-design-process/round-R/step-1.md` y `kanban.md` |
| Pasos 2 a 7 de cada iteración | `design` | `round-R/it-N/it-N.md`; ADR en `3-design-process/adr/` |
| Pasos 5 y 6: diagramas | `c4`, `data`, `aws` | Borrador en `it-N/diagrams/`; al cerrar, se copian a `3-design-process/views/` |
| Paso 7: recorrido del modelo de datos | `design` | `it-N/analysis/` |
| Paso 7: riesgos y borrador del cierre | `design` | Borrador en `it-N/drafts/`; al aprobarlo, `3-design-process/risks.md`, `kanban.md` y los ADR |
| 4. Análisis | subagente `analysis` | `architecture/add/4-analysis/validation.md` |
| 5. Documentos | `document`, `record` | `architecture/add/5-documents/` |
| Estado del proceso | `start` | `architecture/add/status.md` |
| Fuentes y preguntas | todas | `sources/` y `sources/questions.md` |

---

*Fuente: Cervantes, H., y Kazman, R. (2024). Designing Software Architectures: A Practical Approach (2.ª ed.), cap. 4. Addison-Wesley. Resumen y diagramas de elaboración propia.*
