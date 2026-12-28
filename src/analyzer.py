from dataclasses import dataclass
from src.models import Coin


@dataclass
class AnalysisResult:
    total_coins: int
    total_market_cap: float
    total_volume_24h: float
    top_gainers: list[Coin]
    top_losers: list[Coin]
    top_by_volume: list[Coin]


class CryptoAnalyzer:
    def __init__(self, coins: list[Coin]) -> None:
        self.coins = coins

    def get_top_gainers(self, top_n: int = 3) -> list[Coin]:
        return sorted(self.coins, reverse=True)[:top_n]

    def get_top_losers(self, top_n: int = 3) -> list[Coin]:
        return sorted(self.coins)[:top_n]

    def get_top_by_volume(self, top_n: int = 3) -> list[Coin]:
        return sorted(self.coins, key=lambda c: c.total_volume, reverse=True)[:top_n]

    def analyze(self, top_n: int = 3) -> AnalysisResult:
        return AnalysisResult(
            total_coins=len(self.coins),
            total_market_cap=sum(c.market_cap for c in self.coins),
            total_volume_24h=sum(c.total_volume for c in self.coins),
            top_gainers=self.get_top_gainers(top_n),
            top_losers=self.get_top_losers(top_n),
            top_by_volume=self.get_top_by_volume(top_n),
        )
