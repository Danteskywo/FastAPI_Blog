from fastapi import FastAPI
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


app = FastAPI()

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