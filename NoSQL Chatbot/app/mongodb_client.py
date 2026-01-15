import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def get_collection():
    client = MongoClient(os.getenv("MONGO_URI"))
    db = client["text_db"]
    return db["documents"]
