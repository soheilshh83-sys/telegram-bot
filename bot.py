
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 8778573996

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

WELCOME = """
🌐 به فروشگاه NEXA خوش آمدید

✨ خرید و مدیریت اشتراک
⚡ سریع، ساده و مطمئن

از منوی زیر استفاده کنید:
"""

def main_menu():
    keyboard = [
        [InlineKeyboardButton("🛒 خرید کانفیگ", callback_data="buy")],
        [
            InlineKeyboardButton("💎 تعرفه‌ها", callback_data="plans"),
            InlineKeyboardButton("👤 حساب کاربری", callback_data="account")
        ],
        [InlineKeyboardButton("🎧 پشتیبانی", callback_data="support")]
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME,
        reply_markup=main_menu()
    )


async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("⛔ دسترسی غیرمجاز")
        return

    keyboard = [
        [InlineKeyboardButton("📊 وضعیت ربات", callback_data="status")],
        [InlineKeyboardButton("🔙 منوی اصلی", callback_data="home")]
    ]

    await update.message.reply_text(
        "⚙️ پنل مدیریت NEXA",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def buttons(update: Update, context: Context
