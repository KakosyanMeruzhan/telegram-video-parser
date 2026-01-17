# 🚀 Инструкция по запуску

## Быстрый старт (3 шага)

### Шаг 1: Создайте .env файл

```bash
python create_env.py
```

Или скопируйте шаблон:
```bash
cp env.example .env
# Затем отредактируйте .env и заполните все переменные
```

### Шаг 2: Установите зависимости

```bash
bash start.sh
```

### Шаг 3: Запустите приложение

**Откройте два терминала:**

**Терминал 1 - API сервер:**
```bash
bash start_api.sh
```

**Терминал 2 - Telegram бот:**
```bash
bash start_bot.sh
```

## Что нужно для запуска

### 1. Telegram API ключи
- Получите на https://my.telegram.org/apps
- Нужны: `API_ID` и `API_HASH`

### 2. Telegram Bot Token
- Получите у [@BotFather](https://t.me/BotFather)
- Команда: `/newbot`

### 3. Mini App URL (для разработки)

**Установка туннеля (выберите один вариант):**

#### Вариант A: localtunnel (рекомендуется)
1. Установите Node.js и localtunnel:
   ```bash
   brew install node
   npm install -g localtunnel
   ```
   
2. Запустите туннель:
   ```bash
   cd "Mental_bjj app"
   lt --port 5001
   ```
   
3. Скопируйте URL из терминала (например: `https://xxx-yyy.loca.lt`)

**Или используйте скрипт:**
```bash
bash start_tunnel.sh
```

📖 **Подробная инструкция:** [INSTALL_NODEJS.md](INSTALL_NODEJS.md)

⚠️ **Если требуется пароль:** [FIX_TUNNEL_PASSWORD.md](FIX_TUNNEL_PASSWORD.md)

#### Вариант B: ngrok
⚠️ **Внимание:** ngrok может блокировать некоторые IP-адреса (ERR_NGROK_9040)

1. Зарегистрируйтесь: https://dashboard.ngrok.com/signup
2. Установите authtoken: `ngrok config add-authtoken YOUR_AUTHTOKEN`
3. Запустите: `ngrok http 5001`
4. Скопируйте HTTPS URL

📖 **Альтернативы:** [INSTALL_LOCALTUNNEL.md](INSTALL_LOCALTUNNEL.md)

### 4. Настройте Menu Button
- Откройте [@BotFather](https://t.me/BotFather)
- `/mybots` → выберите бота → "Bot Settings" → "Menu Button"
- Введите URL вашего Mini App

## Проверка работы

1. API сервер должен быть доступен на http://localhost:5001
2. Проверьте здоровье API: `curl http://localhost:5001/api/health`
3. Откройте бота в Telegram и отправьте `/start`
4. Нажмите кнопку "Открыть приложение"

## Структура файлов

```
Mental_bjj app/
├── app.py              # Flask API сервер
├── bot.py              # Telegram бот
├── video_search.py     # Модуль поиска видео
├── start.sh            # Скрипт настройки
├── start_api.sh        # Скрипт запуска API
├── start_bot.sh        # Скрипт запуска бота
├── start_tunnel.sh     # Скрипт запуска туннеля (localtunnel/cloudflared)
├── get_ngrok_url.sh    # Скрипт получения URL из ngrok (legacy)
├── create_env.py       # Создание .env файла
├── env.example         # Шаблон .env
└── requirements.txt    # Зависимости
```

## Дополнительная документация

- [SETUP.md](SETUP.md) - подробная инструкция по настройке
- [QUICKSTART.md](QUICKSTART.md) - краткая инструкция
- [MINI_APP_README.md](MINI_APP_README.md) - полная документация
- [INSTALL_NODEJS.md](INSTALL_NODEJS.md) - установка Node.js и localtunnel
- [INSTALL_LOCALTUNNEL.md](INSTALL_LOCALTUNNEL.md) - альтернативы для ngrok

