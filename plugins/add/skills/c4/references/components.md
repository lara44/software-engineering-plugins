# Vista de componentes

Referencia de la skill `c4`. Se lee antes de escribir el `spec.json` de un diagrama de componentes; lo común (estilo, capas, espaciado, flechas, formato del spec) está en `SKILL.md`.

Estas reglas definen qué muestra la vista; el estilo y el espaciado de arriba definen cómo se dibuja. Si chocan, gana el contenido: se cambia la disposición o se parte el diagrama, nunca se quita información de un módulo principal (regla 0).

0. **Solo los módulos principales se detallan** (regla del plugin; CK24 distingue la funcionalidad primaria, la que sostiene el núcleo del negocio). Un diagrama que nadie lee no aporta valor (C4: el diagrama de componentes se hace solo si aporta valor).

   | Módulo | Cómo aparece |
   |--------|--------------|
   | **Principal:** realiza al menos un caso de uso primario del paso 1 | Con todo su detalle: capas, componentes, contratos y flechas (reglas 1 a 3) |
   | **De soporte** (catálogos, usuarios, reportes…) | Una caja cerrada, sin interior, y solo si se conecta con un módulo principal, con su flecha y su contrato |
   | **Sin relación con los principales** | No aparece |

   Qué módulos son principales lo propone el asistente a partir de los casos de uso primarios de `step-1.md`, una línea por módulo con su caso de uso, y lo confirma el arquitecto antes de dibujar. El texto de la vista dice que los módulos de soporte no se detallan y que su responsabilidad está en la tabla "Elemento | Responsabilidad".

1. **Las capas son grupos; los componentes tienen nombre propio.** Dentro de cada módulo con capas, cada capa (Presentation, Application (CQRS), Domain, Infrastructure) es un `group`, y dentro van los componentes con el nombre de lo que decidió el paso 5: "Comandos y consultas", "Contrato de Inventario", "Agregado Lote y asignación FEFO", "Calculador de riesgo", "Remisión PDF". No se repite la misma plantilla ("Endpoints de X", "Aplicación de X", "Dominio de X", "Infraestructura de X") en cada módulo. Los módulos más simples pueden ir con menos detalle (por ejemplo, una sola caja o sus capas sin desglose), pero con sus flechas.
2. **Cada dependencia es una flecha con etiqueta y tecnología.** Dentro de un módulo ("Usa agregados", "Implementa repositorios") y entre módulos ("Aparta lotes por FEFO [Interfaz, misma transacción]", "Lee existencias [Interfaz, solo lectura]"). Una relación nunca se reemplaza por texto dentro de una caja ("Usa los contratos de…"), y no hay flechas sin etiqueta. Los contratos entre módulos que decidió el diseño se dibujan como componentes.
3. **Los elementos externos al contenedor van afuera, con su flecha y su protocolo:** las aplicaciones que lo llaman (la aplicación web, "HTTPS / JSON"), la base de datos ("SQL"), el almacenamiento ("AWS SDK / HTTPS") y los sistemas externos. También el punto de entrada común del contenedor si el diseño lo tiene (por ejemplo, el anfitrión de la API).
4. **Si la vista ya existía** (en una iteración anterior, en `3-design-process/views/` o en `sources/previous-design/`), se parte de ella y se cambia solo lo que decidió esta iteración. Antes de dibujar, se lee la versión anterior y se dice qué cambia.
5. **Si no cabe, se parte por módulo principal**: una página por módulo principal (o dos principales juntos si caben), cada una con las cajas cerradas de soporte y los elementos externos que toca. Nunca se parte por capas. Un aviso de `check_drawio.py` o del revisor visual se resuelve moviendo cajas, separando grupos o partiendo el diagrama; quitar cajas o flechas de un módulo principal para que el revisor no dé avisos no es una corrección válida.
6. **Cada página debe verse en el documento** (regla del plugin). Una página va al Word a ancho completo en hoja vertical (6,5 pulgadas). Con unos 1.800 px de ancho, se lee en pantalla con zoom; impresa, solo se leen los nombres de las cajas, y el detalle queda en el `.drawio` (el texto de la vista lo dice). Más ancha que eso, ni con zoom se lee bien. Por eso, con la regla 0, la vista cabe casi siempre en una página; si no, se parte como dice la regla 5. Cada página es una entrada de `"pages"` del mismo `spec.json` y una `diagram` del mismo `.drawio`, con su nombre ("Components: Inventory"); su imagen se guarda como `<nombre>-<n>.png`.
