from datetime import date
from decimal import Decimal
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import get_db
from app.routers import calculations as calculations_router


@pytest.fixture
def client(monkeypatch):
    # Создаём тестовые активности
    activity_1 = SimpleNamespace(estimated_cost=Decimal("100"))
    activity_2 = SimpleNamespace(estimated_cost=Decimal("50"))
    activity_3 = SimpleNamespace(estimated_cost=Decimal("200"))

    # Создаём тестовые дни поездки
    day_1 = SimpleNamespace(
        day_date=date(2027, 6, 10),
        activities=[activity_1, activity_2],
    )
    day_2 = SimpleNamespace(
        day_date=date(2027, 6, 11),
        activities=[activity_3],
    )

    # Создаём тестовую поездку
    trip = SimpleNamespace(
        id=1,
        start_date=date(2027, 6, 10),
        end_date=date(2027, 6, 14),
        budget=Decimal("1000"),
        days=[day_1, day_2],
    )

    # Подменяем получение поездки тестовыми данными
    monkeypatch.setattr(
        calculations_router,
        "get_trip_with_activities",
        lambda trip_id, db: trip,
    )

    # Не подключаем настоящую базу данных
    def override_get_db():
        yield None

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


def test_trip_duration(client):
    response = client.get("/trips/1/calculations/duration")
    assert response.status_code == 200
    assert response.json()["duration_days"] == 5


def test_daily_budget(client):
    response = client.get("/trips/1/calculations/daily-budget")
    assert response.status_code == 200
    assert response.json()["daily_budget"] == 200


def test_total_cost(client):
    response = client.get("/trips/1/calculations/total-cost")
    assert response.status_code == 200
    assert response.json()["total_cost"] == 350


def test_remaining_budget(client):
    response = client.get("/trips/1/calculations/remaining-budget")
    assert response.status_code == 200
    assert response.json()["remaining_budget"] == 650


def test_budget_usage(client):
    response = client.get("/trips/1/calculations/budget-usage")
    assert response.status_code == 200
    assert response.json()["budget_usage_percent"] == 35


def test_cost_per_day(client):
    response = client.get("/trips/1/calculations/cost-per-day")
    assert response.status_code == 200
    assert response.json()["cost_per_day"] == 70


def test_average_activity_cost(client):
    response = client.get("/trips/1/calculations/average-activity-cost")
    assert response.status_code == 200
    assert response.json()["average_activity_cost"] == pytest.approx(350 / 3)


def test_daily_costs(client):
    response = client.get("/trips/1/calculations/daily-costs")
    assert response.status_code == 200
    assert response.json()["daily_costs"] == {
        "2027-06-10": 150,
        "2027-06-11": 200,
    }


def test_most_expensive_day(client):
    response = client.get("/trips/1/calculations/most-expensive-day")
    assert response.status_code == 200
    assert response.json()["most_expensive_day"] == "2027-06-11"


def test_budget_status(client):
    response = client.get("/trips/1/calculations/budget-status")
    assert response.status_code == 200
    assert response.json()["budget_status"] == "within_budget"
