import pytest

from bag_tool.models import Adres, valideer_postcode


def test_adres_creation():
    adres = Adres(
        id=1,
        straatnaam="Marktplein",
        huisnummer=1,
        postcode="7311 KZ",
        woonplaats="Apeldoorn",
        bouwjaar=1910,
        oppervlakte=320,
        gebruiksdoel="winkelfunctie",
    )
    assert adres.straatnaam == "Marktplein"
    assert adres.postcode == "7311 KZ"
    assert adres.woonplaats == "Apeldoorn"


def test_adres_equality():
    kwargs = dict(
        id=1,
        straatnaam="Dam",
        huisnummer=1,
        postcode="1012 JS",
        woonplaats="Amsterdam",
        bouwjaar=1655,
        oppervlakte=12000,
        gebruiksdoel="kantoorfunctie",
    )
    assert Adres(**kwargs) == Adres(**kwargs)


@pytest.mark.parametrize(
    "postcode",
    ["1234 AB", "1000 AA", "9999 ZZ", "7311 KZ", "3512 JC"],
)
def test_valideer_postcode_geldig(postcode):
    geldig, reden = valideer_postcode(postcode)
    assert geldig is True
    assert reden == ""


@pytest.mark.parametrize(
    "postcode",
    ["1234ab", "12345 AB", "ABCD 12", "5678  KL", "abc", ""],
)
def test_valideer_postcode_ongeldig_formaat(postcode):
    geldig, reden = valideer_postcode(postcode)
    assert geldig is False
    assert reden != ""


@pytest.mark.parametrize(
    "postcode",
    ["0012 AB", "0000 ZZ", "0999 HK"],
)
def test_valideer_postcode_ongeldig_bereik(postcode):
    geldig, reden = valideer_postcode(postcode)
    assert geldig is False
    assert "bereik" in reden.lower() or "1000" in reden


@pytest.mark.parametrize(
    "postcode,letters",
    [("1234 SA", "SA"), ("5678 SD", "SD"), ("9999 SS", "SS")],
)
def test_valideer_postcode_uitgesloten_letters(postcode, letters):
    geldig, reden = valideer_postcode(postcode)
    assert geldig is False
    assert letters in reden
