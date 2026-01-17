#!/bin/bash
# Скрипт для запуска туннеля (localtunnel или cloudflared)

cd "$(dirname "$0")"

PORT=5001

echo "🌐 Запуск туннеля для порта $PORT..."
echo ""

# Проверяем, какой туннель доступен
if command -v lt &> /dev/null; then
    echo "✅ Используем localtunnel"
    echo "📝 Запуск: lt --port $PORT --open"
    echo "⚠️  Примечание: Если требуется пароль, используйте cloudflared"
    echo ""
    lt --port $PORT --open
elif command -v npx &> /dev/null; then
    echo "✅ Используем localtunnel через npx"
    echo "📝 Запуск: npx localtunnel --port $PORT --open"
    echo "⚠️  Примечание: Если требуется пароль, используйте cloudflared"
    echo ""
    npx localtunnel --port $PORT --open
elif [ -f "./cloudflared" ]; then
    echo "✅ Используем cloudflared (локальный)"
    echo "📝 Запуск: ./cloudflared tunnel --url http://localhost:$PORT"
    echo ""
    ./cloudflared tunnel --url http://localhost:$PORT
elif command -v cloudflared &> /dev/null; then
    echo "✅ Используем cloudflared (глобальный)"
    echo "📝 Запуск: cloudflared tunnel --url http://localhost:$PORT"
    echo ""
    cloudflared tunnel --url http://localhost:$PORT
else
    echo "❌ Ошибка: Туннель не установлен!"
    echo ""
    echo "📖 Установите один из вариантов:"
    echo ""
    echo "1. localtunnel:"
    echo "   brew install node"
    echo "   npm install -g localtunnel"
    echo ""
    echo "2. cloudflared:"
    echo "   brew install cloudflare/cloudflare/cloudflared"
    echo ""
    echo "Подробности: см. INSTALL_LOCALTUNNEL.md"
    exit 1
fi
