# Vistas y verificación visual

Referencia de `design`. Leer en el paso 5 (secuencias) y en el paso 6 (vistas).

## Qué vista cambia según la decisión

| Si la decisión cambia… | Vista | Archivo | Skill de estilo |
|------------------------|-------|---------|-----------------|
| El estilo o la organización de alto nivel (monolito, servicios, módulos y su comunicación) | Estilo arquitectónico | `architectural-style.drawio` | `c4` |
| Aplicaciones, bases de datos, almacenes o servicios y cómo se comunican | Contenedores (C4 nivel 2) | `c4-containers.drawio` | `c4` |
| Los módulos del núcleo, sus capas o los contratos entre ellos | Componentes (C4 nivel 3) | `c4-components.drawio` | `c4` |
| Entidades, relaciones o reglas de datos | Modelo de datos | `data-model.drawio` | `data` |
| Infraestructura en la nube (red, zonas, servicios gestionados) | Despliegue | `deployment-<cloud>.drawio` | `aws` si es AWS; si no, `c4` (nodos de despliegue: la plataforma como límite y sus servicios como cajas) |
| La organización del código (soluciones, proyectos, capas) | Desarrollo | `architecture/add/3-design-process/views/development-view.md` (texto monoespaciado) | — |
| La interacción de elementos en un caso de uso (paso 5) | Secuencia | `seq-<uc>.drawio` | `c4` (generador de secuencias) |

El contexto (`c4-context.drawio`) lo hace `drivers` en la sección 1; aquí solo se lee.

Contenido mínimo:
- **Estilo:** muestra cómo está organizada por dentro la aplicación que se eligió (por ejemplo, un monolito modular): su límite, el punto de entrada arriba, los módulos (señalando núcleo y soporte) con su comunicación y su regla de dependencia. La persistencia (bases de datos, almacenes de archivos) va abajo y **fuera** del límite de la aplicación, porque son contenedores aparte. El título dice qué representa ("Estilo arquitectónico: monolito modular").
- **Contenedores:** cada unidad desplegable y cada almacén, con tecnología y protocolo en las flechas; coherente con el estilo.
- **Componentes:** los módulos del núcleo del dominio, con sus capas y contratos. Se pregunta cuáles módulos mostrar.
- **Modelo de datos:** entidades, enumeraciones y agrupaciones por esquema o contexto. Cada caso de uso primario debe poder ejecutarse con el modelo.
- **Despliegue:** red, zonas, servicios gestionados y salidas a internet. Lo que el diagrama exija y no esté decidido es una decisión que surge.
- **Desarrollo:** árbol de carpetas de la solución por módulo y por capa, coherente con los patrones.

**Vistas que no pueden faltar** (regla del plugin). En el paso 6, cada decisión de la iteración se pasa por la tabla de arriba, y si su vista no existe todavía, se crea en esta iteración:
- si la iteración decide entidades, saldos, movimientos o cualquier regla de datos y no hay `data-model.drawio`, se dibuja el modelo de datos;
- si se elige dónde se despliega (nube, plataforma o servidores), se dibuja el despliegue, con `aws` o con `c4`;
- si se eligen frameworks o la organización del código (proyectos, capas), se escribe `development-view.md`.
Nunca se dice que una vista "no cambia" si no existe; se dice que falta y se crea, o por qué no aplica todavía.

**Texto alternativo de las imágenes** (regla del plugin). En `it-N.md` y en las vistas, el texto entre corchetes de cada imagen dice qué muestra, no su posición: `![Componentes: Recepción](...)`, nunca `![Componentes (1 de 5)](...)`. El documento lo usa como título.

Nombres idénticos: un módulo, contenedor o entidad se llama igual en todas las vistas, en las tablas de las iteraciones y en los ADR.

Cargar solo la skill de estilo de la vista que se está dibujando.

## Diagramas de secuencia

Se generan con el generador de secuencias de `c4` (`scripts/seq_drawio.py`; reglas en `c4/references/sequence.md`), con el mismo estilo de las vistas C4. Uno por caso de uso primario de la iteración, solo con el flujo principal, con los participantes nombrados igual que en las vistas. Archivo: `seq-<uc>.drawio` en la carpeta de la iteración. Los mensajes entre elementos son operaciones, las consultas llevan su respuesta, y debajo va la tabla "Nombre del método | Descripción" por elemento (reglas en `c4/references/sequence.md`).

## Verificación visual

Cómo exportar a PNG, con qué herramienta y cómo revisar: `../../start/references/diagrams.md`, "Renderizar y revisar".

Antes de mostrar cada diagrama:
1. Generar el `.drawio` con la skill de estilo en `architecture/add/3-design-process/round-R/it-N/diagrams/` y su PNG en `architecture/add/3-design-process/round-R/it-N/diagrams/images/`.
2. Revisarlo y corregirlo como dice "Renderizar y revisar"; además, que se lea al ancho de una página.
3. Comprobar la coherencia: todo elemento existe en las decisiones de esta iteración o de anteriores con el mismo nombre, no falta ninguno decidido, y ninguno (contenedor, módulo, entidad, esquema, red) sirve solo a algo que está en "Fuera de alcance".
4. Solo entonces mostrarlo, con la ruta del `.drawio` para que el arquitecto lo abra en su editor.
