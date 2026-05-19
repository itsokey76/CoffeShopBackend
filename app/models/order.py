from typing import List, Literal
from pydantic import BaseModel, Field;

class OrderItem(BaseModel):
  dish_id: int 
  dish_name: str
  quantity: int
  price: float

  
class Order(BaseModel):
  id: int
  table_number: int
  items: list[OrderItem]
  status: Literal["new", "cooking", "ready", "paid"] = "new"
  total_price: float
  created_at: str
  

# Это схема для валидации входящего JSON
class OrderItemCreate(BaseModel):
    dish_id: int = Field(..., gt=0)
    quantity: int = Field(1, gt=0) 

class AddOrderItem(BaseModel):
  table_number: int
  items: List[OrderItemCreate]