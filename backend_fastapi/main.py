from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.database import connect_to_mongo, close_mongo_connection
from app.core.redis import connect_to_redis, close_redis_connection
from app.core.cloudinary_config import configure_cloudinary
from app.core.config import settings
from app.routers import user, doctor, admin


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events."""
    # Startup
    await connect_to_mongo()
    await connect_to_redis()
    configure_cloudinary()
    print(f"Server started on PORT:{settings.PORT}")
    yield
    # Shutdown
    await close_mongo_connection()
    await close_redis_connection()


app = FastAPI(
    title="Appointy API",
    description="Doctor Appointment Booking System API",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user.router)
app.include_router(doctor.router)
app.include_router(admin.router)


@app.get("/")
async def root():
    """Health check endpoint."""
    return "API Working"


@app.get("/test-db")
async def test_db():
    """Test database connection."""
    from app.core.database import client
    try:
        await client.admin.command('ping')
        return "Database is connected"
    except Exception:
        return {"error": "Database is NOT connected"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=settings.PORT, reload=True)
