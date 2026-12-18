
import os
import threading
from flask import Flask
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.environ["BOT_TOKEN"]
GOOGLE_LINK = "https://share.google/AqA13P2cqw6JzfijN"

app = Flask(__name__)

@app.route("/")
def home():
    return "Sepidar Bot is running!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📍 مشاهده سپیدار در گوگل", callback_data="google")],
        [InlineKeyboardButton("🌿 معرفی خدمات مرکز", callback_data="services")],
        [InlineKeyboardButton("📞 تماس با مرکز", callback_data="contact")]
    ]

    await update.message.reply_text(
        "🌿 به ربات خانه سالمندان سپیدار خوش آمدید.\n\n"
        "برای آشنایی با مرکز، یکی از گزینه‌ها را انتخاب کنید.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "google":
        context.bot_data["google_clicks"] = (
            context.bot_data.get("google_clicks", 0) + 1
        )
        await query.message.reply_text(
            "برای مشاهده صفحه گوگل سپیدار روی لینک زیر بزنید:\n"
            + GOOGLE_LINK
        )

    elif query.data == "services":
        await query.message.reply_text(
            "🌿 خانه سالمندان سپیدار\n"
            "برای دریافت اطلاعات خدمات و شرایط پذیرش "
            "با مرکز تماس بگیرید."
        )

    elif query.data == "contact":
        await query.message.reply_text(
            "📞 برای دریافت شماره تماس و اطلاعات پذیرش "
            "با مدیریت مرکز ارتباط بگیرید."
        )

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != int(os.environ.get("ADMIN_ID", "0")):
        return

    clicks = context.bot_data.get("google_clicks", 0)
    await update.message.reply_text(
        f"📊 تعداد کلیک دکمه گوگل: {clicks}"
    )

async def run_bot():
    bot = Application.builder().token(TOKEN).build()
    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(CommandHandler("stats", stats))
    bot.add_handler(CallbackQueryHandler(buttons))
    await bot.initialize()
    await bot.start()
    await bot.updater.start_polling()
    import asyncio
    await asyncio.Event().wait()

def start_polling():
    import asyncio
    asyncio.run(run_bot())

if __name__ == "__main__":
    threading.Thread(target=start_polling, daemon=True).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

