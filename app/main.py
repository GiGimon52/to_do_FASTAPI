# Точка входа (FastAPI-приложение) uvicorn app.main:app --reload

# app/main.py

from fastapi import FastAPI
from .database import engine
from .models import Base
from .routes import router  # 👈 Импортируем роуты
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse


app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("app/static/index.html")

# Создаём таблицы
Base.metadata.create_all(bind=engine)

# Подключаем маршруты
app.include_router(router)
