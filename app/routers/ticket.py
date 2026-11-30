from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.ticket import Ticket, TicketStatus, TicketPriority
from app.models.user import User
from app.schemas.ticket import TicketCreate, TicketResponse, TicketUpdate
from typing import Optional

router = APIRouter(prefix="/tickets", tags=["Tickets"])

@router.post("/", response_model=TicketResponse, status_code=status.HTTP_201_CREATED)
def create_ticket(ticket: TicketCreate, client_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == client_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário cliente não encontrado.")

    new_ticket = Ticket(
        title = ticket.title,
        description = ticket.description,
        priority = ticket.priority,
        client_id = client_id
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket

@router.get("/", response_model=list[TicketResponse])
def list_tickets(status: Optional[TicketStatus] = None, priority: Optional[TicketPriority] = None, technician_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(Ticket)
    if status:
        query = query.filter(Ticket.status == status)
    if priority:
        query = query.filter(Ticket.priority == priority)
    if technician_id:
        query = query.filter(Ticket.technician_id == technician_id)
    tickets = query.all()
    return tickets

@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket_status(ticket_id: int, ticket_update: TicketUpdate, db: Session = Depends(get_db)):
    db_ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not db_ticket:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chamado não encontrado.")
    
    update_data = ticket_update.model_dump(exclude_unset=True)
    if "technician_id" in update_data:
        tech_id = update_data["technician_id"]
        if tech_id is not None:
            technician = db.query(User).filter(User.id == tech_id).first()
            if not technician:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Técnico não encontrado.")
            
    for key, value in update_data.items():
        setattr(db_ticket, key, value)

    db.commit()
    db.refresh(db_ticket)

    return db_ticket

@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    db_ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not db_ticket:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chamado não encontrado.")

    db.delete(db_ticket)
    db.commit()

    return None