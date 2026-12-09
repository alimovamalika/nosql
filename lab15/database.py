
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(
    os.getenv("MONGO_URI"),
    serverSelectionTimeoutMS=3000
)

db = client["lab15_booking"]
bookings = db["bookings"]

def connect_db():
    client.admin.command("ping")

    bookings.create_index(
        [("slot_id", 1)],
        unique=True
    )

    return bookings
