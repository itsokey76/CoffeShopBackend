from app.storage.memory_storage import storage
from typing import List
from fastapi import APIRouter, HTTPException

from app.models.dish import Dish, DishCreate


router = APIRouter(prefix="/dishes", tags=["Dishes"])

@router.get("", response_model=List[Dish])
def get_dishes():
  return storage.get_all_dishes()

@router.post("", response_model=Dish, status_code=201)
def create_dish(dish_data: DishCreate):
  
  if(dish_data.price <= 0):
    raise HTTPException(status_code=400, detail="Цена должна быть выше 0")
  
  new_dish = storage.add_dish(name= dish_data.name, price= dish_data.price)
  
  return new_dish

  