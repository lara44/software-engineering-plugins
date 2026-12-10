# Cambios después de aprobar

Referencia de `start` y de `drivers` (único lugar con estas reglas). Se lee cuando el arquitecto pide cambiar algo ya aprobado o cerrado, o cuando algo cambia en una sección ya aprobada.

## Cambios después de aprobar

| Qué cambia | Cómo se trata |
|------------|---------------|
| Algo que no altera ninguna decisión ni el estado de un driver (redacción, nombre de un elemento, presentación de un diagrama) | **Corrección**: se hace con la skill del archivo. Si solo cambia la presentación, no agrega fila al control; si cambia información, sí (`document`, "Versión y control del documento") |
| Una decisión de una iteración cerrada, mientras el diseño sigue en curso | **Iteración nueva**, cuyo objetivo es revisar esa decisión. La iteración vieja no se toca |
| Información nueva después de terminar el diseño (visita, revisión, cambio de requisitos) | **Ronda nueva**: primero se actualizan las secciones 1 y 2 con `drivers` si cambiaron, luego `design` registra el paso 1 de la ronda y su tablero |
| Un driver, con el diseño en curso | Se ajusta con `drivers` y se refleja en el tablero; si el cambio afecta decisiones de iteraciones cerradas, se atiende con una iteración nueva |

En todos los casos:
- Las iteraciones cerradas y sus fotos no se editan. Única excepción: si una tabla de una iteración cerrada no sigue el formato del método (por ejemplo, a la tabla del paso 7 le faltan drivers), se corrige con aprobación explícita del arquitecto, sin cambiar ninguna decisión ni ningún estado ya registrado, y se anota como corrección en el control del documento, porque agrega información (`document`, "Versión y control del documento"). Otra excepción: pasar la historia a la bitácora (`log.md`) al actualizar a la 2.17, que no cambia el diseño (`design`, "Bitácora"). Tercera excepción (regla del plugin, 2.17.1): **ventana de corrección de la última iteración cerrada.** Mientras no se abra la iteración siguiente, nadie se apoya todavía en la última cerrada, así que su forma se puede corregir sin reabrirla:
  1. Solo la última iteración cerrada de la ronda en curso, y solo mientras no exista la siguiente. Al abrirla, la ventana se cierra. Las fotos de las iteraciones anteriores no entran.
  2. Solo forma: el largo de la decisión y de la fundamentación, el número de filas del paso 5 (juntar filas del mismo elemento), el nivel de detalle y lo que no es un elemento. Lo que se saca no se borra: el diseño detallado del paso 5 pasa a las interfaces o a la tabla de elementos del paso 6; si no tiene dónde ir, se queda. Se puede quitar lo que ya está escrito en otro lugar (un ADR, el paso 6), diciendo dónde. **Un ADR aprobado no se edita** para recibir lo que se saca. Cada decisión conserva su propia fila: juntar filas solo vale para filas que dicen lo mismo de un elemento. Si cambia una decisión, no es una corrección: va en una iteración nueva.
  3. **Fotos de la última iteración cerrada.** Una foto cuyo diagrama está en `views/` puede reemplazarse por la vista vigente, que ya sigue las reglas actuales (por ejemplo, la regla 0). No se dibuja nada nuevo: se copian el `.drawio` y su spec, se exportan sus páginas a `it-N/diagrams/images/`, se borran las imágenes de páginas que ya no existen (quedan en el commit previo) y se actualizan los enlaces del paso 6 y el `README.md` de la carpeta. Solo si `check_add.py ventana --fotos` dice OK para esa foto: da ERROR si la iteración cambió por dentro un módulo que la vista vigente cierra (comparado con la foto de la iteración anterior), y entonces esa foto se queda.
  4. Autorización explícita del arquitecto y un commit previo, que hace él (el plugin nunca hace commit; `check_add.py git` le dice si hay cambios sin confirmar). Primero se muestra una tabla con cada cambio (antes y después), y no se toca nada hasta que el arquitecto la apruebe.
  5. Antes de corregir: `check_add.py ventana --foto`. Después: `check_add.py ventana`, que da ERROR si cambió un driver, un supuesto, un ADR citado, el archivo de un ADR, un elemento del paso 5 o del paso 6, o la tabla del paso 7, y si ya existe una iteración posterior. Cada ERROR se revierte.
  6. Los documentos se generan con un tercer número de versión (por ejemplo, 5.4.2) y una fila en el control ("Corrección de forma de la iteración N."), porque cambia lo que dice el registro (`document`, "Versión y control del documento"). La corrección se anota en la bitácora de la iteración (`log.md`).
- Un ADR reemplazado cambia de estado ("Reemplazado por ADR-0xx"), no de contenido (Nygard, 2011).
- Los drivers que una revisión afecta vuelven a "parcialmente abordado" en el tablero.

## Cambiar una sección aprobada (secciones 1 y 2)

Cuando las secciones ya están aprobadas y algo cambia (una respuesta de un interesado, una revisión, un requisito nuevo):

1. Mostrar en una tabla corta qué cambia y qué afecta (incluida la otra sección si depende del cambio: un actor nuevo en el caso de negocio puede pedir casos de uso) (escenarios, restricciones, decisiones de qué iteraciones) antes de tocar nada.
2. Con la aprobación del arquitecto, aplicar el cambio y anotarlo en "Cambios después de la aprobación" del archivo de esa sección, con la fecha, el motivo y dónde se atiende: "Corrección" si no altera ninguna decisión ni driver del diseño en curso; si no, la iteración o la ronda nueva que lo atiende (lo decide el arquitecto con la tabla de arriba).
3. La sección cambiada vuelve a `borrador` hasta que el arquitecto la apruebe de nuevo con el mismo cierre.

Un caso de uso, escenario, restricción o supuesto que se elimina sale de su tabla. Si todavía no lo cita ninguna iteración cerrada ni un documento generado con ADD (por ejemplo, en la ronda 1 antes de cerrar la primera iteración), se borra sin dejar rastro en el archivo de la sección; el cambio queda solo en "Cambios después de la aprobación" (si la sección ya estaba aprobada) y en git. Si ya lo citan, queda en una línea "Retirados (AAAA-MM-DD): <ID> (<nombre>), <motivo>" debajo de su tabla, para que esas iteraciones y documentos sigan teniendo sentido. En ambos casos su ID no se reutiliza.
