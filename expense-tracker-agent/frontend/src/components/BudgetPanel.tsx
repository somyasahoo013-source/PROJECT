import type { Budget } from "../types";
import { currency, classNames } from "../lib/utils";
import { Card } from "./ui/Card";

export function BudgetPanel({ budgets }: { budgets: Budget[] }) {
  return (
    <Card>
      <div className="mb-4">
        <h3 className="font-display text-xl">Budgets & Alerts</h3>
        <p className="text-sm text-slate-500">Threshold warnings, pacing, and AI-guided spending control</p>
      </div>
      <div className="space-y-4">
        {budgets.map((budget) => (
          <div key={budget.id}>
            <div className="mb-2 flex items-center justify-between text-sm">
              <span className="font-semibold">{budget.name}</span>
              <span>{currency(budget.spent)} / {currency(budget.amount_limit)}</span>
            </div>
            <div className="h-3 rounded-full bg-slate-200 dark:bg-slate-800">
              <div className={classNames("h-3 rounded-full", budget.usage_percent >= 100 ? "bg-red-500" : budget.usage_percent >= budget.alert_threshold ? "bg-amber-500" : "bg-emerald-500")} style={{ width: `${Math.min(budget.usage_percent, 100)}%` }} />
            </div>
          </div>
        ))}
      </div>
    </Card>
  );
}
