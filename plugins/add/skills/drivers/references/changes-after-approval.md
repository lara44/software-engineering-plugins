# Cambios después de la aprobación

Referencia de la skill `drivers`. Se lee cuando algo cambia en una sección ya aprobada.


Cuando las secciones ya están aprobadas y algo cambia (una respuesta de un interesado, una revisión, un requisito nuevo):

1. Mostrar en una tabla corta qué cambia y qué afecta (incluida la otra sección si depende del cambio: un actor nuevo en el caso de negocio puede pedir casos de uso) (escenarios, restricciones, decisiones de qué iteraciones) antes de tocar nada.
2. Con la aprobación del arquitecto, aplicar el cambio y anotarlo en "Cambios después de la aprobación" del archivo de esa sección, con la fecha, el motivo y dónde se atiende: "Corrección" si no altera ninguna decisión ni driver del diseño en curso; si no, la iteración o la ronda nueva que lo atiende (lo decide el arquitecto con `start`, "Cambios después de aprobar").
3. La sección cambiada vuelve a `borrador` hasta que el arquitecto la apruebe de nuevo con el mismo cierre.

Un caso de uso, escenario, restricción o supuesto que se elimina sale de su tabla. Si todavía no lo cita ninguna iteración cerrada ni un documento generado con ADD (por ejemplo, en la ronda 1 antes de cerrar la primera iteración), se borra sin dejar rastro en el archivo de la sección; el cambio queda solo en "Cambios después de la aprobación" (si la sección ya estaba aprobada) y en git. Si ya lo citan, queda en una línea "Retirados (AAAA-MM-DD): <ID> (<nombre>), <motivo>" debajo de su tabla, para que esas iteraciones y documentos sigan teniendo sentido. En ambos casos su ID no se reutiliza.
