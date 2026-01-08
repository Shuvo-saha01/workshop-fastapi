from pymongo import MongoClient

MONGO_URI = "PASTE YOUR MONGODB URI HERE"


client = MongoClient(MONGO_URI)

db = client["to-do"]

user_collection = db["task"]