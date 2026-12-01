from datetime import date
from decimal import Decimal

import pytest

from app.services.calculations import (
    calculate_duration,
    calculate_daily_budget,
    calculate_total_cost,
    calculate_remaining_budget,
    calculate_budget_usage,
    calculate_cost_per_day,
    calculate_average_activity_cost,
    calculate_daily_costs,
    calculate_most_expensive_day,
    calculate_budget_status,
)


def test_calculate_duration():
    result = calculate_duration(
        date(2027, 6, 10),
        date(2027, 6, 12)
    )
    assert result == 3


def test_calculate_daily_budget():
    result = calculate_daily_budget(Decimal("900"), 3)
    assert result == Decimal("300")


def test_calculate_total_cost():
    result = calculate_total_cost([
        Decimal("100"),
        Decimal("200"),
        Decimal("50")
    ])
    assert result == Decimal("350")


def test_calculate_remaining_budget():
    result = calculate_remaining_budget(
        Decimal("2000"),
        Decimal("1200")
    )
    assert result == Decimal("800")


def test_calculate_budget_usage():
    result = calculate_budget_usage(
        Decimal("2000"),
        Decimal("1000")
    )
    assert result == Decimal("50")


def test_calculate_cost_per_day():
    result = calculate_cost_per_day(
        Decimal("900"),
        3
    )
    assert result == Decimal("300")


def test_calculate_average_activity_cost():
    result = calculate_average_activity_cost([
        Decimal("100"),
        Decimal("200"),
        Decimal("300")
    ])
    assert result == Decimal("200")


def test_calculate_daily_costs():
    result = calculate_daily_costs({
        "2027-06-10": [
            Decimal("100"),
            Decimal("50")
        ],
        "2027-06-11": [
            Decimal("200")
        ]
    })

    assert result == {
        "2027-06-10": Decimal("150"),
        "2027-06-11": Decimal("200")
    }


def test_calculate_most_expensive_day():
    result = calculate_most_expensive_day({
        "2027-06-10": Decimal("150"),
        "2027-06-11": Decimal("300"),
        "2027-06-12": Decimal("100")
    })

    assert result == "2027-06-11"


def test_calculate_budget_status():
    result = calculate_budget_status(
        Decimal("2000"),
        Decimal("1500")
    )

    assert result == "within_budget"
