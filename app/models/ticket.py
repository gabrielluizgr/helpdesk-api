import enum
from datetime import datetime, timezone
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Text, DateTime, ForeignKey, Enum as SQLAlchemyEnum
from app.database import Base

class TicketStatus(str, enum.Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    WAITING = "waiting"
    RESOLVED = "resolved"

class TicketPriority(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)

    status: Mapped[TicketStatus] = mapped_column(SQLAlchemyEnum(TicketStatus), default=TicketStatus.OPEN, nullable=False)
    priority: Mapped[TicketPriority] = mapped_column(SQLAlchemyEnum(TicketPriority), default=TicketPriority.MEDIUM, nullable=False)
    solution: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    client_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    technician_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)

class TicketHistory(Base):
    __tablename__ = "ticket_histories"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    old_status: Mapped[TicketStatus] = mapped_column(SQLAlchemyEnum(TicketStatus), nullable=False)
    new_status: Mapped[TicketStatus] = mapped_column(SQLAlchemyEnum(TicketStatus), nullable=False)

    changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    ticket_id: Mapped[int] = mapped_column(ForeignKey("tickets.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)