from dataclasses import dataclass


@dataclass
class Adres:
    id: int
    straatnaam: str
    huisnummer: int
    postcode: str
    woonplaats: str
    bouwjaar: int
    oppervlakte: int
    gebruiksdoel: str
