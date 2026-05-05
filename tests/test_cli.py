from unittest.mock import patch

import pytest
from click.testing import CliRunner

from bag_tool.cli import cli
from bag_tool.database import init_db


@pytest.fixture(autouse=True)
def tmp_db(tmp_path):
    db_path = tmp_path / "test.db"
    with patch("bag_tool.database.DB_PATH", db_path):
        init_db()
        yield db_path


@pytest.fixture()
def runner():
    return CliRunner()


def test_list_shows_all_adressen(runner):
    result = runner.invoke(cli, ["list"])
    assert result.exit_code == 0
    assert "Marktplein" in result.output
    assert "25 adressen gevonden" in result.output


def test_list_shows_woonplaatsen(runner):
    result = runner.invoke(cli, ["list"])
    assert "Apeldoorn" in result.output
    assert "Utrecht" in result.output
    assert "Amsterdam" in result.output


def test_info_existing_adres(runner):
    result = runner.invoke(cli, ["info", "7311 KZ", "1"])
    assert result.exit_code == 0
    assert "Marktplein" in result.output
    assert "Apeldoorn" in result.output
    assert "1910" in result.output


def test_info_nonexistent_adres(runner):
    result = runner.invoke(cli, ["info", "0000 XX", "999"])
    assert result.exit_code != 0
    assert "Geen adres gevonden" in result.output


def test_validate_all_shows_ongeldige(runner):
    result = runner.invoke(cli, ["validate"])
    assert result.exit_code == 1
    assert "1234ab" in result.output
    assert "12345 AB" in result.output
    assert "1234 SA" in result.output


def test_validate_all_shows_samenvatting(runner):
    result = runner.invoke(cli, ["validate"])
    assert "20 geldig" in result.output
    assert "5 ongeldig" in result.output


def test_validate_single_geldig(runner):
    result = runner.invoke(cli, ["validate", "1234 AB"])
    assert result.exit_code == 0
    assert "geldig" in result.output.lower()


def test_validate_single_ongeldig_formaat(runner):
    result = runner.invoke(cli, ["validate", "1234ab"])
    assert result.exit_code == 1
    assert "formaat" in result.output.lower() or "ongeldig" in result.output.lower()


def test_validate_single_uitgesloten_letters(runner):
    result = runner.invoke(cli, ["validate", "1234 SA"])
    assert result.exit_code == 1
    assert "SA" in result.output


def test_validate_single_ongeldig_bereik(runner):
    result = runner.invoke(cli, ["validate", "0012 AB"])
    assert result.exit_code == 1
    assert "bereik" in result.output.lower() or "1000" in result.output
