# Diagramas

Referencia de la skill `start`. Se lee en el paso 6, en la sección 1 (diagrama de contexto) o cuando el arquitecto pide un diagrama por su cuenta.

## Diagramas

El arquitecto no tiene que pedir los diagramas: cada uno aparece en el momento de ADD que le corresponde.

| Momento | Diagrama | Pieza |
|---------|----------|-------|
| Sección 1 | Contexto (es la entrada del paso 3 de la iteración 1, CK24 §4.2.3) | `drivers` |
| Paso 6 de una iteración | Secuencia de los casos de uso primarios, con la tabla de métodos que sale de ella (las interfaces se identifican en el paso 5 y se registran en el 6, CK16 §4.3.3.4 y §4.3.3.5) | `design` |
| Paso 6 de una iteración | Las vistas que cambiaron las decisiones de los pasos 4 y 5 (CK24 §4.7) | `design` |

**El `spec.json` vive junto a su diagrama (regla del plugin).** Cada diagrama generado guarda su especificación en la misma carpeta, con el mismo nombre: `data-model.drawio` → `data-model.spec.json`, `seq-uc-01.drawio` → `seq-uc-01.spec.json`. Todo cambio al diagrama se hace en ese archivo y se vuelve a generar; el .drawio no se edita a mano. Si un diagrama no tiene su spec (por ejemplo, uno hecho antes de esta regla), se reconstruye a partir del .drawio **solo cuando ese diagrama va a cambiar**, una sola vez, se guarda junto a él y se dice en una línea. Los diagramas que no cambian se dejan como están: reconstruirlos y regenerarlos puede mover lo que ya se aprobó. Al copiar un diagrama a `views/` al cerrar la iteración, se copia también su spec. Un diagrama de varias páginas tiene **un solo** spec (con `"pages"`), nunca uno por página.

**Una vista, una página; el estilo manda (regla del plugin, 2.19.0).** Cada vista (contexto, casos de uso, contenedores, componentes, despliegue, secuencia, modelo de datos) es un solo dibujo en una sola página: la aplicación junto a su base de datos, el actor junto a lo que usa. Primero va el estilo: aire generoso, grupos con espacio, capas de arriba hacia abajo. **Para que se lea no se encoge el lienzo ni se quita aire.** La letra impresa debe llegar a 7 pt; `check_drawio.py` la calcula con la hoja del proyecto y el lado que manda, y da ERROR por debajo. Para llegar, en este orden y sobre la misma disposición:
1. Las notas que no son del diagrama salen del dibujo y van como «*Nota.* …» en la línea que sigue a la imagen en el `.md`; el Word la pone bajo la figura.
2. Se acorta la tecnología o la descripción, **nunca el nombre**: el nombre es la clave que se repite en las tablas, los ADR y la bitácora. Cambiar un nombre se le pregunta al arquitecto.
3. Se sube la letra con `"font_scale"` en el spec (por ejemplo 1.35): agranda todos los textos sin mover nada, así la vista se sigue regenerando desde su spec y nadie edita el `.drawio` a mano. Después de cada cambio de escala corre `check_drawio.py`: si un texto deja de caber, se vuelve al punto 2.
4. Una vista ancha (por ejemplo, el despliegue) va en página horizontal: su `"page"` en el spec es más ancho que alto, y el Word la pone sola en una página horizontal.

Dividir o reacomodar una vista requiere la aprobación del arquitecto. Si con esto no llega a 7 pt, se le informa cuánto se alcanza; si lo acepta, queda en `it-N/log.md` como decisión suya y en el spec como `"min_pt_aceptado": <pt>` con `"excepcion": "<fecha y texto de la entrada de la bitácora>"` (el texto entre comillas, nunca el número de línea, que cambia si se agregan entradas): desde ahí `check_drawio.py` solo da ERROR por debajo de esa medida, y el revisor no la marca. La única vista con dos páginas sin preguntar es el modelo de datos, porque su pestaña 2 es la misma vista con los nombres del código.

**Los textos de una vista no se reescriben sin aprobación (regla del plugin, 2.19.0).** Etiquetas, nombres y descripciones, incluidas normalizaciones como «verbo + objeto» o «Nombre [tecnología]», se cambian solo después de mostrar una tabla por elemento: Elemento | Antes | Ahora | Qué se pierde. Cambiar de forma está permitido; perder información (un servicio, un ID, un protocolo, una condición como «dentro de la VPC») no, salvo que el arquitecto lo apruebe. `check_drawio.py --diff <anterior> <nuevo>` arma esa comparación: por elemento, lo que cambia y lo que desaparece; un [PIERDE] o un [SALE] se revisa con el arquitecto.

**Hoja del documento (regla del plugin, 2.19.0).** Sale de `architecture/add/page.json`, por ejemplo `{"size": "A4", "margin_in": 1}` o `{"size": "carta", "margin_cm": 2.5}`. La usan `check_drawio.py` y los dos Word, así que miden igual: ancho y alto útiles de la hoja menos márgenes y pie de figura, el mismo alto para todas las vistas. Si falta, los dos lo avisan y usan carta con márgenes de 1 pulgada; el plugin propone crearlo con la hoja del proyecto.

**Vigente e historial (regla del plugin).** `views/` tiene las vistas vigentes; `round-R/it-N/diagrams/` es la foto de la iteración N al cerrarse: guarda sus diagramas, sus specs, sus imágenes y el `README.md` que lo dice, y después del cierre no se toca. Cuando el plugin crea, cambia o rehace un diagrama, la respuesta dice la ruta exacta del archivo; si existe otra copia con el mismo nombre en otra carpeta, dice cuál es la vigente y cuál el historial.

**Idioma (regla del plugin, desde la 2.18).** Todo va en español: diagramas (contexto, casos de uso, contenedores, componentes, secuencias, despliegue y la primera pestaña del modelo de datos), documentos y respuestas. Los servicios y las tecnologías se nombran como se llaman (CloudFront, PostgreSQL, Cognito, ASP.NET Core); un tipo de recurso de un servicio se traduce y lleva el servicio entre corchetes («Punto de enlace de S3 [Amazon VPC, tipo gateway]», no «[VPC endpoint gateway]»). Los IDs no cambian (UC-01, QA-05, ADR-001). El inglés va en un solo lugar: la columna «Nombre en el código» de las tablas del paso 6 (elementos, mensajes de las secuencias e interfaces), y la segunda pestaña del modelo de datos (`data`), para el desarrollador. El nombre en español y el nombre en el código de cada elemento se fijan una sola vez, cuando se instancia en el paso 5, en la tabla de elementos del paso 6; después no se traducen de otra forma. En el texto, los elementos se nombran solo en español.
- **Ids estables.** El id de cada elemento en el spec (`r_app`, `inventory`) no cambia aunque cambie su nombre o su idioma: así se sabe que es el mismo elemento.
- **Proyectos que venían en inglés.** Las fotos de las iteraciones cerradas se quedan como están. Las vistas vigentes y los diagramas de las secciones 1 y 2 (contexto y casos de uso) se regeneran en español, con los mismos ids, antes de abrir la iteración siguiente o el paso 1. Es un cambio de presentación: no reabre las secciones 1 y 2, no cambia su contenido y no agrega fila al control del documento. El registro lo dice en su introducción («Desde la iteración N, los diagramas van en español»).

**Borradores y pruebas (regla del plugin).** Una prueba o alternativa para que el arquitecto compare va en `it-N/diagrams/drafts/` del proyecto, nunca en una carpeta temporal: el arquitecto debe poder abrirla. Al decidir, la elegida reemplaza a la vigente y la carpeta de borradores se vacía.

**Flechas y estilos (regla del plugin, 2.19.0).** Una flecha sale del elemento que hace la relación, y su etiqueta dice solo lo que hace ese elemento; si otro elemento usa el mismo camino, lleva su propia flecha o su fila en la tabla dice «ruta que no se dibuja». El título de la fila de relaciones nombra al elemento de donde sale la flecha. La misma relación lleva el mismo texto y protocolo en todas las vistas. Si un mismo estilo (punteado, color) significa dos cosas, la «Nota.» de la figura dice qué es cada una.

**Actores con el mismo camino (regla del plugin).** En los diagramas de contexto, contenedores y despliegue, los actores que tienen las mismas flechas van en un grupo y sale una sola flecha por camino. Cada skill de estilo dice cómo (`c4`: `group`; `aws`: `kind: "actors"`). Un actor con un camino distinto va suelto.

**Sistema existente (regla del plugin).** Los diagramas que el sistema ya tiene (.drawio, imágenes, figuras de un documento) no se copian ni se editan: se **reconstruyen** en la iteración 1 de entendimiento (`../../design/references/existing-system.md`). Solo se reconstruye lo que está en producción: una vista TO-BE, una propuesta o la variante que no se construyó no se reconstruye; sus decisiones van a "Notas para el diseño" como candidatas. `extract_sources.py` convierte cada .drawio a texto (elementos, en qué grupo están y flechas); con eso, y con lo que digan los documentos y el código, se arma el `spec.json` en el formato de la skill de estilo y se genera. Se conservan los nombres del original, en español; si están en otro idioma, el nombre en español y el nombre en el código se fijan en la tabla de elementos, como en cualquier diagrama. Lo que el original no deja claro (una flecha sin etiqueta, una caja sin descripción) se pregunta, no se inventa. Desde la iteración 2, cada elemento lleva `status`: `new` si lo agrega esta ronda, `changed` si cambia, `removed` si se retira; sin `status`, es existente. En el `spec.json`, `status` es `existing` (por defecto, sin marca), `new`, `changed` o `removed`; el generador pone la etiqueta NEW, CHANGED o REMOVED en la esquina de la caja (REMOVED además la atenúa con borde gris punteado) y una leyenda debajo del contenido. El diagrama de la iteración 1 no lleva marcas.

Si el arquitecto pide un diagrama por su cuenta:
- **Solo presentación** (mover cajas, corregir una etiqueta, mejorar el estilo, sin cambiar lo que muestra): es una corrección. Se hace con la skill de estilo sobre la vista vigente (`architecture/add/3-design-process/views/`, o el diagrama de la sección 1 o 2), no agrega fila al control del documento (`document`, "Versión y control del documento") y no abre iteración. Las fotos de las iteraciones no se tocan.
- **Cambia lo que muestra** (un elemento, una relación, una responsabilidad): es diseño. Decir que requiere una iteración y ofrecer abrirla, para que la decisión quede registrada.

## Renderizar y revisar (regla del plugin)

Vale para `c4`, `data` y `aws`, y para las imágenes del documento. Es el único lugar donde están estos comandos.

**Exportar.** Herramienta, la primera disponible:
1. **draw.io Desktop** (en Mac, si `drawio` no está en el PATH, `/Applications/draw.io.app/Contents/MacOS/draw.io`):
   - `drawio -x -f png -s 2 -o <salida>.png <archivo>.drawio`. Escala 2: unos 500 ppp a lo ancho de la hoja, nítido al imprimir y al hacer zoom.
   - **draw.io corta las páginas grandes sin avisar**: el PNG sale del tamaño correcto, pero con el final en blanco (a escala 2 se vio con páginas de unos 4.000 px de ancho). Una página de más de 2.000 px de ancho se exporta a escala 1, y se mira la imagen completa antes de usarla. El generador del Word avisa una imagen cortada; ese Word no se entrega.
   - Varias páginas (solo el modelo de datos, o una vista que el arquitecto pidió partir): cada página con `-p <número de página, desde 1>` y nombre `<archivo>-<n>.png`. El modelo de datos con dos pestañas se exporta como `data-model.png` (`-p 1`) y `data-model.en.png` (`-p 2`).
   - El documento usa solo PNG. El SVG de draw.io no sirve en Word: cada texto va adentro como imagen y Word lo dibuja borroso.
2. **Playwright con Chromium**, en una carpeta temporal de la sesión, cargando el `.drawio` en el visor de draw.io. No instala nada en el sistema del arquitecto.
3. **Sin verificación visual:** se entrega el `.drawio` marcado "sin verificación visual" y el arquitecto lo revisa en su editor.

Las herramientas se verifican una vez por sesión, antes del primer dibujo. Nunca se instala sin permiso ni se bloquea el paso por una herramienta.

**Si el generador dice "ERROR: … flechas hacia elementos que no existen"**, no escribió el `.drawio`: se corrige en el `spec.json` el `from` o el `to` que nombra (casi siempre un id mal escrito) y se genera otra vez (regla del plugin).

**Revisar.**
1. Antes de renderizar, correr `python3 <carpeta de start>/scripts/check_drawio.py <archivo>.drawio` (cajas encimadas, texto que no cabe, flechas que cruzan cajas, etiquetas encimadas, aire de más y cajas del mismo tipo con tamaños distintos) y corregir en el `spec.json` los avisos reales; así el render llega casi limpio.
2. Revisar el PNG una sola vez: si la herramienta permite subagentes, con el subagente `diagram-checker` del plugin (se le pasa la ruta del PNG y los avisos de `check_drawio.py`; devuelve solo la lista de problemas de dibujo y la imagen no se queda en la conversación); si no, mirándolo directamente. Anotar todos los problemas que se vean (texto desbordado o cortado, etiquetas encimadas, flechas que atraviesan cajas, cruces).
3. Si no hay problemas, se entrega. Si los hay, se corrigen todos en un solo ajuste del `spec.json`, se renderiza otra vez y **se vuelve a revisar el PNG nuevo** (obligatorio después de cada corrección, también si se cambió el margen o una sola etiqueta: nunca se entrega un diagrama corregido sin mirar). Se repite solo mientras esa nueva revisión muestre un problema, con un máximo de tres ciclos en total. Si después del tercero queda algo, se entrega igual y se dice qué quedó, para que el arquitecto decida si vale otra vuelta.
4. Si no se puede renderizar, se dice y se entrega como "sin verificación visual". Nunca se presenta un diagrama como verificado sin haberlo visto.
