
from flask import Flask, jsonify
from flask_cors import CORS

from db import test_connection
from routes.return_routes import return_bp
from routes.seller_routes import seller_bp

app = Flask(__name__)

# Enable frontend access
CORS(app)

# Register customer return routes
app.register_blueprint(return_bp)

# Register seller routes
app.register_blueprint(seller_bp)


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to ReturnPilot Backend!",
        "status": "running"
    }), 200


# MongoDB health check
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
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
