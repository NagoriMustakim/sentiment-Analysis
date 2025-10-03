"use client";
import { useState } from "react";
import axios from "axios";

export default function Home() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState<
    { text: string; sentiment: string }[]
  >([]);
  const [loading, setLoading] = useState(false);

  const API_URL = process.env.NEXT_PUBLIC_API_URL;

  const getEmoji = (sentiment: string) => {
    switch (sentiment) {
      case "Positive":
        return "😊";
      case "Neutral":
        return "😐";
      case "Negative":
        return "😞";
      default:
        return "❓";
    }
  };

  const sendMessage = async () => {
    if (!input.trim()) return;

    setLoading(true);
    try {
      const res = await axios.post(`${API_URL}/predict`, {
        text: input,
      });

      setMessages((prev) => [
        { text: input, sentiment: res.data.sentiment },
        ...prev,
      ]);
      setInput("");
    } catch (err) {
      console.error("API Error:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col items-center justify-end min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-black text-white p-6">
      {/* Messages */}
      <div className="flex-1 w-full max-w-lg overflow-y-auto mb-6 space-y-4">
        {messages.map((msg, idx) => (
          <div
            key={idx}
            className="flex items-center space-x-3 bg-white/10 backdrop-blur-md rounded-xl p-4 shadow-lg"
          >
            <span className="text-2xl">{getEmoji(msg.sentiment)}</span>
            <div>
              <p className="text-sm text-gray-300">{msg.text}</p>
              <p className="text-xs text-gray-400">
                Predicted: {msg.sentiment}
              </p>
            </div>
          </div>
        ))}
      </div>

      {/* Input Area */}
      <div className="w-full max-w-lg flex items-center bg-white/10 backdrop-blur-lg border border-white/20 rounded-2xl shadow-lg p-3">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type your review here..."
          className="flex-1 bg-transparent outline-none text-white placeholder-gray-400 px-2"
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
        />
        <button
          onClick={sendMessage}
          disabled={loading}
          className="ml-2 px-4 py-2 rounded-xl bg-blue-500 hover:bg-blue-600 disabled:opacity-50 text-white font-semibold transition-all"
        >
          {loading ? "..." : "Send"}
        </button>
      </div>
    </div>
  );
}
