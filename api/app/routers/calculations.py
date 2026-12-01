from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..database import get_db
from .. import models
from ..services import calculations as calc


router = APIRouter(
    prefix="/trips/{trip_id}/calculations",
    tags=["Trip Calculations"]
)


def get_trip_with_activities(trip_id: int, db: Session):
    trip = db.scalar(
        select(models.Trip)
        .options(
            selectinload(models.Trip.days)
            .selectinload(models.TripDay.activities)
        )
        .where(models.Trip.id == trip_id)
    )

    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    return trip


def get_activity_costs(trip):
    return [
        activity.estimated_cost or Decimal("0")
        for day in trip.days
        for activity in day.activities
    ]


def get_daily_activity_costs(trip):
    return {
        str(day.day_date): [
            activity.estimated_cost or Decimal("0")
            for activity in day.activities
        ]
        for day in trip.days
    }


# 1. Trip duration
@router.get("/duration")
def trip_duration(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)
    return {
        "duration_days": calc.calculate_duration(
            trip.start_date, trip.end_date
        )
    }


# 2. Daily budget
@router.get("/daily-budget")
def daily_budget(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)
    duration = calc.calculate_duration(trip.start_date, trip.end_date)

    return {
        "daily_budget": calc.calculate_daily_budget(
            trip.budget, duration
        )
    }


# 3. Total activity cost
@router.get("/total-cost")
def total_cost(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)
    return {
        "total_cost": calc.calculate_total_cost(
            get_activity_costs(trip)
        )
    }


# 4. Remaining budget
@router.get("/remaining-budget")
def remaining_budget(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)
    total = calc.calculate_total_cost(get_activity_costs(trip))

    return {
        "remaining_budget": calc.calculate_remaining_budget(
            trip.budget, total
        )
    }


# 5. Budget usage percentage
@router.get("/budget-usage")
def budget_usage(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)
    total = calc.calculate_total_cost(get_activity_costs(trip))

    return {
        "budget_usage_percent": calc.calculate_budget_usage(
            trip.budget, total
        )
    }


# 6. Average cost per day
@router.get("/cost-per-day")
def cost_per_day(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)
    duration = calc.calculate_duration(trip.start_date, trip.end_date)
    total = calc.calculate_total_cost(get_activity_costs(trip))

    return {
        "cost_per_day": calc.calculate_cost_per_day(total, duration)
    }


# 7. Average activity cost
@router.get("/average-activity-cost")
def average_activity_cost(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)

    return {
        "average_activity_cost": calc.calculate_average_activity_cost(
            get_activity_costs(trip)
        )
    }


# 8. Costs grouped by day
@router.get("/daily-costs")
def daily_costs(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)

    return {
        "daily_costs": calc.calculate_daily_costs(
            get_daily_activity_costs(trip)
        )
    }


# 9. Most expensive day
@router.get("/most-expensive-day")
def most_expensive_day(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)
    daily = calc.calculate_daily_costs(get_daily_activity_costs(trip))

    return {
        "most_expensive_day": calc.calculate_most_expensive_day(daily)
    }


# 10. Budget status
@router.get("/budget-status")
def budget_status(trip_id: int, db: Session = Depends(get_db)):
    trip = get_trip_with_activities(trip_id, db)
    total = calc.calculate_total_cost(get_activity_costs(trip))

    return {
        "budget_status": calc.calculate_budget_status(trip.budget, total)
    }
