# Cambios después de aprobar

Referencia de la skill `start`. Se lee cuando el arquitecto pide cambiar algo ya aprobado o cerrado.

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
