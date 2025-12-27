from fastapi import APIRouter
from app.modules.tickets import models, service
from app.workers.producer import emit_event

router=APIRouter(prefix='/tickets', tags=['tickets'])

@router.post('')
async def create_ticket(payload: models.TicketCreate):
    ticket_id=await service.create_ticket(payload)
    await emit_event('TICKET_CREATED', {'ticket_id':ticket_id,'station_id':payload.station_id})
    return {'ticket_id':ticket_id}
