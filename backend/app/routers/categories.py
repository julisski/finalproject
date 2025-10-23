from fastapi import APIRouter, HTTPException
from typing import List
from app.models import Category
from app.schemas import CategoryCreate, CategoryOut

router = APIRouter(prefix="/categories", tags=["Categories"])

# Create a new category
@router.post("/", response_model=CategoryOut)
async def create_category(data: CategoryCreate):
    category = await Category.create(**data.dict())
    return await CategoryOut.from_tortoise_orm(category)

# List all categories
@router.get("/", response_model=List[CategoryOut])
async def list_categories():
    return await CategoryOut.from_queryset(Category.all())

# Get a single category by ID
@router.get("/{category_id}", response_model=CategoryOut)
async def get_category(category_id: int):
    category = await Category.get_or_none(id=category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return await CategoryOut.from_tortoise_orm(category)

# Update a category
@router.put("/{category_id}", response_model=CategoryOut)
async def update_category(category_id: int, data: CategoryCreate):
    category = await Category.get_or_none(id=category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    await category.update_from_dict(data.dict())
    await category.save()
    return await CategoryOut.from_tortoise_orm(category)

# Delete a category
@router.delete("/{category_id}")
async def delete_category(category_id: int):
    deleted = await Category.filter(id=category_id).delete()
    if not deleted:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"message": "Category deleted successfully"}
