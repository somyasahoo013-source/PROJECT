import { useEffect, useState } from "react";

import { fetchBudgets, fetchDashboard, fetchExpenses } from "./api/queries";
import { AddExpenseModal } from "./components/AddExpenseModal";
import { AssistantPanel } from "./components/AssistantPanel";
import { AuthScreen } from "./components/AuthScreen";
import { BudgetPanel } from "./components/BudgetPanel";
import { ExpenseTable } from "./components/ExpenseTable";
import { AppShell } from "./components/layout/AppShell";
import { Card } from "./components/ui/Card";
import { useDarkMode } from "./hooks/useDarkMode";
import { DashboardPage } from "./pages/DashboardPage";
import type { Budget, DashboardPayload, Expense } from "./types";

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(Boolean(localStorage.getItem("expense-tracker-token")));
  const [dashboard, setDashboard] = useState<DashboardPayload | null>(null);
  const [expenses, setExpenses] = useState<Expense[]>([]);
  const [budgets, setBudgets] = useState<Budget[]>([]);
  const [openModal, setOpenModal] = useState(false);
  const { isDark, toggleDarkMode } = useDarkMode();

  const load = async () => {
    const [dashboardData, expenseData, budgetData] = await Promise.all([fetchDashboard(), fetchExpenses(), fetchBudgets()]);
    setDashboard(dashboardData);
    setExpenses(expenseData);
    setBudgets(budgetData);
  };

  useEffect(() => {
    if (isAuthenticated) {
      void load();
    }
  }, [isAuthenticated]);

  if (!isAuthenticated) {
    return <AuthScreen onAuthenticated={() => setIsAuthenticated(true)} />;
  }

  return (
    <AppShell onQuickAdd={() => setOpenModal(true)} isDark={isDark} onToggleTheme={toggleDarkMode}>
      <section className="mb-6 grid gap-6 xl:grid-cols-[1.7fr,1fr]">
        <Card className="overflow-hidden bg-gradient-to-br from-amber-500 via-orange-500 to-rose-500 text-white">
          <p className="text-sm uppercase tracking-[0.25em] text-white/70">Financial command center</p>
          <h2 className="mt-4 max-w-2xl font-display text-4xl leading-tight">Track every rupee and dollar with an AI agent that reads receipts, predicts spend, and coaches better habits.</h2>
          <p className="mt-4 max-w-2xl text-white/80">Built for fast capture, smart categorization, budget awareness, and conversational insights that feel like a personal finance analyst.</p>
        </Card>
        <AssistantPanel />
      </section>

      <DashboardPage dashboard={dashboard} />

      <section className="mt-6 grid gap-6 xl:grid-cols-[1.5fr,1fr]">
        <ExpenseTable expenses={expenses} />
        <BudgetPanel budgets={budgets} />
      </section>

      <AddExpenseModal
        open={openModal}
        onClose={() => setOpenModal(false)}
        onCreated={() => {
          void load();
        }}
      />
    </AppShell>
  );
}

export default App;
