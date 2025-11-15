from pymongo import MongoClient

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")  # agar Docker Compose me ho to mongodb://mymongo:27017/
db = client["multiagents_db"]


def save_planner(content, username):
    collection = db["planner"]
    # upsert (agar user ka record pehle se h to update hoga, warna naya insert)
    collection.update_one(
        {"username": username},
        {"$set": content},
        upsert=True
    )


def load_planner(username):
    collection = db["planner"]
    doc = collection.find_one({"username": username}, {"_id": 0})
    return doc if doc else {}


def save_daily_task(content, username):
    collection = db["daily_task"]
    collection.update_one(
        {"username": username},
        {"$set": content},
        upsert=True
    )


def load_daily_task(username):
    collection = db["daily_task"]
    doc = collection.find_one({"username": username}, {"_id": 0})
    return doc if doc else {}