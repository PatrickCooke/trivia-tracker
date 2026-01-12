"""
Trivia Question Tracker - FastAPI Main Application
Entry point for the REST API
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, init_db
import models

# Import routers (we'll create these next)
from routers import questions, events, teams, hosts

# Create database tables
models.Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Trivia Question Tracker API",
    description="REST API for managing trivia questions, events, and team answers",
    version="1.0.0"
)

# CORS middleware for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(hosts.router, prefix="/api/hosts", tags=["Hosts"])
app.include_router(questions.router, prefix="/api/questions", tags=["Questions"])
app.include_router(events.router, prefix="/api/events", tags=["Events"])
app.include_router(teams.router, prefix="/api/teams", tags=["Teams"])


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Trivia Question Tracker API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/api/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    # uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
