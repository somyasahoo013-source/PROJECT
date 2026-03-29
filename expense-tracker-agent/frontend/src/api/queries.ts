import { api } from "./client";
import type { Budget, DashboardPayload, Expense } from "../types";

export const login = async (payload: { email: string; password: string }) => (await api.post("/auth/login", payload)).data;
export const signup = async (payload: { full_name: string; email: string; password: string; currency: string }) => (await api.post("/auth/signup", payload)).data;
export const fetchDashboard = async () => (await api.get<DashboardPayload>("/insights/dashboard")).data;
export const fetchExpenses = async () => (await api.get<Expense[]>("/expenses")).data;
export const fetchBudgets = async () => (await api.get<Budget[]>("/budgets")).data;
export const createExpense = async (payload: Record<string, unknown>) => (await api.post<Expense>("/expenses", payload)).data;
export const createBudget = async (payload: Record<string, unknown>) => (await api.post<Budget>("/budgets", payload)).data;
export const askAssistant = async (message: string) => (await api.post("/chat", { message })).data;

export const uploadReceipt = async (file: File) => {
  const formData = new FormData();
  formData.append("file", file);
  return (await api.post("/expenses/parse-receipt", formData, { headers: { "Content-Type": "multipart/form-data" } })).data;
};
