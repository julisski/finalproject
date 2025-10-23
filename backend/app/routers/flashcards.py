from fastapi import APIRouter, HTTPException
from typing import List
from app.models import Flashcard
from app.schemas import FlashcardCreate, FlashcardOut

router = APIRouter(prefix="/flashcards", tags=["Flashcards"])

@router.post("/", response_model=FlashcardOut)
async def create_flashcard(data: FlashcardCreate):
    flashcard = await Flashcard.create(**data.dict())
    return await FlashcardOut.from_tortoise_orm(flashcard)

@router.get("/", response_model=List[FlashcardOut])
async def list_flashcards():
    return await FlashcardOut.from_queryset(Flashcard.all())

@router.get("/{flashcard_id}", response_model=FlashcardOut)
async def get_flashcard(flashcard_id: int):
    flashcard = await Flashcard.get_or_none(id=flashcard_id)
    if not flashcard:
        raise HTTPException(status_code=404, detail="Flashcard not found")
    return await FlashcardOut.from_tortoise_orm(flashcard)

@router.put("/{flashcard_id}", response_model=FlashcardOut)
async def update_flashcard(flashcard_id: int, data: FlashcardCreate):
    flashcard = await Flashcard.get_or_none(id=flashcard_id)
    if not flashcard:
        raise HTTPException(status_code=404, detail="Flashcard not found")
    await flashcard.update_from_dict(data.dict())
    await flashcard.save()
    return await FlashcardOut.from_tortoise_orm(flashcard)

@router.delete("/{flashcard_id}")
async def delete_flashcard(flashcard_id: int):
    deleted = await Flashcard.filter(id=flashcard_id).delete()
    if not deleted:
        raise HTTPException(status_code=404, detail="Flashcard not found")
    return {"message": "Flashcard deleted successfully"}
