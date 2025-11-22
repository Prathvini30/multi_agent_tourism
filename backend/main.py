
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from agents import TourismAgent # Import the TourismAgent

app = FastAPI()

# Configure CORS
origins = [
    "http://localhost:3000",  # React frontend's default port
    "http://127.0.0.1:3000",
    "http://localhost:3001",  # Added because frontend is running on this port
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    place: str
    query_type: str = "all" # Can be "weather", "places", or "all"

tourism_agent = TourismAgent() # Instantiate the TourismAgent

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Tourism AI Agent Backend!"}

@app.post("/plan_trip")
async def plan_trip(query: Query):
    response_message = await tourism_agent.plan_trip(query.place, query.query_type)
    return {"message": response_message}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

