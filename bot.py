#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import threading
from flask import Flask
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8630649500:AAHZNyuosIqC5PjZPkMg4vZtxulDbKyOdr8"
app_flask = Flask(__name__)

SCHEDULE = {
    "понедельник": [
        "🏋️ ГИМНАСТИКА", "📖 Разговор о важном",
        "1. алгебра 44", "2. ФК", "3. география 47",
        "4. АЯ 20 / инф 1", "5. РЯ 41", "6. литература 41"
    ],
    "вторник": [
        "🏋️ ГИМНАСТИКА", "1. АЯ 20 / АЯ 40", "2. алгебра 44",
        "3. физика 47", "4. история 48", "5. литература 41", "6. РЯ 41"
    ],
    "среда": [
        "1. история 48", "2. биология 26", "3. геометрия 47",
        "4. АЯ 40 / инф 1", "5. ВиС 28", "6. география 28"
    ],
    "четверг": [
        "🏋️ ГИМНАСТИКА", "📖 Россия – мои горизонты",
        "1. геометрия 47", "2. история 48", "3. алгебра 44",
        "4. музыка 33", "", "📌 Вопросы:",
        "• Какой город в России назван?",
        "• Что такое география?",
        "• Что такое история?",
        "• Какие виды истории?"
    ],
    "пятница": [
        "1. РЯ 41", "2. АЯ 20 / АЯ 40", "3. алгебра 44",
        "4. труд КТех / дом", "5. ФК", "6. труд КТех / дом"
    ],
    "суббота": [
        "1. ИЗО 38", "2. физика 47", "3. геометрия 47",
        "4. УК пр. РЯ 41", "5. ФК", "6. РЯ 41"
    ]
}

def get_keyboard():
    buttons = [["понедельник", "вторник"], ["среда", "четверг"], ["пятница", "суббота"]]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📅 Привет! Я бот расписания 7В класса.\nНажми на кнопку с днём или напиши его название.",
        reply_markup=get_keyboard()
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()
    if text in SCHEDULE:
        response = f"📚 *{text.capitalize()}*:\n" + "\n".join(SCHEDULE[text])
        await update.message.reply_text(response, parse_mode="Markdown")
    else:
        await update.message.reply_text("Напиши день недели: понедельник, вторник...")

def run_bot():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Бот запущен")
    app.run_polling()

@app_flask.route('/')
def index():
    return "Бот работает"

def main():
    threading.Thread(target=run_bot).start()
    port = int(os.environ.get("PORT", 8080))
    app_flask.run(host='0.0.0.0', port=port)

if __name__ == "__main__":
    main()
