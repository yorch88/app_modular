from pydantic import BaseModel
from datetime import datetime
import uuid

class BaseEvent(BaseModel):
    event: str
    event_id: str = uuid.uuid4().hex
    timestamp: str = datetime.utcnow().isoformat()
    version: int = 1
