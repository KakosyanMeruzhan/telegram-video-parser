# Инструкция по настройке проекта

## Быстрая настройка

### 1. Создание .env файла

```bash
python create_env.py
```

Скрипт попросит ввести:
- `API_ID` и `API_HASH` - получите на https://my.telegram.org/apps
- `CHANNEL_USERNAME` - username вашего Telegram канала (без @)
- `BOT_TOKEN` - получите у [@BotFather](https://t.me/BotFather)
- `MINI_APP_URL` - URL вашего Mini App (для разработки используйте ngrok)

### 2. Установка зависимостей

```bash
bash start.sh
```

Этот скрипт:
- Создаст виртуальное окружение (если его нет)
- Установит все необходимые зависимости

### 3. Запуск приложения

Откройте **два терминала**:

**Терминал 1 - API сервер:**
```bash
bash start_api.sh
```

**Терминал 2 - Telegram бот:**
```bash
bash start_bot.sh
```

## Получение необходимых данных

### Telegram API ключи (API_ID, API_HASH)

1. Перейдите на https://my.telegram.org/apps
2. Войдите используя ваш номер телефона
3. Заполните форму для создания приложения
4. Скопируйте `api_id` и `api_hash`

### Telegram Bot Token

1. Откройте [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте команду `/newbot`
3. Следуйте инструкциям для создания бота
4. Скопируйте полученный токен

### Mini App URL (для разработки)

1. Установите ngrok: https://ngrok.com/download
2. **Настройте аутентификацию ngrok:**
   - Зарегистрируйтесь на https://dashboard.ngrok.com/signup (бесплатно)
   - После регистрации перейдите на https://dashboard.ngrok.com/get-started/your-authtoken
   - Скопируйте ваш authtoken
   - Установите authtoken в терминале:
     ```bash
     ngrok config add-authtoken YOUR_AUTHTOKEN_HERE
     ```
   - Проверьте, что аутентификация прошла успешно
3. Запустите ngrok:
   ```bash
   ngrok http 5001
   ```

4. **Получите HTTPS URL одним из способов:**
   
   **Способ 1: Автоматически (рекомендуется)**
   ```bash
   cd "Mental_bjj app"
   bash get_ngrok_url.sh
   ```
   Или из любой директории:
   ```bash
   bash "Mental_bjj app/get_ngrok_url.sh"
   ```
   Скрипт автоматически получит URL и покажет его
   
   **Способ 2: Из терминала**
   - После запуска ngrok в терминале вы увидите:
     ```
     Forwarding  https://abc123.ngrok.io -> http://localhost:5001
     ```
   - Скопируйте HTTPS URL (https://abc123.ngrok.io)
   
   **Способ 3: Через веб-интерфейс**
   - Откройте в браузере: http://localhost:4040
   - На странице будет показан активный туннель и его URL
   - Скопируйте HTTPS URL

5. Добавьте скопированный URL в `.env` как `MINI_APP_URL`

### Настройка Menu Button в BotFather

1. Откройте [@BotFather](https://t.me/BotFather)
2. Отправьте `/mybots`
3. Выберите вашего бота
4. Выберите "Bot Settings" → "Menu Button"
5. Выберите "Configure Menu Button"
6. Введите текст кнопки (например: "Открыть приложение")
7. Введите URL вашего Mini App

## Проверка работы

1. Убедитесь, что API сервер запущен и отвечает:
   ```bash
   curl http://localhost:5001/api/health
   ```

2. Откройте вашего бота в Telegram
3. Отправьте команду `/start`
4. Нажмите кнопку "Открыть приложение"
5. Mini App должен открыться в Telegram

## Устранение проблем

### Бот не отвечает
- Проверьте, что `BOT_TOKEN` указан правильно в `.env`
- Убедитесь, что бот запущен (`python bot.py`)

### Mini App не открывается
- Проверьте, что `MINI_APP_URL` указан правильно
- Убедитесь, что URL доступен и использует HTTPS
- Проверьте настройки Menu Button в BotFather
- Убедитесь, что API сервер запущен

### Ошибки при поиске видео
- Проверьте, что `CHANNEL_USERNAME` указан правильно (без @)
- Убедитесь, что канал публичный
- Проверьте, что API_ID и API_HASH указаны правильно

### Ошибка аутентификации ngrok (ERR_NGROK_4018)
- Убедитесь, что вы зарегистрировались на https://dashboard.ngrok.com/signup
- Получите ваш authtoken на https://dashboard.ngrok.com/get-started/your-authtoken
- Установите authtoken командой:
  ```bash
  ngrok config add-authtoken YOUR_AUTHTOKEN_HERE
  ```
- После установки authtoken попробуйте запустить ngrok снова:
  ```bash
  ngrok http 5001
  ```

## Дополнительная информация

- [QUICKSTART.md](QUICKSTART.md) - краткая инструкция
- [MINI_APP_README.md](MINI_APP_README.md) - полная документация

