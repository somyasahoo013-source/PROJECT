import type { PropsWithChildren } from "react";
import { classNames } from "../../lib/utils";

type CardProps = PropsWithChildren<{
  className?: string;
}>;

export function Card({ className, children }: CardProps) {
  return <div className={classNames("rounded-3xl border border-white/60 bg-white/80 p-5 shadow-panel backdrop-blur dark:border-slate-800 dark:bg-slate-900/85", className)}>{children}</div>;
}
