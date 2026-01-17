# Mental BJJ App - Telegram Mini App

Telegram Mini App для поиска и просмотра видео с техниками бразильского джиу-джитсу из Telegram канала.

## 🚀 Быстрый старт

1. **Создайте .env файл:**
   ```bash
   python create_env.py
   ```

2. **Установите зависимости:**
   ```bash
   bash start.sh
   ```

3. **Запустите приложение:**
   - Терминал 1: `bash start_api.sh`
   - Терминал 2: `bash start_bot.sh`

Подробные инструкции: [LAUNCH.md](LAUNCH.md)

## Структура проекта

```
Mental_bjj app/
├── app.py                    # Flask API сервер
├── bot.py                    # Telegram бот
├── video_search.py          # Модуль поиска видео
├── telegram_video_downloader.py  # Утилита для скачивания видео
├── templates/
│   └── index.html           # Frontend Mini App
├── static/
│   ├── css/
│   │   └── style.css        # Стили
│   └── js/
│       └── app.js           # JavaScript логика
├── requirements.txt          # Зависимости
├── QUICKSTART.md            # Краткая инструкция
└── MINI_APP_README.md       # Полная документация
```

## Основные компоненты

- **Telegram Bot** - обрабатывает команды и запускает Mini App
- **Flask API** - предоставляет API для поиска видео
- **Video Search Module** - поиск видео в Telegram канале
- **Frontend Mini App** - веб-интерфейс для пользователей

## Установка

```bash
pip install -r requirements.txt
```

## Настройка

1. Создайте файл `.env` с необходимыми переменными (см. QUICKSTART.md)
2. Получите токен бота у [@BotFather](https://t.me/BotFather)
3. Настройте Menu Button в BotFather

## Запуск

```bash
# Терминал 1 - API сервер
python app.py

# Терминал 2 - Telegram бот
python bot.py
```

## 📚 Документация

- [LAUNCH.md](LAUNCH.md) - инструкция по запуску (начните отсюда!)
- [SETUP.md](SETUP.md) - подробная инструкция по настройке
- [QUICKSTART.md](QUICKSTART.md) - краткая инструкция
- [MINI_APP_README.md](MINI_APP_README.md) - полная документация

## 🛠 Скрипты

- `start.sh` - автоматическая настройка (создание venv и установка зависимостей)
- `start_api.sh` - запуск Flask API сервера
- `start_bot.sh` - запуск Telegram бота
- `create_env.py` - интерактивное создание .env файла

