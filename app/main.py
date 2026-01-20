from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from contextlib import asynccontextmanager

from fastapi.staticfiles import StaticFiles

from app.api.models import Base
from app.database import engine

async def lifespan(app: FastAPI):
    print("Идет создание таблиц повелитель!")
    Base.metadata.create_all(bind=engine)
    print("Таблицы созданы повелитель!")
    yield
    print("Остановка приложения!")


app = FastAPI(title="Blog",lifespan=lifespan)

# Добавляем middleware для CORS
#CORS — это механизм, который разрешает или запрещает
#веб-страницам доступ к ресурсам другого домена

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"], # Разрешаем все истории
    allow_credentails = True,
    allow_methods = ["*"], # Разрешаем все методы
    allow_headers=["*"], #Разрешаем все заголовки
)


app.get("/")
def home_page():
    return {
        "message": "Это блог на FastAPI"
    }