from app.core.db import db
from app.shared.utils import now_iso
import uuid

async def create_ticket(data):
    ticket_id=f"TCK-{uuid.uuid4()}"
    now=now_iso()
    doc={
        '_id':ticket_id,
        'status':'open',
        'created_at':now,
        'updated_at':now,
        **data.dict(),
        'timeline':[{'event':'created','by':data.reported_by,'at':now}]
    }
    await db.tickets.insert_one(doc)
    return ticket_id
