import uvicorn
from app.config import config


if __name__ == "__main__":
    # Запускаем uvicorn программно на 8000 порту с включенным авторелоадом
    uvicorn.run("app.main:app", host= config.HOST, port=config.PORT, reload=config.DEBUG)