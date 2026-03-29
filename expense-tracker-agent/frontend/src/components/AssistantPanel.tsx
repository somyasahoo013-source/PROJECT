import { useState } from "react";
import { Sparkles } from "lucide-react";

import { askAssistant } from "../api/queries";
import { Button } from "./ui/Button";
import { Card } from "./ui/Card";

export function AssistantPanel() {
  const [messages, setMessages] = useState<{ role: string; text: string }[]>([
    { role: "assistant", text: "Ask me about your spending, budgets, or savings opportunities." }
  ]);
  const [prompt, setPrompt] = useState("");
  const [loading, setLoading] = useState(false);

  const send = async () => {
    if (!prompt.trim()) return;
    const question = prompt;
    setPrompt("");
    setMessages((current) => [...current, { role: "user", text: question }]);
    setLoading(true);
    try {
      const response = await askAssistant(question);
      setMessages((current) => [...current, { role: "assistant", text: response.answer }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card className="flex h-full flex-col">
      <div className="mb-4 flex items-center gap-2">
        <div className="rounded-2xl bg-ocean p-2 text-white">
          <Sparkles size={18} />
        </div>
        <div>
          <h3 className="font-display text-xl">AI Finance Copilot</h3>
          <p className="text-sm text-slate-500">Context-aware insights, savings ideas, and semantic Q&A</p>
        </div>
      </div>
      <div className="mb-4 flex-1 space-y-3 overflow-auto">
        {messages.map((message, index) => (
          <div key={`${message.role}-${index}`} className={message.role === "assistant" ? "rounded-2xl bg-slate-100 p-3 dark:bg-slate-800" : "rounded-2xl bg-amber-500 p-3 text-white"}>
            {message.text}
          </div>
        ))}
      </div>
      <div className="flex gap-3">
        <input className="flex-1 rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" placeholder='Try "How much did I spend this week?"' value={prompt} onChange={(event) => setPrompt(event.target.value)} onKeyDown={(event) => event.key === "Enter" && send()} />
        <Button onClick={send} disabled={loading}>{loading ? "Thinking..." : "Ask"}</Button>
      </div>
    </Card>
  );
}
