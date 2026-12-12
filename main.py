import os
import random

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
APP_URL = os.getenv(
    "APP_URL",
    "https://nn204.github.io/UsernameHunter/"
)

LETTERS = "abcdefghijklmnopqrstuvwxyz"
DIGITS = "0123456789"


def generate_username(mode):
    if mode == "letters":
        chars = LETTERS
    elif mode == "numbers":
        chars = LETTERS + DIGITS
    else:
        chars = LETTERS + DIGITS + "_"

    return "".join(random.choices(chars, k=5))


def estimate_value(name):
    score = 0

    if name.isalpha():
        score += 30

    if len(set(name)) == len(name):
        score += 20

    score += random.randint(0, 50)

    return round(score / 10, 1)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[
        InlineKeyboardButton(
            "🚀 Открыть приложение",
            web_app=WebAppInfo(url=APP_URL)
        )
    ]]

    await update.message.reply_text(
        "Привет! Я UsernameHunter.\n"
        "Генерирую пятисимвольные имена Telegram.\n"
        "Доступность и реальная стоимость не проверяются.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def search_mode(update, mode):
    names = [generate_username(mode) for _ in range(10)]

    result = "\n".join(
        f"@{name} — условная оценка ${estimate_value(name)}"
        for name in names
    )

    await update.message.reply_text(
        "🔎 Результаты генерации:\n\n"
        + result
        + "\n\n⚠️ Доступность не проверена."
    )


async def search(update, context):
    await search_mode(update, "letters")


async def letters(update, context):
    await search_mode(update, "letters")


async def numbers(update, context):
    await search_mode(update, "numbers")


async def underscore(update, context):
    await search_mode(update, "underscore")


async def top(update, context):
    await search_mode(update, "numbers")


async def favorites(update, context):
    await update.message.reply_text(
        "Избранное пока доступно только в Mini App."
    )


async def app_command(update, context):
    keyboard = [[
        InlineKeyboardButton(
            "🚀 Открыть UsernameHunter",
            web_app=WebAppInfo(url=APP_URL)
        )
    ]]

    await update.message.reply_text(
        "Открой приложение:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def help_command(update, context):
    await update.message.reply_text(
        "/start — главное меню\n"
        "/search — генерация имён\n"
        "/letters — только буквы\n"
        "/numbers — буквы и цифры\n"
        "/underscore — с подчёркиванием\n"
        "/top — подборка\n"
        "/favorites — избранное\n"
        "/app — открыть приложение\n"
        "/help — помощь"
    )


def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("search", search))
    app.add_handler(CommandHandler("letters", letters))
    app.add_handler(CommandHandler("numbers", numbers))
    app.add_handler(CommandHandler("underscore", underscore))
    app.add_handler(CommandHandler("top", top))
    app.add_handler(CommandHandler("favorites", favorites))
    app.add_handler(CommandHandler("app", app_command))
    app.add_handler(CommandHandler("help", help_command))

    app.run_polling()


if __name__ == "__main__":
    import asyncio
    asyncio.set_event_loop(asyncio.new_event_loop())
    main()
