from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def root():
    return {"message": "DevOps FastAPI App is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/env")
def env():
    return {
        "ENV": os.getenv("ENV"),
        "DB_HOST": os.getenv("DB_HOST")
    }
