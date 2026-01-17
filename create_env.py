#!/usr/bin/env python3
"""
Вспомогательный скрипт для создания файла .env
"""

import os
from pathlib import Path

def create_env_file():
    """Создает файл .env с шаблоном для заполнения."""
    base_dir = Path(__file__).parent
    env_file = base_dir / '.env'
    
    if env_file.exists():
        response = input(f"Файл .env уже существует. Перезаписать? (y/n): ")
        if response.lower() != 'y':
            print("Отменено.")
            return
    
    print("\n" + "="*50)
    print("Создание файла .env для BJJ Video Mini App")
    print("="*50)
    print("\nВведите ваши данные:")
    print("(Если у вас еще нет ключей, следуйте инструкциям в README.md)\n")
    
    api_id = input("API_ID (число): ").strip()
    api_hash = input("API_HASH (строка): ").strip()
    channel_username = input("CHANNEL_USERNAME (без @): ").strip()
    
    print("\n" + "-"*50)
    print("Настройки для Telegram бота и Mini App:")
    print("-"*50)
    bot_token = input("BOT_TOKEN (получите у @BotFather): ").strip()
    mini_app_url = input("MINI_APP_URL (для разработки используйте ngrok, например: https://abc123.ngrok.io): ").strip()
    
    print("\n" + "-"*50)
    print("Директория для загрузки видео (опционально):")
    print("-"*50)
    print("Оставьте пустым для использования папки downloads в текущей директории")
    print("Или укажите путь к съемному диску, например: /Volumes/Какосян М.А/bjj_videos")
    downloads_dir = input("DOWNLOADS_DIR (путь или Enter для пропуска): ").strip()
    
    if not api_id or not api_hash or not channel_username:
        print("\nОшибка: API_ID, API_HASH и CHANNEL_USERNAME обязательны!")
        return
    
    if not bot_token:
        print("\n⚠ Предупреждение: BOT_TOKEN не указан. Бот не будет работать.")
        print("Вы можете добавить его позже в файл .env")
    
    if not mini_app_url:
        print("\n⚠ Предупреждение: MINI_APP_URL не указан.")
        print("Для локальной разработки используйте ngrok: ngrok http 5001")
        mini_app_url = "https://your-domain.com"
    
    try:
        int(api_id)  # Проверяем, что API_ID - число
    except ValueError:
        print("\nОшибка: API_ID должен быть числом!")
        return
    
    # Убираем @ из username, если пользователь его указал
    if channel_username.startswith('@'):
        channel_username = channel_username[1:]
    
    # Создаем содержимое файла
    downloads_dir_line = f"DOWNLOADS_DIR={downloads_dir}\n" if downloads_dir else ""
    env_content = f"""API_ID={api_id}
API_HASH={api_hash}
CHANNEL_USERNAME={channel_username}
BOT_TOKEN={bot_token}
MINI_APP_URL={mini_app_url}
PORT=5001
FLASK_DEBUG=False
{downloads_dir_line}"""
    
    # Записываем файл
    try:
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(env_content)
        print(f"\n✓ Файл .env успешно создан в {env_file}")
        print("\nТеперь вы можете:")
        print("  1. Установить зависимости: pip install -r requirements.txt")
        print("  2. Запустить API сервер: python app.py")
        print("  3. Запустить бота: python bot.py")
    except Exception as e:
        print(f"\nОшибка при создании файла: {e}")


if __name__ == '__main__':
    create_env_file()

