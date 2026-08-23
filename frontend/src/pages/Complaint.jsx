import { useState } from "react";
import { Link } from "react-router-dom";

export default function Complaint() {
    const [form, setForm] = useState({ name: "", email: "", orderId: "", message: "" });
    const [submitted, setSubmitted] = useState(false);

    const handleChange = (e) => {
        setForm({ ...form, [e.target.name]: e.target.value });
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        setSubmitted(true);   // ✅ Success alert
        setForm({ name: "", email: "", orderId: "", message: "" });
        setTimeout(() => setSubmitted(false), 5000); // 5 sec baad gayab
    };

    return (
        <div className="min-h-screen bg-slate-900 text-white p-6">
            <div className="flex justify-between items-center mb-6 max-w-2xl mx-auto">
                <h1 className="text-2xl font-bold">📝 Complaint / Contact Form</h1>
                <Link to="/" className="px-4 py-2 bg-slate-700 hover:bg-slate-600 rounded-lg text-sm transition">
                    ← Back to Chat
                </Link>
            </div>

            <div className="max-w-2xl mx-auto bg-slate-800 rounded-xl p-6">
                {/* ✅ SUCCESS ALERT */}
                {submitted && (
                    <div className="mb-4 bg-emerald-900/50 border border-emerald-500 text-emerald-300 px-4 py-3 rounded-lg">
                        ✅ Complaint submitted successfully! Ticket ID: <b>TKT-006</b>. Team will contact you within 24 hrs.
                    </div>
                )}

                <form onSubmit={handleSubmit} className="space-y-4">
                    <div>
                        <label className="block text-sm text-slate-400 mb-1">Your Name</label>
                        <input type="text" name="name" value={form.name} onChange={handleChange} required
                            placeholder="e.g. Rahul Sharma"
                            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 outline-none focus:border-blue-500" />
                    </div>

                    <div>
                        <label className="block text-sm text-slate-400 mb-1">Email</label>
                        <input type="email" name="email" value={form.email} onChange={handleChange} required
                            placeholder="you@example.com"
                            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 outline-none focus:border-blue-500" />
                    </div>

                    <div>
                        <label className="block text-sm text-slate-400 mb-1">Order ID (optional)</label>
                        <input type="text" name="orderId" value={form.orderId} onChange={handleChange}
                            placeholder="e.g. #12345"
                            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 outline-none focus:border-blue-500" />
                    </div>

                    <div>
                        <label className="block text-sm text-slate-400 mb-1">Describe your problem</label>
                        <textarea name="message" value={form.message} onChange={handleChange} required rows="4"
                            placeholder="Apni problem yahan likho..."
                            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 outline-none focus:border-blue-500 resize-none"></textarea>
                    </div>

                    <button type="submit"
                        className="w-full py-3 bg-blue-600 hover:bg-blue-700 rounded-lg font-medium transition">
                        Submit Complaint 🚀
                    </button>
                </form>
            </div>
        </div>
    );
}