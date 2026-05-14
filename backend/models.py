from sqlalchemy import Column, Integer, String, Float, Text
from database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    timestamp = Column(String)
    customer_id = Column(String)
    channel = Column(String)

    message = Column(Text)
    agent_reply = Column(Text)

    product = Column(String)

    order_value = Column(Float)

    customer_country = Column(String)

    resolution_status = Column(String)

    category = Column(String)

    sentiment = Column(String)

    frustration_score = Column(Float)

    suggested_response = Column(Text)