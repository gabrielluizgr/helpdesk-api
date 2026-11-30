from datetime import datetime
from pydantic import BaseModel
from app.models.ticket import TicketStatus, TicketPriority
from app.schemas.user import UserResponse

class TicketBase(BaseModel):
    title: str
    description: str
    priority: TicketPriority = TicketPriority.MEDIUM

class TicketCreate(TicketBase):
    pass

class TicketUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TicketStatus | None = None
    priority: TicketPriority | None = None
    solution: str | None = None
    technician_id: int | None = None

class TicketHistoryResponse(BaseModel):
    id: int
    old_status: TicketStatus
    new_status: TicketStatus
    changed_at: datetime
    user_id: int

    class Config:
        from_attributes = True

class TicketResponse(TicketBase):
    id: int
    status: TicketStatus
    solution: str | None = None
    created_at: datetime
    updated_at: datetime
    client_id: int
    technician_id: int | None = None

    class Config:
        from_attributes = True
