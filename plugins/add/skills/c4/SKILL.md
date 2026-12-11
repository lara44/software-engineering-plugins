---
name: "c4"
description: "Usar para crear o actualizar un diagrama C4 (contexto, contenedores o componentes) o un diagrama de secuencia entre sus elementos como archivo .drawio editable, con el estilo de referencia del arquitecto: capas de arriba hacia abajo y grupos punteados. No aplica a despliegue AWS ni a modelos de datos."
---

# Estilo C4 (draw.io)

Genera diagramas C4 (Contexto, Contenedores o Componentes) como `.drawio` editables, con el estilo visual y la disposición en capas del diagrama de referencia del arquitecto. Los rangos de espaciado de esta skill se validaron renderizando: no salirse de ellos para ahorrar espacio. Un diagrama alto o ancho es preferible a uno apretado o con texto desbordado.

Al responder al arquitecto, antes de la primera respuesta se lee `../start/references/responses.md` (ruta desde la carpeta de esta skill) y la respuesta sigue ese estándar: estado (si se trabaja dentro del proceso ADD), línea principal en negrita ("**Listo:**" con el diagrama generado, o "**Encontré:**" si algo no cuadra), detalle, alertas y cierre.

Si solo piden explicar o documentar una arquitectura sin diagrama, esta skill no aplica.

## Según el tipo de diagrama

Antes de escribir el `spec.json`, se lee la referencia del tipo que se va a dibujar (una vez por sesión):

| Diagrama | Referencia |
|----------|------------|
| Contexto | `references/context.md` |
| Contenedores | Solo esta skill |
| Componentes | `references/components.md` |
| Casos de uso | `references/use-cases.md` |
| Secuencia | `references/sequence.md` |

## Idioma

El texto de los diagramas va en español (regla del plugin; ver `../start/references/diagrams.md`, "Idioma"). Los nombres de los elementos son los de la tabla de elementos de la iteración.

## Generador

El generador está en `scripts/c4_drawio.py`, dentro de la carpeta de esta skill. Se ejecuta tal cual; no se lee, no se copia y no se reescribe:

```bash
python3 <carpeta-de-esta-skill>/scripts/c4_drawio.py spec.json salida.drawio
```

Ya trae todo el estilo: tipografía, colores, cajas, cilindros, personas, límites punteados y flechas. Calcula solo la altura del bloque título + etiqueta según la longitud del texto, para que la línea separadora nunca quede sobre un título largo. **No se modifica por proyecto:** un icono que no esté en la lista se pasa como `{"text": "XX", "color": "#RRGGBB"}` en el `spec.json`; si se va a repetir, se propone agregarlo a `ICONS` del plugin.

## Estilo (lo pone el script; no cambiar sin pedido explícito)

- **Tipografía:** `Helvetica, Arial, sans-serif`, siempre con reserva. Con una sola fuente, si no está instalada, draw.io la reemplaza por una más ancha y el texto se desborda. Nombre en negrita 13 px, etiqueta `[Tag]` 9 px en gris `#6B6B6B`, descripción 10 px en `#333333`.
- **Cajas:** fondo blanco, esquinas redondeadas, borde gris `#8C8C8C` de 1 px, icono cuadrado de 36x36 con color de marca, línea separadora entre título y descripción.
- **Sin colores de estado.** Todas las cajas llevan el mismo borde gris. No marcar nada como "pendiente" o "fase posterior" por iniciativa propia; si el arquitecto pide resaltar algo, preguntar qué color y qué significa.
- **Cajas de una misma fila:** quedan del mismo alto (el script iguala las que tienen la misma `y` al alto de la que más texto tiene), para que dos cilindros o dos contenedores vecinos no se vean de tamaños distintos.
- **Bases de datos y colas:** cilindro (las colas acostadas). Con nombres de tecnología largos, `w` ≈ 250–260 px (no más). Si la descripción no cabe, el script agranda el alto de la caja (en cilindros deja libre el arco inferior) y avisa por consola: cuando aparezca ese aviso, ajustar el `group` que la envuelve.
- **Personas:** figura de persona C4 de draw.io (`mxgraph.c4.person2`) en blanco, con el mismo borde gris. Una sola forma: cabeza y cuerpo se mueven juntos. El tamaño lo pone `c4_drawio.py` (regla del plugin, 2.20.0): 140 de ancho, y el cuerpo solo tan alto como su nombre (mínimo 40, más 50 de la cabeza), igual en toda la fila; el `w` y el `h` del spec no cuentan. Un nombre largo baja a dos líneas en vez de ensanchar la figura.
- **Límites (`boundary`) y grupos (`group`):** sin relleno, borde punteado gris `#B3B3B3`, etiqueta en la esquina.
- **Flechas:** ortogonales, `#333333`, punta rellena, etiqueta con el protocolo entre corchetes y fondo blanco.

Iconos disponibles en el script: `net` (.NET), `vue`, `sql`, `postgres`, `blob`, `kafka`, `entra`, `policy`, `smtp`, `aws`. Los componentes internos usan `"tag": "[Componente]"` sin icono. API, Aplicación, Dominio e Infraestructura son **capas** (grupos), no nombres de componentes.

## Layout: capas de arriba hacia abajo

El diagrama siempre fluye de arriba hacia abajo por capas lógicas, con las cajas de cada capa una al lado de la otra. Nunca todo en una sola fila ni en cuadrícula libre. Si el arquitecto pide otra disposición, se sigue la suya.

1. **Clasificar cada elemento en una capa:**
   - 0: actores;
   - 1: frontend o punto de entrada (en Componentes: Endpoints/Controllers);
   - 2: agregador o BFF, si existe;
   - 3: servicios de dominio (en Componentes: Application/CQRS y Domain);
   - 4: persistencia (en Componentes: Infrastructure/repositorios);
   - 5: workers o procesos en segundo plano.

   Los sistemas externos van en una columna a la derecha del `boundary`, alineados con la capa con la que hablan, sin `group` propio. La distancia sigue la tabla de espaciado: 60–80 px si sus flechas no llevan etiqueta y, si la llevan, el ancho de la etiqueta (en la práctica 150–180 px), para que el texto no quede sobre el borde punteado del `boundary`.
2. **Cada capa va en su propio `group`** punteado con etiqueta, sin excepción (frontend y persistencia incluidos). El `boundary` del sistema envuelve todos los `group`.
3. **Apilar las capas** con los rangos de espaciado de abajo. Ejemplo validado con render: actores en y≈110 (h=50), `boundary` en y≈290, `group` de frontend en y≈340 (h=230, caja interior en y≈395, h=145, w≈420 centrada), `group` de backend en y≈660, `group` de persistencia en y≈950 (base de datos w≈250–260 centrada).
4. **Dentro de cada capa,** repartir las cajas centradas como grupo, con 30–40 px entre hermanas.
5. **En Componentes,** cada capa de la arquitectura (Endpoints → Application → Domain → Infrastructure) es una franja propia. Si hay dos módulos lado a lado con flechas entre ellos, aplicar la separación por etiqueta (ver abajo).

- **Actores con el mismo camino, en un grupo (regla del plugin; en contexto y contenedores):** si dos o más actores tienen exactamente las mismas flechas (mismo destino y misma etiqueta), van dentro de un `group` con un nombre que los reúna ("Usuarios internos") y sale una sola flecha por camino desde el borde del grupo. Si sus flechas dicen cosas distintas ("Registra donaciones" y "Consulta reportes"), se dibujan sueltos, porque cada flecha muestra una responsabilidad.

## Espaciado (rangos)

Aplica al aire de `group` y `boundary`, no al relleno interno de las cajas. **Cada valor es un rango: quedarse por debajo del mínimo monta el texto; pasarse del máximo deja el diagrama lleno de huecos. Las dos cosas son errores.**

| Dónde | Rango |
|---|---|
| `group` → sus cajas | 30–40 px a los lados, 50–60 px arriba (para la etiqueta de 2 líneas `Nombre` + `[Group]`), 25–35 px abajo |
| `boundary` → primer `group` | 45–60 px arriba (título + `[Software System]`), 20–35 px a los lados y abajo |
| Último actor → `boundary` | 120–150 px (ahí va la etiqueta de la flecha actor → sistema, a veces de 2 líneas) |
| Entre `group` sucesivos | 80–110 px (ahí va la etiqueta de la flecha entre capas); hasta 130 px solo si esa etiqueta tiene 3 líneas |
| Entre `group` lado a lado sin flecha etiquetada | 40–60 px |
| `boundary` → columna de sistemas externos | 60–80 px sin etiquetas; con flechas etiquetadas, el ancho de la etiqueta (150–180 px) y no más de 40 px extra |
| Entre cajas unidas por una flecha horizontal etiquetada | ancho de la etiqueta: `caracteres de la línea más larga × 6.5 px + 30–40 px`, y no más de 40 px extra. Referencia validada: una etiqueta de 2 líneas de 25–35 caracteres necesita 180–220 px; con 40–60 px el texto se monta sobre las cajas |

**El `group` se ajusta a su contenido.** Su ancho es el de sus cajas (con 30–40 px entre hermanas) más el margen de la tabla; su alto, igual. Solo se ensancha para alinearse con los `group` vecinos de la misma fila o columna, y entonces todos los de esa fila toman el ancho del que más necesita.

**Las cajas no se estiran al ancho del `group`, y las del mismo tipo miden lo mismo.** En una vista, todas las cajas de componente (`[Componente]`) tienen el mismo ancho y el mismo alto, y lo mismo las de contenedor (`[Contenedor]`): el tamaño que necesita la más grande de su tipo, por defecto unos 220 × 125 px. Si un texto no cabe, se acorta la descripción o el nombre baja a dos líneas, en vez de agrandar solo esa caja. Las personas, los cilindros y los sistemas externos siguen sus propios tamaños.

## Flechas

**Siempre `exit`/`entry` explícitos** (`[x, y]`, con `[0,0]` arriba a la izquierda y `[1,1]` abajo a la derecha). Sin ellos, el script conecta centro con centro.
- Vertical entre capas: `exit: [0.5, 1]` → `entry: [0.5, 0]`.
- Horizontal entre módulos lado a lado: `exit: [1, 0.5]` → `entry: [0, 0.5]`, con el hueco calculado por el ancho de la etiqueta.
- Hacia o desde un sistema externo: por el lado que mira al `boundary`.
- **Flechas que convergen en una misma caja:** repartir los `entry` a lo ancho del borde según la posición de cada origen (2 → `0.25` y `0.75`; 3 → `0.2`, `0.5`, `0.8`). Nunca dos flechas con el mismo `entry`.
- Si la línea atravesaría una caja, desviarla con `points`. Que los cruces de bordes punteados caigan en el espacio libre entre grupos, no a lo largo de un borde.
- `label_offset: [a, o]` mueve el texto de una flecha sin mover la línea (`a` de -1 a 1, 0 = punto medio; `o` = desplazamiento perpendicular en px).

## Formato del spec.json

**Un .drawio, un spec** (regla del plugin). Cada vista va en una sola página («Una vista, una página; el estilo manda», en `start/references/diagrams.md`). Si el arquitecto pide partir una, el diagrama de varias páginas tiene un solo `spec.json`, con `"pages": [ {...}, {...} ]`: cada entrada es una página con su propio `title`, `page`, `elements` y `edges` (el mismo formato de abajo). `c4_drawio.py` genera un solo `.drawio` con todas las páginas, en ese orden. Nunca se crean `<nombre>-2.spec.json` ni un spec por página.

```json
{
  "title": "Nombre del diagrama",
  "page": [1100, 1600],
  "elements": [
    {"id": "unico", "kind": "person|boundary|group|container|external|database|queue",
     "name": "...", "tech": ".NET, Docker", "icon": "net", "tag": "[Componente]",
     "desc": "...", "x": 0, "y": 0, "w": 185, "h": 125}
  ],
  "edges": [
    {"from": "id_origen", "to": "id_destino", "label": "...", "protocol": "HTTPS / JSON", "dashed": false,
     "exit": [0.5, 1], "entry": [0.25, 0], "points": [[x1, y1], [x2, y2]], "label_offset": [-0.45, 0]}
  ]
}
```

- `boundary`: el rectángulo del sistema (`type` opcional, "Software System" por defecto; `label_bottom: true` para la etiqueta abajo).
- `group`: el rectángulo de una capa o módulo.
- `tag`: reemplaza la etiqueta por defecto bajo el nombre.
- El anidamiento es solo geométrico: cada caja va dentro del rango x/y de su `group`, con todas las coordenadas absolutas.
- `icon`: nombre de la lista o `{"text": "XX", "color": "#RRGGBB"}`.
- `status` (regla del plugin, solo en un sistema existente): `existing`, `new`, `changed` o `removed`; qué marca pone el generador está en `../start/references/diagrams.md`, "Sistema existente".

## Flujo de trabajo

1. Reunir el contenido: actores, sistema, capas, cada contenedor o componente y cada relación (origen, destino, etiqueta, protocolo).
2. Clasificar en capas, definir el `group` de cada una y calcular coordenadas con los rangos de espaciado; si hay flechas horizontales etiquetadas, calcular primero esos huecos.
3. Decidir `exit`/`entry` de cada flecha, repartiendo las convergentes.
4. Escribir el `spec.json` junto al diagrama, como `<nombre>.spec.json` (`../start/references/diagrams.md`), y generar con `scripts/c4_drawio.py`.
5. Renderizar y revisar como dice `../start/references/diagrams.md`, "Renderizar y revisar" (exportar a PNG, `check_drawio.py`, revisión del PNG y hasta tres ciclos de corrección).
6. Entregar el `.drawio`.

## Verificación antes de entregar

- [ ] Toda flecha apunta a IDs que existen (parsear con `xml.etree.ElementTree`).
- [ ] Capas apiladas de arriba hacia abajo, sin solape, cada una con su `group`, y el `boundary` envolviéndolas.
- [ ] Los actores con las mismas flechas están en un grupo con una flecha por camino.
- [ ] Los nombres coinciden con la tabla de elementos de la iteración (columna «Elemento»).
- [ ] Espaciado dentro de los rangos, ni menos ni más: actor → `boundary` (120–150 px), entre `group` (80–110 px), `group` → cajas (30–40 px a los lados) y los huecos de flechas horizontales etiquetadas.
- [ ] Cada `group` ajustado a su contenido; cajas del mismo tipo del mismo tamaño. `check_drawio.py` lo revisa ("aire de más" y "cajas de distinto tamaño").
- [ ] Ninguna caja estirada al ancho de su `group`; cilindros de nombre largo en ~250–260 px.
- [ ] Todas las flechas con `exit`/`entry` explícitos, convergentes repartidas, sin atravesar cajas.
- [ ] En el render: ningún texto desbordado ni sobre la línea separadora, ninguna etiqueta encimada.
- [ ] Ningún color distinto al gris estándar, salvo pedido explícito.
