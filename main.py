import os
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Configuration
TOKEN = os.getenv("BOT_TOKEN", "8905381375:AAF2kVvwEkz-wK7f1lSYtvUWk-Z7EfuHVZ4")
BEP20_WALLET_ADDRESS = "0x6f13b3188eb39fd258248bb145584d8d10289d3a"
SUPPORT_USERNAME = "QuantumAlgoSupport"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ------------ BUTTONS LAYOUT ------------

start_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Start Investment", callback_data="start_invest")]
    ]
)

paid_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="✅ I Have Paid", callback_data="paid_confirm")]
    ]
)

support_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🎧 Contact Customer Support", url=f"https://t.me/{SUPPORT_USERNAME}")]
    ]
)

# ------------ HANDLERS ------------

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    start_text = (
        "🚀 <b>Welcome to Quantum Algo</b>\n\n"
        "Welcome to Quantum Algo, an advanced automated trading platform designed to leverage cutting-edge algorithmic strategies inspired by quantum computing principles for fast and intelligent market execution.\n\n"
        "⚡ <b>High-Speed Automation</b>\n"
        "Our trading engine continuously analyzes market conditions and can execute a large number of trades within minutes, aiming to identify opportunities with speed, precision, and disciplined risk management.\n\n"
        "📈 <b>Performance Target</b>\n"
        "Our objective is to achieve up to 4x–5x weekly portfolio growth. This is a target, not a guarantee, and actual results depend on market conditions.\n\n"
        "🔒 <b>Why Choose Quantum Algo?</b>\n"
        "✨ Fully Automated Trading\n"
        "⚙️ Intelligent Algorithmic Execution\n"
        "📊 Real-Time Market Analysis\n"
        "🛡️ Risk-Focused Strategy\n\n"
        "Thank you for choosing Quantum Algo. We're excited to have you on board."
    )
    await message.answer(start_text, parse_mode="HTML", reply_markup=start_keyboard)


@dp.callback_query(F.data == "start_invest")
async def process_invest(callback: types.CallbackQuery):
    payment_msg = (
        "💎 <b>Quantum Algo – USDT Deposit</b>\n\n"
        "To activate your investment, please transfer USDT to the wallet address below.\n\n"
        "📥 <b>Deposit Address</b>\n"
        f"<code>{BEP20_WALLET_ADDRESS}</code>\n\n"
        "🔗 <b>Network:</b> BNB Smart Chain (BEP-20)\n\n"
        "⚠️ <b>Important Notice</b>\n"
        "Please make sure you select <b>BNB Smart Chain (BEP-20)</b> before sending your USDT. Deposits sent through an incorrect network may not be recoverable.\n\n"
        "✅ Your investment will be processed automatically after the transaction receives blockchain confirmation.\n\n"
        "Thank you for choosing Quantum Algo. 🚀"
    )
    await callback.message.answer(payment_msg, parse_mode="HTML", reply_markup=paid_keyboard)
    await callback.answer()


@dp.callback_query(F.data == "paid_confirm")
async def process_paid(callback: types.CallbackQuery):
    paid_msg = (
        "⏳ <b>Payment Verification in Progress</b>\n\n"
        "Thank you! Our automated system is currently verifying your transaction on the BNB Smart Chain network. This process usually takes a few minutes to confirm."
    )
    await callback.message.answer(paid_msg, parse_mode="HTML", reply_markup=support_keyboard)
    await callback.answer()


async def main():
    print("Bot is running...")
    # پرانے تمام میسجز ختم کر کے بوٹ نئے سرے سے سٹارٹ ہوگا
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    
import os
from aiohttp import web

async def handle(request):
    return web.Response(text="Bot is Active!")

app = web.Application()
app.router.add_get('/', handle)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    web.run_app(app, host='0.0.0.0', port=port)
