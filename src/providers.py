
from abc import ABC, abstractmethod
import requests
from src.models import Coin


class BaseProvider(ABC):
    @abstractmethod
    def fetch_coins(self, limit: int = 50) -> list[Coin]:
        pass


class CoinGeckoProvider(BaseProvider):
    BASE_URL = "https://api." + "coingecko.com" + "/api/v3/coins/markets"

    def fetch_coins(self, limit: int = 50) -> list[Coin]:
        params = {
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": limit,
            "page": 1,
            "sparkline": "false",
        }
        with requests.Session() as session:
            response = session.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            raw_data = response.json()

        return [
            Coin(
                id=item["id"],
                symbol=item["symbol"],
                name=item["name"],
                current_price=float(item.get("current_price") or 0),
                market_cap=float(item.get("market_cap") or 0),
                total_volume=float(item.get("total_volume") or 0),
                price_change_24h=float(item.get("price_change_percentage_24h") or 0),
            )
            for item in raw_data
        ]


class CoinMarketCapProvider(BaseProvider):
    BASE_URL = "https://pro-api." + "coinmarketcap.com" + "/v1/cryptocurrency/listings/latest"

    def __init__(self, api_key: str) -> None:
        if not api_key:
            raise ValueError("API-ключ CoinMarketCap не задан (проверьте CMC_API_KEY в .env).")
        self.api_key = api_key

    def fetch_coins(self, limit: int = 50) -> list[Coin]:
        headers = {
            "Accepts": "application/json",
            "X-CMC_PRO_API_KEY": self.api_key,
        }
        params = {"start": "1", "limit": limit, "convert": "USD"}

        with requests.Session() as session:
            session.headers.update(headers)
            response = session.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            raw_data = response.json().get("data", [])

        coins: list[Coin] = []
        for item in raw_data:
            quote = item.get("quote", {}).get("USD", {})
            coins.append(
                Coin(
                    id=item["slug"],
                    symbol=item["symbol"],
                    name=item["name"],
                    current_price=float(quote.get("price") or 0),
                    market_cap=float(quote.get("market_cap") or 0),
                    total_volume=float(quote.get("volume_24h") or 0),
                    price_change_24h=float(quote.get("percent_change_24h") or 0),
                )
            )
        return coins
