import typer
from agents.hermes_agent import HermesAgent

app = typer.Typer(help="Hermes Lead Generator")


@app.command()
def scrape(
    keyword: str,
    city: str,
    limit: int = 100,
):
    """
    Run Lead Generation
    """

    agent = HermesAgent()

    agent.run(
        keyword=keyword,
        city=city,
        limit=limit,
    )


if __name__ == "__main__":
    app()