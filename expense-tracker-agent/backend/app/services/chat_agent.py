from collections import defaultdict

from openai import OpenAI

from app.core.config import settings


def summarize_finances(expenses: list) -> dict:
    category_totals = defaultdict(float)
    for expense in expenses:
        category_totals[expense.category.name if expense.category else "Uncategorized"] += float(expense.amount)
    return {"total": round(sum(category_totals.values()), 2), "categories": {key: round(value, 2) for key, value in category_totals.items()}}


def answer_finance_question(message: str, expenses: list) -> dict:
    context = summarize_finances(expenses)
    suggestions = [
        "Show my highest spending categories",
        "What subscriptions look recurring?",
        "How can I cut next month's budget by 10%?",
    ]

    if not settings.openai_api_key:
        answer = (
            f"You've spent ${context['total']:.2f} in the tracked period. "
            f"Top categories: {', '.join(f'{name} (${amount:.2f})' for name, amount in list(context['categories'].items())[:3]) or 'none yet'}. "
            "To save money, start with repeat merchants and your largest category."
        )
        return {"answer": answer, "suggestions": suggestions, "context": context}

    client = OpenAI(api_key=settings.openai_api_key)
    system_prompt = "You are an expense coach. Give concise answers, mention savings opportunities, and stay grounded in the provided JSON summary."
    response = client.responses.create(
        model=settings.openai_model,
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Question: {message}\nFinancial summary: {context}"},
        ],
    )
    return {"answer": response.output_text, "suggestions": suggestions, "context": context}
