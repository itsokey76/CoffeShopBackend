from typing import List, Optional
from app.models.dish import Dish
from app.models.order import Order

class MemoryStorage:
  
  def __init__(self):
    
    self._dishes: List[Dish] = []
    self._orders: List[Order] = []
    
    self._next_dish_id: int = 1
    self._next_order_id: int = 1
    
  def get_all_dishes(self) -> List[Dish]:
      return self._dishes
    
  def get_dish_by_id(self, dish_id: int) -> Optional[Dish]:
      for dish in self._dishes:
        if dish.id == dish_id:
          return dish
      return None
    
  def add_dish(self, name: str, price: float) -> Dish:
      new_dish = Dish(id= self._next_dish_id, name=name, price=price)
      self._dishes.append(new_dish)
      self._next_dish_id += 1
      return new_dish
    
    # Orders
    
  def get_all_orders(self) -> List[Order]:
      return self._orders
    
  def get_order_by_id(self, order_id: int) -> Optional[Order]:
        for order in self._orders:
          if order.id == order_id:
            return order
        return None
    
  def add_order(self, order: Order) -> Order:
      self._orders.append(order)
      return order
    
  def delete_order(self, order_id) -> bool:
      order = self.get_order_by_id(order_id)
      if order:
            self._orders.remove(order)
            return True
      return False
    
  def get_next_order_id(self) -> int:
      id_to_return = self._next_order_id
      self._next_order_id += 1
      return id_to_return
    
storage = MemoryStorage()
      