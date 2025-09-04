from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
async def hi_API():
    return {"message": "hi from API"}


@app.post("/auth/me")
async def auth_me(user: str):
    return {"user": user, "ping": "pong"}
