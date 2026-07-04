import logging
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = "ВСТАВЬ_СЮДА_ТОКЕН_БОТА"
CHANNEL = "@fromashlive"  # твой канал

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("📰 Новости")
    
    await message.answer(
        "📰 Fromash News Bot\n\nНажми кнопку чтобы получить новости.",
        reply_markup=keyboard
    )

@dp.message_handler(lambda message: message.text == "📰 Новости")
async def news(message: types.Message):
    await message.answer(f"🔗 Последние новости:\n{CHANNEL}")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
