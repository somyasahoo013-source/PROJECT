import type { PropsWithChildren } from "react";
import { Moon, Sun, WalletCards } from "lucide-react";

import { Button } from "../ui/Button";

type AppShellProps = PropsWithChildren<{
  onQuickAdd: () => void;
  isDark: boolean;
  onToggleTheme: () => void;
}>;

export function AppShell({ children, onQuickAdd, isDark, onToggleTheme }: AppShellProps) {
  return (
    <div className="min-h-screen">
      <header className="sticky top-0 z-10 border-b border-white/40 bg-white/70 backdrop-blur dark:border-slate-800 dark:bg-slate-950/70">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4 sm:px-6 lg:px-8">
          <div className="flex items-center gap-3">
            <div className="rounded-2xl bg-amber-500 p-3 text-white">
              <WalletCards size={20} />
            </div>
            <div>
              <h1 className="font-display text-2xl">Expense Tracker Agent</h1>
              <p className="text-sm text-slate-500 dark:text-slate-400">AI-native expense intelligence for everyday money decisions</p>
            </div>
          </div>
          <div className="flex items-center gap-3">
            <Button variant="secondary" onClick={onToggleTheme}>{isDark ? <Sun size={16} /> : <Moon size={16} />}</Button>
            <Button onClick={onQuickAdd}>Add Expense</Button>
          </div>
        </div>
      </header>
      <main className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">{children}</main>
    </div>
  );
}
