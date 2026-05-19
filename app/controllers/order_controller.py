from app.services.order_service import order_service
from app.storage.memory_storage import storage
from typing import Dict, List, Literal
from fastapi import APIRouter, HTTPException

from app.models.order import AddOrderItem, OrderItem, Order

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("", response_model=List[Order])
def get_orders():
  return storage.get_all_orders()

@router.post("", response_model=Order, status_code=201)
def create_order(order_data: AddOrderItem):
  
  try:
    new_dish = order_service.create_order(data= order_data
    )
    return storage.add_order(new_dish)
  except ValueError as e:
    raise HTTPException(status_code=400, detail=str(e))

@router.get("{id}", response_model=Order, status_code=200)
def get_order(id: int):
  order = storage.get_order_by_id(order_id=id)
  if not order:
    raise HTTPException(status_code=404, detail=f"Заказ с id {id} не найден")
  return order

@router.patch("/{order_id}/status", response_model=Order, status_code = 200)
def update_status(order_id: int, status: Literal["new", "cooking", "ready", "paid"]):

  
    order = storage.get_order_by_id(order_id)
    
    if not order:
      raise HTTPException(status_code=404, detail=f"Заказ с id {order_id} не найден")
    
    
    success = order_service.validate_status_transition(order.status, status)
    
    if not success:
      raise HTTPException(status_code=400, detail=f"Нельзя сменить статус с {order.status} на {status}")
    
    order.status = status
    
    return order

  
@router.delete("/{order_id}", status_code = 204)
def delete_order(order_id: int):
  success = storage.delete_order(order_id)
  
  if not success:
    raise HTTPException(status_code=404, detail=f"Заказ с id {order_id} не найден")