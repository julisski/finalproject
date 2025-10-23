from fastapi import APIRouter, HTTPException
from tortoise.exceptions import DoesNotExist
from app.models import User
from app.schemas import UserCreate, UserLogin, UserOut
from passlib.hash import bcrypt
from jose import jwt
from datetime import datetime, timedelta
from app.settings import settings
from pydantic import EmailStr

router = APIRouter(prefix="/auth", tags=["auth"])

# JWT helper
def create_token(data: dict):
    expire = datetime.utcnow() + timedelta(hours=2)
    data.update({"exp": expire})
    return jwt.encode(data, settings.SECRET_KEY, algorithm="HS256")

# -------------------------------
# Register endpoint
# -------------------------------
@router.post("/register", response_model=UserOut)
async def register_user(user: UserCreate):
    # Check if username already exists
    existing = await User.filter(username=user.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # Truncate password to 72 bytes for bcrypt safety
    hashed_pw = bcrypt.hash(user.password[:72])
    
    new_user = await User.create(
        username=user.username,
        email=user.email,  # EmailStr in schemas ensures validation
        password_hash=hashed_pw,
    )
    return await UserOut.from_tortoise_orm(new_user)

# -------------------------------
# Login endpoint
# -------------------------------
@router.post("/login")
async def login_user(user: UserLogin):
    try:
        db_user = await User.get(username=user.username)
    except DoesNotExist:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    # Check password (truncate if needed)
    if not bcrypt.verify(user.password[:72], db_user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_token({"sub": db_user.username})
    return {"access_token": token, "token_type": "bearer"}
