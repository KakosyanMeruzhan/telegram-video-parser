# Решение проблемы с паролем туннеля

## Проблема
При переходе на URL localtunnel требует "Tunnel Password".

## Решения

### Решение 1: Использовать cloudflared (рекомендуется)

Cloudflared не требует пароля и работает стабильнее.

#### Установка через Homebrew:
```bash
brew install cloudflare/cloudflare/cloudflared
```

#### Запуск:
```bash
cd "Mental_bjj app"
cloudflared tunnel --url http://localhost:5001
```

#### Или используйте скрипт:
```bash
bash start_tunnel.sh
```
(Скрипт автоматически выберет cloudflared, если он установлен)

---

### Решение 2: Использовать старую версию localtunnel

Новые версии localtunnel требуют пароль. Установите старую версию:

```bash
npm uninstall -g localtunnel
npm install -g localtunnel@2.0.2
```

Затем запустите:
```bash
lt --port 5001
```

---

### Решение 3: Использовать опцию --open

Попробуйте запустить с опцией `--open`:

```bash
lt --port 5001 --open
```

---

### Решение 4: Использовать поддомен (может помочь)

```bash
lt --port 5001 --subdomain your-custom-name
```

**Примечание:** Поддомены могут быть заняты, попробуйте разные имена.

---

### Решение 5: Использовать npx с конкретной версией

```bash
npx localtunnel@2.0.2 --port 5001
```

---

## Рекомендация

**Используйте cloudflared** - это самый надежный вариант:
- ✅ Не требует пароля
- ✅ Быстрее и стабильнее
- ✅ Не требует регистрации
- ✅ Работает из коробки

### Быстрая установка cloudflared:

1. **Через Homebrew** (если есть права):
   ```bash
   brew install cloudflare/cloudflare/cloudflared
   ```

2. **Ручная установка**:
   - Скачайте: https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-darwin-amd64
   - Распакуйте и переместите в папку проекта
   - Сделайте исполняемым: `chmod +x cloudflared`

3. **Запуск**:
   ```bash
   ./cloudflared tunnel --url http://localhost:5001
   ```

---

## После получения нового URL

Обновите `.env` файл:

```bash
bash update_mini_app_url.sh https://новый-url.com
```

Или вручную отредактируйте `.env`:
```env
MINI_APP_URL=https://новый-url.com
```
