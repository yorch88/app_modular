from pydantic import BaseModel

class TicketCreate(BaseModel):
    station_id: str
    category: str
    description: str
    priority: str = 'medium'
    reported_by: str
