#!/usr/bin/env python3
"""
Telegram Bot for BJJ Video Mini App
Telegram бот для запуска Mini App.
"""

import os
import logging
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
MINI_APP_URL = os.getenv('MINI_APP_URL', 'https://your-domain.com')

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start."""
    user = update.effective_user
    welcome_message = (
        f"Привет, {user.first_name}! 👋\n\n"
        "Добро пожаловать в приложение для поиска видео с техниками BJJ!\n\n"
        "Здесь вы можете:\n"
        "• Искать видео по тексту\n"
        "• Фильтровать по категориям (хештегам)\n"
        "• Просматривать последние видео\n\n"
        "Нажмите кнопку ниже, чтобы открыть приложение:"
    )
    
    # Создаем кнопку для открытия Mini App
    keyboard = [
        [InlineKeyboardButton(
            "🎬 Открыть приложение",
            web_app=WebAppInfo(url=MINI_APP_URL)
        )]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        welcome_message,
        reply_markup=reply_markup
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help."""
    help_message = (
        "📚 Справка по использованию бота:\n\n"
        "/start - Начать работу с ботом\n"
        "/help - Показать эту справку\n\n"
        "В приложении вы можете:\n"
        "• Использовать поисковую строку для поиска видео\n"
        "• Выбирать категории из списка хештегов\n"
        "• Просматривать последние видео из канала\n"
        "• Открывать видео для просмотра в Telegram"
    )
    
    await update.message.reply_text(help_message)


def main():
    """Запуск бота."""
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN не найден в .env файле")
        logger.error("Получите токен у @BotFather в Telegram")
        return
    
    # Создаем приложение
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    
    logger.info("Бот запущен...")
    
    # Запускаем бота
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()

