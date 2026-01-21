
import logging
from aiogram import Bot, Dispatcher, types, executor
import openai
import os

API_TOKEN = os.getenv("TELEGRAM_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Настройка логов
logging.basicConfig(level=logging.INFO)

# Инициализация бота
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

openai.api_key = OPENAI_API_KEY

# Главное меню с кнопками
main_keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
main_keyboard.add("📘 Учёба", "😊 Настроение")
main_keyboard.add("💡 Совет дня", "💬 Просто поболтать")

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.answer(
        "👋 Привет! Я твой AI-помощник. Могу помочь с учёбой, поднять настроение или просто поболтать!",
        reply_markup=main_keyboard
    )

@dp.message_handler()
async def handle_message(message: types.Message):
    user_input = message.text.strip()

    if user_input == "📘 Учёба":
        prompt = "Объясни сложную тему в учёбе простыми словами."
    elif user_input == "😊 Настроение":
        prompt = "Скажи что-нибудь доброе и мотивирующее."
    elif user_input == "💡 Совет дня":
        prompt = "Дай полезный совет на день."
    elif user_input == "💬 Просто поболтать":
        prompt = "Привет, как у тебя дела?"
    else:
        prompt = user_input

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        reply = response['choices'][0]['message']['content'].strip()
        await message.answer(reply)
    except Exception as e:
        await message.answer("⚠️ Ошибка при обращении к ChatGPT.")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
