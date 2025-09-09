import typer
from .client import get

app = typer.Typer()

@app.command()
def search_committees(q: str, cycle: int = typer.Option(2024, help="Election cycle")):
    """Search committees by name."""
    data = get("committees", q=q, cycle=cycle, sort="committee_id")
    for c in data.get("results", [])[:10]:
        typer.echo(f"{c['committee_id']} | {c['name']} | {c.get('committee_type_full','')}")

@app.command()
def committee_filings(committee_id: str, cycle: int = typer.Option(2024)):
    data = get(f"committee/{committee_id}/filings", cycle=cycle)
    for f in data.get("results", [])[:10]:
        typer.echo(f"{f.get('report_title','')} | {f.get('receipt_date','')} | {f.get('form_type','')}")
