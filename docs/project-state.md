# Estado
IDs: US-01/#6 alta, US-02/#7 consulta, US-03/#8 estado y auditoría.
Objetivo: API local de incidencias con Swagger en `/docs`.
Decisiones: SQLite parametrizado; `TICKET_DB` aísla pruebas; sin autenticación, PII ni secretos; puerto privado.
US-03: actualización y auditoría deben completarse en una única transacción consistente.
Alcance: POST/GET/PATCH según `specs/spec.md`; especificación aprobada.
Estado: US-01, US-02 y US-03 implementadas; PATCH actualiza y audita en una transacción.
Pruebas: `tests/test_tickets.py` cubre creación, inválidos, listado, consulta, 404 y auditoría.
Verificación: Ruff y formato correctos; pytest: 23 pruebas superadas; cobertura de `app`: 100%.
Seguridad: US-01/US-02/US-03 conformes con SEC-01; revisión final pendiente.
Próximo paso: P4 revisa seguridad; P6 valida CI. No se realizó push.
