
import re
from flask import Blueprint, request, jsonify
from datetime import datetime, timezone
from bson import ObjectId

from db import db

return_bp = Blueprint("return_bp", __name__)


# POST: Create a customer return request
@return_bp.route("/api/returns", methods=["POST"])
def create_return():

    data = request.get_json(silent=True)

    # Validate JSON
    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Please provide valid JSON data"
        }), 400

    # Required fields
    required_fields = [
        "customer_name",
        "email",
        "order_id",
        "product_name",
        "reason"
    ]

    for field in required_fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            return jsonify({
                "status": "error",
                "message": f"{field} is required"
            }), 400

    # Validate email format
    email = data["email"].strip()

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return jsonify({
            "status": "error",
            "message": "Please provide a valid email address"
        }), 400

    # Validate optional description
    description = data.get("description", "")

    if not isinstance(description, str):
        return jsonify({
            "status": "error",
            "message": "Description must be a string"
        }), 400

    return_data = {
        "customer_name": data["customer_name"].strip(),
        "email": email,
        "order_id": data["order_id"].strip(),
        "product_name": data["product_name"].strip(),
        "reason": data["reason"].strip(),
        "description": description.strip(),
        "status": "Pending",
        "refund_status": "Not Initiated",
        "created_at": datetime.now(timezone.utc)
    }

    try:
        if db is None:
            raise Exception("Database is not connected")

        result = db.returns.insert_one(return_data)

        return jsonify({
            "status": "success",
            "message": "Return request submitted successfully!",
            "return_id": str(result.inserted_id)
        }), 201

    except Exception as error:
        print("Create return error:", error)

        return jsonify({
            "status": "error",
            "message": "Unable to submit return request"
        }), 500


# GET: Fetch all return requests
@return_bp.route("/api/returns", methods=["GET"])
def get_returns():

    try:
        if db is None:
            raise Exception("Database is not connected")

        returns = list(
            db.returns.find().sort("created_at", -1)
        )

        for item in returns:
            item["_id"] = str(item["_id"])

            if isinstance(item.get("created_at"), datetime):
                item["created_at"] = item["created_at"].isoformat()

        return jsonify({
            "status": "success",
            "count": len(returns),
            "returns": returns
        }), 200

    except Exception as error:
        print("Fetch returns error:", error)

        return jsonify({
            "status": "error",
            "message": "Unable to fetch return requests"
        }), 500


# GET: Fetch a particular return request
@return_bp.route("/api/returns/<return_id>", methods=["GET"])
def get_return_by_id(return_id):

    try:
        if db is None:
            raise Exception("Database is not connected")

        if not ObjectId.is_valid(return_id):
            return jsonify({
                "status": "error",
                "message": "Invalid return ID"
            }), 400

        item = db.returns.find_one({
            "_id": ObjectId(return_id)
        })

        if item is None:
            return jsonify({
                "status": "error",
                "message": "Return request not found"
            }), 404

        item["_id"] = str(item["_id"])

        if isinstance(item.get("created_at"), datetime):
            item["created_at"] = item["created_at"].isoformat()

        return jsonify({
            "status": "success",
            "return": item
        }), 200

    except Exception as error:
        print("Fetch return error:", error)

        return jsonify({
            "status": "error",
            "message": "Unable to fetch return request"
        }), 500
