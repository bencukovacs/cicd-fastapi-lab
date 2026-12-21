import socket

from fastapi import FastAPI
app = FastAPI()

@app.get("/hello")
def hello():
	return {"message": "Hello from FastAPI"}

@app.get("/health")
def health():
	return {"status": "healthy"}

@app.get("/whoami")
def whoami():
    return {"hostname": socket.gethostname()}

@app.get("/version")
def version():
    return {"version": "1.0.0"}
