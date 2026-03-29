import type { ButtonHTMLAttributes, PropsWithChildren } from "react";
import { classNames } from "../../lib/utils";

type ButtonProps = PropsWithChildren<ButtonHTMLAttributes<HTMLButtonElement> & { variant?: "primary" | "secondary" }>;

export function Button({ className, variant = "primary", children, ...props }: ButtonProps) {
  return (
    <button
      className={classNames(
        "rounded-2xl px-4 py-2 text-sm font-semibold transition",
        variant === "primary" ? "bg-amber-500 text-white hover:bg-amber-600" : "bg-slate-100 text-slate-700 hover:bg-slate-200 dark:bg-slate-800 dark:text-slate-100 dark:hover:bg-slate-700",
        className
      )}
      {...props}
    >
      {children}
    </button>
  );
}
