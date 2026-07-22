import os
import logging
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Logging setup
logging.basicConfig(level=logging.INFO)

# Token setup: Environment variable takes priority
# Fallback to the provided token
BOT_TOKEN = os.getenv("BOT_TOKEN", "8905381375:AAF2kVvwEkz-wK7f1lSYtvUWk-Z7EfuHVZ4")

# Initialize Bot and Dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# /start command handler
@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer("سلام! کوانٹم الگو بوٹ بالکل درست کام کر رہا ہے۔")

async def main():
    print("Bot is starting...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    
