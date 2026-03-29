export type Category = {
  id: string;
  name: string;
  color: string;
};

export type Expense = {
  id: string;
  merchant: string;
  amount: number;
  expense_date: string;
  note?: string | null;
  payment_method?: string | null;
  source: string;
  tags: string[];
  category?: Category | null;
};

export type Budget = {
  id: string;
  name: string;
  amount_limit: number;
  period: string;
  alert_threshold: number;
  spent: number;
  usage_percent: number;
};

export type DashboardPayload = {
  summary: {
    total_spend: number;
    monthly_spend: number;
    expense_count: number;
  };
  cards: { title: string; value: string; delta: string; tone: string }[];
  category_breakdown: { name: string; value: number }[];
  daily_trend: { date: string; amount: number }[];
  budget_status: { name: string; limit: number; spent: number; usage_percent: number; status: string }[];
  anomalies: { merchant: string; amount: number; date: string }[];
  forecast: { label: string; projected: number }[];
  recurring: { merchant: string; amount: number; pattern: string }[];
};
