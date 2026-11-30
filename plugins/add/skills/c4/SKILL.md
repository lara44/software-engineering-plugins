---
name: "c4"
description: "Usar para crear o actualizar un diagrama C4 (contexto, contenedores o componentes) o un diagrama de secuencia entre sus elementos como archivo .drawio editable, con el estilo de referencia del arquitecto: capas de arriba hacia abajo y grupos punteados. No aplica a despliegue AWS ni a modelos de datos."
---

# Estilo C4 (draw.io)

Genera diagramas C4 (Contexto, Contenedores o Componentes) como `.drawio` editables, con el estilo visual y la disposición en capas del diagrama de referencia del arquitecto. Los rangos de espaciado de esta skill se validaron renderizando: no salirse de ellos para ahorrar espacio. Un diagrama alto o ancho es preferible a uno apretado o con texto desbordado.

Al responder al arquitecto, antes de la primera respuesta se lee `../start/references/responses.md` (ruta desde la carpeta de esta skill) y la respuesta sigue ese estándar: estado (si se trabaja dentro del proceso ADD), línea principal en negrita ("**Listo:**" con el diagrama generado, o "**Encontré:**" si algo no cuadra), detalle, alertas y cierre.

Si solo piden explicar o documentar una arquitectura sin diagrama, esta skill no aplica.

## Idioma

Todo el texto de los diagramas va en inglés (regla del plugin; ver `../start/references/diagrams.md`, "Idioma de los diagramas"): nombres, descripciones, tecnologías, etiquetas de flechas y títulos. Los nombres de los elementos son los de la tabla "Elemento | Responsabilidad" de la iteración. Los IDs (UC-01…) no cambian.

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
- **Personas:** figura de persona C4 de draw.io (`mxgraph.c4.person2`) en blanco, con el mismo borde gris. Una sola forma: cabeza y cuerpo se mueven juntos. Mismo ancho que antes (120 por defecto); un nombre largo baja a dos líneas en vez de ensanchar la figura.
- **Límites (`boundary`) y grupos (`group`):** sin relleno, borde punteado gris `#B3B3B3`, etiqueta en la esquina.
- **Flechas:** ortogonales, `#333333`, punta rellena, etiqueta con el protocolo entre corchetes y fondo blanco.

Iconos disponibles en el script: `net` (.NET), `vue`, `sql`, `postgres`, `blob`, `kafka`, `entra`, `policy`, `smtp`, `aws`. Los componentes internos usan `"tag": "[Component]"` sin icono. Endpoints, Application, Domain e Infrastructure son **capas** (grupos), no nombres de componentes.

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

### Reglas de la vista de componentes

Estas reglas definen qué muestra la vista; el estilo y el espaciado de arriba definen cómo se dibuja. Si chocan, gana el contenido: se cambia la disposición o se parte el diagrama, nunca se quita información.

1. **Las capas son grupos; los componentes tienen nombre propio.** Dentro de cada módulo con capas, cada capa (Presentation, Application (CQRS), Domain, Infrastructure) es un `group`, y dentro van los componentes con el nombre de lo que decidió el paso 5: "Comandos y consultas", "Contrato de Inventario", "Agregado Lote y asignación FEFO", "Calculador de riesgo", "Remisión PDF". No se repite la misma plantilla ("Endpoints de X", "Aplicación de X", "Dominio de X", "Infraestructura de X") en cada módulo. Los módulos más simples pueden ir con menos detalle (por ejemplo, una sola caja o sus capas sin desglose), pero con sus flechas.
2. **Cada dependencia es una flecha con etiqueta y tecnología.** Dentro de un módulo ("Usa agregados", "Implementa repositorios") y entre módulos ("Aparta lotes por FEFO [Interfaz, misma transacción]", "Lee existencias [Interfaz, solo lectura]"). Una relación nunca se reemplaza por texto dentro de una caja ("Usa los contratos de…"), y no hay flechas sin etiqueta. Los contratos entre módulos que decidió el diseño se dibujan como componentes.
3. **Los elementos externos al contenedor van afuera, con su flecha y su protocolo:** las aplicaciones que lo llaman (la aplicación web, "HTTPS / JSON"), la base de datos ("SQL"), el almacenamiento ("AWS SDK / HTTPS") y los sistemas externos. También el punto de entrada común del contenedor si el diseño lo tiene (por ejemplo, el anfitrión de la API).
4. **Si la vista ya existía** (en una iteración anterior, en `3-design-process/views/` o en `sources/previous-design/`), se parte de ella y se cambia solo lo que decidió esta iteración. Antes de dibujar, se lee la versión anterior y se dice qué cambia.
5. **Si no cabe, se parte en varios diagramas** (por ejemplo, uno con los módulos centrales y otro con los módulos simples, con los elementos externos que toca cada uno). Un aviso de `check_drawio.py` o del revisor visual se resuelve moviendo cajas, separando grupos o partiendo el diagrama; quitar cajas o flechas para que el revisor no dé avisos no es una corrección válida.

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

**Las cajas no se estiran al ancho del `group`, y las del mismo tipo miden lo mismo.** En una vista, todas las cajas de componente (`[Component]`) tienen el mismo ancho y el mismo alto, y lo mismo las de contenedor (`[Container]`): el tamaño que necesita la más grande de su tipo, por defecto unos 220 × 125 px. Si un texto no cabe, se acorta la descripción o el nombre baja a dos líneas, en vez de agrandar solo esa caja. Las personas, los cilindros y los sistemas externos siguen sus propios tamaños.

## Flechas

**Siempre `exit`/`entry` explícitos** (`[x, y]`, con `[0,0]` arriba a la izquierda y `[1,1]` abajo a la derecha). Sin ellos, el script conecta centro con centro.
- Vertical entre capas: `exit: [0.5, 1]` → `entry: [0.5, 0]`.
- Horizontal entre módulos lado a lado: `exit: [1, 0.5]` → `entry: [0, 0.5]`, con el hueco calculado por el ancho de la etiqueta.
- Hacia o desde un sistema externo: por el lado que mira al `boundary`.
- **Flechas que convergen en una misma caja:** repartir los `entry` a lo ancho del borde según la posición de cada origen (2 → `0.25` y `0.75`; 3 → `0.2`, `0.5`, `0.8`). Nunca dos flechas con el mismo `entry`.
- Si la línea atravesaría una caja, desviarla con `points`. Que los cruces de bordes punteados caigan en el espacio libre entre grupos, no a lo largo de un borde.
- `label_offset: [a, o]` mueve el texto de una flecha sin mover la línea (`a` de -1 a 1, 0 = punto medio; `o` = desplazamiento perpendicular en px).

## Diagramas de Contexto

Reglas verificadas con render, tras corregir una caja de sistema estirada a 720x220 y una flecha que atravesaba el título del límite:
- **La caja del sistema mide igual que los sistemas externos** (referencia: `280x115`) y nunca se estira para alcanzar a los actores: las flechas se adaptan a la caja, no la caja a las flechas. Descripción breve (~110–120 caracteres, 3 líneas); el detalle va en el diagrama de contenedores.
- **Actores:** con 4 actores (140 px de ancho, centros cada 160 px, fila centrada sobre la caja):
  - Los dos centrales bajan rectos, con `entryX = (centro_actor − x_caja) / ancho_caja` (referencia: `0.214` y `0.786`).
  - Los dos de los extremos bajan hasta una franja ~30 px por encima del límite de la organización, giran hacia adentro con `points` y entran por arriba, por fuera de los centrales (referencia: `0.089` y `0.911`). Así ninguna flecha cruza a otra.
- **Actores con el mismo camino, en un grupo (regla del plugin; también en la vista de contenedores):** si dos o más actores tienen exactamente las mismas flechas (mismo destino y misma etiqueta), van dentro de un `group` con un nombre que los reúna ("Usuarios internos") y sale una sola flecha por camino desde el borde del grupo. Si sus flechas dicen cosas distintas ("Registra donaciones" y "Consulta reportes"), se dibujan sueltos, porque cada flecha muestra una responsabilidad.
- **Etiquetas de los actores a la misma altura:** `label_offset` ≈ `[-0.45, 0]` en las flechas rectas y ≈ `[-0.7, 0]` en las que hacen codo, alineadas en el tramo vertical superior.
- **Etiqueta del límite de la organización abajo a la izquierda** (`"label_bottom": true` en el `boundary`) cuando los actores entran desde arriba; si queda arriba, la flecha del primer actor la atraviesa. Padding del límite: ~30 px arriba y a los lados, ~55 px abajo.
- **Sistemas externos con flechas horizontales rectas:** salir en `exit: [1, 0.25]` y `[1, 0.75]` y calcular el `entryY` del destino para que coincida con esa altura exacta (con `0.5` por defecto se forma un codo). Hueco caja–externos ≥ 180 px.

## Formato del spec.json

```json
{
  "title": "Nombre del diagrama",
  "page": [1100, 1600],
  "elements": [
    {"id": "unico", "kind": "person|boundary|group|container|external|database|queue",
     "name": "...", "tech": ".NET, Docker", "icon": "net", "tag": "[Component]",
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

## Diagramas de casos de uso

Para el modelo de casos de uso de los requisitos (CK16 §4.2.1, figura 4.1): el sistema como un límite con sus casos de uso adentro y los actores afuera, unidos por líneas sin flecha. El generador está en `scripts/usecase_drawio.py`; se ejecuta tal cual, sin leerlo ni modificarlo. El tercer argumento, opcional, escribe una vista previa SVG con la misma geometría para revisarla cuando no hay forma de exportar el PNG.

```bash
python3 <carpeta-de-esta-skill>/scripts/usecase_drawio.py spec.json use-cases.drawio [vista-previa.svg]
```

```json
{
  "system": "Order System",
  "actors": [
    {"id": "ven", "name": "Salesperson", "side": "left"},
    {"id": "sup", "name": "Supervisor", "side": "right"}
  ],
  "usecases": [
    {"id": "UC-01", "name": "Register order"},
    {"id": "UC-03", "name": "Confirm order"},
    {"id": "UC-02", "name": "Query orders"}
  ],
  "links": [["ven", "UC-01"], ["ven", "UC-03"], ["sup", "UC-02"]]
}
```

- Solo los actores que interactúan con el sistema (los que "no usan el sistema" no van). Los casos de uso retirados no van.
- Para que las líneas no se crucen: repartir los actores a izquierda y derecha, ordenar los casos de uso en bloques por actor y poner los casos que comparten dos actores en el borde entre sus bloques (por ejemplo, el caso compartido por el actor de arriba a la izquierda y el de la derecha va al final del primer bloque). El generador ancla cada línea al extremo de la elipse que mira al actor, así que no roza las elipses vecinas.
- Color por área funcional, como la figura 4.1 de CK16: cada caso de uso lleva `"group"` y la spec lista `"groups"` con su nombre; el generador asigna los colores y dibuja la leyenda. Las áreas salen del dominio (los contextos del modelo de dominio, si existe) y el arquitecto las confirma; sin áreas, el diagrama va sin color.

## Diagramas de secuencia

Para mostrar cómo interactúan los elementos en un caso de uso (CK24 §4.6), con el mismo estilo de los diagramas C4. El generador está en `scripts/seq_drawio.py` y se usa igual que el de C4: se ejecuta tal cual, sin leerlo ni modificarlo.

```bash
python3 <carpeta-de-esta-skill>/scripts/seq_drawio.py spec.json salida.drawio
```

```json
{
  "title": "UC-03 Confirm order",
  "participants": [
    {"id": "u", "name": "Salesperson", "kind": "person"},
    {"id": "web", "name": "Web Application", "tag": "Container"},
    {"id": "ped", "name": "Orders", "tag": "Module"},
    {"id": "cli", "name": "Customers", "tag": "Module"}
  ],
  "messages": [
    {"from": "u", "to": "web", "label": "Confirms the order"},
    {"from": "web", "to": "ped", "label": "confirmOrder(order)"},
    {"from": "ped", "to": "cli", "label": "getCustomer(customerId)"},
    {"from": "cli", "to": "ped", "label": "customer", "reply": true},
    {"from": "ped", "to": "ped", "label": "validateProgram(order)"},
    {"from": "ped", "to": "web", "label": "confirmation", "reply": true}
  ]
}
```

**Cómo es una secuencia (como en el libro).** La secuencia sirve para descubrir las interfaces de los elementos: modelando el intercambio en ejecución salen las operaciones de cada uno, que se registran en la tabla "Nombre del método | Descripción" (CK16 §4.3.3.4 y §4.3.3.5).
- **Participantes:** la persona, la aplicación web y los elementos instanciados en la iteración, con los nombres de las vistas C4, más los almacenes. Al nivel en que se diseñó la iteración (en la de funcionalidad primaria, los módulos); no se agregan piezas internas que la iteración no instanció.
- **Mensajes entre elementos: operaciones**, con el nombre que tendrá en el código y sus parámetros principales (`createLots(lines)`), en inglés como todo el diagrama. Solo los mensajes de la persona van en lenguaje del negocio («Registers the reception»), porque no son operaciones.
- **Respuestas (regla del plugin, notación UML):** toda consulta que devuelve datos lleva su respuesta (`"reply": true`, flecha punteada) con lo que devuelve (`donor`). Las escrituras no la llevan, salvo que el flujo use lo que devuelven.
- **Debajo, la tabla del libro** (en `design`, paso 6): "Nombre del método | Descripción", agrupada por elemento, con cada operación que aparece en la secuencia. La descripción va en lenguaje natural: es la que explica la operación a quien no lee el diagrama.

- Los participantes van de izquierda a derecha en el orden del spec; el que inicia, primero. Sus nombres son exactamente los de las vistas C4.
- El script calcula posiciones, anchos y separación; no se pasan coordenadas. Numera los mensajes.
- `"reply": true` dibuja la respuesta punteada con punta abierta. Un mensaje de un participante a sí mismo se dibuja como un lazo.
- Un diagrama por caso de uso, solo con el flujo principal. Si pasa de 12 mensajes sin contar las respuestas, partirlo o resumir los pasos internos; no se juntan dos pasos con sentido propio solo para quedar en el límite.
- Se verifica como cualquier otro diagrama (ver "Verificación antes de entregar").

## Flujo de trabajo

1. Reunir el contenido: actores, sistema, capas, cada contenedor o componente y cada relación (origen, destino, etiqueta, protocolo).
2. Clasificar en capas, definir el `group` de cada una y calcular coordenadas con los rangos de espaciado; si hay flechas horizontales etiquetadas, calcular primero esos huecos.
3. Decidir `exit`/`entry` de cada flecha, repartiendo las convergentes.
4. Escribir el `spec.json` junto al diagrama, como `<nombre>.spec.json` (`../start/references/diagrams.md`), y generar con `scripts/c4_drawio.py`.
5. Renderizar a PNG y mirarlo (draw.io Desktop: `drawio -x -f png -o salida.png salida.drawio`; en Mac, si `drawio` no está en el PATH, `/Applications/draw.io.app/Contents/MacOS/draw.io`). Antes de renderizar, correr `python3 <carpeta de start>/scripts/check_drawio.py salida.drawio` (calcula cajas encimadas, texto que no cabe, flechas que cruzan cajas, etiquetas encimadas, aire de más y cajas del mismo tipo con tamaños distintos) y corregir en el `spec.json` los avisos reales; así el render llega casi limpio. Después, revisar el PNG una sola vez: si la herramienta permite subagentes, con el subagente `diagram-checker` del plugin (se le pasa la ruta del PNG y los avisos de `check_drawio.py`; devuelve solo la lista de problemas de dibujo y la imagen no se queda en la conversación); si no, mirándolo directamente. Anotar todos los problemas que se vean (texto desbordado o cortado, etiquetas encimadas, flechas que atraviesan cajas, cruces). Si no hay problemas, se entrega. Si los hay, corregirlos todos en un solo ajuste del `spec.json`, renderizar otra vez y **volver a revisar el PNG nuevo** (obligatorio después de cada corrección, también si se cambió el margen o una sola etiqueta: nunca se entrega un diagrama corregido sin mirar); se repite solo mientras esa nueva revisión muestre un problema, con un máximo de tres ciclos en total. Si después del tercero queda algo, se entrega igual y se dice qué quedó, para que el arquitecto decida si vale otra vuelta. Si no se puede renderizar, decirlo y entregar como "sin verificación visual".
6. Entregar el `.drawio`.

## Verificación antes de entregar

- [ ] Toda flecha apunta a IDs que existen (parsear con `xml.etree.ElementTree`).
- [ ] Capas apiladas de arriba hacia abajo, sin solape, cada una con su `group`, y el `boundary` envolviéndolas.
- [ ] Los actores con las mismas flechas están en un grupo con una flecha por camino.
- [ ] Todo el texto del diagrama está en inglés y los nombres coinciden con la tabla "Elemento | Responsabilidad" de la iteración.
- [ ] Espaciado dentro de los rangos, ni menos ni más: actor → `boundary` (120–150 px), entre `group` (80–110 px), `group` → cajas (30–40 px a los lados) y los huecos de flechas horizontales etiquetadas.
- [ ] Cada `group` ajustado a su contenido; cajas del mismo tipo del mismo tamaño. `check_drawio.py` lo revisa ("aire de más" y "cajas de distinto tamaño").
- [ ] Ninguna caja estirada al ancho de su `group`; cilindros de nombre largo en ~250–260 px.
- [ ] Todas las flechas con `exit`/`entry` explícitos, convergentes repartidas, sin atravesar cajas.
- [ ] En el render: ningún texto desbordado ni sobre la línea separadora, ninguna etiqueta encimada.
- [ ] Ningún color distinto al gris estándar, salvo pedido explícito.
