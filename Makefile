.PHONY: test up down smoke
test:
	uv run pytest -q
up:
	./infra/up.sh
down:
	./infra/down.sh
smoke: up down
