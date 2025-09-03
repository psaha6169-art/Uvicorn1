from fastapi import FastAPI
from pymongo import MongoClient

# connect to Mongo (change the URI to your own)
client = MongoClient("mongodb://localhost:27017")
db = client["testdb"]
collection = db["users"]

app = FastAPI()

@app.get("/")
def home():
    return {"msg": "MongoDB + FastAPI + Uvicorn 🔥"}


@app.post("/add_user/")
def add_user(name: str, age: int):
    user = {"name": name, "age": age}
    collection.insert_one(user)
    return {"msg": "user added", "user": user}

@app.get("/get_users/")
def get_users():
    users = list(collection.find({}, {"_id": 0}))
    return {"users": users}