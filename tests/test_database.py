import sqlite3
from unittest.mock import patch

import pytest

from bag_tool.database import get_adres, get_ongeldige_adressen, init_db, list_adressen


@pytest.fixture(autouse=True)
def tmp_db(tmp_path):
    db_path = tmp_path / "test.db"
    with patch("bag_tool.database.DB_PATH", db_path):
        init_db()
        yield db_path


def test_init_db_creates_table(tmp_db):
    conn = sqlite3.connect(tmp_db)
    tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    conn.close()
    assert ("adressen",) in tables


def test_init_db_seeds_data(tmp_db):
    conn = sqlite3.connect(tmp_db)
    count = conn.execute("SELECT COUNT(*) FROM adressen").fetchone()[0]
    conn.close()
    assert count == 25


def test_list_adressen_returns_all():
    adressen = list_adressen()
    assert len(adressen) == 25
    assert all(a.straatnaam for a in adressen)


def test_list_adressen_sorted_by_woonplaats():
    adressen = list_adressen()
    woonplaatsen = [a.woonplaats for a in adressen]
    assert woonplaatsen == sorted(woonplaatsen)


def test_get_adres_existing():
    adres = get_adres("7311 KZ", 1)
    assert adres is not None
    assert adres.straatnaam == "Marktplein"
    assert adres.woonplaats == "Apeldoorn"


def test_get_adres_nonexistent():
    adres = get_adres("0000 XX", 999)
    assert adres is None


def test_get_ongeldige_adressen_returns_five():
    ongeldige = get_ongeldige_adressen()
    assert len(ongeldige) == 5


def test_get_ongeldige_adressen_bevat_bekende_fouten():
    ongeldige = get_ongeldige_adressen()
    postcodes = [a.postcode for a in ongeldige]
    assert "1234ab" in postcodes
    assert "12345 AB" in postcodes
    assert "ABCD 12" in postcodes
    assert "5678  KL" in postcodes
    assert "1234 SA" in postcodes
