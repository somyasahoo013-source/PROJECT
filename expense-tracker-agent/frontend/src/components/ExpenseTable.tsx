import type { Expense } from "../types";
import { api } from "../api/client";
import { currency } from "../lib/utils";
import { Card } from "./ui/Card";

export function ExpenseTable({ expenses }: { expenses: Expense[] }) {
  const download = async (path: string, filename: string) => {
    const response = await api.get(path, { responseType: "blob" });
    const url = window.URL.createObjectURL(new Blob([response.data]));
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = filename;
    anchor.click();
    window.URL.revokeObjectURL(url);
  };

  return (
    <Card>
      <div className="mb-4 flex items-end justify-between">
        <div>
          <h3 className="font-display text-xl">Recent Expenses</h3>
          <p className="text-sm text-slate-500">Manual, OCR, recurring, and auto-tagged transactions</p>
        </div>
        <div className="flex gap-2">
          <button className="rounded-2xl bg-slate-100 px-4 py-2 text-sm font-semibold dark:bg-slate-800" onClick={() => void download("/expenses/export/pdf", "expense-report.pdf")}>PDF</button>
          <button className="rounded-2xl bg-slate-100 px-4 py-2 text-sm font-semibold dark:bg-slate-800" onClick={() => void download("/expenses/export/excel", "expenses.xlsx")}>Excel</button>
        </div>
      </div>
      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="text-slate-500">
            <tr>
              <th className="pb-3">Merchant</th>
              <th className="pb-3">Category</th>
              <th className="pb-3">Date</th>
              <th className="pb-3">Source</th>
              <th className="pb-3 text-right">Amount</th>
            </tr>
          </thead>
          <tbody>
            {expenses.map((expense) => (
              <tr key={expense.id} className="border-t border-slate-200/70 dark:border-slate-800">
                <td className="py-3">
                  <div className="font-semibold">{expense.merchant}</div>
                  <div className="text-xs text-slate-500">{expense.note || "No notes"}</div>
                </td>
                <td className="py-3">{expense.category?.name || "Uncategorized"}</td>
                <td className="py-3">{expense.expense_date}</td>
                <td className="py-3 capitalize">{expense.source}</td>
                <td className="py-3 text-right font-semibold">{currency(expense.amount)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </Card>
  );
}
