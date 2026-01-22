# Art Europe MVP

Платформа для художников-эмигрантов для продажи арт-объектов в Европе.

## Технологический стек

- **Backend:** FastAPI + SQLAlchemy
- **Database:** SQLite
- **Bot:** Telegram (aiogram)
- **Модерация:** Google Vision API + CLIP
- **Хостинг:** Render.com

## Быстрый старт

1. Клонировать репозиторий
2. Создать виртуальное окружение: python -m venv venv
3. Активировать: env\Scripts\activate
4. Установить зависимости: pip install -r requirements.txt
5. Запустить: uvicorn app.main:app --reload

## Roadmap

- [x] GitHub репозиторий
- [ ] FastAPI backend
- [ ] Telegram Bot
- [ ] Google Vision интеграция
- [ ] Модерация
