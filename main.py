import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")
APP_URL = os.getenv("APP_URL", "https://nn204.github.io/UsernameHunter/")

LETTERS = "abcdefghijklmnopqrstuvwxyz"
DIGITS = "0123456789"


def generate_username(mode="letters"):
    if mode == "letters":
        chars = LETTERS
    elif mode == "numbers":
        chars = LETTERS + DIGITS
    else:
        chars = LETTERS + DIGITS + "_"

    return "".join(random.choices(chars, k=5))


def estimate_value(username):
    score = 0

    if username.isalpha():
        score += 30
    if username.isdigit():
        score += 20
    if len(set(username)) == len(username):
        score += 20
    if username[0] == username[-1]:
        score += 10

    score += random.randint(0, 20)
    return round(score / 10, 1)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🚀 Открыть приложение", web_app=WebAppInfo(url=APP_URL))],
        [InlineKeyboardButton("🔎 Найти имена", callback_data="search")],
    ]
    await update.message.reply_text(
        "Привет! Я UsernameHunter.\n\n"
        "Помогаю генерировать пятисимвольные Telegram-имена.\n"
        "Доступность имён не проверяется, а стоимость — условная оценка.",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mode = context.args[0] if context.args else "letters"
    if mode not in ("letters", "numbers", "underscore"):
        mode = "letters"

    names = [generate_username(mode) for _ in range(10)]
    result = "\n".join(
        f"@{name} — условная оценка ${estimate_value(name)}"
        for name in names
   
