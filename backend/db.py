
import os
from pathlib import Path

from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv(Path(__file__).with_name(".env"))

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "returnpilot")

client = None
db = None

# Initialize MongoDB
if MONGO_URI:
    client = MongoClient(
        MONGO_URI,
        serverSelectionTimeoutMS=5000
    )
    db = client[DB_NAME]


def test_connection():
    if client is None:
        return "MONGO_URI is missing. Check backend/.env"

    try:
        client.admin.command("ping")
        print("MongoDB connected successfully!")
        return True

    except Exception as error:
        print("MongoDB connection failed:", error)
        return str(error)
