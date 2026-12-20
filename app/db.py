import os
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any


def get_database_path() -> str:
    return os.getenv("TICKET_DB", "tickets.db")


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    connection = sqlite3.connect(get_database_path())
    connection.row_factory = sqlite3.Row
    try:
        yield connection
    finally:
        connection.close()


def initialize_database() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tickets (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS audit (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_id TEXT NOT NULL,
                old_status TEXT NOT NULL,
                new_status TEXT NOT NULL
            )
            """
        )
        connection.commit()


def create_ticket(ticket: dict[str, Any]) -> dict[str, Any]:
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO tickets (id, title, description, priority, status)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                ticket["id"],
                ticket["title"],
                ticket["description"],
                ticket["priority"],
                ticket["status"],
            ),
        )
        connection.commit()
    return ticket


def list_tickets() -> list[dict[str, Any]]:
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT id, title, description, priority, status
            FROM tickets
            ORDER BY rowid
            """
        ).fetchall()
    return [dict(row) for row in rows]


def get_ticket(ticket_id: str) -> dict[str, Any] | None:
    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT id, title, description, priority, status
            FROM tickets
            WHERE id = ?
            """,
            (ticket_id,),
        ).fetchone()
    return dict(row) if row else None


def update_ticket_status(ticket_id: str, new_status: str) -> dict[str, Any] | None:
    with get_connection() as connection:
        connection.execute("BEGIN")
        row = connection.execute(
            """
            SELECT id, title, description, priority, status
            FROM tickets
            WHERE id = ?
            """,
            (ticket_id,),
        ).fetchone()
        if row is None:
            connection.rollback()
            return None

        old_status = row["status"]
        connection.execute(
            "UPDATE tickets SET status = ? WHERE id = ?",
            (new_status, ticket_id),
        )
        connection.execute(
            """
            INSERT INTO audit (ticket_id, old_status, new_status)
            VALUES (?, ?, ?)
            """,
            (ticket_id, old_status, new_status),
        )
        connection.commit()

    ticket = dict(row)
    ticket["status"] = new_status
    return ticket
