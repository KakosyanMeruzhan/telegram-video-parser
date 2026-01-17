# BJJ Video Mini App - Инструкция по настройке

Telegram Mini App для поиска и просмотра видео с техниками BJJ из Telegram канала.

## Структура проекта

```
Telegram_parser/
├── bot.py                    # Telegram бот
├── app.py                    # Flask API сервер
├── video_search.py          # Модуль поиска видео
├── templates/
│   └── index.html           # Frontend Mini App
├── static/
│   ├── css/
│   │   └── style.css        # Стили
│   └── js/
│       └── app.js           # JavaScript логика
└── requirements.txt          # Зависимости
```

## Установка

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Настройка .env файла

Добавьте в файл `.env` следующие переменные:

```env
# Существующие переменные
API_ID=your_api_id
API_HASH=your_api_hash
CHANNEL_USERNAME=your_channel_username

# Новые переменные для Mini App
BOT_TOKEN=your_bot_token
MINI_APP_URL=https://your-domain.com
PORT=5001
FLASK_DEBUG=False
```

### 3. Получение токена бота

1. Откройте Telegram и найдите бота [@BotFather](https://t.me/BotFather)
2. Отправьте команду `/newbot`
3. Следуйте инструкциям для создания бота
4. Скопируйте полученный токен и добавьте его в `.env` как `BOT_TOKEN`

### 4. Настройка Mini App URL

Для разработки локально можно использовать ngrok:

```bash
# Установите ngrok (если еще не установлен)
# macOS: brew install ngrok
# Linux: скачайте с https://ngrok.com/

# Запустите ngrok
ngrok http 5001
```

Скопируйте HTTPS URL (например, `https://abc123.ngrok.io`) и добавьте в `.env` как `MINI_APP_URL`.

**Важно**: Для продакшена используйте публичный домен с HTTPS.

### 5. Настройка бота в BotFather

1. Откройте [@BotFather](https://t.me/BotFather)
2. Отправьте команду `/mybots`
3. Выберите вашего бота
4. Выберите "Bot Settings" → "Menu Button"
5. Выберите "Configure Menu Button"
6. Введите текст кнопки (например, "Открыть приложение")
7. Введите URL вашего Mini App (из шага 4)

## Запуск

### Запуск API сервера

```bash
python app.py
```

Сервер запустится на `http://localhost:5001` (или порт, указанный в `PORT`).

### Запуск Telegram бота

В отдельном терминале:

```bash
python bot.py
```

## Использование

1. Откройте вашего бота в Telegram
2. Отправьте команду `/start`
3. Нажмите кнопку "Открыть приложение"
4. В Mini App вы можете:
   - Искать видео по тексту
   - Фильтровать по категориям (хештегам)
   - Просматривать последние видео
   - Открывать видео для просмотра в Telegram

## API Endpoints

### GET /api/search
Поиск видео по текстовому запросу.

**Параметры:**
- `q` (обязательный) - текст для поиска
- `limit` (опционально) - максимальное количество результатов (по умолчанию 50)

**Пример:**
```
GET /api/search?q=guard&limit=20
```

### GET /api/categories
Получение списка всех категорий (хештегов).

**Пример:**
```
GET /api/categories
```

### GET /api/videos
Получение списка видео.

**Параметры:**
- `category` (опционально) - фильтр по категории (хештегу)
- `limit` (опционально) - максимальное количество результатов (по умолчанию 20)
- `recent` (опционально) - если true, возвращает последние видео (по умолчанию true)

**Примеры:**
```
GET /api/videos?recent=true&limit=20
GET /api/videos?category=#guard&limit=10
```

### GET /api/health
Проверка здоровья API.

## Развертывание в продакшене

### Вариант 1: Использование VPS

1. Загрузите код на сервер
2. Установите зависимости
3. Настройте `.env` файл
4. Используйте systemd или supervisor для запуска процессов
5. Настройте nginx как reverse proxy
6. Настройте SSL сертификат (Let's Encrypt)

### Вариант 2: Использование облачных платформ

- **Heroku**: Используйте Procfile для запуска обоих процессов
- **Railway**: Настройте два сервиса (bot и API)
- **DigitalOcean App Platform**: Создайте два компонента

### Пример systemd сервиса для API

Создайте файл `/etc/systemd/system/bjj-api.service`:

```ini
[Unit]
Description=BJJ Video Mini App API
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/path/to/Telegram_parser
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/python app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### Пример systemd сервиса для бота

Создайте файл `/etc/systemd/system/bjj-bot.service`:

```ini
[Unit]
Description=BJJ Video Mini App Bot
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/path/to/Telegram_parser
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/python bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Запуск сервисов:

```bash
sudo systemctl enable bjj-api
sudo systemctl enable bjj-bot
sudo systemctl start bjj-api
sudo systemctl start bjj-bot
```

## Устранение проблем

### Бот не отвечает

- Проверьте, что `BOT_TOKEN` указан правильно в `.env`
- Убедитесь, что бот запущен (`python bot.py`)
- Проверьте логи на наличие ошибок

### Mini App не открывается

- Проверьте, что `MINI_APP_URL` указан правильно в `.env`
- Убедитесь, что URL доступен и использует HTTPS
- Проверьте настройки Menu Button в BotFather
- Убедитесь, что API сервер запущен

### Ошибки при поиске видео

- Проверьте, что `CHANNEL_USERNAME` указан правильно (без @)
- Убедитесь, что канал публичный
- Проверьте, что API_ID и API_HASH указаны правильно
- Проверьте логи на наличие ошибок

### Проблемы с подключением к Telegram

- Убедитесь, что файл сессии существует (создается автоматически)
- При необходимости удалите файл `*.session` и переавторизуйтесь
- Проверьте, что API_ID и API_HASH указаны правильно

## Дополнительные возможности

### Кэширование результатов

Для улучшения производительности можно добавить кэширование результатов поиска. Используйте библиотеку `cachetools`:

```python
from cachetools import TTLCache

cache = TTLCache(maxsize=100, ttl=3600)  # Кэш на 1 час
```

### Rate Limiting

Для защиты от злоупотреблений добавьте rate limiting:

```python
from flask_limiter import Limiter

limiter = Limiter(
    app=app,
    key_func=lambda: request.remote_addr
)

@app.route('/api/search')
@limiter.limit("10 per minute")
def search_videos():
    # ...
```

## Лицензия

Этот проект создан для личного использования.

