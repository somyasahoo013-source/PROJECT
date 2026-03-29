# Expense Tracker Agent

Expense Tracker Agent is a production-style full-stack SaaS starter for AI-powered personal finance management. It combines a React + Tailwind dashboard with a FastAPI backend, PostgreSQL schema, OCR receipt parsing, AI categorization, budgeting, exports, and a finance chat assistant.

## Stack

- Frontend: React, TypeScript, Tailwind CSS, Recharts, Axios
- Backend: FastAPI, SQLAlchemy, JWT auth, OpenAI integration hooks
- Database: PostgreSQL
- AI: OCR via Tesseract/PDFPlumber, categorization heuristics, LLM insights

## Features

- Manual expense entry
- Receipt image/PDF parsing
- AI-assisted categorization
- User correction memory for categorization improvements
- Dashboard with trend, category, anomaly, recurring, and forecast views
- Budget tracking and threshold alerts
- Chat-based finance copilot
- Export to PDF and Excel
- Dark mode
- Voice note capture in supported browsers

## Structure

```text
expense-tracker-agent/
  backend/
  frontend/
  docs/
  docker-compose.yml
```

## Step-by-step implementation

### Backend

1. `backend/app/models/entities.py`
   Defines users, categories, expenses, budgets, and chat history.
2. `backend/app/api/routes`
   Exposes auth, expense CRUD, OCR parsing, dashboard, budget, export, and chat APIs.
3. `backend/app/services`
   Encapsulates categorization, OCR parsing, insights generation, exporting, and AI chat logic.
4. `backend/sql/schema.sql`
   Creates the PostgreSQL schema.
5. `backend/sql/seed.sql`
   Loads sample SaaS-ready data for testing.

### Frontend

1. `frontend/src/App.tsx`
   Coordinates the dashboard shell and main data loading.
2. `frontend/src/components/AddExpenseModal.tsx`
   Handles manual entry, receipt upload, and voice input.
3. `frontend/src/components/AssistantPanel.tsx`
   Provides the finance chat interface.
4. `frontend/src/pages/DashboardPage.tsx`
   Renders KPI cards, charts, anomaly alerts, recurring detection, and forecasting.
5. `frontend/src/components/ExpenseTable.tsx`
   Shows transaction history and export actions.

## Setup

### Quick start

1. From the project root: `cd PROJECT/expense-tracker-agent`
2. Run `docker compose up`
3. Open `http://localhost:5173`
4. Open API docs at `http://localhost:8000/docs`
5. Create an account in the UI, then start tracking expenses

### Manual start

Backend:

```bash
cd backend
cp .env.example .env
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

## Suggested improvements

- Add Alembic migrations and repository/service layers
- Move OCR and AI workflows to async background jobs
- Add bank feed sync integrations
- Persist categorization corrections as training signals per user
- Add row-level security and multi-tenant org support
- Introduce webhook notifications for budgets and bill reminders

## Future scaling ideas

- Split analytics and assistant features into dedicated services
- Use event streaming for ingestion and audit logs
- Add feature flags for premium AI automation
- Support household and team shared workspaces
