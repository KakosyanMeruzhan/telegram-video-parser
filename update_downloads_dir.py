#!/usr/bin/env python3
"""
Скрипт для обновления DOWNLOADS_DIR в .env файле
"""

import os
import re
from pathlib import Path

def update_downloads_dir(downloads_path: str):
    """Обновляет или добавляет DOWNLOADS_DIR в .env файле."""
    base_dir = Path(__file__).parent
    env_file = base_dir / '.env'
    
    if not env_file.exists():
        print(f"❌ Файл .env не найден в {base_dir}")
        print("Создайте его с помощью: python create_env.py")
        return False
    
    # Читаем текущий .env файл
    try:
        with open(env_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ Ошибка при чтении .env файла: {e}")
        return False
    
    # Проверяем, существует ли директория
    downloads_dir_path = Path(downloads_path)
    if not downloads_dir_path.exists():
        print(f"📁 Директория не существует, создаю: {downloads_path}")
        try:
            downloads_dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✅ Директория создана: {downloads_path}")
        except Exception as e:
            print(f"❌ Не удалось создать директорию: {e}")
            return False
    
    # Обновляем или добавляем DOWNLOADS_DIR
    pattern = r'^DOWNLOADS_DIR=.*$'
    new_line = f'DOWNLOADS_DIR={downloads_path}'
    
    if re.search(pattern, content, re.MULTILINE):
        # Заменяем существующую строку
        content = re.sub(pattern, new_line, content, flags=re.MULTILINE)
        print(f"✅ Обновлена переменная DOWNLOADS_DIR в .env")
    else:
        # Добавляем новую строку в конец файла
        if not content.endswith('\n'):
            content += '\n'
        content += f'\n# Директория для загрузки видео\n{new_line}\n'
        print(f"✅ Добавлена переменная DOWNLOADS_DIR в .env")
    
    # Записываем обновленный файл
    try:
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ Файл .env успешно обновлен")
        print(f"📁 Видео будут загружаться в: {downloads_path}")
        return True
    except Exception as e:
        print(f"❌ Ошибка при записи .env файла: {e}")
        return False


if __name__ == '__main__':
    downloads_path = '/Volumes/Какосян М.А/downloads'
    print(f"🔄 Обновление DOWNLOADS_DIR на: {downloads_path}")
    print("-" * 60)
    update_downloads_dir(downloads_path)
    print("-" * 60)
    print("\nТеперь запустите парсер видео:")
    print("  python telegram_video_downloader.py")
