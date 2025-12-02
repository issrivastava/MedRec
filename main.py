from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.auth import router as auth_router
from routes.patients import router as patients_router
from database import Base, engine

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MedRec API", version="1.0")

# CORS (important for React frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace with your frontend origin for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(auth_router)
app.include_router(patients_router)

@app.get("/")
def root():
    return {"message": "MedRec Backend Running!"}