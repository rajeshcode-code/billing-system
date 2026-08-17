from types import SimpleNamespace

import pytest

from app.services.denomination_service import calculate_change


class FakeQuery:
    def __init__(self, denominations):
        self.denominations = denominations

    def filter(self, *args, **kwargs):
        return self

    def order_by(self, *args, **kwargs):
        self.denominations.sort(
            key=lambda item: item.value,
            reverse=True,
        )
        return self

    def all(self):
        return self.denominations


class FakeSession:
    def __init__(self, denominations):
        self.denominations = denominations

    def query(self, model):
        return FakeQuery(self.denominations)


def create_denominations():
    return [
        SimpleNamespace(
            value=500,
            available_count=10,
        ),
        SimpleNamespace(
            value=50,
            available_count=20,
        ),
        SimpleNamespace(
            value=20,
            available_count=20,
        ),
        SimpleNamespace(
            value=10,
            available_count=20,
        ),
        SimpleNamespace(
            value=5,
            available_count=20,
        ),
        SimpleNamespace(
            value=2,
            available_count=20,
        ),
        SimpleNamespace(
            value=1,
            available_count=20,
        ),
    ]


def test_zero_balance():
    db = FakeSession(create_denominations())

    result = calculate_change(0, db)

    assert result == []


def test_exact_change():
    db = FakeSession(create_denominations())

    result = calculate_change(140, db)

    total = sum(
        item["value"] * item["count"]
        for item in result
    )

    assert total == 140


def test_change_respects_available_count():
    denominations = [
        SimpleNamespace(
            value=100,
            available_count=1,
        ),
        SimpleNamespace(
            value=50,
            available_count=2,
        ),
    ]

    db = FakeSession(denominations)

    result = calculate_change(100, db)

    assert result == [
        {
            "value": 100,
            "count": 1,
        }
    ]


def test_impossible_change():
    denominations = [
        SimpleNamespace(
            value=5,
            available_count=1,
        ),
        SimpleNamespace(
            value=2,
            available_count=1,
        ),
    ]

    db = FakeSession(denominations)

    with pytest.raises(ValueError):
        calculate_change(4, db)