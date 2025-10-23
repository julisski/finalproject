# app/db.py
from tortoise import Tortoise
from app.settings import settings

TORTOISE_MODULE = "app.models"  # module where Tortoise will find models

async def init_db():
    """
    Initialize Tortoise ORM. Call this in FastAPI startup.
    For development we run generate_schemas(); in production use aerich (recommended).
    """
    await Tortoise.init(
        db_url=settings.DATABASE_URL,  # e.g. postgres://user:pass@host:port/dbname
        modules={"models": [TORTOISE_MODULE]},
    )
    # For development ONLY: create DB schema if missing.
    # For production-ready workflow, use aerich migrations instead of generate_schemas().
    await Tortoise.generate_schemas()  # creates tables if they don't exist

async def close_db():
    """
    Close Tortoise connections. Call this in FastAPI shutdown.
    """
    await Tortoise.close_connections()
