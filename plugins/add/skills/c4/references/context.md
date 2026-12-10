# Diagramas de contexto

Referencia de la skill `c4`. Se lee antes de escribir el `spec.json` de un diagrama de contexto; lo común (estilo, capas, espaciado, flechas, formato del spec) está en `SKILL.md`.

Reglas verificadas con render, tras corregir una caja de sistema estirada a 720x220 y una flecha que atravesaba el título del límite:
- **La caja del sistema mide igual que los sistemas externos** (referencia: `280x115`) y nunca se estira para alcanzar a los actores: las flechas se adaptan a la caja, no la caja a las flechas. Descripción breve (~110–120 caracteres, 3 líneas); el detalle va en el diagrama de contenedores.
- **Qué va dentro del límite de la organización (regla del plugin):** la gente de la organización y los sistemas que son suyos, aunque el producto sea de un tercero (su tenant de identidad, su correo corporativo). Afuera quedan las personas de otras organizaciones y los servicios de terceros. `[External System]` significa fuera del sistema que se diseña, no fuera de la organización: un sistema externo puede estar dentro del límite. Si no se sabe de quién es, queda afuera con su pregunta (PA) en la descripción; si la respuesta lo cambia, es una corrección del diagrama. Los actores internos van dentro del límite, en la fila de arriba, y los externos afuera, a un lado. Nunca se dibuja un límite que encierre solo al sistema.
- **Sin una sola fila larga (regla del plugin):** con muchos actores o sistemas externos se reparten en filas arriba y abajo del sistema, en vez de alinearlos todos en una fila muy ancha.
- **Actores:** con 4 actores (140 px de ancho, centros cada 160 px, fila centrada sobre la caja):
  - Los dos centrales bajan rectos, con `entryX = (centro_actor − x_caja) / ancho_caja` (referencia: `0.214` y `0.786`).
  - Los dos de los extremos bajan hasta una franja ~30 px por encima del límite de la organización, giran hacia adentro con `points` y entran por arriba, por fuera de los centrales (referencia: `0.089` y `0.911`). Así ninguna flecha cruza a otra.
- **Etiquetas de los actores a la misma altura:** `label_offset` ≈ `[-0.45, 0]` en las flechas rectas y ≈ `[-0.7, 0]` en las que hacen codo, alineadas en el tramo vertical superior.
- **Etiqueta del límite de la organización abajo a la izquierda** (`"label_bottom": true` en el `boundary`) cuando los actores entran desde arriba; si queda arriba, la flecha del primer actor la atraviesa. Padding del límite: ~30 px arriba y a los lados, ~55 px abajo, medido sobre todo lo que encierra (actores internos incluidos).
- **Sistemas externos con flechas horizontales rectas:** salir en `exit: [1, 0.25]` y `[1, 0.75]` y calcular el `entryY` del destino para que coincida con esa altura exacta (con `0.5` por defecto se forma un codo). Hueco caja–externos ≥ 180 px.
