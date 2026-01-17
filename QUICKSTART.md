# Быстрый старт - BJJ Video Mini App

## Шаг 1: Настройка .env файла

Создайте файл `.env` на основе шаблона:

```bash
# Вариант 1: Использовать скрипт (рекомендуется)
python create_env.py

# Вариант 2: Скопировать шаблон вручную
cp .env.example .env
# Затем отредактируйте .env и заполните все переменные
```

Необходимые переменные в `.env`:
```env
API_ID=your_api_id_here
API_HASH=your_api_hash_here
CHANNEL_USERNAME=your_channel_username
BOT_TOKEN=your_bot_token_here
MINI_APP_URL=https://your-domain.com
PORT=5001
FLASK_DEBUG=False
```

**Как получить BOT_TOKEN:**
1. Откройте [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте `/newbot`
3. Следуйте инструкциям
4. Скопируйте токен

**Для локальной разработки (ngrok):**
1. Зарегистрируйтесь на https://dashboard.ngrok.com/signup
2. Получите authtoken: https://dashboard.ngrok.com/get-started/your-authtoken
3. Установите authtoken:
   ```bash
   ngrok config add-authtoken YOUR_AUTHTOKEN
   ```
4. Запустите ngrok:
   ```bash
   ngrok http 5001
   ```
5. Скопируйте HTTPS URL (например: https://abc123.ngrok.io)
6. Добавьте его в .env как MINI_APP_URL

## Шаг 3: Настройка Menu Button в BotFather

1. Откройте [@BotFather](https://t.me/BotFather)
2. Отправьте `/mybots`
3. Выберите вашего бота
4. Выберите "Bot Settings" → "Menu Button"
5. Введите URL вашего Mini App

## Шаг 4: Установка зависимостей и запуск

### Вариант 1: Автоматическая настройка (рекомендуется)

```bash
# Создание виртуального окружения и установка зависимостей
bash start.sh
```

Затем в двух разных терминалах:

**Терминал 1 - API сервер:**
```bash
bash start_api.sh
```

**Терминал 2 - Telegram бот:**
```bash
bash start_bot.sh
```

### Вариант 2: Ручная настройка

```bash
# Создание виртуального окружения
python3 -m venv venv

# Активация виртуального окружения
source venv/bin/activate  # macOS/Linux
# или
venv\Scripts\activate  # Windows

# Установка зависимостей
pip install -r requirements.txt

# Запуск API сервера (терминал 1)
python app.py

# Запуск бота (терминал 2)
python bot.py
```

## Шаг 5: Использование

1. Откройте вашего бота в Telegram
2. Отправьте `/start`
3. Нажмите кнопку "Открыть приложение"

Готово! 🎉

## Подробная документация

См. [MINI_APP_README.md](MINI_APP_README.md) для полной документации.

