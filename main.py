# from fastapi import FastAPI
# from pymongo import MongoClient

# app = FastAPI()

# # connect to Mongo (change the URI to your own)
# client = MongoClient("mongodb://localhost:27017")
# db = client["testdb"]
# collection = db["users"]

# @app.get("/")
# def home():
#     return {"msg": "MongoDB + FastAPI + Uvicorn 🔥"}

# @app.post("/add_user/")
# def add_user(name: str, age: int):
#     user = {"name": name, "age": age}
#     collection.insert_one(user)
#     return {"msg": "user added", "user": user}

# @app.get("/get_users/")
# def get_users():
#     users = list(collection.find({}, {"_id": 0}))
#     return {"users": users}



from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
import motor.motor_asyncio

app = FastAPI()
templates = Jinja2Templates(directory="templates")

client = motor.motor_asyncio.AsyncIOMotorClient("mongodb://localhost:27017")
db = client.testdb

@app.get("/")
async def home(request: Request):
    users = []
    cursor = db.users.find({})
    async for user in cursor:
        user.pop("_id")
        users.append(user)
    return templates.TemplateResponse("index.html", {"request": request, "users": users})

@app.post("/add_user/")
async def add_user(name: str = Form(...), age: int = Form(...)):
    await db.users.insert_one({"name": name, "age": age})
    return RedirectResponse(url="/", status_code=303)
