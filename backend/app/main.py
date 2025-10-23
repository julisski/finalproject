from fastapi import FastAPI, Request
from starlette.middleware.cors import CORSMiddleware
from app.settings import settings
from app.db import init_db, close_db
from app.sessions import SessionManager
import redis.asyncio as redis

# ✅ Create the app FIRST
app = FastAPI(title="Flashcards App")

# ✅ Import routers AFTER app is defined
from app.routers import auth, flashcards, categories

# ✅ Then include routers
app.include_router(auth.router)
app.include_router(flashcards.router)
app.include_router(categories.router)


@app.on_event("startup")
async def startup():
    redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)
    app.state.redis = redis_client
    app.state.session_manager = SessionManager(redis_client)
    await init_db()


@app.on_event("shutdown")
async def shutdown():
    await close_db()
    await app.state.redis.close()


@app.middleware("http")
async def load_session(request: Request, call_next):
    request.state.session = None
    sid = request.cookies.get(settings.SESSION_COOKIE_NAME)
    if sid and hasattr(request.app.state, "session_manager"):
        sess = await request.app.state.session_manager.get_session(sid)
        if sess:
            request.state.session = sess
    response = await call_next(request)
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
