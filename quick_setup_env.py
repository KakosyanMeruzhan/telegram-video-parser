#!/usr/bin/env python3
"""
Быстрая настройка .env файла для парсера видео
"""

import os
import re
from pathlib import Path

def update_env_file():
    """Обновляет только необходимые поля для парсера видео в .env файле."""
    base_dir = Path(__file__).parent
    env_file = base_dir / '.env'
    
    if not env_file.exists():
        print("❌ Файл .env не найден!")
        print("Создайте его с помощью: python create_env.py")
        return False
    
    # Читаем текущий файл
    try:
        with open(env_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ Ошибка при чтении .env: {e}")
        return False
    
    print("=" * 60)
    print("Настройка .env для парсера видео")
    print("=" * 60)
    print("\nВведите ваши Telegram API данные:")
    print("(Получите на https://my.telegram.org/apps)\n")
    
    # Запрашиваем данные
    api_id = input("API_ID (число): ").strip()
    api_hash = input("API_HASH (строка): ").strip()
    channel_username = input("CHANNEL_USERNAME (без @): ").strip()
    
    if not api_id or not api_hash or not channel_username:
        print("\n❌ Все поля обязательны!")
        return False
    
    # Проверяем, что API_ID - число
    try:
        int(api_id)
    except ValueError:
        print("\n❌ API_ID должен быть числом!")
        return False
    
    # Убираем @ из username, если есть
    if channel_username.startswith('@'):
        channel_username = channel_username[1:]
    
    # Обновляем значения
    content = re.sub(r'^API_ID=.*$', f'API_ID={api_id}', content, flags=re.MULTILINE)
    content = re.sub(r'^API_HASH=.*$', f'API_HASH={api_hash}', content, flags=re.MULTILINE)
    content = re.sub(r'^CHANNEL_USERNAME=.*$', f'CHANNEL_USERNAME={channel_username}', content, flags=re.MULTILINE)
    
    # Сохраняем
    try:
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print("\n✅ .env файл успешно обновлен!")
        print("\nТеперь можно запустить парсер:")
        print("  python telegram_video_downloader.py")
        return True
    except Exception as e:
        print(f"\n❌ Ошибка при записи .env: {e}")
        return False


if __name__ == '__main__':
    update_env_file()
