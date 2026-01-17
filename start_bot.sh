#!/bin/bash
# Скрипт для запуска Telegram бота

cd "$(dirname "$0")"

if [ ! -d "venv" ]; then
    echo "❌ Виртуальное окружение не найдено!"
    echo "Запустите сначала: bash start.sh"
    exit 1
fi

source venv/bin/activate

echo "🤖 Запуск Telegram бота..."
python bot.py

