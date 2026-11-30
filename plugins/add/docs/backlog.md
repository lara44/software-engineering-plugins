# Pendientes del plugin add

Lista de lo que se nota al usar el plugin o en el banco de pruebas. **Nada de esta lista se arregla de a uno.** Se arregla en lotes, y cada lote pasa por el banco antes de publicarse.

## Cómo se llega a la versión estable

1. **Congelar.** La candidata es la **2.7.1** (la 2.7.0 más los arreglos 1, 4 y 5 de la lista), sin más cambios. No se agregan funciones nuevas hasta tener la estable.
2. **Una corrida del banco** con la 2.7.1 (tres, si se quiere afinar) sobre `food-bank`, hasta cerrar la iteración 2 (`--max-turns 100`).
3. **Un solo lote de arreglos.** Entra solo lo que aparece en **al menos dos de las tres corridas**, o lo que es un error seguro del plugin (columna "Tipo": error). Lo demás se anota aquí con su conteo.
4. **La versión se declara estable** si su corrida cumple los criterios de abajo. Si no, se hace un lote más, con la misma regla.

**Criterios de estable** (comparados contra la 2.6.6 con `--compare`):

- Cero desviaciones graves de método: adelantar un paso, drivers sin aprobar, "abordado" sin evidencia, hechos del dominio inventados.
- Ninguna corrida se detiene por ciclo o por límite de turnos.
- Desviaciones de forma iguales o menores que la 2.6.6.
- Tokens por turno iguales o menores que la 2.6.6.

**Después de la estable:** lo que se note al usarlo a mano se anota aquí, no se convierte en versión. Cada lote se pasa por el banco antes de publicar.

**Para la tesis:** la iteración en curso se termina con la versión instalada; no se cambia de versión a mitad de una iteración.

## Pendientes

Conteo = en cuántas corridas o sesiones se vio. "Verificar" = se corrigió en una versión anterior y hay que confirmar en el banco que ya no aparece.

| # | Pendiente | Tipo | Visto | Conteo | Estado |
|---|-----------|------|-------|--------|--------|
| 1 | Celdas de tabla demasiado largas (nombra todos los IDs con su nombre completo); la terminal muestra la tabla como bloques "Elemento: / Por qué:" | Forma | 2026-11-26, a mano | 1 | Atendido en la 2.7.1: tabla solo con celdas cortas; si no, viñetas con etiqueta; drivers aprobados agrupados. Verificar |
| 2 | Texto antes del bloque de estado ("Retomo la iteración 2…", "Estoy leyendo el estado…") | Forma | 2026-11-25 y 2026-11-26, a mano | 2 | Abierto |
| 3 | "Queda para la iteración 3" omitió un driver que en otra corrida sí estaba (CON-10) | Método | 2026-11-26, a mano | 1 | Abierto |
| 4 | Con dos ítems en "Necesito que decidas", "Si respondes «sí», tomo las dos recomendaciones" choca con la regla de que solo "apruebo" aprueba, cuando uno de los ítems es una aprobación | Error | Revisión del banco, 2026-11-26 | — | Atendido en la 2.7.1: si un ítem es aprobación, no va el «sí» general y se responde ítem por ítem. Verificar |
| 5 | La sección 4 figura "En construcción": el subagente `analysis` no existe, así que su punto de aprobación nunca ocurre | Error (limitación conocida) | Revisión del banco, 2026-11-26 | — | Atendido en la 2.7.1: la sección 4 se muestra «no disponible en esta versión» y se salta a los documentos |
| 6 | Costo por turno alto (turno 1: 20 herramientas, 1,4 millones de tokens de caché leída) | Costo | Banco 2.6.6 | 1 | Atendido en la 2.7.0: verificar |
| 7 | En el paso 3, el "Por qué" no traía todos los drivers del paso 2 | Método | 2026-11-25, a mano | 1 | Atendido en la 2.6.5: verificar |
| 8 | El paso 1 no tenía tipo de respuesta en `responses.md` | Forma | Revisión del banco | — | Atendido en la 2.6.6: verificar |
| 9 | `start/SKILL.md` repite en "Reglas" lo que ya dice `responses.md` | Costo | Revisión, 2026-11-26 | — | Atendido en la 2.8.0: se quitó la línea repetida y desactualizada. Verificar |
| 10 | Reorganizar `start`, `design` y `drivers` en `references/` | Costo (función nueva) | Propuesta, 2026-11-26 | — | Atendido en la 2.8.0 con el punto medio: solo lo que no es método pasa a `references/`, con tabla de lecturas obligatorias. Verificar en el banco que se leen |
| 11 | `ddd` 0.2.0 sin probar en el proyecto del banco (el bloque "Modelo de dominio" de CLAUDE.md todavía nombra las piezas viejas) | Otro plugin | 2026-11-25 | — | Abierto, fuera de este lote |
| 12 | El modelo copia a mano el contenido de los `.md` en `document.json` y `record.json` (unos 35 mil tokens de salida por generación) | Costo | Revisión, 2026-11-26 | — | Atendido en la 2.9.0: `build_json.py` arma los dos JSON; el asistente solo escribe la redacción y la fila nueva del control. Probado con el banco: los JSON salen iguales a los escritos a mano. Verificar |
| 13 | Las imágenes de cada revisión de diagrama se quedan en la conversación | Costo | Revisión, 2026-11-26 | — | Atendido en la 2.9.0: `check_drawio.py` antes de renderizar y subagente `diagram-checker` para la revisión visual. Verificar |
| 14 | Al aprobarse una sección, la misma respuesta empezó la siguiente (`drivers` decía "indicar lo que sigue") | Método | Banco 2.7.1 (Copilot), T3 | 1 | Atendido en la 2.9.1 |
| 15 | La aprobación del paso 1 y "¿abro la iteración 1?" en el mismo bloque | Método | Banco 2.7.1, T11 | 1 | Atendido en la 2.9.1: lo siguiente nunca va con la aprobación que lo permite |
| 16 | El paso 1 completo en una sola respuesta | Método | Banco 2.7.1, T11 | 1 | Atendido en la 2.9.1: tres turnos y el cierre |
| 17 | Retomar sin bloque de estado, con datos inventados y cierre fuera del estándar | Forma | Banco 2.7.1, T8 | 1 | Esperar: la 2.8.0 hizo obligatoria la lectura de `responses.md`. Si se repite con la 2.8 o posterior, reforzar |
| 18 | Cifras sin fuente en los escenarios, y supuestos agregados a una sección ya aprobada | Método | Banco 2.7.1, T9 y T10 | 1 | Atendido en la 2.9.1: cada medida dice de dónde sale; agregar a una sección aprobada la reabre |
| 19 | Hechos del dominio propuestos como supuestos | Método | Banco 2.7.1, T7 | 1 | Revisar en la transcripción si registró la pregunta (PA). La regla del plugin lo permite con "Por validar con <interesado> (PA-xx)"; si la registró, ajustar el evaluador del banco |
| 20 | Línea después del cierre ("Después sigo con…") | Forma | Banco 2.7.1 | varias | Atendido en la 2.9.1. Ojo: "Respóndeme cada ítem…" es la línea prevista desde la 2.7.1 y el banco debe aceptarla |
| 21 | El título del bloque de estado copiaba el ejemplo ("Requisitos del sistema" en la sección 1) | Forma | Banco 2.7.1 | varias | Atendido en la 2.9.1: ejemplo de la sección 1 y regla explícita |
| 22 | «Listo:» que termina pidiendo una decisión | Forma | Banco 2.9.1 (F17) | 1 | Atendido en la 2.9.2: "Listo" solo informa; si hay que decidir, es una propuesta |
| 23 | El detalle en tabla y además en viñetas | Forma | Banco 2.9.1 (F04) | varias | La regla ya existía; en la 2.9.2 se agregó una pregunta concreta a la revisión antes de enviar. Si se repite, es cumplimiento, no redacción |
| 24 | Falta la línea de las dos recomendaciones | Forma | Banco 2.9.1 (F09) | varias | La regla ya existía; en la 2.9.2 se agregó una pregunta concreta a la revisión antes de enviar |
| 25 | "¿Apruebas…?" dentro de una sección, fuera de los cinco puntos de aprobación | Método | Banco 2.9.1 | 1 | Atendido en la 2.9.2: las partes se confirman como decisión |
| 26 | La vista de componentes salió genérica: plantilla de cuatro capas en cada módulo, dependencias escritas como texto, sin elementos externos ni flechas con tecnología; para pasar el revisor de choques se quitaron flechas | Método | Uso real, 2026-11-27 | 1 | Atendido en la 2.9.3: reglas de la vista de componentes en `c4` (capas como grupos, componentes con nombre propio, cada dependencia como flecha con etiqueta y tecnología, externos, partir de la versión anterior, nunca quitar información para pasar el revisor) |
| 27 | Diagramas con aire de más (grupos de 580 px con una caja de 250, 210 px entre capas, 320 px entre módulos) y cajas del mismo tipo con cinco tamaños distintos | Forma | Uso real, 2026-11-27 | 1 | Atendido en la 2.9.4: rangos de espaciado con máximo, grupo ajustado a su contenido, cajas del mismo tipo del mismo tamaño, y `check_drawio.py` avisa de las dos cosas |
| 28 | Errores del método que hoy solo atrapa el arquitecto (drivers que el tablero o el backlog asignan y no entran al paso 2, como CRN-5; tabla del paso 7 que no cuadra con el tablero; decisiones sin driver; IDs o ADR inexistentes; `status.md` que no coincide) | Método (precisión) | Revisión, 2026-11-28 | — | Atendido en la 2.10.0: `check_add.py` (estado, paso2, cierre) en `design`. Probado con el banco: avisa que el backlog asigna CON-10 y QA-05 a la iteración 2 y que no aparecen en su paso 2. Verificar en el banco que se corre y que no da falsos positivos |
| 29 | Un mismo concepto con varios nombres ("tablero del paso 7" para la tabla de la iteración; ejemplos con CU-01 en lugar de UC-01; "cubiertos" como estado) | Forma (precisión) | Revisión, 2026-11-28 | — | Atendido en la 2.10.0: sección "Términos" en `responses.md` y nombres unificados |
| 30 | La revisión visual de diagramas usa el modelo de la sesión | Costo | Revisión, 2026-11-28 | — | Atendido en la 2.10.0: `diagram-checker` con `model: haiku`. Verificar en el banco que detecta lo mismo que antes; si detecta menos, se quita |
| 31 | Actores que siguen el mismo camino dibujados con una flecha cada uno (dos actores, cuatro flechas iguales en el despliegue en AWS) | Forma (diagramas) | Uso real, 2026-11-29 | 1 | Atendido en la 2.10.1 a pedido del arquitecto: en `aws`, `c4` (contexto y contenedores) y `diagrams.md`, los actores con el mismo camino van en un grupo punteado con flechas comunes; se separan solo si un actor entra por otro camino; `aws_drawio.py` tiene el tipo `actors`. Verificar en el banco |
| 32 | Primera versión de las secuencias muy técnica (contratos, `CreateLots(receiptLines)`); el plugin no fijaba el nivel y su ejemplo mezclaba frases y métodos | Diagramas (método) | Uso real, 2026-11-29 | — | Atendido en la 2.11.0 con mensajes en lenguaje del negocio y una tabla de cinco columnas; corregido en la 2.11.1 para ser fiel al libro: participantes al nivel de módulo, mensajes entre elementos como operaciones y tabla "Nombre del método \| Descripción" por elemento (CK16 §4.3.3.4 y §4.3.3.5). `build_json.py` y `gen_record.js` aceptan también la de cinco columnas, sin uso. Verificar en el banco |
| 33 | Secuencias sin las respuestas de las consultas | Diagramas | Uso real, 2026-11-29 | — | Atendido en la 2.11.0: toda consulta que trae datos lleva su respuesta |
| 34 | Pasos juntados para no pasar de 12 mensajes ("Genera y guarda el PDF") | Diagramas | Uso real, 2026-11-29 | — | Atendido en la 2.11.0: las respuestas no cuentan para el límite y no se juntan pasos con sentido propio |
| 35 | `check_drawio.py` exigía cajas del mismo tamaño en las secuencias, que `seq_drawio.py` dimensiona por nombre (contradicción) | Scripts | Uso real, 2026-11-29 | — | Atendido en la 2.11.0: la regla no se aplica a los diagramas de secuencia |
| 36 | Aire de más en las secuencias (ancho mínimo 150 y 70 px fijos entre cajas) | Diagramas | Uso real, 2026-11-29 | — | Atendido en la 2.11.0: mínimo 110 y 40 px, ampliados solo si una etiqueta o un lazo lo necesitan; etiquetas con fondo blanco sobre las líneas de vida. UC-01 pasa de 1.634 a 1.377 px |
| 37 | "Lo corregí, pero no lo volví a mirar" en tres ocasiones | Verificación | Uso real, 2026-11-29 | — | Atendido en la 2.11.0: en `aws`, `c4` y `data`, volver a revisar el PNG es obligatorio después de cada corrección |
| 38 | Pruebas de diagramas en una carpeta temporal que el arquitecto no podía abrir | Forma | Uso real, 2026-11-29 | — | Atendido en la 2.11.0: los borradores van en `it-N/diagrams/drafts/` |
| 39 | En UC-05 la etiqueta del lazo del último participante quedaba fuera del ancho de la página | Scripts | Uso real, 2026-11-29 | — | Atendido en la 2.11.1: `seq_drawio.py` cuenta las etiquetas de los lazos en el ancho |
| 40 | Las etiquetas de los lazos no tenían el fondo blanco de las demás | Scripts | Uso real, 2026-11-29 | — | Atendido en la 2.11.1 |
| 41 | El plugin no alertó que en UC-01 el soporte se guarda en S3 antes de confirmar la transacción (S3 fuera de ella) | Método (precisión) | Uso real, 2026-11-29 | — | Abierto. Idea: en el paso 5, al dibujar una secuencia que escribe en dos almacenes, avisar si el orden deja datos huérfanos. Evaluar en un lote futuro |
| 42 | Diagramas mezclaban inglés (operaciones) y español (nombres, mensajes); el arquitecto quiere un solo idioma para que el desarrollador copie los nombres al código | Diagramas (forma) | Uso real, 2026-11-29 | — | Atendido en la 2.12.0 (decisión del arquitecto): todos los diagramas en inglés, incluidos contexto y casos de uso; documentación en español con los nombres en inglés; el nombre de cada elemento se fija en la tabla "Elemento \| Responsabilidad" como `NombreEnInglés (nombre en español)`. Los IDs no cambian. Verificar en el banco |
| 43 | Sonar (PR #1): `extract_sources.py` usaba la carpeta del argumento y rutas leídas de `manifest.json` sin validar; un manifiesto editado podía hacer borrar un archivo fuera del proyecto (Path Traversal, Filesystem Oracle) | Seguridad | SonarQube Cloud, 2026-11-29 | — | Atendido en la 2.12.1: toda ruta se resuelve y debe quedar dentro del proyecto (que a su vez debe estar dentro de la carpeta actual); si no, se omite. Probado con un manifiesto manipulado: el archivo de fuera queda intacto |
| 44 | Sonar (PR #1): en `build_json.py`, variable sin usar, literal repetido, dos expresiones regulares con retroceso y un cuantificador perezoso | Mantenibilidad | SonarQube Cloud, 2026-11-29 | — | Atendido en la 2.12.1; `document.json` y `record.json` del banco salen idénticos antes y después |
| 45 | Sonar (PR #1): complejidad cognitiva alta en `build_json.py` (88, 65 y 38), `extract_sources.py` (31) y `check_paths.py` (18), y una condición anidada en `build_json.py` | Mantenibilidad | SonarQube Cloud, 2026-11-29 | — | Abierto. Refactorizar en un lote con el banco como control (comparar los JSON); no afecta la puerta de calidad |
| 46 | Sonar (PR #1): `check_add.py` leía archivos a partir de `--root` sin validar la ruta (Path Traversal via LLM-supplied CLI arguments) | Seguridad | SonarQube Cloud, 2026-11-29 | — | Atendido en la 2.12.2: `--root` y cada archivo leído deben quedar dentro de la carpeta actual; si no, `ERROR` y no se lee. Mismos avisos que antes con los datos del banco |
| 47 | Sonar (PR #1): mantenibilidad en `check_add.py` (complejidad 138, literales repetidos, regex con retroceso, alternancia, variable sin usar), `build_json.py` (complejidades 65, 37, 36, 19, 16; regex; `startswith` encadenados; literal `^[-*] `), `extract_sources.py` (complejidad 60, regex) y `check_drawio.py` (variable `total`) | Mantenibilidad | SonarQube Cloud, 2026-11-29 | — | Abierto, junto con el 45. No afecta la puerta de calidad. Refactorizar en un lote con el banco como control |
