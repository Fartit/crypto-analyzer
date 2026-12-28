from abc import ABC, abstractmethod
from dataclasses import asdict
import csv
import json
from pathlib import Path
from src.analyzer import AnalysisResult


class BaseReporter(ABC):
    @abstractmethod
    def report(self, result: AnalysisResult) -> None:
        pass


class ConsoleReporter(BaseReporter):
    def report(self, result: AnalysisResult) -> None:
        print(f"\n=== Анализ рынка ({result.total_coins} монет) ===")
        print(f"Общая капитализация: ${result.total_market_cap:,.2f}")
        print(f"Объём торгов за 24ч: ${result.total_volume_24h:,.2f}")

        print("\nЛидеры роста:")
        for coin in result.top_gainers:
            print(f"  - {coin}")

        print("\nЛидеры падения:")
        for coin in result.top_losers:
            print(f"  - {coin}")

        print("\nТоп по объёму торгов:")
        for coin in result.top_by_volume:
            print(f"  - {coin.name} ({coin.symbol.upper()}): ${coin.total_volume:,.2f}")


class JsonReporter(BaseReporter):
    def __init__(self, filepath: str = "crypto_report.json") -> None:
        self.filepath = Path(filepath)

    def report(self, result: AnalysisResult) -> None:
        payload = asdict(result)
        with self.filepath.open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        print(f"JSON-отчёт сохранён в {self.filepath}")


class CsvReporter(BaseReporter):
    def __init__(self, filepath: str = "crypto_report.csv") -> None:
        self.filepath = Path(filepath)

    def report(self, result: AnalysisResult) -> None:
        fieldnames = ["category", "symbol", "name", "current_price", "price_change_24h", "total_volume"]
        rows = []

        for category, coins in [
            ("gainer", result.top_gainers),
            ("loser", result.top_losers),
            ("volume", result.top_by_volume),
        ]:
            for coin in coins:
                rows.append({
                    "category": category,
                    "symbol": coin.symbol.upper(),
                    "name": coin.name,
                    "current_price": coin.current_price,
                    "price_change_24h": coin.price_change_24h,
                    "total_volume": coin.total_volume,
                })

        with self.filepath.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        print(f"CSV-отчёт сохранён в {self.filepath}")
