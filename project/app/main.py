from fastapi import FastAPI
from app.modules.tickets.routes import router as tickets_router

app=FastAPI(title='Ticket Support Platform')
app.include_router(tickets_router)

@app.get('/health')
async def health():
    return {'status':'ok'}
