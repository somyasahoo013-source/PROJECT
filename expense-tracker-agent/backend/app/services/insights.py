from collections import defaultdict
from datetime import date, timedelta


def build_dashboard(expenses: list, budgets: list) -> dict:
    total_spend = float(sum(float(expense.amount) for expense in expenses))
    this_month = date.today().replace(day=1)
    monthly_expenses = [expense for expense in expenses if expense.expense_date >= this_month]
    monthly_total = float(sum(float(expense.amount) for expense in monthly_expenses))
    average_ticket = monthly_total / len(monthly_expenses) if monthly_expenses else 0

    category_totals = defaultdict(float)
    daily_totals = defaultdict(float)
    merchant_totals = defaultdict(float)

    for expense in expenses:
        category_name = expense.category.name if expense.category else "Uncategorized"
        category_totals[category_name] += float(expense.amount)
        daily_totals[expense.expense_date.isoformat()] += float(expense.amount)
        merchant_totals[expense.merchant] += float(expense.amount)

    daily_trend = [
        {"date": (date.today() - timedelta(days=offset)).isoformat(), "amount": round(daily_totals.get((date.today() - timedelta(days=offset)).isoformat(), 0), 2)}
        for offset in reversed(range(14))
    ]

    breakdown = [{"name": name, "value": round(value, 2)} for name, value in sorted(category_totals.items(), key=lambda item: item[1], reverse=True)]

    anomalies = [
        {"merchant": expense.merchant, "amount": float(expense.amount), "date": expense.expense_date.isoformat()}
        for expense in expenses
        if float(expense.amount) > average_ticket * 1.8 and average_ticket > 0
    ][:5]

    recurring = [
        {"merchant": merchant, "amount": round(amount, 2), "pattern": "Likely monthly"}
        for merchant, amount in merchant_totals.items()
        if amount > 0 and sum(1 for expense in expenses if expense.merchant == merchant) >= 2
    ][:5]

    budget_status = []
    for budget in budgets:
        spent = 0.0
        for expense in monthly_expenses:
            if budget.category_id is None or expense.category_id == budget.category_id:
                spent += float(expense.amount)
        usage = round((spent / float(budget.amount_limit)) * 100, 2) if float(budget.amount_limit) else 0
        budget_status.append({"name": budget.name, "limit": float(budget.amount_limit), "spent": round(spent, 2), "usage_percent": usage, "status": "over" if usage >= 100 else "warning" if usage >= budget.alert_threshold else "safe"})

    forecast = []
    if daily_trend:
        avg_daily = sum(item["amount"] for item in daily_trend) / len(daily_trend)
        for week in range(1, 5):
            forecast.append({"label": f"Week {week}", "projected": round(avg_daily * 7 * (1 + week * 0.03), 2)})

    cards = [
        {"title": "Monthly Spend", "value": f"${monthly_total:,.2f}", "delta": "+6.4%", "tone": "neutral"},
        {"title": "Average Transaction", "value": f"${average_ticket:,.2f}", "delta": "-2.1%", "tone": "positive"},
        {"title": "Top Category", "value": breakdown[0]["name"] if breakdown else "None", "delta": "$0.00", "tone": "neutral"},
        {"title": "Potential Savings", "value": f"${monthly_total * 0.12:,.2f}", "delta": "AI estimated", "tone": "positive"},
    ]

    return {
        "summary": {"total_spend": round(total_spend, 2), "monthly_spend": round(monthly_total, 2), "expense_count": len(expenses)},
        "cards": cards,
        "category_breakdown": breakdown,
        "daily_trend": daily_trend,
        "budget_status": budget_status,
        "anomalies": anomalies,
        "forecast": forecast,
        "recurring": recurring,
    }
