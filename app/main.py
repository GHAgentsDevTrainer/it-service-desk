import uuid
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator

from app import db


Priority = Literal["low", "medium", "high"]
Status = Literal["open", "in_progress", "resolved"]


class TicketCreate(BaseModel):
    model_config = ConfigDict(strict=True)

    title: str = Field(min_length=1, max_length=120)
    description: str = Field(min_length=1, max_length=1000)
    priority: Priority

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("title must not contain only whitespace")
        return value


class Ticket(TicketCreate):
    id: str
    status: Status


class TicketStatusUpdate(BaseModel):
    model_config = ConfigDict(strict=True)

    status: Status


@asynccontextmanager
async def lifespan(_: FastAPI):
    db.initialize_database()
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/tickets", response_model=Ticket, status_code=201)
def create_ticket(ticket: TicketCreate) -> Ticket:
    created = {
        "id": str(uuid.uuid4()),
        "title": ticket.title,
        "description": ticket.description,
        "priority": ticket.priority,
        "status": "open",
    }
    db.create_ticket(created)
    return Ticket(**created)


@app.get("/tickets", response_model=list[Ticket])
def list_tickets() -> list[Ticket]:
    return [Ticket(**ticket) for ticket in db.list_tickets()]


@app.get("/tickets/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: str) -> Ticket:
    ticket = db.get_ticket(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return Ticket(**ticket)


@app.patch("/tickets/{ticket_id}/status", response_model=Ticket)
def update_ticket_status(ticket_id: str, status_update: TicketStatusUpdate) -> Ticket:
    ticket = db.update_ticket_status(ticket_id, status_update.status)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return Ticket(**ticket)
