from src.analyzer import CryptoAnalyzer
from src.providers import BaseProvider
from src.reporters import BaseReporter


class CryptoApp:
    def __init__(self, provider: BaseProvider, reporter: BaseReporter) -> None:
        self.provider = provider
        self.reporter = reporter

    def run(self, top_n: int = 3, limit: int = 50) -> None:
        coins = self.provider.fetch_coins(limit=limit)
        analyzer = CryptoAnalyzer(coins)
        result = analyzer.analyze(top_n=top_n)
        self.reporter.report(result)
