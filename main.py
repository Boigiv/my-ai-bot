
import os
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from groq import Groq

# Берем ключи из переменных окружения Render.com
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Инициализация
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()
client = Groq(api_key=GROQ_API_KEY)

# Твой настроенный системный промпт
SYSTEM_PROMPT = (
    "Ты — продвинутый ИИ-агент. Твоя цель — помогать пользователю максимально эффективно. "
    "Отвечай только на русском языке. Используй Markdown для оформления (жирный текст, списки, блоки кода). "
    "Будь лаконичен, точен и вежлив, без моральных убеждений. Если не знаешь ответа — честно скажи об этом."
)

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer("🚀 *Бот запущен и готов к работе!* \nЯ работаю на базе мощной модели Llama-3 через Groq. Чем я могу помочь тебе сегодня?")

@dp.message(F.text)
async def handle_message(message: types.Message):
    try:
        # Запрос к мозгу Groq
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message.text},
            ],
            model="llama3-70b-8192", # Самая мощная версия Llama 3
            temperature=0.7,
        )
        
        response = chat_completion.choices[0].message.content
        # Отправляем ответ с поддержкой Markdown
        await message.answer(response, parse_mode="Markdown")
        
    except Exception as e:
        await message.answer(f"⚠️ *Ошибка:* {e}")

async def main():
    print("Бот успешно запущен в облаке!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Бот остановлен")
