# Especificación de la API de incidencias

## Objetivo

Crear una API local para registrar, consultar y resolver incidencias ficticias. La interfaz de uso será Swagger (`/docs`). No se requiere interfaz HTML adicional.

## Alcance

- Registrar incidencias.
- Consultar todas las incidencias o una incidencia por identificador.
- Cambiar el estado de una incidencia y registrar cada transición.
- Usar SQLite con consultas parametrizadas.
- Ejecutar la demostración local sin autenticación y con puerto privado.
- No almacenar PII ni secretos.

Fuera de alcance:

- Autenticación y autorización.
- Interfaz HTML.
- Integraciones externas.
- Operaciones distintas de las descritas en US-01 a US-03.

## Modelo de datos

Una incidencia contiene:

- `id`: identificador único.
- `title`: texto de 1 a 120 caracteres, sin contener solo espacios en blanco.
- `description`: texto de 1 a 1000 caracteres.
- `priority`: `low`, `medium` o `high`.
- `status`: `open`, `in_progress` o `resolved`.

Los valores de texto deben conservar el contenido enviado, salvo la validación de longitud y blancos.

## US-01 — Registrar una incidencia

### Solicitud

- Método: `POST`
- Ruta: `/tickets`
- Cuerpo JSON:

```text
{
  "title": "...",
  "description": "...",
  "priority": "low | medium | high"
}
```

### Resultado esperado

- `201 Created`.
- Respuesta con el registro creado.
- `status` inicial: `open`.
- `id` generado.

### Criterios verificables

- Una solicitud válida crea una incidencia y devuelve `201`.
- La respuesta contiene `id`, `title`, `description`, `priority` y `status`.
- El `status` creado es exactamente `open`.
- `title` vacío, con solo espacios, de 121 caracteres o más es rechazado.
- `description` vacío o de 1001 caracteres o más es rechazado.
- Una prioridad distinta de `low`, `medium` o `high` es rechazada.
- Los cuerpos con tipos incorrectos o campos obligatorios ausentes son rechazados.
- Una entrada inválida devuelve `422`.
- La persistencia se realiza mediante consultas SQLite parametrizadas.

## US-02 — Consultar incidencias

### Solicitud de listado

- Método: `GET`
- Ruta: `/tickets`

### Solicitud individual

- Método: `GET`
- Ruta: `/tickets/{id}`

### Resultado esperado

- `GET /tickets` devuelve `200` y una lista de registros.
- `GET /tickets/{id}` devuelve `200` y el registro solicitado.
- Una incidencia inexistente devuelve `404`.

### Criterios verificables

- Después de crear una incidencia, aparece en `GET /tickets`.
- El registro devuelto por `GET /tickets/{id}` coincide con el creado.
- `GET /tickets/{id}` con un identificador inexistente devuelve `404`.
- `GET /tickets` devuelve una lista, incluso cuando no existen incidencias.
- Los registros consultados incluyen `id`, `title`, `description`, `priority` y `status`.
- Las consultas se realizan mediante SQLite parametrizado.

## US-03 — Cambiar el estado

### Solicitud

- Método: `PATCH`
- Ruta: `/tickets/{id}/status`
- Cuerpo JSON:

```text
{
  "status": "open | in_progress | resolved"
}
```

### Resultado esperado

- `200 OK`.
- Respuesta con el registro actualizado.
- Cada transición válida se registra en una tabla `audit`.
- Una incidencia inexistente devuelve `404`.

### Criterios verificables

- Cambiar una incidencia válida a `open`, `in_progress` o `resolved` devuelve `200`.
- La respuesta contiene el estado nuevo y el resto del registro sin cambios.
- Una transición válida genera exactamente una fila de auditoría.
- La fila de auditoría identifica la incidencia, el estado anterior y el estado nuevo.
- Cambiar el estado de una incidencia inexistente devuelve `404` y no crea auditoría.
- Un estado distinto de `open`, `in_progress` o `resolved` devuelve `422`.
- Un cuerpo con campo ausente o tipo incorrecto devuelve `422`.
- Las operaciones de estado y auditoría se realizan mediante SQLite parametrizado.

## Reglas transversales

- Entradas inválidas: `422`.
- Identificadores inexistentes: `404`.
- No usar autenticación.
- Mantener la demostración local en un puerto privado.
- No almacenar PII.
- Exponer Swagger en `/docs`.
- No modificar rutas ajenas a US-01, US-02 o US-03.

## Evidencia de aceptación

La aceptación requiere demostrar:

- Creación válida y rechazo de entradas inválidas.
- Consulta de listado y consulta individual.
- Cambio de estado válido y rechazo de estados inválidos.
- Registro de una transición en auditoría.
- Respuesta `404` para identificadores inexistentes.
- Uso de consultas SQLite parametrizadas.

Estado: aprobada para el laboratorio