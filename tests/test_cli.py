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
    assert "24 adressen gevonden" in result.output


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
