import sqlite3
from pathlib import Path

from bag_tool.models import Adres, valideer_postcode

DB_PATH = Path(__file__).parent / "data" / "bag_sample.db"

SEED_DATA = [
    ("Marktplein", 1, "7311 KZ", "Apeldoorn", 1910, 320, "winkelfunctie"),
    ("Marktplein", 3, "7311 KZ", "Apeldoorn", 1925, 180, "woonfunctie"),
    ("Hoofdstraat", 12, "7311 NH", "Apeldoorn", 1952, 95, "woonfunctie"),
    ("Deventerstraat", 45, "7311 LR", "Apeldoorn", 1978, 150, "kantoorfunctie"),
    ("Stationsplein", 2, "7311 NV", "Apeldoorn", 2003, 4200, "kantoorfunctie"),
    ("Domplein", 1, "3512 JC", "Utrecht", 1382, 450, "bijeenkomstfunctie"),
    ("Oudegracht", 88, "3511 AV", "Utrecht", 1650, 120, "winkelfunctie"),
    ("Neude", 5, "3512 AE", "Utrecht", 1780, 210, "kantoorfunctie"),
    ("Croeselaan", 15, "3521 BJ", "Utrecht", 2014, 3500, "kantoorfunctie"),
    ("Dam", 1, "1012 JS", "Amsterdam", 1655, 12000, "kantoorfunctie"),
    ("Kalverstraat", 152, "1012 XE", "Amsterdam", 1890, 85, "winkelfunctie"),
    ("Herengracht", 502, "1017 CB", "Amsterdam", 1672, 340, "woonfunctie"),
    ("Prinsengracht", 263, "1016 GV", "Amsterdam", 1635, 450, "woonfunctie"),
    ("Zuidas", 100, "1082 MD", "Amsterdam", 2018, 8500, "kantoorfunctie"),
    ("Binnenhof", 1, "2513 AA", "Den Haag", 1446, 8500, "kantoorfunctie"),
    ("Grote Marktstraat", 25, "2511 BJ", "Den Haag", 1960, 200, "winkelfunctie"),
    ("Coolsingel", 40, "3011 AD", "Rotterdam", 1940, 6000, "kantoorfunctie"),
    ("Witte de Withstraat", 63, "3012 BN", "Rotterdam", 1905, 95, "woonfunctie"),
    ("Grote Markt", 1, "9712 HN", "Groningen", 1810, 350, "bijeenkomstfunctie"),
    ("Brink", 42, "7411 BR", "Deventer", 1575, 280, "woonfunctie"),
    # Bewust foute postcodes voor validatie-demo
    ("Dorpsstraat", 7, "1234ab", "Apeldoorn", 1990, 110, "woonfunctie"),
    ("Kerkweg", 15, "12345 AB", "Utrecht", 1985, 95, "woonfunctie"),
    ("Molenstraat", 3, "ABCD 12", "Amsterdam", 1970, 88, "woonfunctie"),
    ("Parkweg", 22, "5678  KL", "Rotterdam", 2001, 145, "kantoorfunctie"),
    ("Lindenweg", 9, "1234 SA", "Den Haag", 1995, 102, "woonfunctie"),
]


def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def init_db() -> None:
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS adressen (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            straatnaam TEXT NOT NULL,
            huisnummer INTEGER NOT NULL,
            postcode TEXT NOT NULL,
            woonplaats TEXT NOT NULL,
            bouwjaar INTEGER NOT NULL,
            oppervlakte INTEGER NOT NULL,
            gebruiksdoel TEXT NOT NULL
        )
    """)
    existing = conn.execute("SELECT COUNT(*) FROM adressen").fetchone()[0]
    if existing == 0:
        conn.executemany(
            "INSERT INTO adressen (straatnaam, huisnummer, postcode, woonplaats, bouwjaar, oppervlakte, gebruiksdoel) VALUES (?, ?, ?, ?, ?, ?, ?)",
            SEED_DATA,
        )
    conn.commit()
    conn.close()


def list_adressen() -> list[Adres]:
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, straatnaam, huisnummer, postcode, woonplaats, bouwjaar, oppervlakte, gebruiksdoel FROM adressen ORDER BY woonplaats, straatnaam"
    ).fetchall()
    conn.close()
    return [Adres(*row) for row in rows]


def get_ongeldige_adressen() -> list[Adres]:
    adressen = list_adressen()
    return [a for a in adressen if not valideer_postcode(a.postcode)[0]]


def get_adres(postcode: str, huisnummer: int) -> Adres | None:
    conn = get_connection()
    row = conn.execute(
        "SELECT id, straatnaam, huisnummer, postcode, woonplaats, bouwjaar, oppervlakte, gebruiksdoel FROM adressen WHERE postcode = ? AND huisnummer = ?",
        (postcode, huisnummer),
    ).fetchone()
    conn.close()
    return Adres(*row) if row else None
