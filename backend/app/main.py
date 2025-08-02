import uvicorn
from app.cache import get_cache
from app.config import settings
from app.mongodb import get_mongodb
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app = FastAPI(
    title="AI Macro News Impact Radar",
    description="AI-powered system for analyzing macro news impact on stocks",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Trusted host middleware
app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.ALLOWED_HOSTS)


@app.get("/")
async def root():
    return {"message": "AI Macro News Impact Radar API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    """Health check endpoint with database status"""
    cache = get_cache()
    mongodb = get_mongodb()

    return {
        "status": "healthy",
        "service": "ai-macro-news-radar",
        "cache_connected": cache.is_connected(),
        "mongodb_connected": mongodb.is_connected(),
    }


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app", host="0.0.0.0", port=8000, reload=True, log_level="info"
    )
