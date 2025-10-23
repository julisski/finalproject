from pydantic import BaseModel, EmailStr
from typing import Optional

# ----------------- User Schemas -----------------
class UserCreate(BaseModel):
    username: str
    email: Optional[EmailStr] = None  # <-- validate proper email
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: Optional[EmailStr]

    class Config:
        orm_mode = True

# ----------------- Flashcard Schemas -----------------
class FlashcardBase(BaseModel):
    front_text: str
    back_text: str
    category_id: Optional[int] = None

class FlashcardCreate(FlashcardBase):
    pass

class FlashcardOut(FlashcardBase):
    id: int
    owner_id: Optional[int]

    class Config:
        orm_mode = True

# ----------------- Category Schemas -----------------
class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class CategoryOut(CategoryBase):
    id: int

    class Config:
        orm_mode = True
