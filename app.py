#!/usr/bin/env python3
"""
Flask API Server for BJJ Video Mini App
API сервер для Telegram Mini App.
"""

import os
import asyncio
import logging
import nest_asyncio
from functools import wraps
from typing import Optional
from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from dotenv import load_dotenv

from video_search import get_video_search, VideoSearch

# Разрешаем вложенные event loops
nest_asyncio.apply()

load_dotenv()

app = Flask(__name__)
CORS(app)  # Разрешаем CORS для Mini App

logger = logging.getLogger(__name__)

# Глобальный экземпляр VideoSearch
video_search: Optional[VideoSearch] = None
# Глобальный event loop для всех async операций
_loop_thread = None
_loop = None


def _start_event_loop():
    """Запускает event loop в отдельном потоке."""
    global _loop
    _loop = asyncio.new_event_loop()
    asyncio.set_event_loop(_loop)
    _loop.run_forever()


def _get_event_loop():
    """Получает или создает глобальный event loop."""
    global _loop, _loop_thread
    if _loop is None or not _loop.is_running():
        import threading
        import time
        _loop = asyncio.new_event_loop()
        _loop_thread = threading.Thread(target=_start_event_loop, daemon=True)
        _loop_thread.start()
        # Ждем, пока loop запустится
        while not _loop.is_running():
            time.sleep(0.01)
    return _loop


def async_to_sync(f):
    """Декоратор для запуска асинхронных функций в синхронном контексте."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        loop = _get_event_loop()
        future = asyncio.run_coroutine_threadsafe(f(*args, **kwargs), loop)
        return future.result()
    return wrapper


def get_or_init_video_search():
    """Получает или инициализирует VideoSearch."""
    global video_search
    if video_search is None:
        loop = _get_event_loop()
        future = asyncio.run_coroutine_threadsafe(get_video_search(), loop)
        video_search = future.result()
    return video_search


@app.route('/')
def index():
    """Главная страница Mini App."""
    return render_template('index.html')


@app.route('/api/search', methods=['GET'])
@async_to_sync
async def search_videos():
    """
    Поиск видео по текстовому запросу.
    
    Query parameters:
        q: текст для поиска
        limit: максимальное количество результатов (по умолчанию 50)
    """
    try:
        query = request.args.get('q', '').strip()
        limit = int(request.args.get('limit', 50))
        
        if not query:
            return jsonify({
                'error': 'Параметр q обязателен'
            }), 400
        
        search_instance = get_or_init_video_search()
        results = await search_instance.search_by_text(query, limit)
        
        return jsonify({
            'success': True,
            'count': len(results),
            'results': results
        })
    
    except Exception as error:
        logger.error(f"Ошибка при поиске: {error}", exc_info=True)
        return jsonify({
            'success': False,
            'error': str(error)
        }), 500


@app.route('/api/categories', methods=['GET'])
@async_to_sync
async def get_categories():
    """
    Получение списка всех категорий (хештегов).
    
    Returns:
        Список уникальных хештегов из канала
    """
    try:
        search_instance = get_or_init_video_search()
        hashtags = await search_instance.get_all_hashtags()
        
        return jsonify({
            'success': True,
            'count': len(hashtags),
            'categories': hashtags
        })
    
    except Exception as error:
        logger.error(f"Ошибка при получении категорий: {error}", exc_info=True)
        return jsonify({
            'success': False,
            'error': str(error)
        }), 500


@app.route('/api/videos', methods=['GET'])
@async_to_sync
async def get_videos():
    """
    Получение списка видео.
    
    Query parameters:
        category: фильтр по категории (хештегу)
        limit: максимальное количество результатов (по умолчанию 20)
        recent: если true, возвращает последние видео (по умолчанию true)
    """
    try:
        category = request.args.get('category', '').strip()
        limit = int(request.args.get('limit', 20))
        recent = request.args.get('recent', 'true').lower() == 'true'
        
        search_instance = get_or_init_video_search()
        
        if category:
            results = await search_instance.get_videos_by_category(category, limit)
        elif recent:
            results = await search_instance.get_recent_videos(limit)
        else:
            results = await search_instance.get_all_videos(limit)
        
        return jsonify({
            'success': True,
            'count': len(results),
            'results': results
        })
    
    except Exception as error:
        logger.error(f"Ошибка при получении видео: {error}", exc_info=True)
        return jsonify({
            'success': False,
            'error': str(error)
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Проверка здоровья API."""
    return jsonify({
        'status': 'ok',
        'service': 'BJJ Video Mini App API'
    })


if __name__ == '__main__':
    # Настройка логирования
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    port = int(os.getenv('PORT', 5001))
    debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    app.run(host='0.0.0.0', port=port, debug=debug)

