from celery import Celery

app=Celery('producer', broker='redis://redis:6379/0', backend='redis://redis:6379/1')

async def emit_event(event, payload):
    app.send_task('publish_event', args=[event, payload])
