
from flask import Flask, jsonify
from flask_cors import CORS

from db import test_connection

app = Flask(__name__)

# Allow frontend applications to communicate with backend
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to ReturnPilot Backend!",
        "status": "running"
    }), 200


@app.route("/api/health", methods=["GET"])
def health():
    result = test_connection()

    if result is True:
        return jsonify({
            "status": "success",
            "message": "Flask and MongoDB connected successfully!"
        }), 200

    return jsonify({
        "status": "error",
        "message": result
    }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
