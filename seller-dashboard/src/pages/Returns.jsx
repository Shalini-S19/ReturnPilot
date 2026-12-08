import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { getReturns } from "../api/returnsApi";
import StatusBadge from "../components/StatusBadge";

function Returns() {
  const [returns, setReturns] = useState([]);
  const [status, setStatus] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    setLoading(true);
    setError("");
    getReturns(status)
      .then((data) => setReturns(data))
      .catch(() => setError("Could not load return requests."))
      .finally(() => setLoading(false));
  }, [status]);

  return (
    <div>
      <div className="page-header">
        <h1>Return Requests</h1>
        <select value={status} onChange={(e) => setStatus(e.target.value)}>
          <option value="">All statuses</option>
          <option value="requested">Requested</option>
          <option value="approved">Approved</option>
          <option value="rejected">Rejected</option>
          <option value="refunded">Refunded</option>
        </select>
      </div>

      {loading && <p>Loading...</p>}
      {error && <p className="error">{error}</p>}
      {!loading && !error && returns.length === 0 && (
        <p>No return requests found.</p>
      )}

      {!loading && !error && returns.length > 0 && (
        <table className="table">
          <thead>
            <tr>
              <th>Order ID</th>
              <th>Customer</th>
              <th>Product</th>
              <th>Reason</th>
              <th>Amount</th>
              <th>Status</th>
              <th>Date</th>
            </tr>
          </thead>
          <tbody>
            {returns.map((r) => (
              <tr key={r.id} onClick={() => navigate(`/returns/${r.id}`)}>
                <td>{r.order_id}</td>
                <td>{r.customer_name}</td>
                <td>{r.product_name}</td>
                <td>{r.reason}</td>
                <td>₹{r.amount}</td>
                <td><StatusBadge status={r.status} /></td>
                <td>{r.created_at}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default Returns;