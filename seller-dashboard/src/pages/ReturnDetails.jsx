import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import { getReturnById, decideReturn } from "../api/returnsApi";
import StatusBadge from "../components/StatusBadge";

function ReturnDetails() {
  const { id } = useParams();
  const [item, setItem] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [saving, setSaving] = useState(false);
  const [note, setNote] = useState("");
  const [confirming, setConfirming] = useState(""); // "", "approved" or "rejected"

  useEffect(() => {
    setLoading(true);
    getReturnById(id)
      .then((data) => {
        if (!data) setError("Return request not found.");
        else setItem(data);
      })
      .catch(() => setError("Could not load this return request."))
      .finally(() => setLoading(false));
  }, [id]);

  async function handleDecision(decision) {
    setSaving(true);
    setError("");
    try {
      const updated = await decideReturn(id, decision, note);
      setItem({ ...updated });
      setConfirming("");
      setNote("");
    } catch {
      setError("Could not save your decision. Please try again.");
    } finally {
      setSaving(false);
    }
  }

  if (loading) return <p>Loading...</p>;
  if (error && !item) {
    return (
      <div>
        <p className="error">{error}</p>
        <Link to="/returns">← Back to returns</Link>
      </div>
    );
  }

  return (
    <div>
      <Link to="/returns" className="back-link">← Back to returns</Link>

      <div className="page-header">
        <h1>Return {item.order_id}</h1>
        <StatusBadge status={item.status} />
      </div>

      <div className="card">
        <div className="details-grid">
          <div><span className="label">Customer</span>{item.customer_name}</div>
          <div><span className="label">Email</span>{item.customer_email}</div>
          <div><span className="label">Product</span>{item.product_name}</div>
          <div><span className="label">Amount</span>₹{item.amount}</div>
          <div><span className="label">Reason</span>{item.reason}</div>
          <div><span className="label">Requested on</span>{item.created_at}</div>
          <div>
            <span className="label">Refund status</span>
            <StatusBadge status={item.refund_status} />
          </div>
        </div>
        <div className="description">
          <span className="label">Customer's description</span>
          {item.description}
        </div>
      </div>

      {error && <p className="error">{error}</p>}

      {item.status === "requested" && (
        <div className="card">
          <h3>Your decision</h3>
          <textarea
            placeholder="Add a note (optional)"
            value={note}
            onChange={(e) => setNote(e.target.value)}
          />

          {confirming === "" ? (
            <div className="actions">
              <button className="btn btn-approve" onClick={() => setConfirming("approved")}>
                Approve
              </button>
              <button className="btn btn-reject" onClick={() => setConfirming("rejected")}>
                Reject
              </button>
            </div>
          ) : (
            <div className="confirm-box">
              <p>
                Are you sure you want to <b>{confirming === "approved" ? "approve" : "reject"}</b> this return?
              </p>
              <button
                className={`btn ${confirming === "approved" ? "btn-approve" : "btn-reject"}`}
                onClick={() => handleDecision(confirming)}
                disabled={saving}
              >
                {saving ? "Saving..." : "Yes, confirm"}
              </button>
              <button className="btn btn-cancel" onClick={() => setConfirming("")} disabled={saving}>
                Cancel
              </button>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default ReturnDetails;