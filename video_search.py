#!/usr/bin/env python3
"""
Video Search Module
Модуль для поиска видео в Telegram канале.
"""

import os
import re
import logging
from typing import List, Dict, Optional
from datetime import datetime

from telethon import TelegramClient, errors
from dotenv import load_dotenv

from telegram_video_downloader import (
    extract_hashtags,
    is_video_message,
    create_telegram_client
)

load_dotenv()

API_ID = os.getenv('API_ID')
API_HASH = os.getenv('API_HASH')
CHANNEL_USERNAME = os.getenv('CHANNEL_USERNAME')

logger = logging.getLogger(__name__)


class VideoSearch:
    """Класс для поиска видео в Telegram канале."""
    
    def __init__(self):
        """Инициализация клиента Telegram."""
        self.client = None
        self.channel = None
        self._is_connected = False
    
    async def connect(self):
        """Подключение к Telegram и получение канала."""
        if self._is_connected:
            return
        
        if not API_ID or not API_HASH or not CHANNEL_USERNAME:
            raise ValueError("API_ID, API_HASH и CHANNEL_USERNAME должны быть установлены в .env")
        
        self.client = create_telegram_client()
        await self.client.start()
        
        try:
            self.channel = await self.client.get_entity(CHANNEL_USERNAME)
            logger.info(f"Канал найден: {self.channel.title}")
        except errors.UsernameNotOccupiedError:
            raise ValueError(f"Канал '{CHANNEL_USERNAME}' не найден")
        except errors.UsernameInvalidError:
            raise ValueError(f"Некорректный username канала: '{CHANNEL_USERNAME}'")
        
        self._is_connected = True
    
    async def disconnect(self):
        """Отключение от Telegram."""
        if self.client and self._is_connected:
            await self.client.disconnect()
            self._is_connected = False
    
    def _message_to_dict(self, message) -> Dict:
        """Преобразует сообщение в словарь для API."""
        hashtags = extract_hashtags(message)
        message_text = message.message or ""
        
        # Получаем ссылку на сообщение
        message_link = f"https://t.me/{CHANNEL_USERNAME}/{message.id}"
        
        return {
            "id": message.id,
            "date": message.date.isoformat() if message.date else None,
            "text": message_text,
            "hashtags": hashtags,
            "link": message_link,
            "has_video": is_video_message(message)
        }
    
    async def search_by_text(self, query: str, limit: int = 50) -> List[Dict]:
        """
        Поиск видео по текстовому запросу.
        
        Args:
            query: Текст для поиска
            limit: Максимальное количество результатов
        
        Returns:
            Список словарей с информацией о видео
        """
        if not self._is_connected:
            await self.connect()
        
        query_lower = query.lower()
        results = []
        
        async for message in self.client.iter_messages(self.channel, limit=1000):
            if not is_video_message(message):
                continue
            
            message_text = (message.message or "").lower()
            hashtags = [tag.lower() for tag in extract_hashtags(message)]
            
            # Поиск в тексте или хештегах
            if (query_lower in message_text or 
                any(query_lower in tag for tag in hashtags)):
                results.append(self._message_to_dict(message))
                
                if len(results) >= limit:
                    break
        
        return results
    
    async def search_by_hashtag(self, hashtag: str, limit: int = 50) -> List[Dict]:
        """
        Поиск видео по хештегу.
        
        Args:
            hashtag: Хештег для поиска (с # или без)
            limit: Максимальное количество результатов
        
        Returns:
            Список словарей с информацией о видео
        """
        if not self._is_connected:
            await self.connect()
        
        # Нормализуем хештег
        hashtag = hashtag.lower()
        if not hashtag.startswith('#'):
            hashtag = '#' + hashtag
        
        results = []
        
        async for message in self.client.iter_messages(self.channel, limit=1000):
            if not is_video_message(message):
                continue
            
            message_hashtags = [tag.lower() for tag in extract_hashtags(message)]
            
            if hashtag in message_hashtags:
                results.append(self._message_to_dict(message))
                
                if len(results) >= limit:
                    break
        
        return results
    
    async def get_all_hashtags(self) -> List[str]:
        """
        Получает все уникальные хештеги из канала.
        
        Returns:
            Список уникальных хештегов
        """
        if not self._is_connected:
            await self.connect()
        
        hashtags_set = set()
        
        async for message in self.client.iter_messages(self.channel, limit=1000):
            if not is_video_message(message):
                continue
            
            message_hashtags = extract_hashtags(message)
            for tag in message_hashtags:
                hashtags_set.add(tag.lower())
        
        return sorted(list(hashtags_set))
    
    async def get_videos_by_category(self, category: str, limit: int = 50) -> List[Dict]:
        """
        Получает видео по категории (хештегу).
        
        Args:
            category: Категория (хештег)
            limit: Максимальное количество результатов
        
        Returns:
            Список словарей с информацией о видео
        """
        return await self.search_by_hashtag(category, limit)
    
    async def get_recent_videos(self, limit: int = 20) -> List[Dict]:
        """
        Получает последние видео из канала.
        
        Args:
            limit: Количество видео
        
        Returns:
            Список словарей с информацией о видео
        """
        if not self._is_connected:
            await self.connect()
        
        results = []
        
        async for message in self.client.iter_messages(self.channel, limit=limit * 2):
            if is_video_message(message):
                results.append(self._message_to_dict(message))
                
                if len(results) >= limit:
                    break
        
        return results
    
    async def get_all_videos(self, limit: int = 100) -> List[Dict]:
        """
        Получает все видео из канала.
        
        Args:
            limit: Максимальное количество видео
        
        Returns:
            Список словарей с информацией о видео
        """
        if not self._is_connected:
            await self.connect()
        
        results = []
        
        async for message in self.client.iter_messages(self.channel, limit=limit * 2):
            if is_video_message(message):
                results.append(self._message_to_dict(message))
                
                if len(results) >= limit:
                    break
        
        return results


# Глобальный экземпляр для использования в API
_video_search_instance = None


async def get_video_search() -> VideoSearch:
    """Получает глобальный экземпляр VideoSearch."""
    global _video_search_instance
    if _video_search_instance is None:
        _video_search_instance = VideoSearch()
        await _video_search_instance.connect()
    return _video_search_instance

