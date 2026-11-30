# Recuperación ante errores

Referencia de la skill `start`. Se lee cuando algo falla o no coincide (estado, archivos, herramientas).

## Recuperación ante errores

| Situación | Qué hacer |
|-----------|-----------|
| `status.md` no coincide con los archivos | Valen los archivos (principio 3). Decirlo en una línea, mostrar lo que muestran los archivos y corregir `status.md` con aprobación. |
| `status.md` no existe pero hay `architecture/add/3-design-process/` | Reconstruirlo desde los encabezados de `step-1.md` e `it-N.md` y mostrarlo antes de guardarlo. |
| Una iteración quedó abierta en otra sesión | Retomarla con `design` en el paso que dice su encabezado; no empezar otra. |
| Dos iteraciones abiertas, o un `it-N.md` sin encabezado válido | No avanzar. Mostrar lo encontrado y preguntar al arquitecto cuál vale; la otra se descarta o se repara con su aprobación. |
| Hay diagramas en una carpeta de iteración abierta y el arquitecto pide los documentos | No pasa nada: los documentos usan `architecture/add/3-design-process/views/`, que no incluye el borrador. Decirlo en una línea. |
| `architecture/add/3-design-process/views/` difiere de la foto de la última iteración cerrada sin una corrección registrada | Mostrar la diferencia y preguntar si es una corrección (se registra) o un cambio de diseño (requiere iteración). |
| Falla la generación de un Word | Decir el error en una línea, no cambiar `status.md` y ofrecer reintentar; los documentos anteriores no se tocan. |
| Falta una pieza (skill o subagente) | Decirlo en una línea y ofrecer la alternativa: hacer el trabajo conversando con el formato de la pieza, o seguir con lo que sí está disponible. No improvisar otra pieza. |
| Un archivo del proceso fue editado a mano | Revisarlo con su pieza contra su formato; si cambió algo aprobado, tratarlo según `changes-after-approval.md` (en esta carpeta). |
