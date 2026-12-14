# Инструкция по быстрой публикации UNSEEN BANANA v1.0

Публикуется **только статический фронт** (`index.html` + папка `assets_demo/` если картинки вынесены во внешние файлы).
**НИКОГДА не выгружать на хостинг `vertex_local_proxy.py` или какие-либо файлы с ключами!**

---

## Чек-лист перед публикацией (30 секунд)
1. В `index.html` нет ни одного API-ключа (`AIza...`, `Bearer`, `gen-lang-client` — 0 совпадений).
2. В шапке: `UNSEEN BANANA v1.0`, кнопки `Демо`, `RU`, `Тема`.
3. В справке и Разделе 23 указан домен **`https://atdigit.unseenengine.tech`** и канал **`https://www.youtube.com/@atdigit`**.
4. Проверена работа в браузере в режиме инкогнито (без запущенного локального прокси `127.0.0.1:8787`):
   - Демо-режим работает мгновенно,
   - поле для ключа Google AI Studio в Разделе 03 отображается чисто (без блока «Локальный Vertex AI»),
   - прокрутка работает на узком окне (мобильный и планшет).

---

## Вариант A (Рекомендуемый — 2 минуты): GitHub + Netlify (или GitHub Pages)

### Шаг 1. Залить проект на GitHub
Выполнить в папке `E:\atArticles_2026E\2026_12_14_Unseen_Banana`:
```powershell
git init
git add index.html assets_demo/ build_unseen_banana.py swiss_ref/ .gitignore DEPLOY_GUIDE.md
git commit -m "Initial release: UNSEEN BANANA v1.0 (Nano Banana 3 anthology)"
git branch -M main
# Создать пустой репозиторий на github.com (например, unseen-banana) и запушить:
git remote add origin https://github.com/<ТВОЙ_ЛОГИН>/unseen-banana.git
git push -u origin main
```

### Шаг 2а. Быстрый деплой на Netlify (бесплатный HTTPS + мгновенный домен)
- В Antigravity уже установлен плагин **Netlify** (`netlify-deploy`).
- Либо в терминале (если установлен Netlify CLI):
  ```powershell
  netlify deploy --prod --dir .
  ```
- Либо через веб-интерфейс Netlify: **Add new site → Import from GitHub → выбрать `unseen-banana` → Publish directory: `.` (корень) → Deploy**.
- Привязать домен / поддомен (например `banana.atdigit.unseenengine.tech` или `atdigit.unseenengine.tech/banana`):
  - **Domain management → Add custom domain → прописать CNAME-запись у регистратора DNS**.

### Шаг 2б. Альтернатива — GitHub Pages (бесплатно, 1 минута)
1. В репозитории на GitHub открыть **Settings → Pages**.
2. Source: **Deploy from a branch** → Branch: **`main`**, Folder: **`/ (root)`** → **Save**.
3. Через ~60 секунд сайт доступен по HTTPS (`https://<логин>.github.io/unseen-banana/`).
4. При желании в поле **Custom domain** прописать свой поддомен и добавить CNAME у регистратора DNS.

---

## Вариант B (Ультра-быстрый тест для съёмки видео — прямо сейчас)
Запустить локальный сервер из папки проекта:
```powershell
python vertex_local_proxy.py
```
и открыть **`http://127.0.0.1:8787/`** — работает и Демо-режим, и живая генерация через наш Vertex AI (`Демо → Vertex API`).
