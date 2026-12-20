# Estado
IDs: US-01/#6 alta, US-02/#7 consulta, US-03/#8 estado y auditoría.
Objetivo: API local de incidencias con Swagger en `/docs`.
Decisiones: SQLite parametrizado; sin autenticación, PII ni secretos; puerto privado.
Decisión US-03: actualización y auditoría como una única operación consistente.
Alcance: POST/GET/PATCH según `specs/spec.md`; infraestructura y especificación aprobadas.
Estado: US-01 y US-02 implementadas en `app/main.py` y `app/db.py`; US-03 pendiente.
Pruebas: no hay archivos de pruebas; Ruff y comprobación HTTP focalizada pasan. `pytest` no encontró pruebas.
Próximo paso: P3 crea pruebas de US-01 y US-02 con base temporal.
Luego: P3 prueba US-01/US-02; P5 implementa US-03; P4 revisa seguridad; P6 valida CI.

# Plan de traspasos

Las tareas siguientes están planificadas; no se han realizado.

## US-01 — Registrar una incidencia
- Planner: comprobar contrato, validaciones, respuesta `201`, rechazo `422`, persistencia SQLite parametrizada y uso de `TICKET_DB`.
- Developer: implementar entrada, validación, generación de `id`, inserción parametrizada y respuesta con `status: open`.
- QA: comprobar creación válida, campos, `status`, rechazos de entradas inválidas y persistencia aislada.
- Security: revisar validación, SQL parametrizado, errores sin trazas, ausencia de secretos/PII y puerto privado.
- Persona: aprobar contrato y decisiones pendientes antes de Developer; revisar evidencia de QA y Security antes de avanzar.

## US-02 — Consultar incidencias
- Planner: comprobar listado vacío/no vacío, consulta por `id`, respuesta `404`, campos devueltos y consultas parametrizadas.
- Developer: implementar `GET /tickets` y `GET /tickets/{id}` con consultas SQLite parametrizadas y respuestas `200`/`404`.
- QA: comprobar listado, consulta individual, coincidencia con US-01, lista vacía y `404`.
- Security: revisar parametrización del `id`, posible inyección SQL, errores sin trazas y exposición de datos.
- Persona: aprobar el contrato del `id` y la compatibilidad con US-01 antes de avanzar.

## US-03 — Cambiar el estado
- Planner: comprobar estados permitidos, respuestas `200`/`404`/`422`, esquema de `audit`, reglas de transición y operación consistente.
- Developer: implementar validación, actualización y auditoría en una única transacción SQLite parametrizada.
- QA: comprobar estados válidos, conservación del registro, una fila de auditoría, `404` sin auditoría y rechazos `422`.
- Security: revisar parametrización, atomicidad, integridad de estado anterior/nuevo, duplicación de auditoría y errores sin trazas.
- Persona: aprobar reglas de transición, esquema de auditoría y evidencia antes de avanzar.

Si Security encuentra problemas, Developer debe corregirlos; Planner debe aclarar requisitos si hay ambigüedad; QA debe repetir el caso afectado y las regresiones relacionadas; Security debe revisar el cierre. La persona debe aprobar el nuevo traspaso.
