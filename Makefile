.PHONY: run migrate makemigrations shell superuser tailwind-build tailwind-watch

run:
	uv run manage.py runserver

migrate:
	uv run manage.py migrate

makemigrations:
	uv run manage.py makemigrations

shell:
	uv run manage.py shell

superuser:
	uv run manage.py createsuperuser

tailwind-build:
	uv run manage.py tailwind build

tailwind-watch:
	uv run manage.py tailwind watch