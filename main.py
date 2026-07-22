import os
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# ----------------- CONFIGURATION -----------------
TOKEN = "8905381375:AAE49H2wygI7vNQ1ESIaRAmV46hZXzvs8q4"
BEP20_WALLET_ADDRESS = "0x6f13b3188eb39fd258248bb145584d8d10289d3a"
SUPPORT_USERNAME = "QuantumAlgoSupport"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ----------------- BUTTONS LAYOUT -----------------

start_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Start Investment 🚀", callback_data="start_invest")]
    ]
)

paid_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="✅ I Have Paid Successfully", callback_data="paid_confirm")]
    ]
)

support_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🎧 Contact Customer Support", url=f"https://t.me/{SUPPORT_USERNAME}")]
    ]
)

# ----------------- HANDLERS -----------------

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    start_text = (
        "<b>Quantum Algo</b>\n\n"
        "Click the button below to start your investment."
    )
    await message.answer(start_text, parse_mode="HTML", reply_markup=start_keyboard)

@dp.callback_query(F.data == "start_invest")
async def process_invest(callback: types.CallbackQuery):
    payment_msg = (
        "💳 <b>Deposit Instructions & Wallet Address</b>\n\n"
        "Please transfer your investment amount to the official wallet address below:\n\n"
        "🌐 <b>Network:</b> BNB Smart Chain (BEP-20)\n"
        f"📥 <b>Wallet Address:</b>\n<code>{BEP20_WALLET_ADDRESS}</code>\n\n"
        "<i>(Tap the wallet address above to copy)</i>\n\n"
        "⚠️ <b>IMPORTANT WARNING:</b>\n"
        "• Send <b>ONLY USDT</b> via the <b>BNB Smart Chain (BEP-20)</b> network.\n"
        "• Sending via any other network (TRC-20, ERC-20, etc.) will result in <b>PERMANENT LOSS OF YOUR FUNDS</b>."
    )
    await callback.message.edit_text(payment_msg, parse_mode="HTML", reply_markup=paid_keyboard)
    await callback.answer()

@dp.callback_query(F.data == "paid_confirm")
async def process_paid(callback: types.CallbackQuery):
    confirmation_msg = (
        "📩 <b>Payment Verification Request Received</b>\n\n"
        "Thank you! We have received your deposit confirmation notification.\n\n"
        "🔄 <b>Status:</b> Pending Verification\n"
        "⏱ <b>Estimated Time:</b> 5 to 10 Minutes\n\n"
        "Our team is currently reviewing your transaction on the blockchain. Once verified, your account will be updated automatically."
    )
    await callback.message.edit_text(confirmation_msg, parse_mode="HTML", reply_markup=support_keyboard)
    await callback.answer()

# ----------------- MAIN RUNNER -----------------

async def main():
    print("Quantum Algo Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
