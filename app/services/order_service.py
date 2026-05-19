from datetime import datetime
from typing import List, Literal, Optional, Dict, Any
from app.storage.memory_storage import storage
from app.models.order import AddOrderItem, Order, OrderItem, OrderItemCreate

class OrderService:
  
  VALID_STATUS_TRANSITIONS = ["new", "cooking", "ready", "paid"]
  
  def calculate_total(self, items: List[OrderItem]):
    total_price: float = 0.0
    
    for item in items:
      total_price += item.price * item.quantity
    
    return total_price
    
  def create_order(self, data: AddOrderItem):
      
      final_items: List[OrderItem] = []
      total_price: float = 0.0
      table_number = data.table_number
      items_data = data.items
      
      for item in items_data:
        dish_id = item.dish_id
        quantity = item.quantity
        
        dish = storage.get_dish_by_id(dish_id)
        
        if(dish == None):
          raise ValueError(f"Блюдо с id {dish_id} не найдено")
        
        
        order_item = OrderItem(
          dish_id= dish_id,
          dish_name= dish.name,
          price= dish.price,
          quantity= quantity
        )
        
        final_items.append(order_item)
        
      total_price = self.calculate_total(final_items) 
      
      new_order = Order(
        id= storage.get_next_order_id(),
        table_number= table_number,
        status = "new",
        items= final_items,
        total_price= total_price,
        created_at= datetime.now().strftime("%Y-%m-%d %H:%M:%S")
      )
      
      return new_order
    
  def validate_status_transition(self, current_status: Literal["new", "cooking", "ready", "paid"], new_status: Literal["new", "cooking", "ready", "paid"]):
      
     if current_status == new_status:
       return True  
    
     current_status_index =  self.VALID_STATUS_TRANSITIONS.index(current_status)
     
     
     if current_status_index == len(self.VALID_STATUS_TRANSITIONS) - 1:
          return False
      
     
     if(self.VALID_STATUS_TRANSITIONS[current_status_index + 1] == new_status):
       return True
     
     return False
    
    
order_service = OrderService()