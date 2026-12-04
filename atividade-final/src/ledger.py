from dataclasses import dataclass
from datetime import date


class LimitExceededError(Exception):
    pass


@dataclass
class Entry:
    amount: float
    description: str
    day: date
    cashback: float = 0.0

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("valor deve ser maior que zero")


class NoDiscountStrategy:
    def calculate(self, amount):
        return 0.0


class TieredCashbackStrategy:
    def calculate(self, amount):
        if amount >= 500:
            return round(amount * 0.02, 2)
        if amount >= 100:
            return round(amount * 0.01, 2)
        return 0.0


class AccountLedger:
    def __init__(self, repository, strategy=None, monthly_limit=5000.0):
        self.repository = repository
        self.strategy = strategy or NoDiscountStrategy()
        self.monthly_limit = monthly_limit

    def set_strategy(self, strategy):
        self.strategy = strategy

    def spent_in_month(self, year, month):
        return sum(e.amount for e in self.repository.list_by_month(year, month))

    def add(self, amount, description, day):
        entry = Entry(amount, description, day)
        total = self.spent_in_month(day.year, day.month) + amount
        if total > self.monthly_limit:
            raise LimitExceededError("limite mensal ultrapassado")
        entry.cashback = self.strategy.calculate(amount)
        self.repository.save(entry)
        return entry
