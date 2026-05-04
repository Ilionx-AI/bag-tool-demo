# bag-tool

CLI tool voor het verwerken van BAG (Basisregistratie Adressen en Gebouwen) data.

De BAG is de basisregistratie van alle adressen en gebouwen in Nederland,
beheerd door het Kadaster.

## Wat kan het?

- **`bag-tool list`** — Toon alle adressen met bouwjaar, oppervlakte en gebruiksdoel
- **`bag-tool info <postcode> <nr>`** — Details van een specifiek adres

## Tech stack

Python 3.12 · Click · Rich · SQLite · pytest

## Quickstart

```bash
uv sync
uv run bag-tool list
uv run bag-tool info "7311 KZ" 1
uv run pytest -v
```
