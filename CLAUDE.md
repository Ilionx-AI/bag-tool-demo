# bag-tool

Python CLI voor het verwerken van BAG (Basisregistratie Adressen en Gebouwen) data.

## Tech stack
- Python 3.12, uv
- Click (CLI), Rich (output formatting)
- SQLite (src/bag_tool/data/bag_sample.db)
- pytest, ruff

## Structuur
- src/bag_tool/cli.py — Click commands
- src/bag_tool/models.py — dataclass Adres
- src/bag_tool/database.py — SQLite queries en seed data
- tests/ — pytest tests

## Commando's
- uv run pytest -v
- uv run ruff check . && uv run ruff format --check .
- uv run bag-tool list
- uv run bag-tool info <postcode> <huisnummer>

## Conventies
- Dataclasses voor modellen, Click voor CLI, pytest voor tests
- Alle database queries in database.py, nooit direct SQL in cli.py
- Nieuw feature: query in database.py → test in tests/ → command in cli.py
- Nederlands voor user-facing output, Engels voor code
