# Установка Node.js и localtunnel

## Быстрая установка

Выполните следующие команды в терминале (потребуется пароль администратора):

### Шаг 1: Исправьте права доступа для Homebrew

```bash
sudo chown -R $USER /usr/local/share/man/man8
sudo chmod u+w /usr/local/share/man/man8
```

### Шаг 2: Установите Node.js

```bash
brew install node
```

### Шаг 3: Проверьте установку

```bash
node --version
npm --version
```

Вы должны увидеть версии Node.js и npm.

### Шаг 4: Установите localtunnel

```bash
npm install -g localtunnel
```

### Шаг 5: Запустите туннель

```bash
cd "Mental_bjj app"
lt --port 5001
```

Или используйте скрипт:

```bash
bash start_tunnel.sh
```

## После запуска

1. В терминале появится URL вида: `https://xxx-yyy-zzz.loca.lt`
2. **Важно:** При первом открытии localtunnel покажет страницу с кнопкой "Click to Continue"
3. Скопируйте URL и добавьте в `.env`:
   ```
   MINI_APP_URL=https://ваш-url.loca.lt
   ```

## Получение постоянного поддомена (опционально)

Чтобы URL не менялся при каждом запуске:

```bash
lt --port 5001 --subdomain your-custom-name
```

**Примечание:** Бесплатные поддомены могут быть заняты, попробуйте разные имена.

## Если возникли проблемы

### Node.js уже установлен, но npm не работает

```bash
brew reinstall node
```

### Localtunnel не устанавливается

Попробуйте использовать через npx (без глобальной установки):

```bash
npx localtunnel --port 5001
```

### Права доступа для npm

Если получаете ошибки прав при установке пакетов:

```bash
sudo chown -R $USER /usr/local/lib/node_modules
npm install -g localtunnel
```

## Альтернатива: Использование npx

Если не хотите глобально устанавливать localtunnel:

```bash
npx localtunnel --port 5001
```

Это автоматически загрузит и запустит localtunnel без установки.
