---
name: "data"
description: "Usar para crear o actualizar un diagrama de modelo de datos (esquemas, «Context», entidades, enumeraciones y relaciones con cardinalidad) como archivo .drawio editable, con el estilo de referencia del arquitecto. No aplica a diagramas C4 ni a despliegue AWS."
---

# Estilo de diagramas de modelo de datos (draw.io)

Genera diagramas de modelo de datos (conceptual o lógico) como `.drawio` editables, con el estilo del diagrama de referencia del arquitecto: esquemas, agrupaciones «Context», entidades, entidades débiles, enumeraciones, notas amarillas y relaciones con cardinalidad.

Al responder al arquitecto, antes de la primera respuesta se lee `../start/references/responses.md` (ruta desde la carpeta de esta skill) y la respuesta sigue ese estándar: estado (si se trabaja dentro del proceso ADD), línea principal en negrita ("**Listo:**" con el diagrama generado, o "**Encontré:**" si algo no cuadra), detalle, alertas y cierre.

El estilo se reconstruyó a partir de una captura de pantalla (no de un `.drawio` real como en C4 y AWS), usando formas nativas de draw.io, así que el riesgo de "forma no encontrada" es bajo. **Lo único sin confirmar son los símbolos de cardinalidad:** se usan los marcadores ER estándar de draw.io como mejor aproximación. Si el arquitecto reporta una diferencia, pedirle el `.drawio` real, comparar y proponer el cambio al script del plugin.

Para diagramas C4 usar `c4`; para despliegue AWS, `aws`.

## Idioma

Idioma (regla del plugin; ver `../start/references/diagrams.md`, "Idioma"): un solo `.drawio` con dos pestañas generadas desde el mismo spec. La pestaña 1, en español y en texto normal («Fecha de vencimiento»), va a los documentos. La pestaña 2, «Data model (code)», en inglés como en el código: entidades y enumeraciones en PascalCase (`LotReservation`), atributos y valores en camelCase (`expirationDate`). Ver "Dos nombres por entidad" abajo.

## Generador

El generador está en `scripts/db_drawio.py`, dentro de la carpeta de esta skill. Se ejecuta tal cual; no se lee, no se copia y no se reescribe:

```bash
python3 <carpeta-de-esta-skill>/scripts/db_drawio.py spec.json salida.drawio
```

Ya trae los estilos y dos correcciones verificadas con el arquitecto: el nombre de cada entidad lleva el color blanco fijado en su propio texto (si no, draw.io lo muestra gris), y el ancho de la pestaña «Context» se calcula sobre el texto completo `«Context» Nombre` (si no, se recorta). Las etiquetas de las relaciones llevan fondo blanco para que la línea no las tache. **No se modifica por proyecto:** lo que falte se propone como cambio al script del plugin.

## Elementos

- **Encabezado** (`header`): texto suelto arriba a la izquierda, sin borde: título en negrita, subtítulo entre corchetes en cursiva gris (p. ej. "[Conceptual Model Diagram]"), "Descripción: …" y una línea de metadatos ("Vista: … | Modelo: … | Versión: … | Fecha: …").
- **Esquema** (`schema`): caja exterior con el mismo estilo que un Context (fondo blanco, borde gris continuo, pestaña negra con texto blanco), pero con `«Schema» nombre (nota)` en la pestaña; por ejemplo `«Schema» cliente_<id> (uno por cliente)`. Representa un esquema físico de la base. Es contenedor: los Context van adentro.
- **Agrupación «Context»** (`context`): rectángulo blanco de borde gris fino que agrupa entidades de un mismo tema, con una pestaña negra en la esquina superior izquierda que dice `«Context» Nombre`. Es contenedor: sus hijos usan coordenadas relativas.
- **Entidad / entidad débil** (`entity`, con `weak: true` para la débil): caja de dos partes. Arriba, tira negra con `«Entity»` o `«WeakEntity»` y el nombre en blanco y negrita. Abajo, un atributo por línea con `+ Nombre: Tipo`; las claves (primaria, o la compuesta de una entidad débil) van subrayadas.
- **Enumeración** (`enum`): misma caja con `«Enumeration»`; cuerpo con `+ NOMBRE = "Valor"`.
- **Nota** (`note`): post-it amarillo con esquina doblada y texto negro a la izquierda, para aclaraciones (convenciones, valores de ejemplo, campos calculados). Va cerca de la entidad a la que aplica, sin flecha.
- **Relación** (`edges`): línea ortogonal gris con una etiqueta corta del rol ("clasifica", "se fracciona en") y marcadores de cardinalidad en cada extremo.
- **Uso de una enumeración** (`edges` con `"kind": "uses"`; regla del plugin): línea gris punteada, sin flechas, etiqueta ni cardinalidad, de la entidad a la enumeración que usa uno de sus atributos. No es una relación: solo ubica la enumeración.

## Reglas

1. **Esquema y Context son dos dimensiones distintas, y se dibujan las dos:**
   - **Esquema** = dónde viven los datos (decisión física: base de datos, multitenant). Sale de las decisiones de base de datos vigentes (en un proyecto con ADD, las de las iteraciones; en uno sin proceso, las que indique el arquitecto).
   - **«Context»** = a qué módulo o bounded context pertenece cada tabla (decisión lógica). Sale de los módulos decididos (en un proyecto con ADD, la tabla de responsabilidades de las iteraciones).

   Si las decisiones definen esquemas (por ejemplo, uno compartido `seguridad` y uno por cliente), cada esquema es una caja `schema` exterior y los Context de sus módulos van adentro, con `parent` = el id del esquema. Las relaciones que cruzan esquemas se conservan (por ejemplo, `Cliente` → "tiene su esquema" → el esquema del cliente). Nunca reemplazar los esquemas por los Context ni al revés. Si no hay esquemas definidos, los Context van directo en la página.
2. **Agrupar por Context.** Cada módulo es un `context`; lo que le pertenece lleva `parent` = el id de ese context.
3. **Entidades dimensionadas por contenido,** nunca con tamaños redondos arbitrarios:
   - alto = tira del encabezado (`start_size`, 34) + 18–20 px por atributo + margen;
   - ancho = lo que necesita el atributo `Nombre: Tipo` más largo (≈ 8–9 px por carácter), con un mínimo de 160–200 px.
4. **Context y esquema dimensionados por contenido:** borde del hijo más lejano + 30–40 px (el esquema, además, deja ~40 px arriba para su pestaña y la del primer Context). El ancho de las pestañas lo calcula el script.
5. **Toda relación lleva etiqueta de rol y cardinalidad** en los dos extremos. Las líneas `uses` no son relaciones y no llevan ni una ni otra.
6. **Cada enumeración va junto a la entidad que la usa** (debajo o al lado, a 40–60 px) y se une con una línea `uses` corta y recta; si la usan varias entidades, va junto a la principal y las demás solo la nombran en su atributo (regla del plugin).
7. **El .drawio no se edita a mano:** todo cambio va a su `<nombre>.spec.json`, guardado junto al diagrama, y se vuelve a generar, para que la próxima regeneración no lo borre (regla del plugin).
8. **Flechas que comparten entidad** salen o entran por puntos distintos (`exit`/`entry`), y la etiqueta se mueve con `label_offset` si cae sobre otro texto. Usar `points` solo si el render muestra un cruce.

## Dos nombres por entidad (regla del plugin, 2.18)

Cada texto que cambia de idioma va como `{"es": "…", "en": "…"}`: el título, el nombre de cada contexto, entidad y enumeración, cada atributo y cada valor, y las etiquetas de las relaciones. Lo que es igual en los dos idiomas (tipos como `uuid`, nombres de servicios, IDs) puede ir como texto simple. En inglés, las entidades y enumeraciones en PascalCase (`LotReservation`) y los atributos y valores en camelCase (`expirationDate`), como en el código. Con un solo texto en dos idiomas, el generador dibuja las dos pestañas en las mismas posiciones; cada caja se dimensiona para el nombre más largo de los dos idiomas. Se exporta cada pestaña por separado: la 1 a `data-model.png` (la que va a los documentos y al paso 6) y la 2 a `data-model.en.png` (`../start/references/diagrams.md`, "Renderizar y revisar"). Un spec anterior a la 2.18, sin textos en dos idiomas, sale como antes: una sola pestaña.

## Formato del spec.json

```json
{
  "title": "Nombre del diagrama",
  "page": [1400, 900],
  "elements": [
    {"id": "hdr", "kind": "header", "x": 20, "y": 10, "w": 700, "h": 90,
     "title": {"es": "Modelo de datos de X", "en": "Data model of X"},
     "subtitle": "Conceptual Model Diagram",
     "description": "Descripción corta del diagrama.",
     "meta": "Vista: Información | Modelo: Datos Conceptual | Versión: 1.0 | Fecha: 2026-09-20"},
    {"id": "sch1", "kind": "schema", "name": "cliente_<id>", "note": "uno por cliente", "x": 20, "y": 120, "w": 680, "h": 480, "parent": "1"},
    {"id": "ctx1", "kind": "context", "name": "ContextName", "x": 20, "y": 40, "w": 620, "h": 420, "parent": "sch1"},
    {"id": "entidad1", "kind": "entity", "name": "Project", "x": 60, "y": 40, "w": 200, "h": 140, "parent": "ctx1",
     "attrs": [
       {"name": "projectId", "type": "String", "key": true},
       {"name": "name", "type": "String"},
       {"name": "status", "type": "ProjectStatus"}
     ]},
    {"id": "entidad_debil1", "kind": "entity", "weak": true, "name": "ProjectRegionZone", "x": 340, "y": 40, "w": 220, "h": 90, "parent": "ctx1",
     "attrs": [
       {"name": "projectId", "type": "String", "key": true},
       {"name": "regionZoneId", "type": "String", "key": true}
     ]},
    {"id": "enum1", "kind": "enum", "name": "ProjectStatus", "x": 60, "y": 230, "w": 200, "h": 100, "parent": "ctx1",
     "values": [{"name": "ACTIVE", "value": "0"}, {"name": "INACTIVE", "value": "1"}]},
    {"id": "nota1", "kind": "note", "x": 340, "y": 180, "w": 220, "h": 100, "parent": "ctx1",
     "text": "Texto de la nota aclaratoria."}
  ],
  "edges": [
    {"from": "entidad1", "to": "entidad_debil1", "parent": "1", "label": "Project zones",
     "start": "mandatory_one", "end": "zero_or_many", "exit": [1, 0.3], "entry": [0, 0.5]},
    {"kind": "uses", "from": "entidad1", "to": "enum1", "parent": "1", "exit": [0.5, 1], "entry": [0.5, 0]}
  ]
}
```

- `parent`: id del contenedor que lo envuelve (`context` o `schema`), o `"1"`. Las coordenadas son relativas al padre (absolutas solo con `"1"`).
- `schema.note`: texto opcional entre paréntesis en la pestaña ("compartido", "uno por cliente").
- `start`/`end`: `one | mandatory_one | zero_or_one | many | one_or_many | zero_or_many | none` (marcadores `ERone`, `ERmandOne`, `ERzeroToOne`, `ERmany`, `ERoneToMany`, `ERzeroToMany`).
- `status` (regla del plugin, solo en un sistema existente): `existing`, `new`, `changed` o `removed`; qué marca pone el generador está en `../start/references/diagrams.md`, "Sistema existente".
- En flechas, opcionales: `exit`/`entry` (`[x, y]` de 0 a 1), `points` (absolutos) y `label_offset` (`[a, o]`: `a` de -1 a 1 con 0 = punto medio; `o` = desplazamiento perpendicular en px).

## Flujo de trabajo

1. Reunir el contenido: esquemas (si los hay), módulos, entidades fuertes y débiles con sus atributos y claves, enumeraciones con sus valores, relaciones (rol y cardinalidad) y notas.
2. Armar la jerarquía esquema → Context → entidades y dimensionar todo por contenido, de adentro hacia afuera.
3. Escribir el `spec.json` junto al diagrama, como `<nombre>.spec.json` (`../start/references/diagrams.md`), y generar con `scripts/db_drawio.py`.
4. Renderizar y revisar como dice `../start/references/diagrams.md`, "Renderizar y revisar" (exportar a PNG, `check_drawio.py`, revisión del PNG y hasta tres ciclos de corrección).
5. Entregar el `.drawio`, recordando que los símbolos de cardinalidad son una aproximación. Si el diagrama cambia el modelo (una clave, una entidad o una enumeración nueva), decirlo aparte: es una decisión del arquitecto, no de estilo.

## Verificación antes de entregar

- [ ] Cada enumeración está junto a su entidad, unida por una línea `uses` punteada y corta.
- [ ] Las dos pestañas tienen las mismas entidades, relaciones y atributos (`check_drawio.py` lo revisa).
- [ ] Todo `parent` y toda flecha apuntan a IDs que existen (parsear con `xml.etree.ElementTree`).
- [ ] Si las decisiones definen esquemas, cada uno es una caja `schema` con sus Context adentro, y las relaciones entre esquemas siguen dibujadas.
- [ ] Entidades, enumeraciones, contexts y esquemas dimensionados por contenido.
- [ ] Entidades débiles con `«WeakEntity»` y su clave compuesta subrayada.
- [ ] Toda relación con etiqueta de rol y cardinalidad en los dos extremos.
- [ ] En el render: nombres de entidad en blanco, pestañas «Context» sin texto cortado, ningún atributo recortado, ninguna etiqueta encimada.
