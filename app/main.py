from fastapi import FastAPI
from app.config import config
from app.controllers.order_controller import router as order_router
from app.controllers.dish_controller import router as dish_router

# Инициализируем главное приложение FastAPI
app = FastAPI(
    title= config.PROJECT_NAME,
    description="MVP бэкенд-системы для автоматизации учёта заказов в кафе",
    version="1.0.0"
)

app.include_router(order_router)
app.include_router(dish_router)

@app.get("/", tags=["Root"])
def read_root():
    return {
        "status": "success",
        "message": "API работает корректно. Перейдите на /docs для работы со Swagger UI"
    }
    
