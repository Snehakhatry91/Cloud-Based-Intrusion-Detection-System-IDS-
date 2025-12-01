from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from auth import create_token
from database import get_logs
from schemas import RequestData
from utils import extract_features
from detection import detect_attack
from middleware import intrusion_middleware

app = FastAPI(title="Cloud-Based Intrusion Detection System (IDS)")

# Attach IDS middleware
app.middleware("http")(intrusion_middleware)

# Enable CORS (helpful if you build a frontend dashboard)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def home():
    return {"message": "Cloud-Based IDS is running."}


@app.post("/login")
async def login():
    # Dummy login that always returns a token for 'admin'
    token = create_token({"user": "admin"})
    return {"token": token}


@app.post("/detect")
async def analyze(req: RequestData):
    features = extract_features(req.data)
    attack = detect_attack(req.data, features)
    return {
        "attack": attack,
        "features": {
            "length": features[0],
            "digits": features[1],
            "spaces": features[2],
        },
    }


@app.get("/logs")
async def logs():
    return get_logs()


# To run locally:
# uvicorn main:app --reload
