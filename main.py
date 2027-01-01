import socket
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path

app = FastAPI()

@app.get("/hello")
def hello():
	return {"message": "Hello from FastAPI"}

@app.get("/health")
def health():
    return {"status": "broken"}

@app.get("/whoami")
def whoami():
    return {"hostname": socket.gethostname()}

@app.get("/version")
def version():
    return {"version": "1.0.0"}

@app.get("/square/{number}")
def square(number: Annotated[int, Path(ge=0, le=100)]):
    return {"result": number ** 2}


USERS = {1: {"id": 1, "name": "Ada"}}


@app.get("/users")
def list_users(name: str | None = None):
    return [
        user for user in USERS.values()
        if name is None or user["name"] == name
    ]


@app.get("/users/{user_id}")
def get_user(user_id: int):
    user = USERS.get(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user
