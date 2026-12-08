# Diagramas de secuencia

Referencia de la skill `c4`. Se lee antes de escribir el `spec.json` de un diagrama de secuencia; lo común (estilo, capas, espaciado, flechas, formato del spec) está en `SKILL.md`.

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

**Cómo es una secuencia (como en el libro).** La secuencia sirve para descubrir las interfaces de los elementos: modelando el intercambio en ejecución salen las operaciones de cada uno, que se registran en la tabla "Operación | Nombre en el código | Descripción" (CK16 §4.3.3.4 y §4.3.3.5).
- **Participantes:** la persona, la aplicación web y los elementos instanciados en la iteración, con los nombres de las vistas C4, más los almacenes. Al nivel en que se diseñó la iteración (en la de funcionalidad primaria, los módulos); no se agregan piezas internas que la iteración no instanció.
- **Mensajes entre elementos: operaciones**, en español y con sus parámetros principales («Crear lotes(renglones)»), como todo el diagrama. Su nombre en el código (`createLots(lines)`) va solo en la tabla de mensajes, columna «Nombre en el código» (regla del plugin, `../../start/references/diagrams.md`, "Idioma"). Los mensajes de la persona van en lenguaje del negocio («Registra la recepción»), porque no son operaciones.
- **Respuestas (regla del plugin, notación UML):** toda consulta que devuelve datos lleva su respuesta (`"reply": true`, flecha punteada) con lo que devuelve (`donor`). Las escrituras no la llevan, salvo que el flujo use lo que devuelven.
- **Debajo, las tablas** (en `design`, paso 6): la de mensajes ("N.º | Mensaje | Elemento | Nombre en el código | Descripción") y la del libro ("Operación | Nombre en el código | Descripción"), agrupada por elemento, con cada operación que aparece en la secuencia. La descripción va en lenguaje natural: es la que explica la operación a quien no lee el diagrama.

- Los participantes van de izquierda a derecha en el orden del spec; el que inicia, primero. Sus nombres son exactamente los de las vistas C4.
- El script calcula posiciones, anchos y separación; no se pasan coordenadas. Numera los mensajes.
- `"reply": true` dibuja la respuesta punteada con punta abierta. Un mensaje de un participante a sí mismo se dibuja como un lazo.
- Un diagrama por caso de uso, solo con el flujo principal. Si pasa de 12 mensajes sin contar las respuestas, partirlo o resumir los pasos internos; no se juntan dos pasos con sentido propio solo para quedar en el límite.
- Se verifica como cualquier otro diagrama (ver "Verificación antes de entregar").
