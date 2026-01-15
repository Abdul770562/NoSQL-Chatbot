from pymongo import MongoClient
from faker import Faker
import random
import os
from dotenv import load_dotenv

load_dotenv()
fake = Faker()

MONGO_URI = os.getenv("MONGO_URI")

TEXT_TEMPLATES = [
    "I feel burned out due to constant deadlines and pressure.",
    "The team culture is positive and management is supportive.",
    "Work-life balance has improved significantly in recent months.",
    "There is too much stress because of unrealistic expectations.",
    "I feel motivated and valued at my workplace.",
    "Communication between teams needs improvement.",
    "The workload is manageable and flexible hours help a lot.",
    "I feel overwhelmed by the amount of responsibility.",
    "Leadership encourages learning and growth.",
    "The environment feels stressful and exhausting."
]

TITLES = [
    "Employee Feedback",
    "Work Culture Review",
    "Stress Report",
    "Team Experience",
    "Work-Life Balance Note",
    "Management Feedback",
    "Job Satisfaction Comment"
]

def insert_100_documents():
    client = MongoClient(MONGO_URI)
    db = client["text_db"]
    collection = db["documents"]

    # Clear existing data
    collection.delete_many({})

    documents = []

    for _ in range(100):
        doc = {
            "title": random.choice(TITLES),
            "content": random.choice(TEXT_TEMPLATES) + " " + fake.sentence()
        }
        documents.append(doc)

    collection.insert_many(documents)
    print("✅ Inserted 100 text-only documents into MongoDB")

if __name__ == "__main__":
    insert_100_documents()
