from pydantic import BaseModel;

class Dish(BaseModel):
  id: int
  name: str
  price: float

class DishCreate(BaseModel):
  name: str
  price: float