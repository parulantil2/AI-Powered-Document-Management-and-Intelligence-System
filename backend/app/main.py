
from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import auth, users


app = FastAPI(
    title="DocuMind AI",
    description="AI-powered Document Intelligence Platform",
    version="1.0.0"
)


# React frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"]
)


# Register authentication routes
app.include_router(auth.router)

# Register user routes
app.include_router(users.router)


# Root endpoint
@app.get("/")
def home():

    return {
        "message": "Welcome to DocuMind AI",
        "status": "Application is running"
    }


# Health endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }
