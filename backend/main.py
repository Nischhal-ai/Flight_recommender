from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from recommender import flight_recommender

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class FlightRequest(BaseModel):
    query: str

@app.get("/")
def home():
    return {"status": "Flight Recommendation API running"}

@app.post("/recommend-flight")
def recommend_flight(req: FlightRequest):
    result = flight_recommender(
        user_query=req.query,
        file_path="dataset/final.xls"
    )
    return result