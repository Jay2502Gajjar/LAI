from fastapi import FastAPI

from app.lc import fetch_user
from app.analyzer import analyze_user
from app.recommender import recommend

app = FastAPI(title="LC AI BACKEND")

@app.get("/")
def root():
    return {"status": "backend running"}

@app.get("/user/{username}")
def user(username: str):
    return fetch_user(username)

@app.get("/analyze/{username}")
def analyze(username: str):
    data = fetch_user(username)
    return analyze_user(data)

@app.get("/recommend/{username}")
def recommend_user(username: str):
    data = fetch_user(username)
    stats = analyze_user(data)
    return recommend(stats)
