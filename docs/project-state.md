# Estado
IDs: US-01/#6 alta, US-02/#7 consulta, US-03/#8 estado y auditoría.
Objetivo: API local de incidencias con Swagger en `/docs`.
Decisiones: SQLite parametrizado; `TICKET_DB` aísla pruebas; sin autenticación, PII ni secretos; puerto privado.
US-03: actualización y auditoría deben completarse en una única transacción consistente.
Alcance: POST/GET/PATCH según `specs/spec.md`; especificación aprobada.
Estado: US-01 y US-02 implementadas en `app/main.py` y `app/db.py`; US-03 pendiente.
Pruebas: `tests/test_tickets.py` cubre creación, inválidos, listado, consulta y 404.
Verificación: Ruff correcto; pytest: 16 pruebas superadas; cobertura de `app`: 100%.
Seguridad: US-01/US-02 conformes con SEC-01; US-03 sigue pendiente por auditoría.
Próximo paso: P5 implementa US-03; P4 revisa seguridad; P6 valida CI.
