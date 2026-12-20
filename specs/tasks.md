# Tareas

## Preparación

- [ ] Crear el esquema SQLite para incidencias.
- [ ] Crear el esquema SQLite para auditoría de estados.
- [ ] Confirmar que todas las consultas SQL se construyen con parámetros.
- [ ] Confirmar que no se almacenan PII ni secretos.

## US-01 — Registrar una incidencia

- [ ] Implementar `POST /tickets`.
- [ ] Validar `title` con longitud de 1 a 120 caracteres y rechazo de blancos solos.
- [ ] Validar `description` con longitud de 1 a 1000 caracteres.
- [ ] Validar `priority` como `low`, `medium` o `high`.
- [ ] Asignar `status` inicial `open`.
- [ ] Devolver `201` con el registro creado.
- [ ] Devolver `422` para entradas inválidas.

### Criterios de cierre

- Una solicitud válida crea una incidencia y devuelve `201`.
- La respuesta contiene `id`, `title`, `description`, `priority` y `status`.
- El estado inicial es `open`.
- Los límites de longitud, blancos solos y enum se rechazan con `422`.

## US-02 — Consultar incidencias

- [ ] Implementar `GET /tickets`.
- [ ] Implementar `GET /tickets/{id}`.
- [ ] Devolver una lista en el listado.
- [ ] Devolver el registro solicitado por identificador.
- [ ] Devolver `404` para identificadores inexistentes.

### Criterios de cierre

- El listado contiene una incidencia creada previamente.
- La consulta individual devuelve el mismo registro creado.
- Un identificador inexistente devuelve `404`.
- El listado devuelve una lista cuando no hay incidencias.

## US-03 — Cambiar el estado

- [ ] Implementar `PATCH /tickets/{id}/status`.
- [ ] Validar `status` como `open`, `in_progress` o `resolved`.
- [ ] Actualizar el estado de la incidencia.
- [ ] Registrar el estado anterior y el estado nuevo en auditoría.
- [ ] Devolver `200` con el registro actualizado.
- [ ] Devolver `404` para incidencias inexistentes.
- [ ] Devolver `422` para estados inválidos.
- [ ] Garantizar que actualización y auditoría se completan juntas.

### Criterios de cierre

- Cada estado permitido actualiza la incidencia y devuelve `200`.
- Cada transición válida genera exactamente una fila de auditoría.
- La fila de auditoría identifica incidencia, estado anterior y estado nuevo.
- Una incidencia inexistente devuelve `404` sin crear auditoría.
- Un estado inválido devuelve `422` sin modificar datos.

## Verificación final

- [ ] Ejecutar las pruebas de US-01.
- [ ] Ejecutar las pruebas de US-02.
- [ ] Ejecutar las pruebas de US-03.
- [ ] Confirmar respuestas `201`, `200`, `404` y `422` según corresponda.
- [ ] Confirmar que `/docs` muestra las rutas solicitadas.
- [ ] Revisar consultas SQLite para confirmar parametrización.
- [ ] Confirmar que no se modificaron rutas fuera del alcance.
- [ ] Confirmar que no se añadió autenticación, interfaz HTML ni PII.
