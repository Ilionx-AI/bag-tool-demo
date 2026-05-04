# bag-tool

CLI tool voor het verwerken van BAG (Basisregistratie Adressen en Gebouwen) data.

## Installatie

```bash
uv sync
```

## Gebruik

```bash
uv run bag-tool list                     # Toon alle adressen
uv run bag-tool info "7311 KZ" 1         # Details van een adres
```

## Development

```bash
uv run pytest -v                         # Tests
uv run ruff check . && uv run ruff format --check .  # Lint
```
