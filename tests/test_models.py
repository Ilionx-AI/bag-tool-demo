from bag_tool.models import Adres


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
