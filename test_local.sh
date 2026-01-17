#!/bin/bash
# Скрипт для локального тестирования приложения

cd "$(dirname "$0")"

echo "🧪 Локальное тестирование BJJ Video Mini App"
echo "=============================================="
echo ""

# Проверка виртуального окружения
if [ ! -d "venv" ]; then
    echo "❌ Виртуальное окружение не найдено!"
    echo "Запустите: bash start.sh"
    exit 1
fi

# Проверка .env файла
if [ ! -f ".env" ]; then
    echo "❌ Файл .env не найден!"
    echo "Создайте его с помощью: python create_env.py"
    exit 1
fi

echo "✅ Виртуальное окружение найдено"
echo "✅ Файл .env найден"
echo ""

# Функция для тестирования API
test_api() {
    local endpoint=$1
    local description=$2
    local method=${3:-GET}
    
    echo "📡 Тест: $description"
    echo "   URL: http://localhost:5001$endpoint"
    
    if [ "$method" = "GET" ]; then
        response=$(curl -s -w "\nHTTP_CODE:%{http_code}" "http://localhost:5001$endpoint" 2>&1)
    else
        response=$(curl -s -w "\nHTTP_CODE:%{http_code}" -X "$method" "http://localhost:5001$endpoint" 2>&1)
    fi
    
    http_code=$(echo "$response" | grep "HTTP_CODE" | cut -d: -f2)
    body=$(echo "$response" | sed '/HTTP_CODE/d')
    
    if [ "$http_code" = "200" ] || [ "$http_code" = "400" ]; then
        echo "   ✅ HTTP $http_code"
        echo "   📄 Ответ: $(echo "$body" | head -c 100)..."
    else
        echo "   ❌ HTTP $http_code"
        echo "   📄 Ответ: $body"
    fi
    echo ""
}

# Проверка, запущен ли сервер
echo "🔍 Проверка, запущен ли API сервер..."
if ! curl -s http://localhost:5001/api/health > /dev/null 2>&1; then
    echo "❌ API сервер не запущен на порту 5001"
    echo ""
    echo "Запустите API сервер в отдельном терминале:"
    echo "  cd \"$(pwd)\""
    echo "  venv/bin/python app.py"
    echo ""
    echo "Или используйте:"
    echo "  bash start_api.sh"
    echo ""
    exit 1
fi

echo "✅ API сервер запущен"
echo ""

# Тестирование эндпоинтов
echo "🧪 Тестирование API эндпоинтов:"
echo ""

test_api "/api/health" "Проверка здоровья API"
test_api "/api/categories" "Получение списка категорий"
test_api "/api/videos?limit=5" "Получение последних видео (limit=5)"
test_api "/api/search?q=test" "Поиск видео по запросу 'test'"
test_api "/api/search" "Поиск без параметра q (должна быть ошибка 400)"

echo "✅ Тестирование завершено!"
echo ""
echo "🌐 Откройте в браузере: http://localhost:5001"
echo "   Для тестирования веб-интерфейса"
