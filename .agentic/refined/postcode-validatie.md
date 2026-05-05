# PBI: Postcode Validatie

## Basisinformatie

| Veld | Waarde |
|------|--------|
| Titel | Postcode Validatie CLI Command |
| Prioriteit | midden |
| Complexiteit | midden |

## User Story

**Als** gebruiker van bag-tool
**Wil ik** postcodes kunnen valideren op correcte Nederlandse standaard
**Zodat** ik foute postcodes in de BAG-dataset kan opsporen en corrigeren

## Probleem & Doel

De BAG-dataset bevat postcodes in ongeldig formaat. Er is momenteel geen manier om deze op te sporen. Het `info` command geeft bij een ongeldige postcode alleen "Geen adres gevonden" zonder te melden dat het formaat fout is.

Het doel is een `validate` command dat:
1. Alle adressen in de database controleert en foute postcodes toont
2. Een enkel postcode-formaat kan valideren zonder database lookup

## Scope-afbakening

### In scope
- Nieuw `bag-tool validate` CLI command
- Validatiefunctie voor Nederlandse postcodes in `models.py`
- Query in `database.py` om adressen met ongeldige postcodes op te halen
- Drie validatieregels: formaat, bereik, uitgesloten lettercombinaties
- Twee modi: alle adressen controleren, of één postcode valideren
- Rich tabel-output voor foute adressen + samenvatting (geldig/ongeldig)
- Extra seed record met uitgesloten lettercombinatie (`1234 SA`)
- Exit code 1 bij foute postcodes

### Uit scope
- Aanpassen van het bestaande `info` command
- Automatisch corrigeren van foute postcodes
- Validatie van andere adresvelden (straatnaam, woonplaats, etc.)

## Validatieregels

Een geldige Nederlandse postcode voldoet aan alle drie de regels:

1. **Formaat:** 4 cijfers + spatie + 2 hoofdletters (regex `^\d{4} [A-Z]{2}$`)
2. **Bereik:** Eerste vier cijfers tussen 1000 en 9999 (mag niet met 0 beginnen)
3. **Lettercombinaties:** De lettercombinaties SA, SD en SS zijn uitgesloten

## CLI Interface

```
# Alle adressen in de database valideren
bag-tool validate

# Eén postcode valideren (alleen formaat, geen database lookup)
bag-tool validate "1234ab" 5
```

**Argumenten:** `postcode` en `huisnummer` zijn optioneel. Als ze worden meegegeven, wordt alleen die postcode gevalideerd.

**Output bij database-modus:**
- Rich tabel met alle adressen die een ongeldige postcode hebben
- Samenvatting: "X geldig, Y ongeldig"
- Exit code 0 als alle postcodes geldig zijn, exit code 1 als er ongeldige zijn

**Output bij single-postcode-modus:**
- Melding of de postcode geldig of ongeldig is, met reden
- Exit code 0 als geldig, exit code 1 als ongeldig

## Technisch ontwerp

### Bestanden die wijzigen

| Bestand | Wijziging |
|---------|-----------|
| `src/bag_tool/models.py` | Validatiefunctie `valideer_postcode(postcode: str) -> tuple[bool, str]` |
| `src/bag_tool/database.py` | Query `get_ongeldige_adressen() -> list[Adres]` + extra seed record |
| `src/bag_tool/cli.py` | Nieuw `validate` command met optionele argumenten |
| `tests/test_models.py` | Tests voor validatiefunctie (alle 3 regels + edge cases) |
| `tests/test_database.py` | Test voor ongeldige adressen query (5 foute records) |
| `tests/test_cli.py` | Tests voor validate command (beide modi) |

### Architectuur

De validatiefunctie komt in `models.py` zodat deze herbruikbaar is. De functie retourneert een tuple `(bool, str)` — geldig/ongeldig + reden. De database query in `database.py` gebruikt deze functie om alle adressen te filteren. Het CLI command in `cli.py` biedt twee modi aan via optionele Click argumenten.

### C4 Diagram

Zie `.agentic/architecture/c4-container-postcode-validatie.mmd`

```
┌─────────────────────────────────────────────────────────┐
│  bag-tool CLI Application                               │
│                                                         │
│  ┌──────────────┐   ┌──────────────┐   ┌─────────────┐ │
│  │   cli.py     │──>│ database.py  │──>│bag_sample.db│ │
│  │  (GEWIJZIGD) │   │ (GEWIJZIGD)  │   │ (bestaand)  │ │
│  │  + validate  │   │ + get_ongel- │   │ 25 records  │ │
│  │    command   │   │   dige_adres-│   │ (5 fout)    │ │
│  │              │   │   sen()      │   │             │ │
│  └──────┬───────┘   └──────────────┘   └─────────────┘ │
│         │                                               │
│         v                                               │
│  ┌──────────────┐                                       │
│  │  models.py   │                                       │
│  │ (GEWIJZIGD)  │                                       │
│  │ + valideer_  │                                       │
│  │   postcode() │                                       │
│  └──────────────┘                                       │
└─────────────────────────────────────────────────────────┘
```

## Acceptatiecriteria

1. **Validatie van alle adressen**
   - Gegeven: een database met 25 adressen waarvan 5 een ongeldige postcode hebben
   - Wanneer: de gebruiker `bag-tool validate` uitvoert
   - Dan: wordt een tabel getoond met de 5 ongeldige adressen en een samenvatting "20 geldig, 5 ongeldig", en is de exit code 1

2. **Validatie van een enkele geldige postcode**
   - Gegeven: een geldige postcode "1234 AB"
   - Wanneer: de gebruiker `bag-tool validate "1234 AB" 1` uitvoert
   - Dan: wordt gemeld dat de postcode geldig is, en is de exit code 0

3. **Validatie van een enkele ongeldige postcode — formaat**
   - Gegeven: een postcode met ongeldig formaat "1234ab"
   - Wanneer: de gebruiker `bag-tool validate "1234ab" 1` uitvoert
   - Dan: wordt gemeld dat de postcode ongeldig is met de reden, en is de exit code 1

4. **Validatie van uitgesloten lettercombinaties**
   - Gegeven: een postcode met uitgesloten letters "1234 SA"
   - Wanneer: de gebruiker `bag-tool validate "1234 SA" 1` uitvoert
   - Dan: wordt gemeld dat de lettercombinatie SA niet is toegestaan, en is de exit code 1

5. **Validatie van bereik**
   - Gegeven: een postcode met ongeldig bereik "0012 AB"
   - Wanneer: de gebruiker `bag-tool validate "0012 AB" 1` uitvoert
   - Dan: wordt gemeld dat het bereik ongeldig is, en is de exit code 1

## Technische risico's

- **Laag:** De validatiefunctie filtert in Python, niet in SQL. Bij grote datasets kan dit trager zijn, maar voor de huidige 25 records is dit geen probleem.
- **Laag:** De huisnummer-parameter bij single-postcode-modus wordt niet gebruikt (alleen formaat-validatie). Dit kan verwarrend zijn voor gebruikers, maar is consistent met de gewenste scope.
