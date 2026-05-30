# 🌠 Habit Tracker

Простое веб-приложение для отслеживания полезных привычек.

Проект разработан с использованием FastAPI, SQLite и Streamlit.

# ENG description Habit Tracker
Study project "Habit Tracker" is a simple and intuitive app designed to help you build, track, and maintain healthy daily habits. This project allows you to set up personal routines, monitor your progress, and stay motivated as you improve your everyday life—one small step at a time!

Forming good habits can be challenging, but tracking them makes it easier! Whether you’re drinking more water, exercising, reading, or meditating, Habit Tracker helps you stay consistent and motivated.

## Возможности

- Создание привычек
- Просмотр списка привычек
- Редактирование привычек
- Удаление привычек
- Отметка привычки как внедрённой
- Фильтрация привычек по статусу
- Отображение прогресса выполнения

## Технологии

### Backend
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

### Frontend
- Streamlit
- Requests

## Структура проекта

```text
Habit-tracker/
│
├── backend/
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── frontend/
│   └── app.py
│
├── habits.db
├── requirements.txt
└── README.md
```

## Установка

### 1. Клонировать репозиторий

```bash
git clone <repo_url>
cd Habit-tracker
```

### 2. Создать виртуальное окружение

Windows:

```bash
python -m venv venv
```

Активировать:

```bash
venv\Scripts\activate
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

## Запуск проекта

### Запуск backend

Из корня проекта:

```bash
uvicorn backend.main:app --reload
```

Backend будет доступен по адресу:

```text
http://127.0.0.1:8000
```

Swagger документация:

```text
http://127.0.0.1:8000/docs
```

### Запуск frontend

В новом терминале:

```bash
streamlit run frontend/app.py
```

Frontend откроется в браузере автоматически.

## API Endpoints

### Получить все привычки

```http
GET /habits
```

### Получить привычку по ID

```http
GET /habits/{habit_id}
```

### Создать привычку

```http
POST /habits
```

### Обновить привычку

```http
PUT /habits/{habit_id}
```

### Удалить привычку

```http
DELETE /habits/{habit_id}
```

## Модель привычки

```json
{
  "id": 1,
  "name": "Читать книгу",
  "notes": "Минимум 20 минут",
  "priority": "Важно",
  "frequency": "Каждый день",
  "completed": false
}
```

## Автор

Учебный проект по изучению:

- FastAPI
- SQLAlchemy
- SQLite
- Streamlit
- REST API
