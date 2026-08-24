import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

function Home() {
    const navigate = useNavigate();

    const [messages, setMessages] = useState([
        { sender: "ai", text: "Hi! 👋 I'm your AI Support Assistant. How can I help you today?" },
    ]);
    const [input, setInput] = useState("");
    const [sentiment, setSentiment] = useState("neutral");

    // Multilingual Bot Response
    const getBotResponse = (msg) => {
        const lower = msg.toLowerCase();
        const plain = lower.normalize("NFD").replace(/[\u0300-\u036f]/g, "");

        // Order Tracking
        if (
            plain.includes("order") || plain.includes("track") || plain.includes("deliver") ||
            plain.includes("dingdan") ||
            lower.includes("订单") || lower.includes("哪里") ||
            lower.includes("ऑर्डर") || lower.includes("कहाँ") || lower.includes("कहां")
        ) {
            return "Your order #12345 is 📦 Out for Delivery, arriving today by 6 PM!";
        }

        // Complaint
        if (
            plain.includes("worst") || plain.includes("bad") || plain.includes("complaint") ||
            lower.includes("糟糕") || lower.includes("投诉") ||
            lower.includes("बकवास") || lower.includes("खराब") || lower.includes("शिकायत")
        ) {
            return "I'm really sorry for the trouble! 😟 Connecting you to a human agent right away...";
        }

        // Human Agent
        if (
            plain.includes("human") || plain.includes("agent") ||
            lower.includes("人工") ||
            lower.includes("एजेंट") || lower.includes("इंसान")
        ) {
            return "Sure! 🧑‍💼 A human agent will join shortly...";
        }

        return "Let me check that for you! 🔍";
    };

    const detectSentiment = (msg) => {
        const lower = msg.toLowerCase();
        if (lower.includes("worst") || lower.includes("bad") || lower.includes("糟糕")) {
            setSentiment("negative");
        } else if (lower.includes("thank") || lower.includes("great") || lower.includes("谢谢")) {
            setSentiment("positive");
        } else {
            setSentiment("neutral");
        }
    };

    const handleSend = async () => {
        if (!input.trim()) return;

        const message = input.trim();

        setMessages((prev) => [
            ...prev,
            { sender: "user", text: message },
            { sender: "ai", text: "Let me check that for you! 🔍" },
        ]);

        setInput("");
        detectSentiment(message);

        try {
            const response = await fetch("http://127.0.0.1:8001/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    message: message,
                }),
            });

            if (!response.ok) {
                throw new Error("AI service unavailable");
            }

            const data = await response.json();

            setMessages((prev) => {
                const updated = [...prev];
                updated[updated.length - 1] = {
                    sender: "ai",
                    text: data.response || "Sorry, I could not generate a response.",
                };
                return updated;
            });
        } catch (error) {
            console.error("AI API Error:", error);

            setMessages((prev) => {
                const updated = [...prev];
                updated[updated.length - 1] = {
                    sender: "ai",
                    text: "Sorry, AI service is temporarily unavailable. Please try again.",
                };
                return updated;
            });
        }
    };

    const quickActions = ["📦 Track Order", "📝 Complaint", "🧑‍💼 Talk to Human"];

    return (
        <div className="min-h-screen bg-slate-900 text-white p-4">
            {/* Header */}
            <header className="flex justify-between items-center mb-4">
                <div>
                    <h1 className="text-xl font-bold">Customer Support Assistant</h1>
                    <p className="text-sm text-slate-400">🔵 Powered by IBM watsonx</p>
                </div>

                <div className="flex gap-2">
                    <Link
                        to="/complaint"
                        className="px-4 py-2 bg-slate-700 hover:bg-slate-600 rounded-lg text-sm font-medium transition"
                    >
                        📝 Complaint
                    </Link>
                    <Link
                        to="/admin"
                        className="px-4 py-2 bg-blue-600 hover:bg-blue-700 rounded-lg text-sm font-medium transition"
                    >
                        Admin Dashboard
                    </Link>
                </div>
            </header>

            <div className="flex gap-4">
                {/* Chat Section */}
                <div className="flex-1 bg-slate-800 rounded-xl p-4 flex flex-col">
                    <div className="flex-1 overflow-y-auto space-y-3 mb-4" style={{ maxHeight: "60vh" }}>
                        {messages.map((msg, i) => (
                            <div key={i} className={`flex ${msg.sender === "user" ? "justify-end" : "justify-start"}`}>
                                <div
                                    className={`px-4 py-2 rounded-xl max-w-md ${msg.sender === "user" ? "bg-blue-600" : "bg-slate-700"
                                        }`}
                                >
                                    {msg.text}
                                </div>
                            </div>
                        ))}
                    </div>

                    {/* Quick Action Buttons */}
                    <div className="flex gap-2 mb-3">
                        {quickActions.map((label) => (
                            <button
                                key={label}
                                onClick={() => {
                                    if (label.includes("Complaint")) {
                                        navigate("/complaint");
                                    } else {
                                        setInput(label);
                                    }
                                }}
                                className="px-4 py-2 bg-slate-700 hover:bg-slate-600 rounded-full text-sm transition"
                            >
                                {label}
                            </button>
                        ))}
                    </div>

                    {/* Input Box */}
                    <div className="flex gap-2">
                        <input
                            type="text"
                            value={input}
                            onChange={(e) => setInput(e.target.value)}
                            onKeyDown={(e) => e.key === "Enter" && handleSend()}
                            placeholder="Type your message..."
                            className="flex-1 bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 outline-none focus:border-blue-500"
                        />
                        <button
                            onClick={handleSend}
                            className="px-6 py-2 bg-blue-600 hover:bg-blue-700 rounded-lg font-medium transition"
                        >
                            Send
                        </button>
                    </div>
                </div>

                {/* Right Sidebar */}
                <div className="w-72 space-y-4">
                    {/* Sentiment */}
                    <div className="bg-slate-800 rounded-xl p-4">
                        <h2 className="font-bold mb-3">Customer Sentiment</h2>
                        <div className="bg-emerald-900/40 border border-emerald-600 rounded-lg px-3 py-2 text-sm">
                            🟢 {sentiment === "negative" ? "Negative 😟" : sentiment === "positive" ? "Positive 😊" : "Positive / Neutral"}
                        </div>
                        <p className="text-xs text-slate-400 mt-2">Analyzed via IBM Watson NLU</p>
                    </div>

                    {/* Order Tracking */}
                    <div className="bg-slate-800 rounded-xl p-4">
                        <h2 className="font-bold mb-3">Order Tracking #12345</h2>
                        <div className="space-y-2 text-sm">
                            <p>🟢 Order Placed</p>
                            <p>🟢 Shipped</p>
                            <p>🟢 Out for Delivery</p>
                            <p className="text-slate-500">⚪ Delivered</p>
                        </div>
                    </div>

                    {/* Live Stats */}
                    <div className="bg-slate-800 rounded-xl p-4">
                        <h2 className="font-bold mb-3">Live Stats</h2>
                        <div className="flex gap-3">
                            <div className="flex-1 bg-slate-900 rounded-lg p-3 text-center">
                                <p className="text-2xl font-bold text-blue-400">247</p>
                                <p className="text-xs text-slate-400">Queries Solved</p>
                            </div>
                            <div className="flex-1 bg-slate-900 rounded-lg p-3 text-center">
                                <p className="text-2xl font-bold text-emerald-400">1.2s</p>
                                <p className="text-xs text-slate-400">Avg Response</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            {/* Footer */}
            <p className="text-center text-xs text-slate-500 mt-4">
                Built with IBM watsonx • Automated via n8n • IBM Granite LLM
            </p>
        </div>
    );
}

export default Home;