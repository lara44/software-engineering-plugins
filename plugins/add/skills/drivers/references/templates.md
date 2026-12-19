# Formato de los archivos de las secciones 1 y 2

Referencia de la skill `drivers`. Se lee antes de escribir o completar `business-case.md` o `requirements.md`.


Cada sección vive en su carpeta dentro de `architecture/add/`, con sus diagramas al lado. Las rutas de imagen son relativas al archivo de la sección.

`architecture/add/1-business-case/business-case.md`:

```markdown
# Caso de negocio — <Sistema>
Estado: borrador | aprobado · AAAA-MM-DD

Insumos: <archivo 1> · <archivo 2>
Escala de respaldo: <solo si el proyecto usa niveles de respaldo: cada nivel y qué significa>

## 1. Caso de negocio

### 1.1 Contexto
<Uno a tres párrafos cortos: cómo opera hoy; qué no puede hacer por eso; a quién le duele, por qué ahora y el problema central.>

### 1.2 Objetivos
- <Objetivo>. Medida: <cómo se sabe que se logró>.

### 1.3 Actores y sistemas externos
Actores:
- <Actor>: <qué hace con el sistema>.

Sistemas externos:
- <Sistema>: <para qué se relaciona>.

Diagrama de contexto (editable en `diagrams/c4-context.drawio`):

![Diagrama de contexto](diagrams/images/c4-context.png)

## Cambios después de la aprobación
| Fecha | Cambio | Motivo | Se atiende en |
|-------|--------|--------|---------------|
```

`architecture/add/2-requirements/requirements.md`:

```markdown
# Requisitos del sistema — <Sistema>
Estado: pendiente | borrador | aprobado · AAAA-MM-DD

## 2. Requisitos del sistema

### 2.1 Casos de uso
Diagrama de casos de uso (editable en `diagrams/use-cases.drawio`):

![Diagrama de casos de uso](diagrams/images/use-cases.png)

| ID | Caso de uso | Descripción |
|----|-------------|-------------|
| UC-01 | <Verbo + objeto> | <Actor> <qué hace>, en una línea. |
| UC-0n | <Verbo + objeto> | … |

Fuera de alcance: <si aplica>.

### 2.2 Escenarios de atributos de calidad
Prioridad: (importancia para el negocio, dificultad técnica) · A = alta, M = media, B = baja

| Atributo | Refinamiento | Escenario | Caso de uso | Prioridad |
|----------|--------------|-----------|-------------|-----------|
| **<Atributo 1>** (ISO/IEC 25010 – … / ISO/IEC 25012 / propio del dominio) | <Refinamiento 1.1> | QA-01: Cuando [fuente] [estímulo], en [ambiente], el sistema [respuesta] en/con [medida]. | UC-0x | (A, A) |
| | <Refinamiento 1.2> | QA-02: Cuando … | UC-0x | (A, M) |
| **<Atributo 2>** (…) | <Refinamiento 2.1> | QA-03: Cuando … | transversal | (M, M) |

Escenarios que guían el diseño (A, A): QA-xx

#### QA-01 — <nombre descriptivo>
- Atributo: <atributo> › <refinamiento> · (A, A)
- Fuente:
- Estímulo:
- Ambiente:
- Artefacto:
- Respuesta:
- Medida:
- Caso de uso asociado: UC-0x

### 2.3 Restricciones
| ID | Restricción |
|----|-------------|
| CON-1 | <Qué limita al diseño, en una frase>. |

### 2.4 Preocupaciones arquitectónicas
| ID | Preocupación |
|----|--------------|
| CRN-1 | Establecer una estructura general del sistema. |
| CRN-2 | <Aprovechar el conocimiento del equipo en …>. |

Las preocupaciones que surjan durante el diseño se registran en la iteración donde aparecen y en el tablero.

### 2.5 Supuestos
| ID | Supuesto | Impacto si es falso | Estado |
|----|----------|---------------------|--------|
| AS-1 | <Lo que se cree cierto>. | <Qué pasa con el diseño si no lo es>. | Validado / Por validar con <interesado> (PA-xx) |

## Lo que ya cumple el sistema
Solo en un sistema existente (regla del plugin). Lo que hoy funciona y **ningún cambio de esta ronda toca**; es contexto, no driver: no lleva ID ni entra al tablero. Lo existente que sigue obligando (restricciones) o que un cambio puede romper (atributos de calidad) no va aquí: va en las secciones de arriba, con su origen.
- <Función o cualidad que ya cumple, con su origen (documento y su ID, medición o código)>

## Notas para el diseño
Las preguntas para los interesados están en `sources/questions.md`. Aquí solo quedan las que resuelve el propio proceso:
- (para el modelo de dominio) <Regla de negocio o de cálculo que no es driver>
- (para el proceso de diseño) <Decisión candidata que mencionó el arquitecto>

## Cambios después de la aprobación
| Fecha | Cambio | Motivo | Se atiende en |
|-------|--------|--------|---------------|
```

Reglas del formato:
- Las secciones siguen el orden de los casos de estudio del libro: 1. Caso de negocio; 2. Requisitos del sistema (casos de uso, escenarios de calidad, restricciones, preocupaciones), cada una en su archivo. Los supuestos van al final de la sección 2.
- Cada archivo tiene su propia línea `Estado:` y su propia tabla "Cambios después de la aprobación".
- IDs de ADD: UC-xx, QA-xx, CON-x, CRN-x, AS-x. Los objetivos no llevan ID.
- Contexto: uno a tres párrafos cortos, sin etiquetas ("Problema:") ni cifras de volumen. Listas con "Nombre: descripción", nunca flechas.
- Casos de uso en lenguaje de negocio, sin términos técnicos, en tres columnas (ID, Caso de uso, Descripción): el actor va dentro de la descripción. Sin marcar primarios: eso se hace en el paso 1 de ADD.
- Árbol de utilidad: atributo y refinamiento se escriben una sola vez, en la primera fila de su grupo (en Word se combinan verticalmente); la norma va junto al atributo; dentro de cada atributo, (A, A) primero; la columna Escenario lleva la frase completa.
- Restricciones y preocupaciones en dos columnas (ID, texto), sin columna de tipo.
- Supuestos en cuatro columnas; el estado dice con quién se valida y con qué pregunta (PA-xx).
- Cuando un texto cita un driver, escribe el ID con su nombre corto ("UC-03 Emitir remisión", "QA-05 Recuperación sin pérdida de registros"), nunca el ID solo. Las tablas con columna de ID y de nombre quedan como están.
- Sin líneas "Origen:" ni etiquetas de documento. Solo `[Propuesta]`, en línea, mientras la sección está en borrador. Si refinamientos o normas son propuesta, una línea "Refinamientos y normas de referencia: [Propuesta]" debajo de la tabla.
- Una línea por campo; nada de párrafos largos fuera del contexto.
