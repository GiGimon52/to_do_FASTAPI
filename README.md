# 📝 FastAPI Notes

Простой CRUD-сервис для создания, чтения, обновления и удаления заметок.  
Проект реализован на FastAPI с использованием SQLAlchemy и SQLite.

---

## 🚀 Возможности

- ✅ Добавление заметок (title + content)
- ✅ Просмотр всех заметок
- ✅ Просмотр заметки по ID
- ✅ Обновление заметки
- ✅ Удаление заметки
- ✅ Простейший веб-интерфейс на HTML + JS

---

## 🛠️ Стек технологий

| Слой              | Технологии                    |
|-------------------|-------------------------------|
| Backend           | Python, FastAPI               |
| ORM               | SQLAlchemy                    |
| Валидация схем    | Pydantic                      |
| База данных       | SQLite                        |
| Тестирование      | Pytest                        |
| Frontend (UI)     | HTML, JavaScript (Vanilla)    |

---

## 📁 Структура проекта

app/

├── crud.py # Логика работы с БД

├── database.py # Подключение к БД, сессии

├── models.py # ORM-модель заметки

├── schemas.py # Pydantic-схемы

├── routes.py # API-эндпоинты FastAPI

├── static/

│ └── index.html # Фронтенд

├── main.py # Точка входа, подключение роутов
tests/

├── tests# Тесты API

requirements.txt # Зависимости проекта
README.md # Описание 


## ⚙️ Установка и запуск

### 🔹 Клонировать репозиторий:

```bash
git clone https://github.com/GiGimon52/to_do_FASTAPI.git

🔹 Установить зависимости:
python -m venv venv
source venv/bin/activate  # или .\venv\Scripts\activate на Windows
pip install -r requirements.txt

🔹 Запустить приложение:

uvicorn app.main:app --reload
Приложение будет доступно по адресу:
http://127.0.0.1:8000

Фронт: http://127.0.0.1:8000/
API-доки: http://127.0.0.1:8000/docs

✅ Пример запроса
http
Копировать
Редактировать
POST /notes
Content-Type: application/json

{
  "title": "Моя заметка",
  "content": "Текст заметки"
}
📌 Примечания
Используется SQLite — локальная БД, не требующая установки

Сессии SQLAlchemy создаются через dependency injection FastAPI

Pydantic-схемы отделяют слои логики и валидации

Проект поддерживает простые автоматические тесты (pytest)

👨‍💻 Автор Зебрин Артем
Pet-проект, созданный с целью обучения:
написан вручную и с помощью ChatGPT.
Ищу первую работу в разработке, открыт для фидбека 🙌

