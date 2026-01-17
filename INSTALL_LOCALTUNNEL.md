# Установка Localtunnel (альтернатива ngrok)

## Проблема с ngrok
Если вы получаете ошибку `ERR_NGROK_9040` (блокировка IP-адреса), используйте localtunnel как альтернативу.

## Вариант 1: Установка Node.js и localtunnel

### Шаг 1: Установите Node.js

```bash
# Через Homebrew
brew install node

# Или скачайте с https://nodejs.org/
```

### Шаг 2: Установите localtunnel

```bash
npm install -g localtunnel
```

### Шаг 3: Запустите localtunnel

```bash
lt --port 5001
```

Вы получите URL вида: `https://your-subdomain.loca.lt`

## Вариант 2: Использование npx (без глобальной установки)

Если Node.js установлен, можно запустить без установки:

```bash
npx localtunnel --port 5001
```

## Вариант 3: Cloudflare Tunnel

### Установка

```bash
# Через Homebrew (если есть права)
brew install cloudflare/cloudflare/cloudflared

# Или скачайте с https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/installation/
```

### Запуск

```bash
cloudflared tunnel --url http://localhost:5001
```

## Вариант 4: Ручная установка cloudflared

1. Скачайте cloudflared для macOS:
   https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-darwin-amd64.tgz

2. Распакуйте и переместите в директорию проекта:
   ```bash
   cd "Mental_bjj app"
   # Распакуйте скачанный файл
   tar -xzf ~/Downloads/cloudflared-darwin-amd64.tgz
   chmod +x cloudflared
   ```

3. Запустите:
   ```bash
   ./cloudflared tunnel --url http://localhost:5001
   ```

## Использование скрипта

После установки используйте скрипт для запуска:

```bash
bash start_tunnel.sh
```

## Получение URL

После запуска любого туннеля:

1. **localtunnel**: URL показывается в терминале
2. **cloudflared**: URL показывается в терминале

Скопируйте HTTPS URL и добавьте в файл `.env`:

```env
MINI_APP_URL=https://ваш-url-туннеля
```

## Важные отличия от ngrok

### localtunnel
- ✅ Бесплатный и без ограничений
- ✅ Не требует регистрации
- ⚠️ URL меняется при каждом запуске (можно использовать --subdomain)
- ⚠️ При первом открытии показывает страницу подтверждения
- ⚠️ **Новые версии могут требовать пароль туннеля** (см. FIX_TUNNEL_PASSWORD.md)

### cloudflared
- ✅ Бесплатный
- ✅ Без регистрации для quick tunnels
- ✅ Стабильный и быстрый
- ⚠️ URL меняется при каждом запуске

## Рекомендации

1. **Для разработки**: используйте cloudflared (быстрее и стабильнее)
2. **Для демонстрации**: используйте localtunnel (проще установить)
3. **Для продакшена**: разверните на реальном сервере (Heroku, Railway, Render)
