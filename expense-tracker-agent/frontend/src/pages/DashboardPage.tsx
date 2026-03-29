import { Card } from "../components/ui/Card";
import { CategoryPieChart } from "../components/charts/CategoryPieChart";
import { SpendLineChart } from "../components/charts/SpendLineChart";
import type { DashboardPayload } from "../types";

export function DashboardPage({ dashboard }: { dashboard: DashboardPayload | null }) {
  if (!dashboard) return null;

  return (
    <div className="space-y-6">
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {dashboard.cards.map((card) => (
          <Card key={card.title}>
            <p className="text-sm text-slate-500">{card.title}</p>
            <p className="mt-3 text-3xl font-semibold">{card.value}</p>
            <p className="mt-1 text-sm text-slate-500">{card.delta}</p>
          </Card>
        ))}
      </section>
      <section className="grid gap-6 xl:grid-cols-[1.5fr,1fr]">
        <Card>
          <div className="mb-4">
            <h3 className="font-display text-xl">Daily Spend Trend</h3>
            <p className="text-sm text-slate-500">Last 14 days with rolling AI forecasting inputs</p>
          </div>
          <SpendLineChart data={dashboard.daily_trend} />
        </Card>
        <Card>
          <div className="mb-4">
            <h3 className="font-display text-xl">Category Mix</h3>
            <p className="text-sm text-slate-500">Where your money is flowing right now</p>
          </div>
          <CategoryPieChart data={dashboard.category_breakdown} />
        </Card>
      </section>
      <section className="grid gap-6 lg:grid-cols-3">
        <Card>
          <h3 className="mb-4 font-display text-xl">Unusual Spending</h3>
          <div className="space-y-3">
            {dashboard.anomalies.map((item) => (
              <div key={`${item.merchant}-${item.date}`} className="rounded-2xl bg-slate-100 p-3 dark:bg-slate-800">
                <div className="font-semibold">{item.merchant}</div>
                <div className="text-sm text-slate-500">{item.date} · ${item.amount.toFixed(2)}</div>
              </div>
            ))}
          </div>
        </Card>
        <Card>
          <h3 className="mb-4 font-display text-xl">Recurring Detections</h3>
          <div className="space-y-3">
            {dashboard.recurring.map((item) => (
              <div key={item.merchant} className="rounded-2xl bg-slate-100 p-3 dark:bg-slate-800">
                <div className="font-semibold">{item.merchant}</div>
                <div className="text-sm text-slate-500">{item.pattern} · ${item.amount.toFixed(2)}</div>
              </div>
            ))}
          </div>
        </Card>
        <Card>
          <h3 className="mb-4 font-display text-xl">Projected Spend</h3>
          <div className="space-y-3">
            {dashboard.forecast.map((item) => (
              <div key={item.label} className="flex items-center justify-between rounded-2xl bg-slate-100 p-3 dark:bg-slate-800">
                <span>{item.label}</span>
                <span className="font-semibold">${item.projected.toFixed(2)}</span>
              </div>
            ))}
          </div>
        </Card>
      </section>
    </div>
  );
}
