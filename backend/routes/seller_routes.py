
from flask import Blueprint, request, jsonify
from bson import ObjectId

from db import db

seller_bp = Blueprint("seller_bp", __name__)


# ==========================================
# PUT: Approve or reject a return request
# ==========================================

@seller_bp.route("/api/returns/<return_id>/decision", methods=["PUT"])
def update_return_decision(return_id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Please provide valid JSON data"
        }), 400

    decision = data.get("decision")

    if decision not in ["Approved", "Rejected"]:
        return jsonify({
            "status": "error",
            "message": "Decision must be Approved or Rejected"
        }), 400

    if not ObjectId.is_valid(return_id):
        return jsonify({
            "status": "error",
            "message": "Invalid return ID"
        }), 400

    try:
        if db is None:
            raise Exception("Database is not connected")

        result = db.returns.update_one(
            {"_id": ObjectId(return_id)},
            {"$set": {"status": decision}}
        )

        if result.matched_count == 0:
            return jsonify({
                "status": "error",
                "message": "Return request not found"
            }), 404

        return jsonify({
            "status": "success",
            "message": f"Return request {decision.lower()} successfully"
        }), 200

    except Exception as error:
        print("Decision update error:", error)

        return jsonify({
            "status": "error",
            "message": "Unable to update return decision"
        }), 500


# ==========================================
# PUT: Update refund status
# ==========================================

@seller_bp.route("/api/returns/<return_id>/refund", methods=["PUT"])
def update_refund_status(return_id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Please provide valid JSON data"
        }), 400

    refund_status = data.get("refund_status")

    if refund_status not in ["Processing", "Completed", "Failed"]:
        return jsonify({
            "status": "error",
            "message": "Invalid refund status"
        }), 400

    if not ObjectId.is_valid(return_id):
        return jsonify({
            "status": "error",
            "message": "Invalid return ID"
        }), 400

    try:
        if db is None:
            raise Exception("Database is not connected")

        result = db.returns.update_one(
            {
                "_id": ObjectId(return_id),
                "status": "Approved"
            },
            {
                "$set": {
                    "refund_status": refund_status
                }
            }
        )

        if result.matched_count == 0:
            return jsonify({
                "status": "error",
                "message": "Return request not found or not approved"
            }), 404

        return jsonify({
            "status": "success",
            "message": "Refund status updated successfully"
        }), 200

    except Exception as error:
        print("Refund update error:", error)

        return jsonify({
            "status": "error",
            "message": "Unable to update refund status"
        }), 500


# ==========================================
# GET: Seller dashboard analytics
# ==========================================

@seller_bp.route("/api/seller/analytics", methods=["GET"])
def get_seller_analytics():

    try:
        if db is None:
            raise Exception("Database is not connected")

        total_returns = db.returns.count_documents({})

        pending_returns = db.returns.count_documents({
            "status": "Pending"
        })

        approved_returns = db.returns.count_documents({
            "status": "Approved"
        })

        rejected_returns = db.returns.count_documents({
            "status": "Rejected"
        })

        completed_refunds = db.returns.count_documents({
            "refund_status": "Completed"
        })

        processing_refunds = db.returns.count_documents({
            "refund_status": "Processing"
        })

        failed_refunds = db.returns.count_documents({
            "refund_status": "Failed"
        })

        return jsonify({
            "status": "success",
            "analytics": {
                "total_returns": total_returns,
                "pending_returns": pending_returns,
                "approved_returns": approved_returns,
                "rejected_returns": rejected_returns,
                "completed_refunds": completed_refunds,
                "processing_refunds": processing_refunds,
                "failed_refunds": failed_refunds
            }
        }), 200

    except Exception as error:
        print("Analytics error:", error)

        return jsonify({
            "status": "error",
            "message": "Unable to fetch seller analytics"
        }), 500
