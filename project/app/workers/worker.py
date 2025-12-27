from celery import Celery
import json, redis

app=Celery('worker', broker='redis://redis:6379/0', backend='redis://redis:6379/1')
r=redis.Redis(host='redis', port=6379, db=2)

@app.task(name='publish_event')
def publish_event(event, payload):
    message=json.dumps({'event':event,'payload':payload})
    r.xadd('events_stream', {'data':message})
