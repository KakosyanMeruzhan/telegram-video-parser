#!/bin/bash
# Скрипт для запуска API сервера

cd "$(dirname "$0")"

if [ ! -d "venv" ]; then
    echo "❌ Виртуальное окружение не найдено!"
    echo "Запустите сначала: bash start.sh"
    exit 1
fi

source venv/bin/activate

echo "🌐 Запуск Flask API сервера..."
python app.py

