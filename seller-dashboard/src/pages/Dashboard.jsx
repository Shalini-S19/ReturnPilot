import { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import { getSummary, getReasonStats, getReturns } from "../api/returnsApi";

function Dashboard() {
  const [summary, setSummary] = useState(null);
  const [reasons, setReasons] = useState([]);
  const [trend, setTrend] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([getSummary(), getReasonStats(), getReturns()])
      .then(([summaryData, reasonData, returnsData]) => {
        setSummary(summaryData);
        setReasons(reasonData);

        // count returns per date for the line chart
        const counts = {};
        returnsData.forEach((r) => {
          counts[r.created_at] = (counts[r.created_at] || 0) + 1;
        });
        const trendData = Object.entries(counts)
          .map(([date, count]) => ({ date, count }))
          .sort((a, b) => a.date.localeCompare(b.date));
        setTrend(trendData);
      })
      .catch(() => setError("Could not load dashboard data."))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <p>Loading...</p>;
  if (error) return <p className="error">{error}</p>;

  return (
    <div>
      <h1>Dashboard</h1>

      <div className="stat-cards">
        <div className="stat-card">
          <span className="label">Total returns</span>
          <span className="stat-number">{summary.total_returns}</span>
        </div>
        <div className="stat-card">
          <span className="label">Pending</span>
          <span className="stat-number">{summary.pending}</span>
        </div>
        <div className="stat-card">
          <span className="label">Approved</span>
          <span className="stat-number">{summary.approved}</span>
        </div>
        <div className="stat-card">
          <span className="label">Rejected</span>
          <span className="stat-number">{summary.rejected}</span>
        </div>
        <div className="stat-card">
          <span className="label">Refunded amount</span>
          <span className="stat-number">₹{summary.total_refund_amount}</span>
        </div>
      </div>

      <div className="charts-grid">
        <div className="card">
          <h3>Returns by reason</h3>
          <div className="chart-box">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={reasons}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="reason" tick={{ fontSize: 12 }} />
                <YAxis allowDecimals={false} />
                <Tooltip />
                <Bar dataKey="count" fill="#4f7cff" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card">
          <h3>Returns over time</h3>
          <div className="chart-box">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={trend}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" tick={{ fontSize: 12 }} />
                <YAxis allowDecimals={false} />
                <Tooltip />
                <Line type="monotone" dataKey="count" stroke="#1a7f45" strokeWidth={2} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;