from datetime import date

import pytest

from src.ledger import (
    AccountLedger,
    Entry,
    LimitExceededError,
    NoDiscountStrategy,
    TieredCashbackStrategy,
)


class FakeRepository:
    def __init__(self):
        self.entries = []

    def save(self, entry):
        self.entries.append(entry)

    def list_by_month(self, year, month):
        return [e for e in self.entries if e.day.year == year and e.day.month == month]


@pytest.fixture
def ledger():
    return AccountLedger(FakeRepository())


def test_valor_zero(ledger):
    with pytest.raises(ValueError):
        ledger.add(0, "x", date(2026, 12, 1))


def test_valor_negativo():
    with pytest.raises(ValueError):
        Entry(-10, "x", date(2026, 12, 1))


def test_limite_exato_permitido(ledger):
    ledger.add(5000, "x", date(2026, 12, 1))
    assert ledger.spent_in_month(2026, 12) == 5000


def test_limite_ultrapassado_nao_salva(ledger):
    ledger.add(4990, "x", date(2026, 12, 1))
    with pytest.raises(LimitExceededError):
        ledger.add(10.01, "y", date(2026, 12, 2))
    assert len(ledger.repository.entries) == 1


def test_limite_separado_por_mes(ledger):
    ledger.add(5000, "x", date(2026, 11, 30))
    ledger.add(5000, "y", date(2026, 12, 1))
    assert ledger.spent_in_month(2026, 12) == 5000


def test_mesmo_mes_ano_diferente(ledger):
    ledger.add(5000, "x", date(2025, 12, 1))
    ledger.add(100, "y", date(2026, 12, 1))
    assert ledger.spent_in_month(2026, 12) == 100


def test_sem_desconto(ledger):
    assert ledger.add(1000, "x", date(2026, 12, 1)).cashback == 0


@pytest.mark.parametrize(
    "valor, esperado",
    [(99.99, 0), (100, 1), (499.99, 5), (500, 10)],
)
def test_faixas_cashback(valor, esperado):
    assert TieredCashbackStrategy().calculate(valor) == esperado


def test_troca_de_strategy(ledger):
    assert ledger.add(500, "x", date(2026, 12, 1)).cashback == 0
    ledger.set_strategy(TieredCashbackStrategy())
    assert ledger.add(500, "y", date(2026, 12, 2)).cashback == 10
    ledger.set_strategy(NoDiscountStrategy())
    assert ledger.add(500, "z", date(2026, 12, 3)).cashback == 0
