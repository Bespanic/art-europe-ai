from fastapi import FastAPI, Request
from aiogram import Bot, Dispatcher, types
from aiogram.types import Update
import os

# Инициализация
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

app = FastAPI(title="Artisme Bot")

@app.get("/")
async def root():
    return {"message": "Artisme API", "status": "ok"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

# WEBHOOK ЭНДПОИНТ
@app.post("/webhook")
async def webhook(request: Request):
    """
    Telegram отправляет сюда обновления (updates).
    Render должен быть доступен по HTTPS из интернета.
    """
    update = await request.json()
    # Конвертируем JSON в объект Update для aiogram
    update_obj = Update(**update)
    # Обработка командой диспетчера
    await dp.feed_update(bot, update_obj)
    return {"ok": True}

# Тестовый эндпоинт для проверки
@app.get("/getme")
async def get_me():
    """Проверка, работает ли бот и токен валиден."""
    me = await bot.get_me()
    return me.model_dump()

from aiogram.filters import Command
from aiogram import Router

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("👋 Привет! Я бот Art Europe. Команды: /help, /upload, /status")

@router.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "📖 Доступные команды:\n"
        "/start - начать\n"
        "/upload - загрузить работу\n"
        "/status <id> - статус работы\n"
        "/help - эта справка"
    )

# Добавь роутер в диспетчер
dp.include_router(router)