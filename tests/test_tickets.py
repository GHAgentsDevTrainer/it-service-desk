import sqlite3

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("TICKET_DB", str(tmp_path / "tickets.db"))
    with TestClient(app) as test_client:
        yield test_client


def create_ticket(client: TestClient) -> dict:
    payload = {
        "title": "Printer issue",
        "description": "The office printer is offline",
        "priority": "high",
    }
    response = client.post("/tickets", json=payload)
    assert response.status_code == 201
    return response.json()


def test_create_ticket_returns_created_record(client: TestClient):
    ticket = create_ticket(client)

    assert set(ticket) == {"id", "title", "description", "priority", "status"}
    assert ticket["title"] == "Printer issue"
    assert ticket["description"] == "The office printer is offline"
    assert ticket["priority"] == "high"
    assert ticket["status"] == "open"


@pytest.mark.parametrize(
    "payload",
    [
        {"title": "", "description": "x", "priority": "low"},
        {"title": "   ", "description": "x", "priority": "low"},
        {"title": "x" * 121, "description": "x", "priority": "low"},
        {"title": "x", "description": "", "priority": "low"},
        {"title": "x", "description": "x" * 1001, "priority": "low"},
        {"title": "x", "description": "x", "priority": "urgent"},
        {"title": "x", "description": "x"},
        {"description": "x", "priority": "low"},
        {"title": "x", "priority": "low"},
        {"title": 1, "description": "x", "priority": "low"},
        {"title": "x", "description": 1, "priority": "low"},
        {"title": "x", "description": "x", "priority": 1},
    ],
)
def test_create_ticket_rejects_invalid_payload(client: TestClient, payload: dict):
    response = client.post("/tickets", json=payload)

    assert response.status_code == 422


def test_list_tickets_returns_empty_list(client: TestClient):
    response = client.get("/tickets")

    #assert response.status_code == 200
    assert response.status_code == 666
    assert response.json() == []


def test_list_and_get_created_ticket(client: TestClient):
    created = create_ticket(client)

    listed = client.get("/tickets")
    fetched = client.get(f"/tickets/{created['id']}")

    assert listed.status_code == 200
    assert listed.json() == [created]
    assert fetched.status_code == 200
    assert fetched.json() == created


def test_get_ticket_returns_404_for_unknown_id(client: TestClient):
    response = client.get("/tickets/not-found")

    assert response.status_code == 404


@pytest.mark.parametrize("status", ["open", "in_progress", "resolved"])
def test_update_ticket_status_records_audit(
    client: TestClient, monkeypatch, tmp_path, status: str
):
    created = create_ticket(client)
    database_path = tmp_path / "tickets.db"
    monkeypatch.setenv("TICKET_DB", str(database_path))

    response = client.patch(f"/tickets/{created['id']}/status", json={"status": status})

    assert response.status_code == 200
    updated = response.json()
    assert updated == {**created, "status": status}

    with sqlite3.connect(database_path) as connection:
        audit_rows = connection.execute(
            """
            SELECT ticket_id, old_status, new_status
            FROM audit
            """
        ).fetchall()
    assert audit_rows == [(created["id"], "open", status)]


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"status": "closed"},
        {"status": 1},
    ],
)
def test_update_ticket_status_rejects_invalid_payload(
    client: TestClient, payload: dict, tmp_path
):
    created = create_ticket(client)

    response = client.patch(f"/tickets/{created['id']}/status", json=payload)

    assert response.status_code == 422
    with sqlite3.connect(tmp_path / "tickets.db") as connection:
        audit_count = connection.execute("SELECT COUNT(*) FROM audit").fetchone()[0]
    assert audit_count == 0


def test_update_ticket_status_rejects_invalid_status(
    client: TestClient, tmp_path
):
    created = create_ticket(client)

    response = client.patch(
        f"/tickets/{created['id']}/status", json={"status": "closed"}
    )

    assert response.status_code == 422
    with sqlite3.connect(tmp_path / "tickets.db") as connection:
        audit_count = connection.execute("SELECT COUNT(*) FROM audit").fetchone()[0]
    assert audit_count == 0


def test_update_ticket_status_returns_404_without_audit(client: TestClient, tmp_path):
    response = client.patch("/tickets/not-found/status", json={"status": "resolved"})

    assert response.status_code == 404
    with sqlite3.connect(tmp_path / "tickets.db") as connection:
        audit_count = connection.execute("SELECT COUNT(*) FROM audit").fetchone()[0]
    assert audit_count == 0
