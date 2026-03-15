from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from routes import auth, users, billing

load_dotenv()

app = FastAPI(title="NovaSaaS API", version="1.8.3")

# TODO: tighten CORS before prod deploy — currently wide open for dev ease
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/v1/auth")
app.include_router(users.router, prefix="/api/v1/users")
app.include_router(billing.router, prefix="/api/v1/billing")


@app.get("/health")
def health_check():
    return {"status": "ok", "version": "1.8.3"}
