# Cambios después de aprobar

Referencia de `start` y de `drivers` (único lugar con estas reglas). Se lee cuando el arquitecto pide cambiar algo ya aprobado o cerrado, o cuando algo cambia en una sección ya aprobada.

## Cambios después de aprobar

| Qué cambia | Cómo se trata |
|------------|---------------|
| Algo que no altera ninguna decisión ni el estado de un driver (redacción, nombre de un elemento, presentación de un diagrama) | **Corrección**: se hace con la skill del archivo y se anota en el control del documento en la próxima generación |
| Una decisión de una iteración cerrada, mientras el diseño sigue en curso | **Iteración nueva**, cuyo objetivo es revisar esa decisión. La iteración vieja no se toca |
| Información nueva después de terminar el diseño (visita, revisión, cambio de requisitos) | **Ronda nueva**: primero se actualizan las secciones 1 y 2 con `drivers` si cambiaron, luego `design` registra el paso 1 de la ronda y su tablero |
| Un driver, con el diseño en curso | Se ajusta con `drivers` y se refleja en el tablero; si el cambio afecta decisiones de iteraciones cerradas, se atiende con una iteración nueva |

En todos los casos:
- Las iteraciones cerradas y sus fotos no se editan. Única excepción: si una tabla de una iteración cerrada no sigue el formato del método (por ejemplo, a la tabla del paso 7 le faltan drivers), se corrige con aprobación explícita del arquitecto, sin cambiar ninguna decisión ni ningún estado ya registrado, y se anota como corrección en el control del documento.
- Un ADR reemplazado cambia de estado ("Reemplazado por ADR-0xx"), no de contenido (Nygard, 2011).
- Los drivers que una revisión afecta vuelven a "parcialmente abordado" en el tablero.

## Cambiar una sección aprobada (secciones 1 y 2)

Cuando las secciones ya están aprobadas y algo cambia (una respuesta de un interesado, una revisión, un requisito nuevo):

1. Mostrar en una tabla corta qué cambia y qué afecta (incluida la otra sección si depende del cambio: un actor nuevo en el caso de negocio puede pedir casos de uso) (escenarios, restricciones, decisiones de qué iteraciones) antes de tocar nada.
2. Con la aprobación del arquitecto, aplicar el cambio y anotarlo en "Cambios después de la aprobación" del archivo de esa sección, con la fecha, el motivo y dónde se atiende: "Corrección" si no altera ninguna decisión ni driver del diseño en curso; si no, la iteración o la ronda nueva que lo atiende (lo decide el arquitecto con la tabla de arriba).
3. La sección cambiada vuelve a `borrador` hasta que el arquitecto la apruebe de nuevo con el mismo cierre.

Un caso de uso, escenario, restricción o supuesto que se elimina sale de su tabla. Si todavía no lo cita ninguna iteración cerrada ni un documento generado con ADD (por ejemplo, en la ronda 1 antes de cerrar la primera iteración), se borra sin dejar rastro en el archivo de la sección; el cambio queda solo en "Cambios después de la aprobación" (si la sección ya estaba aprobada) y en git. Si ya lo citan, queda en una línea "Retirados (AAAA-MM-DD): <ID> (<nombre>), <motivo>" debajo de su tabla, para que esas iteraciones y documentos sigan teniendo sentido. En ambos casos su ID no se reutiliza.
