#!/bin/bash
# Скрипт для запуска BJJ Video Mini App

echo "🚀 Запуск BJJ Video Mini App..."
echo ""

# Проверка наличия .env файла
if [ ! -f .env ]; then
    echo "❌ Файл .env не найден!"
    echo "Создайте его с помощью: python create_env.py"
    exit 1
fi

# Проверка виртуального окружения
if [ ! -d "venv" ]; then
    echo "📦 Создание виртуального окружения..."
    python3 -m venv venv
fi

# Активация виртуального окружения
echo "🔧 Активация виртуального окружения..."
source venv/bin/activate

# Установка зависимостей
echo "📥 Установка зависимостей..."
pip install -q -r requirements.txt

echo ""
echo "✅ Все готово!"
echo ""
echo "Для запуска используйте два терминала:"
echo ""
echo "Терминал 1 (API сервер):"
echo "  source venv/bin/activate"
echo "  python app.py"
echo ""
echo "Терминал 2 (Telegram бот):"
echo "  source venv/bin/activate"
echo "  python bot.py"
echo ""

