from pydantic import BaseModel

class TicketCreate(BaseModel):
    timestamp: str
    customer_id: str
    channel: str
    message: str
    agent_reply: str
    product: str
    order_value: float
    customer_country: str
    resolution_status: str