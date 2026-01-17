#!/usr/bin/env python3
"""
Telegram Video Downloader
Автоматический скрипт для скачивания всех видео из публичного Telegram-канала.
"""

import os
import sys
import re
import logging
import time
import asyncio
from datetime import datetime
from pathlib import Path
from typing import Optional, List

from telethon import TelegramClient, errors
from dotenv import load_dotenv
from tqdm import tqdm


# Загрузка переменных окружения
load_dotenv()

# Конфигурация
API_ID = os.getenv('API_ID')
API_HASH = os.getenv('API_HASH')
CHANNEL_USERNAME = os.getenv('CHANNEL_USERNAME')

# Директории
BASE_DIR = Path(__file__).parent
# Если указан путь к съемному диску в переменной окружения, используем его
# Иначе используем папку downloads в текущей директории
custom_downloads_path = os.getenv('DOWNLOADS_DIR')
if custom_downloads_path:
    DOWNLOADS_DIR = Path(custom_downloads_path)
else:
    DOWNLOADS_DIR = BASE_DIR / 'downloads'
DOWNLOADS_DIR.mkdir(parents=True, exist_ok=True)

# Настройка логирования
LOG_FILE = BASE_DIR / 'download.log'
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def validate_configuration() -> bool:
    """Проверяет наличие всех необходимых конфигурационных параметров."""
    if not API_ID:
        logger.error("API_ID не найден в .env файле")
        return False
    if not API_HASH:
        logger.error("API_HASH не найден в .env файле")
        return False
    if not CHANNEL_USERNAME:
        logger.error("CHANNEL_USERNAME не найден в .env файле")
        return False
    
    try:
        api_id_int = int(API_ID)
    except ValueError:
        logger.error("API_ID должен быть числом")
        return False
    
    return True


def sanitize_filename(filename: str) -> str:
    """Очищает имя файла от недопустимых символов."""
    # Удаляем недопустимые символы для имен файлов
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    # Заменяем множественные пробелы на один
    filename = re.sub(r'\s+', ' ', filename)
    # Убираем пробелы в начале и конце
    filename = filename.strip()
    # Ограничиваем длину имени файла
    if len(filename) > 200:
        filename = filename[:200]
    return filename


def extract_hashtags(message) -> List[str]:
    """Извлекает хештеги из сообщения."""
    hashtags = []
    
    if not message.message:
        return hashtags
    
    # Способ 1: Извлекаем через entities (если доступны)
    if hasattr(message, 'entities') and message.entities:
        for entity in message.entities:
            # Проверяем, является ли entity хештегом
            entity_type = type(entity).__name__
            is_hashtag = 'Hashtag' in entity_type
            
            if is_hashtag and hasattr(entity, 'offset') and hasattr(entity, 'length'):
                # Извлекаем текст хештега по индексам
                start = entity.offset
                end = start + entity.length
                hashtag_text = message.message[start:end]
                if hashtag_text.startswith('#'):
                    hashtags.append(hashtag_text)
    
    # Способ 2: Регулярное выражение (fallback, если entities не работают или не найдены)
    if not hashtags:
        # Ищем все хештеги в тексте (включая кириллицу и другие символы)
        hashtag_pattern = r'#[\w\u0400-\u04FF]+'
        found_hashtags = re.findall(hashtag_pattern, message.message)
        hashtags = found_hashtags
    
    return hashtags


def generate_video_filename(message, video_index: int) -> str:
    """Генерирует понятное имя файла для видео."""
    # Получаем дату сообщения
    message_date = message.date
    date_str = message_date.strftime('%Y-%m-%d')
    
    # Извлекаем хештеги из сообщения
    description = ""
    hashtags = extract_hashtags(message)
    
    if hashtags:
        # Объединяем хештеги в строку (без символа # для читаемости, или с ним)
        hashtags_str = "_".join(hashtag.replace('#', '') for hashtag in hashtags)
        # Ограничиваем длину, чтобы имя файла не было слишком длинным
        if len(hashtags_str) > 100:
            hashtags_str = hashtags_str[:100]
        description = f"_{hashtags_str}"
    elif message.message:
        # Если хештегов нет, используем первые 50 символов текста как fallback
        description_text = message.message[:50]
        description_text = sanitize_filename(description_text)
        if description_text:
            description = f"_{description_text}"
    
    # Если нет описания, используем номер
    if not description:
        description = f"_video_{video_index}"
    
    # Определяем расширение файла
    extension = ".mp4"
    if hasattr(message.media, 'document'):
        if message.media.document.mime_type:
            if 'webm' in message.media.document.mime_type:
                extension = ".webm"
            elif 'mov' in message.media.document.mime_type:
                extension = ".mov"
    
    filename = f"{date_str}{description}{extension}"
    return sanitize_filename(filename)


def is_video_message(message) -> bool:
    """Проверяет, содержит ли сообщение видео."""
    if not message.media:
        return False
    
    # Проверяем через атрибут document (универсальный способ)
    if hasattr(message.media, 'document') and message.media.document:
        document = message.media.document
        if hasattr(document, 'mime_type') and document.mime_type:
            return 'video' in document.mime_type.lower()
    
    # Проверяем через video атрибут (если есть)
    if hasattr(message.media, 'video') and message.media.video:
        return True
    
    # Проверяем через тип медиа (fallback)
    media_type = type(message.media).__name__
    if 'Video' in media_type or 'Document' in media_type:
        if hasattr(message.media, 'document'):
            doc = message.media.document
            if hasattr(doc, 'mime_type') and doc.mime_type:
                return 'video' in doc.mime_type.lower()
    
    return False


def get_video_size(message) -> Optional[int]:
    """Получает размер видео в байтах."""
    if not message.media:
        return None
    
    # Проверяем через атрибут document (универсальный способ)
    if hasattr(message.media, 'document') and message.media.document:
        document = message.media.document
        if hasattr(document, 'size'):
            return document.size
    
    # Проверяем через video атрибут (если есть)
    if hasattr(message.media, 'video') and message.media.video:
        video = message.media.video
        if hasattr(video, 'size'):
            return video.size
    
    return None


def is_file_already_downloaded(file_path: Path, expected_size: Optional[int]) -> bool:
    """Проверяет, скачан ли файл уже (по наличию и размеру)."""
    if not file_path.exists():
        return False
    
    if expected_size is None:
        # Если размер неизвестен, проверяем что файл не пустой (больше 1MB)
        actual_size = file_path.stat().st_size
        return actual_size > 1024 * 1024  # Файл больше 1MB
    
    actual_size = file_path.stat().st_size
    # Считаем файл скачанным, если размер совпадает (с небольшим допуском)
    # Допуск 1% или минимум 1MB для больших файлов
    size_diff = abs(actual_size - expected_size)
    tolerance = max(1024 * 1024, expected_size * 0.01)  # 1MB или 1% от размера
    return size_diff < tolerance


async def download_video_with_progress(client: TelegramClient, message, output_path: Path, video_index: int, total_videos: int, max_retries: int = 3) -> bool:
    """Скачивает видео с отображением прогресса и повторными попытками."""
    progress_bar = None
    
    for attempt in range(1, max_retries + 1):
        try:
            video_size = get_video_size(message)
            
            # Создаем прогресс-бар
            progress_bar = tqdm(
                total=video_size if video_size else None,
                unit='B',
                unit_scale=True,
                unit_divisor=1024,
                desc=f"[{video_index}/{total_videos}] Скачивание (попытка {attempt}/{max_retries})",
                leave=False
            )
            
            last_downloaded = [0]  # Используем список для изменяемого значения в closure
            
            def progress_callback(downloaded_bytes: int, total_bytes: int):
                """Callback для обновления прогресс-бара."""
                if total_bytes and total_bytes > 0:
                    progress_bar.total = total_bytes
                # Обновляем только разницу
                delta = downloaded_bytes - last_downloaded[0]
                if delta > 0:
                    progress_bar.update(delta)
                last_downloaded[0] = downloaded_bytes
            
            # Удаляем неполный файл перед новой попыткой
            if output_path.exists() and attempt > 1:
                output_path.unlink()
                logger.info(f"[{video_index}/{total_videos}] Удален неполный файл, повторная попытка...")
            
            # Скачиваем файл
            await client.download_media(
                message,
                file=output_path,
                progress_callback=progress_callback
            )
            
            progress_bar.close()
            
            # Проверяем, что файл скачан полностью
            if output_path.exists():
                expected_size = video_size
                actual_size = output_path.stat().st_size
                if expected_size and abs(actual_size - expected_size) > 1024:  # допуск 1KB
                    logger.warning(f"[{video_index}/{total_videos}] Размер файла не совпадает: ожидалось {expected_size}, получено {actual_size}")
                    if attempt < max_retries:
                        await asyncio.sleep(2)  # Задержка перед повторной попыткой
                        continue
                else:
                    return True
            
            return True
            
        except errors.FloodWaitError as flood_error:
            wait_time = flood_error.seconds
            logger.warning(f"[{video_index}/{total_videos}] FloodWait: нужно подождать {wait_time} секунд")
            if progress_bar:
                progress_bar.close()
            if attempt < max_retries:
                await asyncio.sleep(wait_time + 1)
                continue
            else:
                logger.error(f"[{video_index}/{total_videos}] Превышено количество попыток после FloodWait")
                return False
                
        except (errors.NetworkError, errors.TimeoutError, ConnectionError, OSError) as network_error:
            logger.warning(f"[{video_index}/{total_videos}] Сетевая ошибка (попытка {attempt}/{max_retries}): {network_error}")
            if progress_bar:
                progress_bar.close()
            if attempt < max_retries:
                wait_time = attempt * 5  # Экспоненциальная задержка: 5, 10, 15 секунд
                logger.info(f"[{video_index}/{total_videos}] Повторная попытка через {wait_time} секунд...")
                await asyncio.sleep(wait_time)
                continue
            else:
                logger.error(f"[{video_index}/{total_videos}] Не удалось скачать после {max_retries} попыток")
                return False
                
        except Exception as download_error:
            logger.error(f"[{video_index}/{total_videos}] Ошибка при скачивании (попытка {attempt}/{max_retries}): {download_error}")
            if progress_bar:
                progress_bar.close()
            if attempt < max_retries:
                await asyncio.sleep(2)
                continue
            else:
                return False
    
    return False


def create_telegram_client():
    """
    Создает клиент Telegram.
    
    Telethon автоматически подключается к стандартным серверам Telegram.
    
    Returns:
        TelegramClient: Настроенный клиент Telegram
    """
    session_name = f"{CHANNEL_USERNAME}_session"
    return TelegramClient(session_name, int(API_ID), API_HASH)


async def download_channel_videos():
    """Основная функция для скачивания видео из канала."""
    if not validate_configuration():
        logger.error("Проверьте конфигурацию в .env файле")
        return
    
    # Создаем клиент Telegram
    client = create_telegram_client()
    
    try:
        logger.info("Подключение к Telegram...")
        await client.start()
        logger.info("Успешно подключено к Telegram")
        
        # Получаем канал
        logger.info(f"Поиск канала: {CHANNEL_USERNAME}")
        try:
            channel = await client.get_entity(CHANNEL_USERNAME)
            logger.info(f"Канал найден: {channel.title}")
        except errors.UsernameNotOccupiedError:
            logger.error(f"Канал '{CHANNEL_USERNAME}' не найден. Проверьте username (без символа @)")
            return
        except errors.UsernameInvalidError:
            logger.error(f"Некорректный username канала: '{CHANNEL_USERNAME}'")
            return
        except Exception as channel_error:
            logger.error(f"Ошибка при получении канала: {channel_error}")
            return
        
        # Получаем все сообщения из канала
        logger.info("Сканирование сообщений канала...")
        all_messages = []
        async for message in client.iter_messages(channel):
            all_messages.append(message)
        
        logger.info(f"Найдено сообщений: {len(all_messages)}")
        
        # Фильтруем сообщения с видео
        video_messages = [msg for msg in all_messages if is_video_message(msg)]
        total_videos = len(video_messages)
        logger.info(f"Найдено видео: {total_videos}")
        
        if total_videos == 0:
            logger.info("Видео в канале не найдено")
            return
        
        # Скачиваем каждое видео
        downloaded_count = 0
        skipped_count = 0
        error_count = 0
        
        for video_index, message in enumerate(video_messages, 1):
            try:
                # Генерируем имя файла
                filename = generate_video_filename(message, video_index)
                output_path = DOWNLOADS_DIR / filename
                
                # Проверяем размер видео
                video_size = get_video_size(message)
                
                # Проверяем, не скачано ли уже
                if is_file_already_downloaded(output_path, video_size):
                    logger.info(f"[{video_index}/{total_videos}] Пропущено (уже скачано): {filename}")
                    skipped_count += 1
                    continue
                
                logger.info(f"[{video_index}/{total_videos}] Начало скачивания: {filename}")
                if video_size:
                    logger.info(f"[{video_index}/{total_videos}] Размер видео: {video_size / 1024 / 1024:.2f} MB")
                
                # Скачиваем видео с повторными попытками
                success = await download_video_with_progress(
                    client, message, output_path, video_index, total_videos, max_retries=3
                )
                
                if success:
                    # Проверяем, что файл действительно скачан
                    if output_path.exists():
                        file_size = output_path.stat().st_size
                        logger.info(f"[{video_index}/{total_videos}] ✅ Успешно скачано: {filename} ({file_size / 1024 / 1024:.2f} MB)")
                        downloaded_count += 1
                    else:
                        logger.warning(f"[{video_index}/{total_videos}] ⚠️ Файл не найден после скачивания: {filename}")
                        error_count += 1
                else:
                    logger.error(f"[{video_index}/{total_videos}] ❌ Не удалось скачать: {filename}")
                    error_count += 1
                    # Удаляем неполный файл, если он был создан
                    if output_path.exists():
                        try:
                            output_path.unlink()
                            logger.info(f"[{video_index}/{total_videos}] Удален неполный файл: {filename}")
                        except Exception as unlink_error:
                            logger.warning(f"[{video_index}/{total_videos}] Не удалось удалить неполный файл: {unlink_error}")
                
                # Небольшая задержка между скачиваниями, чтобы не перегружать сервер
                if video_index < total_videos:
                    await asyncio.sleep(1)  # Задержка 1 секунда между скачиваниями
                
            except KeyboardInterrupt:
                logger.info("\n⚠️ Прервано пользователем (Ctrl+C)")
                logger.info(f"Прогресс: скачано {downloaded_count}, пропущено {skipped_count}, ошибок {error_count}")
                logger.info("Вы можете запустить скрипт снова - уже скачанные файлы будут пропущены")
                break
            except Exception as message_error:
                logger.error(f"[{video_index}/{total_videos}] ❌ Ошибка при обработке сообщения: {message_error}", exc_info=True)
                error_count += 1
                # Продолжаем со следующим видео
                await asyncio.sleep(2)  # Задержка после ошибки
                continue
        
        # Итоговая статистика
        logger.info("=" * 50)
        logger.info("Скачивание завершено!")
        logger.info(f"Всего видео: {total_videos}")
        logger.info(f"Скачано: {downloaded_count}")
        logger.info(f"Пропущено (уже было): {skipped_count}")
        logger.info(f"Ошибок: {error_count}")
        logger.info("=" * 50)
        
    except errors.SessionPasswordNeededError:
        logger.error("Требуется пароль двухфакторной аутентификации. Запустите скрипт снова.")
    except errors.PhoneCodeInvalidError:
        logger.error("Неверный код подтверждения")
    except errors.PhoneCodeExpiredError:
        logger.error("Код подтверждения истек")
    except Exception as general_error:
        logger.error(f"Критическая ошибка: {general_error}", exc_info=True)
    finally:
        await client.disconnect()
        logger.info("Отключено от Telegram")


async def main_async():
    """Асинхронная точка входа."""
    await download_channel_videos()


def cleanup_incomplete_files():
    """Очищает неполные файлы (меньше 1MB, которые могут быть остатками неудачных загрузок)."""
    if not DOWNLOADS_DIR.exists():
        return
    
    cleaned_count = 0
    for file_path in DOWNLOADS_DIR.iterdir():
        if file_path.is_file() and file_path.stat().st_size < 1024 * 1024:  # Меньше 1MB
            try:
                file_path.unlink()
                cleaned_count += 1
                logger.info(f"Удален неполный файл: {file_path.name}")
            except Exception as e:
                logger.warning(f"Не удалось удалить {file_path.name}: {e}")
    
    if cleaned_count > 0:
        logger.info(f"Очищено неполных файлов: {cleaned_count}")


def main():
    """Точка входа в программу."""
    logger.info("=" * 60)
    logger.info("Запуск Telegram Video Downloader")
    logger.info("=" * 60)
    logger.info(f"Директория для загрузок: {DOWNLOADS_DIR}")
    
    # Очищаем неполные файлы перед началом
    logger.info("Проверка неполных файлов...")
    cleanup_incomplete_files()
    
    # Запускаем асинхронную функцию
    import asyncio
    try:
        asyncio.run(main_async())
    except KeyboardInterrupt:
        logger.info("\n⚠️ Программа прервана пользователем")
        logger.info("Вы можете запустить скрипт снова - уже скачанные файлы будут пропущены")
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}", exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
