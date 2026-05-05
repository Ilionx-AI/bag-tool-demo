import re
from dataclasses import dataclass

POSTCODE_REGEX = re.compile(r"^\d{4} [A-Z]{2}$")
UITGESLOTEN_LETTERS = {"SA", "SD", "SS"}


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


def valideer_postcode(postcode: str) -> tuple[bool, str]:
    if not POSTCODE_REGEX.match(postcode):
        return False, f"Ongeldig formaat: '{postcode}' (verwacht: 1234 AB)"
    cijfers = int(postcode[:4])
    if cijfers < 1000:
        return False, f"Ongeldig bereik: {cijfers} (moet tussen 1000 en 9999 liggen)"
    letters = postcode[5:]
    if letters in UITGESLOTEN_LETTERS:
        return False, f"Lettercombinatie {letters} is niet toegestaan"
    return True, ""
