from pymongo import MongoClient

MONGO_URI = "mongodb+srv://onlyshuvosaha11_db_user:C06dK09ZFhHEcoyv@cluster0.nywrqcu.mongodb.net/?appName=Cluster0"


client = MongoClient(MONGO_URI)

db = client["to-do"]

user_collection = db["task"]