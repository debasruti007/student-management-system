from pymongo import MongoClient

def get_mongo_collection():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["student_nosql_db"]
        collection = db["students"]
        return collection
    except Exception as e:
        print("MongoDB connection error:", e)