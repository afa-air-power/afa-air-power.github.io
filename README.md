# Андрей Фирстов — визитка

Статическая персональная страница для **GitHub Pages**.

Источник информации — `templates/my_story.html` из ветки `django`
репозитория `my_web_site`. Легенды и личный кабинет не используются:
никаких форм, авторизации и бэкенда.

## Что внутри

```
.
├── index.html          # визитка: обо мне, проекты, достижения, контакты
├── resume.html         # печатная версия резюме
├── my_story.html       # редирект на раздел «История достижений»
├── assets/
│   ├── style.css
│   ├── main_photo.jpg
│   ├── favicon.svg
│   └── files/          # локальные копии дипломов, сертификатов и протоколов
├── scripts/
│   └── render_pdf.py   # рендер HTML → PDF через headless Chromium
├── .github/workflows/
│   └── render-pdf.yml  # автопересборка PDF при push
├── Makefile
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

Сайт публикуется из репозитория
[`afa-air-power/my_story`](https://github.com/afa-air-power/my_story).

1. Загрузите файлы:
   ```bash
   git remote add origin git@github.com:afa-air-power/my_story.git
   git push -u origin main
   ```
2. В репозитории откройте **Settings → Pages**.
3. Выберите:
   - **Source:** Deploy from a branch
   - **Branch:** `main` / `/ (root)`
4. Сохраните. Сайт будет доступен по адресу
   `https://afa-air-power.github.io/my_story/`.

Сборка не нужна — это чистый статический сайт. `.nojekyll` отключает
обработку Jekyll.

## Локальный архив документов

Ссылки на дипломы, сертификаты и протоколы в разделе «Достижения» ведут
на локальные копии в `assets/files/`. Это защищает страницу от удаления
или недоступности внешних источников. Соответствие файлов и оригинальных
URL — в [`assets/files/README.md`](assets/files/README.md).

## Резюме в PDF

`resume.html` — печатная версия резюме, а
`assets/files/Andrey-Firstov-Resume.pdf` — готовый файл для отправки.
На странице резюме есть кнопка «Скачать PDF», которая вызывает системный
диалог печати.

Пересобрать PDF локально:

```bash
make pdf
# или
python3 scripts/render_pdf.py
```

Скрипт ищет `chromium`, `google-chrome` или путь из `CHROME_PATH` и рендерит
страницу в A4. Workflow `.github/workflows/render-pdf.yml` делает то же самое
при push в `main` и коммитит обновлённый PDF обратно в репозиторий.
