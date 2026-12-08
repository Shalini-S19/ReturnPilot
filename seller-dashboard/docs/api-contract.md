# ReturnPilot API Contract

Base URL: http://localhost:5000
All responses are JSON. Field names use snake_case.

## Status values
- status: requested, approved, rejected, refunded
- refund_status: none, pending, processed, completed

## Endpoints
| Method | URL | What it does |
|---|---|---|
| GET | /api/returns?status= | List returns (status is optional) |
| GET | /api/returns/<id> | One return's details |
| POST | /api/returns | Customer creates a return request |
| PATCH | /api/returns/<id>/decision | Seller approves or rejects |
| GET | /api/analytics/summary | Numbers for dashboard cards |
| GET | /api/analytics/reasons | Count of returns per reason |

## Return object
```json
{
  "id": 1,
  "order_id": "ORD-1001",
  "customer_name": "Anita Rao",
  "customer_email": "anita@example.com",
  "product_name": "Cotton Kurti",
  "amount": 899,
  "reason": "Size issue",
  "description": "Too small",
  "status": "requested",
  "refund_status": "none",
  "created_at": "2026-11-28"
}
```

## PATCH /api/returns/<id>/decision
Request: `{ "decision": "approved", "note": "optional" }`
Response: the updated return object.

## GET /api/analytics/summary
`{ "total_returns": 6, "pending": 2, "approved": 2, "rejected": 1, "total_refund_amount": 2299 }`

## GET /api/analytics/reasons
`[ { "reason": "Size issue", "count": 2 }, { "reason": "Defective product", "count": 2 } ]`

## Errors
`{ "error": "Return not found" }` with the correct HTTP status code (404, 400, 500).