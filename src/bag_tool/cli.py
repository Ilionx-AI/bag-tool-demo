import click
from rich.console import Console
from rich.table import Table

from bag_tool.database import get_adres, init_db, list_adressen

console = Console()


@click.group()
def cli() -> None:
    """BAG Tool — CLI voor Basisregistratie Adressen en Gebouwen."""
    init_db()


@cli.command()
def list() -> None:
    """Toon alle adressen in de database."""
    adressen = list_adressen()

    table = Table(title="BAG Adressen")
    table.add_column("Straat", style="cyan")
    table.add_column("Nr", justify="right")
    table.add_column("Postcode", style="green")
    table.add_column("Woonplaats", style="magenta")
    table.add_column("Bouwjaar", justify="right")
    table.add_column("m²", justify="right")
    table.add_column("Gebruiksdoel", style="yellow")

    for adres in adressen:
        table.add_row(
            adres.straatnaam,
            str(adres.huisnummer),
            adres.postcode,
            adres.woonplaats,
            str(adres.bouwjaar),
            str(adres.oppervlakte),
            adres.gebruiksdoel,
        )

    console.print(table)
    console.print(f"\n[dim]{len(adressen)} adressen gevonden[/dim]")


@cli.command()
@click.argument("postcode")
@click.argument("huisnummer", type=int)
def info(postcode: str, huisnummer: int) -> None:
    """Toon details van een adres op basis van postcode en huisnummer."""
    adres = get_adres(postcode, huisnummer)

    if adres is None:
        console.print(f"[red]Geen adres gevonden voor {postcode} {huisnummer}[/red]")
        raise SystemExit(1)

    console.print(f"\n[bold]{adres.straatnaam} {adres.huisnummer}[/bold]")
    console.print(f"  Postcode:      {adres.postcode}")
    console.print(f"  Woonplaats:    {adres.woonplaats}")
    console.print(f"  Bouwjaar:      {adres.bouwjaar}")
    console.print(f"  Oppervlakte:   {adres.oppervlakte} m²")
    console.print(f"  Gebruiksdoel:  {adres.gebruiksdoel}")
