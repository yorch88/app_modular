.PHONY: up down build logs api worker front mongo redis

up:
	docker compose up -d

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs -f

api:
	docker exec -it ticket_api /bin/bash

worker:
	docker exec -it ticket_worker /bin/bash

front:
	docker exec -it ticket_frontend /bin/sh

mongo:
	docker exec -it ticket_mongo mongosh

redis:
	docker exec -it ticket_redis redis-cli
