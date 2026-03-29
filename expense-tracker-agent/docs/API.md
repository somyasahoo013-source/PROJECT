# API Endpoints

Base URL: `http://localhost:8000/api/v1`

## Auth

- `POST /auth/signup`
- `POST /auth/login`

## Expenses

- `GET /expenses`
- `POST /expenses`
- `PATCH /expenses/{expense_id}`
- `DELETE /expenses/{expense_id}`
- `POST /expenses/{expense_id}/correct-category?category_id=<uuid>`
- `POST /expenses/parse-receipt`
- `GET /expenses/export/pdf`
- `GET /expenses/export/excel`

## Budgets

- `GET /budgets`
- `POST /budgets`

## Categories

- `GET /categories`
- `POST /categories`

## Insights

- `GET /insights/dashboard`

## Chat

- `POST /chat`

## Example payloads

### Create expense

```json
{
  "merchant": "Blue Tokai",
  "amount": 12.5,
  "expense_date": "2026-03-29",
  "note": "Coffee and croissant",
  "payment_method": "card",
  "tags": ["breakfast", "client"]
}
```

### Ask AI assistant

```json
{
  "message": "Where can I save money this month?"
}
```
