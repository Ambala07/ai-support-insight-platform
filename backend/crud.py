from sqlalchemy.orm import Session
from models import Ticket

def create_ticket(db: Session, ticket_data: dict):
    ticket = Ticket(**ticket_data)

    db.add(ticket)

    db.commit()

    db.refresh(ticket)

    return ticket


def get_all_tickets(db: Session):
    return db.query(Ticket).all()