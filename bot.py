import os
import logging
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Логирование
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.environ.get('BOT_TOKEN')

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Привет! Я твой ассистент по лизингу в Беларуси. Введи /help чтобы узнать команды.")

# /help
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "Доступные команды:\n"
        "/вопрос <текст> — задать вопрос по лизингу/налогам\n"
        "/встреча YYYY-MM-DD HH:MM ТЕМА — добавить встречу\n"
        "/закон — кратко по законодательству РБ\n"
        "/мотивация — советы по мотивации\n"
        "/обучение — советы по обучению сотрудников\n"
    )
    await update.message.reply_text(text)

# /вопрос
async def question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args) if context.args else None
    if not text:
        await update.message.reply_text("Использование: /вопрос <текст вопроса>")
        return
    reply = f"Принял вопрос: {text}\nЯ подготовлю ответ (демо)."
    await update.message.reply_text(reply)

# /встреча
async def meeting(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 3:
        await update.message.reply_text("Формат: /встреча YYYY-MM-DD HH:MM ТЕМА")
        return
    date_str = context.args[0]
    time_str = context.args[1]
    topic = " ".join(context.args[2:])
    try:
        dt = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
        await update.message.reply_text(f"✅ Встреча добавлена:\n{dt.strftime('%Y-%m-%d %H:%M')}\nТема: {topic}")
    except Exception as e:
        await update.message.reply_text("Ошибка формата даты/времени. Пример: /встреча 2025-09-20 15:00 Совещание")

# /закон
async def law(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("⚖️ Кратко: держу в курсе изменений в лизинге, НДС и пошлинах в РБ (демо).")

# /мотивация
async def motivation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tips = [
        "🎯 Ставьте достижимые цели.",
        "👏 Хвалите сотрудников публично.",
        "💡 Давайте возможность для роста."
    ]
    await update.message.reply_text("\n".join(tips))

# /обучение
async def training(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tips = [
        "📚 Проводите еженедельные тренинги.",
        "🤝 Делайте ролевые игры с сотрудниками.",
        "🎯 Давайте маленькие KPI и давайте обратную связь."
    ]
    await update.message.reply_text("\n".join(tips))

def run_bot():
    if not TOKEN:
        logger.error("BOT_TOKEN не задан.")
        return
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("вопрос", question))
    app.add_handler(CommandHandler("встреча", meeting))
    app.add_handler(CommandHandler("закон", law))
    app.add_handler(CommandHandler("мотивация", motivation))
    app.add_handler(CommandHandler("обучение", training))

    logger.info("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    run_bot()
