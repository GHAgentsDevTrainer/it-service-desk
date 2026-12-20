# Plan de implementación

## Objetivo

Entregar una API local de incidencias que cumpla US-01, US-02 y US-03, sin generar código fuera del alcance definido.

## Decisiones

- La API se expondrá mediante Swagger en `/docs`.
- La persistencia será SQLite.
- Todas las consultas SQL serán parametrizadas.
- La demostración local no tendrá autenticación y usará un puerto privado.
- No se almacenarán PII ni secretos.
- La implementación deberá mantener separadas las responsabilidades de persistencia, validación y rutas.
- US-03 deberá actualizar el estado y crear la auditoría como una única operación consistente.

## Secuencia

1. Preparar el modelo de persistencia para incidencias y auditoría.
2. Implementar US-01: creación y validación de incidencias.
3. Implementar US-02: listado y consulta individual.
4. Implementar US-03: cambio de estado y registro de transición.
5. Verificar el contrato HTTP y los criterios de aceptación.
6. Revisar seguridad básica, especialmente SQL parametrizado y ausencia de PII.

## Dependencias

- US-02 depende del modelo de incidencias creado para US-01.
- US-03 depende del modelo de incidencias y de la tabla de auditoría.
- Las pruebas de aceptación dependen de que las rutas estén disponibles en `/docs`.

## Estrategia de verificación

- Verificar las respuestas HTTP y sus cuerpos para cada historia.
- Verificar los límites de longitud y los enums.
- Verificar `404` para identificadores inexistentes.
- Verificar que cada transición válida genera una fila de auditoría.
- Verificar que una entrada inválida no modifica datos.
- Revisar las consultas SQL para confirmar que usan parámetros.

## Resultado esperado

Al finalizar, la API debe permitir crear, listar, consultar y cambiar el estado de incidencias, con auditoría de cada transición válida y sin ampliar el alcance a autenticación, interfaz HTML ni rutas adicionales.
