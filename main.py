import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("9145176864:AAFdWxoXFFWCi9UiXLrcPtjqRilM1qUxbmw")

app = Flask(__name__)

@app.route('/')
def home():
    return "My3dbot работает! 🐝"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я My3dbot 🐝\n"
        "Напиши мне любое слово, например: пчёлка, дракон, машинка — и я сделаю 3D-модель!"
    )

async def make_model(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"Понял! Делаю: {text}... ⏳")
    await update.message.reply_text(
        f"Готово! Вот твоя модель: {text} ✅\n"
        "Пока я делаю тестовую версию, скоро буду делать настоящие STL файлы!"
    )

def run_bot():
    bot_app = ApplicationBuilder().token(TOKEN).build()
    bot_app.add_handler(CommandHandler("start", start))
    bot_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, make_model))
    bot_app.run_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
