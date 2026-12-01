from decimal import Decimal


def calculate_duration(start_date, end_date):
    """Calculate trip duration in days, including both dates."""
    return (end_date - start_date).days + 1


def calculate_daily_budget(budget, duration):
    """Calculate average budget per day."""
    if duration <= 0:
        raise ValueError("Duration must be greater than zero")
    if budget is None:
        return None
    return budget / duration


def calculate_total_cost(costs):
    """Calculate total cost of all activities."""
    return sum((cost or Decimal("0") for cost in costs), Decimal("0"))


def calculate_remaining_budget(budget, total_cost):
    """Calculate remaining budget."""
    if budget is None:
        return None
    return budget - total_cost


def calculate_budget_usage(budget, total_cost):
    """Calculate percentage of budget used."""
    if budget is None:
        return None
    if budget == 0:
        return Decimal("0") if total_cost == 0 else Decimal("100")
    return (total_cost / budget) * 100


def calculate_cost_per_day(total_cost, duration):
    """Calculate average cost per trip day."""
    if duration <= 0:
        raise ValueError("Duration must be greater than zero")
    return total_cost / duration


def calculate_average_activity_cost(costs):
    """Calculate average cost of activities."""
    if not costs:
        return Decimal("0")
    total = calculate_total_cost(costs)
    return total / len(costs)


def calculate_daily_costs(daily_activities):
    """Calculate activity costs grouped by day."""
    return {
        day: calculate_total_cost(costs)
        for day, costs in daily_activities.items()
    }


def calculate_most_expensive_day(daily_costs):
    """Find the day with the highest activity costs."""
    if not daily_costs:
        return None
    return max(daily_costs, key=daily_costs.get)


def calculate_budget_status(budget, total_cost):
    """Check whether the budget covers planned activities."""
    if budget is None:
        return "budget_not_set"
    if total_cost <= budget:
        return "within_budget"
    return "over_budget"
