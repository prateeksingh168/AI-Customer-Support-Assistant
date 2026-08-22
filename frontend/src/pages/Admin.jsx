import { Link } from "react-router-dom";

export default function Admin() {
    // Dummy Stats
    const stats = [
        { label: "Total Queries", value: "1,247", color: "text-blue-400" },
        { label: "Resolved", value: "1,089", color: "text-emerald-400" },
        { label: "Open Tickets", value: "34", color: "text-amber-400" },
        { label: "Avg Response", value: "1.2s", color: "text-purple-400" },
    ];

    // Dummy Chart Data
    const chartData = [
        { day: "Mon", value: 60 },
        { day: "Tue", value: 85 },
        { day: "Wed", value: 45 },
        { day: "Thu", value: 95 },
        { day: "Fri", value: 70 },
        { day: "Sat", value: 40 },
        { day: "Sun", value: 55 },
    ];

    // Dummy Tickets
    const tickets = [
        { id: "TKT-001", user: "Rahul Sharma", issue: "Order not delivered", status: "Open" },
        { id: "TKT-002", user: "Priya Patel", issue: "Refund not received", status: "In Progress" },
        { id: "TKT-003", user: "Li Wei", issue: "Wrong item shipped", status: "Open" },
        { id: "TKT-004", user: "Amit Kumar", issue: "Payment deducted twice", status: "Resolved" },
        { id: "TKT-005", user: "Sara Khan", issue: "App crashing on login", status: "Resolved" },
    ];

    const statusColor = (status) =>
        status === "Open" ? "bg-amber-900/50 text-amber-400"
            : status === "In Progress" ? "bg-blue-900/50 text-blue-400"
                : "bg-emerald-900/50 text-emerald-400";

    return (
        <div className="min-h-screen bg-slate-900 text-white p-6">
            {/* Header */}
            <div className="flex justify-between items-center mb-6">
                <h1 className="text-2xl font-bold">📊 Admin Dashboard</h1>
                <Link
                    to="/"
                    className="px-4 py-2 bg-slate-700 hover:bg-slate-600 rounded-lg text-sm transition"
                >
                    ← Back to Chat
                </Link>
            </div>

            {/* Stats Cards */}
            <div className="grid grid-cols-4 gap-4 mb-6">
                {stats.map((stat, index) => (
                    <div key={index} className="bg-slate-800 rounded-xl p-4">
                        <p className={`text-3xl font-bold ${stat.color}`}>{stat.value}</p>
                        <p className="text-sm text-slate-400 mt-1">{stat.label}</p>
                    </div>
                ))}
            </div>

            <div className="flex gap-4">
                {/* Weekly Chart */}
                <div className="flex-1 bg-slate-800 rounded-xl p-4">
                    <h2 className="font-bold mb-4">Weekly Queries</h2>
                    <div className="flex items-end gap-3 h-48">
                        {chartData.map((item, index) => (
                            <div key={index} className="flex-1 flex flex-col items-center gap-2">
                                <div
                                    className="w-full bg-blue-500 rounded-t-lg hover:bg-blue-400 transition"
                                    style={{ height: `${item.value}%` }}
                                ></div>
                                <span className="text-xs text-slate-400">{item.day}</span>
                            </div>
                        ))}
                    </div>
                </div>

                {/* Tickets Table */}
                <div className="flex-1 bg-slate-800 rounded-xl p-4">
                    <h2 className="font-bold mb-4">Support Tickets</h2>
                    <table className="w-full text-sm">
                        <thead>
                            <tr className="text-slate-400 text-left border-b border-slate-700">
                                <th className="pb-2">ID</th>
                                <th className="pb-2">User</th>
                                <th className="pb-2">Issue</th>
                                <th className="pb-2">Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            {tickets.map((ticket, index) => (
                                <tr key={index} className="border-b border-slate-700/50">
                                    <td className="py-2">{ticket.id}</td>
                                    <td className="py-2">{ticket.user}</td>
                                    <td className="py-2">{ticket.issue}</td>
                                    <td className="py-2">
                                        <span className={`px-2 py-1 rounded-full text-xs ${statusColor(ticket.status)}`}>
                                            {ticket.status}
                                        </span>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    );
}