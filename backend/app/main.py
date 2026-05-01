from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import settings
from app.database.db import Base, engine
from app.routes import interaction_router, workflow_router


# =========================
# Lifespan (startup/shutdown)
# =========================
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created/verified")

    yield

    # Shutdown
    print("🛑 Application shutting down")


# =========================
# FastAPI app
# =========================
app = FastAPI(
    title="AI-First CRM - HCP Module",
    description="Healthcare Professional CRM with AI-powered interaction logging",
    version="1.0.0",
    lifespan=lifespan,
)

# =========================
# CORS (IMPORTANT FIX)
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS or ["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# Routers
# =========================
app.include_router(interaction_router)
app.include_router(workflow_router)


# =========================
# Health check
# =========================
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "AI-First CRM Backend",
        "version": "1.0.0",
    }


# =========================
# Root endpoint
# =========================
@app.get("/")
async def root():
    return {
        "message": "Welcome to AI-First CRM - HCP Module API",
        "docs": "/docs",
        "redoc": "/redoc",
    }


# =========================
# Debug route (VERY USEFUL)
# =========================
@app.get("/debug/routes")
async def list_routes():
    """Helps debug 404/400 routing issues"""
    return [
        {
            "path": route.path,
            "name": route.name,
            "methods": list(route.methods)
        }
        for route in app.routes
    ]


# =========================
# Run server
# =========================
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )