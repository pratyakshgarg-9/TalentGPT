from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .database import engine, get_db
from . import models

# Create all tables on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="TalentGPT API")

# Setup CORS so your Frontend (localhost:3000) can talk to Backend (localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "TalentGPT AI Backend is Online"}

# Example Health Check for the DB
@app.get("/db-check")
def check_db(db: Session = Depends(get_db)):
    try:
        return {"status": "connected"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))