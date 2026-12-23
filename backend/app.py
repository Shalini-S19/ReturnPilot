from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import date

app = Flask(__name__)
CORS(app)

returns = [
    {"id": 1, "order_id": "ORD-1001", "customer_name": "Anita Rao", "customer_email": "anita@example.com",
     "product_name": "Cotton Kurti", "amount": 899, "reason": "Size issue",
     "description": "Too small", "status": "requested", "refund_status": "none", "created_at": "2026-11-28"},
    {"id": 2, "order_id": "ORD-1002", "customer_name": "Rahul Verma", "customer_email": "rahul@example.com",
     "product_name": "Bluetooth Earbuds", "amount": 1499, "reason": "Defective product",
     "description": "Left earbud not working", "status": "approved", "refund_status": "pending", "created_at": "2026-11-27"},
    {"id": 3, "order_id": "ORD-1003", "customer_name": "Meena K", "customer_email": "meena@example.com",
     "product_name": "Running Shoes", "amount": 2299, "reason": "Not as described",
     "description": "Colour is different", "status": "refunded", "refund_status": "completed", "created_at": "2026-11-25"},
]


def find(return_id):
    return next((r for r in returns if r["id"] == return_id), None)


@app.get("/")
def home():
    return jsonify({"message": "ReturnPilot API is running"})


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/api/returns")
def list_returns():
    status = request.args.get("status")
    data = [r for r in returns if r["status"] == status] if status else returns
    return jsonify(data)


@app.get("/api/returns/<int:return_id>")
def get_return(return_id):
    item = find(return_id)
    if not item:
        return jsonify({"error": "Return not found"}), 404
    return jsonify(item)


@app.post("/api/returns")
def create_return():
    body = request.get_json() or {}
    required = ["order_id", "customer_name", "customer_email", "product_name", "amount", "reason"]
    missing = [f for f in required if f not in body]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400
    item = {
        "id": max([r["id"] for r in returns], default=0) + 1,
        "order_id": body["order_id"],
        "customer_name": body["customer_name"],
        "customer_email": body["customer_email"],
        "product_name": body["product_name"],
        "amount": body["amount"],
        "reason": body["reason"],
        "description": body.get("description", ""),
        "status": "requested",
        "refund_status": "none",
        "created_at": str(date.today()),
    }
    returns.append(item)
    return jsonify(item), 201


@app.patch("/api/returns/<int:return_id>/decision")
def decide(return_id):
    item = find(return_id)
    if not item:
        return jsonify({"error": "Return not found"}), 404
    decision = (request.get_json() or {}).get("decision")
    if decision not in ("approved", "rejected"):
        return jsonify({"error": "decision must be approved or rejected"}), 400
    item["status"] = decision
    item["refund_status"] = "pending" if decision == "approved" else "none"
    return jsonify(item)


@app.get("/api/analytics/summary")
def summary():
    return jsonify({
        "total_returns": len(returns),
        "pending": sum(r["status"] == "requested" for r in returns),
        "approved": sum(r["status"] == "approved" for r in returns),
        "rejected": sum(r["status"] == "rejected" for r in returns),
        "total_refund_amount": sum(r["amount"] for r in returns if r["refund_status"] == "completed"),
    })


@app.get("/api/analytics/reasons")
def reasons():
    counts = {}
    for r in returns:
        counts[r["reason"]] = counts.get(r["reason"], 0) + 1
    return jsonify([{"reason": k, "count": v} for k, v in counts.items()])


if __name__ == "__main__":
    app.run(port=5000, debug=True)