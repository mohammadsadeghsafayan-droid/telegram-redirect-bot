import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler

async def start(update: Update, context):
    keyboard = [[InlineKeyboardButton(
        "ورود به سایت",
        url="https://tree.ekeepa.co/t/VxXmDS8dSm"
    )]]
    await update.message.reply_text(
        "برای ورود به سایت روی دکمه زیر بزنید:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
