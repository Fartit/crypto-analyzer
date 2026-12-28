from dataclasses import dataclass
from functools import total_ordering


@total_ordering
@dataclass
class Coin:
    id: str
    symbol: str
    name: str
    current_price: float
    market_cap: float
    total_volume: float
    price_change_24h: float

    def __repr__(self) -> str:
        return f"Coin({self.symbol.upper()}: {self.price_change_24h:+.2f}%)"

    def __str__(self) -> str:
        return (
            f"{self.name} ({self.symbol.upper()}): "
            f"${self.current_price:,.2f} ({self.price_change_24h:+.2f}%)"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Coin):
            return NotImplemented
        return self.price_change_24h == other.price_change_24h

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Coin):
            return NotImplemented
        return self.price_change_24h < other.price_change_24h

    def has_higher_market_cap_than(self, other: "Coin") -> bool:
        return self.market_cap > other.market_cap
