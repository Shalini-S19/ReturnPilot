
import os
from pathlib import Path

from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables from backend/.env
load_dotenv(Path(__file__).with_name(".env"))

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "returnpilot")

client = None
db = None


def test_connection():
    global client, db

    try:
        if not MONGO_URI:
            return "MONGO_URI is missing. Check your backend/.env file."

        client = MongoClient(
            MONGO_URI,
            serverSelectionTimeoutMS=5000
        )

        # Test MongoDB connection
        client.admin.command("ping")

        db = client[DB_NAME]

        print("MongoDB connected successfully!")
        return True

    except Exception as error:
        print("MongoDB connection failed:", error)
        return str(error)
