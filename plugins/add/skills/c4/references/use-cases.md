# Diagramas de casos de uso

Referencia de la skill `c4`. Se lee antes de escribir el `spec.json` de un diagrama de casos de uso; lo común (estilo, capas, espaciado, flechas, formato del spec) está en `SKILL.md`.

Para el modelo de casos de uso de los requisitos (CK16 §4.2.1, figura 4.1): el sistema como un límite con sus casos de uso adentro y los actores afuera, unidos por líneas sin flecha. El generador está en `scripts/usecase_drawio.py`; se ejecuta tal cual, sin leerlo ni modificarlo. El tercer argumento, opcional, escribe una vista previa SVG con la misma geometría para revisarla cuando no hay forma de exportar el PNG.

```bash
python3 <carpeta-de-esta-skill>/scripts/usecase_drawio.py spec.json use-cases.drawio [vista-previa.svg]
```

```json
{
  "system": "Order System",
  "actors": [
    {"id": "ven", "name": "Salesperson", "side": "left"},
    {"id": "sup", "name": "Supervisor", "side": "right"}
  ],
  "usecases": [
    {"id": "UC-01", "name": "Register order"},
    {"id": "UC-03", "name": "Confirm order"},
    {"id": "UC-02", "name": "Query orders"}
  ],
  "links": [["ven", "UC-01"], ["ven", "UC-03"], ["sup", "UC-02"]]
}
```

- Solo los actores que interactúan con el sistema (los que "no usan el sistema" no van). Los casos de uso retirados no van.
- Para que las líneas no se crucen: repartir los actores a izquierda y derecha, ordenar los casos de uso en bloques por actor y poner los casos que comparten dos actores en el borde entre sus bloques (por ejemplo, el caso compartido por el actor de arriba a la izquierda y el de la derecha va al final del primer bloque). El generador ancla cada línea al extremo de la elipse que mira al actor, así que no roza las elipses vecinas.
- Color por área funcional, como la figura 4.1 de CK16: cada caso de uso lleva `"group"` y la spec lista `"groups"` con su nombre; el generador asigna los colores y dibuja la leyenda. Las áreas salen del dominio (los contextos del modelo de dominio, si existe) y el arquitecto las confirma; sin áreas, el diagrama va sin color.
