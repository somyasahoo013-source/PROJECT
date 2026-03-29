import { useState } from "react";
import { Mic, Upload } from "lucide-react";

import { createExpense, uploadReceipt } from "../api/queries";
import { Button } from "./ui/Button";
import { Card } from "./ui/Card";

type AddExpenseModalProps = {
  open: boolean;
  onClose: () => void;
  onCreated: () => void;
};

export function AddExpenseModal({ open, onClose, onCreated }: AddExpenseModalProps) {
  const [form, setForm] = useState({
    merchant: "",
    amount: "",
    expense_date: new Date().toISOString().slice(0, 10),
    note: "",
    payment_method: "card",
    tags: ""
  });
  const [parsing, setParsing] = useState(false);

  if (!open) return null;

  const handleReceipt = async (file?: File) => {
    if (!file) return;
    setParsing(true);
    try {
      const parsed = await uploadReceipt(file);
      setForm((current) => ({
        ...current,
        merchant: parsed.merchant,
        amount: String(parsed.amount || ""),
        expense_date: parsed.expense_date,
        note: parsed.raw_text.slice(0, 140)
      }));
    } finally {
      setParsing(false);
    }
  };

  const handleVoiceInput = async () => {
    const SpeechRecognitionCtor = (window as Window & { SpeechRecognition?: any; webkitSpeechRecognition?: any }).SpeechRecognition ?? (window as Window & { webkitSpeechRecognition?: any }).webkitSpeechRecognition;
    if (!SpeechRecognitionCtor) return;
    const recognition = new SpeechRecognitionCtor();
    recognition.onresult = (event) => {
      setForm((current) => ({ ...current, note: event.results[0][0].transcript }));
    };
    recognition.start();
  };

  const submit = async () => {
    await createExpense({
      merchant: form.merchant,
      amount: Number(form.amount),
      expense_date: form.expense_date,
      note: form.note,
      payment_method: form.payment_method,
      tags: form.tags.split(",").map((tag) => tag.trim()).filter(Boolean)
    });
    onCreated();
    onClose();
  };

  return (
    <div className="fixed inset-0 z-20 grid place-items-center bg-slate-950/40 p-4 backdrop-blur-sm">
      <Card className="w-full max-w-2xl">
        <div className="mb-5 flex items-center justify-between">
          <div>
            <h2 className="font-display text-2xl">Add Expense</h2>
            <p className="text-sm text-slate-500">Manual entry, voice note, or receipt OCR</p>
          </div>
          <Button variant="secondary" onClick={onClose}>Close</Button>
        </div>
        <div className="grid gap-4 md:grid-cols-2">
          <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" placeholder="Merchant" value={form.merchant} onChange={(event) => setForm({ ...form, merchant: event.target.value })} />
          <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" type="number" placeholder="Amount" value={form.amount} onChange={(event) => setForm({ ...form, amount: event.target.value })} />
          <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" type="date" value={form.expense_date} onChange={(event) => setForm({ ...form, expense_date: event.target.value })} />
          <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" placeholder="Payment method" value={form.payment_method} onChange={(event) => setForm({ ...form, payment_method: event.target.value })} />
          <textarea className="min-h-28 rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900 md:col-span-2" placeholder="Notes or receipt details" value={form.note} onChange={(event) => setForm({ ...form, note: event.target.value })} />
          <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900 md:col-span-2" placeholder="Tags separated by commas" value={form.tags} onChange={(event) => setForm({ ...form, tags: event.target.value })} />
        </div>
        <div className="mt-5 flex flex-wrap gap-3">
          <label className="inline-flex cursor-pointer items-center gap-2 rounded-2xl bg-slate-100 px-4 py-2 text-sm font-medium dark:bg-slate-800">
            <Upload size={16} />
            {parsing ? "Parsing..." : "Upload Receipt"}
            <input className="hidden" type="file" accept="image/*,.pdf" onChange={(event) => handleReceipt(event.target.files?.[0])} />
          </label>
          <Button variant="secondary" onClick={handleVoiceInput}><Mic size={16} className="mr-2 inline" />Voice Note</Button>
          <Button onClick={submit}>Save Expense</Button>
        </div>
      </Card>
    </div>
  );
}
