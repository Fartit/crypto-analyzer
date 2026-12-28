from enum import Enum
import os
from dotenv import load_dotenv
import typer

from src.app import CryptoApp
from src.providers import BaseProvider, CoinGeckoProvider, CoinMarketCapProvider
from src.reporters import BaseReporter, ConsoleReporter, CsvReporter, JsonReporter

app = typer.Typer(help="CLI-утилита для анализа криптовалютного рынка.")


class SourceChoice(str, Enum):
    coingecko = "coingecko"
    coinmarketcap = "coinmarketcap"


class OutputChoice(str, Enum):
    console = "console"
    json = "json"
    csv = "csv"


def build_provider(source: SourceChoice) -> BaseProvider:
    if source == SourceChoice.coingecko:
        return CoinGeckoProvider()
    if source == SourceChoice.coinmarketcap:
        api_key = os.getenv("CMC_API_KEY", "")
        return CoinMarketCapProvider(api_key=api_key)
    raise typer.BadParameter(f"Неизвестный источник: {source}")


def build_reporter(output: OutputChoice) -> BaseReporter:
    reporters: dict[OutputChoice, BaseReporter] = {
        OutputChoice.console: ConsoleReporter(),
        OutputChoice.json: JsonReporter(),
        OutputChoice.csv: CsvReporter(),
    }
    return reporters[output]


@app.command()
def analyze(
    source: SourceChoice = typer.Option(SourceChoice.coingecko, "--source", help="Источник данных"),
    output: OutputChoice = typer.Option(OutputChoice.console, "--output", help="Формат вывода"),
    top: int = typer.Option(3, "--top", min=1, help="Количество лидеров роста/падения"),
) -> None:
    load_dotenv()
    try:
        provider = build_provider(source)
        reporter = build_reporter(output)
        crypto_app = CryptoApp(provider=provider, reporter=reporter)
        crypto_app.run(top_n=top)
    except Exception as exc:
        typer.secho(f"Ошибка: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
