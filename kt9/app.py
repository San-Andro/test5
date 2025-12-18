from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, EmailStr
from typing import Optional

app = FastAPI()
users = {}

class User(BaseModel):
    username: str
    password: str
    email: EmailStr
    name: str

class UpdateUser(BaseModel):
    email: EmailStr
    name: str

@app.post("/api/registration", status_code=201)
async def registration(user: User):
    if user.username in users:
        return {"detail": "User exists"}, 409
    users[user.username] = user.dict()
    return {"access_token": "testtoken"}

@app.post("/api/login")
async def login(data: dict):
    username = data.get("username")
    password = data.get("password")
    if username not in users or users[username]["password"] != password:
        raise HTTPException(status_code = 401)
    return {"access_token": "testtoken"}

@app.get("/api/profile")
async def get_profile(authorization: Optional[str] = Header(None)):
    if authorization != "Bearer testtoken":
        raise HTTPException(status_code = 401)
    return users["gv0zdb"]

@app.put("/api/profile")
async def update_profile(data: UpdateUser, authorization: Optional[str] = Header(None)):
    if authorization != "Bearer testtoken":
        raise HTTPException(status_code = 401)
    users["gv0zdb"].update(data.dict())
    return users["gv0zdb"]