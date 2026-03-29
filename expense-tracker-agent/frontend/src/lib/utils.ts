export const currency = (value: number) =>
  new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(value);

export const classNames = (...parts: Array<string | false | null | undefined>) => parts.filter(Boolean).join(" ");
