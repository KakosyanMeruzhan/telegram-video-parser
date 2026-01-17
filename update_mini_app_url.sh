#!/bin/bash
# Скрипт для обновления MINI_APP_URL в .env файле

cd "$(dirname "$0")"

if [ -z "$1" ]; then
    echo "❌ Ошибка: Укажите URL"
    echo ""
    echo "Использование:"
    echo "  bash update_mini_app_url.sh https://your-url.com"
    echo ""
    echo "Пример:"
    echo "  bash update_mini_app_url.sh https://four-towns-battle.loca.lt"
    exit 1
fi

NEW_URL="$1"
ENV_FILE=".env"

# Если файл .env не существует, создаем его на основе env.example
if [ ! -f "$ENV_FILE" ]; then
    echo "📝 Файл .env не найден. Создаю на основе env.example..."
    cp env.example "$ENV_FILE"
    echo "✅ Файл .env создан"
    echo ""
fi

# Обновляем или добавляем MINI_APP_URL
if grep -q "^MINI_APP_URL=" "$ENV_FILE"; then
    # Обновляем существующий URL
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        sed -i '' "s|^MINI_APP_URL=.*|MINI_APP_URL=$NEW_URL|" "$ENV_FILE"
    else
        # Linux
        sed -i "s|^MINI_APP_URL=.*|MINI_APP_URL=$NEW_URL|" "$ENV_FILE"
    fi
    echo "✅ MINI_APP_URL обновлен: $NEW_URL"
else
    # Добавляем новый URL
    echo "" >> "$ENV_FILE"
    echo "MINI_APP_URL=$NEW_URL" >> "$ENV_FILE"
    echo "✅ MINI_APP_URL добавлен: $NEW_URL"
fi

echo ""
echo "📋 Текущий MINI_APP_URL в .env:"
grep "^MINI_APP_URL=" "$ENV_FILE"
