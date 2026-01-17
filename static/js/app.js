// Telegram Web App API
const tg = window.Telegram.WebApp;

// Инициализация Telegram Web App
tg.ready();
tg.expand();

// Состояние приложения
let currentCategory = null;
let currentSearchQuery = null;

// Элементы DOM
const searchInput = document.getElementById('searchInput');
const searchButton = document.getElementById('searchButton');
const reloadButton = document.getElementById('reloadButton');
const categoriesContainer = document.getElementById('categoriesContainer');
const videosContainer = document.getElementById('videosContainer');
const errorMessage = document.getElementById('errorMessage');

// API базовый URL
const API_BASE = window.location.origin;

// Функции для работы с API
async function fetchCategories() {
    try {
        const response = await fetch(`${API_BASE}/api/categories`);
        const data = await response.json();
        
        if (data.success) {
            return data.categories;
        } else {
            throw new Error(data.error || 'Ошибка загрузки категорий');
        }
    } catch (error) {
        console.error('Ошибка при загрузке категорий:', error);
        showError('Не удалось загрузить категории');
        return [];
    }
}

async function fetchVideos(category = null, searchQuery = null, limit = 20) {
    try {
        let url;
        
        if (searchQuery) {
            url = `${API_BASE}/api/search?q=${encodeURIComponent(searchQuery)}&limit=${limit}`;
        } else if (category) {
            url = `${API_BASE}/api/videos?category=${encodeURIComponent(category)}&limit=${limit}`;
        } else {
            url = `${API_BASE}/api/videos?recent=true&limit=${limit}`;
        }
        
        const response = await fetch(url);
        const data = await response.json();
        
        if (data.success) {
            return data.results || [];
        } else {
            throw new Error(data.error || 'Ошибка загрузки видео');
        }
    } catch (error) {
        console.error('Ошибка при загрузке видео:', error);
        showError('Не удалось загрузить видео');
        return [];
    }
}

// Отображение категорий
function renderCategories(categories) {
    if (categories.length === 0) {
        categoriesContainer.innerHTML = '<div class="loading">Категории не найдены</div>';
        return;
    }
    
    categoriesContainer.innerHTML = categories.map(category => {
        const isActive = currentCategory === category ? 'active' : '';
        return `
            <div class="category-tag ${isActive}" data-category="${category}">
                ${category}
            </div>
        `;
    }).join('');
    
    // Добавляем обработчики кликов
    categoriesContainer.querySelectorAll('.category-tag').forEach(tag => {
        tag.addEventListener('click', () => {
            const category = tag.getAttribute('data-category');
            selectCategory(category);
        });
    });
}

// Отображение видео
function renderVideos(videos) {
    if (videos.length === 0) {
        videosContainer.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">📹</div>
                <div class="empty-state-text">Видео не найдены</div>
            </div>
        `;
        return;
    }
    
    videosContainer.innerHTML = videos.map(video => {
        const date = video.date ? new Date(video.date).toLocaleDateString('ru-RU') : '';
        const hashtags = video.hashtags || [];
        const hashtagsHtml = hashtags.map(tag => 
            `<span class="video-hashtag">${tag}</span>`
        ).join('');
        
        return `
            <div class="video-card" onclick="openVideo('${video.link}')">
                <div class="video-header">
                    <div class="video-date">${date}</div>
                </div>
                <div class="video-text">${escapeHtml(video.text || 'Без описания')}</div>
                ${hashtagsHtml ? `<div class="video-hashtags">${hashtagsHtml}</div>` : ''}
                <div class="video-link">Открыть видео →</div>
            </div>
        `;
    }).join('');
}

// Открытие видео
function openVideo(link) {
    // Открываем ссылку в Telegram
    tg.openLink(link);
}

// Выбор категории
async function selectCategory(category) {
    // Сбрасываем активную категорию если кликнули на ту же
    if (currentCategory === category) {
        currentCategory = null;
        currentSearchQuery = null;
        searchInput.value = '';
    } else {
        currentCategory = category;
        currentSearchQuery = null;
        searchInput.value = '';
    }
    
    // Обновляем UI
    updateCategoryTags();
    
    // Загружаем видео
    videosContainer.innerHTML = '<div class="loading">Загрузка видео...</div>';
    const videos = await fetchVideos(currentCategory);
    renderVideos(videos);
}

// Обновление активных тегов категорий
function updateCategoryTags() {
    categoriesContainer.querySelectorAll('.category-tag').forEach(tag => {
        const category = tag.getAttribute('data-category');
        if (category === currentCategory) {
            tag.classList.add('active');
        } else {
            tag.classList.remove('active');
        }
    });
}

// Поиск
async function performSearch(query) {
    if (!query.trim()) {
        // Если запрос пустой, загружаем последние видео
        currentSearchQuery = null;
        currentCategory = null;
        updateCategoryTags();
        videosContainer.innerHTML = '<div class="loading">Загрузка видео...</div>';
        const videos = await fetchVideos();
        renderVideos(videos);
        return;
    }
    
    currentSearchQuery = query.trim();
    currentCategory = null;
    updateCategoryTags();
    
    videosContainer.innerHTML = '<div class="loading">Поиск видео...</div>';
    const videos = await fetchVideos(null, currentSearchQuery);
    renderVideos(videos);
}

// Показать ошибку
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
    setTimeout(() => {
        errorMessage.style.display = 'none';
    }, 5000);
}

// Экранирование HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Обработчики событий
searchButton.addEventListener('click', () => {
    performSearch(searchInput.value);
});

searchInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        performSearch(searchInput.value);
    }
});

reloadButton.addEventListener('click', async () => {
    currentCategory = null;
    currentSearchQuery = null;
    searchInput.value = '';
    updateCategoryTags();
    
    videosContainer.innerHTML = '<div class="loading">Загрузка видео...</div>';
    const videos = await fetchVideos();
    renderVideos(videos);
});

// Инициализация приложения
async function init() {
    // Загружаем категории
    const categories = await fetchCategories();
    renderCategories(categories);
    
    // Загружаем последние видео
    const videos = await fetchVideos();
    renderVideos(videos);
}

// Запуск приложения
init();

