# Андрей Фирстов — визитка

Статическая персональная страница для **GitHub Pages**.

Источник информации — `templates/my_story.html` из ветки `django`
репозитория `my_web_site`. Легенды и личный кабинет не используются:
никаких форм, авторизации и бэкенда.

## Что внутри

```
.
├── index.html          # визитка: обо мне, проекты, достижения, контакты
├── my_story.html       # редирект на раздел «История достижений»
├── assets/
│   ├── style.css
│   ├── main_photo.jpg
│   └── favicon.svg
├── 404.html
├── .nojekyll
└── README.md
```

## Локальный просмотр

```bash
python3 -m http.server 8000
```

Откройте <http://localhost:8000>.

## Публикация на GitHub Pages

1. Создайте пустой репозиторий на GitHub, например `andrey-firstov`.
2. Загрузите файлы:
   ```bash
   git remote add origin https://github.com/<username>/andrey-firstov.git
   git push -u origin main
   ```
3. В репозитории откройте **Settings → Pages**.
4. Выберите:
   - **Source:** Deploy from a branch
   - **Branch:** `main` / `/ (root)`
5. Сохраните. Сайт будет доступен по адресу
   `https://<username>.github.io/andrey-firstov/`.

Сборка не нужна — это чистый статический сайт. `.nojekyll` отключает
обработку Jekyll.
